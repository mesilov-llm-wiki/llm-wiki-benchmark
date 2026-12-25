"""Пути, версии, ключ и мелкие помощники."""
import hashlib
import os
import pathlib
import socket
import subprocess
import time
import urllib.request

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
WORK = ROOT / "work"
PATCHES = ROOT / "patches"
VERSIONS = yaml.safe_load((ROOT / "versions.yaml").read_text(encoding="utf-8"))
KEY_FILE = pathlib.Path("~/.config/llm-wiki-benchmark/env").expanduser()
VARIANTS = ("skill", "mcp", "ov-plugin", "ov-mcp")

DSH = WORK / "dsh/node_modules/.bin/dsh"
SUITE = WORK / "suite"
CORPUS = WORK / "corpus"
SKILL_CORPUS = WORK / "corpus-skill"
OV_BIN = WORK / "ov/bin"
OV_SOURCE = WORK / "ov-src"
OV_STORE = WORK / "ov-store"
HOMES = WORK / "homes"


class BenchError(Exception):
    """Понятная ошибка для пользователя, без трассировки."""


def api_key():
    key = os.environ.get("ZAI_API_KEY", "")
    if not key and KEY_FILE.exists():
        for line in KEY_FILE.read_text(encoding="utf-8").splitlines():
            if line.startswith("ZAI_API_KEY="):
                key = line.split("=", 1)[1].strip().strip("'\"")
    if not key:
        raise BenchError(f"Нет ключа z.ai: задайте ZAI_API_KEY или строку ZAI_API_KEY=… в {KEY_FILE}")
    half = len(key) // 2
    if key[:half] == key[half:]:
        raise BenchError(f"Ключ z.ai записан дважды подряд, оставьте одну копию: {KEY_FILE}")
    return key


def run(args, **options):
    """Запускает команду, при ошибке показывает конец её вывода."""
    done = subprocess.run([str(arg) for arg in args], capture_output=True, text=True, **options)
    if done.returncode:
        raise BenchError(f"{args[0]} завершился с кодом {done.returncode}:\n{(done.stdout + done.stderr)[-2000:]}")
    return done.stdout


def base_env(home):
    """Окружение без переменных владельца: только путь, язык и свой HOME."""
    env = {name: os.environ[name] for name in ("PATH", "TMPDIR", "USER", "SHELL") if name in os.environ}
    env["PATH"] = f"{ROOT / '.venv/bin'}{os.pathsep}{env['PATH']}"
    env.update(HOME=str(home), LANG="en_US.UTF-8", LC_ALL="en_US.UTF-8", PYTHONDONTWRITEBYTECODE="1")
    return env


def free_port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def wait_http(url, seconds=60, alive=lambda: True):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline and alive():
        try:
            with urllib.request.urlopen(url, timeout=3) as response:
                return response.read()
        except OSError:
            time.sleep(0.3)
    raise BenchError(f"Сервер не ответил: {url}")


def tree_hash(root, names=("index.md", "knowledge", "raw")):
    """Контрольная сумма корпуса: пути и содержимое."""
    total = hashlib.sha256()
    for name in names:
        top = pathlib.Path(root, name)
        files = [top] if top.is_file() else sorted(path for path in top.rglob("*") if path.is_file())
        for path in files:
            total.update(str(path.relative_to(root)).encode() + b"\0")
            total.update(hashlib.sha256(path.read_bytes()).digest())
    return total.hexdigest()
