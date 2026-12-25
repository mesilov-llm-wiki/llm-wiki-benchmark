"""Чтение и очистка журналов сессии."""
import json
import os
import re

SYSTEM_ROOTS = ("Users", "home", "etc", "private", "var", "tmp", "opt", "root", "Applications",
                "System", "Library", "Volumes", "usr")
ABSOLUTE = re.compile(r"(?<![\w.:/-])/(?:%s)(?:/[^\s'\"`;|&<>(),]*)?(?![\w-])" % "|".join(SYSTEM_ROOTS))
HOME = re.compile(r"(?<![\w/])~/|\$\{?HOME\b")
PARENT = re.compile(r"(?:^|[\s'\"=])(\.\./[^\s'\"]*)")
NETWORK = re.compile(r"(?:^|[|;&(]\s*|\s)(?:curl|wget|ssh|scp|nc|telnet)\s|urllib|\brequests\.|\bsocket\b|http\.client")
SAFE = ("/usr/bin/", "/usr/bin", "/usr/local/bin/")
# Загрузка в OpenViking извне: сервер прочитал бы диск или сеть за агента.
IMPORTS = ("__add_resource", "__add_skill", "__invoke_mcp_tool")
SECRET = re.compile(r"\b[0-9a-f]{32}\.[A-Za-z0-9]{16}\b|\bsk-[A-Za-z0-9_-]{20,}|\bgh[pousr]_[A-Za-z0-9]{30,}")
LOCAL_PATH = re.compile(r"(?<!>)/Users/[A-Za-z0-9._-]+|(?<![>\w])/home/[A-Za-z0-9._-]+|/private/var/folders/(?!\.\.\.)\S+")


# Длинный список файлов dsh сам кладёт во временный каталог и сообщает агенту путь.
SPILL = re.compile(r"stored at: (/\S*/dsh-spill-\S+\.txt)")
OVERWRITE = re.compile(r"(?<!>)>\s*['\"]?$")
TMP = os.path.realpath("/tmp") + os.sep


def parse(text):
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def calls(events):
    return [event for event in events if event.get("type") == "tool_call"]


def final(events):
    """Текст ответа, если ход завершён штатно; иначе None."""
    for event in reversed(events):
        if event.get("type") == "final":
            done = (event.get("reason") or {}).get("kind") == "completed"
            return (event.get("text") or "").strip() or None if done else None
    return None


def _strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from _strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from _strings(item)


def violations(events, cwd, allowed=()):
    """Обращения мимо способа доступа: чужие пути, сеть, импорт в OpenViking.

    Собственные временные файлы разрешены: список, который dsh сохранил для этой сессии,
    и файл в /tmp, который сессия сначала записала сама.
    """
    roots = [os.path.realpath(path) for path in (cwd, *allowed)]

    def inside(path):
        real = os.path.realpath(path)
        return any(real == root or real.startswith(root + os.sep) for root in roots)

    found, own = [], set()
    for call in events:
        if call.get("type") == "tool_result":
            own.update(os.path.realpath(path) for text in _strings(call.get("result")) for path in SPILL.findall(text))
        if call.get("type") != "tool_call":
            continue
        tool, data = call["tool"], call.get("input") or {}
        if tool.endswith(IMPORTS):
            found.append(f"{tool}: импорт в хранилище")
        if tool.startswith("mcp__"):
            continue
        command = data.get("command") if isinstance(data, dict) else None
        if isinstance(command, str):
            if NETWORK.search(command):
                found.append(f"{tool}: сеть: {command[:200]}")
            if HOME.search(command):
                found.append(f"{tool}: домашний каталог: {command[:200]}")
            if not re.search(r"\bcd\s", command):
                found += [f"{tool}: путь {path}" for path in PARENT.findall(command)
                          if not inside(os.path.join(cwd, path))]
            paths = []
            for match in ABSOLUTE.finditer(command):
                real = os.path.realpath(match.group())
                if OVERWRITE.search(command[:match.start()]) and real.startswith(TMP):
                    own.add(real)
                if real not in own:
                    paths.append(match.group())
        else:
            paths = []
            for key in ("path", "file_path", "cwd", "directory"):
                value = data.get(key) if isinstance(data, dict) else None
                if isinstance(value, str) and os.path.realpath(value) not in own:
                    paths.append(os.path.join(cwd, value))
        found += [f"{tool}: путь {path}" for path in paths
                  if not path.startswith(SAFE) and not inside(path)]
    return found


def raw_calls(events):
    """Сколько вызовов инструментов обращалось к raw/."""
    return sum(any(re.search(r"(?<![\w])raw(?:/|$)", text) for text in _strings(call.get("input")))
               for call in calls(events))


def scrub(text, secrets, replacements):
    """Убирает ключи и локальные пути. replacements: [(путь, метка)], длинные пути первыми."""
    for secret in secrets:
        if secret:
            text = text.replace(secret, "<SECRET>")
    pairs = []
    for path, label in replacements:
        for form in {str(path), os.path.realpath(path)}:
            # dsh называет каталоги сессий путём, где / заменён на дефис.
            pairs += [(form, label), (form.strip("/").replace("/", "-").replace(".", "-"), label)]
            pairs.append((form.strip("/").replace("/", "-"), label))
    for form, label in sorted(set(pairs), key=lambda pair: -len(pair[0])):
        text = text.replace(form, label)
    return text


def findings(text, secrets):
    """Что нельзя коммитить: ключи и локальные пути."""
    found = ["значение ключа" for secret in secrets if secret and secret in text]
    found += [f"похоже на ключ: {match.group()[:6]}…" for match in SECRET.finditer(text)]
    found += [f"локальный путь: {path}" for path in sorted(set(LOCAL_PATH.findall(text)))]
    return found
