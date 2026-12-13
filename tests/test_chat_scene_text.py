"""chat-scene as text and ANSI: the cast (speaker marked, others faint on a stage) and left or indented right messages."""
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ascii_artist as aa  # noqa: E402

SGR = re.compile(r"\x1b\[[0-9;]*m")
CAST = [{"id": "a", "name": "Ann", "icon": "🙂"}, {"id": "b", "name": "Bob"}]


def test_template_without_a_stage():
    spec = aa.figure_template("chat-scene")
    assert aa.figure_text(spec) == "Untitled scene\nA\nA: Hello\n        Hi"
    assert aa.figure_text(spec, color=True) == aa.figure_text(spec)


@pytest.mark.parametrize("stage", ("dim_others", "darken_others", "gray_others"))
def test_a_stage_marks_the_speaker_and_dims_the_others(stage):
    spec = aa.make_figure("chat-scene", title="T", stage=stage, speaker="a", cast=CAST, caption="cap", messages=[
        {"who": "b", "text": "hi"}, {"who": "a", "text": "yo", "side": "right"}, {"who": "you", "text": "me", "side": "left"}])
    assert aa.figure_text(spec) == "T\n▶ 🙂 Ann · Bob\nBob: hi\n        🙂 Ann: yo\nme\ncap"
    out = aa.figure_text(spec, color=True)
    assert out.splitlines()[1] == "▶ 🙂 Ann · \x1b[2mBob\x1b[22m"
    assert SGR.sub("", out) == aa.figure_text(spec)
    attrs = aa.figure_render(spec, "ansi", color="auto", env={"NO_COLOR": "1"}, stream=type("T", (), {"isatty": lambda self: True})())
    assert "\x1b[2mBob\x1b[22m" in attrs                         # faint is an attribute, kept at the attrs level
