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
