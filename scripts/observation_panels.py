"""Build portable figure payloads from ordered (label, heading, lines) observations.

Adapted from FluidFullSpeedSimulation fluidlib/timeline.py (MIT).
No simulation imports, HTML generation or playback. Validate the final figure
with ascii_artist at the rendering boundary.
"""


def observation_body(kind: str, *, title: str, heading: str, lines: list[str]) -> dict:
    """One ascii_artist frame/card body. Terminal or checklist; never a tween."""
    if kind == "terminal":
        return {"terminal": {"title": title, "frames": [{"label": heading, "lines": lines}]}}
    if kind == "checklist":
        return {"checklist": {"sections": [
            {"heading": heading, "items": [{"label": line, "state": "info"} for line in lines]},
        ]}}
    raise ValueError("body must be terminal or checklist")


def observation_frames(title, observations, *, body="checklist", tabs=False,
                       guide=False, numbered=None, durations_ms=None):
    """Build one frames record. Durations describe panels, not observation times."""
    if type(tabs) is not bool or type(guide) is not bool:
        raise ValueError("tabs and guide must be boolean")
    if tabs and guide:
        raise ValueError("tabs and guide cannot both be set")
    if numbered is None:
        numbered = not tabs and not guide
    elif type(numbered) is not bool:
        raise ValueError("numbered must be boolean")
    chrome = {"numbered": numbered}
    if tabs:
        chrome["tabs"] = True
    if guide:
        chrome["guide"] = True
    if not isinstance(observations, (list, tuple)) or not 2 <= len(observations) <= 8:
        raise ValueError("frames needs 2..8 observations")
    panels = [
        {"label": label, **observation_body(body, title=title, heading=heading, lines=lines)}
        for label, heading, lines in observations
    ]
    if durations_ms is not None:
        if not isinstance(durations_ms, (list, tuple)) or len(durations_ms) != len(panels):
            raise ValueError("durations_ms must match the number of still frames")
        for panel, duration in zip(panels, durations_ms, strict=True):
            if type(duration) is not int or not 1 <= duration <= 2**53 - 1:
                raise ValueError("frame duration_ms must be a positive safe integer")
            panel["duration_ms"] = duration
        if sum(durations_ms) > 2**53 - 1:
            raise ValueError("frame durations must have a safe total")
    return {"frames": {"title": title, **chrome, "frames": panels}}
