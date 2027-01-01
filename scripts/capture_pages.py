"""Capture asserted ASCII output, card flows, axes, status grids and canonical diagnostics with Chromium.

Browser dependencies belong to this CI tool, never to ascii_artist.py.
The shared CSS is embedded from the pinned PySaiyanWeBoo dependency, so no asset is fetched.
"""
from __future__ import annotations

import argparse, hashlib, html, json, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"
sys.path.insert(0, str(ROOT))
import ascii_artist as art


def _fixture(filename: str) -> dict:
    """Read fresh CI input; rendering and validation stay with the providers."""
    return art._toon_codec().loads((FIXTURES / filename).read_text(encoding="utf-8"), strict=True)


def _figure(filename: str) -> dict:
    """One figure fixture, read and validated by ascii_artist's own TOON reader."""
    return art.parse_figure((FIXTURES / filename).read_bytes(), input_format="toon")


def _show(page, theme: str, body: str) -> None:
    """The page each check opens: the mobile viewport, flow_css in ``theme`` and ``body`` in one ui-page main."""
    page.set_content('<meta name="viewport" content="width=device-width,initial-scale=1">'
                     '<style>' + art.flow_css(theme=theme) + '</style><main class="ui-page">' + body + '</main>')


def sample_output() -> str:
    return art.branch("Request <&>", ["Parse", "Render"], target="Done",
                      charset="ascii") + "\n\n" + art.get_template("cat")


def write_sample(site: Path) -> str:
    """The evidence page: ascii_artist's own semantic HTML (stdlib-only library, CSS consumer-owned) inside
    PySaiyanWeBoo's page shell, so the page is self-contained and styled like the other repositories'."""
    output = sample_output()
    import pysaiyanweboo  # the pinned git dependency in the dev group
    from pswlib import page as pagelib

    body = (
        '<main class="ui-page"><img src="./icon.png" width="80" height="80" alt="ascii_artist icon">'
        '<h1 class="ui-title">ASCII output evidence</h1>'
        f'<section class="ui-panel"><pre class="ui-output">{html.escape(output)}</pre></section></main>'
    )
    page = pagelib.render_document(trusted_html=body, title="ASCII output evidence", css=pysaiyanweboo.core_css(),
                                         favicon="./favicon.png", touch_icon="./icon.png")
    (site / "ascii-output.html").write_text(page, encoding="utf-8")
    return output



CARD_CAPTURES = tuple(f"flow-{theme}-{width}.png"
                      for theme in ("github-like", "modern") for width in (320, 1280))


def card_sample() -> dict:
    """Exercise HTML escaping, empty notes and Unicode code-point boundaries."""
    return {
        "title": "入力 <&> \"Build\"",
        "sources_label": "入力ソース",
        "sources": [
            {"title": "😀" * 120, "note": ""},
            {"title": "Python <script>not executable</script>", "note": "入力"},
        ],
        "steps": [{"title": "検査", "note": "界" * 240}],
    }


def write_card_samples(site: Path) -> dict:
    spec = card_sample()
    for theme in ("github-like", "modern"):
        (site / f"flow-{theme}.html").write_text(art.flow_document(spec, theme=theme), encoding="utf-8")
    return spec


def capture_card_flows(page, base: str, results: Path, spec: dict) -> None:
    """Actual Chromium checks; the browserless fixture tests cannot replace these."""
    from playwright.sync_api import expect

    for theme, background in (("github-like", "rgb(255, 255, 255)"),
                              ("modern", "rgb(13, 17, 23)")):
        for width in (320, 1280):
            page.set_viewport_size({"width": width, "height": 900})
            page.goto(base + f"/flow-{theme}.html")
            expect(page.locator(".ui-flow-card")).to_have_count(3)
            expect(page.locator(".ui-flow-card-note")).to_have_count(2)
            expect(page.locator("script")).to_have_count(0)
            assert page.locator(".ui-flow-caption").text_content() == spec["title"]
            assert page.locator(".ui-flow-card-title").all_text_contents() == [
                card["title"] for card in spec["sources"] + spec["steps"]]
            assert page.locator(".ui-flow-step .ui-flow-card-note").text_content() == spec["steps"][0]["note"]
            style = page.locator("body").evaluate("el => getComputedStyle(el).backgroundColor")
            assert style == background, (theme, style)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "flow overflows viewport"
            for box in page.locator(".ui-flow-card").all():
                assert box.evaluate("el => getComputedStyle(el).boxSizing") == "border-box"
            sources = page.locator(".ui-flow-source").evaluate_all(
                "els => els.map(el => ({x:el.getBoundingClientRect().x,y:el.getBoundingClientRect().y}))")
            if width == 320:
                assert sources[0]["x"] == sources[1]["x"] and sources[1]["y"] > sources[0]["y"]
            else:
                assert sources[0]["y"] == sources[1]["y"] and sources[1]["x"] > sources[0]["x"]
            page.screenshot(path=results / f"flow-{theme}-{width}.png", full_page=True, animations="disabled")
    # The fragment is independently usable with the in-memory stylesheet.
    page.set_content('<style>' + art.flow_css() + '</style>' + art.flow_html(spec))
    expect(page.locator("figure.ui-flow")).to_have_count(1)
    expect(page.locator("script, link")).to_have_count(0)
    assert page.locator(".ui-flow-sources").evaluate("el => getComputedStyle(el).display") == "grid"
    assert page.locator(".ui-flow-card-title").first.text_content() == spec["sources"][0]["title"]
    page.set_viewport_size({"width": 1280, "height": 900})


def assert_card_diagrams(page):
    """Exercise the actual card diagram HTML in the existing Chromium lane."""
    from playwright.sync_api import expect

    for filename, left_id, right_id in (
        ("grouped-diagram.toon", "decl", "obs"),
        ("branch-diagram.toon", "normal", "abnormal"),
        ("lifecycle-diagram.toon", "success", "failure"),
    ):
        spec = _figure(filename)
        fragment = art.figure_html(spec)
        for theme in ("github-like", "modern"):
            for width in (320, 1280):
                page.set_viewport_size({"width": width, "height": 900})
                _show(page, theme, fragment)
                expect(page.locator("[data-diagram-node]")).to_have_count(len(spec["data"]["nodes"]))
                expect(page.locator("[data-diagram-edge-source]")).to_have_count(len(spec["data"]["edges"]))
                expect(page.locator("script")).to_have_count(0)
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                left = page.locator(f'[data-diagram-node="{left_id}"]').bounding_box()
                right = page.locator(f'[data-diagram-node="{right_id}"]').bounding_box()
                assert left and right
                if width == 320:
                    assert right["y"] >= left["y"] + left["height"], (filename, left, right)
                else:
                    assert right["x"] >= left["x"] + left["width"], (filename, left, right)
                assert left["width"] > 0 and right["width"] > 0
                if filename == "lifecycle-diagram.toon":
                    markers = page.locator("[data-diagram-step-marker]")
                    expect(markers).to_have_count(5)
                    assert markers.all_text_contents() == ["1", "2", "3", "4", "5"]
                    previous = None
                    for step in range(1, 6):
                        section = page.locator(f'[data-diagram-step="{step}"]')
                        marker = section.locator("[data-diagram-step-marker]").bounding_box()
                        title = section.locator(".ui-flow-card-title").bounding_box()
                        assert marker and title and marker["width"] > 0
                        assert marker["x"] + marker["width"] <= title["x"]
                        if previous is not None:
                            assert marker["y"] > previous
                        previous = marker["y"]
                    expect(page.locator("[aria-current]")).to_have_count(0)
    line_specs = [(filename, _figure(filename))
                  for filename in ("handoff-lines.toon", "parallel-lanes.toon",
                                   "mutation-comparison.toon", "batch-comparison.toon", "compact-roles.toon",
                                   "evidence-reuse.toon", "snapshot-transfer.toon")]
    line_specs.append(("currency", composition_sample()["figures"]["currency"]))
    line_specs.append(("labelled-cache-branches", art.make_figure(
        "diagram", title="キャッシュ検査（模式）", layout="cards", connections="lines",
        nodes=[{"id": n, "label": label} for n, label in
               (("a", "キャッシュ"), ("b", "復元"), ("c", "直接探索"))],
        rows=[["a"], ["b", "c"]],
        edges=[{"source": "a", "target": "b", "label": "保存済み", "tone": "success"},
               {"source": "a", "target": "c", "label": "未保存", "style": "dashed"}])))
    for filename, spec in line_specs:
        fragment = art.figure_html(spec)
        for theme in ("github-like", "modern"):
            for width in (320, 1280):
                page.set_viewport_size({"width": width, "height": 900})
                _show(page, theme, fragment)
                expect(page.locator("[data-diagram-node]")).to_have_count(len(spec["data"]["nodes"]))
                expect(page.locator("[data-diagram-edge-source]")).to_have_count(len(spec["data"]["edges"]))
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                if filename == "compact-roles.toon":
                    expect(page.locator("[data-diagram-icon-marker]")).to_have_count(6)
                    continue
                paths = page.locator("[data-diagram-line-source]")
                expect(paths).to_have_count(len(spec["data"]["edges"]))
                heads = page.locator("[data-diagram-arrow-target]")
                expect(heads).to_have_count(len({e["target"] for e in spec["data"]["edges"]}))
                for head in heads.all():
                    assert head.is_visible() == (width == 1280)
                # Local arrows remain present/accessibly named even when the
                # wide connector is shown. Check actual SVG endpoints against
                # the centers and adjoining boundaries of each source/target.
                errors = paths.evaluate_all("""paths => paths.flatMap(p => {
                    const node = id => [...document.querySelectorAll('[data-diagram-node]')]
                        .find(n => n.dataset.diagramNode === id).getBoundingClientRect();
                    const svg = p.ownerSVGElement;
                    const visible = getComputedStyle(svg).display !== 'none';
                    if (!visible) return [{visible:false}];
                    const a = node(p.dataset.diagramLineSource), b = node(p.dataset.diagramLineTarget);
                    const map = pt => new DOMPoint(pt.x, pt.y).matrixTransform(p.getScreenCTM());
                    const start = map(p.getPointAtLength(0)), end = map(p.getPointAtLength(p.getTotalLength()));
                    const rail = svg.querySelector('[data-diagram-shared-line]');
                    if (rail) {
                        const origin = map(rail.getPointAtLength(0));
                        const bounds = rail.getBBox();
                        const railY = map(new DOMPoint(0,bounds.y+bounds.height)).y;
                        const left = map(new DOMPoint(bounds.x,0)).x;
                        const right = map(new DOMPoint(bounds.x+bounds.width,0)).x;
                        return [{visible:true, x1:Math.abs(origin.x-a.x-a.width/2),
                            y1:Math.abs(origin.y-a.bottom), x2:Math.abs(end.x-b.x-b.width/2),
                            y2:Math.abs(end.y-b.top), branch:Math.max(Math.abs(start.x-end.x),
                                Math.abs(start.y-railY), left-start.x, start.x-right)}];
                    }
                    return [{visible:true, x1:Math.abs(start.x-a.x-a.width/2),
                        y1:Math.abs(start.y-a.bottom), x2:Math.abs(end.x-b.x-b.width/2),
                        y2:Math.abs(end.y-b.top)}];
                })""")
                assert all(e["visible"] == (width == 1280) for e in errors), (filename, errors)
                if width == 1280:
                    assert all(max(e[k] for k in ("x1", "y1", "x2", "y2")) <= 2
                               and e.get("branch", 0) <= 2 for e in errors), (filename, errors)
                if filename == "labelled-cache-branches":
                    labels = page.locator("[data-diagram-route-label]")
                    assert labels.all_text_contents() == ["保存済み", "未保存"]
                    assert all(label.is_visible() == (width == 1280) for label in labels.all())
                    assert page.locator('[data-diagram-line-target="c"]').get_attribute("stroke-dasharray") == "5 4"
                if filename == "currency":
                    rail = page.locator("[data-diagram-shared-line]")
                    expect(rail).to_have_count(1)
                    assert rail.is_visible() == (width == 1280)
                    assert page.locator('[data-diagram-line-target="b"]').get_attribute("stroke-dasharray") == "5 4"
                    if width == 320:
                        for target in ("a", "b", "c"):
                            assert page.locator(f'[data-diagram-edge-target="{target}"]').is_visible()
    page.set_viewport_size({"width": 1280, "height": 900})


def assert_strip_diagrams(page):
    """The 12 agent-pattern strips and the strip-extras fixture stay inside 320 to 1280 px."""
    from playwright.sync_api import expect

    board = _fixture("agent-pattern-board.toon")["data"]
    specs = [(card["id"], art.make_figure("diagram", title=card["title"], **card["diagram"]))
             for card in board["cards"]]
    specs.append(("strip-extras", _figure("strip-extras.toon")))
    for identity, spec in specs:
        fragment = art.figure_html(spec)
        for theme in ("github-like", "modern"):
            for width in (320, 360, 1280):
                page.set_viewport_size({"width": width, "height": 900})
                _show(page, theme, fragment)
                expect(page.locator("[data-strip-node]")).to_have_count(len(spec["data"]["nodes"]))
                expect(page.locator("script")).to_have_count(0)
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (identity, width)
                assert page.evaluate(
                    "[...document.querySelectorAll('figure *')].every(el => {"
                    " const r = el.getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth; })"
                ), (identity, theme, width)
                if identity == "strip-extras":
                    expect(page.locator(".aa-strip-tick")).to_have_count(2)
                    expect(page.locator(".aa-strip-group [data-strip-node]")).to_have_count(3)
    page.set_viewport_size({"width": 1280, "height": 900})


def assert_card_board(page):
    """The agent-pattern card-board (grid and rows layouts) stays inside 320 to 1280 px."""
    from playwright.sync_api import expect

    spec = _figure("agent-pattern-board.toon")
    rows = json.loads(json.dumps(spec))
    rows["data"]["layout"] = "rows"
    del rows["data"]["columns"]
    for layout, figure in (("grid", spec), ("rows", rows)):
        fragment = art.figure_html(figure)
        for theme in ("github-like", "modern"):
            for width in (320, 360, 600, 1280):
                page.set_viewport_size({"width": width, "height": 900})
                _show(page, theme, fragment)
                cards = page.locator("[data-board-card]")
                expect(cards).to_have_count(12)
                expect(page.locator(".aa-board-table tbody tr")).to_have_count(12)
                expect(page.locator("script")).to_have_count(0)
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (layout, width)
                assert page.evaluate(
                    "[...document.querySelectorAll('figure *')].every(el => {"
                    " const r = el.getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth; })"
                ), (layout, theme, width)
                tops = [cards.nth(i).bounding_box()["y"] for i in range(4)]
                if layout == "grid" and width == 1280:
                    # Up to four 15rem tracks; the host's content width decides how many fit.
                    assert tops[0] == tops[1] == tops[2], tops
                elif layout == "rows" or width < 600:
                    # One card per line: rows always, the grid below two 15rem tracks.
                    assert tops == sorted(set(tops)), (layout, width, tops)
    page.set_viewport_size({"width": 1280, "height": 900})


def assert_still_frames(page):
    """The frames figure stays static and inside 320 to 1280 px; panels stack below 40rem."""
    from playwright.sync_api import expect

    fragment = art.figure_html(_figure("context-compaction-frames.toon"))
    for theme in ("github-like", "modern"):
        for width in (320, 360, 600, 1280):
            page.set_viewport_size({"width": width, "height": 900})
            _show(page, theme, fragment)
            items = page.locator(".aa-frames-item")
            expect(items).to_have_count(4)
            expect(page.locator("script")).to_have_count(0)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (theme, width)
            assert page.evaluate(
                "[...document.querySelectorAll('figure *')].every(el => {"
                " const r = el.getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth; })"
            ), (theme, width)
            assert page.evaluate(
                "[...document.querySelectorAll('figure, figure *')].every(el => {"
                " const s = getComputedStyle(el); return s.animationName === 'none'"
                " && s.transitionDuration === '0s'; })"
            ), (theme, width)
            tops = [items.nth(i).bounding_box()["y"] for i in range(4)]
            if width == 1280:
                assert tops[0] == tops[1] == tops[2] == tops[3], tops
            elif width < 600:
                assert tops == sorted(set(tops)), (width, tops)
    page.set_viewport_size({"width": 1280, "height": 900})


def assert_frames_guide(page):
    """Native controls select only their own guide; printed output retains all steps."""
    from playwright.sync_api import expect

    spec = _figure("context-compaction-frames.toon")
    spec["data"]["guide"] = True
    spec["data"]["frames"][1]["label"] = "長い日本語 ABC123 検証"
    spec["data"]["frames"][1]["reply"] = "独立した表示の確認"
    fragment = art.figure_html(spec) * 2

    def check(width):
        guides = page.locator(".aa-guide")
        expect(guides).to_have_count(2)
        first, second = guides.nth(0), guides.nth(1)
        count = len(spec["data"]["frames"])
        for guide in (first, second):
            expect(guide.locator('input[type="radio"]')).to_have_count(count)
            expect(guide.locator('input:checked')).to_have_count(1)
            expect(guide.locator("section:visible")).to_have_count(1)
            expect(guide.locator("section").first).to_be_visible()
        first.locator("label").nth(1).click()
        expect(first.locator("input").nth(1)).to_be_checked()
        expect(first.locator("section:visible")).to_have_count(1)
        expect(first.locator("section:visible")).to_contain_text("独立した表示の確認")
        expect(second.locator("input").first).to_be_checked()
        expect(second.locator("section").first).to_be_visible()
        first.locator("input").nth(1).focus()
        page.keyboard.press("ArrowLeft")
        expect(first.locator("input").first).to_be_checked()
        expect(first.locator("section").first).to_be_visible()
        expect(second.locator("input").first).to_be_checked()
        try:
            page.emulate_media(media="print")
            for guide in (first, second):
                expect(guide.locator("section:visible")).to_have_count(count)
        finally:
            page.emulate_media(media="screen")
        for guide in (first, second):
            expect(guide.locator("section:visible")).to_have_count(1)

    assert_static_fits(page, fragment, check)


