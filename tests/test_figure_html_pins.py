"""Pinned figure_html bytes: every figure fixture and every kind's template keeps its SHA-256.

Later work (terminal targets, semantic variants) must not move the default HTML. When a change is meant to move
it, or a figure fixture or kind is added, regenerate the pins on purpose with
python tests/test_figure_html_pins.py and review the diff."""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import ascii_artist as aa  # noqa: E402
from ascii_artist_cli_test_support import figure_specs, FIGURE_PINS, figure_pins, write_figure_pins  # noqa: E402

PINS = FIGURE_PINS


def current_pins():
    return {key: hashlib.sha256(aa.figure_html(spec).encode("utf-8")).hexdigest() for key, spec in figure_specs().items()}


def test_default_figure_html_matches_the_pins():
    pinned = figure_pins("html")
    assert current_pins() == pinned


def test_the_pins_cover_every_kind_and_the_figure_fixtures():
    pinned = figure_pins("html")
    assert {key.split(":", 1)[1] for key in pinned if key.startswith("template:")} == set(aa.FIGURE_KINDS)
    assert sum(key.startswith("fixture:") for key in pinned) >= 30


def test_native_pin_validation_and_lane_regeneration(tmp_path):
    import copy
    import pytest
    from ascii_artist_cli_test_support import figure_pin_maps

    original = figure_pin_maps()
    path = tmp_path / "pins.toon"
    for lane in ("html", "text", "semantic"):
        assert write_figure_pins(lane, original[lane], path).read_bytes() == PINS.read_bytes()
    changed = dict(original["html"])
    changed[next(iter(changed))] = "0" * 64
    write_figure_pins("html", changed, path)
    assert figure_pin_maps(path) == {**original, "html": changed}
    write_figure_pins("html", original["html"], path)
    assert path.read_bytes() == PINS.read_bytes()
    codec = aa._toon_codec()
    base = codec.loads(PINS.read_text(encoding="utf-8"))
    for edit in (lambda d: d.update(schema="wrong/1"),
                 lambda d: d["rows"].append(copy.deepcopy(d["rows"][0])),
                 lambda d: d["rows"].reverse(),
                 lambda d: d["rows"][0].update(html="ValueError"),
                 lambda d: d["rows"][0].update(text=None),
                 lambda d: d["rows"][0].pop("semantic")):
        bad = copy.deepcopy(base)
        edit(bad)
        path.write_text(codec.dumps(bad), encoding="utf-8")
        with pytest.raises(ValueError):
            figure_pin_maps(path)


if __name__ == "__main__":
    write_figure_pins("html", current_pins())
    print("wrote", PINS.relative_to(ROOT))
