import pytest

import ascii_artist as aa

CONTROLS = ["\u202e", "\u2066", "\u200f", "\u061c", "\ufeff"]


def grid(glyph):
    return aa.make_figure("grid", matrix=[[0, 1]], items=[{"value": 0, "char": ".", "color": "#eeeeee"},
                                                          {"value": 1, "glyph": glyph, "char": "#", "color": "#27865e"}])


def nested(kind, g):
    data = g["data"]
    if kind == "panel":
        return aa.make_figure("panel", title="p", figures=[g])
    if kind == "frames":
        return aa.make_figure("frames", title="f", frames=[{"label": "a", "grid": data}, {"label": "b", "grid": data}])
    if kind == "compare":
        return aa.make_figure("compare", title="c", sides=[{"label": "a", "body": {"grid": data}},
                                                           {"label": "b", "body": {"grid": data}}])



@pytest.mark.parametrize("control", CONTROLS)
def test_coloured_grid_escapes_bidi_and_format_controls_in_a_glyph(control):
    spec = grid("X" + control + "Y")
    escaped = "X\\u%04xY" % ord(control)
    assert aa.figure_text(spec, color=True) == "\x1b[97m.\x1b[0m\x1b[32m" + escaped + "\x1b[0m"
    assert aa.figure_render(spec, "ansi") == "\x1b[97m.\x1b[0m\x1b[32m" + escaped + "\x1b[0m"
    # without colour the grid stays grid_text, control included
    assert aa.figure_text(spec) == aa.grid_text(spec["data"]) == ".X" + control + "Y"


@pytest.mark.parametrize("glyph, expected", [
    ("\U0001f9d1\u200d\U0001f4bb", "\U0001f9d1\u200d\U0001f4bb"),   # ZWJ between two graphic characters joins them
    ("\u200dX", "\\u200dX"),                                        # a ZWJ at the edge is escaped
    ("A\u200d ", "A\\u200d "),                                      # and one next to a space
])
def test_coloured_grid_keeps_the_zwj_rule_of_term_literal(glyph, expected):
    assert aa.figure_text(grid(glyph), color=True) == "\x1b[97m.\x1b[0m\x1b[32m" + expected + "\x1b[0m"
    assert aa.figure_text(grid(glyph)) == "." + glyph


@pytest.mark.parametrize("kind", ["panel", "frames", "compare"])
def test_a_nested_grid_escapes_only_when_coloured(kind):
    spec = nested(kind, grid("X\u202eY"))
    coloured = aa.figure_text(spec, color=True)
    assert "X\\u202eY" in coloured and "\u202e" not in coloured
    assert "X\\u202eY" in aa.figure_render(spec, "ansi")
    assert ".X\u202eY" in aa.figure_text(spec)
