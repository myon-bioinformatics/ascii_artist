"""figure_html(spec, css="none") and figure_css (spec §24.1): the default stays byte-identical; none leaves out every
<style> block, and figure_css gives those blocks once for the host page."""
import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import ascii_artist as aa  # noqa: E402

STYLE = re.compile(r"<style>(.*?)</style>", re.S)


def figures():
    found = {}
    for path in sorted((ROOT / "tests" / "fixtures").glob("*.toon")):
        try:
            found["fixture:" + path.name] = aa.parse_figure(path.read_bytes(), input_format="toon")
        except ValueError:
            continue
    found.update({"template:" + kind: aa.figure_template(kind) for kind in aa.FIGURE_KINDS})
    return found


FIGURES = figures()


def made_of(block, pieces):
    """Whether block is a concatenation of pieces (each may repeat)."""
    reach = {0}
    for start in range(len(block) + 1):
        if start in reach:
            reach |= {start + len(piece) for piece in pieces if block.startswith(piece, start)}
    return len(block) in reach


@pytest.mark.parametrize("name", sorted(FIGURES))
def test_none_drops_exactly_the_style_blocks_figure_css_gives(name):
    spec = FIGURES[name]
    embedded = aa.figure_html(spec)
    assert aa.figure_html(spec, css="embedded") == embedded
    bare = aa.figure_html(spec, css="none")
    assert "<style" not in bare and bare == STYLE.sub("", embedded)
    css = aa.figure_css([spec])
    kinds = aa._figure_kinds(aa.validate_figure(spec), {spec["kind"]})
    pieces = [block for kind in kinds for block in aa._FIGURE_CSS.get(kind, ())]
    assert all(made_of(block, pieces) for block in STYLE.findall(embedded)), name
    assert all(piece in css for piece in pieces)


def test_figure_css_takes_kinds_figures_or_nothing():
    everything = aa.figure_css()
    assert everything == aa.figure_css(aa.FIGURE_KINDS) == aa.figure_css(list(reversed(aa.FIGURE_KINDS)))
    assert all(block in everything for blocks in aa._FIGURE_CSS.values() for block in blocks)
    assert len(everything) == len("".join({block: None for blocks in aa._FIGURE_CSS.values() for block in blocks}))
    assert aa.figure_css("tree") == aa.figure_css(["tree"]) == aa._TREE_CSS + aa._TREE_BRANCHES_CSS
    assert aa.figure_css(["flow", "axis", "checklist", "grid", "panel", "set-relation"]) == ""
    assert aa.figure_css([]) == ""
    frames = FIGURES["fixture:context-compaction-frames.toon"]
    assert aa.figure_css(frames) == aa.figure_css([frames])
    assert aa._STRIP_CSS in aa.figure_css(frames) and aa._BITS_CSS not in aa.figure_css(frames)
    hub = FIGURES["fixture:toolchain-hub-bento.toon"]
    assert aa._TERM_CSS in aa.figure_css([hub]) and aa._HUB_CSS in aa.figure_css([hub])
    panel = aa.make_figure("panel", title="P", figures=[aa.figure_template("tree"), aa.figure_template("bits")])
    assert aa.figure_css([panel]) == aa.figure_css(["bits", "tree"]) == aa._BITS_CSS + aa._SEM_CSS + aa._TREE_CSS + aa._TREE_BRANCHES_CSS
    assert aa.figure_css(["tree", "tree"]) == aa.figure_css("tree")


@pytest.mark.parametrize("call, error", [
    (lambda: aa.figure_css(["svg"]), ValueError), (lambda: aa.figure_css([{"kind": "tree"}]), ValueError),
    (lambda: aa.figure_html(aa.figure_template("tree"), css="inline"), ValueError),
    (lambda: aa.figure_html(aa.figure_template("tree"), css=None), ValueError),
])
def test_bad_css_choices(call, error):
    with pytest.raises(error):
        call()


def test_cli_css(tmp_path, capsys):
    source = tmp_path / "tree.json"
    spec = FIGURES["fixture:model-roles-tree.toon"]
    source.write_text(json.dumps(spec), encoding="utf-8")

    def run(*argv):
        try:
            rc = aa.main(["figure", str(source), *argv])
        except SystemExit as exc:
            rc = exc.code
        return (rc, *capsys.readouterr())

    assert run()[:2] == (0, aa.figure_html(spec) + "\n")
    assert run("--css", "embedded")[:2] == (0, aa.figure_html(spec) + "\n")
    assert run("--css", "none")[:2] == (0, aa.figure_html(spec, css="none") + "\n")
    rc, out, err = run("--css", "none", "--format", "text")
    assert rc == 2 and out == "" and "--css applies to --format html only" in err
    rc, out, err = run("--css", "inline")
    assert rc == 2 and "invalid choice" in err


def test_figure_css_once_keeps_each_shared_block_once_on_a_page():
    """#264: a page of figures drawn with their embedded <style> (as a Markdown host's fences do) keeps each shared
    block once: the first copy stays, later copies and the <style> they leave empty go, the markup is unchanged."""
    terminal, diagram = FIGURES["template:terminal"], FIGURES["fixture:batch-comparison.toon"]
    host = "<style>main{margin:0}</style><style></style>"
    page = host + "<main>" + "".join(aa.figure_html(spec) for spec in [terminal, diagram] * 10) + "</main>"
    assert (page.count(".aa-term{"), page.count("@container ascii-card-rows")) == (10, 10)
    once = aa.figure_css_once(page)
    assert (once.count(".aa-term{"), once.count("@container ascii-card-rows")) == (1, 1)
    assert once.startswith(host) and STYLE.sub("", once) == STYLE.sub("", page)
    css = "".join(STYLE.findall(once))
    blocks = {block for kind in aa._FIGURE_CSS.values() for block in kind if block in page}
    assert blocks and all(css.count(block) == 1 for block in blocks)
    assert aa.figure_css_once(once) == once
    assert len(page) - len(once) >= 9 * (len(aa._TERM_CSS) + len(aa._CARD_DIAGRAM_LINE_CSS))
    for spec in FIGURES.values():   # one figure: its own rules stay, each shared block at most once
        drawn = aa.figure_html(spec)
        alone = aa.figure_css_once(drawn)
        assert STYLE.sub("", alone) == STYLE.sub("", drawn)
        assert all(block in "".join(STYLE.findall(alone)) for block in STYLE.findall(drawn) if block in blocks)
