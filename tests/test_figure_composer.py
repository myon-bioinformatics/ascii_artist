"""Generic JSON figure composition, scratch templates and status-list rendering.

Stdlib-only and safe under python -S. All data is recorded/illustrative;
this module never fetches GitHub state or infers progress from links.
"""
import copy, json, re, tempfile, unittest
from html.parser import HTMLParser
from pathlib import Path

import ascii_artist as aa
from ascii_artist_cli_test_support import run_cli

ROOT = Path(__file__).resolve().parents[1]
FENCE = chr(96) * 3


def progress_spec():
    return aa.make_figure(
        "checklist", title="横断連携 <script> & 進捗", caption="作業の記録",
        sections=[
            {"heading": "完了した作業", "items": [
                {"label": "共有API", "state": "done",
                 "note": "使わない互換処理を削除", "url": "https://example.org/pull/123?x=1&y=2"},
                {"label": "検証", "state": "doing", "note": "結果を確認する"},
            ]},
            {"heading": "未着手", "items": [
                {"label": "表示確認", "state": "todo"},
                {"label": "保留中", "state": "blocked"},
                {"label": "根拠", "state": "info"},
            ]},
        ])


class _Tags(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.tags = []
        self.feed(source)

    def handle_starttag(self, name, attrs):
        self.tags.append((name, dict(attrs)))


class FigureComposerTests(unittest.TestCase):
    def test_scratch_templates_are_valid_detached(self):
        self.assertEqual(set(aa.FIGURE_KINDS), {"axis", "flow", "checklist", "diagram", "grid", "panel", "set-relation", "card-board", "frames", "chat-scene", "sequence", "bits", "icon-array", "compare", "tree", "prompt", "terminal", "algorithm", "ui-mock", "bento", "text-art", "diagram-diff"})
        for kind in aa.FIGURE_KINDS:
            with self.subTest(kind=kind):
                first, second = aa.figure_template(kind), aa.figure_template(kind)
                self.assertEqual(first, aa.validate_figure(first))
                self.assertEqual(first["schema"], aa.FIGURE_SCHEMA)
                self.assertEqual(first["kind"], kind)
                self.assertIn("<figure", aa.figure_html(first))
                first["data"]["title"] = "Edited"
                self.assertNotEqual(first, second)
                self.assertEqual(second, aa.validate_figure(second))

    def test_composes_with_existing_renderers_no_alternate_engines(self):
        axis = aa.figure_template("axis")
        flow = aa.figure_template("flow")
        self.assertEqual(aa.figure_html(axis), aa.axis_html(axis["data"]))
        self.assertEqual(aa.figure_html(flow), aa.flow_html(flow["data"]))
        for spec in (axis, flow):
            self.assertEqual(aa.parse_figure_json(json.dumps(spec)), spec)

    def test_diagram_delegates_existing_dag_and_preserves_branch_identity(self):
        import html
        value = aa.diagram([aa.Node("a", "判定"), aa.Node("b", "同名"),
                            aa.Node("c", "同名"), aa.Node("d", "<script>")],
                           [("a", "b"), ("a", "c"), ("b", "d"), ("c", "d")])
        spec = aa.make_figure("diagram", title="分岐", **aa.to_dict(value))
        before = copy.deepcopy(spec)
        self.assertIn(html.escape(aa.render_diagram(value, layout="layered")), aa.figure_html(spec))
        self.assertNotIn("<script>", aa.figure_html(spec))
        body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
        self.assertEqual(aa.figure_fence_html(body), aa.figure_html(spec))
        self.assertEqual(aa.parse_figure_json(body), spec)
        self.assertEqual(spec, before)
        for edges in ([{"source":"a","target":"absent"}],
                      [*spec["data"]["edges"], {"source":"d","target":"a"}]):
            with self.assertRaises(ValueError):
                aa.make_figure("diagram", title="invalid", nodes=spec["data"]["nodes"], edges=edges)
        for extra in ({"layout":"unknown"}, {"charset":"unknown"}):
            with self.assertRaises(ValueError):
                aa.make_figure("diagram", title="invalid", **aa.to_dict(value), **extra)

    def test_checklist_rich_html_escapes_content_and_links(self):
        spec = progress_spec()
        before = copy.deepcopy(spec)
        page = aa.figure_html(spec)
        tags = _Tags(page).tags
        self.assertEqual(spec, before)
        self.assertIn("&lt;script&gt; &amp;", page)
        self.assertNotIn("<script>", page)
        self.assertEqual(sum(tag == "li" for tag, _ in tags), 5)
        self.assertEqual(sum(tag == "script" for tag, _ in tags), 0)
        self.assertEqual(sum(tag == "a" for tag, _ in tags), 1)
        hrefs = [attrs["href"] for tag, attrs in tags if tag == "a"]
        self.assertEqual(hrefs, ["https://example.org/pull/123?x=1&y=2"])
        self.assertIn('rel="noopener noreferrer"', page)
        self.assertEqual(page.count('data-state="done"'), 1)
        self.assertIn('aria-label="done"', page)
        self.assertIn("保留中", page)

    def test_checklist_progress_uses_one_record_for_html_text_and_ansi(self):
        labels = ("BlueProbe", "DRAgoWing", "NagoyAction", "PythDRagoras", "QueRyu", "SakAnalytics")
        for done in (0, 3, 6):
            with self.subTest(done=done):
                spec = aa.make_figure(
                    "checklist", title="Tree match", progress=True,
                    sections=[{"heading": "Recorded states", "items": [
                        {"label": label, "state": "done" if i < done else "blocked",
                         "note": "一致" if i < done else "未確認"}
                        for i, label in enumerate(labels)]}],
                )
                before = copy.deepcopy(spec)
                page = aa.figure_html(spec)
                plain, color = aa.figure_text(spec), aa.figure_text(spec, color=True)
                progress = [attrs for tag, attrs in _Tags(page).tags if tag == "progress"]
                self.assertEqual(len(progress), 1)
                self.assertEqual((progress[0]["value"], progress[0]["max"]), (str(done), "6"))
                self.assertIn(f"{done}/6", page)
                self.assertIn(f"{done}/6\n", plain)
                filled = 20 * done // 6
                self.assertIn("[" + "█" * filled + "░" * (20 - filled) + "]", plain)
                self.assertEqual(re.sub(r"\x1b\[[0-9;]+m", "", color), plain)
                for label in labels:
                    self.assertIn(label, page)
                    self.assertIn(label, plain)
                self.assertEqual(spec, before)
                body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
                self.assertEqual(aa.figure_fence_html(body), page)
        result = run_cli(ROOT / "ascii_artist.py", "figure", "--to", "ansi",
                         python_options=("-S",), stdin=json.dumps(spec), cwd=ROOT, timeout=20)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, aa.figure_text(spec, color=True) + "\n")

    def test_checklist_progress_is_optional_and_does_not_infer_state(self):
        spec = progress_spec()
        self.assertNotIn("<progress ", aa.figure_html(spec))
        spec["data"]["progress"] = False
        self.assertNotIn("<progress ", aa.figure_html(spec))
        spec["data"]["progress"] = True
        plain = aa.figure_text(spec)
        self.assertIn("1/5\n", plain)  # info and doing are not done
        self.assertIn("https://example.org/pull/123?x=1&y=2", plain)
        self.assertIn("使わない互換処理を削除", plain)
        spec["data"]["sections"][0]["items"][0]["note"] = "日本語\u009b31m\u202e"
        self.assertIn("日本語\\u009b31m\\u202e", aa.figure_text(spec))
        for invalid in (0, 1, "true", None):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                aa.validate_figure({**spec, "data": {**spec["data"], "progress": invalid}})

    def test_markdown_fence_exact_generic_contract(self):
        spec = progress_spec()
        source = aa.figure_markdown(spec)
        self.assertTrue(source.startswith(FENCE + "ascii-figure\n"))
        body = source.split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
        self.assertEqual(aa.figure_fence_html(body), aa.figure_html(spec))
        self.assertEqual(aa.parse_figure_json(body), spec)
        self.assertNotIn("<script>", aa.figure_fence_html(body))
        self.assertIn("ascii-figure", source)

    def test_unicode_line_separators_do_not_break_fence(self):
        spec = progress_spec()
        spec["data"]["sections"][0]["items"][0]["label"] = "A\u2028B"
        source = aa.figure_markdown(spec)
        self.assertIn("\\u2028", source)
        self.assertNotIn("\u2028", source)
        self.assertEqual(aa.parse_figure_json(source.split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]),
                         aa.validate_figure(spec))

    def test_strict_validation_and_no_mutation(self):
        data = progress_spec()
        changes = [
            lambda s: s.update(extra="x"),
            lambda s: s.update(schema="wrong"),
            lambda s: s.update(kind="unknown"),
            lambda s: s["data"].update(extra=True),
            lambda s: s["data"].update(sections=[]),
            lambda s: s["data"].update(align="justify"),
            lambda s: s["data"]["sections"][0].update(extra=0),
            lambda s: s["data"]["sections"][0]["items"][0].update(state="merged"),
            lambda s: s["data"]["sections"][0]["items"][0].update(label="bad\nlabel"),
            lambda s: s["data"]["sections"][0]["items"][0].update(note=5),
            lambda s: s["data"]["sections"][0]["items"][0].update(url="javascript:alert(1)"),
            lambda s: s["data"]["sections"][0]["items"][0].update(url="https://user:pass@host/x"),
            lambda s: s["data"]["sections"][0]["items"][0].update(url="https://host:99999/x"),
            lambda s: s["data"]["sections"][0]["items"][0].update(url="https://host/hi\nbye"),
            lambda s: s["data"]["sections"][0]["items"][0].update(url="https://"),
            lambda s: s["data"]["sections"][0]["items"][0].update(html="<script>"),
            lambda s: s["data"]["sections"][0].update(items=[]),
        ]
        for change in changes:
            target = copy.deepcopy(data)
            change(target)
            with self.subTest(change=repr(target)[:100]), self.assertRaises(ValueError):
                aa.validate_figure(target)
        self.assertEqual(data, progress_spec())

    def test_json_negative_duplicate_nested_nonfinite_and_limits(self):
        for source in (
            b"\xff", "{", "[]", '"unknown"', '{"schema":"x","schema":"y"}',
            '{"a":{"b":1,"b":2}}', '{"a":NaN}', '{"a":Infinity}',
            '{"a":-Infinity}', '"\ud800"', b" " * (256 * 1024 + 1),
        ):
            with self.subTest(source=repr(source)[:90]), self.assertRaises(ValueError):
                aa.parse_figure_json(source)
        spec = progress_spec()
        spec["data"]["sections"][0]["items"] *= 33
        with self.assertRaises(ValueError):
            aa.validate_figure(spec)

    def test_cli_stdin_file_and_scratch_templates(self):
        spec = progress_spec()
        source = json.dumps(spec, ensure_ascii=False)
        script = ROOT / "ascii_artist.py"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cache 日本語.json"
            path.write_text(source, encoding="utf-8")
            for args, inp in (
                (("figure", "-"), source),
                (("figure", str(path)), None),
                (("figure", str(path), "--to", "markdown"), None),
                (("figure", str(path), "--to", "json"), None),
            ):
                result = run_cli(script, *args, python_options=("-S",),
                                 stdin=inp, cwd=ROOT, timeout=20)
                self.assertEqual(result.returncode, 0, result.stderr)
                if "markdown" in args:
                    self.assertIn(FENCE + "ascii-figure", result.stdout)
                elif "json" in args:
                    self.assertEqual(result.json(), spec)
                else:
                    self.assertIn('<figure class="ascii-artist-checklist"', result.stdout)
            for kind in aa.FIGURE_KINDS:
                result = run_cli(script, "figure-template", kind,
                                 python_options=("-S",), cwd=ROOT, timeout=20)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.json(), aa.figure_template(kind))
            path.write_bytes(b" " * (256 * 1024 + 1))
            oversized = run_cli(script, "figure", str(path),
                                python_options=("-S",), cwd=ROOT, timeout=20)
            self.assertEqual(oversized.returncode, 2)
            self.assertIn("exceeds 256KiB", oversized.stderr)
            self.assertFalse(oversized.stdout)


