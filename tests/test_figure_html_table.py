"""_FIGURE_HTML: the module-level kind -> HTML renderer table that figure_html dispatches through."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ascii_artist as aa  # noqa: E402


def test_every_figure_kind_has_exactly_one_html_renderer():
    assert set(aa._FIGURE_HTML) == set(aa.FIGURE_KINDS)
    assert len(aa._FIGURE_HTML) == len(aa.FIGURE_KINDS)


def test_the_table_takes_validated_data_and_matches_figure_html():
    for kind in aa.FIGURE_KINDS:
        figure = aa.validate_figure(aa.figure_template(kind))
        assert aa._FIGURE_HTML[kind](figure["data"]) == aa.figure_html(figure), kind
