<h1 align="center">AI Visual Prompt Cookbook</h1>

<p align="center">
  <img src="assets/hero-collage.jpg" alt="AI Visual Prompt Cookbook showcase">
</p>

<p align="center">
  <a href="README.md">English</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.zh-TW.md">繁體中文</a> |
  日本語 |
  <a href="README.ko.md">한국어</a> |
  <a href="README.id.md">Bahasa Indonesia</a>
</p>

<p align="center">
  <img alt="Styles" src="https://img.shields.io/badge/styles-344-ff5a7a?style=flat-square">
  <img alt="Previews" src="https://img.shields.io/badge/previews-688-4cc9f0?style=flat-square">
  <img alt="Format" src="https://img.shields.io/badge/format-style.json-111111?style=flat-square">
  <img alt="Languages" src="https://img.shields.io/badge/languages-6-f7b801?style=flat-square">
</p>

<p align="center">
  <strong>JSON をコピーすれば、ひとつのスタイルが手に入ります。</strong> <code>style.json</code> を ChatGPT、Claude、Nano Banana Pro、または任意の LLM 画像生成ワークフローに入れ、変数だけを差し替えれば、視覚システムを保ったまま使えます。
</p>

<p align="center">
  AI 画像生成向けの、すぐ使えるビジュアルプロンプトスタイル集です。各スタイルは再利用しやすい <code>style.json</code> と、横長・縦長のプレビュー画像で整理されています。
</p>

<p align="center">
  Curated by <a href="https://x.com/VigoCreativeAI">@VigoCreativeAI</a>, structured with assistance from OpenAI Codex. 新しいスタイルを追うには、このリポジトリを Star してください。
</p>

<p align="center">
  🖼️ <strong><a href="https://prompts.vigocreativeai.com/site/">オンラインギャラリー</a></strong> · または下の <a href="#all-styles">All Styles ギャラリー</a> / <a href="docs/CATALOG.md">完全なカタログ</a> をご覧ください。
</p>

<p align="center">
  💬 スタイルで作品を作ったら <a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/show-and-tell">Show and tell でシェア</a> · 欲しいスタイルがなければ <a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/ideas">リクエストする</a>
</p>

## クイックリンク

| カテゴリ | 向いている用途 | まず見るスタイル |
| --- | --- | --- |
| 写真 + ドゥードル | SNS風スナップ、ライフスタイル写真、遊びのあるステッカー表現 | [Playful Mascot Doodle Snapshot](styles/playful-mascot-doodle-snapshot-style), [Subway Doodle Photo Hybrid](styles/subway-doodle-photo-hybrid-style) |
| Zine + コラージュ | ファッションポスター、音楽ビジュアル、情報量の多いエディトリアル | [K-pop Apocalypse Ransom Zine](styles/k-pop-apocalypse-ransom-zine-style), [Y2K Grunge Hip-hop Cutout Poster](styles/y2k-grunge-hiphop-cutout-poster-style) |
| タイポグラフィポスター | 大きな見出し、強いキャンペーングラフィック、視覚インパクト | [Impact Burst Halftone Comic Poster](styles/impact-burst-halftone-comic-poster-style), [Neon Kinetic Typographic Poster](styles/neon-kinetic-typographic-poster-style) |
| 旅 + 都市 | 目的地ポスター、ストリートシーン、都市のビジュアル日記 | [Clean Triptych Travel Vlog Thumbnail](styles/clean-triptych-travel-vlog-thumbnail-style), [Tokyo Kawaii Travel Collage Poster](styles/tokyo-kawaii-travel-collage-poster-style) |
| エディトリアル + ミニマル | すっきりした構図、構造的なレイアウト、落ち着いたアートディレクション | [Tri Color Hardcut Portrait Poster](styles/tri-color-hardcut-portrait-poster-style), [Soft Analog Future Editorial Poster](styles/soft-analog-future-editorial-poster-style) |

## このプロジェクトについて

多くの AI 画像プロンプトは一回限りの文章になりがちで、再利用や比較、安定した改善が難しいものです。このリポジトリでは、各ビジュアルスタイルを構造化された `style.json` に分解しています。テーマを変えても、同じスタイル構造を保ったまま生成を続けられます。

