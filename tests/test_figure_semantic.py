"""figure_html(spec, variant="semantic") (spec §24.1): bits, sequence, compare and icon-array as standard elements.
classic stays byte-identical (figure-html-sha256.json); semantic has its own pins. Regenerate those with
python tests/test_figure_semantic.py and review the diff."""
import hashlib
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import ascii_artist as aa  # noqa: E402

PINS = ROOT / "tests" / "fixtures" / "figure-semantic-sha256.json"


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


def current_pins():
    """Only the figures whose semantic HTML differs from classic: the four kinds and what holds them."""
    pins = {}
    for name, spec in FIGURES.items():
        semantic = aa.figure_html(spec, variant="semantic")
        if semantic != aa.figure_html(spec):
            pins[name] = hashlib.sha256(semantic.encode("utf-8")).hexdigest()
    return pins


def test_semantic_matches_its_pins_and_classic_is_the_default():
    assert current_pins() == json.loads(PINS.read_text(encoding="utf-8"))
    for spec in FIGURES.values():
        assert aa.figure_html(spec, variant="classic") == aa.figure_html(spec)


class Tags(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags, self.open = [], []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))
        self.open.append(tag)

    def handle_endtag(self, tag):
        assert self.open and self.open[-1] == tag, (tag, self.open[-3:])
        self.open.pop()


def parse(markup):
    tags = Tags()
    tags.feed(markup)
    assert tags.open == []
    return tags.tags


BITS = aa.make_figure("bits", title="B<1>", columns=4, caption="注", rows=[
    {"label": "IP", "cells": [{"text": "192", "tone": "info"}, {"text": "1"}, {"text": "2"}, {"text": "3"}]},
    {"label": "", "cells": [{"text": "a"}] * 4}],
    spans=[{"from": 2, "to": 3, "label": "中&", "tone": "success"}])


def test_bits_is_a_table_with_row_headers_and_a_spanning_footer():
    markup = aa.figure_html(BITS, variant="semantic", css="none")
    assert markup.startswith('<figure class="aa-sem aa-sem-bits" data-aa-variant="semantic"><table><caption>B&lt;1&gt;'
                             '</caption><tbody><tr><th scope="row">IP</th><td style="--aa-c:#318ca8">192</td>')
    assert ('<tfoot><tr><th scope="row">範囲</th><td></td><td style="--aa-c:#27865e" colspan="2">中&amp;</td>'
            '<td></td></tr></tfoot></table><p>注</p></figure>') in markup
    assert '<tr><th scope="row"></th><td style="--aa-c:#617083">a</td>' in markup
    assert "div" not in [tag for tag, _ in parse(markup)]
    plain = aa.make_figure("bits", title="B", columns=2, rows=[{"label": "", "cells": [{"text": "x"}, {"text": "y"}]}],
                           spans=[{"from": 1, "to": 1, "label": "左"}])
    assert '<td style="--aa-c:#617083">左</td><td></td></tr>' in aa.figure_html(plain, variant="semantic")
    assert "tfoot" not in aa.figure_html(aa.make_figure("bits", title="B", columns=1, rows=[
        {"label": "", "cells": [{"text": "x"}]}]), variant="semantic")


def test_sequence_is_an_ordered_list_of_sentences():
    spec = FIGURES["fixture:arp-four-party-sequence.toon"]
    markup = aa.figure_html(spec, variant="semantic", css="none")
    items = re.findall(r'<li data-seq-message="(\d+)"[^>]*>(.*?)</li>', markup)
    assert [number for number, _ in items] == ["1", "2", "3", "4"]
    assert items[2][1] == "端末 → PC C（届かない）：（同じ問い）"
    assert items[3][1].startswith('<span class="aa-sem-phase">応答（4〜4）</span>PC B → 端末（返信）：')
    assert '<li style="--aa-c:#318ca8"><span aria-hidden="true">💻</span> 端末</li>' in markup
    assert "<ol>" in markup and "div" not in [tag for tag, _ in parse(markup)]


