"""Canonical rich-flow Markdown bridge; no renderer dependency or storage policy."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from ascii_artist import (flow_markdown, flow_fence_html, flow_fragment_css,
                          flow_html, flow_mermaid, flow_document, patch_flow,
                          validate_flow, FLOW_MAX_INPUT)


SPEC = {"title": "責務の分離", "sources": [{"title": "🌊 QueRyu", "note": "取得・保管"}],
        "steps": [{"title": "♻️ CCCC", "note": "バイト変換・検証"},
                  {"title": "🗜️ TalkCompress", "note": "圧縮方法の判断"}],
        "connector": "both", "align": "start"}


class RichFlowTests(unittest.TestCase):
    def test_markdown_roundtrip_and_render(self):
        before = copy.deepcopy(SPEC)
        markdown = flow_markdown(SPEC)
        lines = markdown.splitlines()
        self.assertEqual(lines[0], "\x60\x60\x60ascii-flow")
        self.assertEqual(lines[-1], "\x60\x60\x60")
        body = "\n".join(lines[1:-1])
        self.assertEqual(json.loads(body), validate_flow(SPEC))
        fragment = flow_fence_html(body)
        self.assertEqual(fragment, flow_html(SPEC))
        self.assertIn('data-flow-connector="both"', fragment)
        self.assertIn('data-flow-align="start"', fragment)
        self.assertIn(">↓↑<", fragment)
        self.assertIn("S0 <--> T0", flow_mermaid(SPEC))
        self.assertIn("T0 <--> T1", flow_mermaid(SPEC))
        self.assertEqual(SPEC, before)

    def test_scope_and_full_page_use_same_card_styles(self):
        for theme in ("modern", "github-like"):
            css = flow_fragment_css(theme=theme)
            self.assertNotIn(":root", css)
            self.assertNotIn("body{", css)
            self.assertNotIn(".ui-page{", css)
            self.assertIn('.ui-flow[data-flow-connector="both"]', css)
            self.assertIn('content:"↓↑"', css)
            self.assertIn('.ui-flow[data-flow-align="start"]', css)
            self.assertIn("@media(max-width:520px)", css)
            self.assertIn(">↓↑<", flow_document(SPEC, theme=theme))
        with self.assertRaises(ValueError):
            flow_fragment_css(theme="unknown")

    def test_hostile_text_is_escaped_and_unicode_separators_survive(self):
        spec = copy.deepcopy(SPEC)
        spec["steps"][0]["note"] = "<script>alert(1)</script> & \u0085 \u2028 \u2029"
        body = "\n".join(flow_markdown(spec).splitlines()[1:-1])
        self.assertEqual(json.loads(body), validate_flow(spec))
        html = flow_fence_html(body)
        self.assertNotIn("<script>", html)
        self.assertIn("&lt;script&gt;", html)
        for bad in ("{", "[]", " " * (FLOW_MAX_INPUT + 1), "\ud800"):
            with self.subTest(length=len(bad)), self.assertRaises(ValueError):
                flow_fence_html(bad)
        for key, value in (("align", "left"), ("connector", "anything"), ("align", [])):
            invalid = {**SPEC, key: value}
            with self.assertRaises(ValueError):
                flow_markdown(invalid)

    def test_atomic_layout_patch(self):
        changed = patch_flow(SPEC, [{"path": "/connector", "value": "down"},
                                    {"path": "/align", "value": "center"}])
        self.assertNotIn("data-flow-connector", flow_html(changed))
        self.assertNotIn("data-flow-align", flow_html(changed))
        with self.assertRaises(ValueError):
            patch_flow(SPEC, [{"path": "/align", "value": "start"},
                              {"path": "/connector", "value": "<script>"}])
        self.assertEqual(SPEC["connector"], "both")

    def test_cli_accepts_temporary_file_as_stdin(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryFile(mode="w+b") as stream:
            stream.write(json.dumps(SPEC, ensure_ascii=False).encode())
            stream.seek(0)
            result = subprocess.run([sys.executable, "-I", "-S", str(root / "ascii_artist.py"),
                                     "flow-cards", "--format", "markdown"],
                                    stdin=stream, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.decode(), flow_markdown(SPEC))


if __name__ == "__main__":
    unittest.main()
