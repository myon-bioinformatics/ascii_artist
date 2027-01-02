"""chat-scene figure: a still cast row and bubbles; the stage is a static CSS state."""
import re
import pytest
import unittest
from pathlib import Path

import ascii_artist as aa
from ascii_artist_cli_test_support import MOTION, assert_figure_round_trip

ROOT = Path(__file__).resolve().parents[1]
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
        assert_figure_round_trip(spec)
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


SGR = re.compile(r"\x1b\[[0-9;]*m")
TEXT_CAST = [{"id": "a", "name": "Ann", "icon": "🙂"}, {"id": "b", "name": "Bob"}]


def test_template_without_a_stage():
    spec = aa.figure_template("chat-scene")
    assert aa.figure_text(spec) == "Untitled scene\nA\nA: Hello\n        Hi"
    assert aa.figure_text(spec, color=True) == aa.figure_text(spec)


@pytest.mark.parametrize("stage", ("dim_others", "darken_others", "gray_others"))
def test_a_stage_marks_the_speaker_and_dims_the_others(stage):
    spec = aa.make_figure("chat-scene", title="T", stage=stage, speaker="a", cast=TEXT_CAST, caption="cap", messages=[
        {"who": "b", "text": "hi"}, {"who": "a", "text": "yo", "side": "right"}, {"who": "you", "text": "me", "side": "left"}])
    assert aa.figure_text(spec) == "T\n▶ 🙂 Ann · Bob\nBob: hi\n        🙂 Ann: yo\nme\ncap"
    out = aa.figure_text(spec, color=True)
    assert out.splitlines()[1] == "▶ 🙂 Ann · \x1b[2mBob\x1b[22m"
    assert SGR.sub("", out) == aa.figure_text(spec)
    attrs = aa.figure_render(spec, "ansi", color="auto", env={"NO_COLOR": "1"}, stream=type("T", (), {"isatty": lambda self: True})())
    assert "\x1b[2mBob\x1b[22m" in attrs                         # faint is an attribute, kept at the attrs level


if __name__ == "__main__":
    unittest.main()
