"""Pinned figure_text bytes (plain and color=True): every figure fixture and every kind's template.

The terminal work (colour levels, more kinds) must not move what figure_text and the CLI's --to text|ansi write today.
A kind without a text twin is pinned as "ValueError", so gaining one shows up here on purpose. Regenerate with
python tests/test_figure_text_pins.py and review the diff."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import ascii_artist as aa  # noqa: E402

PINS = ROOT / "tests" / "fixtures" / "figure-text-sha256.json"


def digest(spec, color):
    try:
        out = aa.figure_text(spec, color=color)
    except ValueError:
        return "ValueError"
    return hashlib.sha256(out.encode("utf-8")).hexdigest()


def current_pins():
    specs = {}
    for path in sorted((ROOT / "tests" / "fixtures").glob("*.toon")):
        try:
            specs["fixture:" + path.name] = aa.parse_figure(path.read_bytes(), input_format="toon")
        except ValueError:
            continue                                   # pins, axis, flow and other non-figure fixtures
    for kind in aa.FIGURE_KINDS:
        specs["template:" + kind] = aa.figure_template(kind)
    return {key: {"text": digest(spec, False), "ansi": digest(spec, True)} for key, spec in specs.items()}


def test_figure_text_matches_the_pins():
    assert current_pins() == json.loads(PINS.read_text(encoding="utf-8"))


def test_the_pins_cover_every_kind_and_some_real_output():
    pinned = json.loads(PINS.read_text(encoding="utf-8"))
    assert {key.split(":", 1)[1] for key in pinned if key.startswith("template:")} == set(aa.FIGURE_KINDS)
    assert sum(entry["ansi"] != "ValueError" for entry in pinned.values()) >= 10


if __name__ == "__main__":
    PINS.write_text(json.dumps(current_pins(), indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("wrote", PINS.relative_to(ROOT))
