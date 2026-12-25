"""Пересмотр отклонённых ответов по текущему правилу журнала."""
import yaml

from . import logs
from .run import dump_yaml

WORK = "/nonexistent/<WORK>"


def valid(folder):
    text = (folder / "events.jsonl").read_text(encoding="utf-8").replace("<WORK>", WORK)
    text = text.replace("<TMP>", "/var/folders/TMP")
    changed = "агент изменил вики" in yaml.safe_load((folder / "meta.yaml").read_text(encoding="utf-8"))["rejected"]
    return not changed and not logs.violations(logs.parse(text), f"{WORK}/wiki", [f"{WORK}/home/.dsh/skills"])


def main(runs):
    """Первый годный ответ занимает своё место, полученные после него уходят в superseded/."""
    groups = {}
    for meta in sorted((runs / "rejected").glob("*/*/*/meta.yaml")):
        repeat, number = meta.parent.name.split("-")
        groups.setdefault((meta.parent.parent, repeat), []).append((int(number), meta.parent))
    for (place, repeat), items in sorted(groups.items()):
        items = [folder for _, folder in sorted(items)]
        first = next((index for index, folder in enumerate(items) if valid(folder)), None)
        if first is None:
            continue
        part = place.relative_to(runs / "rejected")
        target, spare = runs / "answers" / part / repeat, runs / "superseded" / part
        spare.mkdir(parents=True, exist_ok=True)
        target.parent.mkdir(parents=True, exist_ok=True)
        for folder in items[first + 1:]:
            folder.rename(spare / folder.name)
        if target.exists():
            target.rename(spare / f"{repeat}-retry")
        path = items[first] / "meta.yaml"
        meta = yaml.safe_load(path.read_text(encoding="utf-8"))
        meta["first_verdict"], meta["rejected"] = meta["rejected"], first
        path.write_text(dump_yaml(meta), encoding="utf-8")
        items[first].rename(target)
        print(f"{part} {repeat}: возвращён {items[first].name}")
    return 0
