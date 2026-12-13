import ascii_artist as aa


def test_template_lists_the_sources_then_the_numbered_steps():
    assert aa.figure_text(aa.figure_template("flow")) == "Untitled flow\nSources\n • Input\n ↓\n1. Step"


def test_notes_sit_under_their_card_and_both_uses_the_double_arrow():
    spec = aa.make_figure("flow", title="流れ", sources_label="入力", sources=[{"title": "PR", "note": "差分"}, {"title": "CI"}],
                          steps=[{"title": "読む", "note": "全行"}, {"title": "書く"}], connector="both")
    assert aa.figure_text(spec).split("\n") == [
        "流れ", "入力", " • PR", "   差分", " • CI", " ↕", "1. 読む", "   全行", " ↕", "2. 書く"]


def test_flow_has_no_tones_so_ansi_is_the_text():
    spec = aa.figure_template("flow")
    assert aa.figure_render(spec, "ansi") == aa.figure_render(spec, "text")
