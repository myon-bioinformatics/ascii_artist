"""Compose the supplied diagnostic sketch with existing figure and PSWB APIs.

Run ``uv run examples/minimal_diagnostics.py > diagnostics.html``.  The fixed
states below illustrate the supplied sketch; they are not live CI observations.
"""
from __future__ import annotations

import argparse
from html import escape
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import ascii_artist as art


MUTATION_HEADERS = ("変異対象", "パス", "内容", "cwd", "環境変数")
MUTATION_ROWS = (
    ("ファイル名", 1, 0, 0, 0),
    ("関数名", 0, 1, 0, 0),
    ("cwdのみ", 0, 0, 1, 0),
    ("環境変数名", 0, 0, 0, 2),
)
EXAMPLE_NOTE = "提示資料の状態・件数を使った表示例です。現在のCI結果を示すものではありません。"


def figures() -> dict:
    """Fresh, validated figures; all rendering stays in ascii_artist."""
    ci = art.make_figure(
        "diagram", title="CI失敗から実行停止まで", layout="cards",
        connections="lines", appearance="tinted",
        nodes=[
            {"id": "prepare", "label": "共通follow-main", "note": "follow_main_workflow.sh prepare"},
            {"id": "workflow", "label": "workflow同期", "note": ".github/workflows/ci.yml を更新対象"},
            {"id": "checks", "label": "scripts/ci_checks.py", "note": "regenerate --update → ensure_checkouts()"},
            {"id": "error", "label": "ValueError", "note": "missing OTL_REPORT_COMMIT", "tone": "danger"},
            {"id": "candidate", "label": "候補検証", "note": "未実行", "tone": "warning"},
            {"id": "push", "label": "mainへのpush", "note": "安全に阻止"},
        ],
        rows=[["prepare"], ["workflow"], ["checks"], ["error"], ["candidate", "push"]],
        edges=[{"source": a, "target": b} for a, b in (
            ("prepare", "workflow"), ("workflow", "checks"), ("checks", "error"),
            ("error", "candidate"), ("error", "push"))],
    )
    setup = art.make_figure(
        "diagram", title="環境セットアップと後続への影響", layout="cards",
        connections="lines", appearance="tinted",
        nodes=[
            {"id": "fonts", "label": "Noto CJK fonts", "note": "5分間のタイムアウト", "tone": "danger"},
            {"id": "chromium", "label": "Chromium試験", "note": "未実行・スキップ"},
            {"id": "junit", "label": "JUnit欠落", "note": "保存失敗", "tone": "danger"},
            {"id": "evidence", "label": "証跡欠落", "note": "スクリーンショット無", "tone": "danger"},
            {"id": "handoff", "label": "Err-o-RoadRunner", "note": "申し送り生成", "tone": "success"},
        ],
        rows=[["fonts"], ["chromium"], ["junit", "evidence"], ["handoff"]],
        edges=[{"source": a, "target": b} for a, b in (
            ("fonts", "chromium"), ("chromium", "junit"), ("chromium", "evidence"),
            ("junit", "handoff"), ("evidence", "handoff"))],
    )
    inspection = art.make_figure(
        "axis", schema=art.AXIS_SCHEMA, title="正常系と異常系の比較",
        min=0, max=3, ticks=3, tick_labels=["開始", "中間保存", "完了予定", "終了"],
        rows=[
            {"label": "正常系", "segments": [{"from": 0, "to": 3, "tone": "success", "endpoints": False}],
             "markers": [{"value": value, "tone": "success"} for value in range(4)]},
            {"label": "異常系", "segments": [{"from": 0, "to": 3, "tone": "danger", "endpoints": False}],
             "markers": [{"value": 1, "symbol": "cross", "tone": "danger", "label": "ラベル衝突"},
                         {"value": 2.5, "symbol": "cross", "tone": "danger", "label": "SVG境界超過"}]},
        ],
        regions=[{"from": .85, "to": 1.15, "label": "保存地点", "tone": "info"}],
        caption="正常系はラベルが分離し、順序も正常。異常系は検出対象を記号で示します。",
    )
    schedule = art.make_figure(
        "axis", schema=art.AXIS_SCHEMA, title="保存地点からの再実行",
        min=0, max=3, ticks=3, tick_labels=["T0", "T1", "T2", "T3"],
        rows=[
            {"label": "A · 計画", "segments": [{"from": 0, "to": 3, "tone": "success", "endpoints": False}],
             "markers": [{"value": value, "tone": "success"} for value in range(4)]},
            {"label": "B · 異常", "segments": [{"from": 0, "to": 2, "tone": "info", "endpoints": False}],
             "markers": [{"value": 0, "tone": "info"}, {"value": 1, "tone": "info"},
                         {"value": 2, "symbol": "cross", "tone": "danger", "label": "異常検出"}]},
            {"label": "C · 再実行", "segments": [{"from": 1, "to": 3, "tone": "warning", "endpoints": False}],
             "markers": [{"value": value, "tone": "warning"} for value in range(1, 4)]},
        ],
        regions=[{"from": .85, "to": 1.15, "label": "保存地点", "tone": "info"}],
        caption="BはT2で異常。T1の保存地点に復元してCを再実行し、T3への到達を予定する模式例。",
    )
    responsibility = art.make_figure(
        "diagram", title="提供元を一つに集約", layout="cards",
        connections="lines", appearance="tinted",
        nodes=[
            {"id": "provider-a", "label": "提供元A", "note": "同じ責務", "tone": "danger"},
            {"id": "provider-b", "label": "提供元B", "note": "同じ責務", "tone": "danger"},
            {"id": "canonical", "label": "正規提供元", "note": "共通実装", "tone": "success"},
            {"id": "consumer-a", "label": "利用側A"},
            {"id": "consumer-b", "label": "利用側B"},
        ],
        rows=[["provider-a", "provider-b"], ["canonical"], ["consumer-a", "consumer-b"]],
        edges=[{"source": a, "target": b} for a, b in (
            ("provider-a", "canonical"), ("provider-b", "canonical"),
            ("canonical", "consumer-a"), ("canonical", "consumer-b"))],
    )
    return dict(ci=ci, setup=setup, inspection=inspection, schedule=schedule,
                responsibility=responsibility)


