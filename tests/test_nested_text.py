"""frames, compare and terminal bodies as text and ANSI: nested figures drawn by their own _FIGURE_ANSI renderer."""
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ascii_artist as aa  # noqa: E402

SGR = re.compile(r"\x1b\[[0-9;]*m")
CHECK = {"sections": [{"heading": "S", "items": [{"label": "x", "state": "done"}]}]}
GRID = {"matrix": [[0, 1]], "items": [{"value": 0, "char": ".", "color": "#eeeeee"},
                                      {"value": 1, "char": "#", "color": "#c0392b"}]}


def test_frames_number_each_frame_and_drop_a_repeated_title():
    spec = aa.figure_template("frames")
    assert aa.figure_text(spec) == "\n".join([
        "Untitled frames", "① Before", "   Section", "   ○ Item", "② After", "   Section", "   ✓ Item"])
    assert SGR.sub("", aa.figure_text(spec, color=True)) == aa.figure_text(spec)


def test_frames_without_numbers_with_notes_own_titles_and_a_caption():
    spec = aa.make_figure("frames", title="F", numbered=False, caption="cap", frames=[
        {"label": "one", "note": "n1", "checklist": CHECK},
        {"label": "two", "grid": dict(GRID, title="Own title")}])
    assert aa.figure_text(spec) == "\n".join(["F", "one", "   S", "   ✓ x", "   n1", "two", "   .#", "cap"])
    assert "\x1b[31m#\x1b[0m" in aa.figure_text(spec, color=True)         # the nested grid keeps its paint


def test_compare_sides_with_text_figure_and_verdict():
    spec = aa.make_figure("compare", title="C", caption="cap", sides=[
        {"label": "Left", "tone": "danger", "verdict": "no", "body": {"text": "plain"}},
        {"label": "Right", "tone": "success", "body": {"checklist": dict(CHECK, title="Other")}}])
    assert aa.figure_text(spec) == "\n".join([
        "C", "── Left ──", "   plain", "   → no", "── Right ──", "   Other", "", "   S", "   ✓ x", "cap"])
    out = aa.figure_text(spec, color=True)
    assert "── \x1b[31mLeft\x1b[0m ──" in out and "→ \x1b[31mno\x1b[0m" in out and "\x1b[32mRight" in out
    assert SGR.sub("", out) == aa.figure_text(spec)


def test_compare_side_without_a_body():
    spec = aa.make_figure("compare", title="C", sides=[{"label": "A"}, {"label": "B", "verdict": "ok"}])
    assert aa.figure_text(spec) == "C\n── A ──\n── B ──\n   → ok"


def test_terminal_bodies_other_than_tree_are_their_own_figure():
    window = aa.make_figure("terminal", title="W", body={"checklist": CHECK})
    assert aa.figure_text(window) == "┌─ W\n S\n ✓ x\n└─"
    titled = aa.make_figure("terminal", title="W", body={"checklist": dict(CHECK, title="Inner")})
    assert aa.figure_text(titled).splitlines()[1:3] == [" Inner", ""]


def test_nested_kinds_without_a_renderer_refuse_the_whole_figure(monkeypatch):
    monkeypatch.delitem(aa._FIGURE_ANSI, "diagram")   # stands in for a kind without a terminal renderer
    spec = aa.make_figure("compare", title="C", sides=[
        {"label": "A", "body": {"diagram": aa.figure_template("diagram")["data"]}}, {"label": "B"}])
    with pytest.raises(ValueError, match="figure text requires"):
        aa.figure_text(spec)
    with pytest.raises(ValueError, match="figure text requires"):
        aa.figure_render(spec, "ansi")


def test_untitled_rendering_strips_only_leading_blank_lines():
    figure = aa.validate_figure(aa.make_figure("checklist", title="T", **CHECK))
    assert aa._figure_term("checklist", figure["data"], "none").splitlines()[0] == "T"
    assert aa._indent(["a", "", "b"], "> ") == ["> a", "", "> b"]
