"""chat-scene figure: a still cast row and bubbles; the stage is a static CSS state."""
import copy, re, unittest
from pathlib import Path

import ascii_artist as aa

ROOT = Path(__file__).resolve().parents[1]
FENCE = "\x60" * 3
MOTION = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.IGNORECASE)
CAST = [{"id": "a", "name": "エー", "icon": "🙂"}, {"id": "b", "name": "ビー"}]


def fixture_spec():
    return aa.parse_figure((ROOT / "tests" / "fixtures" / "chat-scene-dim-others.toon").read_bytes(), input_format="toon")


def scene(**data):
    base = {"title": "場面", "cast": CAST, "messages": [{"who": "a", "text": "やあ"}]}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "chat-scene", "data": base}


class ChatSceneTests(unittest.TestCase):
    def test_fixture_dims_the_others_and_places_bubbles(self):
        fragment = aa.figure_html(fixture_spec())
        self.assertTrue(fragment.startswith('<figure class="aa-chat" data-chat-stage="dim_others"><style>'))
        self.assertIn('<li data-chat-cast="mina" aria-current="true"><span aria-hidden="true">🧑‍🚀</span> ミナ</li>',
                      fragment)
        self.assertIn('<li data-chat-cast="taro" class="aa-chat-other">', fragment)
        self.assertIn('<li data-chat-cast="hana" class="aa-chat-other">', fragment)
        self.assertIn('<li class="aa-chat-msg aa-chat-left" data-chat-who="mina"><b class="aa-chat-name">'
                      '<span aria-hidden="true">🧑‍🚀</span> ミナ</b>次の確認は、ファイルがあるかどうかだけで進めます。</li>',
                      fragment)
        self.assertIn('<li class="aa-chat-msg aa-chat-right" data-chat-who="you">了解。足りないときだけ呼んでください。</li>',
                      fragment)
        self.assertIn('[data-chat-stage="dim_others"] .aa-chat-other{opacity:.5}', fragment)
        self.assertIn('[data-chat-stage="darken_others"] .aa-chat-other{filter:brightness(.5)}', fragment)
        self.assertIn('[data-chat-stage="gray_others"] .aa-chat-other{filter:grayscale(1)}', fragment)
        self.assertEqual(fragment.count("<style>"), 1)
        self.assertTrue(fragment.endswith("</li></ol></figure>"))
        self.assertIsNone(MOTION.search(fragment))

    def test_round_trip_template_and_idempotence(self):
        spec = fixture_spec()
        page = aa.figure_html(spec)
        body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
        self.assertEqual(aa.parse_figure_json(body), spec)
        self.assertEqual(aa.figure_fence_html(body), page)
        self.assertEqual(aa.validate_figure(copy.deepcopy(spec)), spec)
        template = aa.figure_html(aa.figure_template("chat-scene"))
        self.assertIn('data-chat-stage="none"', template)
        self.assertIsNone(MOTION.search(template))

    def test_default_stage_sides_and_caption(self):
        fragment = aa.figure_html(scene(stage="", speaker="", caption="注", messages=[
            {"who": "b", "text": "左", "side": ""}, {"who": "you", "text": "右"},
            {"who": "a", "text": "右へ", "side": "right"}, {"who": "you", "text": "左へ", "side": "left"}]))
        self.assertIn('data-chat-stage="none"', fragment)
        self.assertNotIn('class="aa-chat-other"', fragment)
        self.assertNotIn("aria-current", fragment)
        self.assertIn('<li data-chat-cast="b">ビー</li>', fragment)
        self.assertIn('<li class="aa-chat-msg aa-chat-left" data-chat-who="b"><b class="aa-chat-name">ビー</b>左</li>',
                      fragment)
        self.assertIn('<li class="aa-chat-msg aa-chat-right" data-chat-who="you">右</li>', fragment)
        self.assertIn('<li class="aa-chat-msg aa-chat-right" data-chat-who="a">', fragment)
        self.assertIn('<li class="aa-chat-msg aa-chat-left" data-chat-who="you">左へ</li>', fragment)
        self.assertTrue(fragment.endswith("</ol><p>注</p></figure>"))
        for stage in ("darken_others", "gray_others"):
            with self.subTest(stage=stage):
                staged = aa.figure_html(scene(stage=stage, speaker="b"))
                self.assertIn(f'data-chat-stage="{stage}"', staged)
                self.assertIn('<li data-chat-cast="a" class="aa-chat-other">', staged)

    def test_text_is_escaped(self):
        bad = "<img src=x onerror=alert(1)>"
        fragment = aa.figure_html(scene(title=bad, caption=bad, cast=[{"id": "a", "name": bad, "icon": "<b>"}],
                                        messages=[{"who": "a", "text": bad}]))
        self.assertNotIn("<img", fragment)
        self.assertNotIn("<b>", fragment)
        self.assertEqual(fragment.count("&lt;img src=x onerror=alert(1)&gt;"), 5)

    def test_invalid_scenes_are_rejected(self):
        cases = {
            "no cast": {"cast": []},
            "nine cast": {"cast": [{"id": str(i), "name": "n"} for i in range(9)]},
            "duplicate cast": {"cast": [CAST[0], CAST[0]]},
            "cast named you": {"cast": [{"id": "you", "name": "Y"}]},
            "cast field": {"cast": [dict(CAST[0], color="red")]},
            "long icon": {"cast": [dict(CAST[0], icon="x" * 17)]},
            "no messages": {"messages": []},
            "33 messages": {"messages": [{"who": "a", "text": "x"}] * 33},
            "unknown who": {"messages": [{"who": "z", "text": "x"}]},
            "list who": {"messages": [{"who": ["a"], "text": "x"}]},
            "empty text": {"messages": [{"who": "a", "text": " "}]},
            "bad side": {"messages": [{"who": "a", "text": "x", "side": "up"}]},
            "bad stage": {"stage": "blur_others", "speaker": "a"},
            "stage without speaker": {"stage": "dim_others"},
            "speaker not in cast": {"stage": "dim_others", "speaker": "you"},
            "list speaker": {"stage": "dim_others", "speaker": ["a"]},
            "speaker without stage": {"speaker": "a"},
            "top field": {"transition": "fade"},
        }
        for name, data in cases.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(scene(**data))


if __name__ == "__main__":
    unittest.main()
