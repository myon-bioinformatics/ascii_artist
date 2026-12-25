#!/usr/bin/env python3
"""ascii_artist module for Pyramid Sort Wave ordered frames & sweep timing (#261).

Responsibility (RFP):
- Consume `pyramid-sort-wave/v1` trace records emitted by FFSS.
- Emit pure logical ordered frames (NO wall-clock physics, NO sorting logic, NO DOM).
- Separate `sorting` phase frames from completion `wave` sweep frames (`0..bar_count-1`).
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from typing import Iterable


FRAME_SCHEMA = "pyramid-sort-wave-frames/v1"


@dataclass
class LogicalFrame:
    schema: str
    algorithm: str
    phase: str  # "sorting" or "wave"
    frame_index: int
    op: int
    sweep_index: int | None
    order: list[int] | None


def build_frames(trace: dict[str, object]) -> list[LogicalFrame]:
    """Convert one FFSS `pyramid-sort-wave/v1` record into logical ordered frames."""
    if trace.get("schema") != "pyramid-sort-wave/v1":
        raise ValueError(f"Unsupported schema: {trace.get('schema')}")

    algorithm = str(trace["algorithm"])
    bar_count = int(trace["bar_count"])
    status = str(trace["status"])
    operations = int(trace["operations"])
    checkpoints = list(trace["checkpoints"])  # type: ignore[arg-type]

    frames: list[LogicalFrame] = []
    idx = 0
    for cp in checkpoints:
        frames.append(
            LogicalFrame(
                schema=FRAME_SCHEMA,
                algorithm=algorithm,
                phase="sorting",
                frame_index=idx,
                op=int(cp["op"]),
                sweep_index=None,
                order=list(cp["order"]),
            )
        )
        idx += 1

    if status == "sorted":
        for sweep_i in range(bar_count):
            frames.append(
                LogicalFrame(
                    schema=FRAME_SCHEMA,
                    algorithm=algorithm,
                    phase="wave",
                    frame_index=idx,
                    op=operations,
                    sweep_index=sweep_i,
                    order=None,
                )
            )
            idx += 1

    return frames


def iter_frame_timeline(traces: Iterable[dict[str, object]]) -> Iterable[LogicalFrame]:
    for trace in traces:
        yield from build_frames(trace)


def main() -> None:
    p = argparse.ArgumentParser(description="ascii_artist logical frame timeline builder")
    p.add_argument("input_jsonl", help="FFSS pyramid-sort-wave/v1 JSONL file")
    p.add_argument("--summary", action="store_true", help="Print counts per algorithm/phase")
    args = p.parse_args()

    with open(args.input_jsonl, "r", encoding="utf-8") as f:
        traces = [json.loads(line) for line in f if line.strip()]

    if args.summary:
        for t in traces:
            frames = build_frames(t)
            s_cnt = sum(1 for fr in frames if fr.phase == "sorting")
            w_cnt = sum(1 for fr in frames if fr.phase == "wave")
            print(f"{t['algorithm']:16s} | sorting_frames={s_cnt:3d} | wave_frames={w_cnt:3d}")
    else:
        for fr in iter_frame_timeline(traces):
            print(json.dumps(asdict(fr), ensure_ascii=False))


if __name__ == "__main__":
    main()
