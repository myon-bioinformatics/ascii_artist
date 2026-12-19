#!/usr/bin/env python3
"""Text-mode state snapshot projection for a virtual Etch A Sketch (parent #685).

Responsibility (RFP):
- Consume trajectory ``samples`` emitted by FluidFullSpeedSimulation
  ``fluidlib/etch_sketch_sim.py`` (``simulate_etch_sketch`` result records:
  ``x`` / ``y`` / ``trace_visibility`` per sample, plus ``width`` / ``height``
  / ``final_x`` / ``final_y`` on the result record). Initial coordinates and
  recorded shake events are used when available; truncated records render
  a prefix, not a synthetic jump to the final simulated coordinates.
- Emit a deterministic schematic text snapshot for terminal / fallback
  display. No dial kinematics, no powder simulation, no DOM, and no
  real-time 2D density rendering: visibility only selects a glyph.
- Segment interpolation between consecutive samples is projection-only
  (so sparse samples still read as a line); it never feeds back into
  simulation state.
"""

from __future__ import annotations

import argparse
import json
import math
from typing import Any

SCHEMA = "etch-sketch-snapshot/v1"

# Light (powder, visibility 0) to dark (fresh trace, visibility 1).
_GLYPHS = " .:-=+*#@"
_STYLUS = "O"


def _validate_positive(name: str, value: float) -> float:
    if isinstance(value, bool):
        raise ValueError(f"{name} must be a real number, got {value!r}")
    val = float(value)
    if not math.isfinite(val) or val <= 0.0:
        raise ValueError(f"{name} must be finite and > 0, got {value!r}")
    return val


def _validate_finite(name: str, value: float) -> float:
    if isinstance(value, bool):
        raise ValueError(f"{name} must be a real number, got {value!r}")
    val = float(value)
    if not math.isfinite(val):
        raise ValueError(f"{name} must be finite, got {value!r}")
    return val


