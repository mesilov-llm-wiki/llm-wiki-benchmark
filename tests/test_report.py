import yaml

from bench import report


def test_filled_sample_is_compared_with_the_judge(tmp_path, capsys):
    place = tmp_path / "scores/pass-1/skill/J01-01"
    place.mkdir(parents=True)
    (place / "1.yaml").write_text(yaml.safe_dump({"facts": [{"verdict": "есть"}, {"verdict": "нет"}], "forbidden": [{"verdict": "нет"}]}))
    (tmp_path / "scores/sample-key.yaml").write_text("1: skill/J01-01/1\n")
    (tmp_path / "scores/sample.md").write_text(
        "# Выборка\n\n## Ответ 1\n\n- **Факт 1.** А\n  Вердикт: есть\n- **Факт 2.** Б\n  Вердикт: Есть\n"
        "- **Запрет 1.** В\n  Вердикт:\n\n### Ответ\n\n> - **Факт 1.** чужой\n")
    report.sample(tmp_path)
    assert capsys.readouterr().out.splitlines() == ["Совпало 1, расходится 1, не заполнено 1",
                                                    "ответ 1, факт 2: вы — есть, оценщик — нет"]
