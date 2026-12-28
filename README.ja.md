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
  <img alt="Styles" src="https://img.shields.io/badge/styles-359-ff5a7a?style=flat-square">
  <img alt="Previews" src="https://img.shields.io/badge/previews-718-4cc9f0?style=flat-square">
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
  🕹️ <strong><a href="https://visualos.vigocreativeai.com/">Paper Arcade を歩く</a></strong> · 1 台のマシンが 1 つのスタイル。すべて無料です。
</p>

<p align="center">
  💬 スタイルで作品を作ったら <a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/show-and-tell">Show and tell でシェア</a> · 欲しいスタイルがなければ <a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/ideas">リクエストする</a>
</p>

**1 つの JSON で、さまざまな題材に。** 下の 4 枚はすべて同じ [Giant Visitors](styles/giant-visitors) の `style.json` から生成し、変数だけを変えています。

<table>
<tr>
<td width="25%"><img src="assets/samples/giant-visitors/01-16x9.webp" alt="Giant Visitors example: Stay In"></td>
<td width="25%"><img src="assets/samples/giant-visitors/02-16x9.webp" alt="Giant Visitors example: Go Slow"></td>
<td width="25%"><img src="assets/samples/giant-visitors/03-16x9.webp" alt="Giant Visitors example: Not Today"></td>
<td width="25%"><img src="assets/samples/giant-visitors/04-16x9.webp" alt="Giant Visitors example: Sleep In"></td>
</tr>
</table>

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
まずこの 6 つを見ると、ライブラリの幅がわかります。すべてのスタイルは 1 つの JSON と 2 枚のプレビュー画像で構成されています。359 種すべては[オンラインギャラリー](https://prompts.vigocreativeai.com/site/)または英語版 README の [All Styles](README.md#all-styles) で確認できます。

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/giant-visitors"><img src="assets/thumbs/giant-visitors-16x9.jpg" alt="Giant Visitors preview"></a>
<h3>Giant Visitors</h3>
<p>Advertising-poster images in which one gigantic flat hand-drawn animal has settled into a real documentary winter street photograph. Real snow lies on its back, people walk around its paws, and huge fluorescent yellow capitals sit behind its ears.</p>
<p><a href="styles/giant-visitors/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/giant-visitors.md">プロンプトをコピー</a> · <a href="https://prompts.vigocreativeai.com/site/styles/giant-visitors/">ウェブページ</a> · <a href="styles/giant-visitors">フォルダ</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/small-heat"><img src="assets/thumbs/small-heat-16x9.jpg" alt="Small Heat preview"></a>
<h3>Small Heat</h3>
<p>Photographs of hand-painted blue-and-white ceramic tile panels showing one small winter moment of a person getting warm. The whole scene is cobalt brushwork on white glaze, and the only warm colour, a small touch of orange glaze, goes to the warm thing.</p>
<p><a href="styles/small-heat/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/small-heat.md">プロンプトをコピー</a> · <a href="https://prompts.vigocreativeai.com/site/styles/small-heat/">ウェブページ</a> · <a href="styles/small-heat">フォルダ</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/honest-samplers"><img src="assets/thumbs/honest-samplers-16x9.jpg" alt="Honest Samplers preview"></a>
<h3>Honest Samplers</h3>
<p>Photographs of hand-embroidered linen samplers in the manner of an old family motto sampler, except the motto is an honest modern excuse. One small stitched motif, a two-line motto in backstitch capitals, a border of tiny crosses, four thread colours.</p>
<p><a href="styles/honest-samplers/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/honest-samplers.md">プロンプトをコピー</a> · <a href="https://prompts.vigocreativeai.com/site/styles/honest-samplers/">ウェブページ</a> · <a href="styles/honest-samplers">フォルダ</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="styles/winter-mornings"><img src="assets/thumbs/winter-mornings-16x9.jpg" alt="Winter Mornings preview"></a>
<h3>Winter Mornings</h3>
<p>Three-ink risograph posters about dark winter mornings: one small sleepy person in tomato red and the single thing that rules their morning drawn as one gigantic flat cobalt object, with a tiny two-line label giving the thing and the time.</p>
<p><a href="styles/winter-mornings/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/winter-mornings.md">プロンプトをコピー</a> · <a href="https://prompts.vigocreativeai.com/site/styles/winter-mornings/">ウェブページ</a> · <a href="styles/winter-mornings">フォルダ</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/cold-hands"><img src="assets/thumbs/cold-hands-16x9.jpg" alt="Cold Hands preview"></a>
<h3>Cold Hands</h3>
<p>Editorial character posters about how people keep their hands warm in winter. The hands, forearms or sleeves are drawn enormous and the person stays small, in hot pink, cobalt and emerald on off-white paper, with one small black caption.</p>
<p><a href="styles/cold-hands/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/cold-hands.md">プロンプトをコピー</a> · <a href="https://prompts.vigocreativeai.com/site/styles/cold-hands/">ウェブページ</a> · <a href="styles/cold-hands">フォルダ</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/hot-cold-figure-ground"><img src="assets/thumbs/hot-cold-figure-ground-16x9.jpg" alt="Hot Cold Figure-Ground preview"></a>
<h3>Hot Cold Figure-Ground</h3>
<p>One warm everyday object drawn as a flat orange-red silhouette; the pale background left inside or between its parts reads as a second, cold object. Two colours, one contradiction, nothing else.</p>
<p><a href="styles/hot-cold-figure-ground/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/hot-cold-figure-ground.md">プロンプトをコピー</a> · <a href="https://prompts.vigocreativeai.com/site/styles/hot-cold-figure-ground/">ウェブページ</a> · <a href="styles/hot-cold-figure-ground">フォルダ</a></p>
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
最新の 9 スタイルを下に掲載しています。全 359 スタイルは[オンラインギャラリー](https://prompts.vigocreativeai.com/site/)、英語版 README の [All Styles](README.md#all-styles)、または詳細説明付きの [docs/CATALOG.md](docs/CATALOG.md) をご覧ください。

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a id="giant-visitors"></a>
<a href="styles/giant-visitors"><img src="assets/thumbs/giant-visitors-16x9.jpg" alt="Giant Visitors preview"></a>
<p><strong><a href="styles/giant-visitors">Giant Visitors</a></strong><br>
<em>Advertising posters where one gigantic flat hand-drawn animal settles into a real documentary winter street photo, snow on its back, huge fluorescent yellow capitals behind.</em><br>
<a href="styles/giant-visitors/style.json">style.json</a> · <a href="docs/copy-prompts/giant-visitors.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/giant-visitors/">ウェブページ</a></p>
</td>
<td width="33%" valign="top">
<a id="small-heat"></a>
<a href="styles/small-heat"><img src="assets/thumbs/small-heat-16x9.jpg" alt="Small Heat preview"></a>
<p><strong><a href="styles/small-heat">Small Heat</a></strong><br>
<em>Photographs of hand-painted blue-and-white ceramic tile panels showing small winter moments of getting warm, with one touch of orange glaze on the warm thing.</em><br>
<a href="styles/small-heat/style.json">style.json</a> · <a href="docs/copy-prompts/small-heat.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/small-heat/">ウェブページ</a></p>
</td>
<td width="33%" valign="top">
<a id="honest-samplers"></a>
<a href="styles/honest-samplers"><img src="assets/thumbs/honest-samplers-16x9.jpg" alt="Honest Samplers preview"></a>
<p><strong><a href="styles/honest-samplers">Honest Samplers</a></strong><br>
<em>Photographs of hand-embroidered linen samplers stitching an honest modern excuse as the family motto: one small motif, backstitch capitals, a cross-stitch border, four thread colours.</em><br>
<a href="styles/honest-samplers/style.json">style.json</a> · <a href="docs/copy-prompts/honest-samplers.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/honest-samplers/">ウェブページ</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="winter-mornings"></a>
<a href="styles/winter-mornings"><img src="assets/thumbs/winter-mornings-16x9.jpg" alt="Winter Mornings preview"></a>
<p><strong><a href="styles/winter-mornings">Winter Mornings</a></strong><br>
<em>Three-ink risograph posters of dark winter mornings: a small sleepy person in tomato red beside one gigantic flat cobalt object, with a tiny two-line label.</em><br>
<a href="styles/winter-mornings/style.json">style.json</a> · <a href="docs/copy-prompts/winter-mornings.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/winter-mornings/">ウェブページ</a></p>
</td>
<td width="33%" valign="top">
<a id="cold-hands"></a>
<a href="styles/cold-hands"><img src="assets/thumbs/cold-hands-16x9.jpg" alt="Cold Hands preview"></a>
<p><strong><a href="styles/cold-hands">Cold Hands</a></strong><br>
<em>Colour-block character posters of keeping hands warm in winter: enormous hands, forearms or sleeves and a small person, in hot pink, cobalt and emerald with one small caption.</em><br>
<a href="styles/cold-hands/style.json">style.json</a> · <a href="docs/copy-prompts/cold-hands.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/cold-hands/">ウェブページ</a></p>
</td>
<td width="33%" valign="top">
<a id="hot-cold-figure-ground"></a>
<a href="styles/hot-cold-figure-ground"><img src="assets/thumbs/hot-cold-figure-ground-16x9.jpg" alt="Hot Cold Figure-Ground preview"></a>
<p><strong><a href="styles/hot-cold-figure-ground">Hot Cold Figure-Ground</a></strong><br>
<em>Two-colour figure-ground posters: a warm everyday object as a flat orange-red silhouette whose leftover pale space reads as a second, cold object.</em><br>
<a href="styles/hot-cold-figure-ground/style.json">style.json</a> · <a href="docs/copy-prompts/hot-cold-figure-ground.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/hot-cold-figure-ground/">ウェブページ</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="small-avoidances"></a>
<a href="styles/small-avoidances"><img src="assets/thumbs/small-avoidances-16x9.jpg" alt="I'll Reply Later preview"></a>
<p><strong><a href="styles/small-avoidances">I'll Reply Later</a></strong><br>
<em>Funny three-ink risograph posters of small avoidances: a deadpan person busies themselves while the thing they avoid looms as one gigantic cobalt shape.</em><br>
<a href="styles/small-avoidances/style.json">style.json</a> · <a href="docs/copy-prompts/small-avoidances.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/small-avoidances/">ウェブページ</a></p>
</td>
<td width="33%" valign="top">
<a id="pocket-worlds"></a>
<a href="styles/pocket-worlds"><img src="assets/thumbs/pocket-worlds-16x9.jpg" alt="Pocket Worlds preview"></a>
<p><strong><a href="styles/pocket-worlds">Pocket Worlds</a></strong><br>
<em>Witty three-ink risograph posters: an ordinary fridge, bag, drawer or pocket drawn huge in flat teal opens onto a full-colour miniature landscape with one tiny resting person.</em><br>
<a href="styles/pocket-worlds/style.json">style.json</a> · <a href="docs/copy-prompts/pocket-worlds.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/pocket-worlds/">ウェブページ</a></p>
</td>
<td width="33%" valign="top">
<a id="december-moods"></a>
<a href="styles/december-moods"><img src="assets/thumbs/december-moods-16x9.jpg" alt="December Moods preview"></a>
<p><strong><a href="styles/december-moods">December Moods</a></strong><br>
<em>Geometric colour-block character posters of December moods: the sense organ behind each mood is drawn largest, in hot pink, cobalt and emerald with one small black caption.</em><br>
<a href="styles/december-moods/style.json">style.json</a> · <a href="docs/copy-prompts/december-moods.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/december-moods/">ウェブページ</a></p>
</td>
</tr>
</table>
<!-- END GENERATED: all-styles -->

## 公開方針

- 1 つのディレクトリ = 1 つのスタイル
- 新しいスタイルは注目スタイルと All Styles ギャラリーに先に表示し、詳しい説明は [docs/CATALOG.md](docs/CATALOG.md) に追加します
- 各 `styles/<slug>/` フォルダには `style.json` と 2 枚の JPG プレビューのみを配置します
- ギャラリーのサムネイルと作例画像は `assets/`、オンラインギャラリーは `site/` にあります
- 履歴全体は大きいため、手早く取得するには `git clone --depth 1 https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook.git` を使ってください
- 元の参考画像、透かし、プラットフォームロゴ、QR コード、アカウント情報、非公開プロンプト、未許可のブランド素材は公開しません

## Contributing

新しいスタイルを投稿する場合は、[CONTRIBUTING.md](CONTRIBUTING.md) の公開パッケージ構成、検証ルール、PR checklist に従ってください。

## ライセンス

コード、スクリプト、ドキュメントは [MIT ライセンス](LICENSE) です。`style.json` のプロンプト内容は [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) でライセンスされています——[@VigoCreativeAI](https://x.com/VigoCreativeAI) のクレジット表記のうえ、自由に再利用・改変できます。プレビュー画像は視覚参照として含まれています。
