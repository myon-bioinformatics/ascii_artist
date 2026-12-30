"""_FIGURE_ANSI: the module-level kind -> terminal renderer table that figure_text dispatches through."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ascii_artist as aa  # noqa: E402


def test_the_table_lists_the_text_kinds_in_their_documented_order():
    assert aa._TEXT_KINDS == tuple(aa._FIGURE_ANSI) == (
        "card-board", "checklist", "tree", "prompt", "algorithm", "terminal", "icon-array", "grid", "frames", "compare", "bits", "sequence", "chat-scene", "flow", "axis", "panel", "diagram", "set-relation", "ui-mock", "bento", "text-art", "diagram-diff")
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


def test_text_art_is_each_generators_own_text_and_diagram_diff_is_the_comparison_figure():
    """The plain-text generators and compare_diagram_figures are figure kinds: a document names them like any other, the
    generator's text is kept literally in HTML and in the terminal, and oversized or mistyped arguments are refused."""
    drawn = {"banner": (dict(text="OK"), aa.banner("OK")),
             "box": (dict(text="Hello", style="rounded", box_title="t"), aa.generate_box("Hello", style="rounded", title="t")),
             "table": (dict(rows=[["a", "1"]], headers=["k", "v"]), aa.render_table([["a", "1"]], headers=["k", "v"])),
             "square": (dict(size=2), aa.generate_square(2)), "triangle": (dict(height=2), aa.generate_triangle(2)),
             "diamond": (dict(half_height=2), aa.generate_diamond(2)),
             "json-tree": (dict(data={"a": [1]}), aa.json_tree('{"a": [1]}')),
             "branch": (dict(root="r", branches=["x", "y"], target="e"), aa.branch("r", ["x", "y"], "e"))}
    assert set(drawn) == set(aa._TEXT_ART)
    for art, (args, expected) in drawn.items():
        figure = aa.make_figure("text-art", art=art, title="T", **args)
        assert aa.figure_text(figure) == "T\n" + expected, art
        import html
        assert "<pre" in aa.figure_html(figure) and html.escape(expected) in aa.figure_html(figure), art
        fixed = aa.make_figure("text-art", art=art, title="T", font="cell-mono", **args)
        assert aa.figure_text(fixed) == aa.figure_text(figure), art
        assert "font-variant-ligatures:none" in aa.figure_html(fixed), art
        assert aa.parse_figure(aa.figure_markdown(figure).split("\n", 1)[1].rsplit("```", 1)[0]) == figure
    assert aa.parse_figure("text-art:\n  art: banner\n  text: OK\n", input_format="toon")["data"] == {"art": "banner", "text": "OK"}
    for bad in (dict(art="square", size=10**5), dict(art="nope"), dict(art="banner"), dict(art="banner", text="A", size=3),
                dict(art="box", text=5), dict(art="json-tree", source='{"a":[1]}'), dict(art="json-tree", data=(1, 2)), dict(art="table", rows=[["a"]] * 65)):
        with pytest.raises(ValueError):
            aa.make_figure("text-art", **bad)
    before = {"title": "B", "layout": "cards", "nodes": [{"id": "a", "label": "A"}], "edges": []}
    after = {"title": "A", "layout": "cards", "nodes": [{"id": "a", "label": "A"}, {"id": "b", "label": "B"}],
             "edges": [{"source": "a", "target": "b"}]}
    diff = aa.make_figure("diagram-diff", before=before, after=after, title="変更点")
    assert "+ B" in aa.figure_text(diff) and "ノード 1/0/0/1" in aa.figure_text(diff) and "配置" not in aa.figure_text(diff) and "変更点" in aa.figure_html(diff)
    with pytest.raises(ValueError):
        aa.make_figure("diagram-diff", before=before, after={"title": "x", "nodes": [], "edges": []})


def test_cell_mono_is_an_optional_font_not_a_new_table_renderer():
    from html import unescape
    import re

    source = dict(art="table", style="single", headers=["長い日本語ヘッダー", "測定値（小）"],
                  rows=[["A", "1"], ["日本語", "2"], ["🖼画像", "3"], ["e\u0301", "🇯🇵"], ["👩‍💻", "<&>"]])
    normal = aa.make_figure("text-art", **source)
    fixed = aa.make_figure("text-art", **source, font="cell-mono")
    assert aa.figure_html(normal) == aa.figure_html(aa.make_figure("text-art", **source, font="mono"))
    assert aa.figure_text(normal) == aa.figure_text(fixed)
    rendered = aa.figure_html(fixed)
    pre = re.search(r"<pre[^>]*>(.*?)</pre>", rendered, re.S).group(1)
    assert unescape(re.sub("<[^>]+>", "", pre)) == "\n".join(aa._text_art_lines(fixed["data"]))
    for line, source_line in zip(pre.splitlines(), aa._text_art_lines(fixed["data"])):
        assert sum(map(int, re.findall(r"width:(\d+)ch", line))) == aa._cell_width(source_line)
    assert aa.parse_figure(aa.figure_markdown(fixed).split("\n", 1)[1].rsplit("```", 1)[0]) == fixed
    with pytest.raises(ValueError, match="text-art font"):
        aa.make_figure("text-art", **source, font="unknown")
