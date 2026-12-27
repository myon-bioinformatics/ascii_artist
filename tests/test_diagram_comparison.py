"""Compare cached card figures without a second renderer or cache implementation."""
import copy, json, tempfile, unittest
from pathlib import Path

import ascii_artist as aa
from ascii_artist_cli_test_support import run_cli

ROOT = Path(__file__).resolve().parents[1]


def snapshots():
    def make(test_id, label, tone="neutral"):
        return aa.make_figure(
            "diagram", title="CI（架空例）", layout="cards",
            nodes=[{"id": "setup", "label": "環境準備"},
                   {"id": test_id, "label": label, "tone": tone},
                   {"id": "evidence", "label": "証跡収集"}],
            edges=[{"source": "setup", "target": test_id},
                   {"source": test_id, "target": "evidence"}],
            rows=[["setup"], [test_id], ["evidence"]],
        )
    return make("full", "全件テスト"), make("affected", "影響範囲テスト")


class DiagramComparisonTests(unittest.TestCase):
    def test_snapshot_diff_and_composition(self):
        before, after = snapshots()
        original = copy.deepcopy((before, after))
        changes = aa.diagram_diff(before, after)
        self.assertEqual(changes["nodes"], {
            "added": ["affected"], "removed": ["full"],
            "changed": [], "unchanged": ["evidence", "setup"],
        })
        self.assertEqual(len(changes["edges"]["added"]), 2)
        self.assertEqual(len(changes["edges"]["removed"]), 2)
        self.assertFalse(changes["layout_changed"])          # one node replaced another: nothing both hold has moved
        result = aa.compare_diagram_figures(before, after,
                                            before_label="前回のCI", after_label="今回のCI")
        self.assertEqual(result["changes"], changes)
        self.assertEqual((before, after), original)
        figure = result["figure"]
        self.assertEqual(aa.validate_figure(figure), figure)
        self.assertEqual(figure["data"]["rows"], [["before", "after"]])
        expected = []
        for side, source in (("before", before), ("after", after)):
            mapping = result["node_ids"][side]
            self.assertEqual(set(mapping), {n["id"] for n in source["data"]["nodes"]})
            expected.extend((mapping[e["source"]], mapping[e["target"]], e["label"])
                            for e in source["data"]["edges"])
        self.assertCountEqual(expected, [(e["source"], e["target"], e["label"])
                                         for e in figure["data"]["edges"]])
        nodes = {n["id"]: n for n in figure["data"]["nodes"]}
        self.assertEqual(nodes[result["node_ids"]["before"]["full"]]["tone"], "danger")
        self.assertEqual(nodes[result["node_ids"]["after"]["affected"]]["tone"], "success")
        self.assertEqual(nodes[result["node_ids"]["after"]["setup"]]["tone"], "neutral")
        markdown = aa.figure_markdown(figure)
        body = "\n".join(markdown.splitlines()[1:-1])
        self.assertEqual(aa.parse_figure_json(body), figure)
        self.assertEqual(aa.figure_fence_html(body), aa.figure_html(figure))
        self.assertIn("前回のCI", aa.figure_html(figure))
        self.assertIn("今回のCI", aa.figure_html(figure))

    def test_identity_not_label_and_parallel_relations(self):
        def make():
            return aa.make_figure(
                "diagram", title="same", layout="cards",
                nodes=[{"id": "a", "label": "同名"}, {"id": "b", "label": "同名"},
                       {"id": "c", "label": "同名"}],
                edges=[{"source": "a", "target": "c", "label": "first"},
                       {"source": "a", "target": "c", "label": "second"},
                       {"source": "b", "target": "c", "label": "first"}],
                rows=[["a", "b"], ["c"]],
            )
        before, after = make(), make()
        after["data"]["nodes"][1]["label"] = "<script>"
        after["data"]["edges"][0]["style"] = "dashed"
        after["data"]["edges"][1]["label"] = "third"
        after["data"]["rows"][0].reverse()
        after["data"]["nodes"].reverse()
        after["data"]["edges"].reverse()
        result = aa.compare_diagram_figures(before, after)
        diff = result["changes"]
        self.assertEqual(diff["nodes"]["changed"], ["b"])
        self.assertEqual(diff["nodes"]["unchanged"], ["a", "c"])
        self.assertEqual(diff["edges"]["added"], [{"source": "a", "target": "c", "label": "third"}])
        self.assertEqual(diff["edges"]["removed"], [{"source": "a", "target": "c", "label": "second"}])
        self.assertEqual(diff["edges"]["changed"], [{"source": "a", "target": "c", "label": "first"}])
        self.assertTrue(diff["layout_changed"])
        self.assertNotIn("<script>", aa.figure_html(result["figure"]))
        self.assertIn("&lt;script&gt;", aa.figure_html(result["figure"]))

    def test_no_change_reordering_and_default_edge_attributes(self):
        before, _ = snapshots()
        after = copy.deepcopy(before)
        after["data"]["nodes"].reverse()
        after["data"]["edges"].reverse()
        after["data"]["edges"][0].update(style="solid", tone="neutral")
        changes = aa.diagram_diff(before, after)
        for kind in ("nodes", "edges"):
            for state in ("added", "removed", "changed"):
                self.assertFalse(changes[kind][state])
        self.assertFalse(changes["layout_changed"])

    def test_placement_is_about_shared_nodes_and_the_defaults_are_japanese(self):
        def make(ids, edges, rows=None):
            return aa.make_figure("diagram", title="t", layout="cards", nodes=[{"id": i, "label": i} for i in ids],
                                  edges=[{"source": s, "target": t} for s, t in edges], **({"rows": rows} if rows else {}))
        # automatic rows: a node added between two others pushes the last one down a row
        grown = aa.compare_diagram_figures(make("ac", ["ac"]), make("abc", ["ab", "bc"]))
        self.assertFalse(grown["changes"]["layout_changed"])
        data = grown["figure"]["data"]
        self.assertEqual(data["title"], "図の比較")
        self.assertEqual([n["label"] for n in data["nodes"] if n["id"] in ("before", "after")], ["変更前", "変更後"])
        self.assertEqual(data["caption"], "追加／削除／変更／変更なし：ノード 1/0/0/2、エッジ 2/1/0/0。+ 追加、− 削除、~ 変更。2つの図の見比べのみ。")
        # shared nodes that swap places, or move to another row, are a placement change
        for rows in ([["c", "a"]], [["a"], ["c"]]):
            moved = aa.compare_diagram_figures(make("ac", [], [["a", "c"]]), make("abc", [], rows + [["b"]]))
            self.assertTrue(moved["changes"]["layout_changed"])
            self.assertIn("、配置の変更あり。", moved["figure"]["data"]["caption"])
        # a group that loses a member which is gone, and keeps the rest in order, has not moved
        group = lambda inner: {"id": "g", "label": "g", "rows": [inner]}   # noqa: E731
        def grouped(inner):
            return aa.make_figure("diagram", title="t", layout="cards", edges=[], rows=[["g"]],
                                  nodes=[group(inner)] + [{"id": i, "label": i} for i in inner])
        self.assertFalse(aa.diagram_diff(grouped(["a", "b", "c"]), grouped(["a", "c"]))["layout_changed"])
        self.assertTrue(aa.diagram_diff(grouped(["a", "b", "c"]), grouped(["c", "a"]))["layout_changed"])

    def test_limits_and_invalid_snapshots(self):
        before, after = snapshots()
        for invalid in (aa.figure_template("checklist"), aa.figure_template("diagram"),
                        {"schema": "wrong", "kind": "diagram", "data": {}}):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                aa.diagram_diff(before, invalid)
        after["data"]["edges"][0]["target"] = "unknown"
        with self.assertRaises(ValueError):
            aa.compare_diagram_figures(before, after)
        big = aa.make_figure("diagram", title="big", layout="cards",
                             nodes=[{"id": str(i), "label": str(i)} for i in range(32)],
                             edges=[])
        self.assertEqual(len(aa.diagram_diff(big, big)["nodes"]["unchanged"]), 32)
        with self.assertRaises(ValueError):
            aa.compare_diagram_figures(big, big)

    def test_cli_bounded_inputs_and_existing_fence(self):
        before, after = snapshots()
        with tempfile.TemporaryDirectory() as tmp:
            old, new = Path(tmp) / "old.json", Path(tmp) / "new.json"
            old.write_text(json.dumps(before, ensure_ascii=False), encoding="utf-8")
            new.write_text(json.dumps(after, ensure_ascii=False), encoding="utf-8")
            def cli(*args, stdin=None):
                return run_cli(ROOT / "ascii_artist.py", "figure-diff", *args,
                               python_options=("-S",), stdin=stdin, cwd=ROOT, timeout=20)
            result = cli(str(old), str(new), "--to", "diff")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.json(), aa.diagram_diff(before, after))
            result = cli(str(old), "-", "--to", "markdown",
                         stdin=json.dumps(after, ensure_ascii=False))
            self.assertEqual(result.returncode, 0, result.stderr)
            body = "\n".join(result.stdout.splitlines()[1:-1])
            self.assertEqual(aa.parse_figure_json(body),
                             aa.compare_diagram_figures(before, after)["figure"])
            result = cli("-", "-", stdin="")
            self.assertEqual(result.returncode, 2)
            self.assertFalse(result.stdout)
            new.write_bytes(b" " * (256 * 1024 + 1))
            result = cli(str(old), str(new))
            self.assertEqual(result.returncode, 2)
            self.assertFalse(result.stdout)


if __name__ == "__main__":
    unittest.main()
