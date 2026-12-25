"""Скачивает закреплённые версии, собирает корпус и эталон OpenViking."""
import json
import pathlib
import shutil
import sys
import time
import urllib.request

from . import openviking, profile
from .common import (CORPUS, DSH, OV_BIN, OV_SOURCE, OV_STORE, ROOT, SKILL_CORPUS, SUITE, VARIANTS, VERSIONS, WORK,
                     BenchError, api_key, run, tree_hash)

LOCKS = ROOT / "locks"


def step(text):
    print(f"• {text}", flush=True)


def checkout(repository, ref, folder):
    if not (folder / ".git").exists():
        run(["git", "clone", "-q", repository, folder])
    run(["git", "-C", folder, "checkout", "-q", ref])


def tools():
    if not DSH.exists():
        step("dsh")
        folder = WORK / "dsh"
        folder.mkdir(parents=True, exist_ok=True)
        for name in ("package.json", "package-lock.json"):
            shutil.copy(LOCKS / "dsh" / name, folder / name)
        run(["npm", "ci"], cwd=folder)
    if not (OV_BIN / "openviking-server").exists():
        step("сервер OpenViking")
        run(["uv", "venv", "-q", "--python", "3.12", WORK / "ov"])
        run(["uv", "pip", "install", "-q", "--python", OV_BIN / "python", "-r", LOCKS / "openviking.txt"])


def embedding():
    wanted = VERSIONS["embedding"]
    try:
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=5) as response:
            models = json.load(response)["models"]
    except OSError as error:
        raise BenchError("Ollama не запущена: выполните `ollama serve` в другом окне") from error
    found = [item for item in models if item["name"].split(":")[0] == wanted["model"]]
    if not found:
        raise BenchError(f"Нет модели: выполните `ollama pull {wanted['model']}`")
    if not found[0]["digest"].startswith(wanted["id"]):
        raise BenchError(f"{wanted['model']}: ожидалась версия {wanted['id']}, есть {found[0]['digest'][:12]}")


def corpus():
    step("корпус")
    wiki, skill = WORK / "wiki-src", WORK / "skill-src"
    checkout(VERSIONS["suite"]["repository"], VERSIONS["suite"]["commit"], SUITE)
    checkout(VERSIONS["wiki"]["repository"], VERSIONS["wiki"]["commit"], wiki)
    checkout(VERSIONS["skill"]["repository"], VERSIONS["skill"]["tag"], skill)
    checkout(VERSIONS["openviking"]["repository"], VERSIONS["openviking"]["tag"], OV_SOURCE)
    if not CORPUS.exists():
        run([sys.executable, SUITE / "scripts/suite.py", "prepare", "baseline", "--wiki", wiki, "--out", CORPUS])
    if not SKILL_CORPUS.exists():
        shutil.copytree(CORPUS, SKILL_CORPUS)
        run([sys.executable, skill / "scripts/install.py", SKILL_CORPUS, "--agent", "dsh"])
        # Варианту нужен только навык чтения.
        for path in (SKILL_CORPUS / ".agents/skills").iterdir():
            if path.name != "wiki-query":
                shutil.rmtree(path)
    if tree_hash(CORPUS) != tree_hash(SKILL_CORPUS):
        raise BenchError("Установка навыка изменила корпус")


def wait_loaded(url, hours=2):
    """Ждёт конца загрузки. `ov wait` не подходит: он сдаётся примерно через минуту."""
    deadline = time.monotonic() + hours * 3600
    while time.monotonic() < deadline:
        with urllib.request.urlopen(f"{url}/api/v1/tasks", timeout=30) as response:
            tasks = [task for task in json.load(response)["result"] if task["task_type"] == "add_resource"]
        if tasks and all(task["status"] in ("completed", "failed", "cancelled") for task in tasks):
            return tasks
        time.sleep(5)
    raise BenchError(f"OpenViking не закончил загрузку за {hours} ч")


def store(key):
    if (OV_STORE / "ready.json").exists():
        return
    step("индексация корпуса в OpenViking, это надолго")
    # Прерванная загрузка продолжается: очередь сервера хранится на диске.
    fresh = not (OV_STORE / "data").exists()
    if fresh:
        shutil.copytree(CORPUS / "knowledge", OV_STORE / "knowledge")
    expected = sum(1 for path in (OV_STORE / "knowledge").rglob("*") if path.is_file())
    with openviking.server(OV_STORE, key) as url:
        if fresh:
            openviking.cli(OV_STORE, "language", "en")
            openviking.cli(OV_STORE, "add-resource", "./knowledge", "--to", "viking://resources/knowledge")
        tasks = wait_loaded(url)
        openviking.check_clean(OV_STORE, url)
    if len(tasks) != 1 or tasks[0]["status"] != "completed":
        raise BenchError(f"Загрузка не завершена: {[(task['status'], task.get('error')) for task in tasks]}")
    result = tasks[0]["result"]
    if result.get("errors") or result["meta"]["file_count"] != expected:
        raise BenchError(f"Загружено {result['meta']['file_count']} файлов из {expected}, ошибки: {result.get('errors')}")
    (OV_STORE / "ready.json").write_text(json.dumps({"files": expected, "corpus": tree_hash(CORPUS)}))


def main():
    key = api_key()
    WORK.mkdir(exist_ok=True)
    tools()
    embedding()
    corpus()
    step("образ MCP-сервера")
    run(["docker", "pull", "-q", VERSIONS["mcp"]["image"]])
    step("профили dsh")
    for variant in VARIANTS:
        profile.build(variant)
        profile.require(variant)
    store(key)
    step("готово")
