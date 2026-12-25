"""Ответы: одна новая сессия dsh на каждый вопрос и повтор."""
import concurrent.futures
import contextlib
import datetime
import pathlib
import shutil
import subprocess
import tempfile
import threading
import time

import yaml
import zstandard

from . import logs, openviking, profile
from .common import (CORPUS, DSH, HOMES, OV_STORE, ROOT, SKILL_CORPUS, SUITE, VERSIONS, BenchError, api_key, free_port,
                     run, tree_hash, wait_http)
from .scenarios import prompt, select

ATTEMPTS = 3
PAUSES = (20, 60)


class Failure(Exception):
    """Сбой инфраструктуры: ответа нет, попытку можно повторить."""


class Rejected(Exception):
    """Ответ получен в обход способа доступа."""

    def __init__(self, reasons, result):
        super().__init__("; ".join(reasons))
        self.reasons, self.result = reasons, result


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def dump_yaml(data):
    return yaml.safe_dump(data, allow_unicode=True, sort_keys=False)


def save(folder, result, meta):
    """Пишет результат рядом и переносит целиком: готовый каталог всегда полный."""
    folder.parent.mkdir(parents=True, exist_ok=True)
    draft = pathlib.Path(tempfile.mkdtemp(prefix=".draft-", dir=folder.parent))
    for name, text in result["files"].items():
        (draft / name).write_text(text, encoding="utf-8")
    (draft / "meta.yaml").write_text(dump_yaml({**meta, **result["meta"]}), encoding="utf-8")
    draft.chmod(0o755)
    draft.rename(folder)


def answer(runs, variant, scenario, repeat, session, pause=time.sleep):
    """Получает один ответ. Готовый не трогает, сбой повторяет, негодный откладывает."""
    folder = runs / "answers" / variant / scenario.id / str(repeat)
    if (folder / "meta.yaml").exists():
        return "уже есть"
    failures, rejected = [], 0
    while True:
        meta = {"variant": variant, "scenario": scenario.id, "repeat": repeat, "started": now()}
        try:
            result = session(variant, scenario)
        except Failure as error:
            failures.append({"time": now(), "error": str(error)[:1000]})
            if len(failures) == ATTEMPTS:
                raise BenchError(f"{variant} {scenario.id} {repeat}: {ATTEMPTS} сбоя, последний: {error}") from error
            pause(PAUSES[len(failures) - 1])
        except Rejected as error:
            rejected += 1
            place = runs / "rejected" / variant / scenario.id
            number = 1 + len(list(place.glob(f"{repeat}-*")))
            save(place / f"{repeat}-{number}", error.result, {**meta, "rejected": error.reasons})
            if rejected == ATTEMPTS:
                raise BenchError(f"{variant} {scenario.id} {repeat}: ответ {ATTEMPTS} раза получен мимо корпуса: {error}") from error
        else:
            save(folder, result, {**meta, "finished": now(), "failures": failures, "rejected": rejected})
            return "готово"


@contextlib.contextmanager
def wiki_server():
    """MCP-сервер llm-wiki: корпус подключён только на чтение."""
    port, name = free_port(), f"llm-wiki-benchmark-{free_port()}"
    run(["docker", "run", "-d", "--rm", "--name", name, "-p", f"127.0.0.1:{port}:8080", "-v", f"{CORPUS}:/wiki:ro",
         VERSIONS["mcp"]["image"], "--wiki", "/wiki", "--addr", "0.0.0.0:8080", "--name", "hexlet-smm-bible"])
    try:
        wait_http(f"http://127.0.0.1:{port}/healthz")
        yield f"http://127.0.0.1:{port}/mcp"
    finally:
        run(["docker", "stop", "-t", "2", name])


def first_tools(session_log):
    for event in session_log:
        if event.get("type") == "request/header":
            return [tool["name"] for tool in event["data"]["header"]["tools"]]
    return []


def dsh_session(key, mcp_url=None):
    """Возвращает функцию (вариант, сценарий) -> результат, которая запускает настоящий dsh."""

    def session(variant, scenario):
        place = pathlib.Path(tempfile.mkdtemp(prefix="bench-"))
        try:
            home, cwd = place / "home", place / "wiki"
            shutil.copytree(HOMES / variant, home, symlinks=True)
            if variant == "skill":
                shutil.copytree(SKILL_CORPUS, cwd)
                for path in cwd.rglob("*"):
                    if path.is_file():
                        path.chmod(path.stat().st_mode & 0o555)
            else:
                cwd.mkdir()
            store = openviking.session_store(place / "ov", key) if variant.startswith("ov-") else contextlib.nullcontext()
            with store as ov_url:
                extra = {}
                if variant == "mcp":
                    extra["BENCH_MCP_URL"] = mcp_url
                elif variant == "ov-mcp":
                    extra["BENCH_MCP_URL"] = f"{ov_url}/mcp"
                elif variant == "ov-plugin":
                    extra["OPENVIKING_URL"] = ov_url
                code, out, err, seconds = launch(variant, scenario, home, cwd, profile.env(home, key, **extra))
            return collect(variant, home, cwd, place, key, code, out, err, seconds)
        finally:
            shutil.rmtree(place, ignore_errors=True)

    return session


