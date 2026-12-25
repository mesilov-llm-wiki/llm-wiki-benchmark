"""Сервер OpenViking: эталонное хранилище и отдельная копия на каждую сессию."""
import contextlib
import hashlib
import json
import pathlib
import shutil
import subprocess
import urllib.request

from .common import OV_BIN, OV_STORE, VERSIONS, BenchError, base_env, free_port, run, wait_http

USER = "data/viking/default/user/default"
RESOURCES = "data/viking/default/resources"


def write_config(folder, port):
    ov, embedding = VERSIONS["openviking"], VERSIONS["embedding"]
    config = {
        "embedding": {"dense": {"provider": embedding["provider"], "model": embedding["model"],
                                "api_base": "http://127.0.0.1:11434/v1", "dimension": embedding["dimension"]}},
        # thinking=false — значение по умолчанию в документации, но поставщику glm сервер его не передаёт.
        "vlm": {"provider": "glm", "model": ov["vlm"], "api_base": VERSIONS["model"]["base_url"],
                "api_key": "${ZAI_API_KEY}", "max_concurrent": 4,
                "extra_request_body": {"thinking": {"type": "disabled"}}},
        "storage": {"workspace": str(pathlib.Path(folder, "data"))},
        "server": {"host": "127.0.0.1", "port": port},
    }
    path = pathlib.Path(folder, "ov.conf")
    path.write_text(json.dumps(config, indent=1), encoding="utf-8")
    pathlib.Path(folder, "ovcli.conf").write_text(json.dumps({"url": f"http://127.0.0.1:{port}"}), encoding="utf-8")
    return path


@contextlib.contextmanager
def server(folder, key):
    """Поднимает сервер на хранилище folder/data и отдаёт его адрес."""
    folder = pathlib.Path(folder)
    (folder / "home").mkdir(parents=True, exist_ok=True)
    port = free_port()
    config = write_config(folder, port)
    with open(folder / "server.log", "ab") as log:
        process = subprocess.Popen([str(OV_BIN / "openviking-server"), "--config", str(config)], cwd=folder,
                                   env={**base_env(folder / "home"), "ZAI_API_KEY": key}, stdout=log, stderr=log)
        try:
            url = f"http://127.0.0.1:{port}"
            wait_http(f"{url}/health", alive=lambda: process.poll() is None)
            yield url
        finally:
            process.terminate()
            try:
                process.wait(20)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()


def cli(folder, *args, timeout=None):
    env = {**base_env(pathlib.Path(folder, "home")), "OPENVIKING_CLI_CONFIG_FILE": str(pathlib.Path(folder, "ovcli.conf"))}
    return run([OV_BIN / "ov", *args], cwd=folder, env=env, timeout=timeout)


# Шаблон, который сервер создаёт сам при первом запуске; закреплён вместе с версией сервера.
STOCK = {"memories/soul.md": "1187054573f23111822c322ce89ab7c4cb57f77d98bc2399d5f166da5d27d0c6"}


def foreign_content(folder):
    """Всё, что есть в хранилище помимо загруженного корпуса и шаблонов сервера."""
    folder = pathlib.Path(folder)
    found = [f"ресурс {path.name}" for path in (folder / RESOURCES).iterdir()
             if path.name != "knowledge" and not path.name.startswith(".")]
    for name in ("sessions", "memories", "resources", "skills", "peers"):
        top = folder / USER / name
        for path in top.rglob("*"):
            if path.is_file() and not path.name.startswith("."):
                relative = str(path.relative_to(folder / USER))
                if STOCK.get(relative) != hashlib.sha256(path.read_bytes()).hexdigest():
                    found.append(relative)
    return found


def check_clean(folder, url):
    found = foreign_content(folder)
    with urllib.request.urlopen(f"{url}/api/v1/sessions", timeout=10) as response:
        found += [f"сессия {item}" for item in json.load(response).get("result") or []]
    if found:
        raise BenchError(f"В хранилище OpenViking не только корпус: {found[:5]}")


@contextlib.contextmanager
def session_store(place, key, master=OV_STORE):
    """Копия эталона и сервер на ней; после сессии копия удаляется."""
    folder = pathlib.Path(place)
    folder.mkdir(parents=True)
    # Файлы APFS клонируются, копия почти ничего не стоит.
    shutil.copytree(pathlib.Path(master, "data"), folder / "data")
    try:
        with server(folder, key) as url:
            check_clean(folder, url)
            yield url
    finally:
        shutil.rmtree(folder, ignore_errors=True)