## 使い方

1. [注目スタイル](#注目スタイル)、[クイックリンク](#クイックリンク)、または [All Styles](#all-styles) を見る。
2. 気になるスタイルのフォルダを開き、`style.json` をコピーする。
3. JSON 全体を ChatGPT Images 2、Nano Banana Pro、または他のエンドツーエンドのマルチモーダル画像モデルに貼り付ける。
4. `environment_variables` で宣言された変数に自分の値を指定するか、`examples[*].values` のケースを編集する。
5. 最終画像を生成する。

完全な入力から出力までの流れは、下の [Complete Example](#complete-example) を参照してください。

### Recommended Image Models

各 `style.json` は、長い構造化プロンプトを読み取り、最終画像を一段階で生成できるマルチモーダル画像モデル向けに書かれています。現時点で最も相性が良いのは次の 2 つです。

| モデル | 使える場所 | style.json と相性が良い理由 |
| --- | --- | --- |
| **GPT Image 2**<br>OpenAI ChatGPT Images 2.0、`gpt-image-2` | ChatGPT、または OpenAI Images API | 描画前に JSON 全体を推論するため、レイアウト規則・配色の固定・テキスト枠がきちんと守られます。文字描画の精度が高く、ポスターや表紙など見出し中心のスタイルに向いています。 |
| **Nano Banana Pro**<br>Google Gemini 3 Pro Image | Gemini アプリ、Google AI Studio、Vertex AI | 最大 4K 出力、多言語テキストも鮮明。複数の参照画像を受け付けるので、自分の商品・キャラクター・人物写真を加えても JSON がスタイルを保ちます。 |

使い方のコツ：

- `prompt_template` だけでなく JSON 全体を貼り付けてください。`style_fidelity_anchors`、`do` / `avoid`、`negative_prompt` がスタイルの一貫性を支えます。
- `ASPECT_RATIO` をプレビューと同じ `16:9` か `9:16` に設定してから生成を依頼します。
- 結果がずれたら、JSON を編集する前にまず一度再生成してください。どちらのモデルも実行ごとに差が出ます。

**Midjourney などテキストのみのツールを使う場合：** JSON は読めません。[docs/copy-prompts](docs/copy-prompts/) にある各スタイルのテキストプロンプト、または[オンラインギャラリー](https://prompts.vigocreativeai.com/site/)の **Copy text prompt** ボタンを使ってください。

## Complete Example

### 入力 → 出力ウォークスルー

この例では [Mono Noir Type Portrait Poster Style](styles/mono-noir-type-portrait-poster-style/) を使います。

#### Step 1 — The Style

<details>
<summary>prompt_template excerpt</summary>

```text
Create a {ASPECT_RATIO} monochrome editorial poster in the Mono Noir Type Portrait Poster Style. Style fidelity lock: {STYLE_FIDELITY_ANCHORS}. Source content to avoid: {SOURCE_CONTENT_TO_AVOID}. Scene: {SUBJECT} {SUBJECT_ACTION} with {PRODUCT_OR_PROP} in {LOCATION}. Background elements: {BACKGROUND_ELEMENTS}. Wardrobe and styling: {WARDROBE_STYLE}. Composition: one large high-contrast black-and-white photographic subject, close crop, deep charcoal background, sparse negative space, shallow depth of field, serious noir editorial mood. If the aspect ratio is 16:9, make a landscape poster with the subject weighted to the right side and the headline block on the left. If the aspect ratio is 9:16, make a vertical poster with the headline stacked in the upper-left or middle-left field and the subject cropped large on the right or lower-right. Typography: render the exact readable lowercase headline text "{MAIN_TEXT}" as three short left-aligned lines...
```

</details>

#### Step 2 — Your Variables

```text
SUBJECT = a tired architect with silver hair
SUBJECT_ACTION = studying a folded blueprint in a late-night pause
PRODUCT_OR_PROP = a rolled plan tube and a pencil held low
LOCATION = a dim concrete studio after midnight
BACKGROUND_ELEMENTS = soft charcoal wall gradient, blurred drafting table edge, deep empty space
MAIN_TEXT = focus / outlasts / noise.
SECONDARY_TEXT = studio log 02:14
ACCENT_SYMBOL = a tiny white plus
WARDROBE_STYLE = dark work jacket over a plain black shirt
ASPECT_RATIO = 16:9
```

#### Step 3 — The Final Prompt

```text
Create a 16:9 monochrome editorial poster in the Mono Noir Type Portrait Poster Style. Style fidelity lock: black-and-white photographic portrait, deep charcoal background, giant lowercase left-aligned headline, first word in a white label, remaining words in white, high contrast, sparse negative space, close crop. Source content to avoid: no young woman with blunt bangs, no freckles close-up, no discipline beats procrastination text, no copied face or exact source crop. Scene: a tired architect with silver hair studying a folded blueprint in a late-night pause with a rolled plan tube and a pencil held low in a dim concrete studio after midnight. Background elements: soft charcoal wall gradient, blurred drafting table edge, deep empty space. Wardrobe and styling: dark work jacket over a plain black shirt. Composition: one large high-contrast black-and-white photographic subject, close crop, deep charcoal background, sparse negative space, shallow depth of field, serious noir editorial mood. If the aspect ratio is 16:9, make a landscape poster with the subject weighted to the right side and the headline block on the left. If the aspect ratio is 9:16, make a vertical poster with the headline stacked in the upper-left or middle-left field and the subject cropped large on the right or lower-right. Typography: render the exact readable lowercase headline text "focus
outlasts
noise." as three short left-aligned lines with tight leading; put the first headline word as black type inside a crisp white rectangular label, then set the remaining lines in heavy white type directly on the dark background. Add "studio log 02:14" only as tiny unobtrusive white microcopy if it fits. Use a tiny white plus only as a minimal typographic mark. Keep type sharp, flat, square-cornered, and massive. Photo treatment: realistic black-and-white studio photography, strong shadow falloff, visible facial or fabric texture, subtle grain, no color, no illustration, no collage, no extra panels, no logos, no watermark.
```

#### Step 4 — The Result

<img src="assets/thumbs/mono-noir-type-portrait-poster-style-16x9.jpg" alt="Mono Noir Type Portrait Poster Style result preview">

## Copy Prompt Library

まず短い入口から試したい場合は、自動生成された [Copy Prompt Library](docs/copy-prompts/README.md) を開いてください。各スタイルに、そのままコピーできる簡易プロンプトがあります。完全な再利用用スタイルシステムは、引き続き各 `style.json` にあります。

## 注目スタイル

<!-- BEGIN GENERATED: featured (generated by scripts/generate-readme.py from data/catalog.json; do not edit by hand) -->
まずこの 6 つを見ると、ライブラリの幅がわかります。すべてのスタイルは 1 つの JSON と 2 枚のプレビュー画像で構成されています。344 種すべては[オンラインギャラリー](https://prompts.vigocreativeai.com/site/)または英語版 README の [All Styles](README.md#all-styles) で確認できます。

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/tourney-cover"><img src="assets/thumbs/tourney-cover-16x9.jpg" alt="Tourney Cover preview"></a>
<h3>Tourney Cover</h3>
<p>Fake vintage sports-magazine covers for invented medieval extreme sports: a painterly-realistic adult athlete in polished plate armour painted with heraldic enamel racing livery, overlapping a huge navy blackletter masthead on off-white paper, with crimson blackletter cover lines, a 1500s issue date and a barcode block.</p>
<p><a href="styles/tourney-cover/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/tourney-cover.md">プロンプトをコピー</a> · <a href="styles/tourney-cover">フォルダ</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/thread-bloom"><img src="assets/thumbs/thread-bloom-16x9.jpg" alt="Thread Bloom preview"></a>
<h3>Thread Bloom</h3>
<p>Arthouse film key art where a tight black-and-white photographic portrait is hand-embroidered with loose, scribbly thread flowers in vermilion, lemon, cobalt, sage and lavender, set on a flat cobalt field with a white paper border and a vermilion condensed-serif title.</p>
<p><a href="styles/thread-bloom/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/thread-bloom.md">プロンプトをコピー</a> · <a href="styles/thread-bloom">フォルダ</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/loudmouth-gig-ink-h3"><img src="assets/thumbs/loudmouth-gig-ink-h3-16x9.jpg" alt="Loudmouth Gig Ink H3 preview"></a>
<h3>Loudmouth Gig Ink H3</h3>
<p>Hand-drawn underground gig posters: one giant shouting ink cartoon hero, flat hot pink, lemon yellow and cyan spot colours on cream paper, wobbly marker and brush lettering with the event info drawn into the picture.</p>
<p><a href="styles/loudmouth-gig-ink-h3/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/loudmouth-gig-ink-h3.md">プロンプトをコピー</a> · <a href="styles/loudmouth-gig-ink-h3">フォルダ</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="styles/roughhouse-pop-h3"><img src="assets/thumbs/roughhouse-pop-h3-16x9.jpg" alt="Roughhouse Pop H3 preview"></a>
<h3>Roughhouse Pop H3</h3>
<p>A loud adult movement campaign fusing colour-band typography, monochrome photo cutouts, body-entangled flat doodles and serif lettering hijacked by neon scribbles.</p>
<p><a href="styles/roughhouse-pop-h3/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/roughhouse-pop-h3.md">プロンプトをコピー</a> · <a href="styles/roughhouse-pop-h3">フォルダ</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/modular-current-print"><img src="assets/thumbs/modular-current-print-16x9.jpg" alt="Modular Current Print preview"></a>
<h3>Modular Current Print</h3>
<p>Bold two- or three-ink geometric exhibition posters: a densely packed, flowing motif zone occupies roughly half the poster; open ivory paper outside it supplies the silence.</p>
<p><a href="styles/modular-current-print/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/modular-current-print.md">プロンプトをコピー</a> · <a href="styles/modular-current-print">フォルダ</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/scarlet-ink-operative-dossiers"><img src="assets/thumbs/scarlet-ink-operative-dossiers-16x9.jpg" alt="Scarlet Ink Operative Dossiers preview"></a>
<h3>Scarlet Ink Operative Dossiers</h3>
<p>Segmented scarlet character dossiers with compact cream-on-black archive tabs, Swiss rails, local acid-yellow ink evidence and cold cinematic graphite 3D heroes.</p>
<p><a href="styles/scarlet-ink-operative-dossiers/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/scarlet-ink-operative-dossiers.md">プロンプトをコピー</a> · <a href="styles/scarlet-ink-operative-dossiers">フォルダ</a></p>
</td>
</tr>
</table>
<!-- END GENERATED: featured -->

## パッケージ構成

```text
styles/<style-slug>/
  style.json          # 機械可読のプロンプトスタイルテンプレート
  preview-16x9.jpg    # 横長プレビュー
  preview-9x16.jpg    # 縦長プレビュー
```

## style.json v2.1 / v2.2

各 `style.json` は自己完結しています。ファイル全体を LLM にコピーし、`environment_variables` で宣言された変数に値を指定するか、`examples[*].values` のケースを編集して使います。

- `prompt_template` は `{VARIABLE}` プレースホルダーを持つ再利用可能なスタイルプロンプトです。
- `environment_variables` はテンプレートで使えるすべての変数を宣言します。
- 新しいスタイルは `"schema_version": "2.2"` を持ち、テンプレートで実際に使う変数だけを宣言します（例：`SUBJECT`、`MAIN_TEXT`、`DESIGN_DIRECTION`）。以前の v2.1 スタイルは 10 個の標準変数を使います。
- `examples` は編集しやすいケース集で、各ケースは `case_name` と `values` だけを持ちます。
- `style_fidelity_anchors` と `source_content_to_avoid` は、保つべきスタイル要素とコピーしてはいけない元内容を分けます。
- `negative_prompt` はウォーターマーク、ロゴ、元画像の直接再現、スタイル外れを避けるために使います。

`prompt_9x16`、`prompt_16x9`、`full_prompt` のようなレンダリング済みプロンプトは保存しません。生成時に `prompt_template` と選んだ値から作るため、JSON は軽く、古くなりにくくなります。

検証コマンド：

```bash
python3 scripts/validate-style-json.py .
```

## All Styles

<!-- BEGIN GENERATED: all-styles (generated by scripts/generate-readme.py from data/catalog.json; do not edit by hand) -->
最新の 9 スタイルを下に掲載しています。全 344 スタイルは[オンラインギャラリー](https://prompts.vigocreativeai.com/site/)、英語版 README の [All Styles](README.md#all-styles)、または詳細説明付きの [docs/CATALOG.md](docs/CATALOG.md) をご覧ください。

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a id="tourney-cover"></a>
<a href="styles/tourney-cover"><img src="assets/thumbs/tourney-cover-16x9.jpg" alt="Tourney Cover preview"></a>
<p><strong><a href="styles/tourney-cover">Tourney Cover</a></strong><br>
<em>Fake vintage sports-magazine covers for invented medieval extreme sports: armoured athletes in heraldic racing livery under a huge navy blackletter masthead with crimson cover lines.</em><br>
<a href="styles/tourney-cover/style.json">style.json</a> · <a href="docs/copy-prompts/tourney-cover.md">prompt</a> · <a href="styles/tourney-cover/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="thread-bloom"></a>
<a href="styles/thread-bloom"><img src="assets/thumbs/thread-bloom-16x9.jpg" alt="Thread Bloom preview"></a>
<p><strong><a href="styles/thread-bloom">Thread Bloom</a></strong><br>
<em>Arthouse film key art: black-and-white portrait photos hand-embroidered with scribbly multicolour thread flowers on a flat cobalt field with a vermilion condensed-serif title.</em><br>
<a href="styles/thread-bloom/style.json">style.json</a> · <a href="docs/copy-prompts/thread-bloom.md">prompt</a> · <a href="styles/thread-bloom/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="loudmouth-gig-ink-h3"></a>
<a href="styles/loudmouth-gig-ink-h3"><img src="assets/thumbs/loudmouth-gig-ink-h3-16x9.jpg" alt="Loudmouth Gig Ink H3 preview"></a>
<p><strong><a href="styles/loudmouth-gig-ink-h3">Loudmouth Gig Ink H3</a></strong><br>
<em>Hand-drawn underground gig posters: one giant shouting ink cartoon hero in hot pink, lemon and cyan spot colours, with wobbly marker lettering drawn into the picture.</em><br>
<a href="styles/loudmouth-gig-ink-h3/style.json">style.json</a> · <a href="docs/copy-prompts/loudmouth-gig-ink-h3.md">prompt</a> · <a href="styles/loudmouth-gig-ink-h3/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="roughhouse-pop-h3"></a>
<a href="styles/roughhouse-pop-h3"><img src="assets/thumbs/roughhouse-pop-h3-16x9.jpg" alt="Roughhouse Pop H3 preview"></a>
<p><strong><a href="styles/roughhouse-pop-h3">Roughhouse Pop H3</a></strong><br>
<em>Loud adult movement campaign mixing colour-band type, monochrome photo cutouts, body-entangled flat doodles and serif lettering hijacked by neon scribbles.</em><br>
<a href="styles/roughhouse-pop-h3/style.json">style.json</a> · <a href="docs/copy-prompts/roughhouse-pop-h3.md">prompt</a> · <a href="styles/roughhouse-pop-h3/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="modular-current-print"></a>
<a href="styles/modular-current-print"><img src="assets/thumbs/modular-current-print-16x9.jpg" alt="Modular Current Print preview"></a>
<p><strong><a href="styles/modular-current-print">Modular Current Print</a></strong><br>
<em>Bold two- or three-ink geometric exhibition posters: a dense, flowing modular motif zone fills half the sheet while open ivory paper supplies the silence.</em><br>
<a href="styles/modular-current-print/style.json">style.json</a> · <a href="docs/copy-prompts/modular-current-print.md">prompt</a> · <a href="styles/modular-current-print/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="scarlet-ink-operative-dossiers"></a>
<a href="styles/scarlet-ink-operative-dossiers"><img src="assets/thumbs/scarlet-ink-operative-dossiers-16x9.jpg" alt="Scarlet Ink Operative Dossiers preview"></a>
<p><strong><a href="styles/scarlet-ink-operative-dossiers">Scarlet Ink Operative Dossiers</a></strong><br>
<em>Segmented scarlet character dossiers: graphite 3D operatives with cream-on-black archive tabs, Swiss rails and local acid-yellow ink evidence marks.</em><br>
<a href="styles/scarlet-ink-operative-dossiers/style.json">style.json</a> · <a href="docs/copy-prompts/scarlet-ink-operative-dossiers.md">prompt</a> · <a href="styles/scarlet-ink-operative-dossiers/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="quiet-vector-operatives"></a>
<a href="styles/quiet-vector-operatives"><img src="assets/thumbs/quiet-vector-operatives-16x9.jpg" alt="Quiet Vector Operatives preview"></a>
<p><strong><a href="styles/quiet-vector-operatives">Quiet Vector Operatives</a></strong><br>
<em>Cool-toned cinematic character dossiers with large quiet fields, strong outlines, restrained technical type and local 3D-to-ink-line transitions, built from four fused sources.</em><br>
<a href="styles/quiet-vector-operatives/style.json">style.json</a> · <a href="docs/copy-prompts/quiet-vector-operatives.md">prompt</a> · <a href="styles/quiet-vector-operatives/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="signal-rupture-dossier"></a>
<a href="styles/signal-rupture-dossier"><img src="assets/thumbs/signal-rupture-dossier-16x9.jpg" alt="Signal Rupture Dossier preview"></a>
<p><strong><a href="styles/signal-rupture-dossier">Signal Rupture Dossier</a></strong><br>
<em>Cinematic sci-fi character dossiers mixing cold steel space, vermilion black blocks, acid-yellow offset ink lines and oversized narrow name type: ballast pilot, rail courier, archive keeper, orbital rigger.</em><br>
<a href="styles/signal-rupture-dossier/style.json">style.json</a> · <a href="docs/copy-prompts/signal-rupture-dossier.md">prompt</a> · <a href="styles/signal-rupture-dossier/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="scarlet-diagonal-character"></a>
<a href="styles/scarlet-diagonal-character"><img src="assets/thumbs/scarlet-diagonal-character-16x9.jpg" alt="Scarlet Diagonal Character preview"></a>
<p><strong><a href="styles/scarlet-diagonal-character">Scarlet Diagonal Character</a></strong><br>
<em>Scarlet sci-fi character dossiers with grayscale brush-rendered heroes, giant slanted solid and outline lettering, technical marginalia and forceful layered cropping.</em><br>
<a href="styles/scarlet-diagonal-character/style.json">style.json</a> · <a href="docs/copy-prompts/scarlet-diagonal-character.md">prompt</a> · <a href="styles/scarlet-diagonal-character/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
</table>
<!-- END GENERATED: all-styles -->

## 公開方針

- 1 つのディレクトリ = 1 つのスタイル
- 新しいスタイルは注目スタイルと All Styles ギャラリーに先に表示し、詳しい説明は [docs/CATALOG.md](docs/CATALOG.md) に追加します
- main ブランチには各スタイルの `style.json` と 2 枚の JPG プレビューのみを配置します
- 完全なギャラリーはこのリポジトリには含めません
- 元の参考画像、透かし、プラットフォームロゴ、QR コード、アカウント情報、非公開プロンプト、未許可のブランド素材は公開しません

## Contributing

新しいスタイルを投稿する場合は、[CONTRIBUTING.md](CONTRIBUTING.md) の公開パッケージ構成、検証ルール、PR checklist に従ってください。

## ライセンス

コード、スクリプト、ドキュメントは [MIT ライセンス](LICENSE) です。`style.json` のプロンプト内容は [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) でライセンスされています——[@VigoCreativeAI](https://x.com/VigoCreativeAI) のクレジット表記のうえ、自由に再利用・改変できます。プレビュー画像は視覚参照として含まれています。
