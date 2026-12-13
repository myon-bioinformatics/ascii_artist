"""figure_text, terminal frames and the branches tree: one figure, rich HTML and plain terminal text."""
import re

import pytest

import ascii_artist as aa

MOTION = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.IGNORECASE)
ESCAPE = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")


def frames_spec():
    return aa.make_figure("terminal", title="列", command="queue watch", frames=[
        {"label": "9:00", "lines": ["🟦🟦⬜ 2人", "窓口 1"]},
        {"label": "9:10", "lines": ["🟦⬜⬜ 1人"]},
    ])


def branches_spec():
    return aa.make_figure("tree", title="道具の地図", layout="branches", nodes=[
        {"label": "書く", "tone": "info", "children": [{"label": "Markdown", "icon": "📝"}, {"label": "TOON", "icon": "🧾"}]},
        {"label": "描く", "tone": "accent", "children": [{"label": "ascii_artist", "icon": "🔤"}]},
    ])


def test_terminal_frames_step_with_native_radios_only():
    html = aa.figure_html(frames_spec())
    assert not MOTION.search(html)
    assert html.count('type="radio"') == 2 and html.count(" checked") == 1
    assert '<pre tabindex="0" aria-label="9:10">🟦⬜⬜ 1人</pre>' in html
    assert ".aa-term-frames>label:has(>input:checked)+pre{display:block}" in html
    assert html == aa.figure_html(frames_spec())                 # same source, same HTML
    # Two identical windows on one page: no ids to collide, and each window is its own form (its own radio group).
    page = html + aa.figure_html(frames_spec())
    assert " id=" not in page and " for=" not in page
    assert page.count('<form class="aa-term-frames">') == 2 and page.count("</form>") == 2
    assert re.search(r'<label><input type="radio" name="aa-term-[0-9a-f]{12}" checked>9:00</label>', html)


def test_a_window_without_frames_keeps_its_bytes():
    plain = aa.figure_html(aa.figure_template("terminal"))
    assert ".aa-term-frames" not in plain and aa._TERM_FRAMES_CSS not in plain
    assert plain.startswith('<figure class="aa-term"><style>' + aa._TERM_CSS + '</style>')
    assert aa._TERM_FRAMES_CSS in aa.figure_html(frames_spec())


def test_terminal_frames_are_validated():
    with pytest.raises(ValueError, match="1..64"):
        aa.make_figure("terminal", title="x", frames=[])
    with pytest.raises(ValueError, match="duplicate"):
        aa.make_figure("terminal", title="x", frames=[{"label": "a", "lines": []}, {"label": "a", "lines": []}])
    with pytest.raises(ValueError, match="not both"):
        aa.make_figure("terminal", title="x", frames=[{"label": "a", "lines": []}],
                       body={"tree": aa.figure_template("tree")["data"]["nodes"]})
    with pytest.raises(ValueError):
        aa.make_figure("terminal", title="x", frames=[{"label": "a", "lines": ["\x1b[31m"]}])
    tabbed = aa.make_figure("terminal", title="x", frames=[{"label": "a", "lines": ["a\tb"]}])
    assert tabbed["data"]["frames"][0]["lines"] == ["a       b"]


def test_branches_tree_keeps_the_nested_list_and_colours_categories():
    html = aa.figure_html(branches_spec())
    assert '<figure class="aa-tree aa-tree-branches">' in html and not MOTION.search(html)
    assert html.count('<li style="--aa-c:') == 2
    assert aa.figure_html(aa.make_figure("tree", title="t", nodes=[{"label": "a"}])).count("aa-tree-branches") == 0
    with pytest.raises(ValueError, match="tone needs a tag"):
        aa.make_figure("tree", title="t", nodes=[{"label": "a", "children": [{"label": "b", "tone": "info"}]}],
                       layout="branches")
    with pytest.raises(ValueError):
        aa.make_figure("tree", title="t", nodes=[{"label": "a"}], layout="radial")


