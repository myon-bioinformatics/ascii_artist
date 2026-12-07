# 数値軸付き図表（ASCII Artist）

軸上の条件・経験的な目安・候補点などを**判定し直さず**、入力された値と表現指示のまま HTML/SVG に描画する。ascii_artist.py は構造検証と描画だけを担当する。境界値の推定、単位変換、判定理由の作成はデータ作成元で行う。

~~~json
{
  "schema": "ascii-artist-axis/1",
  "title": "条件と候補の位置",
  "caption": "概念図：実際の判断は入力元で実行する。",
  "min": 0,
  "max": 150,
  "ticks": 3,
  "direction": "ltr",
  "align": "center",
  "rows": [
    {"label": "条件付きの値域", "segments": [
      {"from": 0, "to": 100, "style": "solid", "closed_start": true, "closed_end": true}
    ]},
    {"label": "経験的な目安", "segments": [
      {"from": 15, "to": 30, "style": "dashed"}
    ]},
    {"label": "候補値", "markers": [
      {"value": 20, "label": "範囲内", "symbol": "dot", "tone": "success"},
      {"value": 70, "label": "要確認", "symbol": "ring", "tone": "warning"},
      {"value": 130, "label": "除外", "symbol": "cross", "tone": "danger"}
    ]}
  ]
}
~~~

上記のJSON部分を figure.json として保存した場合：

~~~sh
python -S ascii_artist.py axis-chart figure.json > figure.html
cat figure.json | python -S ascii_artist.py axis-chart - > figure.html
# 既存キャッシュがファイルで渡せる場合も、同じ入力引数を使う
python -S ascii_artist.py axis-chart /path/to/cached-figure.json
~~~

parse_axis_json() はUTF-8入力を256KiB以下に制限し、重複キー、不明な項目、NaN/Infinity、boolの座標、範囲外の値、制御文字、不正な矢印や整列を拒否する。validate_axis() はコピーを返す。axis_html() は静的SVGフラグメントを作り、文字列をHTMLエスケープする。外部スクリプト・通信・CSS・フォントの導入は不要。

SVG は幅 800 CSS px の本来の表示寸法を保つ。狭い画面ではキーボードでフォーカスできる図内の領域だけを横スクロールし、文字を図全体とともに縮小しない。見出し・凡例・注記は外側に残る。数値座標、左右の方向、JSON 契約は変わらない。

スキーマは schema, title, min, max, rows を必須とし、任意で caption, ticks (1..10), direction (ltr/rtl), align (left/center/right) を受け付ける。行には label と segments・markers のいずれかが必要。区間には from < to, style (solid/dashed), closed_start, closed_end, arrow (none/start/end/both) を指定できる。候補点は value, 任意の label, symbol (dot/ring/cross/diamond), tone (neutral/success/warning/danger) を使う。

Markdownからは ascii-axis のフェンスにJSONを記述し、呼び出し側が markdown_to_html(content, fence_renderers={"ascii-axis": axis_fence_html}) を渡す。図の作成元は axis_markdown(spec) で同じフェンスを生成できる。Markdown自身にはSVG描画処理を追加しない。任意のファイル・キャッシュ参照は呼び出し側で解決してから入力する（任意の外部パスやURLをMarkdownが自動参照しない）。

Plotlyによる操作可能な範囲図はDRAgoWingの既存API、数値条件の判断はPythDRagorasの既存APIに引き続き配置する。
