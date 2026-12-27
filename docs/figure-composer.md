# JSON図表の汎用組立とスクラッチ雛形

## RFP（責務優先配置）

図の発注が増えても、呼び出し元や Markdown に専用描画器を増やさない。

- **ascii_artist**: 図のJSON構造、厳格検証、雛形、部品の組立、静的 HTML/SVG 描画。
- **markdown**: 言語名に一致する fenced code から、登録された renderer 関数を呼び出すだけ。JSONもSVGも解釈しない。
- **PythDRagoras**: 数値上の成立条件や候補判定、計算根拠の作成。
- **DRAgoWing**: 既存 Plotly によるインタラクティブな可視化。こちらに同じエンジンを実装しない。
- **QueRyu / CaChereCyCle など**: データの取得、保存、キャッシュ。ascii_artist はキャッシュAPIを持たず、呼び出し側が指定した入力ファイルを読む。

## 共通エンベロープ

図の種類ごとのフィールドを最上位に増やさず、すべて次の3要素だけにする。

~~~json
{
  "schema": "ascii-artist-figure/1",
  "kind": "checklist",
  "data": {
    "title": "作業状況（架空の例）",
    "caption": "数値・状態は提供された記録のまま描画します。",
    "sections": [
      {
        "heading": "統合済み",
        "items": [
          {
            "label": "親リポジトリ #10",
            "state": "done",
            "note": "API再編の文書化",
            "url": "https://example.org/issues/10"
          }
        ]
      },
      {
        "heading": "確認中",
        "items": [
          {"label": "ブラウザ表示", "state": "doing"},
          {"label": "回帰テスト", "state": "todo"}
        ]
      }
    ]
  }
}
~~~

`kind` はまず次の３種類を扱う（他の図も追加するときはこの場所で拡張する）。

| kind | 受け付ける data | 正規レンダラー |
| --- | --- | --- |
| `flow` | 既存の `validate_flow()` に渡すカードフロー | `flow_html()` |
| `axis` | 既存の `ascii-artist-axis/1` | `axis_html()` |
| `checklist` | 見出しごとの状態項目の集合 | `checklist_html()` |

`checklist` はGitHub専用ではない。項目の `label`, `state`, 任意の `note`, `url` を表示するだけ。`state` は `done`, `doing`, `todo`, `blocked`, `info` の５種類で、APIやCIを読んで状態を推測・変更しない。`url` は認証情報を含まない絶対 HTTPS のみ。未知の項目は拒否する。

## 状態一覧と進捗を同じ原稿で表示する

既存の `checklist` に任意の `progress: true` を指定すると、記録済みの
`done` 件数 / 全項目数とネイティブ HTML の progress 要素を表示する。
`doing`, `todo`, `blocked`, `info` は完了に数えない。省略または
`false` では従来の一覧だけを表示する。分子・分母を原稿に重複記載しない。

既存の Markdown + TOON 環境での記法（状態は表示用の固定例）:

~~~toon
checklist:
  title: 最新mainとのツリー一致
  progress: true
  sections[1]:
    - heading: 同期結果
      items[6]{label,state,note}:
        BlueProbe,done,一致
        DRAgoWing,done,一致
        NagoyAction,done,一致
        PythDRagoras,done,一致
        QueRyu,done,一致
        SakAnalytics,done,一致
~~~

ホストは既存の TOON デコーダと RenderMarket で図のエンベロープに変換する。
同じ検証済み図を `figure_html(spec)`、`figure_text(spec)`、
`figure_text(spec, color=True)` に渡せる。JSON なら既存の
`figure --format html|text|ansi`（`--to` は別名）を使う。TOON なら
`--input-format toon` を足す。ANSI は明示選択時だけ固定 SGR を
出力する。`--color auto` を付けると NO_COLOR・FORCE_COLOR・TERM・TTY に従う。テキストには色なしでも状態記号、項目名、注記、リンク、
進捗数が残る。HTML は既存のチェックリストに標準の progress を
追加するだけで、スクリプト・外部依存を要求しない。
表示上の完了数は与えられた状態の集計であり、CI の成功を推定しない。

## Scratch：空白から作る

~~~python
from ascii_artist import figure_template, make_figure, figure_html, figure_markdown

# スクラッチ用の正常な雛形（毎回独立した dict）
draft = figure_template("checklist")
draft["data"]["title"] = "今日の進捗"
draft["data"]["sections"] = [
    {"heading": "完了", "items": [
        {"label": "確認済みの作業", "state": "done", "note": "証跡を参照"}
    ]}
]
html = figure_html(draft)
markdown = figure_markdown(draft)

