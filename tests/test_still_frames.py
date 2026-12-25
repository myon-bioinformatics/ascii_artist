"""frames figure: numbered static panels of existing figures, never an animation."""
import copy, json, re, unittest
from pathlib import Path

import ascii_artist as aa

ROOT = Path(__file__).resolve().parents[1]
FENCE = "\x60" * 3
MOTION = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.IGNORECASE)
STRIP = {"layout": "strip", "nodes": [{"id": "n", "label": "N"}], "rows": [["n"]]}
CHECKS = {"sections": [{"heading": "見出し", "items": [{"label": "項目", "state": "done"}]}]}
GRID = {"matrix": [[0, 1]], "items": [{"value": 0, "char": " ", "color": "#eeeeee"},
                                      {"value": 1, "char": "#", "color": "#27865e"}]}


def fixture_spec():
    return aa.parse_figure((ROOT / "tests" / "fixtures" / "context-compaction-frames.toon").read_bytes(), input_format="toon")


def frames(**data):
    base = {"title": "コマ", "frames": [{"label": "一", "diagram": STRIP}, {"label": "二", "checklist": CHECKS}]}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "frames", "data": base}


class FramesTests(unittest.TestCase):
    def test_observation_panels(self):
        from scripts.observation_panels import observation_frames

        rows = [("A", "Alpha", ["first"]), ("B", "Beta", ["second"])]
        for kind in ("terminal", "checklist"):
            record = observation_frames("Steps", rows, body=kind, guide=True, durations_ms=[1, 2**53-2])
            spec = aa.make_figure("frames", **record["frames"])
            for output in (aa.figure_html(spec), aa.figure_text(spec)):
                self.assertLess(output.index("first"), output.index("second"))
        for bad in (True, 0, -1, 2**53-1, 2**53, 1.5):
            with self.assertRaises(ValueError):
                observation_frames("Steps", rows, durations_ms=[1, bad])
        with self.assertRaises(ValueError):
            observation_frames("Steps", rows, guide=True, tabs=True)

    def test_fixture_renders_numbered_static_panels(self):
        spec = fixture_spec()
        fragment = aa.figure_html(spec)
        self.assertTrue(fragment.startswith('<figure class="aa-frames"><style>'))
        self.assertEqual(fragment.count('<li class="aa-frames-item"><figure><figcaption>'), 4)
        for mark, label in zip("①②③④", ("開始", "増加", "圧縮", "再開")):
            self.assertIn("<figcaption>" + mark + " " + label + "</figcaption>", fragment)
        self.assertEqual(fragment.count('<div class="aa-strip-box">'), 4)
        self.assertEqual(fragment.count('role="meter"'), 3)
        self.assertEqual(fragment.count("<style>"), 1)
        self.assertIn(".aa-strip-box{", fragment)
        self.assertIn('content:"▸"/""', fragment)
        self.assertIn('<p class="aa-frames-note">長い会話で積み上がる</p>', fragment)
        self.assertTrue(fragment.endswith("</ol><p>使用量が増え、圧縮で下がる（説明用の値で、計測値ではない）。</p></figure>"))
        self.assertIsNone(MOTION.search(fragment))
        self.assertEqual(spec["data"]["frames"][0]["diagram"]["title"], "開始")

    def test_round_trip_template_and_idempotence(self):
        spec = fixture_spec()
        page = aa.figure_html(spec)
        body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
        self.assertEqual(aa.parse_figure_json(body), spec)
        self.assertEqual(aa.figure_fence_html(body), page)
        self.assertEqual(aa.validate_figure(copy.deepcopy(spec)), spec)
        template = aa.figure_html(aa.figure_template("frames"))
        self.assertIn("<figcaption>① Before</figcaption>", template)
        self.assertNotIn("aa-strip-box", template)
        self.assertIsNone(MOTION.search(template))

    def test_other_figure_bodies_unnumbered_and_titles(self):
        fragment = aa.figure_html(frames(numbered=False, caption="", frames=[
            {"label": "表", "note": "", "grid": dict(GRID, title="格子")},
            {"label": "一覧", "checklist": CHECKS},
            {"label": "層", "diagram": {"nodes": [{"id": "a", "label": "A"}], "edges": []}}]))
        self.assertIn("<figcaption>表</figcaption>", fragment)
        self.assertIn("<figcaption>格子</figcaption>", fragment)
        self.assertIn('<figure class="ascii-artist-diagram"', fragment)
        self.assertNotIn('<p class="aa-frames-note">', fragment)
        self.assertNotIn(".aa-strip-box{", fragment)
        self.assertTrue(fragment.endswith("</li></ol></figure>"))
        self.assertIsNone(MOTION.search(fragment))
        toon_blank = aa.validate_figure(frames(numbered=""))
        self.assertIs(toon_blank["data"]["numbered"], True)

    def test_strip_extras_bring_their_css_once(self):
        chip = {"layout": "strip", "nodes": [{"id": "p", "label": "P", "shape": "chip", "active": True}],
                "rows": [["p"]]}
        gauge = {"layout": "strip", "nodes": [{"id": "g", "label": "G", "shape": "meter", "value": 64,
                                                "threshold": 75, "display": "0.64 split"}], "rows": [["g"]]}
        fragment = aa.figure_html(frames(frames=[{"label": "一", "diagram": chip},
                                                 {"label": "二", "diagram": gauge}]))
        self.assertEqual(fragment.count(aa._STRIP_EXTRA_CSS), 1)
        self.assertEqual(fragment.count(aa._STRIP_CSS), 1)
        self.assertEqual(fragment.count("<style>"), 1)
        self.assertNotIn(aa._STRIP_EXTRA_CSS, aa.figure_html(fixture_spec()))
        self.assertIsNone(MOTION.search(fragment))

    def test_labels_are_escaped(self):
        bad = "<img src=x onerror=alert(1)>"
        fragment = aa.figure_html(frames(title=bad, caption=bad, frames=[
            {"label": bad, "note": bad, "diagram": STRIP}, {"label": "二", "checklist": CHECKS}]))
        self.assertNotIn("<img", fragment)
        self.assertEqual(fragment.count("&lt;img src=x onerror=alert(1)&gt;"), 5)

    def test_timed_frames_preserve_authored_duration_in_every_projection(self):
        original = frames(frames=[
            {"label": "一", "duration_ms": 17, "diagram": STRIP},
            {"label": "二", "duration_ms": 125, "checklist": CHECKS},
        ])
        before = copy.deepcopy(original)
        spec = aa.validate_figure(original)
        self.assertEqual(original, before)
        self.assertEqual([f["duration_ms"] for f in spec["data"]["frames"]], [17, 125])
        self.assertEqual(aa.parse_figure_json(json.dumps(spec, ensure_ascii=False)), spec)
        page = aa.figure_html(spec)
        self.assertIn("<figcaption>① 一 (17 ms)</figcaption>", page)
        self.assertIn("<figcaption>② 二 (125 ms)</figcaption>", page)
        self.assertIsNone(MOTION.search(page))
        for target in ("text", "ansi"):
            output = aa.figure_render(spec, target, width=40)
            self.assertLess(output.index("17 ms"), output.index("125 ms"))
            self.assertEqual(output.count("17 ms"), 1)
            self.assertEqual(output.count("125 ms"), 1)
        self.assertNotIn(" ms", aa.figure_text(frames()))
        self.assertNotIn(" ms", aa.figure_html(frames()))

    def test_timed_frames_reject_missing_or_invalid_duration(self):
        one = {"label": "一", "diagram": STRIP}
        two = {"label": "二", "checklist": CHECKS}
        for bad in (None, "", True, 1.0, 0, -1, 2**53):
            with self.subTest(duration_ms=bad), self.assertRaises(ValueError):
                aa.validate_figure(frames(frames=[dict(one, duration_ms=bad), dict(two, duration_ms=1)]))
        for rows in ([dict(one, duration_ms=1), two],
                     [dict(one, duration_ms=2**53 - 1), dict(two, duration_ms=1)]):
            with self.assertRaises(ValueError):
                aa.validate_figure(frames(frames=rows))

    def test_invalid_frames_are_rejected(self):
        one = {"label": "一", "diagram": STRIP}
        cases = {
            "one frame": {"frames": [one]},
            "nine frames": {"frames": [one] * 9},
            "not a list": {"frames": "x"},
            "empty label": {"frames": [dict(one, label=" "), one]},
            "no body": {"frames": [{"label": "一"}, one]},
            "two bodies": {"frames": [dict(one, checklist=CHECKS), one]},
            "panel body": {"frames": [{"label": "一", "panel": {}}, one]},
            "body type": {"frames": [{"label": "一", "diagram": []}, one]},
            "bad body": {"frames": [{"label": "一", "diagram": {"layout": "strip", "nodes": [], "rows": []}}, one]},
            "unknown field": {"frames": [dict(one, motion="loop"), one]},
            "numbered type": {"numbered": "yes"},
            "top field": {"transition": "fade"},
        }
        for name, data in cases.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(frames(**data))


def manual():
    return frames(guide=True, frames=[
        {"label": label, "terminal": {"command": screen}, "note": note, "reply": reply}
        for label, screen, note, reply in [
            ("選択", "document.md", "原稿を選択", "日本語も可"),
            ("実行", "convert", "変換を開始", "元の原稿は保持"),
            ("完了", "saved", "結果を確認", "保存済み <OK>"),
        ]
    ])


class GuideTests(unittest.TestCase):
    def test_guide(self):
        spec = manual()
        page = aa.figure_html(spec)
        self.assertEqual(page.count('name="step"'), 3)
        self.assertEqual(page.count(" checked>"), 1)
        self.assertIn("&lt;OK&gt;", page)
        self.assertIsNone(MOTION.search(page))
        for target in ("text", "ansi"):
            output = aa.figure_render(spec, target, width=40)
            self.assertLess(output.index("日本語も可"), output.index("変換を開始"))
            self.assertLess(output.index("元の原稿は保持"), output.index("保存済み"))
        for options in ({"guide": 1}, {"guide": True, "tabs": True}):
            with self.assertRaises(ValueError):
                aa.validate_figure(frames(**options))

if __name__ == "__main__":
    unittest.main()
