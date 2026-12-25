from bench.openviking import RESOURCES, USER, foreign_content


def test_only_the_corpus_is_clean(tmp_path):
    for name in ("sessions", "memories", "resources", "skills", "peers"):
        (tmp_path / USER / name).mkdir(parents=True)
    (tmp_path / RESOURCES / "knowledge").mkdir(parents=True)
    (tmp_path / USER / "memories/.overview.md").write_text("")
    assert foreign_content(tmp_path) == []
    session = tmp_path / USER / "sessions/s1/messages.jsonl"
    session.parent.mkdir()
    session.write_text("{}")
    (tmp_path / RESOURCES / "other").mkdir()
    assert len(foreign_content(tmp_path)) == 2


def test_changed_server_template_is_foreign(tmp_path):
    for name in ("sessions", "memories", "resources", "skills", "peers"):
        (tmp_path / USER / name).mkdir(parents=True)
    (tmp_path / RESOURCES / "knowledge").mkdir(parents=True)
    (tmp_path / USER / "memories/soul.md").write_text("агент дописал сюда ответ")
    assert foreign_content(tmp_path) == ["memories/soul.md"]
