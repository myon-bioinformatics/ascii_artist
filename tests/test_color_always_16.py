"""color="always" is main's 16 colours whatever COLORTERM and TERM say; the environment's depth is read for auto only."""
import hashlib
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import ascii_artist as aa  # noqa: E402

PINS = json.loads((ROOT / "tests" / "fixtures" / "figure-text-sha256.json").read_text(encoding="utf-8"))
RICH = {"COLORTERM": "truecolor", "TERM": "xterm-256color"}


class Stream:
    def __init__(self, tty):
        self.tty = tty

    def isatty(self):
        return self.tty


TONED = aa.make_figure("tree", title="Plan", nodes=[
    {"label": "root", "tag": "hot", "tone": "danger", "children": [{"label": "leaf", "tag": "new", "tone": "accent"}]}])


@pytest.fixture(autouse=True)
def rich_terminal(monkeypatch):
    monkeypatch.setenv("COLORTERM", "truecolor")
    monkeypatch.setenv("TERM", "xterm-256color")


def specs():
    found = {"template:" + kind: aa.figure_template(kind) for kind in aa.FIGURE_KINDS}
    for path in sorted((ROOT / "tests" / "fixtures").glob("*.toon")):
        try:
            found["fixture:" + path.name] = aa.parse_figure(path.read_bytes(), input_format="toon")
        except ValueError:
            continue
    return found


def digest(call):
    try:
        out = call()
    except ValueError:
        return "ValueError"
    return hashlib.sha256(out.encode("utf-8")).hexdigest()


@pytest.mark.parametrize("tty", (False, True))
@pytest.mark.parametrize("injected", (False, True))
def test_always_gives_mains_16_colour_bytes_under_truecolor_and_256color(tty, injected):
    options = {"env": RICH, "stream": Stream(tty)} if injected else {"stream": Stream(tty)}
    for name, spec in specs().items():
        call = lambda: aa.figure_render(spec, "ansi", color="always", **options)  # noqa: E731
        assert digest(call) == PINS[name]["ansi"], name
    out = aa.figure_ansi(TONED, color="always", **options)
    assert out == aa.figure_text(TONED, color=True)
    assert "\x1b[31m" in out and "\x1b[38;" not in out
    assert aa.render_figure("tree", {"title": "Plan", "nodes": [{"label": "root", "tag": "hot", "tone": "danger"}]},
                            "ansi", color="always", **options).count("\x1b[38;") == 0


@pytest.mark.parametrize("depth, marker", (("256", "\x1b[38;5;"), ("truecolor", "\x1b[38;2;"), ("16", "\x1b[31m")))
def test_always_with_an_explicit_depth_respects_it(depth, marker):
    out = aa.figure_ansi(TONED, color="always", color_depth=depth, env=RICH, stream=Stream(False))
    assert marker in out
    if depth == "16":
        assert out == aa.figure_text(TONED, color=True)


def test_auto_still_detects_the_depth():
    assert "\x1b[38;2;" in aa.figure_ansi(TONED, color="auto", env=RICH, stream=Stream(True))
    assert "\x1b[38;5;" in aa.figure_ansi(TONED, color="auto", env={"TERM": "xterm-256color"}, stream=Stream(True))
    assert aa.figure_ansi(TONED, color="auto", env={"TERM": "xterm"}, stream=Stream(True)) == \
        aa.figure_text(TONED, color=True)
    assert aa.figure_ansi(TONED, color="auto", env=RICH, stream=Stream(False)) == aa.figure_text(TONED)


def test_without_color_the_default_stays_16_too():
    assert aa.figure_render(TONED, "ansi", env=RICH, stream=Stream(True)) == aa.figure_text(TONED, color=True)
    assert "\x1b[38;5;" in aa.figure_render(TONED, "ansi", color_depth="256", env={}, stream=Stream(False))
