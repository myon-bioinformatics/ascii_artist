"""prompt figure: numbered paste-ready instructions as literal text, no copy button and no script."""
import copy, re, unittest
from pathlib import Path

import ascii_artist as aa

ROOT = Path(__file__).resolve().parents[1]
FENCE = "\x60" * 3
MOTION = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.IGNORECASE)


def fixture_spec():
    return aa.parse_figure((ROOT / "tests" / "fixtures" / "advisor-setup-prompt.toon").read_bytes(), input_format="toon")


def prompt(**data):
    base = {"title": "指示", "steps": ["一つ目"]}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "prompt", "data": base}


class PromptTests(unittest.TestCase):
    def test_fixture_renders_selectable_block(self):
        fragment = aa.figure_html(fixture_spec())
        self.assertIn('</style><figcaption>Claude Code に貼る指示（対象: Claude Code）</figcaption>'
                      '<div class="aa-prompt-body"><ol><li>メインを Sonnet、助言役を Opus にする。</li>', fragment)
        self.assertEqual(fragment.count("<li>"), 4)
        self.assertIn('</ol><p class="aa-prompt-guard">実行前にかならず差分を見せる</p></div>'
                      '<p>例示の指示で、この図は実行も検証もしない。</p></figure>', fragment)
        self.assertIn("user-select:all", fragment)
        for absent in ("<button", "onclick", "clipboard"):
            self.assertNotIn(absent, fragment)
        self.assertIsNone(MOTION.search(fragment))

    def test_round_trip_template_and_idempotence(self):
        spec = fixture_spec()
        page = aa.figure_html(spec)
        body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
        self.assertEqual(aa.parse_figure_json(body), spec)
        self.assertEqual(aa.figure_fence_html(body), page)
        self.assertEqual(aa.validate_figure(copy.deepcopy(spec)), spec)
        template = aa.figure_html(aa.figure_template("prompt"))
        self.assertTrue(template.endswith('<figcaption>Untitled prompt</figcaption>'
                                          '<div class="aa-prompt-body"><ol><li>Step</li></ol></div></figure>'))

    def test_defaults_and_limits(self):
        data = aa.validate_figure(prompt(target="", guard=""))["data"]
        self.assertEqual(data, {"title": "指示", "steps": ["一つ目"]})
        fragment = aa.figure_html(prompt(steps=["あ" * 400] * 12, guard="い" * 400))
        self.assertEqual(fragment.count("<li>"), 12)
        self.assertIn('<p class="aa-prompt-guard">' + "い" * 400 + "</p>", fragment)

    def test_prompt_text_is_shown_literally(self):
        bad = "<img src=x onerror=alert(1)>"
        fragment = aa.figure_html(prompt(title=bad, target=bad, steps=[bad, "go と言うまで & 編集しない"],
                                         guard=bad, caption=bad))
        self.assertNotIn("<img", fragment)
        self.assertIn("<li>&lt;img src=x onerror=alert(1)&gt;</li><li>go と言うまで &amp; 編集しない</li>", fragment)

    def test_invalid_prompts_are_rejected(self):
        cases = {
            "no steps": {"steps": []},
            "13 steps": {"steps": ["a"] * 13},
            "steps text": {"steps": "a"},
            "step 401": {"steps": ["a" * 401]},
            "empty step": {"steps": [" "]},
            "step object": {"steps": [{"text": "a"}]},
            "newline step": {"steps": ["a\nb"]},
            "guard 401": {"guard": "a" * 401},
            "target 121": {"target": "a" * 121},
            "copy button": {"copy": True},
        }
        for name, data in cases.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(prompt(**data))


if __name__ == "__main__":
    unittest.main()
