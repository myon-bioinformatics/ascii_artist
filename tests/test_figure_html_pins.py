"""Pinned figure_html bytes: every figure fixture and every kind's template keeps its SHA-256.

Later work (terminal targets, semantic variants) must not move the default HTML. When a change is meant to move
it, or a figure fixture or kind is added, regenerate the pins on purpose with
python tests/test_figure_html_pins.py and review the diff."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import ascii_artist as aa  # noqa: E402

PINS = ROOT / "tests" / "fixtures" / "figure-html-sha256.json"


def current_pins():
    pins = {}
    for path in sorted((ROOT / "tests" / "fixtures").glob("*.toon")):
        try:
            spec = aa.parse_figure(path.read_bytes(), input_format="toon")
        except ValueError:
            continue                                   # axis, flow and other non-figure fixtures
        pins["fixture:" + path.name] = hashlib.sha256(aa.figure_html(spec).encode("utf-8")).hexdigest()
    for kind in aa.FIGURE_KINDS:
        pins["template:" + kind] = hashlib.sha256(aa.figure_html(aa.figure_template(kind)).encode("utf-8")).hexdigest()
    return pins


def test_default_figure_html_matches_the_pins():
    pinned = json.loads(PINS.read_text(encoding="utf-8"))
    assert current_pins() == pinned


def test_the_pins_cover_every_kind_and_the_figure_fixtures():
    pinned = json.loads(PINS.read_text(encoding="utf-8"))
    assert {key.split(":", 1)[1] for key in pinned if key.startswith("template:")} == set(aa.FIGURE_KINDS)
    assert sum(key.startswith("fixture:") for key in pinned) >= 30


if __name__ == "__main__":
    PINS.write_text(json.dumps(current_pins(), indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("wrote", PINS.relative_to(ROOT))