def assert_chat_scene(page):
    """Every chat-scene stage is a static CSS state inside 320 to 1280 px."""
    from playwright.sync_api import expect

    spec = _figure("chat-scene-dim-others.toon")
    effects = {"none": ("1", "none"), "dim_others": ("0.5", "none"),
               "darken_others": ("1", "brightness(0.5)"), "gray_others": ("1", "grayscale(1)")}
    for stage, (opacity, effect) in effects.items():
        figure = json.loads(json.dumps(spec))
        figure["data"]["stage"] = stage
        if stage == "none":
            del figure["data"]["speaker"]
        fragment = art.figure_html(figure)
        for theme in ("github-like", "modern"):
            for width in (320, 360, 600, 1280):
                page.set_viewport_size({"width": width, "height": 900})
                _show(page, theme, fragment)
                expect(page.locator(".aa-chat-msg")).to_have_count(2)
                expect(page.locator("script")).to_have_count(0)
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (stage, width)
                assert page.evaluate(
                    "[...document.querySelectorAll('figure *')].every(el => {"
                    " const r = el.getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth; })"
                ), (stage, theme, width)
                assert page.evaluate(
                    "[...document.querySelectorAll('figure, figure *')].every(el => {"
                    " const s = getComputedStyle(el); return s.animationName === 'none'"
                    " && s.transitionDuration === '0s'; })"
                ), (stage, theme, width)
                taro = page.evaluate("(() => { const s = getComputedStyle(document.querySelector("
                                     "'[data-chat-cast=\"taro\"]')); return [s.opacity, s.filter]; })()")
                mina = page.evaluate("(() => { const s = getComputedStyle(document.querySelector("
                                     "'[data-chat-cast=\"mina\"]')); return [s.opacity, s.filter]; })()")
                assert taro == [opacity, effect], (stage, taro)
                assert mina == ["1", "none"], (stage, mina)
                you = page.locator('[data-chat-who="you"]').bounding_box()
                bot = page.locator('[data-chat-who="mina"]').bounding_box()
                assert you["x"] + you["width"] > bot["x"] + bot["width"], (stage, width)
    page.set_viewport_size({"width": 1280, "height": 900})


AXIS_CAPTURES = tuple(f"axis-{theme}-{direction}-{width}.png"
                      for theme in ("github-like", "modern")
                      for direction in ("ltr", "rtl") for width in (320, 1280))


def axis_sample(direction: str) -> dict:
    # Illustrative input, not measured data; actual evidence is recorded by capture_axes.
    return {
        "schema": "ascii-artist-axis/1", "title": "運行予定の模式図",
        "min": 0, "max": 3, "ticks": 3,
        "tick_labels": ["開始", "中間保存ABC123確認", "完了予定XYZ456確認", "終了"],
        "rows": [
            {"label": "検証対象の処理", "segments": [{"from": 0, "to": 3, "tone": "success", "endpoints": False}]},
            {"label": "異常検査", "markers": [{"value": 2, "symbol": "cross", "tone": "danger", "label": "異常検出地点"}]},
        ],
        "regions": [
            {"from": 0.6, "to": 1.2, "label": "保存領域", "tone": "info"},
            {"from": 1.7, "to": 2.3, "label": "再開領域", "tone": "warning"},
        ],
        "legend": [
            {"label": "正常な処理の実行結果", "tone": "success"},
            {"label": "意図的な異常発生時の処理", "tone": "danger"},
        ],
        "direction": direction,
    }


def axis_document(spec: dict, theme: str) -> str:
    import pysaiyanweboo
    from pswlib import page as pagelib

    return pagelib.render_document(
        trusted_html='<main class="ui-page">' + art.figure_html(art.make_figure("axis", **spec)) + '</main>',
        title=spec["title"], theme=theme, css=pysaiyanweboo.core_css(theme=theme))


def _axis_labels(spec):
    """Declared labels, in SVG order, for the explicit-tick capture fixtures."""
    labels = [*spec["tick_labels"], *(r["label"] for r in spec["regions"] if r.get("label"))]
    for row in spec["rows"]:
        labels.append(row["label"])
        labels.extend(m["label"] for m in row.get("markers", ()) if m.get("label"))
    return labels


def _assert_svg_labels(paint, expected):
    """BTK measures readability. The fixture determines coverage independently of the DOM."""
    assert expected and paint["count"] == len(expected), (expected, paint)
    assert [item["label"] for item in paint["items"]] == expected, (expected, paint)
    assert paint["status"] == "pass", paint