def test_figure_text_is_plain_unicode_for_a_terminal():
    assert aa.figure_text(branches_spec()) == "\n".join([
        "道具の地図", "├─ 書く", "│  ├─ 📝 Markdown", "│  └─ 🧾 TOON", "└─ 描く", "   └─ 🔤 ascii_artist"])
    text = aa.figure_text(frames_spec())
    every = aa.figure_text(aa.make_figure("terminal", title="t", frames=[{"label": f"{n}", "lines": [f"line {n}"]}
                                                                         for n in range(64)]))
    assert all(f"── {n} ──\nline {n}" in every for n in range(64))             # every frame of the record is readable
    assert text.splitlines() == ["┌─ 列", "$ queue watch", "── 9:00 ──", "🟦🟦⬜ 2人", "窓口 1",
                                 "── 9:10 ──", "🟦⬜⬜ 1人", "└─"]
    for kind in ("tree", "terminal", "prompt", "algorithm"):
        out = aa.figure_text(aa.figure_template(kind))
        assert out and "<" not in out and not ESCAPE.search(out), kind
        assert ESCAPE.sub("", re.sub(r"\x1b\[[0-9;]*m", "", aa.figure_text(aa.figure_template(kind), color=True))) == out
    window = aa.make_figure("terminal", title="w", body={"tree": {"nodes": [{"label": "a", "children": [{"label": "b"}]}]}})
    assert aa.figure_text(window).splitlines() == ["┌─ w", " └─ a", "    └─ b", "└─"]
    assert aa.figure_text(aa.make_figure("tree", title="t", nodes=[{"label": "a\u202eb"}])).endswith("a\\u202eb")


def test_figure_text_refuses_kinds_without_a_text_rendering(monkeypatch):
    monkeypatch.delitem(aa._FIGURE_ANSI, "diagram")   # stands in for a kind without a terminal renderer
    with pytest.raises(ValueError, match="figure text requires"):
        aa.figure_text(aa.figure_template("diagram"))
    window = aa.make_figure("terminal", title="w", body={"checklist": aa.figure_template("checklist")["data"]})
    assert "○ Item" in aa.figure_text(window)                         # a checklist body draws as its own figure
    with pytest.raises(ValueError, match="checklist has no text rendering yet"):
        aa._terminal_text(aa.validate_figure(window)["data"], aa._term_literal, lambda text, tone: text)


def test_frame_lines_take_a_tone_and_emphasis_in_html_and_terminal_alike():
    spec = aa.make_figure("terminal", title="強調", frames=[{"label": "1", "lines": [
        "ふつう", {"text": "⚠️ 注意 <b>", "tone": "warning", "strong": True}, {"text": "情報", "tone": "info"},
        {"text": "太字だけ", "strong": True}, {"text": "そのまま", "strong": False}]}])
    html = aa.figure_html(spec)
    assert ('<span style="color:#e6b45c"><strong>⚠️ 注意 &lt;b&gt;</strong></span>\n'
            '<span style="color:#6cc4e0">情報</span>\n<strong>太字だけ</strong>\nそのまま</pre>') in html
    assert aa.figure_text(spec).splitlines()[2:7] == ["ふつう", "⚠️ 注意 <b>", "情報", "太字だけ", "そのまま"]
    ansi = aa.figure_text(spec, color=True)
    assert "\x1b[33m\x1b[1m⚠️ 注意 <b>\x1b[22m\x1b[0m" in ansi and "\x1b[36m情報\x1b[0m" in ansi
    assert "\x1b[1m太字だけ\x1b[22m" in ansi
    for bad in ({"text": "x", "tone": "pink"}, {"text": "x", "strong": "yes"}, {"text": "x", "size": 2}, {"tone": "info"}):
        with pytest.raises(ValueError):
            aa.make_figure("terminal", title="x", frames=[{"label": "a", "lines": [bad]}])
