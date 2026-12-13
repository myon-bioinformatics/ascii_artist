"""parse_figure: JSON or TOON input, and every docs TOON example read through the vendored toon_format."""
import hashlib
import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import ascii_artist as aa  # noqa: E402

FENCE = re.compile(r"^~~~toon[^\n]*\n(.*?)^~~~", re.S | re.M)
TREE = "tree:\n  title: Plan\n  nodes[1]:\n    - label: Root\n"


def docs_toon_examples():
    return [(path.name, body) for path in sorted((ROOT / "docs").glob("*.md"))
            for body in FENCE.findall(path.read_text(encoding="utf-8"))]


def test_every_docs_toon_example_parses_and_renders():
    examples = docs_toon_examples()
    assert len(examples) >= 20
    for name, body in examples:
        spec = aa.parse_figure(body, input_format="toon")
        assert spec["kind"] == body.split(":", 1)[0].strip(), name
        assert aa.figure_html(spec).startswith("<"), name


def test_fence_form_envelope_form_and_bytes_agree():
    expected = aa.make_figure("tree", title="Plan", nodes=[{"label": "Root"}])
    envelope = 'schema: ascii-artist-figure/1\nkind: tree\ndata:\n  title: Plan\n  nodes[1]:\n    - label: Root\n'
    assert aa.parse_figure(TREE, input_format="toon") == expected
    assert aa.parse_figure(TREE.encode("utf-8"), input_format="toon") == expected
    assert aa.parse_figure(envelope, input_format="toon") == expected


def test_json_input_is_parse_figure_json():
    source = json.dumps(aa.figure_template("prompt"))
    assert aa.parse_figure(source) == aa.parse_figure(source, input_format="json") == aa.parse_figure_json(source)
    with pytest.raises(ValueError, match="toon applies to TOON input only"):
        aa.parse_figure(source, toon=object())


def test_a_caller_supplied_codec_is_used():
    seen = []

    class Codec:
        @staticmethod
        def loads(text, *, strict):
            seen.append((text, strict))
            return {"prompt": {"title": "T", "steps": ["S"]}}

    assert aa.parse_figure("anything", input_format="toon", toon=Codec)["kind"] == "prompt"
    assert seen == [("anything", True)]


@pytest.mark.parametrize("source, kwargs, message", [
    (TREE, {"input_format": "yaml"}, "invalid figure input format"),
    (None, {"input_format": "toon"}, "must be UTF-8 TOON"),
    ("x" * (256 * 1024 + 1), {"input_format": "toon"}, "exceeds 256KiB"),
    (b"\xff: 1", {"input_format": "toon"}, "UTF-8"),
    ("tree:\n  title: A\n  title: B\n", {"input_format": "toon"}, "uplicate"),
    ("flow: 1\naxis: 2\n", {"input_format": "toon"}, "unexpected or missing figure fields"),
    ("nope:\n  title: A\n", {"input_format": "toon"}, "unexpected or missing figure fields"),
])
def test_bad_toon_input(source, kwargs, message):
    with pytest.raises(ValueError, match=message):
        aa.parse_figure(source, **kwargs)


def test_missing_or_broken_provider(monkeypatch, tmp_path):
    monkeypatch.delitem(sys.modules, aa._TOON_MODULE, raising=False)
    monkeypatch.setattr(aa, "_TOON_PROVIDER", str(tmp_path / "missing" / "__init__.py"))
    with pytest.raises(RuntimeError, match="vendor/toon_format"):
        aa.parse_figure(TREE, input_format="toon")
    broken = tmp_path / "broken" / "__init__.py"
    broken.parent.mkdir()
    broken.write_text("raise ImportError('broken codec')\n", encoding="utf-8")
    monkeypatch.setattr(aa, "_TOON_PROVIDER", str(broken))
    with pytest.raises(ImportError, match="broken codec"):
        aa.parse_figure(TREE, input_format="toon")
    assert aa._TOON_MODULE not in sys.modules


def test_the_codec_loads_privately_from_the_locked_vendor_copy():
    aa.parse_figure(TREE, input_format="toon")
    module = sys.modules[aa._TOON_MODULE]
    assert Path(module.__file__).resolve() == ROOT / "vendor" / "toon_format" / "__init__.py"
    lock = json.loads((ROOT / "vendor.lock.json").read_text(encoding="utf-8"))
    entries = [e for e in lock["files"] if e["destination"].startswith("vendor/toon_format/")]
    assert {e["repository"] for e in entries} == {"toon-format/toon-python"}
    assert sorted(p.name for p in (ROOT / "vendor" / "toon_format").iterdir() if p.is_file()) == sorted(
        e["destination"].rsplit("/", 1)[1] for e in entries)
    for entry in entries:
        assert hashlib.sha256((ROOT / entry["destination"]).read_bytes()).hexdigest() == entry["sha256"]