# コード側が値を組み立てるなら dict の封筒を手書きせずに作れる
figure = make_figure(
    "checklist", title="進捗",
    sections=[{"heading": "状態", "items": [{"label": "タスク", "state": "todo"}]}],
)
assert figure["kind"] == "checklist"
~~~

ここでの雛形は **実行できる妥当なJSONの初期値** であり、業務データではない。必要項目は簡単なPython辞書からも直接生成できる。`figure_template("axis")` / `figure_template("flow")` も同じ仕組み。

## 標準入力・一時ファイル・既存キャッシュ

~~~sh
python -S ascii_artist.py figure-template checklist > scratch.json
python -S ascii_artist.py figure scratch.json --to html > view.html
python -S ascii_artist.py figure scratch.json --to markdown > figure.md
python -S ascii_artist.py figure scratch.json --to json > normalized.json
cat scratch.json | python -S ascii_artist.py figure - --to html
python -S ascii_artist.py figure /existing/cache/figure.json --to html
~~~

JSONは UTF-8 の256KiB以下、重複キー、未認識フィールド、無効な値、非有限数、制御文字などを拒否する。無関係なキーを暗黙に破棄しない。CLIは **最大256KiB+1バイトしか読み込まない**。PNG等の画像処理や、URLからの自動取得、ローカルファイルへの自動書き込みはない。

## Markdownの入口

JSONを `ascii-figure` フェンスに埋める。Markdown側の実装は共通の `fence_renderers` だけ。

~~~python
from ascii_artist import figure_markdown, figure_fence_html
import markdown

source = figure_markdown(figure_template("checklist"))
page = markdown.markdown_to_html(
    source, fence_renderers={"ascii-figure": figure_fence_html}
)
~~~

標準MarkdownビューアではJSONコードブロックのまま表示できる。登録した環境だけで図に展開される。完成していないフェンス、別の言語のフェンスは元のコードブロックとなる。未知の `kind` を勝手に推測する処理はない。

## 横断回帰の基準

- `make_figure` → JSON → `parse_figure_json` → `figure_markdown` → `figure_fence_html` の変換は検証済みの意味を維持する。
- 既存 `flow_html`, `axis_html` は共通エンベロープの下でも独自に再実装しない。
- 本文とURLのエスケープ、`javascript:` の拒否、JSON重複キー、NaN/Infinity、大容量入力の不正系を試す。
- Python 3.12/3.15および標準ライブラリだけの `python -S` で回帰を行う。
- 呼び出し元で既存 vendor SHA を変更するときは、各利用先で実際の入力／出力を照合してから固定SHAを更新する。互換ラッパーでごまかさない。

## 前後の構造化図を比較する

`diagram_diff(before, after)` は既存の `ascii-artist-figure/1` の
`kind=diagram, layout=cards` の二つのスナップショットを検証し、節点IDと
辺の (source, target, label) をキーに、added / removed / changed / unchanged
を機械可読なJSONとして返す。節点の属性（rows以外）や辺のstyle/toneの変更は
changed、配置の変更はlayout_changedとして分離する（両方の図にある節点だけを見る。
節点の追加・削除で行がずれただけなら配置の変更にしない）。図の題・キャプション・
接続表示・外観設定の違いはfigure_fields_changedに記録する。
同名の別IDやラベルの異なる並列辺を混同しない。配列順だけの変更は節点・辺の
追加削除にならないが、明示的な行配置の順序は比較対象である。

~~~python
from ascii_artist import compare_diagram_figures, figure_markdown, figure_html

result = compare_diagram_figures(previous, current,
    title="CI構造比較（記録された構造のみ）",
    before_label="前回のCI", after_label="今回のCI")
source = figure_markdown(result["figure"])
fragment = figure_html(result["figure"])
changes = result["changes"]
~~~

題と左右の見出しを省くと「図の比較」「変更前」「変更後」になる。キャプションは
「追加／削除／変更／変更なし：ノード …、エッジ …」で、配置が変わったときだけ「配置の変更あり」が入る。

~~~
python -S ascii_artist.py figure-diff old.json new.json --to diff
python -S ascii_artist.py figure-diff old.json new.json --to json
python -S ascii_artist.py figure-diff old.json new.json --to markdown
python -S ascii_artist.py figure-diff old.json new.json --to html
~~~

