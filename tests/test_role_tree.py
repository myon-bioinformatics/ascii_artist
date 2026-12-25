"""tree figure: nested nodes with tag pills and CSS branch lines, all shown and static."""
import copy, re, unittest
from pathlib import Path

import ascii_artist as aa

ROOT = Path(__file__).resolve().parents[1]
FENCE = "\x60" * 3
MOTION = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.IGNORECASE)


def fixture_spec():
    return aa.parse_figure((ROOT / "tests" / "fixtures" / "model-roles-tree.toon").read_bytes(), input_format="toon")


def tree(nodes, **data):
    return {"schema": aa.FIGURE_SCHEMA, "kind": "tree", "data": {"title": "木", "nodes": nodes, **data}}


def chain(depth):
    node = {"label": f"d{depth}"}
    for level in range(depth - 1, 0, -1):
        node = {"label": f"d{level}", "children": [node]}
    return [node]


class TreeTests(unittest.TestCase):
    def test_fixture_renders_nested_tree(self):
        fragment = aa.figure_html(fixture_spec())
        self.assertTrue(fragment.startswith('<figure class="aa-tree"><style>'))
        self.assertIn('<ul role="list" aria-label="役割の木（投稿の主張）">', fragment)
        self.assertEqual(fragment.count('<li>'), 6)
        for interactive in ('role="tree"', 'role="treeitem"', 'aria-expanded=', 'tabindex='):
            self.assertNotIn(interactive, fragment)
        self.assertEqual(fragment.count('<ul role="list">'), 1)
        self.assertIn('<li><span class="aa-tree-row">'
                      '<span class="aa-tree-tag" style="--aa-c:#c44747">Sonnet</span> '
                      '<span class="aa-tree-label">メインのセッション</span> '
                      '<small class="aa-tree-note">コードを書く</small></span><ul role="list">', fragment)
        self.assertEqual(fragment.count('style="--aa-c:#318ca8">Haiku</span>'), 3)
        self.assertIn('<li><span class="aa-tree-row"><span class="aa-tree-tag" '
                      'style="--aa-c:#27865e">JEV</span> <span class="aa-tree-label">分岐の振り分け</span></span></li>',
                      fragment)
        self.assertTrue(fragment.endswith('</ul><p>投稿の主張をそのまま木にしたもので、ドキュメントでの確認は別。</p></figure>'))
        self.assertEqual(fragment.count("<style>"), 1)
        self.assertIsNone(MOTION.search(fragment))

    def test_round_trip_template_and_idempotence(self):
        spec = fixture_spec()
        page = aa.figure_html(spec)
        body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
        self.assertEqual(aa.parse_figure_json(body), spec)
        self.assertEqual(aa.figure_fence_html(body), page)
        self.assertEqual(aa.validate_figure(copy.deepcopy(spec)), spec)
        template = aa.figure_html(aa.figure_template("tree"))
        self.assertIn('<span class="aa-tree-label">Root</span></span><ul role="list"><li>', template)
        self.assertIsNone(MOTION.search(template))

    def test_file_tree_icons_defaults_and_limits(self):
        nodes = [{"tag": "dir", "icon": "📁", "label": "docs", "tone": "", "note": "", "children": [
            {"tag": "file", "label": "tree.md", "children": []}, {"label": "plain", "children": ""}]}]
        data = aa.validate_figure(tree(nodes))["data"]
        self.assertEqual(data["nodes"], [{"label": "docs", "tag": "dir", "icon": "📁", "children": [
            {"label": "tree.md", "tag": "file"}, {"label": "plain"}]}])
        fragment = aa.figure_html(tree(nodes))
        self.assertIn('<span class="aa-tree-icon" aria-hidden="true">📁</span> '
                      '<span class="aa-tree-tag" style="--aa-c:#617083">dir</span>', fragment)
        self.assertIn('<li><span class="aa-tree-row"><span class="aa-tree-label">plain</span>', fragment)
        self.assertNotIn("<p>", fragment)
        self.assertEqual(aa.figure_html(tree(chain(6))).count('<ul role="list">'), 5)
        wide = [{"label": "r", "children": [{"label": str(i)} for i in range(127)]}]
        self.assertEqual(aa.figure_html(tree(wide)).count('<li>'), 128)

    def test_text_is_escaped(self):
        bad = "<img src=x onerror=alert(1)>"
        fragment = aa.figure_html(tree([{"label": bad, "tag": bad, "note": bad, "icon": "<b"}], title=bad, caption=bad))
        self.assertNotIn("<img", fragment)
        self.assertNotIn("<b<", fragment)
        self.assertIn('aria-label="&lt;img src=x onerror=alert(1)&gt;"', fragment)

    def test_invalid_trees_are_rejected(self):
        wide = [{"label": "r", "children": [{"label": str(i)} for i in range(128)]}]
        cases = {
            "depth 7": tree(chain(7)),
            "129 nodes": tree(wide),
            "no nodes": tree([]),
            "children object": tree([{"label": "a", "children": {"label": "b"}}]),
            "children text": tree([{"label": "a", "children": "b"}]),
            "node text": tree(["a"]),
            "missing label": tree([{"tag": "a"}]),
            "empty label": tree([{"label": " "}]),
            "unknown node field": tree([{"label": "a", "href": "https://example.com"}]),
            "tone without tag": tree([{"label": "a", "tone": "info"}]),
            "bad tone": tree([{"label": "a", "tag": "t", "tone": "pink"}]),
            "three-char icon": tree([{"label": "a", "icon": "abc"}]),
            "top field": tree([{"label": "a"}], collapsed=True),
        }
        for name, spec in cases.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(spec)


if __name__ == "__main__":
    unittest.main()
