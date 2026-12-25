import pytest

from bench import profile
from bench.common import BenchError, HOMES
from bench.run import Failure, Rejected, answer, freeze
from bench.scenarios import Scenario

CASE = Scenario("J01-01", "Вопрос?", "2026-12-19T12:00:00Z", ("факт",), ())
RESULT = {"files": {"answer.md": "Ответ\n", "events.jsonl": "{}\n"}, "meta": {"seconds": 1}}


def script(*steps):
    steps = list(steps)

    def session(variant, scenario):
        step = steps.pop(0)
        if isinstance(step, BaseException):
            raise step
        return step

    session.left = steps
    return session


def ask(tmp_path, session):
    return answer(tmp_path, "skill", CASE, 1, session, pause=lambda seconds: None)


def test_ready_answer_is_kept(tmp_path):
    ask(tmp_path, script(RESULT))
    assert ask(tmp_path, script()) == "уже есть"
    assert (tmp_path / "answers/skill/J01-01/1/answer.md").read_text() == "Ответ\n"


def test_interruption_leaves_no_answer(tmp_path):
    with pytest.raises(KeyboardInterrupt):
        ask(tmp_path, script(KeyboardInterrupt()))
    assert not (tmp_path / "answers/skill/J01-01/1").exists()
    assert ask(tmp_path, script(RESULT)) == "готово"


def test_failures_are_retried_and_recorded(tmp_path):
    ask(tmp_path, script(Failure("429"), RESULT))
    assert "429" in (tmp_path / "answers/skill/J01-01/1/meta.yaml").read_text()
    with pytest.raises(BenchError):
        answer(tmp_path, "skill", CASE, 2, script(*[Failure("429")] * 3), pause=lambda seconds: None)
    assert not (tmp_path / "answers/skill/J01-01/2").exists()


def test_rejected_answer_is_saved_apart_and_asked_again(tmp_path):
    ask(tmp_path, script(Rejected(["сеть"], RESULT), RESULT))
    assert "сеть" in (tmp_path / "rejected/skill/J01-01/1-1/meta.yaml").read_text()
    assert "rejected: 1" in (tmp_path / "answers/skill/J01-01/1/meta.yaml").read_text()


GOOD = """- id: tool-bash
  name: x
- id: tool-fs
  name: x
- id: web
  name: x
  disabled: true
- id: llm-pi-ai
  config:
    providers:
      zai:
        baseURL: https://api.z.ai/api/coding/paas/v4
        reasoning: high
- id: agent-default-model
  config:
    model: glm-5.4
"""


def test_config_check():
    assert profile.check_config("skill", GOOD) == []
    assert any("web" in item for item in profile.check_config("skill", GOOD.replace("  disabled: true\n", "")))
    problems = profile.check_config("mcp", GOOD)
    assert any("tool-bash" in item for item in problems) and any("wiki-mcp" in item for item in problems)


@pytest.mark.skipif(not HOMES.exists(), reason="нужен prepare")
@pytest.mark.parametrize("variant", list(profile.ACCESS))
def test_real_config(variant):
    assert profile.check_config(variant, profile.dump(variant)) == []


def test_settings_cannot_change_inside_a_run(tmp_path):
    freeze(tmp_path / "versions.yaml", "a: 1")
    freeze(tmp_path / "versions.yaml", "a: 1")
    with pytest.raises(BenchError):
        freeze(tmp_path / "versions.yaml", "a: 2")
