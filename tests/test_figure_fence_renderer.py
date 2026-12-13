"""figure_fence_renderer: an ascii-figure fence callback for any figure_render target (spec §24.2, §25)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ascii_artist as aa  # noqa: E402

BODY = json.dumps(aa.figure_template("checklist"), ensure_ascii=False)


def test_html_is_figure_fence_html():
    assert aa.figure_fence_renderer()(BODY) == aa.figure_fence_renderer("html")(BODY) == aa.figure_fence_html(BODY)


def test_terminal_targets_pass_their_options():
    spec = aa.parse_figure_json(BODY)
    assert aa.figure_fence_renderer("text")(BODY) == aa.figure_text(spec)
    render = aa.figure_fence_renderer("ansi", color="always", color_depth="truecolor", env={})
    assert render(BODY) == aa.figure_ansi(spec, color="always", color_depth="truecolor", env={})
    assert "\x1b[38;2;" in render(BODY)


@pytest.mark.parametrize("target, options, message", [
    ("svg", {}, "invalid figure target"),
    ("text", {"color": "always"}, "text target has no colour"),
    ("ansi", {"charset": "ascii"}, "not supported yet"),
    ("html", {"width": 40}, "text and ansi targets only"),
    ("ansi", {"width": 19}, "20..240"),
])
def test_bad_targets_and_options_fail_when_the_callback_is_made(target, options, message):
    with pytest.raises(ValueError, match=message):
        aa.figure_fence_renderer(target, **options)


def test_the_check_renders_nothing(monkeypatch):
    def refuse(*args, **kwargs):
        raise AssertionError("the callback's check must not render a figure")
    # figure_render itself stays, because its signature holds the defaults the check reads.
    for name in ("figure_template", "figure_html", "figure_text", "_figure_term", "validate_figure",
                 "parse_figure_json"):
        monkeypatch.setattr(aa, name, refuse)
    aa.figure_fence_renderer("ansi", color="always", color_depth="256", theme="light", env={})
    assert callable(aa.figure_fence_renderer())


@pytest.mark.parametrize("target, options, error, message", [
    ("ansi", {"color_depth": "8"}, ValueError, "invalid color depth"),
    ("html", {"theme": "light"}, ValueError, "ansi target only"),
    ("ansi", {"env": [("NO_COLOR", "1")]}, TypeError, "env must be a mapping"),
    ("ansi", {"colour": "always"}, TypeError, "unexpected option 'colour'"),
])
def test_more_bad_options_fail_when_the_callback_is_made(target, options, error, message):
    with pytest.raises(error, match=message):
        aa.figure_fence_renderer(target, **options)


def test_each_body_is_still_validated(monkeypatch):
    monkeypatch.delitem(aa._FIGURE_ANSI, "diagram")   # stands in for a kind without a terminal renderer
    render = aa.figure_fence_renderer("text")
    with pytest.raises(ValueError, match="duplicate JSON key"):
        render('{"schema": "x", "schema": "y"}')
    with pytest.raises(ValueError, match="figure text requires"):
        render(json.dumps(aa.figure_template("diagram")))


def test_public():
    assert "figure_fence_renderer" in aa.__all__



def test_defaults_live_in_figure_renders_signature_and_reach_both(monkeypatch):
    spec = aa.figure_template("tree")
    assert aa.figure_render(spec, "text") == aa.figure_text(spec)
    assert callable(aa.figure_fence_renderer("text"))
    # Change one default in the one place it is written: figure_render's keyword-only defaults.
    monkeypatch.setitem(aa.figure_render.__kwdefaults__, "charset", "ascii")
    with pytest.raises(ValueError, match="charset='ascii' is not supported yet"):
        aa.figure_render(spec, "text")
    with pytest.raises(ValueError, match="charset='ascii' is not supported yet"):
        aa.figure_fence_renderer("text")


def test_unknown_option_names_are_refused_by_the_signature():
    with pytest.raises(TypeError, match="unexpected option 'colour'"):
        aa.figure_fence_renderer("ansi", colour="always")
