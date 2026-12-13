import re

import ascii_artist as aa


def plain(text):
    return re.sub(r"\x1b\[[0-9;]*m", "", text)


def test_template_axis_is_one_track_over_the_ticked_rule():
    assert aa.figure_text(aa.figure_template("axis")).split("\n") == [
        "Untitled axis",
        "Values  " + "─" * 20 + "▲" + "─" * 20,
        "        ├" + "─" * 12 + "┼" + "─" * 13 + "┼" + "─" * 12 + "┤",
        "        0         33.3333       66.6667        100"]


AXIS = dict(schema=aa.AXIS_SCHEMA, title="温度", min=-10, max=40, ticks=5, caption="注", direction="rtl", legend=[{"label": "良", "tone": "success"}],
            regions=[{"from": 10, "to": 20, "label": "快適"}],
            rows=[{"label": "許容", "segments": [{"from": 0, "to": 25, "closed_end": False, "tone": "success"},
                                                {"from": 30, "to": 40, "style": "dashed", "arrow": "end"}],
                   "markers": [{"value": 20, "label": "目標", "symbol": "diamond", "tone": "warning"}]},
                  {"label": "x", "segments": [{"from": -10, "to": -5, "endpoints": False, "arrow": "start"}],
                   "markers": [{"value": 5, "symbol": "cross"}, {"value": 35, "symbol": "ring"}]}])


def test_regions_segments_markers_legend_and_caption_right_to_left():
    assert aa.figure_text(aa.make_figure("axis", **AXIS)).split("\n") == [
        "温度",
        "                      [┄┄┄┄┄┄┄]  快適",
        "許容  ◀┅┅┅┅┅┅┅●───○═══◇═══════════════●────────",
        "      ◇ 20 目標",
        "x     ────△───────────────────────✕───────════▶",
        "      ├───────┼───────┼───────┼───────┼───────┤",
        "      40     30      20      10       0      -10",
        "■ 良",
        "注"]


def test_colour_runs_share_one_sgr_and_strip_back_to_the_text():
    spec = aa.make_figure("axis", **AXIS)
    ansi = aa.figure_text(spec, color=True)
    assert plain(ansi) == aa.figure_text(spec)
    assert "\x1b[32m●───○═══\x1b[0m" not in ansi and "\x1b[32m○═══\x1b[0m" in ansi


def test_tick_labels_replace_the_numbers_and_never_overlap():
    spec = aa.make_figure("axis", schema=aa.AXIS_SCHEMA, title="t", min=0, max=1, ticks=10, tick_labels=["long"] * 11,
                          rows=[{"label": "r", "markers": [{"value": 0}]}])
    assert aa.figure_text(spec).split("\n")[-1] == "   long long long long long long long long long long long"


def test_panel_stacks_its_figures_under_the_title_then_formula_and_caption():
    spec = aa.make_figure("panel", title="P", formula="a + b", caption="c",
                          figures=[aa.figure_template("checklist"), aa.figure_template("flow")])
    assert aa.figure_text(spec).split("\n") == [
        "P", "", "   Untitled checklist", "", "   Section", "   ○ Item",
        "", "   Untitled flow", "   Sources", "    • Input", "    ↓", "   1. Step", "", "a + b", "c"]
    assert plain(aa.figure_text(spec, color=True)) == aa.figure_text(spec)


def test_template_panel_draws_its_grid_and_axis():
    text = aa.figure_text(aa.figure_template("panel"))
    assert text.startswith("Untitled panel\n\n    #\n   # \n\n   Untitled axis\n")