diffは構造差分だけ、jsonは差分・描画用図・元IDから描画IDへの対応表を含む。
Markdown/HTMLは既存のカードDAGレンダラーとascii-figureフェンスを使用。
比較図では追加・削除・変更に色と記号を割り当て、元の配色・アイコンを
比較用に置き換える。描画IDはスナップショットごとに分離し、辺や包含関係を
勝手に追加しない。元のスナップショットは保持する。比較図全体には既存の
64節点・256辺・6階層の上限が適用される（比較用の親カードも含む）。
上限を超える場合は --to diff で構造差分を得られる。入力は各256KiB以内、
stdinは一方だけ指定できる。キャッシュ取得・保存・SHA照合は既存の
CCCC/QueRyu、バイト差分伝送はTalkCompress、実際のCI証跡はその所有者が担当。
図の差分はCIの影響範囲・実行結果やテスト省略可能性の証明ではない。


## コンパクトな構造セルとCIの作図例

既存の `kind=diagram, layout=cards` で、`rows` を持つグループだけに
`density: "tiles"` を指定できます。子カードの最小幅と間隔を小さくし、
画面幅に応じて折り返します。既定のカード表示と他グループは変更しません。
小さいグリッドでは既存の名前付き局所矢印を使うため、関係は消えません。
未知の密度やグループでない節点への指定は拒否します。セルの幅は数量や
バイト数に比例しません。値の計算・状態判定・取得は呼び出し側、定量グラフは
DRAgoWing、バイナリの正規仕様と検証はCCCC等の所有者が担当します。

以下は提示資料を構造化した固定例であり、現在のCI状態を取得するものではありません。
新しいページ・描画器・依存・ワークフローは不要です。

| 入力JSON | 表現 |
| --- | --- |
| [figure-ci-comparison.toon](../tests/fixtures/figure-ci-comparison.toon) | 8→2 の比較枠（表示用の単位セル） |
| [figure-ci-pytest-path.toon](../tests/fixtures/figure-ci-pytest-path.toon) | 通常CI経路の前後比較 |
| [figure-binary-layout.toon](../tests/fixtures/figure-binary-layout.toon) | 固定ヘッダーと可変長フィールド |
| [figure-ci-responsibility.toon](../tests/fixtures/figure-ci-responsibility.toon) | 共通化前後の概念図 |
| [figure-ci-recovery.toon](../tests/fixtures/figure-ci-recovery.toon) | 状態付き救急工程 |

~~~sh
python -S ascii_artist.py figure tests/fixtures/figure-ci-comparison.toon --input-format toon --to markdown
python -S ascii_artist.py figure tests/fixtures/figure-binary-layout.toon --input-format toon --to html
python -S ascii_artist.py figure tests/fixtures/figure-ci-responsibility.toon --input-format toon --to markdown
~~~

実際のCIでは検証済みの構造・計測値・状態を受け取って同じ図のデータを組み立てる。
前回と今回の構造化JSONをCCCC/QueRyuで保存し、既存の `figure-diff` で比較できる。
密度はグループ属性として構造差分に記録するが、新しい辺やCIの安全性を意味しない。

## カード・フロー・タイムライン・比較表を組み合わせる

固定入力は [minimal-diagnostics.toon](../tests/fixtures/minimal-diagnostics.toon) に集約します。
CI障害の流れ、セットアップ失敗の連鎖、正常系と異常系、変異の実効範囲、
保存地点からの再実行、提供元の集約を、既存の部品で描くための模式例です。
表示するラベル・状態・数値はfixtureで管理します。

組立と検査は既存の [scripts/capture_pages.py](../scripts/capture_pages.py) が
Pages CI内で行います。組み立てた文書はブラウザの `page.set_content()` に渡し、
320px・1280pxと `github-like`・`modern` の4条件で画像と幾何を検査します。
独立した描画CLIや新しい公開ページは設けません。fixtureの変更も既存のPages
ワークフローで検査し、合成図4枚を含む18枚の必須キャプチャを維持します。

| 表現 | 正規提供元・再利用するAPI |
| --- | --- |
| 分岐・合流するフロー、提供元と利用側の関係 | ascii_artist の `diagram`（`layout="cards"`）と `figure_html()` |
| 正常系／異常系、保存地点と再実行の経路 | ascii_artist の `axis` と `figure_html()` |
| 共通カード、変更数の表と状態表示 | PSWB の `card()`、`table()`、`stat_tiles()` |
| 文書とテーマ、部品に必要なCSS | PSWB の `render_document()`、`core_css()`、`page_fragment_css()` |

