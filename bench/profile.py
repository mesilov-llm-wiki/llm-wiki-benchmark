"""Профили dsh: шаблон на вариант и проверка собранной конфигурации."""
import re
import shutil

from .common import DSH, HOMES, OV_SOURCE, PATCHES, VERSIONS, WORK, BenchError, base_env, run

PROFILE = "bench"
FILES = {"tool-bash", "tool-fs", "tool-fs-search", "tool-jobs"}
FORBIDDEN = {"web", "tool-web", "web-search-deepseek", "web-deepseek-api", "web-fetch-http", "tool-agent-team",
             "tool-subagent", "tool-subagent-fork", "tool-subagent-control", "tool-workflow", "tool-plugin-manager"}
ACCESS = {"skill": None, "mcp": "wiki-mcp", "ov-plugin": "openviking-memory-runtime", "ov-mcp": "openviking-mcp"}
# Префикс инструментов, которые обязаны быть у агента с первого шага.
TOOLS = {"skill": "", "mcp": "mcp__wiki__", "ov-plugin": "mcp__openviking__", "ov-mcp": "mcp__ov-mcp-server__"}


def patches(variant):
    names = ["common"]
    if variant != "skill":
        names.append("no-files")
    if variant in ("mcp", "ov-mcp"):
        names.append(variant)
    return [arg for name in names for arg in ("--patch", str(PATCHES / f"{name}.yml"))]


def env(home, key="", **extra):
    return {**base_env(home), "DSH_HOME": str(home / ".dsh"), "ZAI_API_KEY": key, **extra}


def build(variant):
    """Готовит домашний каталог варианта; сессии получают его копии."""
    home = HOMES / variant
    shutil.rmtree(home, ignore_errors=True)
    (home / ".dsh").mkdir(parents=True)
    cwd = WORK / "empty"
    cwd.mkdir(exist_ok=True)
    run([DSH, PROFILE, "--from-default-profile", "headless", "--dump-config"], cwd=cwd, env=env(home))
    if variant == "ov-plugin":
        run([DSH, "plugin", "--profile", PROFILE, "add",
             f"@openviking/dsh-memory-plugin@{VERSIONS['openviking']['plugin']}"], cwd=cwd, env=env(home))
    if variant == "ov-mcp":
        shutil.copytree(OV_SOURCE / "agent-plugins/skills", home / ".dsh/skills")


def dump(variant):
    return run([DSH, PROFILE, *patches(variant), "--dump-config"], cwd=WORK / "empty",
               env=env(HOMES / variant, BENCH_MCP_URL="http://127.0.0.1:1/mcp"))


def entries(text):
    """{id: включён ли} из вывода --dump-config."""
    found = {}
    for block in re.split(r"(?m)^- (?=id: )", text)[1:]:
        name = block.split("\n", 1)[0].removeprefix("id: ").strip()
        found[name] = not re.search(r"(?m)^  disabled: true\s*$", block)
    return found


def check_config(variant, text):
    """Расхождения конфигурации с описанием варианта; пустой список — всё верно."""
    enabled = {name for name, on in entries(text).items() if on}
    problems = [f"включено лишнее: {name}" for name in sorted(FORBIDDEN & enabled)]
    if variant == "skill":
        problems += [f"выключено нужное: {name}" for name in sorted({"tool-bash", "tool-fs"} - enabled)]
    else:
        problems += [f"доступ к файлам: {name}" for name in sorted(FILES & enabled)]
    for other, name in ACCESS.items():
        if name and (name in enabled) != (other == variant):
            problems.append(f"{name}: {'нет в своём' if other == variant else 'есть в чужом'} варианте")
    model = VERSIONS["model"]
    problems += [f"нет в конфигурации: {value}" for value in (f"model: {model['name']}", model["base_url"],
                                                              f"reasoning: {model['reasoning']}") if value not in text]
    return problems


def require(variant):
    text = dump(variant)
    problems = check_config(variant, text)
    if problems:
        raise BenchError(f"Конфигурация {variant} не подходит: " + "; ".join(problems))
    return text
