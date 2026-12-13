"""_FIGURE_ANSI: the module-level kind -> terminal renderer table that figure_text dispatches through."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ascii_artist as aa  # noqa: E402


def test_the_table_lists_the_text_kinds_in_their_documented_order():
    assert aa._TEXT_KINDS == tuple(aa._FIGURE_ANSI) == (
        "card-board", "checklist", "tree", "prompt", "algorithm", "terminal", "icon-array", "grid", "frames", "compare", "bits", "sequence", "chat-scene", "flow", "axis", "panel", "diagram", "set-relation", "ui-mock", "bento")
    assert set(aa._FIGURE_ANSI) <= set(aa._FIGURE_HTML)


def test_each_renderer_takes_validated_data_and_matches_figure_text():
    for kind in aa._FIGURE_ANSI:
        figure = aa.validate_figure(aa.figure_template(kind))
        for level, color in (("none", False), ("16", True)):
            assert aa._figure_term(kind, figure["data"], level) == aa.figure_text(figure, color=color), kind


def test_color_must_be_a_real_boolean():
    with pytest.raises(TypeError, match="color must be a boolean"):
        aa.figure_text(aa.figure_template("tree"), color=1)


def test_term_literal_escapes_controls_and_keeps_text():
    assert aa._term_literal("a\x1b[31m\u202e図") == "a\\u001b[31m\\u202e図"
