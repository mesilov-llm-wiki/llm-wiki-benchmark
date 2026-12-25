"""Проверка результатов перед коммитом."""
from .common import ROOT, api_key
from .logs import findings


def main(root=ROOT, folders=("runs", "locks", "patches", "docs")):
    secrets, bad = [api_key()], 0
    for folder in folders:
        for path in sorted((root / folder).rglob("*")):
            if path.is_file():
                for problem in findings(path.read_text(encoding="utf-8", errors="replace"), secrets):
                    bad += 1
                    print(f"{path.relative_to(root)}: {problem}")
    print("Найдено проблем: %d" % bad)
    return 1 if bad else 0
