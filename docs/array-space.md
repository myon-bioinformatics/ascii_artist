
# Row-major numeric grid / 行列の共通データ

`ascii-artist-figure/1` の `kind=grid` は 1..64 行・列の有限数値を正本とする。
上から下に行、左から右に列。空・不揃い・bool・非有限値・
JSON の安全な整数範囲外は拒否。null は `items` に明示対応がある場合だけ未観測として保持する。
座標や高さの意味を推定しない。

~~~python
from ascii_artist import make_figure, grid_text, figure_html
figure = make_figure("grid", matrix=[[0, 1], [2, 3]], items=[
    {"value": 0, "char": " ", "color": "#202020"},
    {"value": 1, "char": ".", "color": "#27865e"},
    {"value": 2, "char": "+", "color": "#318ca8"},
    {"value": 3, "char": "#", "color": "#b87c2d"},
])
rows = figure["data"]["matrix"]
~~~

`items` は任意。指定時は全セルの値を被覆し、一意の ASCII 1文字と
#RRGGBB 色を持つ。文字・色は投影で、原データとは独立。
指定なしの連続数値は数値テキストで出力する。近似値をカテゴリへ勝手に丸めない。

欠測セルを含む模式図も既存の grid/panel を使う。`items` に `{"value": null, "char": "?", "color": "#334155", "label": "未観測"}` を明示すれば、行列の null はゼロに置換されず、SVG は同色でも斜線で区別する。`data-grid-value="null"` と文字投影は元の欠測を保つ。数値のみの処理や3D高さに欠測を直接渡すことは意味しない。欠測の除外・補間・集計は提供元または利用側の責務。

PythDRagoras の既存 SVD / LittleBit による近似は呼出側で評価してから
復元配列を渡す。近似と完全復元は区別する。DRAgoWing へは同じ rows を
渡せる。TalkCompress の数値パケット、CCCC の検証付きバイト保存は
別責務。キャッシュは元行列・形状・表示メタデータを保持し、
画像や描画済み HTML の復元を必須にしない。固定コミットを選ぶのは利用側。

既存の Markdown フェンスや figure-template / figure CLI を利用し、
別の描画エンジン、外部 import、依存、ワークフローを追加しない。