def capture_axes(page, results: Path, platform_adapter) -> None:
    """Use the pinned BTK geometry checker; only axis-specific contracts live here."""
    from unittest.mock import Mock
    from btklib.svg_text import evaluate_svg_text, observe_svg_text
    from playwright.sync_api import expect

    figure = "figure.ascii-artist-axis"
    scroll = figure + " > [data-axis-scroll]"
    svg = scroll + " > svg"
    text = lambda i: f"{svg} > text:nth-of-type({i})"
    legend = lambda i: f"{figure} > div > span:nth-of-type({i})"
    region = lambda i: f"{svg} > rect:nth-of-type({i})"
    evidence = []

    def record(case, probe, observation):
        evidence.append({"case": case, "probe": probe,
                         "measurement": "browser-geometry", "input_kind": "illustrative",
                         **observation})
        (results / "axis-layout.json").write_text(
            json.dumps(evidence, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def inspect(selectors, shape_selectors, direction, *, reachable=False):
        # Static glyphs are not interactive controls. Rectangular hit tests
        # would reject legitimate whitespace inside SVG text and outlined shapes.
        check = platform_adapter.layout_checkpoint(page, selectors, targets=[], duration_ms=250)
        outer = page.locator(figure).bounding_box()
        canvas = page.locator(svg).bounding_box()
        assert outer and canvas, "axis figure/SVG missing"
        bounds = []
        shape_boxes = {}
        for box in check["boxes"] + check["final_boxes"]:
            limit = canvas if box["selector"].startswith(svg + " > ") else outer
            if not platform_adapter.contains_box(limit, box):
                bounds.append(box["selector"])
        for selector in shape_selectors:
            box = page.locator(selector).bounding_box()
            shape_boxes[selector] = box
            if not box or not platform_adapter.contains_box(canvas, box):
                bounds.append(selector)
        # Order in the DOM stays numerical; the on-screen coordinates reverse.
        # Reuse the same checkpoint instead of observing the tick geometry again.
        tick_boxes = {box["selector"]: box for box in check["final_boxes"]}
        centers = [tick_boxes[text(i)]["x"] + tick_boxes[text(i)]["width"] / 2
                   for i in range(1, 5) if text(i) in tick_boxes]
        ordered = all((b > a if direction == "ltr" else b < a)
                      for a, b in zip(centers, centers[1:]))
        paint = observe_svg_text(page.locator(svg + " > text"), background_selector="body",
                                 minimum_css_px=12, minimum_contrast=4.5)
        access = None
        if reachable:
            for selector in selectors:
                if not selector.startswith(svg + " > "):
                    platform_adapter.assert_in_view(page.locator(selector), page)
            access = platform_adapter.horizontal_scroll_checkpoint(
                page.locator(scroll),
                selectors=[selector for selector in selectors if selector.startswith(svg + " > ")],
                page_vertical=True)
        return {"btk": check, "paint": paint, "scroll_access": access,
                "outside_container": sorted(set(bounds)),
                "tick_order_ok": len(centers) == 4 and ordered,
                "tick_centers": centers, "svg_box": canvas, "figure_box": outer,
                "region_boxes": shape_boxes}

    def assert_clean(observation, case, selectors, expected):
        # A native-size canvas may extend beyond its local scroll viewport.
        # Retain that witness, then require every declared label to be reachable.
        check = observation["btk"]
        verdict = platform_adapter.evaluate_layout_checkpoint(check)
        assert verdict["complete"] and not check["overlaps"], (case, observation)
        assert all(reason.startswith("outside:") for reason in verdict["failed"]), (case, observation)
        access = observation["scroll_access"]
        assert [entry["selector"] for entry in access["targets"]] == [
            selector for selector in selectors if selector.startswith(svg + " > ")], (case, observation)
        assert access["ok"] and access["restored"] and access["page_restored"], (case, observation)
        _assert_svg_labels(observation["paint"], expected)
        assert not observation["outside_container"], (case, observation)
        assert observation["tick_order_ok"], (case, observation)

    for theme in ("github-like", "modern"):
        for direction in ("ltr", "rtl"):
            spec = axis_sample(direction)
            document = axis_document(spec, theme)
            for width in (320, 1280):
                case = f"{theme}-{direction}-{width}"
                page.set_viewport_size({"width": width, "height": 900})

                def reset():
                    page.set_content(document, wait_until="load")
                    page.evaluate("() => document.fonts.ready")

                reset()
                expected = _axis_labels(spec)
                expect(page.locator(figure)).to_have_count(1)
                expect(page.locator(svg)).to_have_count(1)
                assert page.locator(figure + " > figcaption").text_content() == spec["title"]
                expect(page.locator(svg + " > rect")).to_have_count(2)
                expect(page.locator(svg + " > path")).to_have_count(1)
                expect(page.locator(svg + " > circle")).to_have_count(0)
                expect(page.locator(figure + " > div > span")).to_have_count(2)
                assert page.locator(figure + " > div > span > span:last-child").all_text_contents() == [
                    item["label"] for item in spec["legend"]]
                expect(page.locator("script")).to_have_count(0)
                # Do not include region fills or the axis itself in text pairwise
                # checks: bands deliberately cross the grid and segment lines.
                selectors = [figure + " > figcaption", *(text(i) for i in range(1, len(expected)+1)),
                             legend(1), legend(2)]
                shapes = [region(1), region(2)]
                measured = Mock(wraps=inspect)
                normal = measured(selectors, shapes, direction, reachable=True)
                record(case, "normal", normal)
                assert_clean(normal, case, selectors, expected)
                receipt = json.dumps(normal, sort_keys=True)
                item = normal["paint"]["items"][0]
                strict = evaluate_svg_text(item, minimum_css_px=item["font_css_px"] + 1,
                                           minimum_contrast=4.5)
                assert strict["status"] == "fail" and "font_css_px" in strict["failed"]
                assert measured.call_count == 1
                assert json.dumps(normal, sort_keys=True) == receipt
                evidence[-1]["strict_font_policy"] = {
                    "minimum_css_px": item["font_css_px"] + 1, "failed": strict["failed"]}
                # Confirm the recorded region geometry follows the numeric axis
                # in both directions, independently of DOM ordering.
                tick_x = [page.locator(text(i)).evaluate("e => +e.getAttribute('x')") for i in (1, 4)]
                for i, reg in enumerate(spec["regions"], 1):
                    a, b = sorted(tick_x[0] + (tick_x[1] - tick_x[0]) * v / 3
                                  for v in (reg["from"], reg["to"]))
                    actual = page.locator(region(i)).evaluate(
                        "e => [+e.getAttribute('x'), +e.getAttribute('width')]")
                    assert abs(actual[0] - a) <= .01 and abs(actual[1] - (b-a)) <= .01, (case, actual)
                page.screenshot(path=results / f"axis-{case}.png", full_page=True, animations="disabled")

                # Each fault starts from the same canonical rendering; no mutated
                # HTML is published, and only its specific witness counts as a pass.
                probes = [
                    ("tick-overlap", text(2), text(3), "overlap"),
                    ("region-label-overlap", text(5), text(6), "overlap"),
                    ("legend-overlap", legend(1), legend(2), "overlap"),
                    ("long-tick-outside", text(1 if direction == "rtl" else 4), None, "long"),
                    ("region-outside", region(2), None, "outside-svg"),
                    ("legend-outside", legend(2), None, "outside-html"),
                    ("tick-order-reversed", text(1), text(4), "reverse"),
                    ("whole-svg-shrink", svg, None, "shrink"),
                    ("blank-tick-label", text(1), None, "blank"),
                    ("zero-width-space-tick-label", text(1), None, "blank"),
                    ("word-joiner-tick-label", text(1), None, "blank"),
                    ("missing-svg-label", text(len(expected)), None, "missing"),
                    ("unreachable-scroll", scroll, None, "unreachable"),
                    ("vertical-clipping", scroll, None, "vertical-clipping"),
                ]
                for name, first, second, fault in probes:
                    reset()
                    if name == "legend-overlap":
                        page.locator(second).evaluate("""(e, selector) => {
                            const a=document.querySelector(selector).getBoundingClientRect(), b=e.getBoundingClientRect();
                            e.style.transform='translate('+(a.x-b.x)+'px,'+(a.y-b.y)+'px)';
                        }""", first)
                    elif fault == "overlap":
                        page.locator(second).evaluate(
                            "(e, selector) => e.setAttribute('x', document.querySelector(selector).getAttribute('x'))", first)
                    elif fault == "blank":
                        blank = {
                            "blank-tick-label": "\u00a0\u3000\u00a0",
                            "zero-width-space-tick-label": "\u00a0\u200b\u3000\u00a0",
                            "word-joiner-tick-label": "\u00a0\u2060\u3000\u00a0",
                        }[name]
                        page.locator(first).evaluate("(e, value) => e.textContent=value", blank)
                    elif fault == "long":
                        page.locator(first).evaluate("e => e.textContent='界'.repeat(40)")
                    elif fault == "outside-svg":
                        page.locator(first).evaluate("e => e.setAttribute('x', e.ownerSVGElement.viewBox.baseVal.width + 30)")
                    elif fault == "outside-html":
                        page.locator(first).evaluate("e => e.style.transform='translateX('+innerWidth+'px)'")
                    elif fault == "shrink":
                        # At 320 px this is the former responsive style that
                        # silently passed geometry checks with ~4 px labels.
                        page.locator(svg).evaluate(
                            "(e, width) => {e.style.width=width;e.style.minWidth='0'}",
                            "100%" if width == 320 else "160px")
                    elif fault == "missing":
                        page.locator(first).evaluate("e => e.remove()")
                    elif fault == "unreachable":
                        page.locator(scroll).evaluate(
                            "e => {e.style.width='100px';e.style.overflow='clip'}")
                    elif fault == "vertical-clipping":
                        # Preserve the SVG labels and horizontal extent; hide only extra vertical content.
                        page.locator(scroll).evaluate("""e => {
                            e.style.position = "relative";
                            e.style.overflowY = "hidden";
                            const marker = document.createElement("i");
                            marker.setAttribute("aria-hidden", "true");
                            marker.style.cssText = "position:absolute;left:0;width:1px;height:20px;top:" +
                                (e.clientHeight + 32) + "px";
                            e.append(marker);
                        }""")
                    else:
                        page.locator(svg + " > text").evaluate_all("""els => {
                            const xs=els.slice(0,4).map(e=>e.getAttribute('x')).reverse();
                            els.slice(0,4).forEach((e,i)=>e.setAttribute('x',xs[i]));
                        }""")
                    observation = inspect(selectors, shapes, direction,
                                          reachable=fault in ("unreachable", "vertical-clipping"))
                    record(case, name, observation)
                    assert observation["btk"]["complete"], (case, name, observation)
                    if fault == "overlap":
                        assert not observation["btk"]["ok"] and any(
                            set(o["selectors"]) == {first, second} for o in observation["btk"]["overlaps"]
                        ), (case, name, observation)
                    elif fault == "blank":
                        item = observation["paint"]["items"][0]
                        assert item["advance"] > 0, (case, name, item)
                        assert observation["paint"]["status"] == "fail" and "blank_label" in item["failed"], (
                            case, name, observation)
                    elif fault == "shrink":
                        assert observation["paint"]["status"] == "fail" and any(
                            "font_css_px" in item["failed"] for item in observation["paint"]["items"]
                        ), (case, name, observation)
                    elif fault == "missing":
                        check = observation["btk"]
                        verdict = platform_adapter.evaluate_layout_checkpoint(check)
                        assert not verdict["ok"] and "missing_or_ambiguous:" + first in verdict["failed"], (
                            case, name, observation)
                        assert {"selector": first, "count": 0} in check["unmatched"], (case, name, observation)
                        # Readability of surviving labels is not coverage of the declared labels.
                        paint = observation["paint"]
                        assert paint["status"] == "pass" and paint["count"] == len(expected) - 1, (
                            case, name, observation)
                        assert [item["label"] for item in paint["items"]] == expected[:-1], (
                            case, name, observation)
                    elif fault == "unreachable":
                        assert "not_local_scroller" in observation["scroll_access"]["failed"], (
                            case, name, observation)
                    elif fault == "vertical-clipping":
                        access = observation["scroll_access"]
                        assert access["failed"] == ["vertical_clipping"] and not access["ok"], (
                            case, name, observation)
                        assert access["vertical_extent"] > access["height"], (case, name, access)
                        assert [row["selector"] for row in access["targets"]] == [
                            selector for selector in selectors if selector.startswith(svg + " > ")], (case, access)
                        assert all(row["failed"] == [] for row in access["targets"]), (case, access)
                        assert access["restored"] and access["page_restored"], (case, access)
                    elif fault == "reverse":
                        assert not observation["tick_order_ok"], (case, name, observation)
                    else:
                        assert first in observation["outside_container"], (case, name, observation)
                reset()
                restored = inspect(selectors, shapes, direction, reachable=True)
                record(case, "restored", restored)
                assert_clean(restored, case, selectors, expected)
    page.set_viewport_size({"width": 1280, "height": 900})


STATUS_GRID_CAPTURES = tuple(f"status-grid-{theme}-{width}.png"
                             for theme in ("github-like", "modern") for width in (320, 1280))


def status_grid_sample() -> dict:
    """Fresh illustrative grid; real measurements and mutations belong to the browser check."""
    return {
        "figure": {
            "schema": "ascii-artist-figure/1", "kind": "grid",
            "data": {
                "matrix": [[0] + [1] * 7 + [0] for _ in range(8)],
                "title": "観測地点",
                "items": [
                    {"value": 0, "char": ".", "color": "#16a34a", "label": "正常・復元"},
                    {"value": 1, "char": "!", "color": "#d97706", "label": "異常注入・検出確認"},
                ],
                "row_labels": [f"条件 {i}" for i in range(1, 9)],
                "column_labels": ["開始", "M", "F", "A", "MF", "MA", "FA", "MFA", "終了"],
                "cell_style": "blocks",
            },
        },
        "long_column_labels": ["日本語列名日本語列名日本語列名日本語列名日本語列名日本語列名異常", "異常検知ABC123異常検知ABC123異常検知ABC123確認", "F", "A", "MF", "MA", "FA", "MFA", "終了"],
        "stat_labels": ["画面・テーマ・方向", "意図的な異常", "全観測地点"],
        "title": "状態マトリクス",
        "card_title": "ブラウザ変異検査の構成（例）",
    }


def status_grid_statistics(rows):
    """Use canonical numeric summaries; this adapter only selects fixture labels."""
    from scripts.ascii_artist_support import cli_args

    sak = cli_args.load_vendored("ascii_artist_saka_metrics", ROOT / "vendor/saka_metrics.py")
    summary = sak.matrix_summary(rows, max_rows=64, max_columns=64)
    flagged = next((entry["count"] for entry in summary["frequencies"]
                    if entry["value"] == 1), 0)
    return (f'{summary["shape"][0]}条件', f"{flagged}件",
            f'{summary["cells"]["total"]}件'), summary["cells"]["total"]


def assert_status_grid(page, platform_adapter, results: Path) -> None:
    """Check glyph geometry, solid-colour contrast and exact matrix identity."""
    from unittest import TestCase

    from pswlib import page as pagelib
    from pswlib.forms import stat_tiles
    from pswlib.parts import card
    from pswlib.theme import core_css
    from btklib.svg_text import evaluate_svg_text, observe_svg_text
    from playwright.sync_api import expect

    sample = status_grid_sample()
    grid = art.validate_figure(sample["figure"])
    rows, labels = grid["data"]["matrix"], grid["data"]["row_labels"]
    counts, total_cells = status_grid_statistics(rows)
    stats = stat_tiles(tuple(zip(sample["stat_labels"], counts)))
    figure = "figure.ascii-artist-grid"
    label_selector = figure + " [data-grid-row-label]"
    column_selector = figure + " [data-grid-column-label]"
    cell_selector = figure + " rect[data-grid-row]"
    row_selectors = [f'{figure} [data-grid-row-label="{y}"]' for y in range(len(rows))]
    minimum_css_px, minimum_contrast = 12, 4.5
    evidence = []

    def record():
        (results / "status-grid-layout.json").write_text(
            json.dumps(evidence, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def col(x):
        return f'{figure} [data-grid-column-label="{x}"]'

    def cell(y, x):
        return f'{figure} rect[data-grid-row="{y}"][data-grid-column="{x}"]'

    def observe_columns(selector=column_selector):
        return observe_svg_text(
            page.locator(selector), background_selector=".ui-card",
            minimum_css_px=minimum_css_px, minimum_contrast=minimum_contrast)

    def require_columns(observation):
        if (observation["count"] != len(columns)
                or [item["label"] for item in observation["items"]] != columns):
            # Keep the witness for missing, reordered or substituted columns.
            case["unexpected_labels"] = observation
            record()
            raise AssertionError(observation)
        return observation["items"]

    def measurements():
        return require_columns(observe_columns())

    def first_measurement():
        # Paint faults target the first column or its descendants. Keep whole-grid
        # reads for baseline, identity faults and restoration, not each local fault.
        observation = observe_columns(col(0))
        case["paint_fault_observation_counts"].append(observation["count"])
        if (observation["count"] != 1
                or observation["items"][0]["label"] != columns[0]):
            case["unexpected_paint_target"] = observation
            record()
            raise AssertionError(observation)
        return observation["items"][0]

    def readable(item):
        return item["status"] == "pass"

    for variant, columns in (("short", grid["data"]["column_labels"]),
                             ("long", sample["long_column_labels"])):
        if variant == "long":
            assert [len(label) for label in columns[:2]] == [32, 32]
        data = {**grid["data"], "column_labels": columns}
        fragment = card(title=sample["card_title"],
                                     trusted_html=stats + art.figure_html(art.make_figure("grid", **data)))
        for theme in ("github-like", "modern"):
            document = pagelib.render_document(
                trusted_html='<main class="ui-page">' + fragment + '</main>',
                title=sample["title"], theme=theme, css=core_css(theme=theme))
            for width in (320, 1280):
                page.set_viewport_size({"width": width, "height": 900})
                page.set_content(document, wait_until="load")
                page.evaluate("() => document.fonts.ready")
                case = {"variant": variant, "theme": theme, "viewport_width": width,
                        "minimum_css_px": minimum_css_px, "minimum_contrast": minimum_contrast,
                        "groups": [], "faults": {}}
                evidence.append(case)
                record()
                assert page.locator(".ui-stat-value").all_text_contents() == list(counts)
                expect(page.locator(cell_selector)).to_have_count(total_cells)
                assert page.locator(label_selector).all_text_contents() == labels
                assert page.locator(cell_selector).evaluate_all(
                    "els => els.map(e => [+e.dataset.gridRow,+e.dataset.gridColumn,+e.dataset.gridValue])"
                ) == [[y, x, v] for y, row in enumerate(rows) for x, v in enumerate(row)]
                assert page.locator(figure + " > div > span > span:last-child").all_text_contents() == [
                    item["label"] for item in data["items"]]
                assert not page.locator(figure + " > details").evaluate("e => e.open")
                scroller_selector = figure + " > [data-grid-scroll]"
                scroller = page.locator(scroller_selector)
                canvas = scroller.locator("svg")
                scroller.scroll_into_view_if_needed()
                access = platform_adapter.horizontal_scroll_checkpoint(
                    scroller, require_scroll=variant == "long" and width == 320)
                case["scroll_access"] = access
                dimensions = {"client": access["width"], "content": access["extent"]}
                case["scroll_dimensions"] = dimensions
                record()
                assert access["ok"], (variant, theme, width, access)
                if variant == "long" and width == 320:
                    # Real CSS mutation, canonical rollback: a wide but hidden
                    # scrollport must not pass solely on measured dimensions.
                    from btklib.layout_permutation import apply_variant, restore_variant
                    undo = apply_variant(page, {
                        "css_styles": {scroller_selector: {"overflowX": "hidden"}}
                    }, [])
                    try:
                        hidden = platform_adapter.horizontal_scroll_checkpoint(
                            scroller, require_scroll=True)
                        case["faults"]["hidden_scroll"] = hidden
                        record()
                        assert not hidden["ok"] and "not_local_scroller" in hidden["failed"], hidden
                    finally:
                        restore_variant(page, undo)
                    restored = platform_adapter.horizontal_scroll_checkpoint(
                        scroller, require_scroll=True)
                    case["faults"]["restored_scroll"] = restored
                    record()
                    assert restored["ok"] and restored["restored"], restored
                    assert (restored["width"], restored["extent"], restored["offset"], restored["overflow"]) == (
                        access["width"], access["extent"], access["offset"], access["overflow"]), restored
                case["labels"] = measurements()
                case["header_css_px"] = page.locator(cell(0, 0)).evaluate(
                    "e => e.getBoundingClientRect().top - e.ownerSVGElement.getBoundingClientRect().top")
                record()
                assert all(map(readable, case["labels"])), case
                # Additional propositions must consume the same paint receipt,
                # not trigger another locator evaluation or alter observations.
                paint_receipt = json.dumps(case["labels"], sort_keys=True)
                item = case["labels"][0]
                case["paint_policy"] = {
                    "normal": evaluate_svg_text(item, minimum_css_px=minimum_css_px,
                                                minimum_contrast=minimum_contrast),
                    "strict": evaluate_svg_text(item, minimum_css_px=item["font_css_px"] + 1,
                                                minimum_contrast=minimum_contrast),
                }
                record()
                assert case["paint_policy"]["normal"]["status"] == "pass", case
                assert case["paint_policy"]["strict"]["status"] == "fail", case
                assert json.dumps(case["labels"], sort_keys=True) == paint_receipt
                line_counts = [len(item["lines"]) for item in case["labels"]]
                if variant == "long":
                    assert line_counts[:2] == [11, 11], case
                    assert case["header_css_px"] <= 260, case
                    # BTK validates ordered line labels against the group receipt.
                    # Reuse the captured long-label evidence; no browser re-read.
                    group = case["labels"][0]
                    lines = group["lines"]
                    assert evaluate_svg_text(group, minimum_css_px=minimum_css_px,
                                             minimum_contrast=minimum_contrast)["status"] == "pass"
                    for altered in (dict(group, lines=lines[::-1]),
                                    dict(group, lines=lines[:1], line_count=1)):
                        verdict = evaluate_svg_text(altered, minimum_css_px=minimum_css_px,
                                                    minimum_contrast=minimum_contrast)
                        assert verdict["status"] == "unsupported", verdict
                        assert "inconsistent_line_labels" in verdict["unsupported"], verdict
                    # A passing set of child runs must not validate a missing or
                    # nonopaque parent background. Mutate only the retained
                    # browser evidence; BTK owns the verdict, not this fixture.
                    missing_background = dict(group)
                    del missing_background["background"]
                    case["group_background_faults"] = {}
                    for name, altered in (
                            ("missing", missing_background),
                            ("translucent", dict(group, background="rgba(0, 0, 0, 0.5)"))):
                        verdict = evaluate_svg_text(altered, minimum_css_px=minimum_css_px,
                                                    minimum_contrast=minimum_contrast)
                        case["group_background_faults"][name] = verdict
                        record()
                        assert verdict["status"] == "unsupported", verdict
                        assert "opaque_srgb_background_required" in verdict["unsupported"], verdict
                        assert all(map(readable, verdict["lines"])), verdict
                    assert json.dumps(case["labels"], sort_keys=True) == paint_receipt

                def show(start, include_rows):
                    scroller.evaluate("""(e, args) => {
                        const rect = e.querySelector('rect[data-grid-row="0"][data-grid-column="'+args[0]+'"]');
                        e.scrollLeft = args[1] ? 0 : Math.max(0, e.scrollLeft +
                            rect.getBoundingClientRect().left - e.getBoundingClientRect().left - 2);
                    }""", [start, include_rows])

                def check_group(indices, include_rows):
                    show(indices[0], include_rows)
                    selectors = list(row_selectors) if include_rows else []
                    for x in indices:
                        if line_counts[x]:
                            selectors.extend(f"{col(x)} > tspan:nth-of-type({i+1})"
                                             for i in range(line_counts[x]))
                        else:
                            selectors.append(col(x))
                    selectors += [cell(y, x) for y in range(len(rows)) for x in indices]
                    check = platform_adapter.layout_checkpoint(page, selectors, targets=[], duration_ms=250)
                    outer = scroller.bounding_box()
                    svg = canvas.bounding_box()
                    case["groups"].append({"columns": list(indices), "rows": include_rows,
                                           "scroll_left": scroller.evaluate("e => e.scrollLeft"),
                                           "check": check})
                    record()
                    snapshot = json.dumps(check, sort_keys=True)
                    within = {"svg": svg, "scroller": outer}
                    strict = platform_adapter.evaluate_layout_checkpoint(check, within=within)
                    relaxed = platform_adapter.evaluate_layout_checkpoint(check, within=within, allow_overlap=True)
                    case["groups"][-1]["policy"] = {"strict": strict, "relaxed": relaxed, "within": within}
                    record()
                    assert strict["ok"] and relaxed["ok"], (variant, theme, width, check)
                    assert json.dumps(check, sort_keys=True) == snapshot

                if dimensions["content"] <= dimensions["client"]:
                    check_group(tuple(range(len(columns))), True)
                else:
                    # Check every adjacent pair, not just the first visible slice.
                    check_group((0,), True)
                    for x in range(len(columns) - 1):
                        check_group((x, x + 1), False)
                    assert scroller.evaluate("e => e.scrollLeft > 0"), case
                if variant == "long":
                    show(0, False)
                    first, second = page.locator(col(0)), page.locator(col(1))

                    # A name mutation must not let readable surviving labels
                    # stand in for the entire declared label set. The content
                    # and geometry stay unchanged; only the selector name moves.
                    first.evaluate("""e => {
                        e.setAttribute('data-mutated-grid-column-label',
                                       e.getAttribute('data-grid-column-label'));
                        e.removeAttribute('data-grid-column-label');
                    }""")
                    try:
                        missing = observe_columns()
                        case["faults"]["missing_column_identity"] = {
                            "observation": missing, "expected_count": len(columns),
                            "expected_index": 0,
                        }
                        record()
                        assert missing["count"] == len(columns) - 1, missing
                        assert missing["status"] == "pass", missing
                        assert [item["label"] for item in missing["items"]] == columns[1:]
                        assert page.locator(figure + " [data-mutated-grid-column-label]").all_text_contents() == columns[:1]
                        # Exercise the real guard against this mutation, reusing
                        # exactly the same browser receipt; no second observation.
                        try:
                            require_columns(missing)
                        except AssertionError as error:
                            assert error.args == (missing,), error
                            assert case.pop("unexpected_labels") == missing
                        else:
                            raise AssertionError("missing column identity was accepted")
                    finally:
                        page.locator(figure + " [data-mutated-grid-column-label]").evaluate("""e => {
                            e.setAttribute('data-grid-column-label',
                                           e.getAttribute('data-mutated-grid-column-label'));
                            e.removeAttribute('data-mutated-grid-column-label');
                        }""")
                    assert page.locator(column_selector).all_text_contents() == columns

                    case["paint_fault_observation_counts"] = []
                    first.evaluate("e => e.style.fontSize='.05px'")
                    tiny = first_measurement()
                    case["faults"]["tiny"] = tiny
                    record()
                    assert tiny["status"] == "fail" and tiny["font_css_px"] < minimum_css_px, tiny
                    first.evaluate("e => e.style.removeProperty('font-size')")

                    first_line = f"{col(0)} > tspan:nth-of-type(1)"
                    next_line = f"{col(0)} > tspan:nth-of-type(2)"
                    line = page.locator(next_line)
                    line.evaluate("e => e.style.fontSize='.05px'")
                    tiny_line = first_measurement()
                    case["faults"]["tiny_line"] = tiny_line
                    record()
                    assert tiny_line["status"] == "fail" and "font_css_px" in tiny_line["lines"][1]["failed"], tiny_line
                    assert tiny_line["lines"][0]["status"] == "pass", tiny_line
                    line.evaluate("e => e.style.removeProperty('font-size')")

                    # Positive boxes and a large font do not prove that SVG
                    # glyphs are painted, or distinguishable from the card.
                    for name, target, prop, value in (
                        ("fill_none", first, "fill", "none"),
                        ("transparent_fill", first, "fill", "rgba(0,0,0,0)"),
                        ("faint_fill", first, "fill-opacity", ".01"),
                        ("low_contrast", first, "fill", case["labels"][0]["background"]),
                        ("transparent_line", line, "fill-opacity", "0"),
                    ):
                        before = target.get_attribute("style")
                        target.evaluate("(e, change) => e.style.setProperty(...change)", [prop, value])
                        observation = first_measurement()
                        case["faults"][name] = observation
                        record()
                        failed_paint = observation["lines"][1] if target is line else observation
                        assert failed_paint["font_css_px"] >= minimum_css_px, observation
                        assert failed_paint["contrast_ratio"] < minimum_contrast, observation
                        assert observation["status"] == "fail", observation
                        target.evaluate("(e, before) => before === null ? e.removeAttribute('style') : e.setAttribute('style',before)", before)

                    for name, target, prop, value in (
                        ("hidden", first, "visibility", "hidden"),
                        ("transparent_parent", canvas, "opacity", "0"),
                    ):
                        before = target.get_attribute("style")
                        target.evaluate("(e, change) => e.style.setProperty(...change)", [prop, value])
                        observation = first_measurement()
                        check = platform_adapter.layout_checkpoint(
                            page, [col(0)], targets=[], duration_ms=250)
                        case["faults"][name] = {"label": observation, "check": check}
                        record()
                        assert observation["status"] == "fail" and not observation["visible"], observation
                        assert (check["complete"] and not check["ok"]
                                and f"invisible:{col(0)}" in check["failed"]), check
                        target.evaluate("(e, before) => before === null ? e.removeAttribute('style') : e.setAttribute('style',before)", before)
                    # 2 font faults, 5 paint faults, 2 visibility faults.
                    # Exercise the observation scope in the existing real browser lane.
                    assert case["paint_fault_observation_counts"] == [1] * 9, case
                    case["paint_restored_labels"] = measurements()
                    record()
                    assert all(map(readable, case["paint_restored_labels"])), case

                    original_y = line.get_attribute("y")
                    line.evaluate("(e, selector) => e.setAttribute('y',document.querySelector(selector).getAttribute('y'))",
                                  first_line)
                    unrelated_line = f"{col(0)} > tspan:nth-of-type(4)"
                    line_overlap = platform_adapter.layout_checkpoint(
                        page, [first_line, next_line, unrelated_line], targets=[], duration_ms=250)
                    case["faults"]["line_overlap"] = line_overlap
                    record()
                    assert line_overlap["complete"] and not line_overlap["ok"] and any(
                        set(o["selectors"]) == {first_line, next_line} for o in line_overlap["overlaps"]
                    ), line_overlap
                    snapshot = json.dumps(line_overlap, sort_keys=True)
                    strict = platform_adapter.evaluate_layout_checkpoint(line_overlap)
                    relaxed = platform_adapter.evaluate_layout_checkpoint(line_overlap, allow_overlap=True)
                    case["faults"]["line_overlap_policy"] = {"strict": strict, "relaxed": relaxed}
                    record()
                    assert not strict["ok"] and relaxed["ok"] and relaxed["accepted"], line_overlap
                    pair_policy = [(first_line, next_line)]
                    assert platform_adapter.evaluate_layout_checkpoint(
                        line_overlap, allow_overlap=pair_policy)["ok"], line_overlap
                    event = next(e for e in line_overlap["events"]
                                 if e["reason"] == f"overlap:{first_line}:{next_line}")
                    assert [box["selector"] for box in event["boxes"]] == [
                        first_line, next_line, unrelated_line]
                    same_frame = []
                    for name, boxes in (
                        ("missing_unrelated", event["boxes"][:-1]),
                        ("reordered", list(reversed(event["boxes"]))),
                    ):
                        altered = {**line_overlap, "events": [
                            {**e, "boxes": boxes} if e is event else e
                            for e in line_overlap["events"]]}
                        for policy in (True, pair_policy):
                            with TestCase().assertRaisesRegex(
                                ValueError, "complete finite positive boxes in every event"
                            ):
                                platform_adapter.evaluate_layout_checkpoint(
                                    altered, allow_overlap=policy)
                            same_frame.append({"mutation": name, "allow_overlap": policy})
                    assert len(same_frame) == 4
                    case["faults"]["same_frame_mutations"] = same_frame
                    record()
                    auxiliary_mutations = []
                    for field in ("occlusions", "shifts", "unmatched"):
                        assert field in line_overlap and field in event, line_overlap
                        without_global = {k: v for k, v in line_overlap.items() if k != field}
                        without_event = {**line_overlap, "events": [
                            {k: v for k, v in e.items() if k != field} if e is event else e
                            for e in line_overlap["events"]]}
                        for policy in (False, True, pair_policy):
                            for scope, altered in (("global", without_global), ("event", without_event)):
                                with TestCase().assertRaisesRegex(
                                    ValueError, f"inconsistent layout checkpoint {field} evidence"
                                ):
                                    platform_adapter.evaluate_layout_checkpoint(
                                        altered, allow_overlap=policy)
                                auxiliary_mutations.append({"field": field, "scope": scope,
                                                            "allow_overlap": policy})
                    assert len(auxiliary_mutations) == 18
                    case["faults"]["auxiliary_mutations"] = auxiliary_mutations
                    # Both views must retain every required projection. Cover all
                    # nonempty subsets, including the two-field combinations.
                    assert "duration_ms" in line_overlap, line_overlap
                    combined = []
                    without_duration = []
                    for removed in (
                        ("occlusions",), ("shifts",), ("unmatched",),
                        ("occlusions", "shifts"), ("occlusions", "unmatched"),
                        ("shifts", "unmatched"), ("occlusions", "shifts", "unmatched"),
                    ):
                        for omit_duration, mutation_results in ((False, combined), (True, without_duration)):
                            omitted = (*removed, "duration_ms") if omit_duration else removed
                            altered = {k: v for k, v in line_overlap.items() if k not in omitted}
                            altered["events"] = [
                                {k: v for k, v in e.items() if k not in removed}
                                for e in line_overlap["events"]
                            ]
                            for policy in (False, True, pair_policy):
                                with TestCase().assertRaisesRegex(
                                    ValueError, f"inconsistent layout checkpoint {removed[0]} evidence"
                                ):
                                    platform_adapter.evaluate_layout_checkpoint(
                                        altered, allow_overlap=policy)
                                mutation_results.append({"fields": removed, "allow_overlap": policy})
                    assert len(combined) == len(without_duration) == 21
                    case["faults"]["combined_auxiliary_removal"] = combined
                    case["faults"]["combined_auxiliary_removal_without_duration"] = without_duration
                    # Reuse the measured window; geometry permission cannot waive
                    # the producer's sampling-time contract.
                    timing_mutations = []
                    for field in ("duration_ms", "elapsed_ms", "sampled_ms",
                                  "first_frame_ms", "max_frame_gap_ms", "zero_sampled_ms"):
                        if field == "zero_sampled_ms":
                            altered = {**line_overlap, "sampled_ms": 0}
                        else:
                            assert field in line_overlap, line_overlap
                            altered = {k: v for k, v in line_overlap.items() if k != field}
                        for policy in (False, True, pair_policy):
                            with TestCase().assertRaisesRegex(
                                ValueError, "inconsistent layout checkpoint sampling window"
                            ):
                                platform_adapter.evaluate_layout_checkpoint(
                                    altered, allow_overlap=policy)
                            timing_mutations.append({"mutation": field, "allow_overlap": policy})
                    assert len(timing_mutations) == 18
                    case["faults"]["sampling_window_mutations"] = timing_mutations
                    assert json.dumps(line_overlap, sort_keys=True) == snapshot
                    record()
                    # Relaxing a policy must not accept corrupted geometry. Reuse the same
                    # measured overlap; only a detached synthetic receipt is changed.
                    zero_width = json.loads(snapshot)
                    for event in zero_width["events"]:
                        for witness in event["overlaps"]:
                            witness["width"] = 0
                    zero_width["overlaps"] = [
                        witness for event in zero_width["events"] for witness in event["overlaps"]
                    ]
                    assert zero_width["overlaps"], line_overlap
                    invalid = platform_adapter.evaluate_layout_checkpoint(zero_width, allow_overlap=True)
                    case["faults"]["invalid_overlap_policy"] = invalid
                    record()
                    assert not invalid["ok"] and not invalid["accepted"], invalid
                    assert json.dumps(line_overlap, sort_keys=True) == snapshot
                    line.evaluate("(e, y) => e.setAttribute('y',y)", original_y)

                    second.evaluate("""(e, selector) => {
                        const a = document.querySelector(selector);
                        const dx = Number(a.getAttribute('x')) - Number(e.getAttribute('x'));
                        const dy = Number(a.getAttribute('y')) - Number(e.getAttribute('y'));
                        e.setAttribute('transform','translate('+dx+' '+dy+')');
                    }""", col(0))
                    overlap = platform_adapter.layout_checkpoint(page, [col(0), col(1)],
                                                                 targets=[], duration_ms=250)
                    case["faults"]["overlap"] = overlap
                    record()
                    assert overlap["complete"] and not overlap["ok"] and any(
                        set(o["selectors"]) == {col(0), col(1)} for o in overlap["overlaps"]), overlap
                    second.evaluate("e => e.removeAttribute('transform')")
                    first.evaluate("e => e.setAttribute('transform','translate(-100 0)')")
                    outside = platform_adapter.layout_checkpoint(page, [col(0)], targets=[], duration_ms=250)
                    case["faults"]["outside"] = outside
                    record()
                    assert outside["complete"] and not outside["ok"], outside
                    case["faults"]["outside_policy"] = platform_adapter.evaluate_layout_checkpoint(
                        outside, allow_overlap=True)
                    record()
                    assert not case["faults"]["outside_policy"]["ok"], outside
                    assert not platform_adapter.contains_box(canvas.bounding_box(), first.bounding_box()), outside
                    first.evaluate("e => e.removeAttribute('transform')")
                    case["restored_labels"] = measurements()
                    record()
                    assert all(map(readable, case["restored_labels"])), case
                    assert page.locator(cell_selector).evaluate_all(
                        "els => els.map(e => [+e.dataset.gridRow,+e.dataset.gridColumn,+e.dataset.gridValue])"
                    ) == [[y, x, v] for y, row in enumerate(rows) for x, v in enumerate(row)]
                    check_group((0, 1), False)
                    scroller.evaluate("e => e.scrollLeft = 0")
                    filename = f"status-grid-{theme}-{width}.png"
                    page.screenshot(path=results / filename, full_page=True, animations="disabled")
                    image = (results / filename).read_bytes()
                    case["screenshot"] = {"file": filename, "bytes": len(image),
                                          "sha256": hashlib.sha256(image).hexdigest()}
                case["status"] = "complete"
                record()
    page.set_viewport_size({"width": 1280, "height": 900})


def assert_cell_label_panel(page, platform_adapter) -> None:
    """Observe native cell labels through the existing browser capture lane."""
    import pysaiyanweboo as ui
    from pswlib import page as pagelib

    palette = [{"value": 0, "char": "M", "label": "MISS", "color": "#697589"},
               {"value": 1, "char": "H", "label": "HIT", "color": "#32834a"}]
    rows = [[0, 1, 0, 1, 0, 1], [1, 0, 0, 0, 1, 1]]
    figures = [art.make_figure("grid", title=title, matrix=[row], items=palette,
                              cell_style="blocks", show_labels=True)
               for title, row in zip(("正常な再生成", "連続したMISS"), rows)]
    panel = art.figure_html(art.make_figure("panel", title="キャッシュ状態（模式）",
                                           columns=1, figures=figures))
    for theme in ("github-like", "modern"):
        for width in (320, 1280):
            page.set_viewport_size({"width": width, "height": 900})
            page.set_content(pagelib.render_document(title="キャッシュ状態", theme=theme,
                trusted_html='<main class="ui-page">' + panel + '</main>',
                css=ui.core_css(theme=theme)))
            page.evaluate("document.fonts.ready")
            grids = page.locator(".ascii-artist-grid")
            assert grids.count() == 2
            for i, row in enumerate(rows):
                grid = grids.nth(i)
                labels = grid.locator("[data-grid-cell-label]")
                assert labels.all_text_contents() == [palette[v]["label"] for v in row]
                assert grid.locator("rect[data-grid-value]").evaluate_all(
                    "els => els.map(e => +e.dataset.gridValue)") == row
                assert labels.evaluate_all("""els => els.every(e => {
                    const box = e.getBBox(), cell = e.ownerSVGElement.querySelector(
                        'rect[data-grid-column="' + e.dataset.gridCellLabel.split(',')[1] + '"]'
                    ).getBBox();
                    const scale = e.getScreenCTM();
                    return Number.parseFloat(getComputedStyle(e).fontSize) * Math.abs(scale.a) >= 12
                        && box.x >= cell.x && box.x + box.width <= cell.x + cell.width
                        && box.y >= cell.y && box.y + box.height <= cell.y + cell.height;
                })""")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            receipt = platform_adapter.layout_checkpoint(page, [".ascii-artist-panel > figcaption"],
                                                          targets=[], duration_ms=100)
            assert receipt["ok"], receipt
    page.set_viewport_size({"width": 1280, "height": 900})


def assert_grid_glyph(page):
    """Glyph cells stay inside 320 to 1280 px; every cell shows its symbol and nothing moves."""
    from playwright.sync_api import expect

    fragment = art.figure_html(_figure("probe-run-glyph-grid.toon"))
    for theme in ("github-like", "modern"):
        for width in (320, 360, 600, 1280):
            page.set_viewport_size({"width": width, "height": 900})
            _show(page, theme, fragment)
            expect(page.locator("[data-grid-cell-glyph]")).to_have_count(12)
            expect(page.locator("script")).to_have_count(0)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (theme, width)
            assert page.evaluate(
                "[...document.querySelectorAll('figure *')].every(el => {"
                " const r = el.getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth; })"
            ), (theme, width)
            assert page.evaluate(
                "[...document.querySelectorAll('figure, figure *')].every(el => {"
                " const s = getComputedStyle(el); return s.animationName === 'none'"
                " && s.transitionDuration === '0s'; })"
            ), (theme, width)
    page.set_viewport_size({"width": 1280, "height": 900})


def assert_missing_grid_panel(page, platform_adapter) -> None:
    """Exercise the same panel/grid path in memory; no new screenshot or page."""
    import pysaiyanweboo as ui
    from pswlib import page as pagelib

    palette = [{"value": 0, "char": "0", "color": "#334155"},
               {"value": None, "char": "?", "color": "#334155", "label": "未観測"}]
    figures = [art.make_figure("grid", title=title, matrix=[values], items=palette,
                              cell_style="blocks", column_labels=labels)
               for title, values, labels in (
                   ("変更前（模式）", [0]*6, ["0"]*6),
                   ("変更後（模式）", [None, 0, 0, 0, 0, None], ["null", "0", "0", "0", "0", "null"]))]
    panel = art.figure_html(art.make_figure("panel", title="欠測と観測値", figures=figures))
    for theme in ("github-like", "modern"):
        for width in (320, 1280):
            page.set_viewport_size({"width": width, "height": 900})
            page.set_content(pagelib.render_document(title="欠測と観測値", theme=theme,
                trusted_html='<main class="ui-page">' + panel + '</main>',
                css=ui.core_css(theme=theme)))
            page.evaluate("document.fonts.ready")
            grids = page.locator(".ascii-artist-grid")
            assert grids.count() == 2
            assert grids.first.locator("[data-grid-missing]").count() == 0
            assert grids.last.locator("[data-grid-missing]").count() == 2
            assert grids.last.locator("rect[data-grid-value]").evaluate_all(
                "els => els.map(e => e.dataset.gridValue)") == ["null", "0", "0", "0", "0", "null"]
            assert grids.last.locator("[data-grid-column-label]").all_text_contents() == [
                "null", "0", "0", "0", "0", "null"]
            receipt = platform_adapter.layout_checkpoint(page, [".ascii-artist-panel > figcaption"],
                                                          targets=[], duration_ms=100)
            assert receipt["ok"], receipt
    page.set_viewport_size({"width": 1280, "height": 900})


def assert_static_fits(page, fragment, check=None):
    """One static figure stays inside 320 to 1280 px in both themes; check(width) adds kind-specific asserts."""
    from playwright.sync_api import expect

    for theme in ("github-like", "modern"):
        for width in (320, 360, 600, 1280):
            page.set_viewport_size({"width": width, "height": 900})
            _show(page, theme, fragment)
            expect(page.locator("script")).to_have_count(0)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (theme, width)
            # Inside a horizontal scroller (a wide <pre>, a strip of screens) the scroller is what must fit.
            assert page.evaluate(
                "[...document.querySelectorAll('figure *')].every(el => {"
                " let p = el.parentElement; while (p && !/auto|scroll/.test(getComputedStyle(p).overflowX)) p = p.parentElement;"
                " const r = (p && p.closest('figure') ? p : el).getBoundingClientRect();"
                " return r.left >= 0 && r.right <= innerWidth; })"
            ), (theme, width)
            assert page.evaluate(
                "[...document.querySelectorAll('figure, figure *')].every(el => {"
                " const s = getComputedStyle(el); return s.animationName === 'none'"
                " && s.transitionDuration === '0s'; })"
            ), (theme, width)
            if check:
                check(width)
    page.set_viewport_size({"width": 1280, "height": 900})


def figure_fixtures():
    """Every figure fixture (the axis, flow and pin fixtures that are not figures are skipped)."""
    figures = {}
    for path in sorted(FIXTURES.glob("*.toon")):
        try:
            figures[path.name] = art.parse_figure(path.read_bytes(), input_format="toon")
        except ValueError:
            continue
    return figures


_LAYOUT_JS = ("[...document.querySelectorAll('main *')].map(el => { const r = el.getBoundingClientRect();"
              " const s = getComputedStyle(el); return [el.tagName, Math.round(r.x * 10), Math.round(r.y * 10),"
              " Math.round(r.width * 10), Math.round(r.height * 10), s.color, s.backgroundColor, s.fontSize,"
              " s.display, s.borderTopColor, s.opacity]; })")


def assert_css_none(page):
    """figure_html(css="none") with figure_css written once in the head lays out and colours every fixture exactly
    as the embedded default does, in both themes and at 320, 360, 600 and 1280 px."""
    head = '<meta name="viewport" content="width=device-width,initial-scale=1">'
    for name, spec in figure_fixtures().items():
        embedded, bare, css = art.figure_html(spec), art.figure_html(spec, css="none"), art.figure_css([spec])
        assert "<style" not in bare, name
        for theme in ("github-like", "modern"):
            theme_css = '<style>' + art.flow_css(theme=theme) + '</style>'
            for width in (320, 360, 600, 1280):
                page.set_viewport_size({"width": width, "height": 900})
                page.set_content(head + theme_css + '<main class="ui-page">' + embedded + '</main>')
                before = page.evaluate(_LAYOUT_JS)
                page.set_content(head + theme_css + '<style>' + css + '</style><main class="ui-page">' + bare + '</main>')
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (name, theme, width)
                after = page.evaluate(_LAYOUT_JS)
                # The embedded page has one STYLE element per block; the rest must match element for element.
                assert [e for e in before if e[0] != "STYLE"] == after, (name, theme, width)
    page.set_viewport_size({"width": 1280, "height": 900})


def assert_semantic_variant(page):
    """variant="semantic" (bits, sequence, compare, icon-array and the figures they sit in) stays static and inside
    320 to 1280 px in both themes, with the standard elements in place; long labels and 16 bit columns too."""
    many = art.make_figure("bits", title="16 列", columns=16, rows=[
        {"label": "とても長い行の見出しのラベル", "cells": [{"text": "1111", "tone": "info"}] * 16}],
        spans=[{"from": 1, "to": 9, "label": "長い範囲の名前" * 3, "tone": "success"}, {"from": 16, "to": 16, "label": "末"}])
    icons = art.make_figure("icon-array", title="200", icon="●", total=200, lit=120, label="とても長い説明" * 4)
    figures = {name: spec for name, spec in figure_fixtures().items()
               if art.figure_html(spec, variant="semantic") != art.figure_html(spec)}
    figures.update({"many-bits": many, "many-icons": icons})
    assert len(figures) >= 6, sorted(figures)
    for name, spec in figures.items():
        fragment = art.figure_html(spec, variant="semantic")

        def check(width):
            assert page.locator("[data-aa-variant=semantic]").count() >= 1, (name, width)
            if spec["kind"] == "bits":
                assert page.locator(".aa-sem-bits table caption").count() == 1, name
                cells = page.evaluate("[...document.querySelectorAll('.aa-sem-bits tbody tr:first-child td')]"
                                      ".map(td => td.getBoundingClientRect().width)")
                assert max(cells) - min(cells) < 1, (name, width, cells)

        assert_static_fits(page, fragment, check)


def assert_sequence_ladder(page):
    """The four-party ARP ladder keeps its long labels inside 320 px; arrows point the right way."""
    fragment = art.figure_html(_figure("arp-four-party-sequence.toon"))

    def check(width):
        actors = [page.locator(".aa-seq-actor").nth(i).bounding_box() for i in range(4)]
        assert all(a["x"] < b["x"] for a, b in zip(actors, actors[1:])), (width, actors)
        reply = page.locator('[data-seq-message="4"] i').bounding_box()
        centre = lambda box: box["x"] + box["width"] / 2
        # The reply line runs between the first and third lifelines.
        assert abs(reply["x"] - centre(actors[0])) < 2 and abs(reply["x"] + reply["width"] - centre(actors[2])) < 2, (
            width, reply, actors)

    assert_static_fits(page, fragment, check)


def assert_bits_table(page):
    """The subnet-mask bits table keeps four equal cells per row inside 320 px."""
    fragment = art.figure_html(_figure("subnet-mask-bits.toon"))

    def check(width):
        cells = [page.locator(".aa-bits-cell").nth(i).bounding_box() for i in range(4)]
        assert max(c["width"] for c in cells) - min(c["width"] for c in cells) < 1, (width, cells)
        assert max(c["y"] for c in cells) - min(c["y"] for c in cells) < 1, (width, cells)

    assert_static_fits(page, fragment, check)


def assert_icon_array(page):
    """The 22-to-65 icon frames stay inside 320 px; unlit icons are faint and lit ones are not."""
    fragment = art.figure_html(_figure("growing-icon-frames.toon"))

    def check(width):
        expect_counts = page.evaluate("[document.querySelectorAll('.aa-icons-grid span').length,"
                                      " document.querySelectorAll('[data-icons-off]').length]")
        assert expect_counts == [130, 43], expect_counts
        off = page.evaluate("getComputedStyle(document.querySelector('[data-icons-off]')).opacity")
        lit = page.evaluate("getComputedStyle(document.querySelector('.aa-icons-grid span')).opacity")
        assert (off, lit) == ("0.18", "1"), (width, off, lit)

    assert_static_fits(page, fragment, check)


def assert_compare_sides(page):
    """The two sides sit side by side when wide and stack below two 11rem tracks."""
    fragment = art.figure_html(_figure("drawn-vs-picked-compare.toon"))

    def check(width):
        left, right = (page.locator(".aa-compare-side").nth(i).bounding_box() for i in range(2))
        if width == 1280:
            assert left["y"] == right["y"] and left["x"] < right["x"], (width, left, right)
        elif width == 320:
            assert right["y"] >= left["y"] + left["height"], (width, left, right)
        hidden = page.locator("[data-compare-same-title] figcaption").bounding_box()
        assert hidden["width"] <= 1 and hidden["height"] <= 1, (width, hidden)

    assert_static_fits(page, fragment, check)


def assert_role_tree(page):
    """The role tree and a six-level file tree stay inside 320 px; children indent past their parent."""
    deep = {"label": "ディレクトリの名前がとても長い場合の折り返しの確認用ラベル" * 2}
    for level in range(5):
        deep = {"tag": "dir", "icon": "📁", "label": f"level-{5 - level}", "note": "説明" * 20, "children": [deep]}
    fragment = (art.figure_html(_figure("model-roles-tree.toon"))
                + art.figure_html(art.make_figure("tree", title="深い木", nodes=[deep])))

    def check(width):
        rows = page.evaluate("[...document.querySelectorAll('.aa-tree-row')].map(r => r.getBoundingClientRect().left)")
        assert rows[1] > rows[0] + 8 and rows[4] == rows[0], (width, rows[:5])
        assert all(b > a + 8 for a, b in zip(rows[6:11], rows[7:12])), (width, rows[6:])
        branch = page.evaluate("getComputedStyle(document.querySelector('.aa-tree li li'), '::before').borderLeftWidth")
        assert branch == "2px", (width, branch)

    assert_static_fits(page, fragment, check)


def assert_prompt_block(page):
    """The prompt block wraps long steps inside 320 px, selects as one block and has no button."""
    long_step = "https://example.com/" + "a" * 300
    fragment = (art.figure_html(_figure("advisor-setup-prompt.toon"))
                + art.figure_html(art.make_figure("prompt", title="長い手順", steps=[long_step, "長い日本語の手順" * 40])))

    def check(width):
        select = page.evaluate("getComputedStyle(document.querySelector('.aa-prompt-body')).userSelect")
        assert select == "all", (width, select)
        assert page.evaluate("document.querySelectorAll('button, [onclick]').length") == 0, width
        steps = page.evaluate("document.querySelectorAll('.aa-prompt-body li').length")
        assert steps == 6, (width, steps)

    assert_static_fits(page, fragment, check)


def assert_terminal_window(page):
    """The terminal follows the page (dark on dark, light on light) or keeps its named theme, every text in it reaches
    4.5:1, it fits 320 px and stacks log text under the actor when narrow."""
    tree = {"nodes": [{"tag": "Sonnet", "tone": "danger", "label": "main", "children": [{"label": "Haiku"}]}]}
    fragment = (art.figure_html(_figure("advisor-session-terminal.toon"))
                + art.figure_html(art.make_figure("terminal", title="長い", command="x" * 200, body={"tree": tree},
                                                  log=[{"time": "23:59:59.999", "actor": "a-very-long-actor-name-x",
                                                        "text": "長い本文" * 30, "tone": "danger"}])))

    tones = ("neutral", "accent", "info", "success", "warning", "danger")
    fragment += art.figure_html(art.make_figure("terminal", title="番号", body={"sequence": {
        "actors": [{"id": "a", "label": "A"}, {"id": "b", "label": "B"}],
        "messages": [{"from": "a", "to": "b", "label": t, "tone": t} for t in tones]}}))
    fragment += "".join(art.figure_html(art.make_figure("terminal", title=theme, theme=theme, body={"sequence": {
        "actors": [{"id": "a", "label": "A"}, {"id": "b", "label": "B"}],
        "messages": [{"from": "a", "to": "b", "label": t, "tone": t} for t in tones]}})) for theme in art._TERM_PALETTES)

    def check(width):
        badges = page.evaluate("""(() => {
          const lum = c => { const [r, g, b] = c.match(/[0-9.]+/g).slice(0, 3).map(Number)
            .map(x => x / 255).map(x => x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4);
            return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
          return [...document.querySelectorAll('.aa-term .aa-seq-msg b')].map(el => {
            const s = getComputedStyle(el); const hi = Math.max(lum(s.color), lum(s.backgroundColor));
            const lo = Math.min(lum(s.color), lum(s.backgroundColor));
            return [s.color, s.backgroundColor, Math.round((hi + 0.05) / (lo + 0.05) * 100) / 100]; });
        })()""")
        assert len(badges) == 36 and all(ratio >= 4.5 for _, _, ratio in badges), (width, badges)
        rgb = lambda colour: "rgb(" + ", ".join(str(int(colour[i:i + 2], 16)) for i in (1, 3, 5)) + ")"
        dark = page.evaluate("getComputedStyle(document.documentElement).colorScheme === 'dark'")
        host = art._TERM_PALETTES["dark" if dark else "light"]
        wanted = [host] * 3 + list(art._TERM_PALETTES.values())
        colours = page.evaluate("[...document.querySelectorAll('.aa-term')].map(el => {"
                                " const s = getComputedStyle(el); return [s.backgroundColor, s.color]; })")
        assert colours == [[rgb(p["--ui-bg"]), rgb(p["--ui-fg"])] for p in wanted], (width, colours)
        tag = page.evaluate("getComputedStyle(document.querySelector('.aa-term .aa-tree-tag')).color")
        assert tag == rgb(host["--aa-danger"]), (width, tag)
        time, text = (page.locator(".aa-term-log li").first.locator(sel).bounding_box() for sel in ("time", "span"))
        if width == 320:
            assert text["y"] >= time["y"] + time["height"] - 1, (width, time, text)
        elif width == 1280:
            assert abs(text["y"] - time["y"]) < 2 and text["x"] > time["x"], (width, time, text)

    assert_static_fits(page, fragment, check)


def assert_terminal_frames(page):
    """Two identical stepped windows: no ids, no inputs, both start on their first screen, and scrolling one strip
    (by position or by the arrow keys) moves only that window; a sandboxed iframe (no scripts) scrolls the same way."""
    from btklib import platform_adapter

    spec = art.make_figure("terminal", title="同じ図", frames=[
        {"label": "一覧", "lines": ["🟦🟦🟦 3"]}, {"label": "詳細", "lines": ["🟦⬜⬜ 1", "x" * 300]}])
    fragment = art.figure_html(spec) * 2

    def shown(root):
        # The screen whose card covers the middle of its strip is the one on view.
        return root.evaluate("r => [...r.querySelectorAll('.aa-term-frames')].map(f => { const b = f.getBoundingClientRect();"
                             " const mid = b.left + b.width / 2; return [...f.querySelectorAll('pre')].filter(p => {"
                             " const c = p.parentElement.getBoundingClientRect(); return c.left <= mid && mid < c.right; })"
                             ".map(p => p.ariaLabel); })")

    def check(width):
        assert page.evaluate("document.querySelectorAll('[id], input, form, button').length") == 0, width
        assert shown(page.locator("body")) == [["一覧"], ["一覧"]], width
        strips = page.locator(".aa-term-frames")
        for strip in strips.all():
            receipt = platform_adapter.horizontal_scroll_checkpoint(strip, require_scroll=True)
            assert receipt["ok"] and receipt["moved"] and receipt["restored"], (width, receipt)
        if width in (320, 1280):
            # Horizontal scrolling must not waive vertical clipping. Mutate the
            # actual first strip, then restore it before the existing key checks.
            first = strips.first
            original = first.get_attribute("style")
            first.evaluate("el => { el.style.height = '1px'; el.style.overflowY = 'hidden'; }")
            try:
                clipped = platform_adapter.horizontal_scroll_checkpoint(first, require_scroll=True)
                assert not clipped["ok"] and "vertical_clipping" in clipped["failed"], (width, clipped)
            finally:
                first.evaluate("(el, value) => value === null ? el.removeAttribute('style') : el.setAttribute('style', value)",
                               original)
            assert first.get_attribute("style") == original, width
            restored = platform_adapter.horizontal_scroll_checkpoint(first, require_scroll=True)
            assert restored["ok"] and restored["restored"], (width, restored)
        assert shown(page.locator("body")) == [["一覧"], ["一覧"]], width
        page.evaluate("document.querySelectorAll('.aa-term-frames')[1].scrollLeft = 99999")
        page.wait_for_timeout(100)
        assert shown(page.locator("body")) == [["一覧"], ["詳細"]], width
        page.locator(".aa-term-frames").nth(0).focus()
        page.keyboard.press("ArrowRight")
        page.wait_for_timeout(400)
        assert shown(page.locator("body")) == [["詳細"], ["詳細"]], width
        page.keyboard.press("ArrowLeft")
        page.wait_for_timeout(400)
        assert shown(page.locator("body")) == [["一覧"], ["詳細"]], width

    assert_static_fits(page, fragment, check)
    doc = ('<!doctype html><meta charset="utf-8"><style>' + art.flow_css(theme="github-like") + '</style>'
           '<main class="ui-page">' + fragment + '</main>')
    page.set_content('<iframe sandbox="" style="width:640px;height:600px" srcdoc="' + html.escape(doc, quote=True) + '"></iframe>')
    frame = page.frame_locator("iframe")
    frame.locator(".aa-term-frames").nth(0).focus()
    page.keyboard.press("ArrowRight")
    page.wait_for_timeout(400)
    assert shown(frame.locator("body")) == [["詳細"], ["一覧"]]


def assert_algorithm_frame(page):
    """The pseudocode box keeps long lines inside 320 px, indents by level and tints only the hot line."""
    long_lines = [{"indent": level, "text": "とても長い日本語の手順の説明" * 6 + " https://example.com/" + "a" * 120,
                   "mark": "hot" if level == 2 else ""} for level in range(5)]
    fragment = (art.figure_html(_figure("propose-probe-compose-algorithm.toon"))
                + art.figure_html(art.make_figure("algorithm", title="長い行", input="x" * 150, output="y" * 150,
                                                  lines=long_lines * 8)))

    def check(width):
        left = page.evaluate("[...document.querySelectorAll('.aa-algo-lines')[1].querySelectorAll('li > span')]"
                             ".slice(0, 5).map(el => { const r = document.createRange(); r.selectNodeContents(el);"
                             " return r.getClientRects()[0].left; })")
        assert all(b > a + 8 for a, b in zip(left, left[1:])), (width, left)
        numbers = page.evaluate("[...document.querySelectorAll('.aa-algo-lines')[0].querySelectorAll('li')]"
                                ".map(el => [getComputedStyle(el, '::before').content,"
                                " getComputedStyle(el).counterIncrement])")
        assert numbers == [['counter(aa-algo) / ""', "aa-algo 1"]] * 6, (width, numbers)
        hot = page.evaluate("[...document.querySelectorAll('.aa-algo-lines')[0].querySelectorAll('li')]"
                            ".map(el => [getComputedStyle(el).backgroundColor !== 'rgba(0, 0, 0, 0)',"
                            " getComputedStyle(el).fontWeight])")
        assert hot == [[False, "400"], [True, "700"]] + [[False, "400"]] * 4, (width, hot)
        assert page.evaluate("document.querySelectorAll('.aa-algo-lines li').length") == 46, width

    assert_static_fits(page, fragment, check)


def assert_card_board_groups(page):
    """Group headings span the whole grid row, each group starts a new row, and long labels fit 320 px."""
    sizes = (3, 4, 3, 4, 2)
    cards, groups, start = [], [], 0
    for index, size in enumerate(sizes, 1):
        ids = [f"t{start + i}" for i in range(size)]
        start += size
        cards += [{"id": i, "title": "道具 " + i, "lines": [{"text": "一行の説明" * (8 if i == "t4" else 1)}],
                   "href": "https://example.com/" + i} for i in ids]
        groups.append({"label": f"[0{index}] " + ("とても長い区分の名前" * 4 if index == 3 else "区分"), "ids": ids})
    fragment = art.figure_html(art.make_figure("card-board", title="区分付きの目録", numbered=True,
                                               columns=4, cards=cards, groups=groups))

    def check(width):
        grid = page.locator(".aa-board-grid").bounding_box()
        heads = [page.locator(".aa-board-group").nth(i).bounding_box() for i in range(5)]
        assert all(abs(h["width"] - grid["width"]) < 1 for h in heads), (width, grid, heads)
        firsts = [page.locator(f'[data-board-card="t{n}"]').bounding_box() for n in (0, 3, 7, 10, 14)]
        assert all(abs(f["x"] - grid["x"]) < 1 and f["y"] >= h["y"] + h["height"] - 1
                   for f, h in zip(firsts, heads)), (width, firsts, heads)
        assert page.evaluate("document.querySelectorAll('.aa-board-group > h5').length") == 5, width

    assert_static_fits(page, fragment, check)


def assert_ui_mock(page):
    """Every part kind fits 320 px; no real controls; the note keeps its dark-on-yellow text in both themes."""
    every = [{"kind": "text", "text": "長い文" * 40}, {"kind": "bubble", "text": "左" * 120},
             {"kind": "bubble", "text": "右の吹き出し https://example.com/" + "a" * 90, "side": "right"},
             {"kind": "input", "text": "x" * 120, "icon": "🖼"},
             {"kind": "buttons", "items": [{"label": "とても長いボタンの名前" * 5, "tone": tone, "mark": "cursor"}
                                           for tone in ("neutral", "accent", "danger")]},
             {"kind": "menu", "items": ["項目" * 30] * 6, "selected": 6},
             {"kind": "checklist", "items": [{"text": "スマホで見やすい" * 8, "checked": True}, {"text": "未"}]},
             {"kind": "lines", "count": 6}, {"kind": "image", "broken": True, "text": "崩れた画像"},
             {"kind": "chip", "text": "↺ 戻す" * 20}]
    long = "とても長い名前" * 6
    patterns = [{"kind": "tabs", "items": [long] * 5, "selected": 5}, {"kind": "radio", "items": [long] * 5},
                {"kind": "breadcrumb", "items": [long] * 5}, {"kind": "stepper", "items": [long] * 5, "selected": 3},
                {"kind": "pagination", "count": 9, "selected": 9}, {"kind": "toggle", "text": long * 2, "on": True},
                {"kind": "slider", "value": 100, "text": long * 2}, {"kind": "progress", "value": 0, "text": long},
                {"kind": "rating", "value": 5, "text": long * 2},
                {"kind": "toast", "text": "https://example.com/" + "a" * 90, "tone": "danger", "icon": "⚠"}]
    more = [{"kind": "field", "label": long, "text": "x" * 120, "note": long * 2, "invalid": True},
            {"kind": "rows", "items": [{"text": long * 2, "icon": "田", "note": long}] * 5},
            {"kind": "table", "rows": [[long] * 4] * 6},
            {"kind": "stats", "items": [{"label": long, "value": "1,234,567,890"}] * 3},
            {"kind": "nav", "items": [{"label": long, "icon": "🏠"}] * 5, "selected": 5},
            {"kind": "accordion", "items": [{"text": long * 2, "open": True}, {"text": long}]},
            {"kind": "divider", "text": long * 2}]
    shapes = [{"kind": "text", "text": "1,234,567,890", "look": "display"},
              {"kind": "cells", "header": True, "rows": [[long[:12]] * 12, ["W" * 12] * 12, [1] * 12], "chosen": ["W" * 12], "off": ["r3c1"],
               "tones": [{"cell": "r3c2", "tone": "danger"}]},
              {"kind": "cells", "look": "keys", "rows": [[1, 2, 3], [4, "", 6]]}, {"kind": "cells", "look": "grid", "rows": [["W" * 12] * 12]},
              {"kind": "pairs", "items": [{"label": long * 2, "value": "1,234,567,890 円", "look": look} for look in ("strike", "muted", "total")]},
              {"kind": "timeline", "items": [{"time": "10:05", "text": long * 2, "note": long * 2, "state": state} for state in ("done", "now", "todo")]},
              {"kind": "bars", "items": [{"label": long, "from": 60, "value": 40, "note": long, "tone": "accent"}, {"label": "a", "value": 100}]},
              {"kind": "barcode", "text": long * 2}, {"kind": "barcode", "look": "qr"},
              {"kind": "columns", "items": [{"title": long, "wide": wide, "parts": [{"kind": "card", "title": long, "text": "x" * 100}, {"kind": "table", "rows": [[long] * 5] * 8}]}
                                            for wide in (False, True, False)]}]
    science = [
              {"kind": "chart", "text": long, "x_label": "FSR比", "y_label": "透過率", "threshold": {"value": 0.5, "label": "半値"},
               "cursor": {"value": -0.2, "label": "-0.2"}, "band": {"from": 0.8, "to": 1, "label": "fail帯", "tone": "danger"},
               "series": [{"label": long, "note": "0.05", "points": [-0.5, 0, 0, 1, 0.5, 0]},
                          {"label": "R=0.9", "points": [-0.5, 0.1, 0, 0.9, 0.5, 0.1]}],
               "marks": [{"x": 0, "y": 1, "text": "頂点"}]},
              {"kind": "chart", "look": "scatter", "diagonal": True,
               "series": [{"label": long, "points": [0, 10, 50, 60, 100, 90]}]},
              {"kind": "formula", "text": "U(r) = Kq1q2/r + 4ε[(σ/r)^12 − (σ/r)^6]" + long,
               "items": [{"label": "ε", "value": long}], "note": long},
              {"kind": "code", "text": long, "lines": ["if (width <= 0 || height <= 0) failed.push('empty_scrollport');"]},
              {"kind": "flow", "items": [{"text": long, "note": long, "mark": "✓"}, {"text": long, "mark": "×", "tone": "danger"}]},
              {"kind": "box", "items": [{"label": long, "width": 160, "height": 80},
                                        {"label": long, "width": 160, "height": 0, "note": long, "tone": "danger"}]},
              {"kind": "table", "rows": [[long, "✓→✓"], ["合計", "6/12→12/12"]], "foot": [long, "27/27"],
               "tones": [{"cell": "✓→✓", "tone": "success"}]}
              ]
    fragment = (art.figure_html(_figure("permission-check-ui-mock.toon"))
                + art.figure_html(art.make_figure("ui-mock", title="科学", chrome="window", parts=science))
                + "".join(art.figure_html(art.make_figure("ui-mock", title="形" + chrome, chrome=chrome, parts=shapes))
                          for chrome in ("watch", "tv", "paper", "panel", "window"))
                + art.figure_html(art.make_figure("ui-mock", title="全部", window_title="w" * 120, parts=every))
                + art.figure_html(art.make_figure("ui-mock", title="型", chrome="phone", window_title="w" * 120, parts=patterns))
                + art.figure_html(art.make_figure("ui-mock", title="型2", chrome="dialog", window_title="w" * 120, parts=more))
                + art.figure_html(art.make_figure("ui-mock", title="型3", chrome="browser", window_title="w" * 120, parts=more[:3]))
                + art.figure_html(art.make_figure("ui-mock", title="型4", chrome="handheld", parts=[
                    {"kind": "text", "text": long * 2, "look": "heading"}, {"kind": "image", "art": "웃웃웃웃"},
                    {"kind": "image", "text": long, "lines": [[0, 0, 900, 1], [0, 0, 1, 2]], "dots": [[450, 30, 30]]},
                    {"kind": "text", "text": long * 2, "look": "muted"}, {"kind": "tabs", "look": "segments", "items": [long] * 4, "selected": 4},
                    {"kind": "select", "text": long, "items": [long] * 3},
                    {"kind": "gallery", "columns": 3, "thumb": "handheld",
                     "items": [{"title": long, "note": long * 2, "art": "웃웃웃웃", "tone": "accent"}] * 6}]))
                + art.figure_html(art.make_figure("ui-mock", title="チャット", chrome="phone", theme="dark", parts=[
                    {"kind": "statusbar", "time": "21:08", "icons": ["📶", "🛜", "🔋"]},
                    {"kind": "appbar", "leading": "☰", "avatar": "◯", "title": "Muse", "actions": ["📞", "🎁"]},
                    {"kind": "bubble", "text": long, "reaction": "❤️"},
                    {"kind": "bubble", "side": "right", "tone": "info", "text": long},
                    {"kind": "divider", "text": "午後8:24"},
                    {"kind": "input", "leading": "＋", "text": "メッセージ", "trailing": "🎙"},
                    {"kind": "nav", "items": [{"icon": icon} for icon in ("💬", "📄", "💡", "☑", "◯")]}]))
                + art.figure_html(art.make_figure("ui-mock", title="設定", chrome="phone", theme="light", parts=[
                    {"kind": "statusbar", "time": "21:08", "icons": ["📶", "🛜", "🔋"]},
                    {"kind": "appbar", "leading": "‹", "title": long, "actions": ["🔍"]},
                    {"kind": "rows", "items": [{"text": long, "icon": "◯"}, {"text": long, "icon": "🔔", "note": "オン"}]},
                    {"kind": "toggle", "text": long, "on": True},
                    {"kind": "slider", "text": long, "value": 60},
                    {"kind": "nav", "selected": 5, "items": [{"icon": icon} for icon in ("💬", "📄", "💡", "☑", "⚙")]}]))
                + art.figure_html(art.make_figure("ui-mock", title="進捗", chrome="phone", theme="dark", parts=[
                    {"kind": "appbar", "leading": "☰", "title": "進捗", "actions": ["↻"]},
                    {"kind": "stats", "items": [{"label": "オープンPR", "value": "0"}, {"label": "純Issue", "value": "1"}]},
                    {"kind": "progress", "text": long, "value": 75},
                    {"kind": "gallery", "items": [{"title": long, "note": long, "art": "◷", "tone": "info"}]},
                    {"kind": "toast", "icon": "✓", "tone": "success", "text": long},
                    {"kind": "nav", "items": [{"label": "ホーム", "icon": "⌂"}, {"label": "設定", "icon": "⚙"}]}]))
                + art.figure_html(art.make_figure("ui-mock", title="フィード", chrome="phone", theme="dark", parts=[
                    {"kind": "appbar", "leading": "☰", "title": "ホーム", "actions": ["🔔"]},
                    {"kind": "input", "leading": "🔍", "text": "検索", "trailing": "🎙"},
                    {"kind": "card", "title": long, "text": long, "note": "3分前", "action": "開く", "tone": "info"},
                    {"kind": "card", "title": long, "text": long, "note": long, "action": "詳細", "tone": "success"},
                    {"kind": "fab", "icon": "＋", "label": "投稿", "tone": "accent"},
                    {"kind": "nav", "items": [{"icon": icon} for icon in ("⌂", "🔍", "🔔", "✉", "◯")]}]))
                + art.figure_html(art.make_figure("ui-mock", title="再生", chrome="phone", theme="dark", parts=[
                    {"kind": "appbar", "leading": "⌄", "title": "再生中", "actions": ["⋯"]},
                    {"kind": "image", "art": "♪", "text": long},
                    {"kind": "slider", "text": "1:24 / 3:40", "value": 38},
                    {"kind": "buttons", "items": [{"label": "⏮"}, {"label": "▶", "tone": "accent", "mark": "cursor"}, {"label": "⏭"}]},
                    {"kind": "rating", "value": 5, "text": long},
                    {"kind": "nav", "selected": 2, "items": [{"label": "ホーム", "icon": "⌂"}, {"label": "再生", "icon": "♪"}]}]))
                + art.figure_html(art.make_figure("ui-mock", title="地図", chrome="phone", theme="light", parts=[
                    {"kind": "appbar", "leading": "‹", "title": long, "actions": ["◎"]},
                    {"kind": "input", "leading": "🔍", "text": "カフェ", "trailing": "🎙"},
                    {"kind": "image", "art": "⌖", "text": long},
                    {"kind": "rows", "items": [{"text": long, "icon": "☕", "note": "120m"}, {"text": long, "icon": "🥐", "note": "300m"}]},
                    {"kind": "chip", "text": "営業中だけ"},
                    {"kind": "nav", "selected": 2, "items": [{"label": "ホーム", "icon": "⌂"}, {"label": "地図", "icon": "⌖"}]}]))
                + art.figure_html(art.make_figure("ui-mock", title="予定", chrome="phone", theme="light", parts=[
                    {"kind": "appbar", "leading": "☰", "title": long, "actions": ["🔍", "＋"]},
                    {"kind": "tabs", "look": "segments", "selected": 4, "items": ["日", "月", "火", "水"]},
                    {"kind": "stats", "items": [{"label": "日", "value": "21"}, {"label": "月", "value": "22"}, {"label": "水", "value": "24"}]},
                    {"kind": "rows", "items": [{"text": long, "icon": "◷", "note": long}, {"text": long, "icon": "✎", "note": long}]},
                    {"kind": "fab", "icon": "＋", "label": "予定", "tone": "accent"},
                    {"kind": "nav", "selected": 2, "items": [{"label": "今日", "icon": "◷"}, {"label": "月", "icon": "▦"}]}]))
                + art.figure_html(art.make_figure("ui-mock", title="自分", chrome="phone", theme="dark", parts=[
                    {"kind": "appbar", "leading": "‹", "title": long, "actions": ["⋯"]},
                    {"kind": "image", "art": "◯", "text": long},
                    {"kind": "stats", "items": [{"label": long, "value": "128"}, {"label": long, "value": "64"}, {"label": long, "value": "256"}]},
                    {"kind": "buttons", "items": [{"label": long, "tone": "accent", "mark": "cursor"}, {"label": long}]},
                    {"kind": "rows", "items": [{"text": long, "icon": "▤", "note": long}, {"text": long, "icon": "★", "note": long}]},
                    {"kind": "nav", "selected": 2, "items": [{"label": "ホーム", "icon": "⌂"}, {"label": "自分", "icon": "◯"}]}]))
                + art.figure_html(art.make_figure("ui-mock", title="店", chrome="phone", theme="light", parts=[
                    {"kind": "appbar", "leading": "‹", "title": long, "actions": ["🛒"]},
                    {"kind": "input", "leading": "🔍", "text": long, "trailing": "🎙"},
                    {"kind": "gallery", "columns": 2, "items": [{"title": long, "note": "¥480", "art": "▤", "tone": "info"},
                                                                {"title": long, "note": "¥220", "art": "✎", "tone": "accent"}]},
                    {"kind": "card", "title": long, "text": long, "action": "購入へ", "tone": "success"},
                    {"kind": "nav", "items": [{"label": "ストア", "icon": "🛍"}, {"label": "カート", "icon": "🛒"}]}]))
                + art.figure_html(art.make_figure("ui-mock", title="入る", chrome="phone", theme="dark", parts=[
                    {"kind": "appbar", "leading": "‹", "title": long},
                    {"kind": "image", "art": "✦", "text": long},
                    {"kind": "input", "leading": "✉", "text": long},
                    {"kind": "input", "leading": "🔒", "text": long, "trailing": "👁"},
                    {"kind": "toggle", "text": long, "on": True},
                    {"kind": "toggle", "text": long, "on": False},
                    {"kind": "buttons", "items": [{"label": long, "tone": "accent", "mark": "cursor"}, {"label": long}]}]))
                + art.figure_html(art.make_figure("ui-mock", title="再利用", chrome="phone", theme="dark", parts=[
                    {"kind": "appbar", "leading": "☰", "title": long, "actions": ["⋯"]},
                    {"kind": "text", "text": "Python 3.12", "look": "heading"},
                    {"kind": "gallery", "columns": 4, "items": [{"title": long, "note": long, "art": "⚙", "tone": "success"}] * 4},
                    {"kind": "card", "title": long, "text": long, "note": long, "tone": "success"},
                    {"kind": "input", "leading": "＋", "text": long, "trailing": "🎙"}]))
                + art.figure_html(art.make_figure("ui-mock", title="実験", chrome="phone", theme="dark", parts=[
                    {"kind": "appbar", "leading": "‹", "title": long, "actions": ["▶"]},
                    {"kind": "buttons", "items": [{"label": long, "tone": "info", "mark": "cursor"}, {"label": long}]},
                    {"kind": "slider", "text": long, "value": 55},
                    {"kind": "slider", "text": long, "value": 42},
                    {"kind": "canvas", "lines": ["  ·  ·    ┃┃┃┃┃", " · · ·    ┃┃┃┃┃", "━━━━━━━━━━━━━━━━"], "text": long, "tone": "info"},
                    {"kind": "stats", "items": [{"label": long, "value": "11.0"}, {"label": long, "value": "22%"},
                                                {"label": long, "value": "74%"}, {"label": long, "value": long}]},
                    {"kind": "input", "leading": "＋", "text": long, "trailing": "➤"}]))
                + art.figure_html(art.make_figure("ui-mock", title="流れ", chrome="browser", theme="dark", window_title="workflow.example", parts=[
                    {"kind": "appbar", "leading": "☰", "title": long, "actions": ["▶", "⋯"]},
                    {"kind": "canvas", "lines": ["[フォーム] ── [AI Agent] ──◇ 管理者?", "                  ┊  true ─ [Slack追加]",
                                                "        ◯モデル  ◯メモリ  ◯ツール"], "text": long, "tone": "info"},
                    {"kind": "rows", "items": [{"text": long, "icon": "AI", "note": long}, {"text": long, "icon": "🧠", "note": long}]},
                    {"kind": "nav", "items": [{"label": "編集", "icon": "✎"}, {"label": "実行", "icon": "▶"}]}]))
                + art.figure_html(art.make_figure("ui-mock", title="工房", chrome="phone", theme="light", parts=[
                    {"kind": "appbar", "leading": "☰", "title": long, "actions": ["📁", "⚙"]},
                    {"kind": "card", "title": long, "text": long, "tone": "info"},
                    {"kind": "canvas", "lines": ["┌┄┄┄┄┄┄┄┄┄┄┄┄┄┄┐  ☀", "┊    ╱╲        ╱╲  ┊", "└┄┄┄┄┄┄┄┄┄┄┄┄┄┄┘"],
                     "text": long, "tone": "success"},
                    {"kind": "nav", "items": [{"label": "文字", "icon": "T"}, {"label": "画像", "icon": "🖼"}, {"label": "戻す", "icon": "↩"}]},
                    {"kind": "input", "leading": "＋", "text": long, "trailing": "🎙"}]))
                + art.figure_html(art.make_figure("ui-mock", title="付箋", chrome="note", parts=[
                    {"kind": "text", "text": "メモ・絵文字は使わない"}, {"kind": "buttons", "items": [{"label": "OK"}]}])))

    def check(width):
        assert page.evaluate("document.querySelectorAll('button, input, select, textarea, [tabindex]').length") == 0
        assert page.evaluate("[...document.querySelectorAll('.aa-mock')].every(el => el.getAttribute('role') === 'img'"
                             " && el.getAttribute('aria-label').length > 0)"), width
        note = page.evaluate("""(() => {
          const lum = c => { const [r, g, b] = c.match(/[0-9.]+/g).slice(0, 3).map(Number)
            .map(x => x / 255).map(x => x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4);
            return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
          const box = document.querySelector('.aa-mock-note');
          return [...box.querySelectorAll('p, .aa-mock-btn')].map(el => {
            const a = lum(getComputedStyle(el).color), b = lum(getComputedStyle(box).backgroundColor);
            return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05); });
        })()""")
        assert len(note) == 2 and min(note) >= 4.5, (width, note)
        # The original long URL and the newer chat each have a left/right
        # pair. Check both inside their own mock instead of selecting globally.
        mocks = page.locator(".aa-mock").filter(has=page.locator(".aa-mock-bubble[data-mock-right]"))
        assert mocks.count() == 2, (width, mocks.count())
        for mock in mocks.all():
            right = mock.locator(".aa-mock-bubble[data-mock-right]")
            left = mock.locator(".aa-mock-bubble:not([data-mock-right])")
            assert right.count() == left.count() == 1, (width, right.count(), left.count())
            rbox, lbox = right.bounding_box(), left.bounding_box()
            assert rbox["x"] + rbox["width"] > lbox["x"] + lbox["width"], (width, lbox, rbox)

    assert_static_fits(page, fragment, check)


def assert_mock_screens(page, results: Path) -> None:
    """🖼 Every mock of docs/ui-mock-screens.md and docs/ui-mocks.md stays inside its own frame at phone and desktop widths in both themes: nothing
    is cut off, sticks out or lies over the part before it. One picture per genre is kept beside the capture evidence."""
    genres, name = {}, ""
    documents = "\n".join((ROOT / "docs" / file).read_text(encoding="utf-8") for file in ("ui-mock-screens.md", "ui-mocks.md"))
    for heading, fence in re.findall(r"^## (.+)$|^~~~toon\n(ui-mock:\n.*?|blocks.*?)^~~~$", documents, re.M | re.S):
        if heading:
            name = heading
        elif fence.startswith("ui-mock:"):
            genres.setdefault(name, []).append(art.figure_html(art.parse_figure(fence.encode(), input_format="toon"), css="none"))
    body = "".join(f'<section data-genre="{number}"><h2>{html.escape(name)}</h2><div>{"".join(drawn)}</div></section>'
                   for number, (name, drawn) in enumerate(genres.items(), 1))
    sheet = ('<style>' + art.figure_css("ui-mock") + 'section>div{display:flex;flex-wrap:wrap;gap:16px;align-items:flex-start}'
             'section figure{flex:0 1 20rem;margin:0}section figure:has(.aa-mock-columns),.aa-mock-tv{flex-basis:40rem}</style>')
    shots, problems = results / "mock-screens", []
    shots.mkdir(parents=True, exist_ok=True)
    for theme in ("github-like", "modern"):
        for width in (320, 360, 600, 1280):
            page.set_viewport_size({"width": width, "height": 900})
            _show(page, theme, sheet + body)
            problems += [(theme, width, *found) for found in page.evaluate("""() => { const out = [];
              for (const mock of document.querySelectorAll('.aa-mock')) {
                const say = what => out.push([mock.getAttribute('aria-label').split('／')[0], what]), M = mock.getBoundingClientRect();
                if (M.right > innerWidth + 1) say('wider than the page');
                for (const el of mock.querySelectorAll('*')) {
                  const css = getComputedStyle(el), r = el.getBoundingClientRect(), what = `${el.localName}.${el.getAttribute('class')} ${el.textContent.slice(0, 24)}`;
                  if (el.ownerSVGElement) { if (el.localName === 'text' && (r.left < M.left || r.right > M.right)) say('label outside: ' + what); continue; }
                  if (r.right > M.right + 1 || r.left < M.left - 1) say('outside: ' + what);
                  if (css.display !== 'inline' && el.clientWidth && el.scrollWidth > el.clientWidth + 2) say(`cut by ${el.scrollWidth - el.clientWidth}px: ` + what);
                }
                for (const box of mock.querySelectorAll('.aa-mock-body, .aa-mock-columns > div')) for (let i = 1; i < box.children.length; i++) {
                  const a = box.children[i - 1].getBoundingClientRect(), b = box.children[i].getBoundingClientRect();
                  if (b.top < a.bottom - 1 && b.left < a.right - 1 && a.left < b.right - 1) say('lies over the part before: ' + box.children[i].textContent.slice(0, 24));
                } }
              return out; }""")]
            if width in (360, 1280):
                for number in range(1, len(genres) + 1):
                    page.locator(f'[data-genre="{number}"]').screenshot(path=shots / f"{number:02}-{theme}-{width}.png", animations="disabled")
    page.set_viewport_size({"width": 1280, "height": 900})
    seen = {}
    for theme, width, title, what in problems:
        seen.setdefault((title, what), []).append(f"{theme} {width}")
    (shots / "problems.txt").write_text("".join(f"{title} | {what} | {', '.join(where)}\n" for (title, what), where in seen.items()), encoding="utf-8")
    assert not seen, f"{len(seen)} problems in the mock screens: " + "\n".join(map(str, list(seen)[:60]))


def assert_live_screens(page, results: Path) -> None:
    """👆 Every ``blocks`` screen of docs/ui-mock-screens.md works with no script: all of its controls answer, and no state is
    wider than a phone."""
    import pysaiyanweboo as ui
    from pswlib import page as pagelib

    shots, problems, errors = results / "live-screens", [], []
    shots.mkdir(parents=True, exist_ok=True)
    page.on("pageerror", lambda error: errors.append(str(error)))
    fences = re.findall(r"^\*\*(👆 [^\n]+)\*\*$.*?^~~~toon\nblocks(\[.*?)^~~~$", (ROOT / "docs/ui-mock-screens.md").read_text(encoding="utf-8"), re.M | re.S)
    wide = "() => document.documentElement.scrollWidth - innerWidth"
    for number, (name, fence) in enumerate(fences, 1):
        fragment = pagelib.page_fence_html(fence)
        for theme, width in (("github-like", 1280), ("modern", 320)):
            page.set_viewport_size({"width": width, "height": 900})
            page.set_content(pagelib.render_document(trusted_html=f'<main class="ui-page">{fragment}</main>', title=name, theme=theme,
                                                css=ui.core_css(theme=theme) + pagelib.page_fragment_css(fragment)))
            for state in ("as written", "opened", "pressed"):
                if state == "opened":
                    page.evaluate("() => document.querySelectorAll('details').forEach(row => { row.name = ''; row.open = true; })")
                if state == "pressed":
                    for control in page.locator("main input:enabled, main select:enabled").all():
                        if not control.is_visible() and not control.evaluate("input => input.labels?.length && input.labels[0].checkVisibility()"):
                            continue
                        if control.evaluate("control => control.localName") == "select":
                            control.select_option(index=control.locator("option").count() - 1)
                        elif not control.is_checked():
                            control.evaluate("input => (input.labels?.[0] ?? input).click()")
                            if not control.is_checked():
                                problems.append((name, width, "a control does not answer"))
                if page.evaluate(wide) > 0:
                    problems.append((name, width, f"wider than the page when {state}"))
                page.screenshot(path=shots / f"{number:02}-{width}-{state.replace(' ', '-')}.png", full_page=True, animations="disabled")
    page.set_viewport_size({"width": 1280, "height": 900})
    assert len(fences) > 30 and not problems and not errors, f"{len(problems)} problems in {len(fences)} live screens: {problems[:40]} {errors[:4]}"


def assert_bento_grid(page):
    """Spans hold when wide; the container query switches to the narrow columns; bodies and long text fit 320 px."""
    bodies = [{"id": "s", "label": "strip", "col_span": 2, "body": {"diagram": {"layout": "strip", "nodes": [
                  {"id": "a", "label": "とても長い段の名前" * 4}, {"id": "b", "label": "b"}], "rows": [["a", "b"]]}}},
              {"id": "c", "label": "checklist", "row_span": 3, "body": {"checklist": {"sections": [
                  {"heading": "見出し", "items": [{"label": "長い項目" * 12, "state": "done"}]}]}}},
              {"id": "m", "label": "ui-mock", "body": {"ui-mock": {"parts": [
                  {"kind": "buttons", "items": [{"label": "とても長いボタン" * 4, "mark": "cursor"}]}]}}},
              {"id": "b", "label": "bits", "body": {"bits": {"rows": [{"label": "mask", "cells": [
                  {"text": "255"}, {"text": "255"}, {"text": "255"}, {"text": "0"}]}]}}},
              {"id": "l", "label": "https://example.com/" + "a" * 100, "col_span": 6}]
    fragment = (art.figure_html(_figure("responsive-bento-grid.toon"))
                + art.figure_html(art.make_figure("bento", title="中身", columns=6, cards=bodies)))

    def check(width):
        box = lambda card: page.locator(f'.aa-bento [data-bento-card="{card}"]').first.bounding_box()
        stats, about, hero, media = (box(c) for c in ("stats", "about", "hero", "media"))
        if width == 1280:
            assert abs(hero["width"] - (stats["width"] * 2 + (about["x"] - stats["x"] - stats["width"]))) < 2, (width, hero)
            assert media["height"] > stats["height"] * 1.8, (width, media, stats)
            assert abs(stats["y"] - hero["y"]) < 1 and hero["x"] > about["x"], (width, stats, hero)
        else:
            assert abs(stats["width"] - about["width"]) < 1 and abs(stats["y"] - about["y"]) < 1, (width, stats, about)
            assert abs(hero["width"] - (about["x"] + about["width"] - stats["x"])) < 2, (width, hero)
        assert page.evaluate("[...document.querySelectorAll('.aa-bento-card')].map(el => el.dataset.bentoCard).join()") == (
            "stats,about,hero,media,feat,feed,promo,tasks,card,s,c,m,b,l"), width
        columns = page.evaluate("getComputedStyle(document.querySelectorAll('.aa-bento-grid')[1]).gridTemplateColumns.split(' ').length")
        assert columns == (6 if width == 1280 else 1), (width, columns)

    assert_static_fits(page, fragment, check)


def assert_bento_hub(page):
    """The hub keeps cards around the centre when wide, puts the centre first when narrow and fits 320 px."""
    many = [{"id": str(i), "number": f"{i:02}", "label": "とても長い道具の名前" * 3 if i == 4 else f"tool {i}",
             "tag": "MOBILE & APPS" * (3 if i == 5 else 1), "done": i % 2 == 0,
             "href": "https://example.com/" + "a" * 80 if i == 6 else ""} for i in range(1, 25)]
    fragment = (art.figure_html(_figure("toolchain-hub-bento.toon"))
                + art.figure_html(art.make_figure("bento", title="24枚", layout="hub", cards=many, center={"ui-mock": {
                    "parts": [{"kind": "text", "text": "中央の模型"}, {"kind": "lines", "count": 3}]}})))

    def check(width):
        hub = page.locator(".aa-hub").first
        center = hub.locator(".aa-hub-center").bounding_box()
        cards = [hub.locator(".aa-hub-card").nth(i).bounding_box() for i in range(6)]
        if width == 1280:
            top, bottom = cards[0], cards[5]
            left, right = cards[1:3], cards[3:5]
            assert top["y"] + top["height"] <= center["y"] + 1 and bottom["y"] >= center["y"] + center["height"] - 1, (
                width, top, center, bottom)
            assert all(c["x"] + c["width"] <= center["x"] + 1 for c in left), (width, left, center)
            assert all(c["x"] >= center["x"] + center["width"] - 1 for c in right), (width, right, center)
        else:
            assert all(c["y"] >= center["y"] + center["height"] - 1 for c in cards), (width, center, cards)
            columns = 1 if width < 400 else 2
            assert len({round(c["x"]) for c in cards}) == columns, (width, cards)
        order = page.evaluate("[...document.querySelector('.aa-hub-grid').children].map(el => el.className)")
        assert order == ["aa-hub-center", "aa-hub-cards"], (width, order)
        assert page.evaluate("[...document.querySelectorAll('.aa-hub')[1].querySelectorAll('.aa-hub-num')]"
                             ".map(el => el.textContent).join()") == ",".join(f"{i:02}" for i in range(1, 25)), width
        tags = page.evaluate("""(() => {
          const lum = c => { const [r, g, b] = c.match(/[0-9.]+/g).slice(0, 3).map(Number)
            .map(x => x / 255).map(x => x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4);
            return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
          return [...document.querySelectorAll('.aa-hub-tag')].map(el => {
            const a = lum(getComputedStyle(el).color), b = lum(getComputedStyle(el.parentElement).backgroundColor);
            return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05); });
        })()""")
        assert len(tags) == 30 and min(tags) >= 4.5, (width, min(tags))

    assert_static_fits(page, fragment, check)


def assert_bento_hosts(page):
    """A bento and a hub inside a shrink-to-fit flex child or table cell keep a non-zero width that fits the page,
    and checklist marks inside bento cards meet 4.5:1 against the card in both themes."""
    cards = [{"id": "a", "label": "a"}, {"id": "b", "label": "b", "col_span": 2}]
    ck = {"sections": [{"heading": "今日", "items": [{"label": "項目", "state": s}
                                                     for s in ("done", "doing", "todo", "blocked", "info")]}]}
    bento = art.figure_html(art.make_figure("bento", title="b", columns=3, cards=cards, narrow={"columns": 2}))
    hub = art.figure_html(art.make_figure("bento", title="h", layout="hub", cards=[
        {"id": "a", "label": "a"}, {"id": "b", "label": "b"}, {"id": "c", "label": "c"}, {"id": "d", "label": "d"}],
        center={"ui-mock": {"parts": [{"kind": "text", "text": "c"}]}}))
    marked = art.figure_html(art.make_figure("bento", title="m", cards=[{"id": "c", "label": "tasks", "body": {"checklist": ck}}]))
    hosts = {
        "flex-child": lambda f: '<div style="display:flex"><div>' + f + '</div></div>',
        "table-cell": lambda f: '<table><tr><td>' + f + '</td></tr></table>',
    }
    contrast = r"""(() => {
      const parse = c => { const m = c.match(/[\d.]+/g).map(Number); return [m[0], m[1], m[2], m.length > 3 ? m[3] : 1]; };
      const lum = ([r, g, b]) => { const f = x => { x /= 255; return x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4; };
        return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
      const over = (top, bot) => top.slice(0, 3).map((c, i) => c * top[3] + bot[i] * (1 - top[3])).concat([1]);
      const bgOf = el => { const layers = []; let e = el;
        while (e) { const c = parse(getComputedStyle(e).backgroundColor); if (c[3] > 0) layers.push(c); if (c[3] === 1) break; e = e.parentElement; }
        let acc = [255, 255, 255, 1]; for (let i = layers.length - 1; i >= 0; i--) acc = over(layers[i], acc); return acc; };
      return [...document.querySelectorAll('.aa-bento-card [data-state] > span[aria-label]')].map(el => {
        const bg = bgOf(el), fg = over(parse(getComputedStyle(el).color), bg);
        const a = lum(fg), b = lum(bg);
        return [el.parentElement.dataset.state, Math.round((Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05) * 1000) / 1000]; });
    })()"""
    for theme in ("github-like", "modern"):
        for width in (320, 360, 600, 1280):
            page.set_viewport_size({"width": width, "height": 900})
            for host, wrap in hosts.items():
                _show(page, theme, wrap(bento) + wrap(hub))
                boxes = page.evaluate("[...document.querySelectorAll('.aa-bento, .aa-hub')].map(el => {"
                                      " const r = el.getBoundingClientRect(); return [el.className, r.width, r.left, r.right]; })")
                assert [b[0] for b in boxes] == ["aa-bento", "aa-hub"], (theme, width, host, boxes)
                assert all(b[1] > 0 and b[2] >= 0 and b[3] <= width for b in boxes), (theme, width, host, boxes)
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (theme, width, host)
            _show(page, theme, marked)
            marks = page.evaluate(contrast)
            assert len(marks) == 5 and min(m[1] for m in marks) >= 4.5, (theme, width, marks)
    page.set_viewport_size({"width": 1280, "height": 900})


def assert_checklist_marks(page):
    """Checklist marks, standalone and inside frames, compare, panel, bento and terminal, meet 4.5:1 against their
    real background in both themes from 320 to 1280 px, and on dark pages that set no color-scheme."""
    ck = {"sections": [{"heading": "今日", "items": [{"label": "項目", "state": s}
                                                     for s in ("done", "doing", "todo", "blocked", "info")]}]}
    figure = lambda kind, **data: art.figure_html(art.make_figure(kind, **data))
    fragment = (
        figure("checklist", title="単独", **ck)
        + figure("frames", title="コマ", frames=[{"label": "1", "checklist": ck},
                                                {"label": "2", "terminal": {"body": {"checklist": ck}}}])
        + figure("compare", title="比較", sides=[{"label": "前", "body": {"checklist": ck}},
                                                {"label": "後", "body": {"checklist": ck}}])
        + figure("panel", title="パネル", figures=[{"schema": art.FIGURE_SCHEMA, "kind": "checklist",
                                                   "data": {"title": "中", **ck}}])
        + figure("bento", title="格子", cards=[{"id": "c", "label": "tasks", "body": {"checklist": ck}}])
        + figure("terminal", title="端末", body={"checklist": ck}))
    contrast = r"""(() => {
      const parse = c => { const m = c.match(/[\d.]+/g).map(Number); return [m[0], m[1], m[2], m.length > 3 ? m[3] : 1]; };
      const lum = ([r, g, b]) => { const f = x => { x /= 255; return x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4; };
        return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
      const over = (top, bot) => top.slice(0, 3).map((c, i) => c * top[3] + bot[i] * (1 - top[3])).concat([1]);
      const bgOf = el => { const layers = []; let e = el;
        while (e) { const c = parse(getComputedStyle(e).backgroundColor); if (c[3] > 0) layers.push(c); if (c[3] === 1) break; e = e.parentElement; }
        let acc = [255, 255, 255, 1]; for (let i = layers.length - 1; i >= 0; i--) acc = over(layers[i], acc); return acc; };
      return [...document.querySelectorAll('.ascii-artist-checklist [data-state] > span[aria-label]')].map(el => {
        const bg = bgOf(el), fg = over(parse(getComputedStyle(el).color), bg);
        const a = lum(fg), b = lum(bg);
        const where = el.closest('.aa-term') ? 'terminal' : el.closest('.aa-bento-card') ? 'bento' : 'page';
        return [where, el.parentElement.dataset.state, bg.slice(0, 3).map(Math.round).join(','),
                Math.round((Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05) * 1000) / 1000]; });
    })()"""
    for theme in ("github-like", "modern"):
        for width in (320, 360, 600, 1280):
            page.set_viewport_size({"width": width, "height": 900})
            _show(page, theme, fragment)
            marks = page.evaluate(contrast)
            assert len(marks) == 40, (theme, width, len(marks))
            assert min(m[3] for m in marks) >= 4.5, (theme, width, [m for m in marks if m[3] < 4.5])
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (theme, width)
    # Pages without color-scheme (modern palette with its color-scheme removed, a dark host page) under either
    # colour preference: the marks must not depend on color-scheme, and non-terminal marks keep their white chip.
    modern_no_scheme = art.flow_css(theme="modern").replace("color-scheme:dark", "")
    assert modern_no_scheme != art.flow_css(theme="modern")
    hosts = {"modern-no-color-scheme": '<style>' + modern_no_scheme + '</style><main class="ui-page">',
             "dark-host-no-color-scheme": '<style>body{background:#0d1117;color:#d1f7c4}</style><main>'}
    try:
        for scheme in ("light", "dark"):
            page.emulate_media(color_scheme=scheme)
            for host, head in hosts.items():
                for width in (320, 360, 600, 1280):
                    page.set_viewport_size({"width": width, "height": 900})
                    page.set_content('<meta name="viewport" content="width=device-width,initial-scale=1">'
                                     + head + fragment + '</main>')
                    marks = page.evaluate(contrast)
                    assert len(marks) == 40, (host, scheme, width, len(marks))
                    assert all(m[2] == "255,255,255" for m in marks if m[0] != "terminal"), (
                        host, scheme, width, [m for m in marks if m[0] != "terminal" and m[2] != "255,255,255"])
                    assert min(m[3] for m in marks) >= 4.5, (host, scheme, width, [m for m in marks if m[3] < 4.5])
                    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (host, scheme, width)
    finally:
        page.emulate_media(color_scheme=None)
    page.set_viewport_size({"width": 1280, "height": 900})


def assert_tab_rows(page):
    """Terminal tabs wrap beside the title and frames show their labels as tabs; only the active tab is underlined."""
    tabs = [{"label": name, "active": name == "Laptop"} for name in ("Mobile", "Tablet", "Laptop", "Desktop")]
    long = [{"label": "とても長いタブの名前" * 2, "active": i == 5} for i in range(6)]
    checklist = {"sections": [{"heading": "h", "items": [{"label": "i", "state": "done"}]}]}
    fragment = (art.figure_html(art.make_figure("terminal", title="bento.css", tabs=tabs, command="cat bento.css"))
                + art.figure_html(art.make_figure("terminal", title="長い題" * 10, tabs=long))
                + art.figure_html(art.make_figure("frames", title="幅ごと", tabs=True, frames=[
                    {"label": label, "checklist": checklist} for label in ("Base", "≥480", "≥768", "≥1024")])))

    def check(width):
        marks = page.evaluate("[...document.querySelectorAll('.aa-tabs > span')].map(el => [el.hasAttribute('aria-current'),"
                              " getComputedStyle(el).textDecorationLine])")
        assert len(marks) == 26 and all((line == "underline") == current for current, line in marks), (width, marks)
        assert page.evaluate("document.querySelectorAll('a, button, input, label, [tabindex]').length") == 0, width
        ratios = page.evaluate("""(() => {
          const lum = c => { const [r, g, b] = c.match(/[0-9.]+/g).slice(0, 3).map(Number)
            .map(x => x / 255).map(x => x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4);
            return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
          return [...document.querySelectorAll('.aa-term-bar .aa-tabs > span')].map(el => {
            const a = lum(getComputedStyle(el).color), b = lum(getComputedStyle(el.closest('.aa-term-bar')).backgroundColor);
            return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05); });
        })()""")
        assert len(ratios) == 10 and min(ratios) >= 4.5, (width, ratios)

    assert_static_fits(page, fragment, check)


COMPOSITION_CAPTURES = tuple(f"composition-{theme}-{width}.png"
                            for theme in ("github-like", "modern") for width in (320, 1280))


def composition_sample() -> dict:
    """Fixed illustrative states; these values are not observed CI results."""
    return _fixture("minimal-diagnostics.toon")


def composition_fragment(sample: dict) -> str:
    """Assemble fixture input within this CI consumer using canonical providers."""
    from pswlib.forms import stat_tiles
    from pswlib.parts import card, table as render_table

    def section(key: str) -> str:
        return f'<section id="{key}">' + card(
            title=sample["section_titles"][key],
            trusted_html=art.figure_html(sample["figures"][key])) + '</section>'

    mutations = sample["mutations"]
    table = render_table(mutations["headers"], mutations["rows"], row_headers=True,
                     caption=mutations["caption"]) + stat_tiles(mutations["stats"])
    return (
        '<main class="ui-page"><header><h1 class="ui-title">' + html.escape(sample["title"]) + '</h1>'
        '<p>' + html.escape(sample["description"]) + '</p>'
        '<p class="ui-muted">' + html.escape(sample["provenance"]["note"]) + '</p></header>'
        '<div class="ui-grid">' + section("ci") + section("setup") + '</div>'
        + section("inspection")
        + '<section id="mutations">' + card(title=sample["section_titles"]["mutations"],
                                              trusted_html=table) + '</section>'
        + section("schedule") + section("responsibility") + section("relations")
        + section("currency") + '</main>'
    )


def composition_document(sample: dict, theme: str) -> str:
    import pysaiyanweboo as ui
    from pswlib import page as pagelib

    body = composition_fragment(sample)
    return pagelib.render_document(title=sample["title"], theme=theme, trusted_html=body,
                              css=ui.core_css(theme=theme) + pagelib.page_fragment_css(body))


def capture_minimal_diagnostics(page, results: Path, platform_adapter) -> None:
    """Measure the fixture composition in memory; no public page is generated."""
    from unittest import TestCase
    from btklib.svg_text import observe_svg_text
    from playwright.sync_api import expect

    evidence = []

    def record():
        (results / "composition-layout.json").write_text(
            json.dumps(evidence, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    sample = composition_sample()
    specs = sample["figures"]
    mutations = sample["mutations"]
    source = {"path": "tests/fixtures/minimal-diagnostics.toon",
              "kind": sample["provenance"]["kind"],
              "sha256": hashlib.sha256((FIXTURES / "minimal-diagnostics.toon").read_bytes()).hexdigest()}
    for theme in ("github-like", "modern"):
        for width in (320, 1280):
            page.set_viewport_size({"width": width, "height": 900})
            page.set_content(composition_document(sample, theme), wait_until="load")
            page.evaluate("() => document.fonts.ready")
            expect(page.locator("script, link")).to_have_count(0)
            expect(page.locator("header")).to_contain_text(sample["provenance"]["note"])
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            assert page.locator("#mutations thead th").all_text_contents() == mutations["headers"]
            assert page.locator("#mutations tbody tr").evaluate_all(
                "rows => rows.map(r => [...r.cells].map(c => c.textContent))"
            ) == [[str(value) for value in row] for row in mutations["rows"]]
            assert page.locator("#mutations .ui-stat-value").all_text_contents() == [row[1] for row in mutations["stats"]]
            assert page.locator("#mutations .ui-stat-label").all_text_contents() == [row[0] for row in mutations["stats"]]
            assert page.locator("#mutations .ui-stat-value").evaluate_all(
                "els => els.every(e => getComputedStyle(e).display === 'block')")
            for key in ("ci", "setup", "responsibility", "currency"):
                section = page.locator(f"#{key}")
                data = specs[key]["data"]
                assert section.locator("[data-diagram-node]").evaluate_all(
                    "els => els.map(e => e.dataset.diagramNode)"
                ) == [identity for row in data["rows"] for identity in row]
                assert sorted(section.locator("[data-diagram-edge-source]").evaluate_all(
                    "els => els.map(e => [e.dataset.diagramEdgeSource,e.dataset.diagramEdgeTarget])"
                )) == sorted([[e["source"], e["target"]] for e in data["edges"]])
                outer = section.bounding_box()
                assert outer and all(platform_adapter.contains_box(outer, node.bounding_box())
                                     for node in section.locator("[data-diagram-node]").all())
            for key in ("inspection", "schedule"):
                svg = f"#{key} svg"
                scroller = page.locator(f"#{key} [data-axis-scroll]")
                scroller.scroll_into_view_if_needed()
                expected = _axis_labels(specs[key]["data"])
                selectors = [f"{svg} > text:nth-of-type({index + 1})" for index in range(len(expected))]
                check = platform_adapter.layout_checkpoint(page, selectors, targets=[], duration_ms=250)
                canvas = page.locator(svg).bounding_box()
                paint = observe_svg_text(page.locator(svg + " > text"), background_selector=".ui-card",
                                         minimum_css_px=12, minimum_contrast=4.5)
                access = platform_adapter.horizontal_scroll_checkpoint(
                    scroller, selectors=selectors, page_vertical=True)
                evidence.append({"theme": theme, "width": width, "figure": key,
                                 "measurement": "browser-geometry-and-paint", "input": source,
                                 "paint": paint, "scroll_access": access, "svg_box": canvas, **check})
                record()
                # Stationary layout and page-moving reachability are distinct evidence.
                # The canonical evaluator checks both endpoints and transient witnesses.
                within = {"svg": canvas}
                verdict = platform_adapter.evaluate_layout_checkpoint(check, within=within)
                evidence[-1]["layout_verdict"] = verdict
                assert verdict["complete"] and all(reason.startswith("outside:")
                                                    for reason in verdict["failed"]), verdict
                assert selectors and all([box["selector"] for box in check[endpoint]] == selectors
                                         for endpoint in ("boxes", "final_boxes")), check
                _assert_svg_labels(paint, expected)
                assert [entry["selector"] for entry in access["targets"]] == selectors, access
                assert access["ok"] and access["restored"] and access["page_restored"], access
                # Never waive stationary failures using page-vertical evidence.
                # Both policies must refuse this incompatible receipt without another read.
                snapshot = json.dumps([check, access], sort_keys=True)
                for policy in (False, True):
                    with TestCase().assertRaisesRegex(ValueError, "stationary horizontal evidence"):
                        platform_adapter.evaluate_layout_checkpoint(
                            check, within=within, local_scroll=access, allow_overlap=policy)
                assert json.dumps([check, access], sort_keys=True) == snapshot
                evidence[-1]["page_vertical_rejected_policies"] = [False, True]
                record()
            relations = page.locator("#relations .ascii-artist-set-relation")
            expect(relations).to_have_count(len(specs["relations"]["data"]["figures"]))
            outer = page.locator("#relations").bounding_box()
            for item, child in zip(relations.all(), specs["relations"]["data"]["figures"]):
                data = child["data"]
                expect(item).to_have_attribute("data-set-relation", data["relation"])
                expect(item.locator("ellipse")).to_have_count(2)
                expect(item).to_contain_text(data["a"])
                expect(item).to_contain_text(data["b"])
                canvas = item.locator("svg").bounding_box()
                paint = observe_svg_text(item.locator("svg text"),
                                         background_selector=".ui-card",
                                         minimum_css_px=12, minimum_contrast=4.5)
                evidence.append({"theme": theme, "width": width, "figure": "relations",
                                 "relation": data["relation"], "input": source,
                                 "measurement": "browser-geometry-and-paint",
                                 "section_box": outer, "svg_box": canvas, "paint": paint})
                record()
                _assert_svg_labels(paint, ["A", "B"])
                assert platform_adapter.contains_box(outer, canvas)
                assert all(platform_adapter.contains_box(canvas, mark["box"]) for mark in paint["items"])
            page.screenshot(path=results / f"composition-{theme}-{width}.png",
                            full_page=True, animations="disabled")
    page.set_viewport_size({"width": 1280, "height": 900})


# Independent capture lanes: each owns its captures, layout evidence and receipt, so CI runs them on
# separate runners at once. No lane (local re-recording) runs everything in one browser.
LANES = {"figures": ("ascii-output.png", "repository-diagnostics.png", *CARD_CAPTURES, *COMPOSITION_CAPTURES),
         "axis": AXIS_CAPTURES, "status-grid": STATUS_GRID_CAPTURES}


def capture(site: Path, results: Path, expected_sha: str, lane: str | None = None) -> None:
    from playwright.sync_api import expect, sync_playwright

    # Shared geometry and capture validation use the same pinned checkout.
    sys.path.insert(0, str(ROOT / ".browsertestkit"))
    from btk import serve_static
    from btklib import platform_adapter

    # Do not let a previous attempt's complete receipt satisfy current coverage.
    if results.exists():
        shutil.rmtree(results)
    results.mkdir(parents=True)
    canonical = json.loads((site / "repository-diagnostics.json").read_text(encoding="utf-8"))["metadata"]
    assert canonical["head"]["sha"] == expected_sha, "canonical SHA differs from checkout"
    (results / "canonical.json").write_text(json.dumps(canonical, indent=2) + "\n", encoding="utf-8")
    expected_output = write_sample(site)
    expected_cards = write_card_samples(site)
    receipt = {
        "stage": "started", "project": "chromium", "sha": expected_sha,
        "committed_at": canonical["head"]["timestamp"], "generated_at": canonical["generated_at"],
        "run_id": os.environ.get("GITHUB_RUN_ID"), "run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT"),
        "viewport": {"width": 1280, "height": 900}, "captures": [],
    }
    if lane is not None:
        receipt["lane"] = lane
    lanes = tuple(LANES) if lane is None else (lane,)
    try:
        with serve_static(site) as base, sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            context = browser.new_context(viewport=receipt["viewport"])
            context.tracing.start(screenshots=True, snapshots=True, sources=True)
            page = context.new_page()
            receipt["browser_version"] = browser.version
            try:
                if "figures" in lanes:
                    page.goto(base + "/ascii-output.html")
                    logo = page.locator('img[src="./icon.png"]')
                    expect(logo).to_be_visible()
                    assert logo.evaluate("el => el.complete && el.naturalWidth > 0"), "project icon did not decode"
                    output = page.locator("pre.ui-output")
                    expect(output).to_have_text(expected_output, use_inner_text=False)
                    assert output.text_content() == expected_output, "ASCII spacing/escaping changed"
                    assert output.evaluate("el => getComputedStyle(el).whiteSpace") in {"pre", "pre-wrap", "break-spaces"}
                    # The output uses the active shared panel palette, not the old fixed light colors.
                    colors = output.evaluate("""el => {
                        const read = node => {
                            const css = getComputedStyle(node);
                            return {color: css.color, background: css.backgroundColor};
                        };
                        return {output: read(el), panel: read(el.closest('.ui-panel'))};
                    }""")
                    assert colors["panel"]["background"] != "rgba(0, 0, 0, 0)", colors
                    assert colors["output"] == colors["panel"], colors
                    platform_adapter.assert_in_view(output, page)
                    page.screenshot(path=results / "ascii-output.png", animations="disabled")
                    page.goto(base + "/repository-diagnostics.html")
                    logo = page.locator('img[src="./icon.png"]')
                    expect(logo).to_be_visible()
                    assert logo.evaluate("el => el.complete && el.naturalWidth > 0"), "project icon did not decode"
                    metadata = page.locator("#metadata")
                    expect(metadata).to_contain_text(canonical["repository"]["full_name"])
                    expect(metadata).to_contain_text(canonical["head"]["short_sha"])
                    expect(metadata).to_contain_text(canonical["head"]["timestamp"])
                    expect(page.locator("#summary")).to_contain_text("Auth: anonymous")
                    platform_adapter.assert_in_view(metadata, page)
                    page.screenshot(path=results / "repository-diagnostics.png", animations="disabled")
                    capture_card_flows(page, base, results, expected_cards)
                    assert_card_diagrams(page)
                    assert_strip_diagrams(page)
                    assert_card_board(page)
                    assert_still_frames(page)
                    assert_frames_guide(page)
                    assert_chat_scene(page)
                    capture_minimal_diagnostics(page, results, platform_adapter)
                    assert_grid_glyph(page)
                    assert_missing_grid_panel(page, platform_adapter)
                    assert_cell_label_panel(page, platform_adapter)
                    assert_sequence_ladder(page)
                    assert_bits_table(page)
                    assert_icon_array(page)
                    assert_compare_sides(page)
                    assert_role_tree(page)
                    assert_prompt_block(page)
                    assert_terminal_window(page)
                    assert_terminal_frames(page)
                    assert_algorithm_frame(page)
                    assert_card_board_groups(page)
                    assert_ui_mock(page)
                    assert_mock_screens(page, results)
                    assert_live_screens(page, results)
                    assert_bento_grid(page)
                    assert_bento_hub(page)
                    assert_bento_hosts(page)
                    assert_checklist_marks(page)
                    assert_tab_rows(page)
                    assert_css_none(page)
                    assert_semantic_variant(page)
                if "status-grid" in lanes:
                    assert_status_grid(page, platform_adapter, results)
                if "axis" in lanes:
                    capture_axes(page, results, platform_adapter)
                responsive_captures = CARD_CAPTURES + AXIS_CAPTURES + COMPOSITION_CAPTURES + STATUS_GRID_CAPTURES
                for filename in (name for key in lanes for name in LANES[key]):
                    data = (results / filename).read_bytes()
                    viewport = {"width": int(filename.rsplit("-", 1)[1].split(".")[0]), "height": 900} if filename in responsive_captures else receipt["viewport"]
                    receipt["captures"].append({"file": filename, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "viewport": viewport})
            except Exception as exc:
                receipt["stage"] = "failed"
                receipt["error"] = str(exc)
                try:
                    page.screenshot(path=results / "failure.png", animations="disabled")
                except Exception:
                    pass  # Preserve the original assertion/capture exception.
                raise
            finally:
                try:
                    context.tracing.stop(path=results / "trace.zip")
                except Exception as exc:
                    (results / "trace-error.txt").write_text(str(exc), encoding="utf-8")
                browser.close()
        receipt["stage"] = "complete"
    except Exception as exc:
        if receipt["stage"] != "failed":
            receipt["stage"] = "failed"
            receipt["error"] = str(exc)
        raise
    finally:
        (results / "evidence.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, default=ROOT / "_site")
    parser.add_argument("--results", type=Path, default=ROOT / "test-results/pages")
    parser.add_argument("--sha", required=True)
    parser.add_argument("--lane", choices=sorted(LANES), help="capture one independent lane (default: all)")
    args = parser.parse_args(argv)
    capture(args.site.resolve(), args.results.resolve(), args.sha, args.lane)


if __name__ == "__main__":
    raise SystemExit(main())
