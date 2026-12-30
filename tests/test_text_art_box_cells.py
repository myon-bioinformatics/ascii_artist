"""A box's literal terminal cells also form aligned, fixed browser rows."""
import html
import re
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import ascii_artist as aa  # noqa: E402


@pytest.mark.parametrize("style", ("single", "double", "rounded", "ascii", "heavy"))
@pytest.mark.parametrize("align", ("left", "center", "right"))
@pytest.mark.parametrize("text", ("本日は休館です", "左に寄せる\nleft", "日本語\r\nA B", "🖼\nabc", "e\u0301\n日本"))
def test_mixed_box_uses_the_same_cells_as_its_generator(style, align, text):
    args = dict(art="box", text=text, style=style, align=align)
    auto = aa.make_figure("text-art", **args)
    explicit = aa.make_figure("text-art", **args, font="cell-mono")
    legacy = aa.make_figure("text-art", **args, font="mono")
    expected = aa.generate_box(text, style=style, align=align)
    content = aa.figure_html(auto)
    assert aa.figure_html(explicit) == content
    assert aa.figure_text(auto) == aa.figure_text(explicit) == aa.figure_text(legacy) == expected
    pre = re.search(r"<pre[^>]*>(.*?)</pre>", content, re.S)[1]
    assert html.unescape(re.sub(r"<[^>]+>", "", pre)) == expected
    assert "line-height:1;" in content and "white-space:pre;" in content
    assert "overflow-x:auto" in content and "height:1em;vertical-align:top" in content
    # The box uses display_width, even when a pictograph differs from the
    # emoji-capable width used by render_table. No altered source or pads.
    widths = []
    for line, source in zip(pre.split("\n"), expected.split("\n"), strict=True):
        cells = sum(map(int, re.findall(r"width:(\d+)ch", line)))
        assert cells == aa.display_width(source)
        widths.append(cells)
    assert len(set(widths)) == 1
    assert "<span " not in aa.figure_html(legacy)
    assert html.escape(expected) in aa.figure_html(legacy)


def test_titled_wrapped_box_and_its_shadow_keep_all_cell_rows():
    args = dict(art="box", text="長い文章です。\nxyz", style="rounded", box_title="メモ", width=10, padding=0, shadow=True)
    figure = aa.make_figure("text-art", **args)
    expected = aa.generate_box(args["text"], style="rounded", title="メモ", width=10, padding=0, shadow=True)
    body = re.search(r"<pre[^>]*>(.*?)</pre>", aa.figure_html(figure), re.S)[1]
    assert html.unescape(re.sub(r"<[^>]+>", "", body)) == expected
    assert len({sum(map(int, re.findall(r"width:(\d+)ch", line))) for line in body.split("\n")}) == 1
    assert aa.figure_text(figure) == expected
    # Explicit opt-out and unrelated default projections are unchanged.
    ascii_box = aa.make_figure("text-art", art="box", text="plain ASCII")
    assert aa.figure_html(ascii_box) == aa.figure_html(aa.make_figure("text-art", art="box", text="plain ASCII", font="mono"))
    table = aa.make_figure("text-art", art="table", rows=[["日本語", "a"]])
    assert aa.figure_html(table) == aa.figure_html(aa.make_figure("text-art", art="table", rows=[["日本語", "a"]], font="mono"))


def test_panel_does_not_drop_any_box_style():
    titles = ("single（細い線）", "double（二重線）", "ascii（半角の記号）", "heavy（太い線）")
    figures = [aa.make_figure("text-art", art="box", title=title, text=text, style=style, align=align)
               for title, style, text, align in zip(titles, ("single", "double", "ascii", "heavy"),
                   ("左に寄せる\nleft", "右に寄せる\nright", "中央\ncenter", "左に寄せる\nleft"),
                   ("left", "right", "center", "left"), strict=True)]
    panel = aa.make_figure("panel", title="box の style", columns=2, figures=figures)
    result = aa.figure_html(panel)
    assert result.count('<figure class="aa-text-art"') == 4
    assert re.findall(r'<figcaption style="font-weight:700">(.*?)</figcaption>', result) == list(titles)
    assert result.count("overflow-x:auto;line-height:1;") == 4
    for figure in figures:
        assert aa.figure_html(figure) in result