連続値や95種類を超える値には、元の行列と同じ形状の `colors` (#RRGGBB) を明示して渡せる。`items` と同時指定不可。`show_values=True` は正本の数値をセルに表示するだけで、丸めや補間は行わない。色の選択・数学的意味は呼び出し側。`items` も `colors` も無い数値の行列をセルで描くとき（`show_values`・`cell_style: blocks`・`row_labels`・`column_labels` のどれかがあるとき）は、行列の最小値から最大値へ、淡い青（#eff6ff）から濃い青（#1d4ed8）の濃淡で塗る（全部同じ値なら淡い青）。見分けるための既定の塗りで、意味のある色は `items` か `colors` で渡す。`matrix` だけなら数値の文字（`<pre>`）のまま。`make_figure('panel', title=..., figures=[grid1, grid2], columns=2, formula='A ≈ UΣVᵀ', caption=...)` は既存図の組立。最大8子・1〜4列、panelの入れ子不可。数式はエスケープされたUnicode/プレーンテキストであり、新規数式レンダラーではない。単位行列やSVD近似は通常のgridとして扱う。


`grid_svg(data, pixel_width=512, pixel_height=512)` は単独のSVGを返す。
既存のHTML内セル描画と同じ処理を使い、同じ行列・色・数値を保持する。
研究用の比較画像に合わせ単独SVGのみ最大128×128セルを許容する。
HTML/Markdownの64×64制限は変更しない。出力ピクセル寸法は1..8192。

## 状態マトリクス / Status matrix

既存の grid に `row_labels` / `column_labels`（各軸の件数と一致する、各1..32文字のラベル）と
`cell_style="blocks"`（余白付き横長角丸セル）を指定できる。
列ラベルはSVG内に原文のまま表示する。既定の文字サイズは14.4 CSS px相当で、短い列名は横書きとし、blocks形式の長い列名は文字を縮小せず複数行に折り返す。結合文字を分断せず、SVGのテキスト内容は原文と完全一致する。square形式では長い列名の90度回転を維持する。いずれも必要なヘッダー領域を確保する。HTMLでは必要時に行列領域だけを横スクロールし、ページ全体を横にはみ出させない。行列の値・行列添字・文字投影は変更しない。単独SVGの明示ピクセル寸法や外部での縮小時は、この実効文字サイズを保証しない。
`items` の色・ラベルをそのまま凡例に再利用する。数値・配列順・ASCII投影は変えない。
既定の正方形SVGは変わらない。blocksのHTMLには文字投影を折り畳んで残す。

`show_labels=True` は blocks と items の組み合わせで、セル内に既存パレットの
label を表示する。show_values との同時指定は拒否する。使用する各カテゴリに
1〜32表示桁のラベルが必要。数値・null・ASCII文字は正本のまま、欠測の斜線も残る。
16px相当の文字を縮めず必要なセル幅を確保し、HTMLは行列領域だけ横スクロールする。
たとえばキャッシュの HIT/MISS、塩基配列、テストの状態などに同じ契約を使う。
状態の意味や異常判定は観測を提供する側で決める。

~~~python
palette = [
    {"value": 0, "char": "M", "label": "MISS", "color": "#697589"},
    {"value": 1, "char": "H", "label": "HIT", "color": "#32834a"},
]
figures = [make_figure("grid", title=title, matrix=[row], items=palette,
                       cell_style="blocks", show_labels=True, caption=caption)
           for title, row, caption in (
               ("正常な再生成（模式）", [0, 1, 0, 1, 0, 1], "異常候補なし"),
               ("連続したMISS（模式）", [1, 0, 0, 0, 1, 1], "調査候補あり"))]
panel = make_figure("panel", title="キャッシュ状態列", columns=1, figures=figures,
                    caption="連続MISSは確定診断ではない。")
~~~

模式値であり、実測値ではない。

次は観測証跡ではなく、8条件×9地点の表示例。実運用では観測データから
行列と件数を作り、PSWBの既存 `stat_tiles` / `card` と組み合わせる。
新しいカード・グラフエンジン・依存は不要。

~~~python
from ascii_artist import make_figure, figure_html
from pysaiyanweboo import stat_tiles, card
from sakanalytics import matrix_summary

rows = [[0] + [1] * 7 + [0] for _ in range(8)]
grid = make_figure("grid", title="観測地点", matrix=rows,
                   row_labels=[f"条件 {i+1}" for i in range(len(rows))],
                   column_labels=["開始", "M", "F", "A", "MF", "MA", "FA", "MFA", "終了"],
                   cell_style="blocks",
                   items=[
                       {"value": 0, "char": ".", "color": "#16a34a", "label": "正常・復元"},
                       {"value": 1, "char": "!", "color": "#d97706", "label": "異常注入・検出確認"},
                   ])
summary = matrix_summary(rows)
flagged = next((row["count"] for row in summary["frequencies"] if row["value"] == 1), 0)
stats = stat_tiles((("画面・テーマ・方向", f'{summary["shape"][0]}条件'),
                    ("意図的な異常", f"{flagged}件"),
                    ("全観測地点", f'{summary["cells"]["total"]}件')))
fragment = card(title="ブラウザ変異検査の構成（例）",
                trusted_html=stats + figure_html(grid))
# fragment を既存の PSWB render_document / ページのコンテナに渡す。
~~~

集計は SakAnalytics の matrix_summary()（#154、96a675e）へ譲渡する。利用側の検査証跡が観測と異常の意味の正本であり、ascii_artist.py は単一ファイルの描画・入力境界検証だけを維持する。
配色はカテゴリを表すだけで、観測の成功を推定しない。

### 列ラベルの受け入れ検査と責務

既存の `scripts/capture_pages.py::assert_status_grid()` が、PSWB のカード内で
320px・1280px × `github-like`・`modern` × 短い列名・32文字の長い列名を検査する。
長い列名には日本語と日本語・英数字混合を含める。入力は検査用の模式値であり、
実測値は `status-grid-layout.json` と同じ実行の画像に記録する。

| 検査対象 | 判定と証跡 |
| --- | --- |
| 文字寸法 | BTKがSVGの画面変換を含む実効フォントを各 `text` / `tspan` で測り、12 CSS px以上を要求する。回転・非一様拡大・せん断では変換の最小伸縮率を使う。既定描画は14.4 CSS px相当。 |
| 重なり・はみ出し | BTKで全列の隣接組と各折り返し行を検査し、SVGとスクロール容器の両方に収まることを確認する。 |
| 文字の塗り | BTKが実際の `fill`、`fill-opacity`、祖先の `opacity`、表示状態を各折り返し行まで観測する。文字色とカード背景の合成後コントラストは4.5以上を要求する。 |
| 検出能力 | 微小文字・行の重なり・列の重なり・領域外移動に加え、透明な塗り・背景と同じ色・非表示を意図的に注入し、失敗と復元を確認する。 |
| 内容の保存 | ラベル原文、行列順、`data-grid-row` / `data-grid-column` / `data-grid-value`、セル数を照合する。 |

コントラスト検査は、このfixtureの不透明な単色PSWBカードと、塗りだけで描く
SVG文字を対象にする。画像・グラデーション背景、ストロークなど対応範囲外の
条件はBTKの `unsupported` として記録し、受け入れには `pass` を要求する。
これらの観測は画像ピクセル全体の評価ではなく、領域の検査は引き続き
`layout_checkpoint()` / `contains_box()` が担当する。
14.4pxという寸法や4.5というしきい値だけで、あらゆる利用者にとっての
読みやすさを保証するものではない。

RFP / responsibility placement:

| 能力 | 正規提供元・今回の利用 |
| --- | --- |
| 矩形行列と軸件数の厳格検証、セル識別子、折り返し・回転・SVG | ascii_artist の `validate_grid()` / `grid_svg()` / `figure_html()`。#159・#160の描画を再利用する。 |
| テーマ・カード・ページ容器 | [PSWB `d3d0911`](https://github.com/myon-bioinformatics/PySaiyanWeBoo/tree/d3d0911a850280198034724a4b0271e524e7b5af) の `core_css()` / `card()` / `render_document()`（`uv.lock` 採用版）。 |
| ブラウザ幾何・可視性 | [BTK `4223273` の `platform_adapter`](https://github.com/myon-bioinformatics/BrowserTestKit/blob/42232733eaf3db81806d82d54cf5be9cbf7100b7/btklib/platform_adapter.py) の `layout_checkpoint()` / `contains_box()`。 |
| SVG文字の寸法・塗りの観測 | [BTK `df81327` の `btklib.svg_text.observe_svg_text()`](https://github.com/myon-bioinformatics/BrowserTestKit/blob/df8132716c1efb735b6bc140358da98938a5d2a4/btklib/svg_text.py)。ブラウザの観測値と、各行の `pass` / `fail` / `unsupported` を返す。しきい値と背景の選択は利用側が指定する。 |
| 透明度の合成・コントラスト計算 | [同版BTK `element_overlay`](https://github.com/myon-bioinformatics/BrowserTestKit/blob/42232733eaf3db81806d82d54cf5be9cbf7100b7/btklib/element_overlay.py) の `source_over()` / `contrast_ratio()` を文字観測APIが再利用する。計算式は利用側へ複製しない。 |
| 共有概念・関係の検証 | [ONTO `ad55d69`](https://github.com/myon-bioinformatics/ONTO/blob/ad55d69334c8b1c5363a34eb8d335fdecf26d782/README.md) の `ontolib.ontology` / `ontolib.knowledgegraph`。個々の検査定義・観測値は提供元を正本とし、表示ラベルから意味を推定しない。 |

汎用の文字観測をBTKへ集約し、既存capture内にあった画面変換・色の解析・
塗りの判定は削除した。ascii_artist側には行列の意味・識別子・順序の照合、
適用しきい値、故障の注入と復元を残す。負例の観測値は判定前に記録し、
ラベルが消えた場合も件数と生の観測値を残して失敗にする。

概念定義を描画器に埋め込まず、ONTOの実行時依存も追加しない。
BTKの文字観測拡張と対になる変更であり、BTK側の提供後に利用側を統合する。
既存の描画・容器・captureの経路を使い、公開ページ・workflowは増やさない。
既存APIは上記の基点で確認し、Pagesの既存checkoutは文字観測拡張を含む
`df8132716c1efb735b6bc140358da98938a5d2a4` に固定する。提供側と利用側の
変更をそれぞれ検証できるよう、測定に使った実装版を明示する。

## 記号セル（`glyph`）

`items` の各項目に任意の `glyph`（1〜2文字。■ ○ ▲ ✓ などの記号や絵文字）を書くと、SVG のセルの中央にその記号を出し、文字投影（`<pre>` と `grid_text`）でも `char` の代わりに使う。`char` は入力の ASCII キーとして残る（`grid_from_text` は今までどおり `char` で読む）。`glyph` は項目どうしで重複不可、空文字は未指定と同じ。`show_values`・`show_labels` のときはセルの中は値・ラベルのままで、文字投影だけが記号になる。`glyph` を書かない項目の出力は変わらない。行の差は、たとえば「編集 ▲」と「編集（差あり）▲差」のように別の値として書けば足り、新しいフィールドは無い。例は [`probe-run-glyph-grid.json`](../tests/fixtures/probe-run-glyph-grid.toon)（説明用の印で、実行の記録ではない）。
