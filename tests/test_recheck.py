import json

import yaml

from bench.recheck import main


def put(folder, command, **meta):
    folder.mkdir(parents=True)
    (folder / "events.jsonl").write_text(json.dumps({"type": "tool_call", "tool": "bash", "input": {"command": command}}))
    (folder / "answer.md").write_text(folder.name)
    (folder / "meta.yaml").write_text(yaml.safe_dump({"variant": "skill", **meta}))


def test_first_valid_answer_replaces_the_retry(tmp_path):
    bad, good = tmp_path / "rejected/skill/J01-01", "echo > /tmp/bench-a; cat /tmp/bench-a"
    put(bad / "1-1", "curl https://example.com", rejected=["сеть"])
    put(bad / "1-2", good, rejected=["путь"])
    put(bad / "1-3", good, rejected=["путь"])
    put(bad / "2-1", "curl https://example.com", rejected=["сеть"])
    put(tmp_path / "answers/skill/J01-01/1", "ls", rejected=3)
    put(tmp_path / "answers/skill/J01-01/2", "ls", rejected=1)
    main(tmp_path)
    main(tmp_path)
    answers = tmp_path / "answers/skill/J01-01"
    assert (answers / "1/answer.md").read_text() == "1-2"
    meta = yaml.safe_load((answers / "1/meta.yaml").read_text())
    assert meta["rejected"] == 1 and meta["first_verdict"] == ["путь"]
    assert (answers / "2/answer.md").read_text() == "2"
    assert sorted(p.name for p in bad.iterdir()) == ["1-1", "2-1"]
    assert sorted(p.name for p in (tmp_path / "superseded/skill/J01-01").iterdir()) == ["1-3", "1-retry"]
