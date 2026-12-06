"""The `claude -p` stream renderer, fed by a fake CLI process (no real Claude call)."""

import io
import json

import claude_cli

EVENTS = [
    {"type": "system", "subtype": "init"},
    {"type": "assistant", "message": {"content": [{"type": "text", "text": "Reading the file."},
                                                  {"type": "tool_use", "name": "Read", "input": {"file_path": "x"}}]}},
    {"type": "user", "message": {"content": [{"type": "tool_result", "content": "file body"}]}},
    {"type": "assistant", "message": {"content": [{"type": "text", "text": "FINAL ANSWER"}]}},
    {"type": "result", "result": "FINAL ANSWER", "num_turns": 2, "duration_ms": 1200, "stop_reason": "end_turn",
     "session_id": "sess-123"},
]


class FakePopen:
    def __init__(self, cmd, **kwargs):
        FakePopen.cmd, FakePopen.kwargs = cmd, kwargs
        self.stdout = io.StringIO("".join(json.dumps(e) + "\n" for e in EVENTS))
        self.returncode = 0

    def poll(self):
        return self.returncode

    def kill(self):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def test_run_claude_streams_steps_and_returns_final_answer(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(claude_cli.shutil, "which", lambda name: "/usr/bin/claude")
    monkeypatch.setattr(claude_cli.subprocess, "Popen", FakePopen)

    answer = claude_cli.run_claude("goal", cwd=tmp_path, tools=["Read"], allowed=["Read(./**)"])

    assert answer == "FINAL ANSWER"
    out = capsys.readouterr().out
    assert "Reading the file." in out and "Read" in out and "file body" in out
    assert "FINAL ANSWER" not in out          # shown once by the caller, not while streaming
    assert FakePopen.kwargs["stdin"] is claude_cli.subprocess.DEVNULL
    assert FakePopen.cmd[FakePopen.cmd.index("--tools") + 1] == "Read"
    assert "--strict-mcp-config" in FakePopen.cmd


class SilentPopen:
    """A `claude -p` that starts and never writes anything (as when the API hangs)."""

    killed = False

    def __init__(self, cmd, **kwargs):
        import os
        self._r, self._w = os.pipe()
        self.stdout = os.fdopen(self._r, "r")
        self.returncode = None
        SilentPopen.killed = False

    def poll(self):
        return self.returncode

    def kill(self):
        import os
        SilentPopen.killed = True
        self.returncode = -9
        os.close(self._w)  # fine dell'output: il thread che legge termina

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def test_stream_stops_a_silent_claude_after_the_timeout_and_pings_meanwhile(monkeypatch, tmp_path):
    monkeypatch.setattr(claude_cli.shutil, "which", lambda name: "/usr/bin/claude")
    monkeypatch.setattr(claude_cli.subprocess, "Popen", SilentPopen)

    steps = list(claude_cli.stream_claude("hi", tmp_path, [""], timeout=0.5, heartbeat=0.1))

    assert any(s["kind"] == "ping" for s in steps)
    assert steps[-1]["kind"] == "error" and "secondi" in steps[-1]["text"]
    assert SilentPopen.killed
