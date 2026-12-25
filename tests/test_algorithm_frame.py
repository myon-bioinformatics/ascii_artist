"""algorithm figure: numbered pseudocode lines with indent, input/output and statically marked lines."""
import copy, re, unittest
from pathlib import Path

import ascii_artist as aa

ROOT = Path(__file__).resolve().parents[1]
FENCE = "\x60" * 3
MOTION = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.IGNORECASE)


def fixture_spec():
    return aa.parse_figure((ROOT / "tests" / "fixtures" / "propose-probe-compose-algorithm.toon").read_bytes(), input_format="toon")


def algo(lines=None, **data):
    base = {"title": "手順", "lines": lines if lines is not None else [{"text": "一行目"}]}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "algorithm", "data": base}


class AlgorithmTests(unittest.TestCase):
    def test_fixture_renders_numbered_lines(self):
        fragment = aa.figure_html(fixture_spec())
        self.assertTrue(fragment.startswith('<figure class="aa-algo"><style>' + aa._ALGO_CSS + '</style>'))
        self.assertIn('<figcaption>Propose–Probe–Compose（投稿の図の再構成）</figcaption><div class="aa-algo-box">'
                      '<p class="aa-algo-io"><b>入力:</b>現在のハーネス H、タスク T</p>'
                      '<p class="aa-algo-io"><b>出力:</b>改良したハーネス H\'</p>'
                      '<ol class="aa-algo-lines" role="list"><li style="--i:0"><span>H の編集案を出す（Propose）</span></li>',
                      fragment.replace("&#x27;", "'"))
        self.assertEqual(fragment.count("<li "), 6)
        self.assertIn('<li style="--i:0" data-algo-hot><span><mark>各案で T を実行して比べる（Probe）</mark></span></li>'
                      '<li style="--i:1"><span>実行の差を証拠にする</span></li>', fragment)
        self.assertEqual(fragment.count(" data-algo-hot>"), 1)
        self.assertTrue(fragment.endswith('</ol></div><p>投稿の図を言い換えた説明用の擬似コードで、論文の手順そのものではない。</p></figure>'))
        self.assertEqual(fragment.count("<style>"), 1)
        self.assertIsNone(MOTION.search(fragment))

    def test_round_trip_template_and_idempotence(self):
        spec = fixture_spec()
        page = aa.figure_html(spec)
        body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
        self.assertEqual(aa.parse_figure_json(body), spec)
        self.assertEqual(aa.figure_fence_html(body), page)
        self.assertEqual(aa.validate_figure(copy.deepcopy(spec)), spec)
        template = aa.figure_html(aa.figure_template("algorithm"))
        self.assertTrue(template.endswith('<div class="aa-algo-box"><ol class="aa-algo-lines" role="list">'
                                          '<li style="--i:0"><span>Step</span></li></ol></div></figure>'))

    def test_defaults_and_empty_cells(self):
        data = aa.validate_figure(algo([{"indent": "", "text": "a", "mark": ""}], input="", output=""))["data"]
        self.assertEqual(data, {"title": "手順", "lines": [{"indent": 0, "text": "a", "mark": ""}]})
        fragment = aa.figure_html(algo([{"text": "a", "indent": 4, "mark": "hot"}]))
        self.assertIn('<li style="--i:4" data-algo-hot>', fragment)
        self.assertNotIn("aa-algo-io\"", fragment)
        self.assertNotIn("<p>", fragment)

    def test_limits(self):
        lines = [{"text": "x" * 240, "indent": index % 5} for index in range(40)]
        fragment = aa.figure_html(algo(lines))
        self.assertEqual(fragment.count("<li "), 40)
        self.assertEqual({int(n) for n in re.findall(r'--i:(\d)"', fragment)}, {0, 1, 2, 3, 4})

    def test_text_is_escaped(self):
        bad = "<img src=x onerror=alert(1)>"
        fragment = aa.figure_html(algo([{"text": bad, "mark": "hot"}], title=bad, input=bad, output=bad, caption=bad))
        self.assertNotIn("<img", fragment)
        self.assertIn("<mark>&lt;img src=x onerror=alert(1)&gt;</mark>", fragment)

    def test_invalid_algorithms_are_rejected(self):
        cases = {
            "no lines": {"lines": []},
            "41 lines": {"lines": [{"text": "a"}] * 41},
            "lines text": {"lines": "a"},
            "line text": {"lines": ["a"]},
            "indent 5": {"lines": [{"text": "a", "indent": 5}]},
            "indent -1": {"lines": [{"text": "a", "indent": -1}]},
            "indent text": {"lines": [{"text": "a", "indent": "1"}]},
            "indent bool": {"lines": [{"text": "a", "indent": True}]},
            "indent float": {"lines": [{"text": "a", "indent": 1.0}]},
            "bad mark": {"lines": [{"text": "a", "mark": "cold"}]},
            "mark upper": {"lines": [{"text": "a", "mark": "HOT"}]},
            "mark bool": {"lines": [{"text": "a", "mark": True}]},
            "empty text": {"lines": [{"text": " "}]},
            "missing text": {"lines": [{"indent": 1}]},
            "newline text": {"lines": [{"text": "a\nb"}]},
            "text 241": {"lines": [{"text": "x" * 241}]},
            "line extra": {"lines": [{"text": "a", "number": 3}]},
            "input newline": {"input": "a\nb"},
            "input number": {"input": 1},
            "top field": {"animate": True},
        }
        for name, data in cases.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(algo(**data))

    def test_algorithm_is_not_a_frame_or_compare_body(self):
        for body_kinds in (aa._FRAME_BODIES, aa._COMPARE_BODIES, aa._TERM_BODIES):
            self.assertNotIn("algorithm", body_kinds)


if __name__ == "__main__":
    unittest.main()
