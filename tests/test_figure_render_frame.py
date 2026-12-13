"""figure_render / render_figure: one entry point that wraps figure_html and figure_text (spec §24.2, phase 0)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ascii_artist as aa  # noqa: E402

TEXT_KINDS = aa._TEXT_KINDS
UNSAFE = "\u009b31m\u202eevil\u2028next\u2029\u2066\u0085"


def test_targets_and_public_names():
    assert aa.FIGURE_TARGETS == ("html", "ansi", "text")
    for name in ("FIGURE_TARGETS", "figure_render", "render_figure"):
        assert name in aa.__all__


def test_html_target_is_figure_html_for_every_kind():
    for kind in aa.FIGURE_KINDS:
        spec = aa.figure_template(kind)
        assert aa.figure_render(spec) == aa.figure_render(spec, "html") == aa.figure_html(spec), kind


def test_text_and_ansi_targets_wrap_figure_text():
    for kind in TEXT_KINDS:
        spec = aa.figure_template(kind)
        assert aa.figure_render(spec, "text") == aa.figure_text(spec), kind
        assert aa.figure_render(spec, "ansi", env={}) == aa.figure_text(spec), kind        # auto, no TTY
        assert aa.figure_render(spec, "ansi", color="always", env={}) == aa.figure_text(spec, color=True), kind
        assert aa.figure_render(spec, "ansi", color="never") == aa.figure_text(spec), kind
        assert aa.figure_render(spec, "text", color="never") == aa.figure_text(spec), kind


def test_grid_text_is_grid_text_and_grid_ansi_keeps_figure_texts_error():
    spec = aa.figure_template("grid")
    assert aa.figure_render(spec, "text") == aa.grid_text(aa.validate_figure(spec)["data"])
    assert aa.figure_render(spec, "ansi", color="never") == aa.figure_render(spec, "text")
    with pytest.raises(ValueError, match="figure kind 'grid' has no ansi renderer"):
        aa.figure_render(spec, "ansi", color="always")


def test_kinds_without_a_text_twin_keep_their_errors():
    with pytest.raises(ValueError, match="figure kind 'flow' has no ansi renderer"):
        aa.figure_render(aa.figure_template("flow"), "ansi", color="always")
    with pytest.raises(ValueError, match="figure text requires"):
        aa.figure_render(aa.figure_template("flow"), "ansi", color="never")


@pytest.mark.parametrize("kwargs, message", [
    ({"target": "svg"}, "invalid figure target"),
    ({"target": "ansi", "color": "yes"}, "invalid color"),
    ({"target": "html", "color": "never"}, "ansi target only"),
    ({"target": "text", "color": "always"}, "text target has no colour"),
])
def test_bad_target_and_colour_choices(kwargs, message):
    with pytest.raises(ValueError, match=message):
        aa.figure_render(aa.figure_template("tree"), **kwargs)


@pytest.mark.parametrize("name, value", [
    ("width", 40), ("charset", "ascii"), ("ambiguous", "wide"), ("embed_source", True), ("embed_source", 0),
])
def test_later_phase_options_accept_only_their_defaults(name, value):
    spec = aa.figure_template("tree")
    with pytest.raises(ValueError, match=f"option {name}=.* is not supported yet"):
        aa.figure_render(spec, "text", **{name: value})


def test_the_decided_defaults_are_spelled_out():
    spec = aa.figure_template("tree")
    assert aa.figure_render(spec, "text", width=None, color="auto", color_depth="auto", charset="auto",
                            theme="dark", ambiguous="narrow", embed_source=False, env=None,
                            stream=None) == aa.figure_text(spec)


def test_term_clean_replaces_the_measured_controls():
    assert aa._term_clean(UNSAFE) == "\ufffd31m\ufffdevil\ufffdnext\ufffd\ufffd\ufffd"
    assert aa._term_clean("\x1b[1m図\x1b[22m é") == "\x1b[1m図\x1b[22m é"


def test_authored_controls_never_reach_the_terminal_raw():
    data = {"title": "T" + UNSAFE, "nodes": [{"label": "L" + UNSAFE}]}
    for target in ("text", "ansi"):
        out = aa.render_figure("tree", data, target)
        assert not set(out) & set("\u009b\u202e\u2028\u2029\u2066\u0085")
        assert "\\u009b" in out and "\\u202e" in out and "\\u2028" in out


def test_render_figure_builds_then_renders():
    data = {"title": "Steps", "steps": ["One", "Two"]}
    spec = aa.make_figure("prompt", **data)
    assert aa.render_figure("prompt", data) == aa.figure_html(spec)
    assert aa.render_figure("prompt", data, "ansi", color="never") == aa.figure_text(spec)


GRID_UNSAFE = ("\u009b", "\u202e", "\u200e", "\u200f", "\u061c", "\ufeff")


def make_grid(glyph):
    return aa.make_figure("grid", title="Glyphs", matrix=[[0, 1]], items=[
        {"value": 0, "char": ".", "glyph": glyph, "color": "#eeeeee"},
        {"value": 1, "char": "#", "glyph": "X", "color": "#27865e"}])


@pytest.mark.parametrize("glyph", GRID_UNSAFE)
def test_grid_glyphs_skip_literal_so_the_exit_layer_cleans_them(glyph):
    spec = make_grid(glyph)
    assert glyph in aa.figure_text(spec)                 # grid_text writes the glyph as authored
    assert aa.figure_render(spec, "text") == "\ufffdX"
    assert aa.figure_render(spec, "ansi", color="never") == "\ufffdX"


def test_term_clean_covers_the_bidi_and_byte_order_marks():
    assert aa._term_clean("a\u200eb\u200fc\u061cd\ufeffe") == "a\ufffdb\ufffdc\ufffdd\ufffde"
    assert aa._term_clean("\x1b[1m#\x1b[22m") == "\x1b[1m#\x1b[22m"
