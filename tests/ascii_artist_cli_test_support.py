"""Repository-relative helpers shared by the tests: the CLI loader, the figure specs the pin tests walk, and WCAG contrast."""
from scripts.ascii_artist_support import ROOT, cli_args


def load_vendored(name, relpath):
    """Resolve repository-relative test fixtures with the canonical loader."""
    return cli_args.load_vendored(name, ROOT / relpath)


run_cli = cli_args.run_cli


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
