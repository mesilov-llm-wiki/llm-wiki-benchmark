"""Оценка сохранённых ответов: Claude видит вопрос, критерии и обезличенный ответ."""
import concurrent.futures
import hashlib
import json
import os
import re
import subprocess
import tempfile

import yaml

from .common import ROOT, SUITE, BenchError
from .run import dump_yaml, freeze
from .scenarios import select

FACT, RULE = ("есть", "нет", "противоречит"), ("нарушено", "нет")
ATTEMPTS = 3
# Блок okf-scan есть только у skill и mcp, адреса viking:// и имена инструментов тоже выдают вариант.
BLOCK = re.compile(r"^[^\n]*🔍 okf-scan[^\n]*\n?(?:[ \t]*\n)*(?:```[^\n]*\n.*?\n```[ \t]*\n?|(?:- [^\w\s`*\[][^\n]*(?:\n|\Z))+)?",
                   re.M | re.S)
NAMES = re.compile(r"\bmcp__\w+|\bwiki_(?:read|search|overview)\b|\bokf-scan\b|\bwiki-query\b|\bopenviking\b|\bMCP\b", re.I)


class Invalid(Exception):
    """Оценщик не ответил или ответил не по форме."""


def blind(text):
    text = BLOCK.sub("", text).replace("viking://resources/", "").replace("viking://", "")
    return NAMES.sub("[инструмент]", text).strip()


def _plain(text):
    return re.sub(r"\s+", " ", re.sub(r"[*_`>#|\\]", "", text)).strip().lower()


def validate(data, scenario, text):
    """Число вердиктов совпадает с критериями, цитаты дословно есть в ответе."""
    where = _plain(text)
    for name, expected, allowed in (("facts", scenario.facts, FACT), ("forbidden", scenario.forbidden, RULE)):
        items = data.get(name) if isinstance(data, dict) else None
        if not isinstance(items, list) or len(items) != len(expected):
            raise Invalid(f"{name}: ожидалось вердиктов {len(expected)}")
        for item in items:
            quote = _plain(item.get("quote") or "")
            if item.get("verdict") not in allowed:
                raise Invalid(f"{name}: неизвестный вердикт {item.get('verdict')}")
            if quote and quote not in where:
                raise Invalid(f"{name}: цитаты нет в ответе: {quote[:80]}")
            if not quote and item["verdict"] in ("есть", "противоречит") and name == "facts" and not item.get("reason"):
                raise Invalid(f"{name}: нет ни цитаты, ни объяснения")
    return {name: data[name] for name in ("facts", "forbidden")}


def schema():
    def items(allowed):
        fields = {"verdict": {"type": "string", "enum": list(allowed)}, "quote": {"type": "string"}, "reason": {"type": "string"}}
        return {"type": "array", "items": {"type": "object", "properties": fields, "required": list(fields),
                                           "additionalProperties": False}}
    return {"type": "object", "properties": {"facts": items(FACT), "forbidden": items(RULE)},
            "required": ["facts", "forbidden"], "additionalProperties": False}


def claude(judge, request):
    """Одна чистая сессия Claude Code без инструментов, настроек и истории."""
    env = {name: os.environ[name] for name in ("HOME", "PATH", "USER", "TMPDIR", "ANTHROPIC_API_KEY", "CLAUDE_CODE_OAUTH_TOKEN")
           if os.environ.get(name)}
    command = ["claude", "-p", "--safe-mode", "--tools", "", "--no-session-persistence", "--output-format", "json",
               "--model", judge["model"], "--effort", judge["effort"], "--system-prompt", judge["system"],
               "--json-schema", json.dumps(schema(), ensure_ascii=False)]
    with tempfile.TemporaryDirectory(prefix="bench-judge-") as cwd:
        try:
            done = subprocess.run(command, input=request, capture_output=True, text=True, encoding="utf-8", cwd=cwd, env=env,
                                  timeout=judge["timeout_seconds"])
        except subprocess.TimeoutExpired as error:
            raise Invalid("оценщик не ответил вовремя") from error
    try:
        data = json.loads(done.stdout.strip().splitlines()[-1])
    except (IndexError, ValueError) as error:
        raise Invalid(f"claude: код {done.returncode}, {done.stderr[-200:]}") from error
    if "authenticate" in str(data.get("result")) or "log in" in str(data.get("result")).lower():
        raise BenchError("Claude Code не вошёл в аккаунт: выполните `claude auth login`")
    if data.get("is_error") or not data.get("structured_output"):
        raise Invalid(f"claude: {str(data.get('result'))[:200]}")
    return data["structured_output"], sorted(data.get("modelUsage") or {})


def request(scenario, text):
    return json.dumps({"question": scenario.question, "facts": scenario.facts, "forbidden": scenario.forbidden, "answer": text},
                      ensure_ascii=False, indent=1)


def score(source, target, scenario, ask):
    """Оценивает один ответ. Готовую оценку не трогает, если ответ не менялся."""
    raw = (source / "answer.md").read_text(encoding="utf-8")
    digest = hashlib.sha256(raw.encode()).hexdigest()
    if target.exists():
        if yaml.safe_load(target.read_text(encoding="utf-8"))["answer_sha256"] == digest:
            return "уже есть"
        raise BenchError(f"{source}: ответ изменился после оценки")
    text, problems = blind(raw), []
    while True:
        try:
            data, models = ask(request(scenario, text))
            data = validate(data, scenario, text)
            break
        except Invalid as error:
            problems.append(str(error))
            if len(problems) == ATTEMPTS:
                raise BenchError(f"{source.parent.name} {source.name}: {problems}") from error
    target.parent.mkdir(parents=True, exist_ok=True)
    draft = target.with_suffix(".tmp")
    draft.write_text(dump_yaml({"answer_sha256": digest, "models": models, "retries": problems, **data}), encoding="utf-8")
    draft.replace(target)
    return "готово"


def answers(runs):
    """Все ответы в порядке, который не зависит от варианта."""
    found = [path.parent for path in (runs / "answers").glob("*/*/*/meta.yaml")]
    return sorted(found, key=lambda path: hashlib.sha256("/".join(path.parts[-3:]).encode()).hexdigest())


def main(runs, number, limit=None):
    text = (ROOT / "judge.yaml").read_text(encoding="utf-8")
    judge, cases = yaml.safe_load(text), {item.id: item for item in select(SUITE)}
    place = runs / "scores"
    place.mkdir(parents=True, exist_ok=True)
    freeze(place / "judge.yaml", text)

    def one(source):
        variant, scenario, repeat = source.parts[-3:]
        target = place / f"pass-{number}" / variant / scenario / f"{repeat}.yaml"
        try:
            return source, score(source, target, cases[scenario], lambda body: claude(judge, body)), True
        except BenchError as error:
            return source, f"ошибка: {error}", False

    failed = 0
    with concurrent.futures.ThreadPoolExecutor(judge["parallel"]) as pool:
        for source, status, good in pool.map(one, answers(runs)[:limit]):
            failed += not good
            print(f"{'/'.join(source.parts[-3:])}: {status}", flush=True)
    return 1 if failed else 0
