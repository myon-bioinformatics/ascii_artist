"""Grid source, ASCII, SVG and Markdown share one validated matrix."""
import copy, json, re, unittest
from html.parser import HTMLParser
from pathlib import Path

import ascii_artist as aa
from ascii_artist_cli_test_support import run_cli

ROOT = Path(__file__).resolve().parents[1]
ITEMS = [
    {"value": 0, "char": " ", "color": "#202020"},
    {"value": 1, "char": ".", "color": "#27865e"},
    {"value": 2, "char": "+", "color": "#318ca8", "label": "<script>"},
    {"value": 3, "char": "#", "color": "#b87c2d", "note": "high"},
]


class Cells(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.cells = []
        self.feed(source)

    def handle_starttag(self, name, attrs):
        attrs = dict(attrs)
        if name == "rect":
            self.cells.append((int(attrs["data-grid-row"]), int(attrs["data-grid-column"]),
                               attrs["data-grid-value"], attrs["fill"]))


class GridTests(unittest.TestCase):
    def test_roundtrip_and_projections(self):
        matrix = [[0, 1, 2], [3, 0, 1]]
        spec = aa.make_figure("grid", title="Grid <script>", matrix=matrix, items=ITEMS)
        before = copy.deepcopy(spec)
        self.assertEqual(aa.grid_text(spec["data"]), " .+\n# .")
        html = aa.figure_html(spec)
        self.assertEqual(Cells(html).cells, [(y, x, str(v), ITEMS[v]["color"])
                         for y, row in enumerate(matrix) for x, v in enumerate(row)])
        self.assertIn('viewBox="0 0 3 2"', html)
        self.assertIn("&lt;script&gt;", html)
        self.assertNotIn("<script>", html)
        body = "\n".join(aa.figure_markdown(spec).splitlines()[1:-1])
        self.assertEqual(aa.parse_figure_json(body), spec)
        self.assertEqual(aa.figure_fence_html(body), html)
        self.assertEqual(spec, before)
        matrix[0][0] = 3
        self.assertEqual(spec["data"]["matrix"][0][0], 0)

    def test_text_spaces_and_invalid_input(self):
        for text in (" . \n#  ", " . \n#  \n", " . \r\n#  \r\n"):
            spec = aa.grid_from_text(text, items=ITEMS)
            self.assertEqual(spec["data"]["matrix"], [[0, 1, 0], [3, 0, 0]])
            self.assertEqual(aa.grid_text(spec["data"]), " . \n#  ")
        for text in ("x", ".\n..", ".\n\n", "", "." * 65):
            with self.assertRaises(ValueError):
                aa.grid_from_text(text, items=ITEMS)

    def test_unstyled_numeric_matrix(self):
        data = {"matrix": [[0, -1.5, 10], [2, 0.25, -0.0]]}
        spec = aa.make_figure("grid", **data)
        self.assertEqual(spec["data"], data)
        self.assertEqual(aa.grid_text(data).split(), ["0", "-1.5", "10", "2", "0.25", "-0.0"])
        self.assertIn("<pre", aa.figure_html(spec))

    def test_reject_shape_values_palette_and_unknown_fields(self):
        bad = [{"matrix": []}, {"matrix": [[]]}, {"matrix": [[0], [0, 1]]},
               {"matrix": [[True]]}, {"matrix": [[None]]}, {"matrix": [[float("nan")]]},
               {"matrix": [[float("inf")]]}, {"matrix": [[2**53]]},
               {"matrix": [[0] * 65]}, {"matrix": [[4]], "items": ITEMS},
               {"matrix": [[0]], "items": ITEMS + [ITEMS[0]]},
               {"matrix": [[0]], "items": [{**ITEMS[0], "color": "url(x)"}]},
               {"matrix": [[0]], "items": [{**ITEMS[0], "char": "xx"}]},
               {"matrix": [[0]], "items": [ITEMS[0], {**ITEMS[1], "char": " "}]},
               {"matrix": [[0]], "unknown": 1}]
        for data in bad:
            with self.subTest(data=data), self.assertRaises(ValueError):
                aa.validate_grid(data)

    def test_explicit_missing_palette_preserves_null_and_zero(self):
        palette = [
            {"value": 0, "char": "0", "color": "#334155"},
            {"value": None, "char": "?", "color": "#334155", "label": "未観測"},
        ]
        data = {"matrix": [[None, 0, None]], "items": palette,
                "cell_style": "blocks", "column_labels": ["null", "0", "null"],
                "show_values": True}
        figure = aa.make_figure("grid", **data)
        before = copy.deepcopy(figure)
        self.assertEqual(aa.grid_text(data), "?0?")
        self.assertEqual(aa.grid_from_text("?0?", items=palette)["data"]["matrix"], [[None, 0, None]])
        body = "\n".join(aa.figure_markdown(figure).splitlines()[1:-1])
        self.assertEqual(aa.parse_figure_json(body), figure)
        page = aa.figure_fence_html(body)
        self.assertEqual(Cells(page).cells, [(0, 0, "null", "#334155"),
                                              (0, 1, "0", "#334155"),
                                              (0, 2, "null", "#334155")])
        self.assertEqual(page.count("data-grid-missing="), 2)
        self.assertIn(">null</text>", page)
        self.assertNotIn("None", page)
        panel = aa.figure_html(aa.make_figure("panel", title="比較", figures=[figure, figure]))
        self.assertEqual(panel.count("data-grid-missing="), 4)
        self.assertNotIn("url(#", panel)
        self.assertEqual(figure, before)
        for invalid in ({"matrix": [[None]]}, {"matrix": [[None]], "items": palette[:1]},
                        {"matrix": [[0]], "items": palette + [dict(palette[1], char="X")]},
                        {"matrix": [[None]], "colors": [["#334155"]]}):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                aa.validate_grid(invalid)

    def test_cell_labels_preserve_values_and_escaped_text(self):
        import xml.etree.ElementTree as ET

        palette = [{"value": 0, "char": "M", "color": "#697589", "label": "MISS"},
                   {"value": 1, "char": "H", "color": "#32834a", "label": "HIT"},
                   {"value": None, "char": "?", "color": "#334155", "label": "<未観測>"}]
        data = dict(matrix=[[0, 1, 0, 1, 0, 1], [1, 0, 0, 0, 1, None]],
                    items=palette, cell_style="blocks", show_labels=True)
        figure = aa.make_figure("grid", **data)
        before = copy.deepcopy(figure)
        svg = aa.grid_svg(data)
        root = ET.fromstring(svg)
        texts = [node for node in root.iter("{http://www.w3.org/2000/svg}text")
                 if node.get("data-grid-cell-label") is not None]
        self.assertEqual([n.text for n in texts],
                         ["MISS", "HIT", "MISS", "HIT", "MISS", "HIT",
                          "HIT", "MISS", "MISS", "MISS", "HIT", "<未観測>"])
        self.assertEqual([n.get("data-grid-cell-label") for n in texts],
                         [f"{y},{x}" for y in range(2) for x in range(6)])
        self.assertTrue(all(n.get("font-size") == "0.5" for n in texts))
        self.assertEqual([v for _, _, v, _ in Cells(svg).cells],
                         ["0", "1", "0", "1", "0", "1", "1", "0", "0", "0", "1", "null"])
        self.assertEqual(aa.grid_text(data), "MHMHMH\nHMMMH?")
        body = "\n".join(aa.figure_markdown(figure).splitlines()[1:-1])
        html = aa.figure_fence_html(body)
        self.assertEqual(aa.parse_figure_json(body), figure)
        self.assertIn("data-grid-scroll", html)
        self.assertIn("&lt;未観測&gt;", html)
        self.assertEqual(html.count("data-grid-missing="), 1)
        self.assertEqual(figure, before)
        self.assertNotIn("data-grid-cell-label", aa.grid_svg(dict(data, show_labels=False)))
        for bad in ({"show_labels": 1}, {"show_values": True},
                    {"cell_style": "square"}, {"items": [dict(palette[0], label=""), *palette[1:]]},
                    {"items": [dict(palette[0], label="長"*17), *palette[1:]]}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                aa.validate_grid(data | bad)
        with self.assertRaises(ValueError):
            aa.validate_grid({"matrix": [[0]], "cell_style": "blocks", "show_labels": True})

    def test_explicit_colors_labels_and_panel(self):
        matrix = [[1.25, -2.5], [0, 4]]
        colors = [["#102030", "#ffffff"], ["#cccccc", "#338855"]]
        grid = aa.make_figure("grid", title="Values", matrix=matrix, colors=colors, show_values=True)
        source = copy.deepcopy(grid)
        page = aa.figure_html(grid)
        self.assertEqual(Cells(page).cells, [(y, x, str(v), colors[y][x])
            for y, row in enumerate(matrix) for x, v in enumerate(row)])
        self.assertIn(">1.25</text>", page)
        self.assertIn(">-2.5</text>", page)
        self.assertEqual(aa.grid_text(grid["data"]).split(), ["1.25", "-2.5", "0", "4"])
        panel = aa.make_figure("panel", title="<script>", columns=2,
            figures=[grid, aa.figure_template("grid")], formula="A ≈ UΣVᵀ <script>", caption="Note")
        page = aa.figure_html(panel)
        self.assertIn('class="ascii-artist-panel"', page)
        self.assertEqual(page.count('class="ascii-artist-grid"'), 2)
        self.assertIn("A ≈ UΣVᵀ &lt;script&gt;", page)
        self.assertNotIn("<script>", page)
        body = "\n".join(aa.figure_markdown(panel).splitlines()[1:-1])
        self.assertEqual(aa.parse_figure_json(body), panel)
        self.assertEqual(aa.figure_fence_html(body), page)
        self.assertEqual(grid, source)
        for bad in ({"colors": [["#ffffff"]]}, {"colors": [["url(x)", "#ffffff"]]*2},
                    {"show_values": 1}, {"colors": colors, "items": ITEMS}):
            with self.assertRaises(ValueError):
                aa.make_figure("grid", matrix=matrix, **bad)
        for bad in ({"figures": [panel]}, {"columns": 0}, {"figures": []}, {"columns": True}):
            args = {"title": "bad", "figures": [grid], **bad}
            with self.assertRaises(ValueError):
                aa.make_figure("panel", **args)

    def test_standalone_grid_svg_reuses_exact_cell_projection(self):
        import xml.etree.ElementTree as ET
        data = {"matrix": [[0, 1], [2, 3]], "items": ITEMS, "title": "<script>"}
        before = copy.deepcopy(data)
        svg = aa.grid_svg(data)
        self.assertIn(svg, aa.grid_html(data))
        self.assertEqual(data, before)
        self.assertEqual(Cells(svg).cells, Cells(aa.grid_html(data)).cells)
        large = {"matrix": [[(x + y) % 4 for x in range(128)] for y in range(128)],
                 "items": ITEMS}
        root = ET.fromstring(aa.grid_svg(large, pixel_width=512, pixel_height=512))
        self.assertEqual(root.attrib["viewBox"], "0 0 128 128")
        self.assertEqual(root.attrib["width"], "512")
        self.assertEqual(root.attrib["height"], "512")
        rects = list(root.iter("{http://www.w3.org/2000/svg}rect"))
        self.assertEqual(len(rects), 128 * 128)
        self.assertEqual(rects[-1].get("data-grid-value"), "2")
        with self.assertRaises(ValueError):
            aa.validate_grid(large)
        for bad in ({"matrix": [[0] * 129]}, {"matrix": [[True]]},
                    {"matrix": [[4]], "items": ITEMS}):
            with self.assertRaises(ValueError):
                aa.grid_svg(bad)
        for bad_size in (True, 0, 8193):
            with self.assertRaises(ValueError):
                aa.grid_svg(data, pixel_width=bad_size)

    def test_numbers_alone_are_shaded_by_value_when_drawn(self):
        fills = lambda fragment: re.findall(r'data-grid-value="[^"]*" [^>]*fill="(#[0-9a-f]{6})"', fragment)  # noqa: E731
        shaded = aa.figure_html(aa.make_figure("grid", matrix=[[0, 5], [10, 10]], show_values=True))
        self.assertEqual(fills(shaded), ["#eff6ff", "#86a2ec", "#1d4ed8", "#1d4ed8"])
        self.assertIn('fill="#ffffff" text-anchor="middle" dominant-baseline="central">10<', shaded)   # light ink on the dark end
        for extra in ({"cell_style": "blocks"}, {"row_labels": ["a", "b"]}, {"column_labels": ["a", "b"]}):
            self.assertEqual(len(set(fills(aa.figure_html(aa.make_figure("grid", matrix=[[0, 5], [10, 10]], **extra))))), 3)
        self.assertEqual(set(fills(aa.figure_html(aa.make_figure("grid", matrix=[[7, 7]], show_values=True)))), {"#eff6ff"})
        bare = aa.figure_html(aa.make_figure("grid", matrix=[[0, 5], [10, 10]]))
        self.assertNotIn("<svg", bare)
        self.assertIn("<pre", bare)
        own = aa.figure_html(aa.make_figure("grid", matrix=[[0, 1]], colors=[["#123456", "#abcdef"]], show_values=True))
        self.assertEqual(fills(own), ["#123456", "#abcdef"])
        with self.assertRaises(ValueError):
            aa.make_figure("grid", matrix=[[None, 1]], show_values=True)

    def test_cli(self):
        spec = aa.make_figure("grid", matrix=[[0, 1], [2, 3]], items=ITEMS)
        result = run_cli(ROOT / "ascii_artist.py", "figure", "-", "--to", "text",
                         python_options=("-S",), stdin=json.dumps(spec), cwd=ROOT, timeout=20)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, " .\n+#\n")


if __name__ == "__main__":
    unittest.main()
