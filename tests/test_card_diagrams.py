"""Card diagram presentation: reuse the canonical DAG and typed figure fence."""
import copy, json, subprocess, sys, unittest
from pathlib import Path

import ascii_artist as aa
from ascii_artist_cli_test_support import start_tags

ROOT = Path(__file__).resolve().parents[1]


def load_example(name):
    return aa._toon_codec().loads((ROOT / "tests" / "fixtures" / name).read_text(encoding="utf-8"), strict=True)


class CardDiagramTests(unittest.TestCase):
    def test_existing_dag_automatic_layers(self):
        d = aa.diagram(["input", "left", "right", "end"],
                       [("input", "left"), ("input", "right"), ("left", "end")])
        spec = aa.make_figure("diagram", title="Branches", layout="cards", **aa.to_dict(d))
        self.assertEqual(spec["data"]["rows"], [["input"], ["left", "right"], ["end"]])
        fragment = aa.figure_html(spec)
        self.assertIn('class="ascii-artist-card-diagram"', fragment)
        self.assertEqual(fragment.count('data-diagram-edge-source='), 3)
        self.assertIn('data-diagram-edge-source="left" data-diagram-edge-target="end"', fragment)
        self.assertNotIn('data-diagram-edge-source="right" data-diagram-edge-target="end"', fragment)

    def test_examples_roundtrip_exact_edges_and_no_phantom_containment(self):
        for filename in ("grouped-diagram.toon", "branch-diagram.toon"):
            with self.subTest(filename=filename):
                original = load_example(filename)
                before = copy.deepcopy(original)
                spec = aa.validate_figure(original)
                fragment = aa.figure_html(spec)
                tags = start_tags(fragment)
                rendered = [a["data-diagram-node"] for _, a in tags if "data-diagram-node" in a]
                self.assertCountEqual(rendered, [n["id"] for n in spec["data"]["nodes"]])
                observed = [(a["data-diagram-edge-source"], a["data-diagram-edge-target"])
                            for _, a in tags if "data-diagram-edge-source" in a]
                self.assertCountEqual(observed, [(e["source"], e["target"]) for e in spec["data"]["edges"]])
                self.assertEqual(original, before)
                fence = aa.figure_markdown(spec)
                body = "\n".join(fence.splitlines()[1:-1])
                self.assertEqual(aa.parse_figure_json(body), spec)
                self.assertEqual(aa.figure_fence_html(body), fragment)
                self.assertIn('data-diagram-kind="group"', fragment)

    def test_nested_groups_duplicate_labels_parallel_labels_and_escaping(self):
        raw = {"title": "<script> &", "layout": "cards", "rows": [["outer"], ["b"]],
               "nodes": [
                   {"id": "outer", "label": "Outer", "rows": [["inner"]]},
                   {"id": "inner", "label": "Inner", "rows": [["a"]]},
                   {"id": "a", "label": "same", "note": "<script>", "tone": "success", "icon": "✓"},
                   {"id": "b", "label": "same", "icon": "<&>"},
               ], "edges": [{"source": "a", "target": "b", "label": "<script>"},
                            {"source": "a", "target": "b", "label": "second"}]}
        spec = aa.make_figure("diagram", **raw)
        fragment = aa.figure_html(spec)
        self.assertIn("same [a]", fragment)
        self.assertIn("same [b]", fragment)
        self.assertIn("✓ same [a]", fragment)
        self.assertIn("&lt;&amp;&gt; same [b]", fragment)
        self.assertIn("same [a] · &lt;script&gt;", fragment)
        self.assertIn("same [a] · second", fragment)
        self.assertNotIn("<script>", fragment)
        self.assertEqual(fragment.count("data-diagram-edge-source="), 2)
        self.assertEqual(fragment.count('data-diagram-kind="group"'), 2)
        self.assertIn('data-diagram-tone="success"', fragment)

    def test_reject_missing_duplicate_unknown_cycles_and_unsupported_fields(self):
        raw = load_example("grouped-diagram.toon")
        changes = [
            lambda d: d.pop("rows"),
            lambda d: d["rows"].append(["platform"]),
            lambda d: d["rows"].append(["unknown"]),
            lambda d: d["rows"].pop(),
            lambda d: d["nodes"][1].update(rows=[["decl"]]),
            lambda d: d["nodes"][1].update(rows=[]),
            lambda d: d["nodes"][1].update(rows=[[[]]]),
            lambda d: d["nodes"][1].update(tone="url(evil)"),
            lambda d: d["nodes"][1].update(icon="x" * 17),
            lambda d: d["nodes"][1].update(html="<script>"),
            lambda d: d["nodes"][1].update(id="platform"),
            lambda d: d["edges"].append({"source": "evidence", "target": "platform"}),
            lambda d: d["edges"].append({"source": "unknown", "target": "platform"}),
            lambda d: d["edges"].append(copy.deepcopy(d["edges"][0])),
            lambda d: d["edges"][0].update(label="a\nb"),
            lambda d: d["edges"][0].update(color="red"),
            lambda d: d["edges"].extend([{}] * 256),
            lambda d: d["nodes"].extend([{}] * 64),
        ]
        for i, change in enumerate(changes):
            target = copy.deepcopy(raw)
            change(target["data"])
            with self.subTest(i=i), self.assertRaises(ValueError):
                aa.validate_figure(target)

    def test_depth_bound_and_direct_recursive_input(self):
        nodes = [{"id": str(i), "label": str(i), "rows": [[str(i + 1)]]}
                 for i in range(7)] + [{"id": "7", "label": "Leaf"}]
        with self.assertRaises(ValueError):
            aa.make_figure("diagram", title="Deep", layout="cards",
                           nodes=nodes, edges=[], rows=[["0"]])

    def test_numbered_steps_and_outcomes_reuse_same_card_diagram(self):
        raw = load_example("lifecycle-diagram.toon")
        before = copy.deepcopy(raw)
        spec = aa.validate_figure(raw)
        self.assertEqual(raw, before)
        fragment = aa.figure_html(spec)
        tags = start_tags(fragment)
        steps = [attrs["data-diagram-step"] for _, attrs in tags
                 if "data-diagram-step" in attrs]
        self.assertEqual(steps, ["1", "2", "3", "4", "5"])
        self.assertEqual(sum("data-diagram-step-marker" in attrs for _, attrs in tags), 5)
        self.assertIn('aria-label="1. 受付済み"', fragment)
        self.assertIn("text-align:start", fragment)
        self.assertIn('data-diagram-tone="success"', fragment)
        self.assertIn('data-diagram-tone="danger"', fragment)
        self.assertCountEqual(
            [(a["data-diagram-edge-source"], a["data-diagram-edge-target"])
             for _, a in tags if "data-diagram-edge-source" in a],
            [(e["source"], e["target"]) for e in spec["data"]["edges"]],
        )
        body = "\n".join(aa.figure_markdown(spec).splitlines()[1:-1])
        self.assertEqual(aa.figure_fence_html(body), fragment)
        self.assertEqual(aa.parse_figure_json(body), spec)

    def test_step_marker_is_not_an_edge_or_progress_claim(self):
        spec = aa.make_figure(
            "diagram", title="Labels", layout="cards",
            nodes=[{"id": "a", "label": "<script>", "step": 9},
                   {"id": "b", "label": "B", "step": 2},
                   {"id": "c", "label": "C"}],
            edges=[], rows=[["a"], ["b", "c"]],
        )
        fragment = aa.figure_html(spec)
        self.assertNotIn("data-diagram-edge-source", fragment)
        self.assertNotIn("aria-current", fragment)
        self.assertNotIn("<script>", fragment)
        self.assertIn('aria-label="9. &lt;script&gt;"', fragment)
        self.assertIn('data-diagram-step="2"', fragment)

    def test_step_bounds(self):
        for invalid in (0, -1, 1000, True, False, 1.0, "1", None, [], {}):
            raw = load_example("lifecycle-diagram.toon")
            raw["data"]["nodes"][0]["step"] = invalid
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                aa.validate_figure(raw)
        raw = load_example("lifecycle-diagram.toon")
        raw["data"]["nodes"][0]["step"] = 999
        self.assertIn('data-diagram-step="999"', aa.figure_html(raw))

    def test_line_examples_preserve_exact_relations_and_fallback(self):
        for filename in ("handoff-lines.toon", "parallel-lanes.toon",
                         "mutation-comparison.toon", "batch-comparison.toon",
                         "evidence-reuse.toon", "snapshot-transfer.toon"):
            with self.subTest(filename=filename):
                spec = aa.validate_figure(load_example(filename))
                fragment = aa.figure_html(spec)
                tags = start_tags(fragment)
                expected = [(e["source"], e["target"]) for e in spec["data"]["edges"]]
                routed = [(a["data-diagram-line-source"], a["data-diagram-line-target"])
                          for _, a in tags if "data-diagram-line-source" in a]
                fallback = [(a["data-diagram-edge-source"], a["data-diagram-edge-target"])
                            for _, a in tags if "data-diagram-edge-source" in a]
                self.assertCountEqual(expected, routed)
                self.assertCountEqual(expected, fallback)
                arrows = [a["data-diagram-arrow-target"] for _, a in tags
                          if "data-diagram-arrow-target" in a]
                self.assertCountEqual(arrows, set(target for _, target in expected))
                self.assertNotIn("<script>", fragment)
                self.assertIn("@container ascii-card-rows", fragment)
                body = "\n".join(aa.figure_markdown(spec).splitlines()[1:-1])
                self.assertEqual(aa.figure_fence_html(body), fragment)
        fragment = aa.figure_html(load_example("parallel-lanes.toon"))
        self.assertEqual(fragment.count('stroke-dasharray="5 4"'), 3)

    def test_direction_heads_do_not_duplicate_fanin_or_accept_markup(self):
        spec = aa.make_figure(
            "diagram", title="Merge", layout="cards", connections="lines",
            nodes=[{"id": n, "label": n} for n in ("a", "b", "c<&>")],
            edges=[{"source": n, "target": "c<&>", "style": "dashed",
                    "tone": "warning"} for n in ("a", "b")],
            rows=[["a", "b"], ["c<&>"]],
        )
        fragment = aa.figure_html(spec)
        tags = start_tags(fragment)
        heads = [a for tag, a in tags if tag == "polyline" and "data-diagram-arrow-target" in a]
        self.assertEqual(len(heads), 1)
        self.assertEqual(heads[0]["data-diagram-arrow-target"], "c<&>")
        self.assertEqual(heads[0]["points"], "493,26 500,33 507,26")
        self.assertEqual(heads[0]["style"], "stroke:#b87c2d")
        self.assertNotIn("stroke-dasharray", heads[0])
        self.assertEqual(fragment.count('data-diagram-line-source='), 2)
        self.assertEqual(fragment.count('data-diagram-edge-source='), 2)

    def test_mixed_fanout_uses_neutral_rail_and_individual_branch_styles(self):
        spec = load_example("minimal-diagnostics.toon")["figures"]["currency"]
        before = copy.deepcopy(spec)
        fragment = aa.figure_html(spec)
        tags = start_tags(fragment)
        shared = [a for tag, a in tags if "data-diagram-shared-line" in a]
        self.assertEqual(len(shared), 1)
        self.assertEqual(shared[0]["style"], "stroke:var(--ui-muted,currentColor)")
        branches = {a["data-diagram-line-target"]: a for tag, a in tags
                    if "data-diagram-line-target" in a}
        self.assertEqual(set(branches), {"a", "b", "c"})
        for target in ("a", "c"):
            self.assertEqual(branches[target]["style"], "stroke:#318ca8")
            self.assertNotIn("stroke-dasharray", branches[target])
        self.assertEqual(branches["b"]["style"], "stroke:var(--ui-muted,currentColor)")
        self.assertEqual(branches["b"]["stroke-dasharray"], "5 4")
        self.assertCountEqual(
            [(a["data-diagram-edge-source"], a["data-diagram-edge-target"])
             for _, a in tags if "data-diagram-edge-source" in a],
            [("central", target) for target in ("a", "b", "c")],
        )
        self.assertEqual(spec, before)
        self.assertEqual(aa.parse_figure_json(json.dumps(spec)), spec)
        self.assertEqual(aa.figure_fence_html("\n".join(aa.figure_markdown(spec).splitlines()[1:-1])),
                         fragment)

    def test_mixed_fanin_still_uses_named_local_arrows(self):
        spec = aa.make_figure(
            "diagram", title="Merge", layout="cards", connections="lines",
            nodes=[{"id": n, "label": n} for n in "abc"],
            edges=[{"source": "a", "target": "c", "tone": "info"},
                   {"source": "b", "target": "c", "style": "dashed"}],
            rows=[["a", "b"], ["c"]],
        )
        fragment = aa.figure_html(spec)
        self.assertNotIn("data-diagram-shared-line", fragment)
        self.assertNotIn("data-diagram-line-source", fragment)
        self.assertEqual(fragment.count("data-diagram-edge-source="), 2)

    def test_line_fallback_for_crossing_ambiguous_or_nonadjacent_edges(self):
        for edges in (
            [{"source": "a", "target": "d"}, {"source": "b", "target": "c"}],
            [{"source": "a", "target": "e"}],
            [{"source": "a", "target": "c"}, {"source": "b", "target": "c", "label": "other"}],
            [],
        ):
            spec = aa.make_figure(
                "diagram", title="Fallback", layout="cards", connections="lines",
                nodes=[{"id": i, "label": i} for i in "abcde"],
                rows=[["a", "b"], ["c", "d"], ["e"]], edges=edges,
            )
            fragment = aa.figure_html(spec)
            self.assertNotIn("data-diagram-line-source", fragment)
            self.assertNotIn("data-diagram-arrow-target", fragment)
            self.assertEqual(fragment.count("data-diagram-edge-source"), len(edges))

    def test_unambiguous_labelled_fanout_keeps_routes_and_exact_relations(self):
        edges = [{"source": "a", "target": "b", "label": "保存済み", "tone": "success"},
                 {"source": "a", "target": "c", "label": "<未保存>", "style": "dashed"}]
        spec = aa.make_figure("diagram", title="Cache", layout="cards", connections="lines",
                              nodes=[{"id": n, "label": n} for n in "abc"],
                              rows=[["a"], ["b", "c"]], edges=edges)
        before = copy.deepcopy(spec)
        fragment = aa.figure_html(spec)
        tags = start_tags(fragment)
        pairs = [(a["data-diagram-line-source"], a["data-diagram-line-target"])
                 for _, a in tags if "data-diagram-line-source" in a]
        self.assertCountEqual(pairs, [("a", "b"), ("a", "c")])
        self.assertEqual(fragment.count('data-diagram-route-label=""'), 2)
        self.assertIn("&lt;未保存&gt;", fragment)
        self.assertNotIn("<未保存>", fragment)
        self.assertIn("a · 保存済み", fragment)
        self.assertIn("a · &lt;未保存&gt;", fragment)
        self.assertEqual(spec, before)
        body = "\n".join(aa.figure_markdown(spec).splitlines()[1:-1])
        self.assertEqual(aa.figure_fence_html(body), fragment)

    def test_line_modes_strict_and_compact_icons_are_escaped(self):
        spec = load_example("compact-roles.toon")
        spec["data"]["nodes"][0]["icon"] = "<&>"
        spec["data"]["caption"] = "<script> caption"
        fragment = aa.figure_html(spec)
        self.assertIn('data-diagram-icon-marker=""', fragment)
        self.assertEqual(fragment.count("data-diagram-icon-marker"), 6)
        self.assertIn("&lt;&amp;&gt;", fragment)
        self.assertIn("&lt;script&gt; caption", fragment)
        self.assertNotIn("<script>", fragment)
        self.assertNotIn("data-diagram-line-source", fragment)
        for field, value in (("connections", []), ("appearance", "url(evil)"),
                             ("caption", 1)):
            changed = copy.deepcopy(spec)
            changed["data"][field] = value
            with self.assertRaises(ValueError):
                aa.validate_figure(changed)
        for field, value in (("style", "url(evil)"), ("tone", "red")):
            changed = copy.deepcopy(spec)
            changed["data"]["edges"][0][field] = value
            with self.assertRaises(ValueError):
                aa.validate_figure(changed)

    def test_existing_cli_and_invalid_input(self):
        source = (ROOT / "tests" / "fixtures" / "grouped-diagram.toon").read_bytes()
        for output in ("html", "markdown", "json"):
            result = subprocess.run([sys.executable, "-S", str(ROOT / "ascii_artist.py"),
                                     "figure", "-", "--input-format", "toon", "--to", output],
                                    input=source, capture_output=True, timeout=20)
            self.assertEqual(result.returncode, 0, result.stderr)
            if output == "html":
                self.assertIn(b"ascii-artist-card-diagram", result.stdout)
            elif output == "markdown":
                self.assertIn(b"ascii-figure", result.stdout)
            else:
                self.assertEqual(aa.parse_figure_json(result.stdout), aa.parse_figure(source, input_format="toon"))
        result = subprocess.run([sys.executable, "-S", str(ROOT / "ascii_artist.py"),
                                 "figure", "-"], input=b'{"kind":"diagram"}',
                                capture_output=True, timeout=20)
        self.assertEqual(result.returncode, 2)
        self.assertFalse(result.stdout)

    def test_columns_empty_box_and_horizontal_lines(self):
        spec = aa.validate_figure(load_example("comparison-columns.toon"))
        fragment = aa.figure_html(spec)
        # The column headings appear once, not once per row group.
        self.assertEqual(fragment.count("data-diagram-columns="), 1)
        self.assertEqual(fragment.count(">Node<"), 1)
        self.assertEqual(fragment.count(">Browser<"), 1)
        # The empty cell is a real dashed box, not a note.
        self.assertEqual(fragment.count("data-diagram-empty="), 1)
        self.assertIn("(empty)", fragment)
        # Cross-cell edges draw one long horizontal line each; the
        # within-cell edge (story -> button) keeps its local arrow.
        self.assertEqual(fragment.count("data-diagram-hline-source="), 2)
        self.assertIn('data-diagram-hline-source="removed-test" '
                      'data-diagram-hline-target="removed-button"', fragment)
        self.assertNotIn('data-diagram-hline-source="official-story"', fragment)
        text = aa.figure_text(spec)
        self.assertIn("Node | Browser", text)
        self.assertIn("(empty)", text)

    def test_columns_and_empty_validation(self):
        base = {"title": "T", "layout": "cards", "rows": [["a"]],
                "nodes": [{"id": "a", "label": "A"}], "edges": []}
        for change in ({"columns": []}, {"columns": ["x"] * 9},
                       {"columns": [""]}, {"columns": "Node"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                aa.make_figure("diagram", **{**base, **change})
        with self.assertRaises(ValueError):
            aa.make_figure("diagram", **{**base, "nodes": [
                {"id": "a", "label": "", "empty": True, "rows": [["a"]]}]})
        with self.assertRaises(ValueError):
            aa.make_figure("diagram", **{**base, "nodes": [
                {"id": "a", "label": "A", "empty": "yes"}]})
        # Without columns or empty, an unlabelled node is still rejected.
        with self.assertRaises(ValueError):
            aa.make_figure("diagram", **{**base, "nodes": [{"id": "a", "label": ""}]})


if __name__ == "__main__":
    unittest.main()
