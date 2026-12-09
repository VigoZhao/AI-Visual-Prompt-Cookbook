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
  <img alt="Styles" src="https://img.shields.io/badge/styles-351-ff5a7a?style=flat-square">
  <img alt="Previews" src="https://img.shields.io/badge/previews-702-4cc9f0?style=flat-square">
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
まずこの 6 つを見ると、ライブラリの幅がわかります。すべてのスタイルは 1 つの JSON と 2 枚のプレビュー画像で構成されています。351 種すべては[オンラインギャラリー](https://prompts.vigocreativeai.com/site/)または英語版 README の [All Styles](README.md#all-styles) で確認できます。

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/december-moods"><img src="assets/thumbs/december-moods-16x9.jpg" alt="December Moods preview"></a>
<h3>December Moods</h3>
<p>Chromatic Gesture Characters posters about December moods: a figure built from a few big colour shapes on off-white paper, where the sense organ that belongs to the mood is drawn largest (an eavesdropping ear, a nose that smells pie, a yawning mouth, feet sticking out of a short blanket). Instantly readable and friendly, never grotesque. Hot pink to coral skin, cobalt and emerald clothing, and one small black caption.</p>
<p><a href="styles/december-moods/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/december-moods.md">プロンプトをコピー</a> · <a href="styles/december-moods">フォルダ</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/december-oversized"><img src="assets/thumbs/december-oversized-16x9.jpg" alt="December Oversized preview"></a>
<h3>December Oversized</h3>
<p>Chromatic Gesture Characters posters about small December moments: a figure built from a few big colour shapes on off-white paper, where the hand or body part doing the job is drawn gigantic and the object it deals with is tiny. Hot pink to coral skin, cobalt and emerald clothing, and one small black caption.</p>
<p><a href="styles/december-oversized/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/december-oversized.md">プロンプトをコピー</a> · <a href="styles/december-oversized">フォルダ</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/small-comforts"><img src="assets/thumbs/small-comforts-16x9.jpg" alt="Small Comforts preview"></a>
<h3>Small Comforts</h3>
<p>Warm, cute everyday-life risograph posters about winter comforts: one ordinary person at normal size does a small cosy thing while exactly one winter object is absurdly oversized (a scarf, a quilt, a mandarin, a sock). Three inks on cream paper (warm orange, olive green, near-black details), brown only where orange overprints olive, and one tiny two-line black label.</p>
<p><a href="styles/small-comforts/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/small-comforts.md">プロンプトをコピー</a> · <a href="styles/small-comforts">フォルダ</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="styles/said-vs-did"><img src="assets/thumbs/said-vs-did-16x9.jpg" alt="Said vs. Did preview"></a>
<h3>Said vs. Did</h3>
<p>Warm, funny everyday-life risograph posters about year-end claims: one small deadpan person poses with the proof of what they say they did this year, while their gigantic cobalt blue shadow shows what they actually did. Three inks on cream paper, and one tiny label that is the claim, plus the year.</p>
<p><a href="styles/said-vs-did/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/said-vs-did.md">プロンプトをコピー</a> · <a href="styles/said-vs-did">フォルダ</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/december-oversized-2"><img src="assets/thumbs/december-oversized-2-16x9.jpg" alt="December Oversized 2 preview"></a>
<h3>December Oversized 2</h3>
<p>Chromatic Gesture Characters posters about small December moments: a figure built from a few big colour shapes on off-white paper, where the one body part doing the job is drawn gigantic and the object it deals with is tiny. Hot pink to coral skin, cobalt and emerald clothing, and one small black caption.</p>
<p><a href="styles/december-oversized-2/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/december-oversized-2.md">プロンプトをコピー</a> · <a href="styles/december-oversized-2">フォルダ</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/on-my-way"><img src="assets/thumbs/on-my-way-16x9.jpg" alt="On My Way preview"></a>
<h3>On My Way</h3>
<p>Warm, funny everyday-life risograph posters about the small lies we text: one small deadpan person, fully dressed, calmly types on a phone while their gigantic cobalt blue shadow shows where they really still are (asleep, in the shower, half dressed, on the sofa). Three inks on cream paper, and one tiny label that is the message they just sent, plus the time.</p>
<p><a href="styles/on-my-way/style.json"><strong>style.json を開く</strong></a> · <a href="docs/copy-prompts/on-my-way.md">プロンプトをコピー</a> · <a href="styles/on-my-way">フォルダ</a></p>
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
最新の 9 スタイルを下に掲載しています。全 351 スタイルは[オンラインギャラリー](https://prompts.vigocreativeai.com/site/)、英語版 README の [All Styles](README.md#all-styles)、または詳細説明付きの [docs/CATALOG.md](docs/CATALOG.md) をご覧ください。

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a id="december-moods"></a>
<a href="styles/december-moods"><img src="assets/thumbs/december-moods-16x9.jpg" alt="December Moods preview"></a>
<p><strong><a href="styles/december-moods">December Moods</a></strong><br>
<em>Geometric colour-block character posters of December moods: the sense organ behind each mood is drawn largest, in hot pink, cobalt and emerald with one small black caption.</em><br>
<a href="styles/december-moods/style.json">style.json</a> · <a href="docs/copy-prompts/december-moods.md">prompt</a> · <a href="styles/december-moods/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="december-oversized"></a>
<a href="styles/december-oversized"><img src="assets/thumbs/december-oversized-16x9.jpg" alt="December Oversized preview"></a>
<p><strong><a href="styles/december-oversized">December Oversized</a></strong><br>
<em>Colour-block character posters of small December moments: a gigantic hand or body part handles one tiny object, in hot pink, cobalt and emerald on off-white paper.</em><br>
<a href="styles/december-oversized/style.json">style.json</a> · <a href="docs/copy-prompts/december-oversized.md">prompt</a> · <a href="styles/december-oversized/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="small-comforts"></a>
<a href="styles/small-comforts"><img src="assets/thumbs/small-comforts-16x9.jpg" alt="Small Comforts preview"></a>
<p><strong><a href="styles/small-comforts">Small Comforts</a></strong><br>
<em>Cosy three-ink risograph posters of winter comforts: an ordinary person beside one absurdly oversized scarf, quilt, mandarin or sock, in warm orange and olive on cream.</em><br>
<a href="styles/small-comforts/style.json">style.json</a> · <a href="docs/copy-prompts/small-comforts.md">prompt</a> · <a href="styles/small-comforts/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="said-vs-did"></a>
<a href="styles/said-vs-did"><img src="assets/thumbs/said-vs-did-16x9.jpg" alt="Said vs. Did preview"></a>
<p><strong><a href="styles/said-vs-did">Said vs. Did</a></strong><br>
<em>Funny three-ink risograph posters of year-end claims: a small deadpan person poses with proof while a giant cobalt shadow shows what they actually did.</em><br>
<a href="styles/said-vs-did/style.json">style.json</a> · <a href="docs/copy-prompts/said-vs-did.md">prompt</a> · <a href="styles/said-vs-did/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="december-oversized-2"></a>
<a href="styles/december-oversized-2"><img src="assets/thumbs/december-oversized-2-16x9.jpg" alt="December Oversized 2 preview"></a>
<p><strong><a href="styles/december-oversized-2">December Oversized 2</a></strong><br>
<em>Second set of December colour-block character posters: one gigantic body part does the job on a tiny object, from gift runs to tangled lights, with a small black caption.</em><br>
<a href="styles/december-oversized-2/style.json">style.json</a> · <a href="docs/copy-prompts/december-oversized-2.md">prompt</a> · <a href="styles/december-oversized-2/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="on-my-way"></a>
<a href="styles/on-my-way"><img src="assets/thumbs/on-my-way-16x9.jpg" alt="On My Way preview"></a>
<p><strong><a href="styles/on-my-way">On My Way</a></strong><br>
<em>Funny three-ink risograph posters about the small lies we text: a dressed, deadpan person types while a giant cobalt shadow shows where they really still are.</em><br>
<a href="styles/on-my-way/style.json">style.json</a> · <a href="docs/copy-prompts/on-my-way.md">prompt</a> · <a href="styles/on-my-way/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="honest-shadows"></a>
<a href="styles/honest-shadows"><img src="assets/thumbs/honest-shadows-16x9.jpg" alt="Honest Shadows preview"></a>
<p><strong><a href="styles/honest-shadows">Honest Shadows</a></strong><br>
<em>Warm three-ink risograph posters: a small deadpan person behaves while a gigantic cobalt blue shadow does what they would rather do, with one tiny label stating the boring reality.</em><br>
<a href="styles/honest-shadows/style.json">style.json</a> · <a href="docs/copy-prompts/honest-shadows.md">prompt</a> · <a href="styles/honest-shadows/preview-9x16.jpg">9:16</a></p>
</td>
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
