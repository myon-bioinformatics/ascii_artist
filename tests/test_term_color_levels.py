"""Terminal colour levels (spec §24.3): _term_env decides, figure_render / figure_ansi draw _FIGURE_ANSI at that level."""
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ascii_artist as aa  # noqa: E402

SGR = re.compile(r"\x1b\[[0-9;]*m")


class Stream:
    def __init__(self, tty):
        self.tty = tty

    def isatty(self):
        return self.tty


class Closed:
    def isatty(self):
        raise ValueError("I/O operation on closed file")


TTY, PIPE = Stream(True), Stream(False)


@pytest.mark.parametrize("color, depth, env, stream, level", [
    ("never", "auto", {"FORCE_COLOR": "1"}, TTY, "none"),
    ("auto", "auto", {}, TTY, "16"),
    ("auto", "auto", {}, PIPE, "none"),
    ("auto", "auto", {"FORCE_COLOR": "1"}, PIPE, "16"),
    ("auto", "auto", {"FORCE_COLOR": "0"}, PIPE, "none"),
    ("auto", "auto", {"FORCE_COLOR": ""}, PIPE, "none"),
    ("auto", "auto", {"NO_COLOR": "1"}, TTY, "attrs"),
    ("auto", "auto", {"NO_COLOR": "1", "FORCE_COLOR": "1"}, PIPE, "none"),
    ("auto", "auto", {"NO_COLOR": ""}, TTY, "16"),
    ("auto", "auto", {"TERM": "dumb", "FORCE_COLOR": "1"}, TTY, "none"),
    ("auto", "auto", {"COLORTERM": "truecolor"}, TTY, "truecolor"),
    ("auto", "auto", {"COLORTERM": "24BIT"}, TTY, "truecolor"),
    ("auto", "auto", {"TERM": "xterm-256color"}, TTY, "256"),
    ("auto", "16", {"COLORTERM": "truecolor"}, TTY, "16"),
    ("always", "auto", {"NO_COLOR": "1", "TERM": "dumb"}, PIPE, "16"),
    ("always", "auto", {"COLORTERM": "truecolor"}, PIPE, "16"),
    ("always", "auto", {"TERM": "xterm-256color"}, TTY, "16"),
    ("always", "256", {}, PIPE, "256"),
    ("auto", "auto", {}, Closed(), "none"),
    ("auto", "auto", {}, object(), "none"),
])
def test_term_env_table(color, depth, env, stream, level):
    assert aa._term_env(color, depth, env, stream) == level


def test_term_env_reads_os_environ_and_stdout_by_default(monkeypatch):
    monkeypatch.setenv("FORCE_COLOR", "1")
    monkeypatch.setenv("COLORTERM", "truecolor")
    monkeypatch.delenv("NO_COLOR", raising=False)
    monkeypatch.setenv("TERM", "xterm")
    monkeypatch.setattr(sys, "stdout", PIPE)
    assert aa._term_env("auto", "auto") == "truecolor"


def test_xterm_256_picks_the_nearest_cube_or_grey():
    assert aa._xterm_256("#000000") == 16
    assert aa._xterm_256("#ffffff") == 231
    assert aa._xterm_256("#ff0000") == 196
    assert aa._xterm_256("#808080") == 244
    assert aa._xterm_256(aa._TERM_TONES["danger"]) == 210


def tree():
    return aa.make_figure("tree", title="Plan", nodes=[
        {"label": "Root", "tag": "hot", "tone": "danger", "children": [{"label": "Leaf", "tag": "new", "tone": "accent"}]}])


def terminal():
    return aa.make_figure("terminal", title="T", command="go", log=[{"time": "1", "actor": "a", "text": "x"}],
                          frames=[{"label": "F", "lines": [{"text": "bold", "strong": True}]}])


def test_levels_draw_the_same_words():
    for spec in (tree(), terminal(), aa.figure_template("checklist"), aa.figure_template("card-board")):
        plain = aa.figure_text(spec)
        for level in ("attrs", "16", "256", "truecolor"):
            out = aa.figure_ansi(spec, color="always", color_depth=level if level != "attrs" else "auto",
                                 env={"NO_COLOR": "1"} if level == "attrs" else {})
            assert SGR.sub("", out) == plain, level


def test_16_is_figure_texts_colour_and_256_truecolor_use_the_theme():
    spec = tree()
    assert aa.figure_ansi(spec, color="always", env={}) == aa.figure_text(spec, color=True)
    assert "\x1b[38;2;240;122;122m[hot]" in aa.figure_ansi(spec, color="always", color_depth="truecolor", env={})
    assert "\x1b[38;2;196;71;71m[hot]" in aa.figure_ansi(spec, color="always", color_depth="truecolor",
                                                       theme="light", env={})
    assert "\x1b[38;5;210m[hot]" in aa.figure_ansi(spec, color="always", color_depth="256", env={})
    accent = "\x1b[38;2;145;101;196m[new]" in aa.figure_ansi(spec, color="always", color_depth="truecolor",
                                                             theme="light", env={})
    assert accent


def test_attrs_keeps_bold_and_drops_colour():
    out = aa.figure_ansi(terminal(), color="auto", env={"NO_COLOR": "1"}, stream=TTY)
    assert "\x1b[1mbold\x1b[22m" in out
    assert not re.search(r"\x1b\[(3|9)\d", out)
    assert aa.figure_ansi(tree(), color="auto", env={"NO_COLOR": "1"}, stream=TTY) == aa.figure_text(tree())


def test_auto_follows_the_injected_environment():
    spec = tree()
    assert aa.figure_ansi(spec, color="auto", env={}, stream=PIPE) == aa.figure_text(spec)
    assert aa.figure_ansi(spec, color="auto", env={"FORCE_COLOR": "1"}, stream=PIPE) == aa.figure_text(spec, color=True)
    data = {"title": "P", "nodes": [{"label": "R", "tag": "t", "tone": "info"}]}
    assert aa.render_figure("tree", data, "ansi", color="auto", env={}, stream=TTY) == aa.figure_text(
        aa.make_figure("tree", **data), color=True)


def test_ansi_output_only_writes_sgr_and_cleans_controls():
    spec = aa.make_figure("tree", title="T\u009b", nodes=[{"label": "L", "tag": "t", "tone": "info"}])
    out = aa.figure_ansi(spec, color="always", color_depth="truecolor", env={})
    assert re.fullmatch(r"(?:[^\x1b]|\x1b\[[0-9;]*m)*", out)
    assert "\u009b" not in out


@pytest.mark.parametrize("target, kwargs, error, message", [
    ("ansi", {"color_depth": "8"}, ValueError, "invalid color depth"),
    ("ansi", {"theme": "sepia"}, ValueError, "invalid theme"),
    ("ansi", {"env": [("NO_COLOR", "1")]}, TypeError, "env must be a mapping"),
    ("text", {"color_depth": "256"}, ValueError, "ansi target only"),
    ("html", {"theme": "light"}, ValueError, "ansi target only"),
    ("html", {"env": {}}, ValueError, "ansi target only"),
    ("text", {"stream": TTY}, ValueError, "ansi target only"),
])
def test_bad_terminal_options(target, kwargs, error, message):
    with pytest.raises(error, match=message):
        aa.figure_render(tree(), target, **kwargs)


def test_colour_levels_and_names_are_public():
    assert aa.COLOR_LEVELS == ("none", "attrs", "16", "256", "truecolor")
    for name in ("COLOR_LEVELS", "figure_ansi"):
        assert name in aa.__all__
