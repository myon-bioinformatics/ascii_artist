# ascii_artist

<p align="center">
  <img src="https://myon-bioinformatics.github.io/ascii_artist/icon.png" alt="ascii_artist icon" width="160" />
</p>

[Icon](https://myon-bioinformatics.github.io/ascii_artist/icon.png) · [Favicon](https://myon-bioinformatics.github.io/ascii_artist/favicon.png)

**Python compatibility:** supports Python 3.12+, declared in `pyproject.toml`; the main pytest matrix tests Python 3.12 and 3.15; the runtime and platform checks are consolidated in `ci.yml`.
✅ 3.12 confirmed by SHA comparison / 🧪 built and tested on the newest 3.x / ⭐ recommended: the newest 3.x.

Documentation-only changes use the shared change detector and skip the multi-version Python test matrix; code and workflow changes still run the full matrix.
Python utilities for ASCII art generation, conversion, layout, and text-based graphics, designed for lightweight and reusable workflows.

📘 [利用ガイド / Usage guide](https://myon-bioinformatics.github.io/ascii_artist/) (GitHub Pages)

[Performance evidence](#dag-frontier-performance)

## Purpose

`ascii_artist` is the standalone home for ASCII-art helpers originally embedded in Ironmate. The repository is intended to evolve independently while remaining easy to vendor into applications that want a pinned, inspectable copy.

## Current API

- `generate_square()`
- `generate_triangle()`
- `generate_diamond()`
- `generate_box()`
- `box_html()` returns an escaped, self-contained rounded HTML box for browser display.
- `get_template()`
- `ui_mock_catalog_bytes()` returns the owned screen catalog bytes explicitly from this checkout or installed wheel, without network access.
- `list_templates()`
- `banner()` / `banner_charset()`
- `render_table()`
- `render_prompt_ascii()`
- `SUPPORTED` / `UNSUPPORTED`
- `diagram()` / `Node` / `Edge` / `Diagram`
- `to_dict()` / `from_dict()`
- `render_diagram()`
- `flow()` / `branch()` / `tree()`
- `json_tree()` — JSON input preview and optional receiver validation
- `to_json()` / `from_json()`
- `to_edges()` / `from_edges()`
- `to_adjacency()` / `from_adjacency()`
- `to_mermaid()` / `from_mermaid()`
- `MERMAID_VERSION` / `MermaidOutput` / `render_mermaid()` — optional full local engine.
- `to_dot()` / `from_dot()`
- `to_markdown_outline()` / `from_markdown_outline()`
- `validate_flow()` / `flow_html()` / `flow_mermaid()` / `flow_document()` / `flow_css()` / `patch_flow()`
- `flow_markdown()` / `flow_fence_html()` / `flow_fragment_css()` — rich diagram transport in Markdown, with layout owned by ascii_artist. See [card flows](docs/card-flows.md#rich-markdown-transport).
- `import_flow_workspace()` / `validate_flow_workspace()` / `read_flow_workspace()` / `flow_workspace_bytes()` / `patch_flow_workspace()`
- `AXIS_SCHEMA`
- `validate_axis()`
- `parse_axis_json()`
- `axis_html()`
- `axis_markdown()`
- `axis_fence_html()`
- `FIGURE_SCHEMA`
- `FIGURE_KINDS`
- `validate_checklist()`
- `checklist_html()`
- `make_figure()`
- `figure_template()`
- `validate_figure()`
- `parse_figure_json()`
- `FIGURE_INPUT_FORMATS` / `parse_figure()` — read a figure from JSON or TOON (the fence form, one key naming the kind); TOON uses the vendored, lock-pinned toon_format.
- `figure_html()` / `figure_text()`
- `figure_css()` / `FIGURE_CSS_MODES` / `FIGURE_VARIANTS` — figure_html(spec, css="none") leaves out every <style> block (nested figures' too); figure_css(kinds or figures) returns those blocks once for the host page's own <style>. `figure_css_once()` takes a page (or fragment) already holding several figures drawn with their embedded <style> and keeps each of those blocks once, its first copy, so a host that cannot draw with css="none" still sends each block once. The default css="embedded" output is unchanged. figure_html(spec, variant="semantic") draws bits as a table (caption, row headers, a footer row of spans with colspan), sequence as an ordered list of "from → to: label" sentences, compare as two figures in a role=group and icon-array as a meter with the glyphs hidden from screen readers; the other kinds stay classic, a figure nested in another follows the outer variant, and variant="classic" (the default) is unchanged.
- `FIGURE_TARGETS` / `COLOR_LEVELS` / `figure_render()` / `figure_ansi()` / `render_figure()` — one entry point per target: html is figure_html; text and ansi use figure_text's renderers. ansi picks a colour level (none, attrs, 16, 256, truecolor): without color it is the 16-colour SGR of figure_text(color=True) whatever the environment; only an explicit color="auto" honours NO_COLOR, FORCE_COLOR, TERM=dumb, COLORTERM and whether the stream is a TTY; always skips those checks and is 16 colours unless color_depth names another level; never gives the plain text. A kind with no ansi renderer raises figure_text's error in every environment. width (text and ansi; None by default) is a terminal width in cells (20-240) or "auto"; flow and axis use it (see the figure CLI below), figure_text takes the same width as a number.
- `figure_markdown()` / `figure_toon()` — 📜 `figure_toon(spec)` writes the TOON fence form that `parse_figure(..., input_format="toon")` reads back (refused if it would not round-trip); `figure_markdown(spec, body="toon")` puts it in the ascii-figure fence.
- `figure_fence_html()` / `figure_fence_renderer()` — fence_renderers callbacks for the ascii-figure fence (JSON or TOON body): HTML, or any figure_render target with its options.
- `diagram_diff()` / `compare_diagram_figures()` — compare saved card figures and render the result through the existing figure API.
- `validate_grid()` / `grid_from_text()` / `grid_text()` / `grid_html()` / `grid_svg()` — row-major numeric grid and explicit ASCII/cell projections.

## 汎用図表の組み立て / Figure composition

状況報告のチェックリスト・既存のフロー図・数値軸・分岐DAGを、共通 JSON `ascii-artist-figure/1` で表現できます。`figure_template(kind)` でスクラッチ雛形を得て、`make_figure(kind, **fields)` でPythonから簡単に構築できます。`figure_html` は既存の描画関数を呼び出し、専用エンジンを増やしません。`figure_markdown` は `ascii-figure` フェンスを生成します。`figure_text` は同じ図を端末向けの文字で返します（grid・checklist・card-board・tree・prompt・algorithm・terminal・icon-array・frames・compare・bits・sequence・chat-scene・flow・axis・panel・diagram・set-relation・ui-mock・bento。diagram の cards は入れ子の一覧、strip は段ごとの行と段の間の矢印の行、layered と adjacency は `render_diagram` の文字。set-relation は罫線の絵・式・A と B の名前、ui-mock は一番広い部品に合わせた罫線の箱、bento は読む順のカードと字下げした本文（hub は中央の図のあとに番号付きのカード）。frames・compare・terminal・panel の本文に入れた図は、その種類の描画で字下げして描き、見出しと同じ題は繰り返しません。`color=True` で ANSI の色。grid はセルごとの #RRGGBB を文字色、`cell_style: blocks` なら背景色で塗り、文字は `grid_text` と同じ）。端末の図と `render_table` は幅をマス目（`_cell_width`）で数え、絵文字（🖼 のような絵記号・VS16 付きの文字・ZWJ でつないだ列・肌色の修飾・国旗）を 2 マスとするので、絵文字の行も右の罫線がそろいます。`display_width` と、それを使う `generate_box`・`render_diagram` の出力は変わりません。HTML ↔ ターミナルの両方を同じ原稿から描けます。`markdown` 側に登録するのは `figure_fence_html` だけです。

```sh
python -S ascii_artist.py figure-template checklist > draft.json
python -S ascii_artist.py figure draft.json --format html > preview.html
python -S ascii_artist.py figure draft.json --format markdown > article.md
python -S ascii_artist.py figure draft.json --format toon > draft.toon   # 📜 figure-template checklist --format toon も可
python -S ascii_artist.py figure draft.toon --input-format toon --format markdown > article.md   # 📜 TOON で書いた図は TOON のフェンスのまま
python -S ascii_artist.py figure draft.json --format ansi --color auto
python -S ascii_artist.py figure-diff previous.json current.json --to markdown > comparison.md
```

[仕様と責務・不正入力のルール](docs/figure-composer.md) · [架空の進捗図例](tests/fixtures/figure-checklist.toon)

## 行列・セルの共通データ

`make_figure("grid", matrix=...)` は描画前の数値行列を作る。`items` に値・文字・色の明示対応を渡すと同じ構造から文字とセルを描画できる。`grid_from_text()` は文字列をその対応で行列へ戻す。`figure --to text|json|html|markdown` で既存経路から出力する。[行列の受け渡し契約](docs/array-space.md)。

同じ形の色行列 `colors` と `show_values` を指定すれば任意の数値セルを表示できる。`kind=panel` は既存figureを並べる汎用構成で、数式（プレーンテキスト）や注記を添えられる。数学的な行列生成はPythDRagorasの責務。

## JSONの引き渡し前プレビュー

JSONの波括弧・角括弧・カンマ・リテラルを既存の樹形図で表現する。
構文と重複キーを確認し、必要なら受け取り側の既存バリデーターを明示的に呼ぶ。

```sh
python -S ascii_artist.py json-tree payload.json
python -S ascii_artist.py figure-template flow > draft.json
python -S ascii_artist.py json-tree draft.json --figure
python -S ascii_artist.py json-tree --charset ascii < draft.json
python -S ascii_artist.py json-tree payload.toon --input-format toon   # 📜
```

```python
from ascii_artist import json_tree, validate_figure
from markdown import code_block
preview = json_tree(source, validator=validate_figure)
document = code_block(preview, lang='text')
```

`source` はUTF-8 JSONの文字列またはbytes。ファイル、標準入力、QueRyuの
検証済み一時キャッシュから渡せる。Markdownは既存コードフェンスを使い、
構造の解釈や描画を再実装しない。

見本（架空データ）:

```text
JSON {...} (object: 3)
├─→ "title": "処理状況",
├─→ "counts": [...], (array: 3)
│  ├─→ [0]: 24,
│  ├─→ [1]: 21,
│  └─→ [2]: 3
└─→ "verified": true
```

入力順、空のコンテナ、配列の添字、JSONリテラル型を表示する。
これはパースした値の構造表示であり、空白や数値の元の字面・浮動小数精度を
保存する可逆コーデックではない。入力は書き換えない。元のJSONを引き渡す。
受け取り側の検査を指定しなければ、構文とプレビュー上の制約だけを検査する。
validator は不正時に例外を送出する既存関数を渡す。返された正規化結果を
プレビューに混ぜない。`--figure` は既存のvalidate_figureを使い、
データが受理されることを確認するが、HTML描画や業務上の正しさの証明ではない。
構文・重複キー・非有限値・不正UTF-8・入力256KiB超・深さ48超・値4096超は
拒否し、CLIは終了コード2、stdoutなし。構文エラーには行・列を示す。
値を省略しないため、実データの秘密や個人情報はログに出す前に呼び出し側で伏せる。

## Design

The product is a single file: `ascii_artist.py`.

- standard library only
- no runtime dependency on package-specific support modules
- usable by copying one file into another project
- suitable for vendoring as `vendor/ascii_artist.py`
- TOON input (`parse_figure(..., input_format="toon")`) also needs the vendored codec: copy `vendor/toon_format/` next to the copied `ascii_artist.py`, keeping the `vendor/` folder (a wheel installs it as `_ascii_artist_toon`, so it does not collide with a top-level `toon_format`)


## Diagram IR and transform pipeline

Text diagrams use a small immutable intermediate representation instead of
drawing directly from every public helper:

\`\`\`text
public input
   |
   v
normalize / validate
   |
   v
Diagram IR
   |
   +--> topology-specific layout
   |
   +--> generic exact edge rendering
   |
   +--> to_dict() / from_dict()
\`\`\`

\`Node\`, \`Edge\`, and \`Diagram\` are intentionally small. Public convenience
helpers such as \`flow()\` and \`branch()\` build on the same graph contract,
while internal helpers keep DAG validation, topology/layout decisions, and
rendering separate.

The first round-trip contract is lossless:

\`\`\`python
d = diagram(["LLM", "MCP", "Python"], [("LLM", "MCP"), ("MCP", "Python")])
assert from_dict(to_dict(d)) == d
\`\`\`

`tree()` uses iterative traversal rather than Python recursion, so deeply nested mapping input is not limited by the interpreter recursion depth.

Text rendering is not claimed to be reversible. Rendering may normalize spacing
and, for generic DAGs, prioritizes exact edge representation over sophisticated
graph routing.

### Examples

\`\`\`python
print(flow(["LLM", "MCP", "Python", "Minecraft Adapter", "Paper/RCON", "Minecraft"]))
\`\`\`

\`\`\`text
LLM
 ↓
MCP
 ↓
Python
 ↓
Minecraft Adapter
 ↓
Paper/RCON
 ↓
Minecraft
\`\`\`

\`\`\`python
print(branch("Python API", ["RCON", "Paper bridge", "mcpi"], "Minecraft"))
\`\`\`

The `branch` command exposes `branch()`. `tree()` accepts
nested mappings. The `tree` command only places each ITEM as a direct child of
ROOT.

\`\`\`python
print(tree("root", {"a": {"a1": {}}, "b": {}}))
\`\`\`

\`\`\`text
root
├─→ a
│  └─→ a1
└─→ b
\`\`\`

The same topology is also representable independently of rendering:

\`\`\`python
d = diagram(
    ["Python API", "RCON", "Paper bridge", "mcpi", "Minecraft"],
    [
        ("Python API", "RCON"),
        ("Python API", "Paper bridge"),
        ("Python API", "mcpi"),
        ("RCON", "Minecraft"),
        ("Paper bridge", "Minecraft"),
        ("mcpi", "Minecraft"),
    ],
)
print(render_diagram(d, layout="layered"))
\`\`\`

By default, `render_diagram(d)` keeps the adjacency listing. Opt into
`layout="layered"` to group nodes by topological layer. Each node is listed
once, with a display reference based on its input position; the arrows under
each layer refer to those numbers. This preserves edges across layers and
distinguishes identical labels without drawing ambiguous crossing lines.
Linear, branch, tree, and layered renderers share the same diagram validation
without forcing their layouts into one implementation.

## Converter contracts

All converters pass through the same \`Diagram\` IR instead of converting
formats pairwise.

\`\`\`text
JSON / edge list / adjacency / Mermaid / DOT / Markdown outline
                             |
                             v
                         Diagram IR
                             |
                             v
JSON / Mermaid / DOT / Markdown outline / ASCII / Unicode
\`\`\`

Generic DAG topology statistics (roots, leaves, layers, depth and relation counts)
belong to ONTO's [`dag_inventory(graph, predicates=None)`](https://github.com/myon-bioinformatics/ONTO/blob/fad3841085171c31ca0236e7766392a10d550f76/ontolib/graph_algorithms.py).
Pass the typed graph to ONTO at the composition boundary. If an edge list has
repeated identical occurrences, retain their identities as distinct relations
when an occurrence count is required. The renderer keeps only the validation
and ordered frontiers needed to draw diagrams, using stdlib `graphlib`; it
does not import ONTO or compute generic statistics.

Round-trip categories are explicit:

- **LOSSLESS**: \`dict\`, canonical JSON.
- **NORMALIZED**: edge-list / adjacency when labels are supplied, the supported
  Mermaid flowchart subset, the supported DOT digraph subset, and ATX Markdown
  outlines. Formatting may change while the supported graph meaning is kept.
- **LOSSY**: edge-list / adjacency without a label mapping, rendered text
  layouts, and Markdown outline conversion when original node IDs cannot be
  represented.

The native Mermaid-to-Diagram converter is intentionally limited to \`flowchart <direction>\`, explicit
node declarations emitted by this module, and \`A --> B\` edges. DOT support is
limited to the quoted \`digraph G\` form emitted by this module. Markdown input
is an ATX-heading outline subset, not a general Markdown parser.

This mirrors the sibling \`markdown\` library's converter philosophy: declare
the supported subset, centralize the intermediate representation, and test the
round-trip contract instead of claiming full-format compatibility.

## Full Mermaid (optional, 34 first-party diagram packages)

The strict Python `Diagram` converter above is independent of Mermaid's full
source grammar. For every built-in diagram type, use the actual MIT-licensed
[Mermaid 13.0.0 engine](https://mermaid.js.org/config/packages.html) registered by
[MAKIMONO](https://github.com/myon-bioinformatics/MAKIMONO/blob/b586f3b9c1248b0223d778f88980199dab1c5364/makimonolib/mermaid.py).
The provider owns parsing, layout, text junctions and SVG. No Python reimplementation or
automatic package download is added; the original stdlib-only paths work without Node.

Install the exact version in an explicitly chosen local npm directory, then point
the existing ASCII Artist CLI at that executable:

```bash
npm install --prefix ./mermaid-local --save-exact mermaid@13.0.0
ascii_artist mermaid-render diagram.mmd --executable ./mermaid-local/node_modules/.bin/mermaid
ascii_artist mermaid-render diagram.mmd --executable ./mermaid-local/node_modules/.bin/mermaid --format svg
```

```python
from ascii_artist import render_mermaid

result = render_mermaid("flowchart LR\n A[開始] --> B[終了]",
                        executable="./mermaid-local/node_modules/.bin/mermaid",
                        charset="unicode", width=80)
print(result.text)
print(result.warnings)
```

The adapter validates the provider version, uses stdin (not a shell), preserves
provider warnings separately, and fails closed on provider errors. ASCII mode
selects glyphs, not the language of node labels. SVG is raw upstream output, not
sanitized HTML. Activate only on trusted local input/executables; no automatic
plugin registration. This is rendering, not a lossless conversion of arbitrary
Mermaid into the native Diagram IR.

## Generator contract

`render_prompt_ascii(prompt, generator)` accepts a callable taking the final
prompt and returning a string or an object with a string `text` attribute.
Pass a bound SDK method directly if needed; the renderer does not inspect
SDK-specific methods. The module itself imports no LLM SDK.

## Character/token contract

The `char` argument used by shape generators is a non-empty, single-line **token**. Unicode and multi-code-point tokens are accepted and repeated as-is. Sizes count repetitions, not terminal display cells; perfect alignment for wide Unicode glyphs is outside the stdlib-only contract.

Built-in templates include both Ironmate-derived entries and generic examples: `cat`, `coffee`, `dog`, `fish`, `heart`, `owl`, `rocket`, `star`, and `tree`.

## Banner font and tables

`banner(text, *, char="#", spacing=1, fallback=None)` draws one line of text with a built-in 5-row big-letter font. `banner_charset()` returns the drawable characters: `A`-`Z`, `0`-`9`, space and `! ? . , : ' - _ + = / ( )`. ASCII lowercase `a`-`z` are drawn with the uppercase glyphs. Any other character raises `ValueError` naming every unsupported character, unless `fallback` names a supported character to draw instead. Text with a line break raises `ValueError`; empty text returns `""`. Blank cells are padded to the `display_width` of `char`, and trailing spaces are stripped from each row.

```text
$ python ascii_artist.py banner hi
#   # ###
#   #  #
#####  #
#   #  #
#   # ###
```

`render_table(rows, *, headers=None, style="ascii", align=None, padding=1)` renders a bordered table in the `ascii`, `double`, `heavy`, `rounded` or `single` style. Cells go through `str()` (`None` becomes empty) and must be single-line; short rows are padded with empty cells. Column widths count terminal cells (`_cell_width`, like figure text): CJK wide characters and emoji — pictographs, a character with VS16 (⚙️), ZWJ and skin-tone sequences, flags — count as two cells, so an emoji row's right border lines up. `align` gives one `l`/`r`/`c` (or `left`/`right`/`center`) per column, for example `"lr"`; missing columns align left and headers are centered. No headers and no rows returns `""`.

```text
$ printf '名前,値段（円）\nりんご,120\n' | python ascii_artist.py table --align lr
+--------+------------+
|  名前  | 値段（円） |
+--------+------------+
| りんご |        120 |
+--------+------------+
```

## Capability stance

The module exposes `SUPPORTED` and `UNSUPPORTED` dictionaries so the boundary is machine-readable as well as documented.

Currently supported includes deterministic shape generation, Unicode string tokens, built-in templates, a built-in banner font, plain-text tables, figure text and ANSI output (including `--color auto` and opt-in terminal width), Diagram IR, lossless dict/JSON round trips, edge-list/adjacency adapters, Mermaid/DOT/Markdown-outline subset conversion, deterministic flow/branch/tree rendering, SDK-agnostic generator adapters, narrow wrapper sanitization, and single-file stdlib-only vendoring.

Explicitly unsupported includes terminal-cell-perfect alignment for wide glyphs, terminal capability negotiation, image decoding/rendering, full Markdown parsing, general-purpose/cyclic graph layout, fuzzy prose deletion, and hard dependencies on a specific LLM SDK.

This boundary is intentional: when a new capability is added, update the stance and add a contract/regression test in the same change.

## Failure-mode documentation

Known design traps and real CI failures are recorded in [`docs/antipatterns.md`](docs/antipatterns.md). New recurring failures should get a stable ID and, where practical, a regression test rather than only a prose note.

Repository diagnostics consume Ironmate's stdlib metadata contract and generator,
both pinned to source commit `0aee64da2f8d0119a3ef9b955e5c3818f28aaf92` with
blob SHA and SHA-256 provenance in `vendor/`. Refresh the pair from the same
explicit commit and update its provenance together; never refresh from moving
`main`. Checkout HEAD owns commit identity; GitHub ref variables only provide
branch context. Tracked-byte measurement, Python tooling, resolver evidence and
Pages presentation remain local. Run `uv run --locked python -m pytest -q tests/test_tooling.py -k RepositoryDiagnostics`
after refresh. Artifact-header provenance is a separate contract.

## Command line

`python ascii_artist.py COMMAND ...` exposes the main helpers (stdlib `argparse`,
no abbreviations). Text input comes from `FILE` or stdin (`-` or omitted); output
goes to stdout. `flow-cards` and `flow-patch` read JSON from stdin.

```text
square SIZE | triangle HEIGHT | diamond HALF_HEIGHT   [--char TOKEN]
box [FILE] [--padding N|H,V] [--style ascii|double|heavy|rounded|single] [--align left|center|right] [--title TEXT] [--width N] [--shadow]
flow ITEM... | tree ROOT ITEM...                      [--charset unicode|ascii]
branch ROOT [ITEM ...] [--target TARGET] [--charset unicode|ascii]
template NAME | templates
banner TEXT... [--char TOKEN] [--spacing N] [--fallback CHAR]
table [FILE] [--format csv|tsv] [--no-header] [--style ascii|double|heavy|rounded|single] [--align SPEC]
convert [FILE] --from json|mermaid|dot|outline --to json|mermaid|dot|outline|render [--charset ...] [--layout adjacency|layered]
mermaid-render [FILE] --executable PATH [--format ascii|svg] [--charset unicode|ascii] [--width N]
flow-cards [--format html|fragment|mermaid] [--input-format json|toon] [--theme modern|github-like] [--asset-base PATH] [--no-embed-css]
flow-patch [--pretty]
figure [FILE|-] [--input-format json|toon] [--format html|ansi|text|json|toon|markdown] [--color auto|always|never] [--color-depth auto|16|256|truecolor] [--theme auto|dark|light] [--width N|auto] [--css embedded|none] [--variant classic|semantic]
```

`figure --to` is an alias of `--format` (give one of them). `--color`, `--color-depth` and `--theme` apply
to `--format ansi` only. Without `--color`, ansi keeps its earlier output: SGR always, in 16 colours.
`--color auto` follows `NO_COLOR`, `FORCE_COLOR`, `TERM=dumb` and whether stdout is a TTY, then picks
the depth from `--color-depth`, `COLORTERM` and `TERM`. On Windows the console's escape handling is
turned on before colour reaches a console.

`--theme` names the terminal's own ground. `auto` (the default) is `dark`, with the same bytes as before, unless
`COLORFGBG` (set by rxvt, Konsole and others) names a light one. On `light` every tone keeps 4.5:1 on white: a colour
that is too pale for text there (yellow, green or cyan in the 16 colours, a pastel) becomes the cell's ground under
black ink, and at 256 colours or truecolor the tones are the darker set of the light [terminal window](docs/terminal-windows.md#themes).

`--width` (`--format ansi` or `text` only) gives the terminal width in cells, 20 to 240; `auto` reads
`COLUMNS`, then the TTY's width, then 80, kept in that range. Without it nothing changes. With it a flow boxes
each card (one box width, as wide as the widest card needs and no wider than the terminal; text wraps inside) and
an axis stretches its track to the cells its row labels leave (labels go above their track when fewer than 11
cells would remain); the axis title, marker lines, tick labels, legend and caption wrap to the width, and a figure
nested in a panel gets the width less its indent. The other kinds draw as before for now.

`--css none` (`--format html` only) writes the figure without its `<style>` blocks, for a page that writes
`figure_css()` once; the layout is the same as with the default `--css embedded`.
`--variant semantic` (`--format html` only) writes bits, sequence, compare and icon-array with standard
elements; `classic` is the default.

Nested `tree()` mappings are library-only (no CLI subcommand).
The `branch` command exposes `branch()`. The `tree` command places
each ITEM as a direct child of ROOT. Card-flow details are in [card-flow API, migration and tests](docs/card-flows.md).

Exit codes: 0 success; 1 input file could not be read; 2 usage error or invalid
input (one `ascii_artist.py: error:` line on stderr).

## Node entry (Node 26+)

`node vendor/py_launch.cjs --env-var ASCII_ARTIST_PYTHON -- ascii_artist.py <args>` runs
`ascii_artist.py` through the vendored shared launcher `vendor/py_launch.cjs` (pinned in
`vendor.lock.json`); there is no per-tool `.cjs` wrapper. Arguments, stdin/stdout/stderr and the
exit code are passed through unchanged; Python runs with `-S`. `ASCII_ARTIST_PYTHON` picks
a Python 3.12+ interpreter for supported use. A Node older than 26 exits 2.
Launcher failures (no Python 3.12+, spawn error, signal) exit 2.

## Vendoring

Consumers may copy the single `ascii_artist.py` file into their own `vendor/` directory and pin the source revision without pulling additional runtime dependencies.

TOON input is the one exception: also copy `vendor/toon_format/` so it sits at `vendor/toon_format/` beside the copied file. Without it, `parse_figure(..., input_format="toon")` raises `RuntimeError` unless a codec is passed as `toon=`.

Ironmate uses this repository as the upstream source for its vendored ASCII-art module.

## Direction

Planned improvements include richer conversion and layout helpers and text-based graphics while keeping the public API small and practical. Sanitization, generator adapters, edge cases, and the single-file contract are covered by the initial test suite.


## Markdown is the HTML document owner

This single file owns text art, diagram structures, validation, and escaped
static diagram fragments, **not the HTML document shell**. The former
`to_web_ui_v1_html()` document wrapper has been removed, not aliased.

To display text art in a Web UI document, consumers render a diagram with
`render_diagram()` (or use the original text) and pass a fenced code block
to the canonical [markdown](https://github.com/myon-bioinformatics/markdown)
renderer. For card-flow diagrams and axes, use `flow_markdown()` /
`axis_markdown()` and register the corresponding fence renderer explicitly.
Markdown owns document/HTML conversion; PySaiyanWeBoo owns themes, components
and the host surface. No Markdown/PSWB dependency is added to this module.

Consumers of the retired wrapper must migrate their calls instead of
depending on a deprecated alias or fallback.

## Repository diagnostics

GitHub Pages publishes the shared repository metadata contract as
`repository-diagnostics.json`, a one-record `repository-diagnostics.jsonl`,
and `repository-diagnostics.html`. The metadata contract is pinned from
Ironmate, anonymous public GitHub observations are pinned from
MAKIMONO, and the HTML renderer is pinned to PySaiyanWeBoo commit
`adb23d7`. Network failures remain `unverified`; no GitHub token is used
by the public resolver.


## Test-only JUnit collection

Install test dependencies from the `dev` dependency group (`uv sync`); runtime distribution
remains the single stdlib-only `ascii_artist.py`. The importer contract tests
require verified xprobe and Ironmate XML providers. The existing staging
command `python scripts/ci_checks.py fetch-junit-providers` checks both Git
blob SHA and SHA-256 before making the fixed revisions importable under
`build/shared`. For local pytest, set `PYTHONPATH=build/shared`.
Ironmate parses XML bytes; xprobe receives the parsed root, not XML text.
Neither provider is a runtime dependency of the standalone renderer.

Each Python job preserves raw JUnit for 14 days, even after a test failure.
The shared collector is pinned to
`myon-bioinformatics/myon-bioinformatics@1eda992aa6fa31a902e2c06428e53ab17e8fe3c1`
and runs after all matrix jobs. Its `failure-identity` artifact includes compact
JSONL and a collection completeness summary. Missing/invalid/truncated reports
fail collection explicitly. Commit SHA stays null at this boundary; raw reports
and compact evidence are not added to Pages. Docs-only runs skip collection.

The collector requires the exact two matrix report paths (Python 3.12 and 3.15). Keep this set aligned
with the Python matrix; a missing leg cannot be replaced by an extra XML report.

## 🎞️ Browser evidence

![ASCII output, diagnostics and light/dark card flows at 1280 and 320 px in Chromium](docs/evidence/browser.gif)

Historical recording: 🗓️ 2026-11-07 · 🧭 Chromium 153 · 🐧 Linux · 🎞️ 2026-11-29 (Chromium 158) · receipt [`docs/evidence/browser.json`](docs/evidence/browser.json)

| 🧪 Suite | Result |
| --- | --- |
| `tests/test_tooling.py` 📸 capture | ✅ 10 |
| `tests/test_tooling.py` 🩺 diagnostics | ✅ |
| `scripts/capture_pages.py` + `check_capture_evidence.py` | ✅ 6 captures |
| 🎞️ evidence GIF shots | ✅ 7 |

🚫 Firefox / WebKit not installed here.

🔁 Re-record (the Pages tree as CI builds it — 🩺 diagnostics, 📘 guide + ♻️ icons, 📸 `capture_pages.py` for the ASCII and card-flow pages; they embed their CSS, nothing is fetched from a CDN):

```sh
mkdir -p /tmp/site
uv run --locked --group pages --group browser python scripts/ascii_artist_repository_diagnostics.py /tmp/site
uv run --no-project --with git+https://github.com/myon-bioinformatics/PySaiyanWeBoo python -c "import pysaiyanweboo as p; p.guide_site('docs/guide.page.toon', '/tmp/site', repository='myon-bioinformatics/ascii_artist', brand='ascii_artist', assets=['docs/evidence/browser.gif=demos/browser.gif'])"
uv run --locked --group pages --group browser python scripts/capture_pages.py --site /tmp/site --results /tmp/pages --sha "$(git rev-parse HEAD)"
uvx --from git+https://github.com/myon-bioinformatics/BrowserTestKit evidence-gif docs/evidence/browser.gif --serve /tmp/site --force   # 🧾 plan: browser.json
```

## Shared screenshot evidence

The Pages build now renders actual `branch()` and `get_template()` output in `ascii-output.html` via the existing PSWB page renderer, preserving escaping and whitespace.
The Chromium desktop lane asserts exact preformatted output, viewport bounds,
computed dark-text/grey-background colors, and canonical repository/commit/time in the existing diagnostics page before
capturing `ascii-output.png` and `repository-diagnostics.png`. Shared CSS/JS are
embedded from the PySaiyanWeBoo git dependency pinned in the `dev` group (the diagnostics
page is `pysaiyanweboo.repository_diagnostics_page`), so no page fetches anything from a CDN.

The multi-image receipt records stage, checkout SHA, canonical timestamps, hashes,
browser/version, viewport and CI run/attempt. The current Pages lane requires
18 captures: the two pages above, four card-flow images, eight LTR/RTL axis images,
and four composed diagnostic images. The responsive inputs run at 320/1280 px in
both `github-like` and `modern` themes. Fixed inputs live in `tests/fixtures/`;
the composed diagnostics are assembled in the existing capture helper and checked
with `page.set_content()`, without a standalone example CLI or a public page.
Fixture `PASS` labels, failure states and counts are illustrative. Actual browser
geometry is recorded separately in `axis-layout.json` and `composition-layout.json`.
CI captures in three independent lanes on separate runners (`--lane figures`, `--lane axis`, `--lane status-grid`),
each validating its own receipt and captures; without `--lane` one browser runs everything.
The active BrowserTestKit revision is pinned in [the Pages workflow](.github/workflows/pages.yml); its
`btk.py check-capture-evidence` requires all 18 images and verifies PNG structure,
bytes/hashes, canonical identity and current run. Application assertions stay here;
no dependency is added to the stdlib single-file runtime. Failure/partial receipts
do not count as success. Available screenshots, receipts, canonical JSON and trace
upload even after failure (14 days), with an artifact link in the job summary.
Firefox/WebKit/mobile and pixel regression are unmeasured; no intentional capture skips.
See the [shared guide](https://github.com/myon-bioinformatics/BrowserTestKit/blob/3a054c777a98300ee272e4458990b849c32a7ef0/docs/screenshot-evidence.md).

Public source placement and automatic Python CI updates: [vendor automation](docs/vendor-automation.md).

## Runtime and development Python policy

The standard-library runtime, including standalone and vendored copies, supports
Python 3.12+. This is the supported/tested floor, not a claim that older
interpreters cannot execute any part of the module. The primary CI and its shared runtime/portability lanes execute
behavior tests with `python -S`, without installing pytest or any third-party
package. Development/test environments use Python 3.12+ and a committed uv lock:

```sh
uv sync --locked --python 3.12
uv run --locked python -m pytest
python -S -m unittest discover -s tests -p test_ascii_artist.py -v
```

`pyproject.toml` is the canonical Python requirement and development dependency
definition: `project.requires-python = ">=3.12"` applies to source runtime support
as well as development. The runtime has no third-party dependencies, and
the `dev` dependency group in `pyproject.toml` lists the test-only tools. A copied `.py` file does
not read project metadata; consumers must select Python 3.12+ themselves. This
policy does not update consumers' vendored files or interpreter settings. The
shared Node launcher and its vendor pin remain unchanged.

CI pins setup-uv v10.4.2 by full commit SHA, gets Python from it
(`actions/setup-python` is not used), and uses the latest uv. Setup actions
using Node 24 require runner 2.327.1 or newer (GitHub-hosted runners are used).

The daily CI also exercises the stdlib runtime floor and Python 3.15 on Windows and macOS.
Dependency-bearing portability tests use locked uv environments on Python 3.12+;
raw JUnit reports from both operating systems are required by the identity collector.

## Card-flow diagrams

Render bounded source/step cards, standalone HTML/CSS and fenced Mermaid, or
apply atomic field patches, using the single stdlib Python source. The existing
Node launcher forwards `flow-cards` and `flow-patch`; no parallel JS engine is
needed. See [card-flow API, migration and tests](docs/card-flows.md).

## Focused test discovery

See [standard-library discovery commands](docs/unittest-discovery.md) for
validated `python -S -m unittest discover` recipes, filename/name filtering,
and the boundary with the full pytest suite.


## uv: install the single-file command

Runtime dependencies remain empty. From this repository root:

```sh
uv tool install .
ascii_artist --help
```

Or use it once without registering a persistent command:

```sh
uvx --from 'git+https://github.com/myon-bioinformatics/ascii_artist.git@main' ascii_artist --help
```

For Python imports in another project, use `uv add /absolute/path/to/ascii_artist` and
`uv run python -c 'import ascii_artist'`. `uv tool install` uses a separate environment.
Use a reviewed full commit SHA instead of `main` when reproducibility is required.
Only `ascii_artist.py` is installed; development dependency groups are not runtime requirements.


### 分岐DAGをMarkdownの図として利用

```python
value = diagram(["申請", "判定", "承認", "差戻し"],
                [("申請", "判定"), ("判定", "承認"), ("判定", "差戻し")])
source = figure_markdown(make_figure("diagram", title="分岐", **to_dict(value)))
```

既存の `render_diagram(layout="layered")` に委譲する静的テキスト図です。
同じ表示名の節点も番号で区別し、Markdown側の `ascii-figure` 登録は増やしません。
循環する関係グラフはDAGに変換せず、ONTO/DRAgoWingなどの既存APIを使用します。
ネイティブのDiagram IRは限定構文のままです。完全なMermaid描画は下記の任意の正規エンジンを使います。

## Grouped card diagrams

Use the existing `diagram` figure with `layout="cards"` for responsive branches,
nested groups, explicit labelled relations and optional status tones/icons.
Placement never invents graph edges. See [grouped card diagrams](docs/grouped-diagrams.md)
and `tests/fixtures/grouped-diagram.toon` / `tests/fixtures/branch-diagram.toon`.

For a numbered procedure with final outcome branches, see
[`tests/fixtures/lifecycle-diagram.toon`](tests/fixtures/lifecycle-diagram.toon). Set `step`
on each numbered card; the presentation does not infer execution or progress.

For simple explicit adjacent-row connectors, dashed edges, comparison groups,
and compact icon-led cards, see [grouped card diagrams](docs/grouped-diagrams.md#adjacent-row-connectors-compact-cards-and-comparisons).

For a small left-to-right flow with decision, barrier and meter nodes, and listed
return/skip edges, use `layout="strip"`; see [strip diagrams](docs/strip-diagrams.md).

A sheet of small cards with badges, two-tone captions, a legend and a quick-reference
table from the same data is the `card-board` kind; see [card boards](docs/card-board.md).

Two to eight numbered still panels that replace an animation are the `frames` kind;
see [still frames](docs/still-frames.md).

A still conversation with a cast row, left/right bubbles and a named stage that
dims the cast members who are not speaking is the `chat-scene` kind; see
[chat scenes](docs/chat-scene.md).

The [evidence reuse](tests/fixtures/evidence-reuse.toon) and [snapshot transfer](tests/fixtures/snapshot-transfer.toon) examples use explicit branching, directional connectors and side-by-side comparison panels. They are illustrative, not CI or compression evidence.

A ladder diagram of actors and numbered messages (replies, lost messages and
phase bands) is the `sequence` kind; see [sequence ladders](docs/sequence-ladder.md).

Octet or bit rows with column spans (for example the network and host parts of an
address) are the `bits` kind; see [bit tables](docs/bit-tables.md).

One glyph repeated up to 200 times, with the first ones lit and the rest faint, is
the `icon-array` kind; see [icon arrays](docs/icon-arrays.md).

Two sides with a label, a body (text or one figure) and a verdict pill, side by side
when wide, are the `compare` kind; see [comparisons](docs/comparisons.md).

A role or file tree of nested nodes with tag pills, notes and CSS branch lines is
the `tree` kind; see [trees](docs/trees.md).

Paste-ready numbered instructions in one selectable block (no copy button, no
script) are the `prompt` kind; see [prompt blocks](docs/prompt-blocks.md).

A terminal window that is light or dark with the page around it, or has a fixed `theme` (`dark`, `light`, `green`,
`amber`, `blue`), with a command, one figure, a log and a status line, is the `terminal` kind; see [terminal windows](docs/terminal-windows.md).

Numbered pseudocode with an input and output line, indents and highlighted lines is
the `algorithm` kind; see [algorithm frames](docs/algorithm-frames.md).

A small static screen mock (a window, phone, browser, dialog, handheld, sticky note, watch, television,
paper, machine panel or bare frame, holding drawn parts from text, bubbles, fields, buttons, menus and
checklists to tables with a `foot` total row and cell `tones`, and the workshop figures `chart`, `formula`,
`code`, `flow` and `box`; none of them real controls) is the `ui-mock` kind; see [UI mocks](docs/ui-mocks.md)
for its 129 copyable TOON examples, and the [screen catalog](docs/ui-mock-screens.md) for 409 drawn screens
and 184 working `blocks` screens in 12 genres. When a part has to work, its
[section on real parts](docs/ui-mocks.md#when-a-part-must-work) points to the one table that names the PySaiyanWeBoo `blocks` part to write instead.

A grid of cards of different sizes, placed by column and row spans only (no
`grid-template-areas` string), is the `bento` kind; see [bento grids](docs/bento-grids.md). Its `layout: hub` puts one figure
in the centre with numbered cards around it.

The plain-text generators are figures too: the `text-art` kind names one with `art` (`banner`, `box`, `table`, `square`,
`triangle`, `diamond`, `json-tree`, `branch`) and takes that generator's arguments (a box's title is `box_title`, since
`title` is the figure's). For `json-tree`, the figure's `data` is a decoded JSON value written directly as TOON, not an escaped JSON string:

```toon
text-art:
  art: json-tree
  data:
    名前: りんご
    色[2]: 赤,緑
  charset: ascii
```

The same figure accepts nested objects, arrays, numbers, booleans and null. A document can place a banner or a bordered table and get the same text in HTML (one
preformatted block) and in the terminal. Optional `font: cell-mono` uses the existing generator cell-width logic to align Japanese, Latin characters and emoji in the browser, even when fallback fonts have different advances. Boxes with non-ASCII text or a non-ASCII box title select this mode when `font` is omitted, with one-em rows for connected border glyphs; explicit `font: mono` or other omitted fonts retain the previous projection. All text-art generators share the option; the plain text stays selectable and no script or font download is added. Numbers are bounded (0..80) and the drawing at 200 lines. `branch` places its connectors by display width (a wide CJK character is two columns), so wide labels line up. The `diagram-diff` kind
takes two card diagrams (`before`, `after`) and draws `compare_diagram_figures`' comparison as one card diagram (default title 図の比較, sides 変更前 / 変更後; "配置の変更あり" in the caption only when nodes that both diagrams hold changed places).

## DAG frontier performance

The measurements below describe the historical deque/frontier implementation.
The current renderer delegates cycle checking and ready frontiers to Python's
stdlib TopologicalSorter, preserving input order within each layer. Generic
DAG inventory belongs to ONTO (merged #95); no updated timing has been measured.

DAG validation now uses a deque instead of repeatedly deleting the first element
of a list. Layer construction visits only newly ready nodes instead of scanning
all nodes once per layer. Each next frontier is sorted by original node position,
so sibling order, duplicate-edge handling, validation errors and public output
remain unchanged. No dependency or API changes.

Validation is O(V+E); layer construction is O(V+E+sum(frontier sorting costs)).
Previously a chain required O(V squared) membership/indegree checks in layering.
No bit-width reduction, build acceleration or package-size improvement is claimed.

```sh
python -S -m unittest discover -s tests -p test_dag_frontier.py -v
python -S scripts/benchmark_dag_frontier.py
```

The benchmark requires git and the pinned baseline commit retained in history.
It executes both versions against identical graphs and verifies identical layers.
One warmup plus seven alternating timed repetitions; CPython 3.12.14, Linux x86_64.
Raw samples and the baseline SHA are in the TOON below.

| Nodes | Shape | Baseline median | Frontier median |
|---:|---|---:|---:|
| 256 | chain | 1.681 ms | 0.258 ms |
| 256 | no edges | 0.097 ms | 0.115 ms |
| 2048 | chain | 147.007 ms | 3.456 ms |
| 2048 | no edges | 1.567 ms | 1.372 ms |

These are isolated layer-computation timings including validation, not full render
or CI timings. Small wide graphs can be slightly slower. Tests compare layers
with a separate set-based definition on fixed-seed random DAGs, shuffled node/edge
orders, duplicate edges, chains, empty/wide graphs, and invalid references/cycles.

~~~toon performance-evidence
baseline_sha: 8e2eb10e4349aba92bfbd8a5f9b2e37a0d2e0546
python: "3.12.14 (main, Aug 25 2026, 14:00:49) [Clang 22.1.3 ]"
records[4]:
  - nodes: 256
    shape: chain
    samples_ns:
      baseline[7]: 1679290,1872831,1681353,1563185,1514311,1711399,1684367
      current[7]: 257739,246781,249185,386092,350447,269156,246031
    median_ns:
      baseline: 1681353
      current: 257739
  - nodes: 256
    shape: wide
    samples_ns:
      baseline[7]: 97417,98398,124678,98148,93711,93321,91988
      current[7]: 93531,280032,94071,166601,114773,91238,126871
    median_ns:
      baseline: 97417
      current: 114773
  - nodes: 2048
    shape: chain
    samples_ns:
      baseline[7]: 154292403,122460354,189231789,139908246,120059080,154084345,147006946
      current[7]: 2282699,2323080,4356193,3455646,5327367,2371233,3653234
    median_ns:
      baseline: 147006946
      current: 3455646
  - nodes: 2048
    shape: wide
    samples_ns:
      baseline[7]: 1488683,1769966,1566721,1686982,1630147,1155942,1123152
      current[7]: 1331987,1344826,1433439,1372458,1467502,1420691,1206658
    median_ns:
      baseline: 1566721
      current: 1372458
dependencies_added: 0
~~~
