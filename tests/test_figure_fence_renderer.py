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
    ("ansi", {"width": 30}, "not supported yet"),
])
def test_bad_targets_and_options_fail_when_the_callback_is_made(target, options, message):
    with pytest.raises(ValueError, match=message):
        aa.figure_fence_renderer(target, **options)


def test_the_check_renders_nothing(monkeypatch):
    def refuse(*args, **kwargs):
        raise AssertionError("the callback's check must not render a figure")
    for name in ("figure_render", "figure_template", "figure_html", "figure_text", "_figure_term"):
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


def test_each_body_is_still_validated():
    render = aa.figure_fence_renderer("text")
    with pytest.raises(ValueError, match="duplicate JSON key"):
        render('{"schema": "x", "schema": "y"}')
    with pytest.raises(ValueError, match="figure text requires"):
        render(json.dumps(aa.figure_template("flow")))


def test_public():
    assert "figure_fence_renderer" in aa.__all__
