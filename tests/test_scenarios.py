import pathlib

import pytest
import yaml

from bench.scenarios import prompt, select

SUITE = pathlib.Path(__file__).parents[1] / "work/suite"
IDS = "J01-01 J02-01 J03-01 J04-01 J05-01 J06-01 J07-01 J09-01 J24-01 J26-01 J28-01 J29-01 J30-01 J31-01 J32-02"


def write(folder, name, expected, **extra):
    data = {"id": name, "question": "Вопрос?\n", "now": "2026-12-19T12:00:00Z", "expected": expected, **extra}
    (folder / f"{name}.yaml").write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")


def test_selection_rules(tmp_path):
    folder = tmp_path / "jtbd"
    folder.mkdir()
    write(folder, "J01-01", {"facts": ["факт"], "sources": [], "forbidden": ["нельзя"]})
    write(folder, "J02-01", {"facts": ["факт"], "sources": []}, patch="draft")
    write(folder, "J03-01", {"facts": [], "sources": []})
    write(folder, "J04-01", {"facts": ["факт"], "sources": ["raw/a.md"]})
    assert [item.id for item in select(tmp_path)] == ["J01-01"]


def test_prompt_hides_the_scenario(tmp_path):
    (tmp_path / "jtbd").mkdir()
    write(tmp_path / "jtbd", "J01-01", {"facts": ["секретный факт"], "sources": []})
    assert prompt(select(tmp_path)[0]) == "Сегодня 2026-12-19.\n\nВопрос?"


@pytest.mark.skipif(not SUITE.exists(), reason="нужен prepare")
def test_pinned_suite_matches_the_issue():
    chosen = select(SUITE)
    assert [item.id for item in chosen] == IDS.split()
    assert sum(len(item.facts) for item in chosen) == 23