def launch(variant, scenario, home, cwd, env):
    limits = VERSIONS["run"]
    process = subprocess.Popen([str(DSH), profile.PROFILE, *profile.patches(variant), "--json", "--approval-policy", "never", "-"],
                               cwd=cwd, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               text=True, encoding="utf-8")
    try:
        time.sleep(limits["start_delay_seconds"])
        started = time.monotonic()
        out, err = process.communicate(prompt(scenario), timeout=limits["timeout_seconds"])
        return process.returncode, out, err, round(time.monotonic() - started, 1)
    except subprocess.TimeoutExpired as error:
        raise Failure(f"нет ответа за {limits['timeout_seconds']} с") from error
    except BrokenPipeError as error:
        raise Failure("dsh завершился до вопроса") from error
    finally:
        if process.poll() is None:
            process.kill()
            process.communicate()


def collect(variant, home, cwd, place, key, code, out, err, seconds):
    events = logs.parse(out)
    text = logs.final(events)
    if code or text is None:
        raise Failure(f"dsh: код {code}, ответа нет. {logs.scrub(err[-600:], [key], [(place, '<WORK>')])}")
    packed = list((home / ".dsh/sessions").glob("*/*/session.v4.jsonl.zstd"))
    if len(packed) != 1:
        raise Failure(f"ожидался один журнал сессии, найдено {len(packed)}")
    with open(packed[0], "rb") as source:
        session_text = zstandard.ZstdDecompressor().stream_reader(source, read_across_frames=True).read().decode("utf-8")
    session_log = logs.parse(session_text)
    tools = first_tools(session_log)
    if not any(name.startswith(profile.TOOLS[variant]) for name in tools):
        raise Failure(f"инструменты {profile.TOOLS[variant]}* не подключились до первого шага")
    places = [(place, "<WORK>"), (ROOT, "<REPO>"), (tempfile.gettempdir(), "<TMP>"), (pathlib.Path.home(), "<HOME>")]
    calls = logs.calls(events)
    usage = [event["usage"] for event in events if event.get("usage")]
    result = {
        "files": {name: logs.scrub(body, [key], places)
                  for name, body in (("answer.md", text + "\n"), ("events.jsonl", out), ("session.jsonl", session_text))},
        "meta": {"seconds": seconds, "characters": len(text), "model": VERSIONS["model"]["name"],
                 "tool_calls": len(calls), "tools_used": sorted({call["tool"] for call in calls}),
                 "raw_calls": logs.raw_calls(events),
                 "tokens": {"input": sum(item.get("inputTokens", 0) + item.get("cacheReadTokens", 0) for item in usage),
                            "output": sum(item.get("outputTokens", 0) for item in usage)}},
    }
    reasons = logs.violations(events, str(cwd), [str(home / ".dsh/skills")])
    if variant == "skill" and tree_hash(cwd) != tree_hash(CORPUS):
        reasons.append("агент изменил вики")
    if reasons:
        raise Rejected([logs.scrub(reason, [key], places) for reason in reasons], result)
    return result


def freeze(path, text):
    """Первый запуск записывает настройки прогона, следующие обязаны с ними совпасть."""
    if path.exists() and path.read_text(encoding="utf-8") != text:
        raise BenchError(f"Настройки изменились с начала прогона ({path.name}): выберите другое имя --run")
    path.write_text(text, encoding="utf-8")


def main(variant, name, scenario_ids, repeats):
    key = api_key()
    ready = OV_STORE / "ready.json" if variant.startswith("ov-") else HOMES / variant
    if not ready.exists():
        raise BenchError("Сначала выполните `python -m bench prepare`")
    chosen = select(SUITE)
    if scenario_ids:
        unknown = set(scenario_ids) - {item.id for item in chosen}
        if unknown:
            raise BenchError(f"Нет в наборе: {', '.join(sorted(unknown))}")
        chosen = [item for item in chosen if item.id in scenario_ids]
    runs = ROOT / "runs" / name
    config = runs / "config" / f"{variant}.yml"
    config.parent.mkdir(parents=True, exist_ok=True)
    text = logs.scrub(profile.require(variant), [key], [(ROOT, "<REPO>"), (pathlib.Path.home(), "<HOME>")])
    freeze(config, text)
    freeze(runs / "versions.yaml", (ROOT / "versions.yaml").read_text(encoding="utf-8"))
    before = tree_hash(CORPUS)
    jobs = [(scenario, repeat) for repeat in range(1, repeats + 1) for scenario in chosen]
    lock, failed = threading.Lock(), 0
    with (wiki_server() if variant == "mcp" else contextlib.nullcontext()) as mcp_url:
        session = dsh_session(key, mcp_url)

        def one(job):
            scenario, repeat = job
            try:
                status = answer(runs, variant, scenario, repeat, session)
                good = True
            except BenchError as error:
                status, good = f"ошибка: {error}", False
            with lock:
                print(f"{variant} {scenario.id} {repeat}: {status}", flush=True)
            return good

        with concurrent.futures.ThreadPoolExecutor(VERSIONS["run"]["parallel"]) as pool:
            failed = sum(not good for good in pool.map(one, jobs))
    if tree_hash(CORPUS) != before:
        raise BenchError("Корпус изменился во время прогона")
    return 1 if failed else 0
