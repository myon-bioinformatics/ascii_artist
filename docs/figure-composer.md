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
