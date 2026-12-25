"""Отбор вопросов из llm-wiki-tests."""
import dataclasses
import pathlib

import yaml


@dataclasses.dataclass(frozen=True)
class Scenario:
    id: str
    question: str
    now: str
    facts: tuple
    forbidden: tuple


def select(suite):
    """Сценарии без patch, с фактами и без материалов raw в основаниях."""
    chosen = []
    for path in sorted(pathlib.Path(suite, "jtbd").glob("J*.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        expected = data["expected"]
        if data.get("patch") or not expected.get("facts") or expected.get("sources"):
            continue
        chosen.append(Scenario(data["id"], data["question"].strip(), data["now"],
                               tuple(expected["facts"]), tuple(expected.get("forbidden") or ())))
    return chosen


def prompt(scenario):
    """Всё, что агент узнаёт о сценарии: дата среза и вопрос."""
    return f"Сегодня {scenario.now[:10]}.\n\n{scenario.question}"