def _validate_dimension(name: str, value: int, low: int, high: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an int, got {value!r}")
    if value < low or value > high:
        raise ValueError(f"{name} must be in [{low}, {high}], got {value!r}")
    return value


def _parse_samples(
    samples: list[dict[str, float]], width: float, height: float
) -> list[tuple[float, float, float, float]]:
    parsed: list[tuple[float, float, float, float]] = []
    for item in samples:
        if not isinstance(item, dict):
            raise ValueError(f"each sample must be a dict, got {type(item).__name__}")
        px = _validate_finite("x", item.get("x", 0.0))
        py = _validate_finite("y", item.get("y", 0.0))
        vis = _validate_finite("trace_visibility", item.get("trace_visibility", 1.0))
        if vis < 0.0 or vis > 1.0:
            raise ValueError(f"trace_visibility must be in [0.0, 1.0], got {vis!r}")
        erase = _validate_finite("erase_amount", item.get("erase_amount", 0.0))
        if not 0.0 <= erase <= 1.0:
            raise ValueError(f"erase_amount must be in [0.0, 1.0], got {erase!r}")
        parsed.append((min(width, max(0.0, px)), min(height, max(0.0, py)), vis, erase))
    return parsed


def etch_sketch_text_snapshot(
    samples: list[dict[str, float]],
    *,
    width: float = 400.0,
    height: float = 300.0,
    cols: int = 48,
    rows: int = 18,
    final_x: float | None = None,
    final_y: float | None = None,
    initial_sample: dict[str, float] | None = None,
) -> str:
    """Project FFSS etch-a-sketch samples onto a bordered text grid.

    The stylus rests at ``final_x`` / ``final_y`` when given, else at the
    last sample, else at the centre. It is drawn as ``O`` over the trace.
    """
    w = _validate_positive("width", width)
    h = _validate_positive("height", height)
    ncols = _validate_dimension("cols", cols, 4, 200)
    nrows = _validate_dimension("rows", rows, 3, 100)
    parsed = _parse_samples(samples, w, h)
    if initial_sample is not None:
        parsed[:0] = _parse_samples([initial_sample], w, h)
    canonical = initial_sample is not None or any(erase for _, _, _, erase in parsed)

    # Per-cell strongest visibility wins, so a re-traced cell stays dark.
    cells = [[0.0] * ncols for _ in range(nrows)]

    def cell_of(px: float, py: float) -> tuple[int, int]:
        col = min(ncols - 1, int(px / w * ncols))
        row = min(nrows - 1, int(py / h * nrows))
        return col, row

    def plot(px: float, py: float, vis: float) -> None:
        col, row = cell_of(px, py)
        if vis > cells[row][col]:
            cells[row][col] = vis

    def segment(x0, y0, x1, y1, v0, v1):
        c0, r0 = cell_of(x0, y0)
        c1, r1 = cell_of(x1, y1)
        steps = max(abs(c1 - c0), abs(r1 - r0), 1)
        for n in range(steps + 1):
            t = n / steps
            plot(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, v0 + (v1 - v0) * t)

    if canonical:
        # Same event order as DRAW's SVG projection: a recorded shake affects
        # earlier strokes, not later ones. There is no new powder simulation.
        survival = 1.0
        for i in range(len(parsed) - 1, 0, -1):
            x0, y0, _, _ = parsed[i - 1]
            x1, y1, vis, erase = parsed[i]
            if (x0, y0) != (x1, y1):
                darkness = vis * survival
                segment(x0, y0, x1, y1, darkness, darkness)
            survival *= 1.0 - erase
    else:
        for (x0, y0, v0, _), (x1, y1, v1, _) in zip(parsed, parsed[1:]):
            segment(x0, y0, x1, y1, v0, v1)
        if len(parsed) == 1:
            plot(*parsed[0][:3])

    if final_x is not None or final_y is not None:
        sx = min(w, max(0.0, _validate_finite("final_x", w / 2.0 if final_x is None else final_x)))
        sy = min(h, max(0.0, _validate_finite("final_y", h / 2.0 if final_y is None else final_y)))
    elif parsed:
        sx, sy = parsed[-1][0], parsed[-1][1]
    else:
        sx, sy = w / 2.0, h / 2.0
    stylus_col, stylus_row = cell_of(sx, sy)

    lines = ["+" + "-" * ncols + "+"]
    for row in range(nrows):
        chars = []
        for col in range(ncols):
            if col == stylus_col and row == stylus_row:
                chars.append(_STYLUS)
            else:
                vis = cells[row][col]
                if vis <= 0.0:
                    chars.append(_GLYPHS[0])
                else:
                    chars.append(
                        _GLYPHS[max(1, int(vis * (len(_GLYPHS) - 1)))]
                    )
        lines.append("|" + "".join(chars) + "|")
    lines.append("+" + "-" * ncols + "+")
    return "\n".join(lines)


def etch_sketch_snapshot_record(
    result: dict[str, Any], *, cols: int = 48, rows: int = 18
) -> dict[str, Any]:
    """Snapshot record from one FFSS ``simulate_etch_sketch`` result dict."""
    if not isinstance(result, dict):
        raise ValueError(f"result must be a dict, got {type(result).__name__}")
    samples = result.get("samples", [])
    if not isinstance(samples, list):
        raise ValueError(f"samples must be a list, got {type(samples).__name__}")
    truncated = result.get("samples_truncated", False)
    if not isinstance(truncated, bool):
        raise ValueError("samples_truncated must be a bool")
    origin = result.get("initial_sample")
    if "initial_sample" in result and not isinstance(origin, dict):
        raise ValueError("initial_sample must be a dict")
    text = etch_sketch_text_snapshot(
        samples,
        width=result.get("width", 400.0),
        height=result.get("height", 300.0),
        cols=cols,
        rows=rows,
        final_x=None if truncated else result.get("final_x"),
        final_y=None if truncated else result.get("final_y"),
        initial_sample=origin,
    )
    visibility = _validate_finite(
        "final_trace_visibility", result.get("final_trace_visibility", 0.0)
    )
    if visibility < 0.0 or visibility > 1.0:
        raise ValueError(
            f"final_trace_visibility must be in [0.0, 1.0], got {visibility!r}"
        )
    return {
        "schema": SCHEMA,
        "cols": cols,
        "rows": rows,
        "sample_count": len(samples),
        "samples_truncated": truncated,
        "final_trace_visibility": visibility,
        "text": text,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="ascii_artist Etch A Sketch text snapshot projection"
    )
    parser.add_argument("input_json", help="FFSS simulate_etch_sketch result JSON file")
    parser.add_argument("--cols", type=int, default=48)
    parser.add_argument("--rows", type=int, default=18)
    parser.add_argument(
        "--record", action="store_true", help="Print the snapshot record as JSON"
    )
    args = parser.parse_args()

    with open(args.input_json, "r", encoding="utf-8") as f:
        result = json.load(f)
    record = etch_sketch_snapshot_record(result, cols=args.cols, rows=args.rows)
    if args.record:
        print(json.dumps(record, ensure_ascii=False))
    else:
        if record["samples_truncated"]:
            print("[truncated: recorded prefix only]")
        print(record["text"])


if __name__ == "__main__":
    main()
