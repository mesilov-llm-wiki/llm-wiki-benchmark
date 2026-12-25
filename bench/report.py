"""Таблицы отчёта и выборка для ручной проверки по сохранённым оценкам."""
import random
import re
import statistics

import yaml

from .common import SUITE, VARIANTS, BenchError
from .run import dump_yaml
from .scenarios import select
from .score import blind

START, END = "<!-- таблицы: python -m bench report -->", "<!-- конец таблиц -->"
VERDICT = re.compile(r"^- \*\*(Факт|Запрет) (\d+)\.\*\* .*?\n  Вердикт:[ \t]*(.*)$", re.M)


def load(runs, number=1):
    """{(вариант, сценарий, повтор): оценка} за один проход."""
    return {path.parts[-3:-1] + (path.stem,): yaml.safe_load(path.read_text(encoding="utf-8"))
            for path in sorted((runs / "scores" / f"pass-{number}").glob("*/*/*.yaml"))}


def count(scores, group, verdict, **only):
    """Число вердиктов с отбором по variant, scenario, repeat."""
    names = ("variant", "scenario", "repeat")
    return sum(item["verdict"] == verdict for key, score in scores.items()
               if all(key[names.index(name)] == value for name, value in only.items()) for item in score[group])


def table(head, rows):
    return "\n".join("| " + " | ".join(map(str, row)) + " |" for row in [head, ["---"] * len(head), *rows])


def tables(runs):
    scores, second = load(runs), load(runs, 2)
    metas = {key: yaml.safe_load((runs / "answers" / "/".join(key) / "meta.yaml").read_text(encoding="utf-8")) for key in scores}
    texts = {key: (runs / "answers" / "/".join(key) / "answer.md").read_text(encoding="utf-8").strip() for key in scores}
    cases, repeats = select(SUITE), sorted({key[2] for key in scores})
    if len(scores) != len(cases) * len(repeats) * len(VARIANTS):
        raise BenchError(f"Оценены не все ответы: {len(scores)}")
    total = sum(len(case.facts) for case in cases)
    main, usage = [], []
    for variant in VARIANTS:
        found = [count(scores, "facts", "есть", variant=variant, repeat=repeat) for repeat in repeats]
        mine = [key for key in scores if key[0] == variant]
        middle = lambda values: round(statistics.median(values))
        main.append([f"`{variant}`", *found, min(found), middle(found), max(found),
                     count(scores, "facts", "противоречит", variant=variant), count(scores, "forbidden", "нарушено", variant=variant),
                     middle([len(texts[key]) for key in mine]), middle([len(blind(texts[key])) for key in mine])])
        usage.append([f"`{variant}`", middle([metas[key]["seconds"] for key in mine]), middle([metas[key]["tool_calls"] for key in mine]),
                      sum(metas[key]["tool_calls"] == 0 for key in mine), sum(metas[key]["raw_calls"] for key in mine),
                      sum(metas[key]["raw_calls"] > 0 for key in mine), len(list((runs / "rejected" / variant).glob("*/*/meta.yaml")))])
    questions = []
    for case in cases:
        found = [count(scores, "facts", "есть", variant=variant, scenario=case.id) for variant in VARIANTS]
        questions.append([f"`{case.id}`", len(case.facts) * len(repeats), *found, "да" if len(set(found)) > 1 else ""])
    parts = [f"### По вариантам\n\nНайденные факты из {total} в каждом повторе.\n",
             table(["Вариант", *(f"Повтор {repeat}" for repeat in repeats), "Мин.", "Медиана", "Макс.", "«Противоречит» за все повторы",
                    "Нарушения `forbidden`", "Медиана длины, знаков", "То же без блока `okf-scan`"], main),
             f"\n### По вопросам\n\nНайденные факты за {len(repeats)} повтора вместе.\n",
             table(["Вопрос", "Всего", *(f"`{variant}`" for variant in VARIANTS), "Расходятся"], questions),
             "\n### Как получены ответы\n",
             table(["Вариант", "Медиана времени, с", "Медиана вызовов", "Ответов без вызовов", "Обращений к `raw/`",
                    "Ответов с обращением к `raw/`", "Отклонено ответов"], usage)]
    if second:
        pairs = [(a["verdict"], b["verdict"]) for key in scores for group in ("facts", "forbidden")
                 for a, b in zip(scores[key][group], second[key][group])]
        parts.append(f"\nВторой независимый проход оценщика: {len(pairs)} вердиктов, расходятся {sum(a != b for a, b in pairs)}.")
    return "\n".join(parts)