def fragment() -> str:
    """The consumer composes shared cards, diagrams, axes and a semantic table."""
    import pysaiyanweboo as ui

    specs = figures()

    def section(key: str, title: str) -> str:
        return f'<section id="{key}">' + ui.card(title=title, trusted_html=art.figure_html(specs[key])) + '</section>'

    mutations = ui.table(MUTATION_HEADERS, MUTATION_ROWS, row_headers=True,
                         caption="変更箇所と影響する次元の一覧")
    mutations += ui.stat_tiles((
        ("ルートのみ変更", "PASS", "相対パス変更: 0 / 内容変更: 0"),
        ("組合せ変異", "PASS", "相対パス変更: 1 / 内容変更: 1"),
    ))
    return (
        '<main class="ui-page"><header><h1 class="ui-title">最小構成の描画</h1>'
        '<p>共通カード・フロー・タイムライン・比較表による構成例</p>'
        f'<p class="ui-muted">{escape(EXAMPLE_NOTE)}</p></header>'
        '<div class="ui-grid">' + section("ci", "CI障害の流れ")
        + section("setup", "セットアップ失敗の連鎖") + '</div>'
        + section("inspection", "意図的な異常検査")
        + '<section id="mutations">' + ui.card(title="変異の実効範囲", trusted_html=mutations) + '</section>'
        + section("schedule", "実行予定表と経路比較")
        + section("responsibility", "重複責務の検出")
        + '</main>'
    )


def document(theme: str = "modern") -> str:
    import pysaiyanweboo as ui

    body = fragment()
    return ui.render_document(title="最小構成の描画", theme=theme,
                              trusted_html=body,
                              css=ui.core_css(theme=theme) + ui.page_fragment_css(body))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--theme", choices=("modern", "github-like"), default="modern")
    print(document(parser.parse_args().theme))
