"""JSON handoff preview reuses strict parsing and the existing tree layout."""
import json
import tempfile
import unittest
from pathlib import Path

import ascii_artist as aa
from ascii_artist_cli_test_support import run_cli


ROOT = Path(__file__).resolve().parents[1]


class JSONTreeTests(unittest.TestCase):
    def test_exact_punctuation_and_layout(self):
        source = '{"title":"処理状況","counts":[24,21,3],"verified":true}'
        expected = "\n".join([
            "JSON {...} (object: 3)",
            '├─→ "title": "処理状況",',
            '├─→ "counts": [...], (array: 3)',
            "│  ├─→ [0]: 24,",
            "│  ├─→ [1]: 21,",
            "│  └─→ [2]: 3",
            '└─→ "verified": true',
        ])
        self.assertEqual(aa.json_tree(source), expected)
        self.assertEqual(aa.json_tree(source.encode()), expected)
        ascii_view = aa.json_tree(source, charset="ascii")
        self.assertIn('+-> "title": "処理状況",', ascii_view)
        self.assertIn("|  \\-> [2]: 3", ascii_view)

    def test_types_and_order(self):
        source = '[24,"24",true,false,null,{},[],1.0,{"z":1,"a":2}]'
        tree = aa.json_tree(source)
        self.assertIn("[0]: 24,", tree)
        self.assertIn('[1]: "24",', tree)
        self.assertIn("[2]: true,", tree)
        self.assertIn("[3]: false,", tree)
        self.assertIn("[4]: null,", tree)
        self.assertIn("[5]: {}, (object: 0)", tree)
        self.assertIn("[6]: [], (array: 0)", tree)
        self.assertIn("[7]: 1.0,", tree)
        self.assertLess(tree.index('"z": 1'), tree.index('"a": 2'))
        for source in ("null", "false", "0", '"text"', "{}", "[]"):
            self.assertTrue(aa.json_tree(source).startswith("JSON "))

    def test_reuses_existing_receiver_validator_without_normalizing_preview(self):
        spec = {"schema": aa.FIGURE_SCHEMA, "kind": "flow", "data": {
            "title": "Draft", "sources": [{"title": "A"}], "steps": [{"title": "B"}]}}
        source = json.dumps(spec)
        result = aa.json_tree(source, validator=aa.validate_figure)
        self.assertEqual(result, aa.json_tree(source))
        self.assertNotIn('"sources_label"', result)
        invalid = json.dumps({**spec, "kind": "not-a-figure"})
        self.assertIn("not-a-figure", aa.json_tree(invalid))
        with self.assertRaises(ValueError):
            aa.json_tree(invalid, validator=aa.validate_figure)

    def test_control_text_cannot_inject_tree_rows(self):
        text = json.dumps({"x\u2028y": "\r\n\u001b\u202e\u0085 <script> , { }"}, ensure_ascii=False)
        preview = aa.json_tree(text)
        self.assertEqual(len(preview.splitlines()), 2)
        for ch in ("\u2028", "\u202e", "\u0085", "\x1b", "\r"):
            self.assertNotIn(ch, preview)
        self.assertIn("\\u2028", preview)
        self.assertIn("\\u202e", preview)
        self.assertIn("<script>", preview)  # text only, not HTML

    def test_rejects_bad_input_and_limits(self):
        for source in ('{"a":1,"a":2}', '{"a":{"b":1,"b":2}}', 'NaN', '1e999',
                       'Infinity', '"\\ud800"', b"\xff", b"\xef\xbb\xbf{}",
                       " " * (256 * 1024 + 1), "[" * 49 + "0" + "]" * 49,
                       json.dumps([0]*4096), '{"a":1,}'):
            with self.subTest(source=repr(source)[:80]), self.assertRaises(ValueError):
                aa.json_tree(source)
        with self.assertRaisesRegex(ValueError, "line 2, column"):
            aa.json_tree('{\n"a": 1 "b": 2}')

    def test_shared_xprobe_boundaries(self):
        # The fleet CI already stages xprobe for its JUnit importer. No second
        # downloader, vendored copy, or runtime dependency is needed.
        try:
            import xprobe
        except ModuleNotFoundError as exc:
            if exc.name != "xprobe":
                raise
            self.skipTest("xprobe is not on this local test import path")
        cases = []
        for row in xprobe.boundary_cases("text"):
            encoded = json.dumps(row["value"], ensure_ascii=False)
            cases.append({"name": "json-string-" + row["name"], "value": encoded,
                          "expected": "JSON " + encoded})
        for row in xprobe.boundary_cases("number"):
            encoded = json.dumps(row["value"], ensure_ascii=False)
            cases.append({"name": "json-number-" + row["name"], "value": encoded,
                          "expected": "JSON " + encoded})
        cases += [
            {"name": "duplicate", "value": '{"x":1,"x":2}', "raises": ValueError},
            {"name": "trailing-comma", "value": "[1,]", "raises": ValueError},
            {"name": "overflow", "value": "1e999", "raises": ValueError},
        ]
        receipt = xprobe.run_cases(aa.json_tree, cases)
        self.assertEqual(len(receipt["results"]), len(cases))
        self.assertTrue(receipt["passed"], receipt)

    def test_cli_file_stdin_and_figure_gate(self):
        source = json.dumps(aa.figure_template("flow"), ensure_ascii=False).encode("utf-8")
        expected = aa.json_tree(source, validator=aa.validate_figure) + "\n"
        script = ROOT / "ascii_artist.py"
        options = ("-I", "-S")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cached 日本語.json"
            path.write_bytes(source)
            for args, data in ((("--figure",), source),
                               ((str(path), "--figure"), None)):
                result = run_cli(script, "json-tree", *args, python_options=options,
                                 stdin=data, cwd=ROOT, timeout=20)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, expected)
                self.assertFalse(result.timed_out)
            self.assertEqual(path.read_bytes(), source)
            bad = run_cli(script, "json-tree", "--figure", python_options=options,
                          stdin=b'{"valid_json":true}', cwd=ROOT, timeout=20)
            self.assertEqual(bad.returncode, 2)
            self.assertEqual(bad.stdout, "")
            malformed = run_cli(script, "json-tree", python_options=options,
                                stdin=b'{\n"a":1 "b":2}', cwd=ROOT, timeout=20)
            self.assertEqual(malformed.returncode, 2)
            self.assertEqual(malformed.stdout, "")
            self.assertIn("line 2, column", malformed.stderr)

if __name__ == "__main__":
    unittest.main()
