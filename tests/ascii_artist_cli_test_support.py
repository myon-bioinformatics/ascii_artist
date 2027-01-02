"""Repository-relative helpers shared by the tests: the CLI loaders, the figure specs the pin tests walk, the still-figure MOTION check, fence round trips, start tags, digests and WCAG contrast."""
import copy
import hashlib
import re
from html.parser import HTMLParser

from scripts.ascii_artist_support import ROOT, cli_args


# A still figure carries no motion: no keyframes, animation, transition, script or GIF.
MOTION = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.IGNORECASE)


def load_vendored(name, relpath):
    """Resolve repository-relative test fixtures with the canonical loader."""
    return cli_args.load_vendored(name, ROOT / relpath)


run_cli = cli_args.run_cli


def main_result(capsys, argv):
    """ascii_artist.main(argv) in-process: (exit code, stdout, stderr); an argparse exit counts as its code."""
    import ascii_artist as aa

    try:
        rc = aa.main(argv)
    except SystemExit as exc:
        rc = exc.code
    return (rc, *capsys.readouterr())


def start_tags(source):
    """Every start tag of an HTML fragment as (name, attrs dict), in document order."""
    found = []
    parser = HTMLParser()
    parser.handle_starttag = lambda tag, attrs: found.append((tag, dict(attrs)))
    parser.feed(source)
    return found


def digest(call):
    """sha256 of call()'s text, or "ValueError" when it raises one."""
    try:
        out = call()
    except ValueError:
        return "ValueError"
    return hashlib.sha256(out.encode("utf-8")).hexdigest()


def strip(**data):
    """A two-node strip-layout diagram figure; keyword arguments override its data."""
    import ascii_artist as aa

    base = {"title": "流れ", "layout": "strip",
            "nodes": [{"id": "a", "label": "A"}, {"id": "b", "label": "B"}],
            "rows": [["a"], ["b"]], "edges": [{"source": "a", "target": "b"}]}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "diagram", "data": base}


def figure_specs():
    """Every kind's template and every figure fixture, keyed template:<kind> / fixture:<file>."""
    import ascii_artist as aa

    found = {"template:" + kind: aa.figure_template(kind) for kind in aa.FIGURE_KINDS}
    for path in sorted((ROOT / "tests" / "fixtures").glob("*.toon")):
        try:
            found["fixture:" + path.name] = aa.parse_figure(path.read_bytes(), input_format="toon")
        except ValueError:
            continue                                   # pins, axis, flow and other non-figure fixtures
    return found


FIGURE_PINS = ROOT / "tests" / "fixtures" / "figure-digests.toon"
_PIN_SCHEMA = "ascii-artist-figure-digests/1"
_PIN_FIELDS = {"id", "html", "text", "ansi", "semantic"}


def _pin_maps(doc):
    if (type(doc) is not dict or set(doc) != {"schema", "rows"} or doc["schema"] != _PIN_SCHEMA
            or type(doc["rows"]) is not list or not doc["rows"]):
        raise ValueError("invalid figure pins")
    maps = {"html": {}, "text": {}, "semantic": {}}
    prev = ""
    for r in doc["rows"]:
        if type(r) is not dict or set(r) != _PIN_FIELDS:
            raise ValueError("invalid pin row")
        key = r["id"]
        if type(key) is not str or key <= prev or not key.startswith(("template:", "fixture:")) or not key.split(":", 1)[1]:
            raise ValueError("invalid or duplicate pin identity")
        prev = key
        for lane in _PIN_FIELDS - {"id"}:
            v = r[lane]
            if v is not None and (type(v) is not str or
                    not (re.fullmatch(r"[0-9a-f]{64}", v) or lane in ("text", "ansi") and v == "ValueError")):
                raise ValueError("invalid digest")
        if (r["text"] is None) != (r["ansi"] is None) or all(r[k] is None for k in _PIN_FIELDS - {"id"}):
            raise ValueError("incomplete pin")
        for lane in maps:
            if r[lane] is not None:
                maps[lane][key] = {k: r[k] for k in ("text", "ansi")} if lane == "text" else r[lane]
    return maps


def figure_pin_maps(path=FIGURE_PINS):
    import ascii_artist as aa
    return _pin_maps(aa._strict_json(path.read_bytes(), name="figure pins", input_format="toon"))


def figure_pins(lane, path=FIGURE_PINS):
    return figure_pin_maps(path)[lane]


def write_figure_pins(lane, pins, path=FIGURE_PINS):
    """Regenerate only the selected lane."""
    import ascii_artist as aa
    if lane not in ("html", "text", "semantic"):
        raise ValueError("unknown figure pin lane")
    maps = figure_pin_maps(path if path.is_file() else FIGURE_PINS)
    maps[lane] = pins
    keys = sorted(set().union(*(set(part) for part in maps.values())))
    rows = [{"id": key, "html": maps["html"].get(key),
             "text": maps["text"].get(key, {}).get("text"), "ansi": maps["text"].get(key, {}).get("ansi"),
             "semantic": maps["semantic"].get(key)} for key in keys]
    document = {"schema": _PIN_SCHEMA, "rows": rows}
    encoded = aa._toon_codec().dumps(document).rstrip("\n") + "\n"
    if _pin_maps(aa._strict_json(encoded, name="figure pins", input_format="toon")) != maps:
        raise ValueError("figure pins changed during TOON serialization")
    path.write_text(encoded, encoding="utf-8")
    return path


def assert_figure_round_trip(spec):
    """A figure's Markdown fence body parses back to it and renders its HTML; validating it again changes nothing."""
    import ascii_artist as aa

    body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + "\x60" * 3, 1)[0]
    assert aa.parse_figure_json(body) == spec
    assert aa.figure_fence_html(body) == aa.figure_html(spec)
    assert aa.validate_figure(copy.deepcopy(spec)) == spec


def contrast(fg, bg):
    """WCAG contrast ratio of two #rgb / #rrggbb colours."""
    def lum(hex_colour):
        value = hex_colour.lstrip("#")
        value = "".join(c * 2 for c in value) if len(value) == 3 else value
        rgb = [int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        rgb = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
        return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
    high, low = sorted((lum(fg), lum(bg)), reverse=True)
    return (high + 0.05) / (low + 0.05)