class SetRelationTests(unittest.TestCase):
    def test_two_set_geometry_labels_and_markdown_roundtrip(self):
        for relation, formula in (("intersects", "A ∩ B ≠ ∅"),
                                  ("contains_all", "B ⊆ A")):
            with self.subTest(relation=relation):
                spec = aa.make_figure("set-relation", title="命題 <script>",
                                      a="観測行 & 正規", b="必須行", relation=relation)
                before = copy.deepcopy(spec)
                page = aa.figure_html(spec)
                tags = _Tags(page).tags
                ellipses = [attrs for tag, attrs in tags if tag == "ellipse"]
                self.assertEqual([e["data-set-role"] for e in ellipses], ["a", "b"])
                a, b = [{k: int(e[k]) for k in ("cx", "cy", "rx", "ry")}
                        for e in ellipses]
                self.assertEqual(a["cy"], b["cy"])
                if relation == "intersects":
                    self.assertEqual(a["rx"], a["ry"])
                    self.assertEqual(a["rx"], b["rx"])
                    self.assertTrue(0 < b["cx"] - a["cx"] < a["rx"] + b["rx"])
                else:
                    self.assertEqual(a["cx"], b["cx"])
                    self.assertGreater(a["rx"], b["rx"])
                    self.assertGreater(a["ry"], b["ry"])
                self.assertIn(formula, page)
                self.assertIn("観測行 &amp; 正規", page)
                self.assertIn("&lt;script&gt;", page)
                self.assertNotIn("<script", page)
                body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
                self.assertEqual(aa.parse_figure_json(body), spec)
                self.assertEqual(aa.figure_fence_html(body), page)
                self.assertEqual(spec, before)

    def test_rcc5_exact_schematic_relations(self):
        cases = {
            "equal": "A = B",
            "proper_subset": "A ⊊ B",
            "proper_superset": "A ⊋ B",
            "overlap": "A ∩ B ≠ ∅; A ⊄ B; B ⊄ A",
            "disjoint": "A ∩ B = ∅",
        }
        children = []
        for relation, formula in cases.items():
            with self.subTest(relation=relation):
                spec = aa.make_figure("set-relation", title=relation,
                                      a="左 <script>", b="右 & B", relation=relation)
                children.append(spec)
                page = aa.figure_html(spec)
                tags = _Tags(page).tags
                ellipses = [attrs for tag, attrs in tags if tag == "ellipse"]
                self.assertEqual([e["data-set-role"] for e in ellipses], ["a", "b"])
                a, b = [tuple(int(e[k]) for k in ("cx", "cy", "rx", "ry")) for e in ellipses]
                self.assertEqual(a[1], b[1])
                self.assertEqual(a[2], a[3])
                self.assertEqual(b[2], b[3])
                distance = abs(a[0] - b[0])
                if relation == "equal":
                    self.assertEqual(a, b)
                    self.assertIn("stroke-dasharray", ellipses[1])
                elif relation == "proper_subset":
                    self.assertLess(distance + a[2], b[2])
                elif relation == "proper_superset":
                    self.assertLess(distance + b[2], a[2])
                elif relation == "overlap":
                    self.assertTrue(abs(a[2] - b[2]) < distance < a[2] + b[2])
                else:
                    self.assertGreater(distance, a[2] + b[2])
                self.assertIn(formula, page)
                self.assertIn("左 &lt;script&gt;", page)
                self.assertIn("右 &amp; B", page)
                self.assertNotIn("<script>", page)
                body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
                self.assertEqual(aa.parse_figure_json(body), spec)
                self.assertEqual(aa.figure_fence_html(body), page)
        panel = aa.make_figure("panel", title="RCC-5", columns=2, figures=children)
        self.assertEqual(aa.figure_html(panel).count('class="ascii-artist-set-relation"'), 5)

    def test_rejects_unknown_relations_and_geometry(self):
        base = dict(title="Relation", a="A", b="B", relation="intersects")
        for change in ({"relation": "union"}, {"relation": True}, {"relation": None},
                       {"a": ""}, {"b": "bad\nlabel"}, {"a": 12},
                       {"caption": "<" * 241}, {"area": 42}, {"html": "<script>"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                aa.make_figure("set-relation", **(base | change))

    def test_reuses_panel_for_two_propositions(self):
        figures = [aa.make_figure("set-relation", title=relation, a="A", b="B",
                                  relation=relation)
                   for relation in ("intersects", "contains_all")]
        spec = aa.make_figure("panel", title="命題", columns=2, figures=figures)
        page = aa.figure_html(spec)
        for figure in figures:
            self.assertIn(aa.figure_html(figure), page)
        self.assertEqual(aa.parse_figure_json(json.dumps(spec)), spec)


class CompactDiagramExamplesTests(unittest.TestCase):
    def test_tile_density_is_group_local_and_keeps_named_edges(self):
        spec = aa.make_figure(
            "diagram", title="密度", layout="cards", connections="lines",
            nodes=[{"id":"g","label":"Group","density":"tiles","rows":[["a"],["b"]]},
                   {"id":"a","label":"<script>"},
                   {"id":"b","label":"B"},
                   {"id":"h","label":"Regular","rows":[["c"]]},
                   {"id":"c","label":"C"}],
            rows=[["g"],["h"]], edges=[{"source":"a","target":"b"}])
        page = aa.figure_html(spec)
        self.assertEqual(page.count('data-diagram-density="tiles"'), 2)
        self.assertIn("min(100%,3.5rem)", page)
        self.assertIn("min(100%,12rem)", page)
        self.assertIn('data-diagram-edge-source="a" data-diagram-edge-target="b"', page)
        self.assertNotIn('data-diagram-line-source="a"', page)
        self.assertNotIn("<script>", page)
        self.assertIn("&lt;script&gt;", page)
        self.assertEqual(aa.parse_figure_json(json.dumps(spec)), spec)
        before = copy.deepcopy(spec)
        before["data"]["nodes"][0].pop("density")
        diff = aa.diagram_diff(before, spec)
        self.assertEqual(diff["nodes"]["changed"], ["g"])
        self.assertEqual(diff["edges"]["changed"], [])
        combined = aa.compare_diagram_figures(before, spec)
        self.assertIn('data-diagram-density="tiles"', aa.figure_html(combined["figure"]))
        for bad in ("unknown", 2, None):
            wrong = copy.deepcopy(spec)
            wrong["data"]["nodes"][0]["density"] = bad
            with self.assertRaises(ValueError):
                aa.validate_figure(wrong)
        wrong = copy.deepcopy(spec)
        wrong["data"]["nodes"][1]["density"] = "tiles"
        with self.assertRaises(ValueError):
            aa.validate_figure(wrong)

    def test_reference_examples_round_trip_through_existing_renderer(self):
        examples = {
            "figure-ci-comparison.toon": ("75%", "変更後：2件", 18, 0),
            "figure-ci-pytest-path.toon": ("Python 3.15 pytest", "local-ci 固有検査のみ", 8, 0),
            "figure-binary-layout.toon": ("76 B", "DEFLATE", 6, 0),
            "figure-ci-responsibility.toon": ("宣言型 ci.yml", "Err-o-RoadRunner", 33, 27),
            "figure-ci-recovery.toon": ("producer_failed", "log_unavailable", 6, 5),
        }
        for filename, (first, second, node_count, edge_count) in examples.items():
            with self.subTest(filename=filename):
                spec = aa.parse_figure((ROOT / "tests" / "fixtures" / filename).read_bytes(), input_format="toon")
                page = aa.figure_html(spec)
                self.assertIn(first, page)
                self.assertIn(second, page)
                self.assertEqual(len(spec["data"]["nodes"]), node_count)
                self.assertEqual(len(spec["data"]["edges"]), edge_count)
                tags = _Tags(page).tags
                ids = [a["data-diagram-node"] for _, a in tags if "data-diagram-node" in a]
                self.assertCountEqual(ids, [n["id"] for n in spec["data"]["nodes"]])
                pairs = [(a["data-diagram-edge-source"], a["data-diagram-edge-target"])
                         for _, a in tags if "data-diagram-edge-source" in a]
                self.assertCountEqual(pairs, [(e["source"], e["target"]) for e in spec["data"]["edges"]])
                self.assertNotIn("<script", page)
                body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
                self.assertEqual(aa.figure_fence_html(body), page)
                self.assertEqual(aa.parse_figure_json(body), spec)

    def test_count_and_packet_tile_order(self):
        def read(name):
            return aa.parse_figure((ROOT / "tests" / "fixtures" / name).read_bytes(), input_format="toon")["data"]
        comparison = read("figure-ci-comparison.toon")
        nodes = {n["id"]: n for n in comparison["nodes"]}
        for key in ("before", "after"):
            self.assertEqual(len(nodes[key]["rows"][0]), 8)
        self.assertEqual(sum(nodes[i]["tone"] == "success" for i in nodes["after"]["rows"][0]), 2)
        self.assertEqual(sum(nodes[i]["note"] == "省略" for i in nodes["after"]["rows"][0]), 6)
        packet = read("figure-binary-layout.toon")
        fields = {n["id"]: n for n in packet["nodes"]}
        self.assertEqual(fields["packet"]["rows"], [["magic","key","size","digest","payload"]])
        self.assertEqual(sum(int(fields[i]["note"].split()[0]) for i in fields["packet"]["rows"][0][:-1]), 76)
        self.assertEqual(fields["payload"]["note"], "可変長")


if __name__ == "__main__":
    unittest.main()