def test_compare_is_two_figures_in_a_group_and_nested_figures_follow_the_variant():
    spec = FIGURES["fixture:drawn-vs-picked-compare.toon"]
    markup = aa.figure_html(spec, variant="semantic", css="none")
    assert markup.count('<div class="aa-sem-sides" role="group"') == 1
    assert '<figure style="--aa-c:#c44747"><figcaption>AIに描かせた時</figcaption><p>' in markup
    assert '<div data-sem-same-title><figure class="aa-sem aa-sem-icon-array"' in markup
    assert '<p><strong>✓ 絵柄がそろう</strong></p>' in markup
    other = aa.make_figure("compare", title="C", sides=[
        {"label": "左", "tone": "info", "body": {"sequence": aa.figure_template("sequence")["data"]}},
        {"label": "右", "tone": "danger", "verdict": ""}])
    markup = aa.figure_html(other, variant="semantic")
    assert '<div><figure class="aa-sem aa-sem-sequence"' in markup and "<strong>" not in markup
    frames = FIGURES["fixture:growing-icon-frames.toon"]
    assert 'class="aa-frames"' in aa.figure_html(frames, variant="semantic")
    assert "aa-sem-icon-array" in aa.figure_html(frames, variant="semantic")
    assert "aa-sem" not in aa.figure_html(frames)
    # A nested figure follows the outer call, and the variant does not leak to the next call.
    assert aa._HTML_VARIANT.get() is None


def test_icon_array_is_a_meter_with_hidden_glyphs():
    spec = aa.make_figure("icon-array", title="T", icon="●", total=5, lit=2, label="二つ")
    assert aa.figure_html(spec, variant="semantic", css="none") == (
        '<figure class="aa-sem aa-sem-icon-array" data-aa-variant="semantic"><figcaption>T</figcaption>'
        '<p><meter min="0" max="5" value="2">2/5</meter> 二つ（2/5）</p><p class="aa-sem-icons" aria-hidden="true">●●'
        '<span class="aa-sem-off">●●●</span></p></figure>')
    full = aa.make_figure("icon-array", title="T", icon="●", total=2, lit=2)
    assert aa.figure_html(full, variant="semantic", css="none").endswith(
        '2/2</p><p class="aa-sem-icons" aria-hidden="true">●●</p></figure>')


def test_other_kinds_stay_classic_and_css_none_and_figure_css_cover_semantic():
    for name, spec in FIGURES.items():
        semantic = aa.figure_html(spec, variant="semantic")
        if not any(kind in aa._figure_kinds(aa.validate_figure(spec), {spec["kind"]})
                   for kind in aa._FIGURE_HTML_SEMANTIC):
            assert semantic == aa.figure_html(spec), name
        bare = aa.figure_html(spec, variant="semantic", css="none")
        assert "<style" not in bare and bare == re.sub(r"<style>.*?</style>", "", semantic, flags=re.S)
        assert all(block in aa.figure_css([spec]) for block in re.findall(r"<style>(.*?)</style>", semantic, re.S)
                   if block == aa._SEM_CSS)
    for kind in aa._FIGURE_HTML_SEMANTIC:
        assert aa._SEM_CSS in aa.figure_css(kind)
    for name in ("fixture:drawn-vs-picked-compare.toon", "fixture:growing-icon-frames.toon", "template:icon-array"):
        assert "meter" in [tag for tag, _ in parse(aa.figure_html(FIGURES[name], variant="semantic"))]


def test_bad_variant_and_the_cli(tmp_path, capsys):
    with pytest.raises(ValueError, match="invalid figure variant"):
        aa.figure_html(BITS, variant="plain")
    source = tmp_path / "bits.json"
    source.write_text(json.dumps(BITS), encoding="utf-8")

    def run(*argv):
        try:
            rc = aa.main(["figure", str(source), *argv])
        except SystemExit as exc:
            rc = exc.code
        return (rc, *capsys.readouterr())

    assert run("--variant", "semantic")[:2] == (0, aa.figure_html(BITS, variant="semantic") + "\n")
    assert run("--variant", "semantic", "--css", "none")[:2] == (
        0, aa.figure_html(BITS, variant="semantic", css="none") + "\n")
    assert run("--variant", "classic")[:2] == (0, aa.figure_html(BITS) + "\n")
    rc, out, err = run("--variant", "semantic", "--format", "text")
    assert rc == 2 and out == "" and "--variant applies to --format html only" in err
    rc, out, err = run("--variant", "plain")
    assert rc == 2 and "invalid choice" in err


def write_pins(path=PINS):
    path.write_text(json.dumps(current_pins(), ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return path


def test_the_pin_writer_writes_the_pinned_file(tmp_path):
    assert write_pins(tmp_path / "pins.json").read_text(encoding="utf-8") == PINS.read_text(encoding="utf-8")


if __name__ == "__main__": print("wrote", write_pins().relative_to(ROOT))  # noqa: E701