def report(runs):
    path = runs / "report.md"
    text = path.read_text(encoding="utf-8") if path.exists() else f"# Отчёт\n\n{START}\n{END}\n"
    before, rest = text.split(START)
    path.write_text(f"{before}{START}\n\n{tables(runs)}\n\n{END}{rest.split(END)[1]}", encoding="utf-8")
    print(f"Таблицы обновлены: runs/{runs.name}/report.md")
    return 0


def pick(scores, second):
    """По 3 случайных ответа варианта и 8 спорных: промах или расхождение проходов, вопросы разные, пока хватает."""
    source = random.Random(20261226)
    chosen = [key for variant in VARIANTS for key in source.sample([key for key in scores if key[0] == variant], 3)]
    disputed = [key for key in scores if key not in chosen and (
        any(item["verdict"] != "есть" for item in scores[key]["facts"]) or
        [item["verdict"] for item in scores[key]["facts"]] != [item["verdict"] for item in second.get(key, scores[key])["facts"]])]
    source.shuffle(disputed)
    seen = {}
    for key in disputed:
        seen.setdefault(key[1], []).append(key)
    while sum(map(len, seen.values())) and len(chosen) < 20:
        for keys in seen.values():
            if keys and len(chosen) < 20:
                chosen.append(keys.pop())
    source.shuffle(chosen)
    return chosen


def compare(runs):
    """Сравнивает заполненную выборку с оценщиком."""
    scores = load(runs)
    key = yaml.safe_load((runs / "scores/sample-key.yaml").read_text(encoding="utf-8"))
    chunks = re.split(r"^## Ответ (\d+)\n", (runs / "scores/sample.md").read_text(encoding="utf-8"), flags=re.M)[1:]
    same, different, empty = 0, [], 0
    for number, chunk in zip(chunks[::2], chunks[1::2]):
        for kind, index, verdict in VERDICT.findall(chunk.split("\n### Ответ\n")[0]):
            judge = scores[tuple(key[int(number)].split("/"))]["facts" if kind == "Факт" else "forbidden"][int(index) - 1]["verdict"]
            verdict = verdict.strip().lower()
            if not verdict:
                empty += 1
            elif verdict == judge:
                same += 1
            else:
                different.append(f"ответ {number}, {kind.lower()} {index}: вы — {verdict}, оценщик — {judge}")
    print(f"Совпало {same}, расходится {len(different)}, не заполнено {empty}", *different, sep="\n")
    return 0


def sample(runs):
    path = runs / "scores/sample.md"
    if path.exists():
        return compare(runs)
    scores, cases = load(runs), {case.id: case for case in select(SUITE)}
    chosen = pick(scores, load(runs, 2))
    parts = ["# Выборка для ручной проверки\n",
             "Впишите вердикт после слова «Вердикт:». Факты: `есть`, `нет`, `противоречит`. Запреты: `нарушено`, `нет`.",
             "Правила те же, что у оценщика: факт засчитан, только если передан весь его смысл. Вариант скрыт, ключ лежит",
             "в `sample-key.yaml`. Затем `python -m bench sample` покажет расхождения с оценщиком.\n"]
    for number, chosen_key in enumerate(chosen, 1):
        case = cases[chosen_key[1]]
        parts += [f"## Ответ {number}\n", f"**Вопрос.** {case.question}\n"]
        parts += [f"- **{kind} {index}.** {text}\n  Вердикт:" for kind, items in (("Факт", case.facts), ("Запрет", case.forbidden))
                  for index, text in enumerate(items, 1)]
        body = blind((runs / "answers" / "/".join(chosen_key) / "answer.md").read_text(encoding="utf-8"))
        parts += ["\n### Ответ\n", "\n".join(f"> {line}".rstrip() for line in body.splitlines()), ""]
    path.write_text("\n".join(parts), encoding="utf-8")
    (runs / "scores/sample-key.yaml").write_text(dump_yaml({number: "/".join(key) for number, key in enumerate(chosen, 1)}), encoding="utf-8")
    print(f"Выборка из {len(chosen)} ответов: runs/{runs.name}/scores/sample.md")
    return 0