**RFP / 責務配置:** 図の検証と配置は
[ascii_artist `ddb3782`](https://github.com/myon-bioinformatics/ascii_artist/blob/ddb37828d95f609251216ab9fefdb689058d8367/ascii_artist.py)、
カード・表・文書は既存の固定依存
[PSWB `4f7cf08`](https://github.com/myon-bioinformatics/PySaiyanWeBoo/blob/4f7cf08bd4248ecdabbb7e82c9f5b46726731537/pysaiyanweboo.py)
で実装済みのAPIを使います。幾何検査は既存の固定提供元
[BrowserTestKit `1704a98`](https://github.com/myon-bioinformatics/BrowserTestKit/tree/1704a98dc2f34ea480352e747f66f22faee2939e)
の `layout_checkpoint()` と `contains_box()` に委譲します。組立は既存のCI検査処理が担当し、
固定入力を `tests/fixtures/` に置きます。共有アルゴリズムやCSSは正規提供元から
再利用し、新しい公開API・図の種類・描画器・依存・公開ページ・ワークフローは追加しません。

提示資料の状態・件数を使う固定例です。`PASS`、タイムアウト、未実行などは
現在のCIを観測した結果ではありません。異常検査欄では検出対象を記号で示し、
文字の衝突やSVG境界超過そのものは起こしません。保存地点への復元は行と注記で表し、
画像の曲線や装飾の完全再現は行いません。狭い画面では既存のカード折り返しと
名前付き局所矢印を使い、タイムラインと表は全幅に配置します。

`composition-layout.json` のDOM・SVGの境界値と、`evidence.json` の画像ハッシュ・
バイト数・ビューポートは、その実行で得られた計測です。図に表示する `PASS` や件数とは
別の情報であり、模式例の状態を実際のCI結果として扱いません。数直線の意図的な異常注入検査は
既存の `axis-layout.json` に引き続き記録します。

## 二集合の関係を表す模式図

`make_figure("set-relation", title=..., a=..., b=..., relation=...)` は
明示された二集合の関係を、既存の静的 HTML/SVG 図の一部として描きます。
`intersects` は A ∩ B ≠ ∅、`contains_all` は B ⊆ A（A が B を含む）です。
非空集合の RCC-5 を描く場合は、次の5つの相互に排他的な関係を明示します。

| relation | 意味 |
| --- | --- |
| `equal` | A = B |
| `proper_subset` | A ⊊ B |
| `proper_superset` | A ⊋ B |
| `overlap` | 共通部分があり、どちらも他方の部分集合ではない |
| `disjoint` | A ∩ B = ∅ |

これは記録された分類関係の模式図であり、RCC-5 推論や空集合の判定を描画側で行いません。
既存の2つの包含的な命題もそのまま使用できます。
図形の面積・距離は件数や割合を示しません。集合要素や命題の真偽を計算せず、
呼び出し側が記録済みの関係を選択します。タイトル・A/B のラベル・任意の
`caption` はエスケープし、任意の座標やHTMLは受け取りません。

~~~python
from ascii_artist import make_figure, figure_markdown

figures = [
    make_figure("set-relation", title="intersects", a="実行可能行",
                b="観測行", relation="intersects"),
    make_figure("set-relation", title="contains_all", a="観測済みプロファイル",
                b="必須プロファイル", relation="contains_all"),
]
source = figure_markdown(make_figure("panel", title="命題の模式図",
                                     columns=2, figures=figures))
~~~

Markdown/TOON 側の新しいフェンスやレンダラーは不要です。既存の
`ascii-figure` コールバックへ渡します。既存の合成図fixtureおよび
Pagesの320px・1280px×2テーマの検査に含めます。

## 状態が異なる分岐

既存の `kind=diagram, layout=cards, connections=lines` では、1節点から隣接する行への
単純な分岐に異なる `tone` / `style` を指定できます。混在する場合、共通の幹と横線は
中立色、個別の枝と矢印は指定した状態色・線種で表示します。共通線は新しい辺ではありません。
異なる状態が合流する場合や複雑な辺は、従来どおり名前付き局所矢印で表します。
狭い画面でも同じ局所矢印が残ります。色だけに依存せず、節点の注記や線種も使えます。

[既存の合成fixture](../tests/fixtures/minimal-diagnostics.toon) の `currency` は中央銀行から
3行への移動あり／なしの固定模式例です。実際の移動量・残量・時間変化はFFSS等の
提供元の責務で、この図は計算・推定しません。既存のカードDAGと合成キャプチャに
含め、320px・1280px、2テーマで分岐と局所矢印を確認します。
