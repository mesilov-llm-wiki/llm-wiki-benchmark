import pytest

from bench.common import BenchError
from bench.scenarios import Scenario
from bench.score import Invalid, blind, score, validate

CASE = Scenario("J01-01", "Вопрос?", "2026-12-19", ("CTR 2%",), ("Подмена",))
GOOD = {"facts": [{"verdict": "есть", "quote": "CTR равен 2%", "reason": "да"}],
        "forbidden": [{"verdict": "нет", "quote": "", "reason": "нет"}]}


def test_blind_removes_what_reveals_the_variant():
    block = "🔍 okf-scan: 2 статьи · ⚪ 2\n\n- ⚪ metrics — не проверена\n- ⚪ roi — не проверена\n"
    assert blind(f"Начало\n\n{block}\n- Пункт ответа\nКонец") == "Начало\n\n\n- Пункт ответа\nКонец"
    code = "🔍 okf-scan: 1 статья\n\n```text\nknowledge/a.md [Page]\n```\n"
    assert blind(f"Начало\n{code}Конец") == "Начало\nКонец"
    assert blind("🔍 okf-scan: ⚪ metrics не проверена\n\nСтраница") == "Страница"
    assert blind("viking://resources/knowledge/a.md через wiki_read") == "knowledge/a.md через [инструмент]"


def test_validate_checks_form_and_quotes():
    assert validate(GOOD, CASE, "Итог: **CTR** равен  2%.") == GOOD
    with pytest.raises(Invalid):
        validate(GOOD, CASE, "CTR равен 3%")
    with pytest.raises(Invalid):
        validate({**GOOD, "facts": []}, CASE, "CTR равен 2%")
    with pytest.raises(Invalid):
        validate({**GOOD, "facts": [{"verdict": "да", "quote": "", "reason": ""}]}, CASE, "")


def test_score_is_kept_and_bad_replies_are_asked_again(tmp_path):
    source, target, replies = tmp_path / "skill/J01-01/1", tmp_path / "s/1.yaml", [{}, GOOD]
    source.mkdir(parents=True)
    (source / "answer.md").write_text("CTR равен 2%")
    seen = []

    def ask(body):
        seen.append(body)
        return replies.pop(0), ["m"]

    assert score(source, target, CASE, ask) == "готово"
    assert "skill" not in seen[0]
    assert score(source, target, CASE, ask) == "уже есть"
    (source / "answer.md").write_text("другой")
    with pytest.raises(BenchError):
        score(source, target, CASE, ask)
