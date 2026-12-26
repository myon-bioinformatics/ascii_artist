"""Terminal colour levels (spec §24.3): _term_env decides, figure_render / figure_ansi draw _FIGURE_ANSI at that level."""
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ascii_artist as aa  # noqa: E402
from ascii_artist_cli_test_support import contrast  # noqa: E402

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
    assert aa._xterm_256(aa._TONE_HEX["dark"]["danger"]) == 210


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
    assert "\x1b[38;2;171;49;49m[hot]" in aa.figure_ansi(spec, color="always", color_depth="truecolor",
                                                       theme="light", env={})
    assert "\x1b[38;5;210m[hot]" in aa.figure_ansi(spec, color="always", color_depth="256", env={})
    accent = "\x1b[38;2;116;67;171m[new]" in aa.figure_ansi(spec, color="always", color_depth="truecolor",
                                                             theme="light", env={})
    assert accent


# xterm's own 16 colours: the ones a light profile leaves alone, so the hardest case for text on white.
XTERM_16 = dict(zip((*range(30, 38), *range(90, 98)), (
    "#000000", "#cd0000", "#00cd00", "#cdcd00", "#0000ee", "#cd00cd", "#00cdcd", "#e5e5e5",
    "#7f7f7f", "#ff0000", "#00ff00", "#ffff00", "#5c5cff", "#ff00ff", "#00ffff", "#ffffff")))


def sgr_contrast(codes, ground):
    """Contrast of the text one SGR run draws on a terminal whose ground is that colour and whose text is the opposite."""
    text = "#ffffff" if ground == "#000000" else "#000000"
    codes = [int(code) for code in codes.split(";")]
    while codes:
        code = codes.pop(0)
        if code in (38, 48):
            if codes.pop(0) == 2:
                colour = "#" + "".join(f"{codes.pop(0):02x}" for _ in range(3))
            else:
                index = codes.pop(0)
                steps = (0, 95, 135, 175, 215, 255)
                rgb = ((8 + 10 * (index - 232),) * 3 if index >= 232 else
                       tuple(steps[(index - 16) // size % 6] for size in (36, 6, 1)))
                colour = "#" + "".join(f"{channel:02x}" for channel in rgb)
            text, ground = (colour, ground) if code == 38 else (text, colour)
        elif code in XTERM_16:
            text = XTERM_16[code]
        else:
            ground = XTERM_16[code - 10]
    return contrast(text, ground)


@pytest.mark.parametrize("level", ("16", "256", "truecolor"))
def test_tones_read_on_the_ground_their_theme_names(level):
    for tone in aa._TERM_TONES:
        light, dark = (aa._tone_sgr(tone, level, theme) for theme in ("light", "dark"))
        if light:                                       # neutral has no 16-colour code: the terminal's own text
            assert sgr_contrast(light, "#ffffff") >= 4.5, (tone, light)
        if dark:                                        # xterm's plain red and magenta are 3.6 and 4.5:1; those bytes stay
            assert sgr_contrast(dark, "#000000") >= (3.5 if level == "16" else 4.5), (tone, dark)
    # What the option is for: today's yellow, green and cyan on white.
    assert max(sgr_contrast(code, "#ffffff") for code in ("33", "32", "36")) < 2.2
    assert [aa._tone_sgr(tone, "16", "light") for tone in aa._TERM_TONES] == ["", "35", "30;46", "30;42", "30;43", "31"]


@pytest.mark.parametrize("level", ("16", "256", "truecolor"))
def test_authored_colours_read_on_a_light_ground(level):
    for number in range(0, 1 << 24, 40009):
        colour = f"#{number:06x}"
        for background in (False, True):
            code = aa._hex_sgr(colour, level, background, "light")
            assert sgr_contrast(code, "#ffffff") >= 4.5, (colour, code)


@pytest.mark.parametrize("ground, theme", [
    (None, "dark"), ("", "dark"), ("15;0", "dark"), ("7;8", "dark"), ("0;6", "dark"), ("0;default", "dark"), ("x", "dark"),
    ("0;15", "light"), ("0;7", "light"), ("0;default;15", "light"), ("12;9", "light")])
def test_auto_theme_reads_colorfgbg(ground, theme, monkeypatch):
    env = {} if ground is None else {"COLORFGBG": ground}
    assert aa._term_theme("auto", env, PIPE) == theme
    assert (aa._term_theme("dark", env, PIPE), aa._term_theme("light", env, PIPE)) == ("dark", "light")
    for options in ({}, {"color": "always"}, {"color_depth": "truecolor"}, {"color": "auto"}):
        env = {**env, "FORCE_COLOR": "1"}
        out = aa.figure_ansi(tree(), env=env, stream=PIPE, **options)
        assert out == aa.figure_ansi(tree(), theme=theme, env=env, stream=PIPE, **options)
        assert SGR.sub("", out) == aa.figure_text(tree())
    monkeypatch.delenv("COLORFGBG", raising=False)
    if ground is not None:
        monkeypatch.setenv("COLORFGBG", ground)
    assert aa.figure_ansi(tree(), color_depth="256") == aa.figure_ansi(tree(), color_depth="256", theme=theme)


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
