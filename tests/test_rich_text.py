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
    assert ".aa-term-frames>input:checked+label+pre{display:block}" in html
    assert html == aa.figure_html(frames_spec())                 # same source, same radio group name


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
    assert text.splitlines() == ["┌─ 列", "$ queue watch", "── 9:00 ──", "🟦🟦⬜ 2人", "窓口 1",
                                 "── 9:10 ──", "🟦⬜⬜ 1人", "└─"]
    for kind in ("tree", "terminal", "prompt", "algorithm"):
        out = aa.figure_text(aa.figure_template(kind))
        assert out and "<" not in out and not ESCAPE.search(out), kind
        assert ESCAPE.sub("", re.sub(r"\x1b\[[0-9;]*m", "", aa.figure_text(aa.figure_template(kind), color=True))) == out
    window = aa.make_figure("terminal", title="w", body={"tree": {"nodes": [{"label": "a", "children": [{"label": "b"}]}]}})
    assert aa.figure_text(window).splitlines() == ["┌─ w", " └─ a", "    └─ b", "└─"]
    assert aa.figure_text(aa.make_figure("tree", title="t", nodes=[{"label": "a\u202eb"}])).endswith("a\\u202eb")


def test_figure_text_refuses_kinds_without_a_text_rendering():
    with pytest.raises(ValueError, match="figure text requires"):
        aa.figure_text(aa.figure_template("flow"))
