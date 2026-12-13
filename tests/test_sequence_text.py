"""sequence as text and ANSI: actors, then numbered message sentences with request, reply and lost arrows."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ascii_artist as aa  # noqa: E402

SGR = re.compile(r"\x1b\[[0-9;]*m")


def test_template():
    assert aa.figure_text(aa.figure_template("sequence")) == "\n".join([
        "Untitled sequence", "A · B", "1. A ──▶ B  Request", "2. B ╌╌▶ A  Reply"])


def test_phases_notes_lost_icons_caption_and_tones():
    spec = aa.make_figure("sequence", title="T", caption="cap", actors=[
        {"id": "c", "label": "Client", "icon": "💻", "tone": "accent"}, {"id": "s", "label": "Server"}],
        messages=[{"from": "c", "to": "s", "label": "hello", "note": "first", "tone": "warning"},
                  {"from": "c", "to": "s", "label": "again", "lost": True},
                  {"from": "s", "to": "c", "label": "ok", "reply": True}],
        phases=[{"label": "ask", "from": 1, "to": 2}, {"label": "answer", "from": 3, "to": 3}])
    assert aa.figure_text(spec) == "\n".join([
        "T", "💻 Client · Server", "── ask（1〜2）──", "1. Client ──▶ Server  hello", "   first",
        "2. Client ──✕ Server  again", "── answer（3〜3）──", "3. Server ╌╌▶ Client  ok", "cap"])
    out = aa.figure_text(spec, color=True)
    assert "\x1b[35m💻 Client\x1b[0m" in out and "\x1b[33mhello\x1b[0m" in out and "\x1b[36mok\x1b[0m" in out
    assert SGR.sub("", out) == aa.figure_text(spec)


def test_a_sequence_body_in_a_terminal_window():
    window = aa.make_figure("terminal", title="W", body={"sequence": aa.figure_template("sequence")["data"]})
    assert aa.figure_text(window).splitlines()[1:3] == [" Untitled sequence", " A · B"]
