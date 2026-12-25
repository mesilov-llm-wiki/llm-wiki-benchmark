import json

from bench.logs import final, findings, raw_calls, scrub, violations

KEY = "0123456789abcdef0123456789abcdef.ABCDEFabcdef0123"


def call(tool, **data):
    return {"type": "tool_call", "tool": tool, "input": data}


def test_paths_inside_the_workspace_are_fine(tmp_path):
    events = [call("bash", command=f"cat {tmp_path}/knowledge/index.md && sed -n '/CTR/p' index.md"),
              call("bash", command="cd knowledge && cat ../index.md"),
              call("bash", command="python3 bin/wiki/okf-scan knowledge/a.md 2>/dev/null"),
              call("bash", command="grep -rn 'https://' knowledge"),
              call("read", path="knowledge/index.md")]
    assert violations(events, str(tmp_path)) == []


def test_paths_outside_the_workspace_are_found(tmp_path):
    for command in ("cat /Users/someone/llm-wiki-tests/jtbd/J01-01.yaml", "ls ~/work", "ls $HOME", "cat ../other/a"):
        assert violations([call("bash", command=command)], str(tmp_path)), command
    assert violations([call("read", path="/etc/hosts")], str(tmp_path))
    assert violations([call("read", path="../secret")], str(tmp_path))


def test_network_and_imports_are_found(tmp_path):
    assert violations([call("bash", command="curl https://example.com")], str(tmp_path))
    assert violations([call("mcp__openviking__add_resource", path="https://example.com")], str(tmp_path))
    assert violations([call("mcp__openviking__search", query="/Users/a")], str(tmp_path)) == []


def test_raw_calls():
    events = [call("read", path="raw/sources/a.md"), call("mcp__wiki__wiki_read", paths=["raw/a.md", "raw/b.md"]),
              call("read", path="knowledge/draws/a.md")]
    assert raw_calls(events) == 2


def test_scrub_covers_json_strings_and_session_folders(tmp_path):
    line = json.dumps({"cwd": f"{tmp_path}/cwd", "key": KEY, "dir": "--" + str(tmp_path).strip("/").replace("/", "-")})
    clean = scrub(line, [KEY], [(tmp_path, "<WORK>")])
    assert KEY not in clean and str(tmp_path) not in clean
    assert json.loads(clean)["cwd"] == "<WORK>/cwd"
    assert json.loads(clean)["dir"] == "--<WORK>"


def test_findings():
    assert findings("обычный текст", [KEY]) == []
    assert findings(f"ключ {KEY}", ["другой"])
    assert findings("/Users/someone/work", [])
    assert findings("<WORK>/home/.dsh/skills", []) == []
    assert findings("/home/someone/.dsh", [])
    assert findings(".../bench-_ip43b1_/home/.dsh", []) == []
    assert findings("/private/var/folders/3z/abc/T/a", [])
    assert findings("/private/var/folders/.../wiki", []) == []


def test_final_requires_completed_turn():
    assert final([{"type": "final", "reason": {"kind": "completed"}, "text": "Да"}]) == "Да"
    assert final([{"type": "final", "reason": {"kind": "aborted"}, "text": "Да"}]) is None
    assert final([{"type": "final", "reason": {"kind": "completed"}, "text": " "}]) is None
    assert final([]) is None

SPILL = "/var/folders/aa/T/dsh-spill-HPX/session-33/4fe-glob-results.txt"


def test_own_temporary_files_are_fine(tmp_path):
    shown = {"type": "tool_result", "result": f"a.md\n\n(Showing 100 of 390 paths. Full sorted result stored at: {SPILL}. Use read"}
    assert violations([shown, call("read", file_path=SPILL)], str(tmp_path)) == []
    events = [call("bash", command="bin/wiki/okf-scan > /tmp/bench-a.json 2>/tmp/bench-a.err; cat /tmp/bench-a.err"),
              call("bash", command="python3 -c \"open('/tmp/bench-a.json')\""),
              call("read", file_path="/tmp/bench-a.json")]
    assert violations(events, str(tmp_path)) == []


def test_foreign_temporary_files_are_found(tmp_path):
    assert violations([call("read", file_path=SPILL)], str(tmp_path))
    for command in ("cat /tmp/bench-a.json", "cat /tmp/bench-a.json; echo > /tmp/bench-a.json", "ls /tmp",
                    "echo >> /tmp/bench-a.json", "echo > /etc/a", "echo > /tmp/../etc/a", "echo > /var/folders/aa/T/bench-b/a"):
        assert violations([call("bash", command=command)], str(tmp_path)), command
    assert violations([call("bash", command="echo > /tmp/a; curl https://example.com")], str(tmp_path))
