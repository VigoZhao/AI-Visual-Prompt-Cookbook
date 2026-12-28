<h1 align="center">AI Visual Prompt Cookbook</h1>

<p align="center">
  <img src="assets/hero-collage.jpg" alt="AI Visual Prompt Cookbook: collage of AI image style prompts for Nano Banana Pro, GPT Image 2 and Midjourney">
</p>

<p align="center">
  English |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.zh-TW.md">繁體中文</a> |
  <a href="README.ja.md">日本語</a> |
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
  <strong>Copy a JSON, get a style.</strong> Drop one <code>style.json</code> into ChatGPT, Claude, Nano Banana Pro, or any LLM image workflow. Replace the variables, keep the visual system.
</p>

<p align="center">
  A curated library of plug-and-play visual prompt styles for AI image generation, distilled from visual design references and structured for more consistent, reusable output.
</p>

<p align="center">
  Curated by <a href="https://x.com/VigoCreativeAI">@VigoCreativeAI</a>, structured with assistance from OpenAI Codex. Star this repo to follow new style drops.
</p>

<p align="center">
  🖼️ <strong><a href="https://prompts.vigocreativeai.com/site/">Browse the online gallery</a></strong> · or jump to the <a href="#all-styles">All Styles gallery</a> / <a href="docs/CATALOG.md">full catalog</a> below.
</p>

<p align="center">
  🕹️ <strong><a href="https://visualos.vigocreativeai.com/">Walk the Paper Arcade</a></strong> · every style as a machine in an ink-on-paper arcade hall. All on free play.
</p>

<p align="center">
  💬 Made something with a style? <a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/show-and-tell">Share it in Show and tell</a> · Want a style that isn't here? <a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/ideas">Request it</a>
</p>

**One JSON, different subjects.** All four images below come from the same [Giant Visitors](styles/giant-visitors) `style.json`; only the variables change.

<table>
<tr>
<td width="25%"><img src="assets/samples/giant-visitors/01-16x9.webp" alt="Giant Visitors example: Stay In"></td>
<td width="25%"><img src="assets/samples/giant-visitors/02-16x9.webp" alt="Giant Visitors example: Go Slow"></td>
<td width="25%"><img src="assets/samples/giant-visitors/03-16x9.webp" alt="Giant Visitors example: Not Today"></td>
<td width="25%"><img src="assets/samples/giant-visitors/04-16x9.webp" alt="Giant Visitors example: Sleep In"></td>
</tr>
</table>

## Quick Links

| Category | Good for | Start with |
| --- | --- | --- |
| Photo + Doodle | Social snapshots, lifestyle scenes, playful overlays | [Playful Mascot Doodle Snapshot](styles/playful-mascot-doodle-snapshot-style), [Cozy Bedroom Doodle Companion](styles/cozy-bedroom-doodle-companion-snapshot-style) |
| Zine + Collage | Fashion posters, music visuals, maximalist editorial layouts | [K-pop Apocalypse Ransom Zine](styles/k-pop-apocalypse-ransom-zine-style), [Y2K Grunge Hip-hop Cutout Poster](styles/y2k-grunge-hiphop-cutout-poster-style) |
| Type Posters | Big headline systems, loud campaign graphics, visual punch | [Impact Burst Halftone Comic Poster](styles/impact-burst-halftone-comic-poster-style), [Neon Kinetic Typographic Poster](styles/neon-kinetic-typographic-poster-style) |
| Travel + City | Destination posters, street scenes, urban diaries | [Clean Triptych Travel Vlog Thumbnail](styles/clean-triptych-travel-vlog-thumbnail-style), [Tokyo Kawaii Travel Collage Poster](styles/tokyo-kawaii-travel-collage-poster-style) |
| Editorial + Minimal | Cleaner compositions, structured layouts, quieter art direction | [Tri Color Hardcut Portrait Poster](styles/tri-color-hardcut-portrait-poster-style), [Soft Analog Future Editorial Poster](styles/soft-analog-future-editorial-poster-style) |
| Product + Campaign | Launch ads, product heroes, retail graphics | [Sunlit Coastal Product Blitz](styles/sunlit-coastal-product-blitz), [Electric Blue Silhouette Product Launch](styles/electric-blue-silhouette-product-launch-style) |

## Why This Exists

Most AI image prompts are one-off text blobs: hard to reuse, hard to compare, and hard to iterate on. This repo takes a different approach: each visual style is distilled into a structured `style.json` you can drop into any LLM-based image generation workflow. Same JSON, more consistent style direction across generations.

## Quick Start

1. Browse the [Featured Styles](#featured-styles), [Quick Links](#quick-links), or [All Styles](#all-styles).
2. Open a style folder and copy the `style.json`.
3. Paste the full JSON into ChatGPT, Claude, Nano Banana Pro, or any LLM-based image workflow.
4. Provide your own values for the variables declared in `environment_variables`, or edit a case in `examples[*].values`.
5. Generate the final image prompt and send it to your image model.

See the [Complete Example](#complete-example) below for a full input-to-output walkthrough.

### Recommended Image Models

Every `style.json` is written for multimodal image models that can read a long structured prompt and render the final image in one step. Two models do this best today:

| Model | Where to use it | Why it suits style.json |
| --- | --- | --- |
| **GPT Image 2**<br>OpenAI ChatGPT Images 2.0, `gpt-image-2` | ChatGPT, or the OpenAI Images API | Thinks through the whole JSON before it draws, so layout rules, colour locks and text slots are followed. Very accurate typography, which matters for posters, covers and headline-heavy styles. |
| **Nano Banana Pro**<br>Google Gemini 3 Pro Image | Gemini app, Google AI Studio, Vertex AI | Up to 4K output and clean multilingual text. Accepts several reference images, so you can add your own product, character or face photos while the JSON keeps the look. |

Tips for both:

- Paste the whole JSON, not just `prompt_template`: the `style_fidelity_anchors`, `do` / `avoid` and `negative_prompt` fields are what keep the style consistent.
- Set `ASPECT_RATIO` to `16:9` or `9:16` to match the previews, then ask the model to generate the image.
- If a result drifts, regenerate once before editing the JSON; both models vary between runs.

**Using Midjourney or another text-only tool?** They cannot read JSON. Use the ready-made text prompt for each style in [docs/copy-prompts](docs/copy-prompts/) or the **Copy text prompt** button in the [online gallery](https://prompts.vigocreativeai.com/site/).

## Complete Example

### Input → Output Walkthrough

This example uses [Mono Noir Type Portrait Poster Style](styles/mono-noir-type-portrait-poster-style/).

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

Prefer the short path? Browse the generated [Copy Prompt Library](docs/copy-prompts/README.md) for a copy-ready prompt per style. The full reusable style systems still live in each `style.json`.

## Featured Styles

<!-- BEGIN GENERATED: featured (generated by scripts/generate-readme.py from data/catalog.json; do not edit by hand) -->
Six visual systems to start with. Every style ships as one JSON plus two preview images. Browse all 359 in the [online gallery](https://prompts.vigocreativeai.com/site/), or by name under [All Styles](#all-styles).

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/giant-visitors"><img src="assets/thumbs/giant-visitors-16x9.jpg" alt="Giant Visitors preview"></a>
<h3>Giant Visitors</h3>
<p>Advertising-poster images in which one gigantic flat hand-drawn animal has settled into a real documentary winter street photograph. Real snow lies on its back, people walk around its paws, and huge fluorescent yellow capitals sit behind its ears.</p>
<p><a href="styles/giant-visitors/style.json"><strong>Open style.json</strong></a> · <a href="docs/copy-prompts/giant-visitors.md">Copy Prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/giant-visitors/">Web page</a> · <a href="styles/giant-visitors">Folder</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/small-heat"><img src="assets/thumbs/small-heat-16x9.jpg" alt="Small Heat preview"></a>
<h3>Small Heat</h3>
<p>Photographs of hand-painted blue-and-white ceramic tile panels showing one small winter moment of a person getting warm. The whole scene is cobalt brushwork on white glaze, and the only warm colour, a small touch of orange glaze, goes to the warm thing.</p>
<p><a href="styles/small-heat/style.json"><strong>Open style.json</strong></a> · <a href="docs/copy-prompts/small-heat.md">Copy Prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/small-heat/">Web page</a> · <a href="styles/small-heat">Folder</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/honest-samplers"><img src="assets/thumbs/honest-samplers-16x9.jpg" alt="Honest Samplers preview"></a>
<h3>Honest Samplers</h3>
<p>Photographs of hand-embroidered linen samplers in the manner of an old family motto sampler, except the motto is an honest modern excuse. One small stitched motif, a two-line motto in backstitch capitals, a border of tiny crosses, four thread colours.</p>
<p><a href="styles/honest-samplers/style.json"><strong>Open style.json</strong></a> · <a href="docs/copy-prompts/honest-samplers.md">Copy Prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/honest-samplers/">Web page</a> · <a href="styles/honest-samplers">Folder</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="styles/winter-mornings"><img src="assets/thumbs/winter-mornings-16x9.jpg" alt="Winter Mornings preview"></a>
<h3>Winter Mornings</h3>
<p>Three-ink risograph posters about dark winter mornings: one small sleepy person in tomato red and the single thing that rules their morning drawn as one gigantic flat cobalt object, with a tiny two-line label giving the thing and the time.</p>
<p><a href="styles/winter-mornings/style.json"><strong>Open style.json</strong></a> · <a href="docs/copy-prompts/winter-mornings.md">Copy Prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/winter-mornings/">Web page</a> · <a href="styles/winter-mornings">Folder</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/cold-hands"><img src="assets/thumbs/cold-hands-16x9.jpg" alt="Cold Hands preview"></a>
<h3>Cold Hands</h3>
<p>Editorial character posters about how people keep their hands warm in winter. The hands, forearms or sleeves are drawn enormous and the person stays small, in hot pink, cobalt and emerald on off-white paper, with one small black caption.</p>
<p><a href="styles/cold-hands/style.json"><strong>Open style.json</strong></a> · <a href="docs/copy-prompts/cold-hands.md">Copy Prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/cold-hands/">Web page</a> · <a href="styles/cold-hands">Folder</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/hot-cold-figure-ground"><img src="assets/thumbs/hot-cold-figure-ground-16x9.jpg" alt="Hot Cold Figure-Ground preview"></a>
<h3>Hot Cold Figure-Ground</h3>
<p>One warm everyday object drawn as a flat orange-red silhouette; the pale background left inside or between its parts reads as a second, cold object. Two colours, one contradiction, nothing else.</p>
<p><a href="styles/hot-cold-figure-ground/style.json"><strong>Open style.json</strong></a> · <a href="docs/copy-prompts/hot-cold-figure-ground.md">Copy Prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/hot-cold-figure-ground/">Web page</a> · <a href="styles/hot-cold-figure-ground">Folder</a></p>
</td>
</tr>
</table>
<!-- END GENERATED: featured -->

## Package Shape

```text
styles/<style-slug>/
  style.json          # Machine-readable prompt template
  preview-16x9.jpg    # Landscape preview
  preview-9x16.jpg    # Portrait preview
```

## style.json v2.1 / v2.2

Every `style.json` is self-contained: copy the whole file into your LLM, then provide values for the variables declared in `environment_variables` or edit one of the `examples[*].values` cases.

- `prompt_template` is the reusable style prompt with `{VARIABLE}` placeholders.
- `environment_variables` declares every placeholder the template can use.
- Newer styles set `"schema_version": "2.2"` and declare only the variables their template uses (for example `SUBJECT`, `MAIN_TEXT`, `DESIGN_DIRECTION`); older v2.1 styles use the ten standard variables.
- `examples` contains ready-to-edit cases; each case stores only `case_name` and `values`.
- `style_fidelity_anchors` and `source_content_to_avoid` tell the model what to preserve and what not to copy.
- `negative_prompt` keeps watermarks, logos, direct source recreations, and off-style outputs away.

Rendered prompts such as `prompt_9x16`, `prompt_16x9`, or `full_prompt` are intentionally not stored. They are derived at generation time from `prompt_template` plus chosen values, so the JSON stays compact and does not drift.

Validate the library with:

```bash
python3 scripts/validate-style-json.py .
```


## All Styles

<!-- BEGIN GENERATED: all-styles (generated by scripts/generate-readme.py from data/catalog.json; do not edit by hand) -->
The newest styles in each category, then every style by name. To see all 359 with previews and search, open the [online gallery](https://prompts.vigocreativeai.com/site/). For full descriptions and all file links, see [docs/CATALOG.md](docs/CATALOG.md).

<!-- HTML table used for rich image+link cells -->

### Photo + Doodle

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/thread-bloom"><img src="assets/thumbs/thread-bloom-16x9.jpg" alt="Thread Bloom preview"></a>
<p><strong><a href="styles/thread-bloom">Thread Bloom</a></strong><br>
<em>Arthouse film key art: black-and-white portrait photos hand-embroidered with scribbly multicolour thread flowers on a flat cobalt field with a vermilion condensed-serif title.</em><br>
<a href="styles/thread-bloom/style.json">style.json</a> · <a href="docs/copy-prompts/thread-bloom.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/thread-bloom/">Web page</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/roughhouse-pop-h3"><img src="assets/thumbs/roughhouse-pop-h3-16x9.jpg" alt="Roughhouse Pop H3 preview"></a>
<p><strong><a href="styles/roughhouse-pop-h3">Roughhouse Pop H3</a></strong><br>
<em>Loud adult movement campaign mixing colour-band type, monochrome photo cutouts, body-entangled flat doodles and serif lettering hijacked by neon scribbles.</em><br>
<a href="styles/roughhouse-pop-h3/style.json">style.json</a> · <a href="docs/copy-prompts/roughhouse-pop-h3.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/roughhouse-pop-h3/">Web page</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/sky-blue-lucky-tag-doodle-poster-style"><img src="assets/thumbs/sky-blue-lucky-tag-doodle-poster-style-16x9.jpg" alt="Sky Blue Lucky Tag Doodle Poster Style preview"></a>
<p><strong><a href="styles/sky-blue-lucky-tag-doodle-poster-style">Sky Blue Lucky Tag Doodle Poster Style</a></strong><br>
<em>Sky-blue doodle posters with chunky white type, a hanging lucky-tag plaque, thick black outlines, and one big playful mascot.</em><br>
<a href="styles/sky-blue-lucky-tag-doodle-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/sky-blue-lucky-tag-doodle-poster-style.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/sky-blue-lucky-tag-doodle-poster-style/">Web page</a></p>
</td>
</tr>
</table>

<details>
<summary>All 22 Photo + Doodle styles</summary>

- <a id="giant-visitors"></a>[Giant Visitors](https://prompts.vigocreativeai.com/site/styles/giant-visitors/) · [style.json](styles/giant-visitors/style.json)
- <a id="thread-bloom"></a>[Thread Bloom](https://prompts.vigocreativeai.com/site/styles/thread-bloom/) · [style.json](styles/thread-bloom/style.json)
- <a id="roughhouse-pop-h3"></a>[Roughhouse Pop H3](https://prompts.vigocreativeai.com/site/styles/roughhouse-pop-h3/) · [style.json](styles/roughhouse-pop-h3/style.json)
- <a id="sky-blue-lucky-tag-doodle-poster-style"></a>[Sky Blue Lucky Tag Doodle Poster Style](https://prompts.vigocreativeai.com/site/styles/sky-blue-lucky-tag-doodle-poster-style/) · [style.json](styles/sky-blue-lucky-tag-doodle-poster-style/style.json)
- <a id="loose-scribble-riso-print-style"></a>[Loose Scribble Riso Print Style](https://prompts.vigocreativeai.com/site/styles/loose-scribble-riso-print-style/) · [style.json](styles/loose-scribble-riso-print-style/style.json)
- <a id="scarlet-block-cutout-doodle-book-cover-style"></a>[Scarlet Block Cutout Doodle Book Cover Style](https://prompts.vigocreativeai.com/site/styles/scarlet-block-cutout-doodle-book-cover-style/) · [style.json](styles/scarlet-block-cutout-doodle-book-cover-style/style.json)
- <a id="naive-marker-quote-card-style"></a>[Naive Marker Quote Card Style](https://prompts.vigocreativeai.com/site/styles/naive-marker-quote-card-style/) · [style.json](styles/naive-marker-quote-card-style/style.json)
- <a id="sky-blue-home-life-doodle-poster-style"></a>[Sky Blue Home Life Doodle Poster Style](https://prompts.vigocreativeai.com/site/styles/sky-blue-home-life-doodle-poster-style/) · [style.json](styles/sky-blue-home-life-doodle-poster-style/style.json)
- <a id="playful-marker-grounding-poster-style"></a>[Playful Marker Grounding Poster Style](https://prompts.vigocreativeai.com/site/styles/playful-marker-grounding-poster-style/) · [style.json](styles/playful-marker-grounding-poster-style/style.json)
- <a id="rough-marker-monster-poster-style"></a>[Rough Marker Monster Poster Style](https://prompts.vigocreativeai.com/site/styles/rough-marker-monster-poster-style/) · [style.json](styles/rough-marker-monster-poster-style/style.json)
- <a id="fantasy-scribble-mascot-poster-style"></a>[Fantasy Scribble Mascot Poster Style](https://prompts.vigocreativeai.com/site/styles/fantasy-scribble-mascot-poster-style/) · [style.json](styles/fantasy-scribble-mascot-poster-style/style.json)
- <a id="crayon-catalog-doodle-poster-style"></a>[Crayon Catalog Doodle Poster Style](https://prompts.vigocreativeai.com/site/styles/crayon-catalog-doodle-poster-style/) · [style.json](styles/crayon-catalog-doodle-poster-style/style.json)
- <a id="kinetic-geometric-doodle-cutouts"></a>[Kinetic Geometric Doodle Cutouts](https://prompts.vigocreativeai.com/site/styles/kinetic-geometric-doodle-cutouts/) · [style.json](styles/kinetic-geometric-doodle-cutouts/style.json)
- <a id="neon-outdoor-diary-longform-collage-style"></a>[Neon Outdoor Diary Longform Collage Style](https://prompts.vigocreativeai.com/site/styles/neon-outdoor-diary-longform-collage-style/) · [style.json](styles/neon-outdoor-diary-longform-collage-style/style.json)
- <a id="rough-ink-music-doodle-poster-style"></a>[Rough Ink Music Doodle Poster Style](https://prompts.vigocreativeai.com/site/styles/rough-ink-music-doodle-poster-style/) · [style.json](styles/rough-ink-music-doodle-poster-style/style.json)
- <a id="naive-marker-psa-poster-style"></a>[Naive Marker PSA Poster Style](https://prompts.vigocreativeai.com/site/styles/naive-marker-psa-poster-style/) · [style.json](styles/naive-marker-psa-poster-style/style.json)
- <a id="cozy-bedroom-doodle-companion-snapshot-style"></a>[Cozy Bedroom Doodle Companion Snapshot Style](https://prompts.vigocreativeai.com/site/styles/cozy-bedroom-doodle-companion-snapshot-style/) · [style.json](styles/cozy-bedroom-doodle-companion-snapshot-style/style.json)
- <a id="rough-animation-pet-sketch-storyboard-style"></a>[Rough Animation Pet Sketch Storyboard Style](https://prompts.vigocreativeai.com/site/styles/rough-animation-pet-sketch-storyboard-style/) · [style.json](styles/rough-animation-pet-sketch-storyboard-style/style.json)
- <a id="playful-mascot-doodle-snapshot-style"></a>[Playful Mascot Doodle Snapshot Style](https://prompts.vigocreativeai.com/site/styles/playful-mascot-doodle-snapshot-style/) · [style.json](styles/playful-mascot-doodle-snapshot-style/style.json)
- <a id="gothic-cat-doodle-photo-collage-style"></a>[Gothic Cat Doodle Photo Collage Style](https://prompts.vigocreativeai.com/site/styles/gothic-cat-doodle-photo-collage-style/) · [style.json](styles/gothic-cat-doodle-photo-collage-style/style.json)
- <a id="neon-doodle-gallery-snapshot-style"></a>[Neon Doodle Gallery Snapshot](https://prompts.vigocreativeai.com/site/styles/neon-doodle-gallery-snapshot-style/) · [style.json](styles/neon-doodle-gallery-snapshot-style/style.json)
- <a id="orange-brush-mascot-action-poster-style"></a>[Orange Brush Mascot Action Poster Style](https://prompts.vigocreativeai.com/site/styles/orange-brush-mascot-action-poster-style/) · [style.json](styles/orange-brush-mascot-action-poster-style/style.json)

</details>

### Zine + Collage

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/pastel-pulp-triptych-action-poster-style"><img src="assets/thumbs/pastel-pulp-triptych-action-poster-style-16x9.jpg" alt="Pastel Pulp Triptych Action Poster Style preview"></a>
<p><strong><a href="styles/pastel-pulp-triptych-action-poster-style">Pastel Pulp Triptych Action Poster Style</a></strong><br>
<em>Retro comic poster with overlapping panels, extreme close-ups, a full-body action beat, pastel cyan-pink-mustard blocking, heavy ink contours and distressed screenprint texture.</em><br>
<a href="styles/pastel-pulp-triptych-action-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/pastel-pulp-triptych-action-poster-style.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/pastel-pulp-triptych-action-poster-style/">Web page</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/riot-ink-screenprint-collage"><img src="assets/thumbs/riot-ink-screenprint-collage-16x9.jpg" alt="Riot Ink Screenprint Collage preview"></a>
<p><strong><a href="styles/riot-ink-screenprint-collage">Riot Ink Screenprint Collage</a></strong><br>
<em>Punk-zine poster with an oversized thresholded photo hero, carbon-black, acid-yellow, scarlet and cream spot inks, a monumental lower headline band and hand-painted screenprint distress.</em><br>
<a href="styles/riot-ink-screenprint-collage/style.json">style.json</a> · <a href="docs/copy-prompts/riot-ink-screenprint-collage.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/riot-ink-screenprint-collage/">Web page</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/acid-yellow-monument-punk-collage-style"><img src="assets/thumbs/acid-yellow-monument-punk-collage-style-16x9.jpg" alt="Acid Yellow Monument Punk Collage preview"></a>
<p><strong><a href="styles/acid-yellow-monument-punk-collage-style">Acid Yellow Monument Punk Collage</a></strong><br>
<em>Dense underground-editorial poster with a monumental monochrome cutout, one horizontal photo splice, acid-yellow type attacks, technical micrographics and rough photocopy grain.</em><br>
<a href="styles/acid-yellow-monument-punk-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/acid-yellow-monument-punk-collage-style.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/acid-yellow-monument-punk-collage-style/">Web page</a></p>
</td>
</tr>
</table>

<details>
<summary>All 33 Zine + Collage styles</summary>

- <a id="pastel-pulp-triptych-action-poster-style"></a>[Pastel Pulp Triptych Action Poster Style](https://prompts.vigocreativeai.com/site/styles/pastel-pulp-triptych-action-poster-style/) · [style.json](styles/pastel-pulp-triptych-action-poster-style/style.json)
- <a id="riot-ink-screenprint-collage"></a>[Riot Ink Screenprint Collage](https://prompts.vigocreativeai.com/site/styles/riot-ink-screenprint-collage/) · [style.json](styles/riot-ink-screenprint-collage/style.json)
- <a id="acid-yellow-monument-punk-collage-style"></a>[Acid Yellow Monument Punk Collage](https://prompts.vigocreativeai.com/site/styles/acid-yellow-monument-punk-collage-style/) · [style.json](styles/acid-yellow-monument-punk-collage-style/style.json)
- <a id="grainy-ui-polaroid-lookbook-style"></a>[Grainy UI Polaroid Lookbook Style](https://prompts.vigocreativeai.com/site/styles/grainy-ui-polaroid-lookbook-style/) · [style.json](styles/grainy-ui-polaroid-lookbook-style/style.json)
- <a id="y2k-fisheye-ui-scribble-collage-style"></a>[Y2K Fisheye UI Scribble Collage Style](https://prompts.vigocreativeai.com/site/styles/y2k-fisheye-ui-scribble-collage-style/) · [style.json](styles/y2k-fisheye-ui-scribble-collage-style/style.json)
- <a id="blue-photocopy-sticker-zine-poster-style"></a>[Blue Photocopy Sticker Zine Poster](https://prompts.vigocreativeai.com/site/styles/blue-photocopy-sticker-zine-poster-style/) · [style.json](styles/blue-photocopy-sticker-zine-poster-style/style.json)
- <a id="scarlet-cloth-marker-flyer-style"></a>[Scarlet Cloth Marker Flyer Style](https://prompts.vigocreativeai.com/site/styles/scarlet-cloth-marker-flyer-style/) · [style.json](styles/scarlet-cloth-marker-flyer-style/style.json)
- <a id="shaggy-burst-ransom-collage-style"></a>[Shaggy Burst Ransom Collage](https://prompts.vigocreativeai.com/site/styles/shaggy-burst-ransom-collage-style/) · [style.json](styles/shaggy-burst-ransom-collage-style/style.json)
- <a id="hot-pink-manga-panel-action-cover-style"></a>[Hot Pink Manga Panel Cute Action Cover Style](https://prompts.vigocreativeai.com/site/styles/hot-pink-manga-panel-action-cover-style/) · [style.json](styles/hot-pink-manga-panel-action-cover-style/style.json)
- <a id="dark-polaroid-social-card-collage-style"></a>[Dark Polaroid Social Card Collage Style](https://prompts.vigocreativeai.com/site/styles/dark-polaroid-social-card-collage-style/) · [style.json](styles/dark-polaroid-social-card-collage-style/style.json)
- <a id="blue-ink-riso-photo-collage-style"></a>[Blue Ink Riso Photo Collage Style](https://prompts.vigocreativeai.com/site/styles/blue-ink-riso-photo-collage-style/) · [style.json](styles/blue-ink-riso-photo-collage-style/style.json)
- <a id="neon-lime-doodle-photo-collage-poster-style"></a>[Neon Lime Doodle Photo Collage Poster Style](https://prompts.vigocreativeai.com/site/styles/neon-lime-doodle-photo-collage-poster-style/) · [style.json](styles/neon-lime-doodle-photo-collage-poster-style/style.json)
- <a id="fisheye-desktop-zine"></a>[Fisheye Desktop Zine](https://prompts.vigocreativeai.com/site/styles/fisheye-desktop-zine/) · [style.json](styles/fisheye-desktop-zine/style.json)
- <a id="acid-jolt-photo-collage"></a>[Acid Jolt Portrait Collage](https://prompts.vigocreativeai.com/site/styles/acid-jolt-photo-collage/) · [style.json](styles/acid-jolt-photo-collage/style.json)
- <a id="memory-fragment-portrait"></a>[Memory Fragment Portrait](https://prompts.vigocreativeai.com/site/styles/memory-fragment-portrait/) · [style.json](styles/memory-fragment-portrait/style.json)
- <a id="halftone-chroma-fragment-editorial"></a>[Halftone Chroma Fragment Editorial](https://prompts.vigocreativeai.com/site/styles/halftone-chroma-fragment-editorial/) · [style.json](styles/halftone-chroma-fragment-editorial/style.json)
- <a id="grainy-envelope-flyer-collage"></a>[Grainy Envelope Flyer Collage](https://prompts.vigocreativeai.com/site/styles/grainy-envelope-flyer-collage/) · [style.json](styles/grainy-envelope-flyer-collage/style.json)
- <a id="retro-pop-sticker-cutout"></a>[Retro Pop Sticker Cutout](https://prompts.vigocreativeai.com/site/styles/retro-pop-sticker-cutout/) · [style.json](styles/retro-pop-sticker-cutout/style.json)
- <a id="burnt-orange-halftone-hero-collage"></a>[Burnt Orange Halftone Hero Collage](https://prompts.vigocreativeai.com/site/styles/burnt-orange-halftone-hero-collage/) · [style.json](styles/burnt-orange-halftone-hero-collage/style.json)
- <a id="surreal-megatype-dossier-collage"></a>[Surreal Megatype Dossier Collage](https://prompts.vigocreativeai.com/site/styles/surreal-megatype-dossier-collage/) · [style.json](styles/surreal-megatype-dossier-collage/style.json)
- <a id="urban-photo-ink-beast-collage-style"></a>[Urban Photo Ink Beast Collage Style](https://prompts.vigocreativeai.com/site/styles/urban-photo-ink-beast-collage-style/) · [style.json](styles/urban-photo-ink-beast-collage-style/style.json)
- <a id="xerox-neon-editorial-collage-style"></a>[Xerox Neon Editorial Collage](https://prompts.vigocreativeai.com/site/styles/xerox-neon-editorial-collage-style/) · [style.json](styles/xerox-neon-editorial-collage-style/style.json)
- <a id="y2k-streetwear-sticker-collage-style"></a>[Y2K Streetwear Sticker Collage Style](https://prompts.vigocreativeai.com/site/styles/y2k-streetwear-sticker-collage-style/) · [style.json](styles/y2k-streetwear-sticker-collage-style/style.json)
- <a id="red-yellow-grunge-skate-cover-style"></a>[Red Yellow Grunge Skate Cover Style](https://prompts.vigocreativeai.com/site/styles/red-yellow-grunge-skate-cover-style/) · [style.json](styles/red-yellow-grunge-skate-cover-style/style.json)
- <a id="monochrome-xerox-sports-dossier"></a>[Monochrome Xerox Sports Dossier](https://prompts.vigocreativeai.com/site/styles/monochrome-xerox-sports-dossier/) · [style.json](styles/monochrome-xerox-sports-dossier/style.json)
- <a id="kinetic-editorial-photo-collage-style"></a>[Kinetic Editorial Photo Collage](https://prompts.vigocreativeai.com/site/styles/kinetic-editorial-photo-collage-style/) · [style.json](styles/kinetic-editorial-photo-collage-style/style.json)
- <a id="school-grid-paper-cutout-poster"></a>[School Grid Paper Cutout Poster](https://prompts.vigocreativeai.com/site/styles/school-grid-paper-cutout-poster/) · [style.json](styles/school-grid-paper-cutout-poster/style.json)
- <a id="blue-halftone-ransom-zine-poster-style"></a>[Blue Halftone Ransom Zine Poster Style](https://prompts.vigocreativeai.com/site/styles/blue-halftone-ransom-zine-poster-style/) · [style.json](styles/blue-halftone-ransom-zine-poster-style/style.json)
- <a id="y2k-mirror-ui-scribble-collage-style"></a>[Y2K Mirror UI Scribble Collage Style](https://prompts.vigocreativeai.com/site/styles/y2k-mirror-ui-scribble-collage-style/) · [style.json](styles/y2k-mirror-ui-scribble-collage-style/style.json)
- <a id="teenage-skate-scribble-screenprint-poster-style"></a>[Teenage Skate Scribble Screenprint Poster Style](https://prompts.vigocreativeai.com/site/styles/teenage-skate-scribble-screenprint-poster-style/) · [style.json](styles/teenage-skate-scribble-screenprint-poster-style/style.json)
- <a id="analog-sticker-diary-portrait-poster-style"></a>[Analog Sticker Diary Portrait Poster Style](https://prompts.vigocreativeai.com/site/styles/analog-sticker-diary-portrait-poster-style/) · [style.json](styles/analog-sticker-diary-portrait-poster-style/style.json)
- <a id="k-pop-apocalypse-ransom-zine-style"></a>[K-Pop Apocalypse Ransom Zine Style](https://prompts.vigocreativeai.com/site/styles/k-pop-apocalypse-ransom-zine-style/) · [style.json](styles/k-pop-apocalypse-ransom-zine-style/style.json)
- <a id="y2k-grunge-hiphop-cutout-poster-style"></a>[Y2K Grunge Hip-Hop Cutout Poster Style](https://prompts.vigocreativeai.com/site/styles/y2k-grunge-hiphop-cutout-poster-style/) · [style.json](styles/y2k-grunge-hiphop-cutout-poster-style/style.json)

</details>

### Type Posters

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/small-avoidances"><img src="assets/thumbs/small-avoidances-16x9.jpg" alt="I'll Reply Later preview"></a>
<p><strong><a href="styles/small-avoidances">I'll Reply Later</a></strong><br>
<em>Funny three-ink risograph posters of small avoidances: a deadpan person busies themselves while the thing they avoid looms as one gigantic cobalt shape.</em><br>
<a href="styles/small-avoidances/style.json">style.json</a> · <a href="docs/copy-prompts/small-avoidances.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/small-avoidances/">Web page</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/pocket-worlds"><img src="assets/thumbs/pocket-worlds-16x9.jpg" alt="Pocket Worlds preview"></a>
<p><strong><a href="styles/pocket-worlds">Pocket Worlds</a></strong><br>
<em>Witty three-ink risograph posters: an ordinary fridge, bag, drawer or pocket drawn huge in flat teal opens onto a full-colour miniature landscape with one tiny resting person.</em><br>
<a href="styles/pocket-worlds/style.json">style.json</a> · <a href="docs/copy-prompts/pocket-worlds.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/pocket-worlds/">Web page</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/december-moods"><img src="assets/thumbs/december-moods-16x9.jpg" alt="December Moods preview"></a>
<p><strong><a href="styles/december-moods">December Moods</a></strong><br>
<em>Geometric colour-block character posters of December moods: the sense organ behind each mood is drawn largest, in hot pink, cobalt and emerald with one small black caption.</em><br>
<a href="styles/december-moods/style.json">style.json</a> · <a href="docs/copy-prompts/december-moods.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/december-moods/">Web page</a></p>
</td>
</tr>
</table>

<details>
<summary>All 171 Type Posters styles</summary>

- <a id="honest-samplers"></a>[Honest Samplers](https://prompts.vigocreativeai.com/site/styles/honest-samplers/) · [style.json](styles/honest-samplers/style.json)
- <a id="winter-mornings"></a>[Winter Mornings](https://prompts.vigocreativeai.com/site/styles/winter-mornings/) · [style.json](styles/winter-mornings/style.json)
- <a id="cold-hands"></a>[Cold Hands](https://prompts.vigocreativeai.com/site/styles/cold-hands/) · [style.json](styles/cold-hands/style.json)
- <a id="small-avoidances"></a>[I'll Reply Later](https://prompts.vigocreativeai.com/site/styles/small-avoidances/) · [style.json](styles/small-avoidances/style.json)
- <a id="pocket-worlds"></a>[Pocket Worlds](https://prompts.vigocreativeai.com/site/styles/pocket-worlds/) · [style.json](styles/pocket-worlds/style.json)
- <a id="december-moods"></a>[December Moods](https://prompts.vigocreativeai.com/site/styles/december-moods/) · [style.json](styles/december-moods/style.json)
- <a id="december-oversized"></a>[December Oversized](https://prompts.vigocreativeai.com/site/styles/december-oversized/) · [style.json](styles/december-oversized/style.json)
- <a id="small-comforts"></a>[Small Comforts](https://prompts.vigocreativeai.com/site/styles/small-comforts/) · [style.json](styles/small-comforts/style.json)
- <a id="said-vs-did"></a>[Said vs. Did](https://prompts.vigocreativeai.com/site/styles/said-vs-did/) · [style.json](styles/said-vs-did/style.json)
- <a id="december-oversized-2"></a>[December Oversized 2](https://prompts.vigocreativeai.com/site/styles/december-oversized-2/) · [style.json](styles/december-oversized-2/style.json)
- <a id="on-my-way"></a>[On My Way](https://prompts.vigocreativeai.com/site/styles/on-my-way/) · [style.json](styles/on-my-way/style.json)
- <a id="honest-shadows"></a>[Honest Shadows](https://prompts.vigocreativeai.com/site/styles/honest-shadows/) · [style.json](styles/honest-shadows/style.json)
- <a id="loudmouth-gig-ink-h3"></a>[Loudmouth Gig Ink H3](https://prompts.vigocreativeai.com/site/styles/loudmouth-gig-ink-h3/) · [style.json](styles/loudmouth-gig-ink-h3/style.json)
- <a id="scarlet-ink-operative-dossiers"></a>[Scarlet Ink Operative Dossiers](https://prompts.vigocreativeai.com/site/styles/scarlet-ink-operative-dossiers/) · [style.json](styles/scarlet-ink-operative-dossiers/style.json)
- <a id="quiet-vector-operatives"></a>[Quiet Vector Operatives](https://prompts.vigocreativeai.com/site/styles/quiet-vector-operatives/) · [style.json](styles/quiet-vector-operatives/style.json)
- <a id="signal-rupture-dossier"></a>[Signal Rupture Dossier](https://prompts.vigocreativeai.com/site/styles/signal-rupture-dossier/) · [style.json](styles/signal-rupture-dossier/style.json)
- <a id="scarlet-diagonal-character"></a>[Scarlet Diagonal Character](https://prompts.vigocreativeai.com/site/styles/scarlet-diagonal-character/) · [style.json](styles/scarlet-diagonal-character/style.json)
- <a id="vermilion-marker-folk"></a><a id="vermilion-marker-folk-part-02"></a>[Vermilion Marker Folk](https://prompts.vigocreativeai.com/site/styles/vermilion-marker-folk/) · [style.json](styles/vermilion-marker-folk/style.json) · [Part 2](https://prompts.vigocreativeai.com/site/styles/vermilion-marker-folk-part-02/)
- <a id="velocity-type-sport"></a><a id="velocity-type-sport-part-02"></a><a id="velocity-type-sport-part-03"></a><a id="velocity-type-sport-part-04"></a><a id="velocity-type-sport-part-05"></a><a id="velocity-type-sport-part-06"></a><a id="velocity-type-sport-part-07"></a><a id="velocity-type-sport-part-08"></a><a id="velocity-type-sport-part-09"></a><a id="velocity-type-sport-part-10"></a><a id="velocity-type-sport-part-11"></a>[Velocity Type Sport](https://prompts.vigocreativeai.com/site/styles/velocity-type-sport/) · [style.json](styles/velocity-type-sport/style.json) · [Part 2](https://prompts.vigocreativeai.com/site/styles/velocity-type-sport-part-02/), [Part 3](https://prompts.vigocreativeai.com/site/styles/velocity-type-sport-part-03/), [Part 4](https://prompts.vigocreativeai.com/site/styles/velocity-type-sport-part-04/), [Part 5](https://prompts.vigocreativeai.com/site/styles/velocity-type-sport-part-05/), [Part 6](https://prompts.vigocreativeai.com/site/styles/velocity-type-sport-part-06/), [Part 7](https://prompts.vigocreativeai.com/site/styles/velocity-type-sport-part-07/), [Part 8](https://prompts.vigocreativeai.com/site/styles/velocity-type-sport-part-08/), [Part 9](https://prompts.vigocreativeai.com/site/styles/velocity-type-sport-part-09/), [Part 10](https://prompts.vigocreativeai.com/site/styles/velocity-type-sport-part-10/), [Part 11](https://prompts.vigocreativeai.com/site/styles/velocity-type-sport-part-11/)
- <a id="chromatic-gesture-characters"></a><a id="chromatic-gesture-characters-part-02"></a><a id="chromatic-gesture-characters-part-03"></a><a id="chromatic-gesture-characters-part-04"></a><a id="chromatic-gesture-characters-part-05"></a><a id="chromatic-gesture-characters-part-06"></a><a id="chromatic-gesture-characters-part-07"></a><a id="chromatic-gesture-characters-part-08"></a><a id="chromatic-gesture-characters-part-09"></a><a id="chromatic-gesture-characters-part-10"></a><a id="chromatic-gesture-characters-part-11"></a><a id="chromatic-gesture-characters-part-12"></a><a id="chromatic-gesture-characters-part-13"></a><a id="chromatic-gesture-characters-part-14"></a><a id="chromatic-gesture-characters-part-15"></a><a id="chromatic-gesture-characters-part-16"></a><a id="chromatic-gesture-characters-part-17"></a><a id="chromatic-gesture-characters-part-18"></a><a id="chromatic-gesture-characters-part-19"></a><a id="chromatic-gesture-characters-part-20"></a><a id="chromatic-gesture-characters-part-21"></a><a id="chromatic-gesture-characters-part-22"></a><a id="chromatic-gesture-characters-part-23"></a><a id="chromatic-gesture-characters-part-24"></a><a id="chromatic-gesture-characters-part-25"></a><a id="chromatic-gesture-characters-part-26"></a><a id="chromatic-gesture-characters-part-27"></a><a id="chromatic-gesture-characters-part-28"></a><a id="chromatic-gesture-characters-part-29"></a><a id="chromatic-gesture-characters-part-30"></a><a id="chromatic-gesture-characters-part-31"></a><a id="chromatic-gesture-characters-part-32"></a><a id="chromatic-gesture-characters-part-33"></a><a id="chromatic-gesture-characters-part-34"></a><a id="chromatic-gesture-characters-part-35"></a>[Chromatic Gesture Characters](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters/) · [style.json](styles/chromatic-gesture-characters/style.json) · [Part 2](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-02/), [Part 3](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-03/), [Part 4](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-04/), [Part 5](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-05/), [Part 6](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-06/), [Part 7](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-07/), [Part 8](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-08/), [Part 9](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-09/), [Part 10](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-10/), [Part 11](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-11/), [Part 12](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-12/), [Part 13](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-13/), [Part 14](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-14/), [Part 15](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-15/), [Part 16](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-16/), [Part 17](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-17/), [Part 18](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-18/), [Part 19](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-19/), [Part 20](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-20/), [Part 21](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-21/), [Part 22](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-22/), [Part 23](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-23/), [Part 24](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-24/), [Part 25](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-25/), [Part 26](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-26/), [Part 27](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-27/), [Part 28](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-28/), [Part 29](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-29/), [Part 30](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-30/), [Part 31](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-31/), [Part 32](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-32/), [Part 33](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-33/), [Part 34](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-34/), [Part 35](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-35/)
- <a id="chromatic-gesture-characters-part-27-set-02"></a>[Chromatic Gesture Characters — Part 27 Set 02](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-27-set-02/) · [style.json](styles/chromatic-gesture-characters-part-27-set-02/style.json)
- <a id="chromatic-gesture-characters-part-32-set-02"></a><a id="chromatic-gesture-characters-part-32-set-03"></a>[Chromatic Gesture Characters — Part 32 Set 02](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-32-set-02/) · [style.json](styles/chromatic-gesture-characters-part-32-set-02/style.json) · [Set 3](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-32-set-03/)
- <a id="chromatic-gesture-characters-part-33-set-02"></a>[Chromatic Gesture Characters Part 33 Set 02 — Ordinary Things Unexpected Possibilities](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-33-set-02/) · [style.json](styles/chromatic-gesture-characters-part-33-set-02/style.json)
- <a id="chromatic-gesture-characters-part-36-set-02"></a>[Chromatic Gesture Characters Part36 Set02 — Inside Out](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-36-set-02/) · [style.json](styles/chromatic-gesture-characters-part-36-set-02/style.json)
- <a id="chromatic-gesture-characters-part-36-set-03"></a>[Chromatic Gesture Characters Part36 Set03 — Beyond the Frame](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-36-set-03/) · [style.json](styles/chromatic-gesture-characters-part-36-set-03/style.json)
- <a id="chromatic-gesture-characters-part-36-set-04"></a>[Chromatic Gesture Characters Part36 Set04 — Small Rebellions](https://prompts.vigocreativeai.com/site/styles/chromatic-gesture-characters-part-36-set-04/) · [style.json](styles/chromatic-gesture-characters-part-36-set-04/style.json)
- <a id="chromatic-halftone-haze"></a><a id="chromatic-halftone-haze-set-02"></a><a id="chromatic-halftone-haze-set-03"></a><a id="chromatic-halftone-haze-set-04"></a><a id="chromatic-halftone-haze-set-05"></a><a id="chromatic-halftone-haze-set-06"></a><a id="chromatic-halftone-haze-set-07"></a><a id="chromatic-halftone-haze-set-08"></a><a id="chromatic-halftone-haze-set-09"></a>[Chromatic Halftone Haze](https://prompts.vigocreativeai.com/site/styles/chromatic-halftone-haze/) · [style.json](styles/chromatic-halftone-haze/style.json) · [Set 2](https://prompts.vigocreativeai.com/site/styles/chromatic-halftone-haze-set-02/), [Set 3](https://prompts.vigocreativeai.com/site/styles/chromatic-halftone-haze-set-03/), [Set 4](https://prompts.vigocreativeai.com/site/styles/chromatic-halftone-haze-set-04/), [Set 5](https://prompts.vigocreativeai.com/site/styles/chromatic-halftone-haze-set-05/), [Set 6](https://prompts.vigocreativeai.com/site/styles/chromatic-halftone-haze-set-06/), [Set 7](https://prompts.vigocreativeai.com/site/styles/chromatic-halftone-haze-set-07/), [Set 8](https://prompts.vigocreativeai.com/site/styles/chromatic-halftone-haze-set-08/), [Set 9](https://prompts.vigocreativeai.com/site/styles/chromatic-halftone-haze-set-09/)
- <a id="monumental-editorial-set-03"></a>[Monumental Editorial — Set 03](https://prompts.vigocreativeai.com/site/styles/monumental-editorial-set-03/) · [style.json](styles/monumental-editorial-set-03/style.json)
- <a id="cream-curve-editorial"></a><a id="cream-curve-editorial-set-02"></a>[Cream Curve Editorial](https://prompts.vigocreativeai.com/site/styles/cream-curve-editorial/) · [style.json](styles/cream-curve-editorial/style.json) · [Set 2](https://prompts.vigocreativeai.com/site/styles/cream-curve-editorial-set-02/)
- <a id="blurred-speed-megatype"></a>[Blurred Speed Megatype](https://prompts.vigocreativeai.com/site/styles/blurred-speed-megatype/) · [style.json](styles/blurred-speed-megatype/style.json)
- <a id="elastic-type-aperture"></a>[Elastic Type Aperture](https://prompts.vigocreativeai.com/site/styles/elastic-type-aperture/) · [style.json](styles/elastic-type-aperture/style.json)
- <a id="acid-serif-playground"></a>[Acid Serif Playground](https://prompts.vigocreativeai.com/site/styles/acid-serif-playground/) · [style.json](styles/acid-serif-playground/style.json)
- <a id="kinetic-ribbon-megatype"></a>[Kinetic Ribbon Megatype](https://prompts.vigocreativeai.com/site/styles/kinetic-ribbon-megatype/) · [style.json](styles/kinetic-ribbon-megatype/style.json)
- <a id="gilded-extrusion-athlete-type"></a>[Gilded Extrusion Athlete Type](https://prompts.vigocreativeai.com/site/styles/gilded-extrusion-athlete-type/) · [style.json](styles/gilded-extrusion-athlete-type/style.json)
- <a id="cyan-halftone-street-action"></a>[Cyan Halftone Street Action](https://prompts.vigocreativeai.com/site/styles/cyan-halftone-street-action/) · [style.json](styles/cyan-halftone-street-action/style.json)
- <a id="retro-grossout-pop-cartoon"></a>[Retro Gross-Out Pop Cartoon](https://prompts.vigocreativeai.com/site/styles/retro-grossout-pop-cartoon/) · [style.json](styles/retro-grossout-pop-cartoon/style.json)
- <a id="charcoal-volt-open-frame-photo-poster-style"></a>[Charcoal Volt Open-Frame Photo Poster Style](https://prompts.vigocreativeai.com/site/styles/charcoal-volt-open-frame-photo-poster-style/) · [style.json](styles/charcoal-volt-open-frame-photo-poster-style/style.json)
- <a id="violet-manga-character-dossier"></a>[Violet Manga Character Dossier](https://prompts.vigocreativeai.com/site/styles/violet-manga-character-dossier/) · [style.json](styles/violet-manga-character-dossier/style.json)
- <a id="noir-type-wall-statue-collage-style"></a>[Noir Type Wall Statue Collage Style](https://prompts.vigocreativeai.com/site/styles/noir-type-wall-statue-collage-style/) · [style.json](styles/noir-type-wall-statue-collage-style/style.json)
- <a id="navy-crimson-halftone-character-dossier-style"></a>[Navy Crimson Halftone Character Dossier](https://prompts.vigocreativeai.com/site/styles/navy-crimson-halftone-character-dossier-style/) · [style.json](styles/navy-crimson-halftone-character-dossier-style/style.json)
- <a id="neon-sky-fisheye-type-poster"></a>[Neon Sky Fisheye Type Poster](https://prompts.vigocreativeai.com/site/styles/neon-sky-fisheye-type-poster/) · [style.json](styles/neon-sky-fisheye-type-poster/style.json)
- <a id="neon-teal-crimson-manga-slice-poster"></a>[Neon Teal Crimson Manga Slice Poster](https://prompts.vigocreativeai.com/site/styles/neon-teal-crimson-manga-slice-poster/) · [style.json](styles/neon-teal-crimson-manga-slice-poster/style.json)
- <a id="hot-orange-doodle-type-poster-style"></a>[Hot Orange Doodle Type Poster Style](https://prompts.vigocreativeai.com/site/styles/hot-orange-doodle-type-poster-style/) · [style.json](styles/hot-orange-doodle-type-poster-style/style.json)
- <a id="acid-yellow-brush-comic-zine-style"></a>[Acid Yellow Brush Comic Zine](https://prompts.vigocreativeai.com/site/styles/acid-yellow-brush-comic-zine-style/) · [style.json](styles/acid-yellow-brush-comic-zine-style/style.json)
- <a id="cyan-motion-echo-type-poster-style"></a>[Cyan Motion Echo Type Poster Style](https://prompts.vigocreativeai.com/site/styles/cyan-motion-echo-type-poster-style/) · [style.json](styles/cyan-motion-echo-type-poster-style/style.json)
- <a id="mono-red-cutout-type-poster"></a>[Mono Red Cutout Type Poster](https://prompts.vigocreativeai.com/site/styles/mono-red-cutout-type-poster/) · [style.json](styles/mono-red-cutout-type-poster/style.json)
- <a id="scarlet-shard-photo-type-poster-style"></a>[Scarlet Shard Photo Type Poster Style](https://prompts.vigocreativeai.com/site/styles/scarlet-shard-photo-type-poster-style/) · [style.json](styles/scarlet-shard-photo-type-poster-style/style.json)
- <a id="acid-lime-cutout-zine-poster-style"></a>[Acid Lime Cutout Zine Poster Style](https://prompts.vigocreativeai.com/site/styles/acid-lime-cutout-zine-poster-style/) · [style.json](styles/acid-lime-cutout-zine-poster-style/style.json)
- <a id="electric-blue-arcade-screenprint-poster-style"></a>[Electric Blue Arcade Screenprint Poster Style](https://prompts.vigocreativeai.com/site/styles/electric-blue-arcade-screenprint-poster-style/) · [style.json](styles/electric-blue-arcade-screenprint-poster-style/style.json)
- <a id="mint-bold-line-doodle-poster-style"></a>[Mint Bold Line Doodle Poster Style](https://prompts.vigocreativeai.com/site/styles/mint-bold-line-doodle-poster-style/) · [style.json](styles/mint-bold-line-doodle-poster-style/style.json)
- <a id="red-perspective-type-canyon-style"></a>[Red Perspective Type Canyon Style](https://prompts.vigocreativeai.com/site/styles/red-perspective-type-canyon-style/) · [style.json](styles/red-perspective-type-canyon-style/style.json)
- <a id="neon-cutout-type-clash-poster-style"></a>[Neon Cutout Type Clash Poster Style](https://prompts.vigocreativeai.com/site/styles/neon-cutout-type-clash-poster-style/) · [style.json](styles/neon-cutout-type-clash-poster-style/style.json)
- <a id="cover-unit"></a>[Cover Unit](https://prompts.vigocreativeai.com/site/styles/cover-unit/) · [style.json](styles/cover-unit/style.json)
- <a id="paper-premiere"></a>[Paper Premiere](https://prompts.vigocreativeai.com/site/styles/paper-premiere/) · [style.json](styles/paper-premiere/style.json)
- <a id="cobalt-pals"></a>[Cobalt Pals](https://prompts.vigocreativeai.com/site/styles/cobalt-pals/) · [style.json](styles/cobalt-pals/style.json)
- <a id="paddock-pop"></a>[Paddock Pop](https://prompts.vigocreativeai.com/site/styles/paddock-pop/) · [style.json](styles/paddock-pop/style.json)
- <a id="soft-giants"></a>[Soft Giants](https://prompts.vigocreativeai.com/site/styles/soft-giants/) · [style.json](styles/soft-giants/style.json)
- <a id="acid-parallax"></a>[Acid Parallax](https://prompts.vigocreativeai.com/site/styles/acid-parallax/) · [style.json](styles/acid-parallax/style.json)
- <a id="acid-phase-operatives"></a>[Acid Phase Operatives](https://prompts.vigocreativeai.com/site/styles/acid-phase-operatives/) · [style.json](styles/acid-phase-operatives/style.json)
- <a id="oblique-interval"></a>[Oblique Interval](https://prompts.vigocreativeai.com/site/styles/oblique-interval/) · [style.json](styles/oblique-interval/style.json)
- <a id="nocturne-orbit-manga"></a>[Nocturne Orbit Manga](https://prompts.vigocreativeai.com/site/styles/nocturne-orbit-manga/) · [style.json](styles/nocturne-orbit-manga/style.json)
- <a id="toner-riot"></a>[Toner Riot](https://prompts.vigocreativeai.com/site/styles/toner-riot/) · [style.json](styles/toner-riot/style.json)
- <a id="jade-scarlet-panel-press"></a>[Jade Scarlet Panel Press](https://prompts.vigocreativeai.com/site/styles/jade-scarlet-panel-press/) · [style.json](styles/jade-scarlet-panel-press/style.json)
- <a id="sulphur-shift"></a>[Sulphur Shift](https://prompts.vigocreativeai.com/site/styles/sulphur-shift/) · [style.json](styles/sulphur-shift/style.json)
- <a id="ink-orbit-club"></a>[Ink Orbit Club](https://prompts.vigocreativeai.com/site/styles/ink-orbit-club/) · [style.json](styles/ink-orbit-club/style.json)
- <a id="vermilion-jade-halftone"></a>[Vermilion Jade Halftone](https://prompts.vigocreativeai.com/site/styles/vermilion-jade-halftone/) · [style.json](styles/vermilion-jade-halftone/style.json)
- <a id="scarlet-outline-monument"></a>[Scarlet Outline Monument](https://prompts.vigocreativeai.com/site/styles/scarlet-outline-monument/) · [style.json](styles/scarlet-outline-monument/style.json)
- <a id="orange-type-street-editorial"></a>[Orange Type Street Editorial](https://prompts.vigocreativeai.com/site/styles/orange-type-street-editorial/) · [style.json](styles/orange-type-street-editorial/style.json)
- <a id="everyday-riso"></a><a id="everyday-riso-part-02"></a><a id="everyday-riso-part-03"></a><a id="everyday-riso-part-04"></a>[Everyday Riso](https://prompts.vigocreativeai.com/site/styles/everyday-riso/) · [style.json](styles/everyday-riso/style.json) · [Part 2](https://prompts.vigocreativeai.com/site/styles/everyday-riso-part-02/), [Part 3](https://prompts.vigocreativeai.com/site/styles/everyday-riso-part-03/), [Part 4](https://prompts.vigocreativeai.com/site/styles/everyday-riso-part-04/)
- <a id="monumental-editorial-set-02"></a>[Monumental Editorial — Set 02](https://prompts.vigocreativeai.com/site/styles/monumental-editorial-set-02/) · [style.json](styles/monumental-editorial-set-02/style.json)
- <a id="monumental-sport-editorial"></a>[Monumental Sport Editorial](https://prompts.vigocreativeai.com/site/styles/monumental-sport-editorial/) · [style.json](styles/monumental-sport-editorial/style.json)
- <a id="chromatic-impact-athlete"></a>[Chromatic Impact Athlete](https://prompts.vigocreativeai.com/site/styles/chromatic-impact-athlete/) · [style.json](styles/chromatic-impact-athlete/style.json)
- <a id="ink-body-manifesto"></a>[Ink Body Manifesto](https://prompts.vigocreativeai.com/site/styles/ink-body-manifesto/) · [style.json](styles/ink-body-manifesto/style.json)
- <a id="acid-burst-motion-type"></a>[Acid Burst Motion Type](https://prompts.vigocreativeai.com/site/styles/acid-burst-motion-type/) · [style.json](styles/acid-burst-motion-type/style.json)
- <a id="cream-megatype-impact-editorial"></a>[Cream Megatype Impact Editorial](https://prompts.vigocreativeai.com/site/styles/cream-megatype-impact-editorial/) · [style.json](styles/cream-megatype-impact-editorial/style.json)
- <a id="skyward-condensed-action"></a>[Skyward Condensed Action](https://prompts.vigocreativeai.com/site/styles/skyward-condensed-action/) · [style.json](styles/skyward-condensed-action/style.json)
- <a id="color-pop-interlocked-marker-type"></a>[Color Pop Interlocked Marker Type](https://prompts.vigocreativeai.com/site/styles/color-pop-interlocked-marker-type/) · [style.json](styles/color-pop-interlocked-marker-type/style.json)
- <a id="tangerine-type-helix-fisheye"></a>[Sculptural Type Helix — Refined](https://prompts.vigocreativeai.com/site/styles/tangerine-type-helix-fisheye/) · [style.json](styles/tangerine-type-helix-fisheye/style.json)
- <a id="vermilion-folk-screenprint-character-poster"></a>[Vermilion Folk Screenprint Character Poster](https://prompts.vigocreativeai.com/site/styles/vermilion-folk-screenprint-character-poster/) · [style.json](styles/vermilion-folk-screenprint-character-poster/style.json)
- <a id="signal-red-contour-poster"></a>[Signal Red Contour Poster](https://prompts.vigocreativeai.com/site/styles/signal-red-contour-poster/) · [style.json](styles/signal-red-contour-poster/style.json)
- <a id="electric-yellow-cutout-megatype-poster-style"></a>[Electric Yellow Cutout Megatype Poster Style](https://prompts.vigocreativeai.com/site/styles/electric-yellow-cutout-megatype-poster-style/) · [style.json](styles/electric-yellow-cutout-megatype-poster-style/style.json)
- <a id="electric-cobalt-motion-type-poster-style"></a>[Electric Cobalt Motion Type Poster](https://prompts.vigocreativeai.com/site/styles/electric-cobalt-motion-type-poster-style/) · [style.json](styles/electric-cobalt-motion-type-poster-style/style.json)
- <a id="coral-window-megatype-motion-poster-style"></a>[Coral Window Megatype Motion Poster](https://prompts.vigocreativeai.com/site/styles/coral-window-megatype-motion-poster-style/) · [style.json](styles/coral-window-megatype-motion-poster-style/style.json)
- <a id="cyan-grain-macro-megatype-poster-style"></a>[Cyan Grain Macro Megatype Poster](https://prompts.vigocreativeai.com/site/styles/cyan-grain-macro-megatype-poster-style/) · [style.json](styles/cyan-grain-macro-megatype-poster-style/style.json)
- <a id="crimson-ink-manga-dossier"></a>[Crimson Ink Manga Dossier](https://prompts.vigocreativeai.com/site/styles/crimson-ink-manga-dossier/) · [style.json](styles/crimson-ink-manga-dossier/style.json)
- <a id="lime-loop-megatype-action-poster-style"></a>[Lime Loop Megatype Action Poster](https://prompts.vigocreativeai.com/site/styles/lime-loop-megatype-action-poster-style/) · [style.json](styles/lime-loop-megatype-action-poster-style/style.json)
- <a id="yellow-graffiti-fisheye-manga-street-poster-style"></a>[Yellow Graffiti Fisheye Manga Street Poster Style](https://prompts.vigocreativeai.com/site/styles/yellow-graffiti-fisheye-manga-street-poster-style/) · [style.json](styles/yellow-graffiti-fisheye-manga-street-poster-style/style.json)
- <a id="manga-dossier-blueprint-poster"></a>[Manga Dossier Blueprint Poster](https://prompts.vigocreativeai.com/site/styles/manga-dossier-blueprint-poster/) · [style.json](styles/manga-dossier-blueprint-poster/style.json)
- <a id="red-black-manga-tabloid-poster-style"></a>[Red Black Manga Tabloid Poster Style](https://prompts.vigocreativeai.com/site/styles/red-black-manga-tabloid-poster-style/) · [style.json](styles/red-black-manga-tabloid-poster-style/style.json)
- <a id="ice-cyan-megatype-action-poster-style"></a>[Ice Cyan Megatype Action Poster Style](https://prompts.vigocreativeai.com/site/styles/ice-cyan-megatype-action-poster-style/) · [style.json](styles/ice-cyan-megatype-action-poster-style/style.json)
- <a id="scarlet-megatype-action-collage-style"></a>[Scarlet Megatype Action Collage Style](https://prompts.vigocreativeai.com/site/styles/scarlet-megatype-action-collage-style/) · [style.json](styles/scarlet-megatype-action-collage-style/style.json)
- <a id="jagged-red-street-photo-event-poster-style"></a>[Jagged Red Street Photo Event Poster Style](https://prompts.vigocreativeai.com/site/styles/jagged-red-street-photo-event-poster-style/) · [style.json](styles/jagged-red-street-photo-event-poster-style/style.json)
- <a id="neon-stadium-3d-hero-type-poster-style"></a>[Neon Stadium 3D Hero Type Poster Style](https://prompts.vigocreativeai.com/site/styles/neon-stadium-3d-hero-type-poster-style/) · [style.json](styles/neon-stadium-3d-hero-type-poster-style/style.json)
- <a id="dusk-cyan-layered-type-poster-style"></a>[Dusk Cyan Layered Type Poster Style](https://prompts.vigocreativeai.com/site/styles/dusk-cyan-layered-type-poster-style/) · [style.json](styles/dusk-cyan-layered-type-poster-style/style.json)
- <a id="electric-blue-cutout-manga-poster-style"></a>[Electric Blue Cutout Manga Poster Style](https://prompts.vigocreativeai.com/site/styles/electric-blue-cutout-manga-poster-style/) · [style.json](styles/electric-blue-cutout-manga-poster-style/style.json)
- <a id="hot-ink-comic-poster"></a>[Hot Ink Comic Poster](https://prompts.vigocreativeai.com/site/styles/hot-ink-comic-poster/) · [style.json](styles/hot-ink-comic-poster/style.json)
- <a id="neon-type-photo-scribble-poster"></a>[Neon Type Photo Scribble Poster](https://prompts.vigocreativeai.com/site/styles/neon-type-photo-scribble-poster/) · [style.json](styles/neon-type-photo-scribble-poster/style.json)
- <a id="scarlet-court-photo-type-poster-style"></a>[Scarlet Court Photo Type Poster](https://prompts.vigocreativeai.com/site/styles/scarlet-court-photo-type-poster-style/) · [style.json](styles/scarlet-court-photo-type-poster-style/style.json)
- <a id="sunlit-kinetic-block-type-photo-poster-style"></a>[Sunlit Kinetic Block Type Photo Poster](https://prompts.vigocreativeai.com/site/styles/sunlit-kinetic-block-type-photo-poster-style/) · [style.json](styles/sunlit-kinetic-block-type-photo-poster-style/style.json)
- <a id="halftone-assemblage-metaphor-psa-poster-style"></a>[Halftone Assemblage Metaphor PSA Poster Style](https://prompts.vigocreativeai.com/site/styles/halftone-assemblage-metaphor-psa-poster-style/) · [style.json](styles/halftone-assemblage-metaphor-psa-poster-style/style.json)
- <a id="cyan-red-shockwave-type-poster-style"></a>[Cyan Red Shockwave Type Poster Style](https://prompts.vigocreativeai.com/site/styles/cyan-red-shockwave-type-poster-style/) · [style.json](styles/cyan-red-shockwave-type-poster-style/style.json)
- <a id="blue-lime-kinetic-comic-type-poster-style"></a>[Blue Lime Kinetic Comic Type Poster Style](https://prompts.vigocreativeai.com/site/styles/blue-lime-kinetic-comic-type-poster-style/) · [style.json](styles/blue-lime-kinetic-comic-type-poster-style/style.json)
- <a id="blue-chinese-perspective-type-canyon-style"></a>[Blue Chinese Perspective Type Canyon Style](https://prompts.vigocreativeai.com/site/styles/blue-chinese-perspective-type-canyon-style/) · [style.json](styles/blue-chinese-perspective-type-canyon-style/style.json)
- <a id="bold-block-mascot-poster-style"></a>[Bold Block Mascot Poster Style](https://prompts.vigocreativeai.com/site/styles/bold-block-mascot-poster-style/) · [style.json](styles/bold-block-mascot-poster-style/style.json)
- <a id="olive-scribble-sports-poster-style"></a>[Olive Scribble Sports Poster Style](https://prompts.vigocreativeai.com/site/styles/olive-scribble-sports-poster-style/) · [style.json](styles/olive-scribble-sports-poster-style/style.json)
- <a id="bold-anime-reaction-thumbnail-style"></a>[Bold Anime Reaction Thumbnail Style](https://prompts.vigocreativeai.com/site/styles/bold-anime-reaction-thumbnail-style/) · [style.json](styles/bold-anime-reaction-thumbnail-style/style.json)
- <a id="turquoise-red-techno-manga-poster-style"></a>[Turquoise Red Techno Manga Poster Style](https://prompts.vigocreativeai.com/site/styles/turquoise-red-techno-manga-poster-style/) · [style.json](styles/turquoise-red-techno-manga-poster-style/style.json)
- <a id="chromatic-fisheye-orbit-pop-poster-style"></a>[Chromatic Fisheye Orbit Pop Poster Style](https://prompts.vigocreativeai.com/site/styles/chromatic-fisheye-orbit-pop-poster-style/) · [style.json](styles/chromatic-fisheye-orbit-pop-poster-style/style.json)
- <a id="blue-bubble-fisheye-action-poster-style"></a>[Blue Bubble Fisheye Action Poster Style](https://prompts.vigocreativeai.com/site/styles/blue-bubble-fisheye-action-poster-style/) · [style.json](styles/blue-bubble-fisheye-action-poster-style/style.json)
- <a id="impact-burst-halftone-comic-poster-style"></a>[Impact Burst Halftone Comic Poster Style](https://prompts.vigocreativeai.com/site/styles/impact-burst-halftone-comic-poster-style/) · [style.json](styles/impact-burst-halftone-comic-poster-style/style.json)
- <a id="sunburst-fisheye-bubble-type-poster-style"></a>[Sunburst Fisheye Bubble Type Poster Style](https://prompts.vigocreativeai.com/site/styles/sunburst-fisheye-bubble-type-poster-style/) · [style.json](styles/sunburst-fisheye-bubble-type-poster-style/style.json)
- <a id="neon-kinetic-typographic-poster-style"></a>[Neon Kinetic Typographic Poster](https://prompts.vigocreativeai.com/site/styles/neon-kinetic-typographic-poster-style/) · [style.json](styles/neon-kinetic-typographic-poster-style/style.json)
- <a id="pop-bubble-letter-photo-poster-style"></a>[Pop Bubble Letter Photo Poster Style](https://prompts.vigocreativeai.com/site/styles/pop-bubble-letter-photo-poster-style/) · [style.json](styles/pop-bubble-letter-photo-poster-style/style.json)

</details>

### Travel + City

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/kraft-interior-perspective-type"><img src="assets/thumbs/kraft-interior-perspective-type-16x9.jpg" alt="Kraft Interior Perspective Type preview"></a>
<p><strong><a href="styles/kraft-interior-perspective-type">Kraft Interior Perspective Type</a></strong><br>
<em>Immersive inside-package photography where folded kraft walls become the type stage around a bright opening, with a person and meaningful object crossing between outside and lens.</em><br>
<a href="styles/kraft-interior-perspective-type/style.json">style.json</a> · <a href="docs/copy-prompts/kraft-interior-perspective-type.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/kraft-interior-perspective-type/">Web page</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/monumental-cutout-travel-editorial"><img src="assets/thumbs/monumental-cutout-travel-editorial-16x9.jpg" alt="Monumental Cutout Travel Editorial preview"></a>
<p><strong><a href="styles/monumental-cutout-travel-editorial">Monumental Cutout Travel Editorial</a></strong><br>
<em>Retro travel-editorial poster with a monumental low-angle photo, oversized pale-blue type, a subject cutout crossing layers, a scenic photo window and aged-paper grain.</em><br>
<a href="styles/monumental-cutout-travel-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/monumental-cutout-travel-editorial.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/monumental-cutout-travel-editorial/">Web page</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/cobalt-megatype-roadside-travel-editorial-style"><img src="assets/thumbs/cobalt-megatype-roadside-travel-editorial-style-16x9.jpg" alt="Cobalt Megatype Roadside Travel Editorial preview"></a>
<p><strong><a href="styles/cobalt-megatype-roadside-travel-editorial-style">Cobalt Megatype Roadside Travel Editorial</a></strong><br>
<em>Nostalgic roadside-travel posters combining cropped cobalt megatype, sparse locator graphics, warm straight-on architectural photography, cream uncoated paper, and one loose hand-painted word across the dark foreground.</em><br>
<a href="styles/cobalt-megatype-roadside-travel-editorial-style/style.json">style.json</a> · <a href="docs/copy-prompts/cobalt-megatype-roadside-travel-editorial-style.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/cobalt-megatype-roadside-travel-editorial-style/">Web page</a></p>
</td>
</tr>
</table>

<details>
<summary>All 15 Travel + City styles</summary>

- <a id="kraft-interior-perspective-type"></a>[Kraft Interior Perspective Type](https://prompts.vigocreativeai.com/site/styles/kraft-interior-perspective-type/) · [style.json](styles/kraft-interior-perspective-type/style.json)
- <a id="monumental-cutout-travel-editorial"></a>[Monumental Cutout Travel Editorial](https://prompts.vigocreativeai.com/site/styles/monumental-cutout-travel-editorial/) · [style.json](styles/monumental-cutout-travel-editorial/style.json)
- <a id="cobalt-megatype-roadside-travel-editorial-style"></a>[Cobalt Megatype Roadside Travel Editorial](https://prompts.vigocreativeai.com/site/styles/cobalt-megatype-roadside-travel-editorial-style/) · [style.json](styles/cobalt-megatype-roadside-travel-editorial-style/style.json)
- <a id="sun-faded-scenic-editorial-poster"></a>[Sun-Faded Scenic Editorial Poster](https://prompts.vigocreativeai.com/site/styles/sun-faded-scenic-editorial-poster/) · [style.json](styles/sun-faded-scenic-editorial-poster/style.json)
- <a id="cream-smoke-city-manga-poster-style"></a>[Cream Smoke City Manga Poster Style](https://prompts.vigocreativeai.com/site/styles/cream-smoke-city-manga-poster-style/) · [style.json](styles/cream-smoke-city-manga-poster-style/style.json)
- <a id="surreal-fish-doodle-landmark-photo-collage-style"></a>[Surreal Fish Doodle Landmark Photo Collage Style](https://prompts.vigocreativeai.com/site/styles/surreal-fish-doodle-landmark-photo-collage-style/) · [style.json](styles/surreal-fish-doodle-landmark-photo-collage-style/style.json)
- <a id="clean-triptych-travel-vlog-thumbnail-style"></a>[Clean Triptych Travel Vlog Thumbnail Style](https://prompts.vigocreativeai.com/site/styles/clean-triptych-travel-vlog-thumbnail-style/) · [style.json](styles/clean-triptych-travel-vlog-thumbnail-style/style.json)
- <a id="backseat-transit-doodle-letter-poster-style"></a>[Backseat Transit Doodle Letter Poster Style](https://prompts.vigocreativeai.com/site/styles/backseat-transit-doodle-letter-poster-style/) · [style.json](styles/backseat-transit-doodle-letter-poster-style/style.json)
- <a id="metro-doodle-snapshot-diary-style"></a>[Metro Doodle Snapshot Diary](https://prompts.vigocreativeai.com/site/styles/metro-doodle-snapshot-diary-style/) · [style.json](styles/metro-doodle-snapshot-diary-style/style.json)
- <a id="mountain-trail-monster-doodle-poster-style"></a>[Mountain Trail Monster Doodle Poster Style](https://prompts.vigocreativeai.com/site/styles/mountain-trail-monster-doodle-poster-style/) · [style.json](styles/mountain-trail-monster-doodle-poster-style/style.json)
- <a id="photo-illustration-overlay-poster-style"></a>[Photo Illustration Overlay Poster](https://prompts.vigocreativeai.com/site/styles/photo-illustration-overlay-poster-style/) · [style.json](styles/photo-illustration-overlay-poster-style/style.json)
- <a id="plush-city-festival-mobile-poster-style"></a>[Plush City Festival Mobile Poster](https://prompts.vigocreativeai.com/site/styles/plush-city-festival-mobile-poster-style/) · [style.json](styles/plush-city-festival-mobile-poster-style/style.json)
- <a id="subway-doodle-photo-hybrid-style"></a>[Subway Doodle Photo Hybrid](https://prompts.vigocreativeai.com/site/styles/subway-doodle-photo-hybrid-style/) · [style.json](styles/subway-doodle-photo-hybrid-style/style.json)
- <a id="tokyo-kawaii-travel-collage-poster-style"></a>[Tokyo Kawaii Travel Collage Poster](https://prompts.vigocreativeai.com/site/styles/tokyo-kawaii-travel-collage-poster-style/) · [style.json](styles/tokyo-kawaii-travel-collage-poster-style/style.json)
- <a id="urban-transit-doodle-diary-style"></a>[Urban Transit Doodle Diary Style](https://prompts.vigocreativeai.com/site/styles/urban-transit-doodle-diary-style/) · [style.json](styles/urban-transit-doodle-diary-style/style.json)

</details>

### Editorial + Minimal

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/tourney-cover"><img src="assets/thumbs/tourney-cover-16x9.jpg" alt="Tourney Cover preview"></a>
<p><strong><a href="styles/tourney-cover">Tourney Cover</a></strong><br>
<em>Fake vintage sports-magazine covers for invented medieval extreme sports: armoured athletes in heraldic racing livery under a huge navy blackletter masthead with crimson cover lines.</em><br>
<a href="styles/tourney-cover/style.json">style.json</a> · <a href="docs/copy-prompts/tourney-cover.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/tourney-cover/">Web page</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/modular-current-print"><img src="assets/thumbs/modular-current-print-16x9.jpg" alt="Modular Current Print preview"></a>
<p><strong><a href="styles/modular-current-print">Modular Current Print</a></strong><br>
<em>Bold two- or three-ink geometric exhibition posters: a dense, flowing modular motif zone fills half the sheet while open ivory paper supplies the silence.</em><br>
<a href="styles/modular-current-print/style.json">style.json</a> · <a href="docs/copy-prompts/modular-current-print.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/modular-current-print/">Web page</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/salvage-signal-editorial"><img src="assets/thumbs/salvage-signal-editorial-16x9.jpg" alt="Salvage Signal Editorial preview"></a>
<p><strong><a href="styles/salvage-signal-editorial">Salvage Signal Editorial</a></strong><br>
<em>White-space industrial editorial posters with tactile salvage machinery and organic life, painted realism, vermilion condensed type and sparse technical marks.</em><br>
<a href="styles/salvage-signal-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/salvage-signal-editorial.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/salvage-signal-editorial/">Web page</a></p>
</td>
</tr>
</table>

<details>
<summary>All 68 Editorial + Minimal styles</summary>

- <a id="small-heat"></a>[Small Heat](https://prompts.vigocreativeai.com/site/styles/small-heat/) · [style.json](styles/small-heat/style.json)
- <a id="hot-cold-figure-ground"></a>[Hot Cold Figure-Ground](https://prompts.vigocreativeai.com/site/styles/hot-cold-figure-ground/) · [style.json](styles/hot-cold-figure-ground/style.json)
- <a id="tourney-cover"></a>[Tourney Cover](https://prompts.vigocreativeai.com/site/styles/tourney-cover/) · [style.json](styles/tourney-cover/style.json)
- <a id="modular-current-print"></a>[Modular Current Print](https://prompts.vigocreativeai.com/site/styles/modular-current-print/) · [style.json](styles/modular-current-print/style.json)
- <a id="salvage-signal-editorial"></a>[Salvage Signal Editorial](https://prompts.vigocreativeai.com/site/styles/salvage-signal-editorial/) · [style.json](styles/salvage-signal-editorial/style.json)
- <a id="oxblood-halftone-manifesto"></a>[Oxblood Halftone Manifesto](https://prompts.vigocreativeai.com/site/styles/oxblood-halftone-manifesto/) · [style.json](styles/oxblood-halftone-manifesto/style.json)
- <a id="amber-scan-editorial"></a><a id="amber-scan-editorial-part-02"></a><a id="amber-scan-editorial-part-03"></a><a id="amber-scan-editorial-part-04"></a>[Amber Scan Editorial](https://prompts.vigocreativeai.com/site/styles/amber-scan-editorial/) · [style.json](styles/amber-scan-editorial/style.json) · [Part 2](https://prompts.vigocreativeai.com/site/styles/amber-scan-editorial-part-02/), [Part 3](https://prompts.vigocreativeai.com/site/styles/amber-scan-editorial-part-03/), [Part 4](https://prompts.vigocreativeai.com/site/styles/amber-scan-editorial-part-04/)
- <a id="amber-scan-editorial-part-02-set-02"></a>[Amber Scan Editorial — Part 2 Set 02](https://prompts.vigocreativeai.com/site/styles/amber-scan-editorial-part-02-set-02/) · [style.json](styles/amber-scan-editorial-part-02-set-02/style.json)
- <a id="split-scan-editorial"></a>[Split Scan Editorial](https://prompts.vigocreativeai.com/site/styles/split-scan-editorial/) · [style.json](styles/split-scan-editorial/style.json)
- <a id="blue-veil-editorial"></a><a id="blue-veil-editorial-set-02"></a><a id="blue-veil-editorial-set-03"></a><a id="blue-veil-editorial-set-04"></a>[Blue Veil Editorial](https://prompts.vigocreativeai.com/site/styles/blue-veil-editorial/) · [style.json](styles/blue-veil-editorial/style.json) · [Set 2](https://prompts.vigocreativeai.com/site/styles/blue-veil-editorial-set-02/), [Set 3](https://prompts.vigocreativeai.com/site/styles/blue-veil-editorial-set-03/), [Set 4](https://prompts.vigocreativeai.com/site/styles/blue-veil-editorial-set-04/)
- <a id="slice-signal-editorial"></a><a id="slice-signal-editorial-set-02"></a>[Slice Signal Editorial](https://prompts.vigocreativeai.com/site/styles/slice-signal-editorial/) · [style.json](styles/slice-signal-editorial/style.json) · [Set 2](https://prompts.vigocreativeai.com/site/styles/slice-signal-editorial-set-02/)
- <a id="neon-liquid-interface-dossier-style"></a>[Neon Liquid Interface Dossier](https://prompts.vigocreativeai.com/site/styles/neon-liquid-interface-dossier-style/) · [style.json](styles/neon-liquid-interface-dossier-style/style.json)
- <a id="gritty-mint-fisheye-newsstand-editorial"></a>[Gritty Mint Fisheye Newsstand Editorial](https://prompts.vigocreativeai.com/site/styles/gritty-mint-fisheye-newsstand-editorial/) · [style.json](styles/gritty-mint-fisheye-newsstand-editorial/style.json)
- <a id="mint-low-angle-editorial"></a>[Mint Low-Angle Editorial](https://prompts.vigocreativeai.com/site/styles/mint-low-angle-editorial/) · [style.json](styles/mint-low-angle-editorial/style.json)
- <a id="editorial-photo-mask-wordstack"></a>[Editorial Photo-Mask Wordstack](https://prompts.vigocreativeai.com/site/styles/editorial-photo-mask-wordstack/) · [style.json](styles/editorial-photo-mask-wordstack/style.json)
- <a id="white-halftone-megatype-fashion-poster-style"></a>[White Halftone Megatype Fashion Poster](https://prompts.vigocreativeai.com/site/styles/white-halftone-megatype-fashion-poster-style/) · [style.json](styles/white-halftone-megatype-fashion-poster-style/style.json)
- <a id="editorial-national-team-matchday-collage"></a>[Editorial National Team Matchday Collage](https://prompts.vigocreativeai.com/site/styles/editorial-national-team-matchday-collage/) · [style.json](styles/editorial-national-team-matchday-collage/style.json)
- <a id="neon-fluid-cyber-diagnostic-poster-style"></a>[Neon Fluid Cyber Diagnostic Poster](https://prompts.vigocreativeai.com/site/styles/neon-fluid-cyber-diagnostic-poster-style/) · [style.json](styles/neon-fluid-cyber-diagnostic-poster-style/style.json)
- <a id="electric-blue-selection-fashion-editorial"></a>[Electric Blue Selection Fashion Editorial](https://prompts.vigocreativeai.com/site/styles/electric-blue-selection-fashion-editorial/) · [style.json](styles/electric-blue-selection-fashion-editorial/style.json)
- <a id="pixel-select-editorial-cover"></a>[Pixel Select Editorial Cover](https://prompts.vigocreativeai.com/site/styles/pixel-select-editorial-cover/) · [style.json](styles/pixel-select-editorial-cover/style.json)
- <a id="azure-distorted-serif-anime-editorial"></a>[Azure Distorted Serif Anime Editorial](https://prompts.vigocreativeai.com/site/styles/azure-distorted-serif-anime-editorial/) · [style.json](styles/azure-distorted-serif-anime-editorial/style.json)
- <a id="minimal-grain-speedline-sports-poster"></a>[Minimal Grain Speedline Sports Poster](https://prompts.vigocreativeai.com/site/styles/minimal-grain-speedline-sports-poster/) · [style.json](styles/minimal-grain-speedline-sports-poster/style.json)
- <a id="saturated-diagonal-poster"></a>[Saturated Diagonal Poster](https://prompts.vigocreativeai.com/site/styles/saturated-diagonal-poster/) · [style.json](styles/saturated-diagonal-poster/style.json)
- <a id="electric-gradient-lowpoly-editorial-poster-style"></a>[Electric Gradient Lowpoly Editorial Poster Style](https://prompts.vigocreativeai.com/site/styles/electric-gradient-lowpoly-editorial-poster-style/) · [style.json](styles/electric-gradient-lowpoly-editorial-poster-style/style.json)
- <a id="luminous-atlas-bureau"></a>[Luminous Atlas Bureau](https://prompts.vigocreativeai.com/site/styles/luminous-atlas-bureau/) · [style.json](styles/luminous-atlas-bureau/style.json)
- <a id="nocturne-luminous-folded-forms"></a>[Nocturne Luminous Folded Forms](https://prompts.vigocreativeai.com/site/styles/nocturne-luminous-folded-forms/) · [style.json](styles/nocturne-luminous-folded-forms/style.json)
- <a id="blue-slab-photo-editorial-poster-style"></a>[Blue Slab Photo Editorial Poster Style](https://prompts.vigocreativeai.com/site/styles/blue-slab-photo-editorial-poster-style/) · [style.json](styles/blue-slab-photo-editorial-poster-style/style.json)
- <a id="noir-engraved-allegory-world-style"></a>[Noir Engraved Allegory World Style](https://prompts.vigocreativeai.com/site/styles/noir-engraved-allegory-world-style/) · [style.json](styles/noir-engraved-allegory-world-style/style.json)
- <a id="salvage-body-editorial"></a>[Salvage Body Editorial](https://prompts.vigocreativeai.com/site/styles/salvage-body-editorial/) · [style.json](styles/salvage-body-editorial/style.json)
- <a id="pixel-weave-editorial"></a>[Pixel Weave Editorial](https://prompts.vigocreativeai.com/site/styles/pixel-weave-editorial/) · [style.json](styles/pixel-weave-editorial/style.json)
- <a id="obsidian-signal-motion"></a>[Obsidian Signal Motion](https://prompts.vigocreativeai.com/site/styles/obsidian-signal-motion/) · [style.json](styles/obsidian-signal-motion/style.json)
- <a id="amber-orbit-editorial"></a>[Amber Orbit Editorial](https://prompts.vigocreativeai.com/site/styles/amber-orbit-editorial/) · [style.json](styles/amber-orbit-editorial/style.json)
- <a id="annotated-absence"></a>[Annotated Absence](https://prompts.vigocreativeai.com/site/styles/annotated-absence/) · [style.json](styles/annotated-absence/style.json)
- <a id="portrait-as-terrain"></a>[Portrait as Terrain](https://prompts.vigocreativeai.com/site/styles/portrait-as-terrain/) · [style.json](styles/portrait-as-terrain/style.json)
- <a id="duotone-step-window-editorial"></a>[Duotone Step Window Editorial](https://prompts.vigocreativeai.com/site/styles/duotone-step-window-editorial/) · [style.json](styles/duotone-step-window-editorial/style.json)
- <a id="op-stripe-card-editorial"></a>[Op Stripe Card Editorial](https://prompts.vigocreativeai.com/site/styles/op-stripe-card-editorial/) · [style.json](styles/op-stripe-card-editorial/style.json)
- <a id="monochrome-tech-grid-editorial"></a>[Monochrome Tech-Grid Editorial](https://prompts.vigocreativeai.com/site/styles/monochrome-tech-grid-editorial/) · [style.json](styles/monochrome-tech-grid-editorial/style.json)
- <a id="motorsport-technical-editorial"></a>[Motorsport Technical Editorial](https://prompts.vigocreativeai.com/site/styles/motorsport-technical-editorial/) · [style.json](styles/motorsport-technical-editorial/style.json)
- <a id="split-ink-monumental-editorial"></a>[Split Ink Monumental Editorial](https://prompts.vigocreativeai.com/site/styles/split-ink-monumental-editorial/) · [style.json](styles/split-ink-monumental-editorial/style.json)
- <a id="crimson-vanishing-point-editorial"></a>[Crimson Vanishing Point Editorial](https://prompts.vigocreativeai.com/site/styles/crimson-vanishing-point-editorial/) · [style.json](styles/crimson-vanishing-point-editorial/style.json)
- <a id="red-monochrome-editorial-grid"></a>[Red Monochrome Editorial Grid](https://prompts.vigocreativeai.com/site/styles/red-monochrome-editorial-grid/) · [style.json](styles/red-monochrome-editorial-grid/style.json)
- <a id="split-scorched-editorial-poster"></a>[Split Scorched Editorial Poster](https://prompts.vigocreativeai.com/site/styles/split-scorched-editorial-poster/) · [style.json](styles/split-scorched-editorial-poster/style.json)
- <a id="neon-scribble-editorial-poster"></a>[Neon Scribble Editorial Poster](https://prompts.vigocreativeai.com/site/styles/neon-scribble-editorial-poster/) · [style.json](styles/neon-scribble-editorial-poster/style.json)
- <a id="primary-block-isometric-editorial-poster-style"></a>[Primary Block Isometric Editorial Poster Style](https://prompts.vigocreativeai.com/site/styles/primary-block-isometric-editorial-poster-style/) · [style.json](styles/primary-block-isometric-editorial-poster-style/style.json)
- <a id="signal-red-petal-profile-editorial-cover"></a>[Signal Red Petal Profile Editorial Cover](https://prompts.vigocreativeai.com/site/styles/signal-red-petal-profile-editorial-cover/) · [style.json](styles/signal-red-petal-profile-editorial-cover/style.json)
- <a id="cobalt-pop-cutout-editorial"></a>[Cobalt Pop Cutout Editorial](https://prompts.vigocreativeai.com/site/styles/cobalt-pop-cutout-editorial/) · [style.json](styles/cobalt-pop-cutout-editorial/style.json)
- <a id="crimson-noir-newsprint-editorial-style"></a>[Crimson Noir Newsprint Editorial](https://prompts.vigocreativeai.com/site/styles/crimson-noir-newsprint-editorial-style/) · [style.json](styles/crimson-noir-newsprint-editorial-style/style.json)
- <a id="cobalt-torn-didone-portrait-editorial-style"></a>[Cobalt Torn Didone Portrait Editorial](https://prompts.vigocreativeai.com/site/styles/cobalt-torn-didone-portrait-editorial-style/) · [style.json](styles/cobalt-torn-didone-portrait-editorial-style/style.json)
- <a id="vermilion-photocopy-tension-editorial"></a>[Vermilion Photocopy Tension Editorial](https://prompts.vigocreativeai.com/site/styles/vermilion-photocopy-tension-editorial/) · [style.json](styles/vermilion-photocopy-tension-editorial/style.json)
- <a id="cobalt-xerox-script-editorial-poster-style"></a>[Cobalt Xerox Script Editorial Poster](https://prompts.vigocreativeai.com/site/styles/cobalt-xerox-script-editorial-poster-style/) · [style.json](styles/cobalt-xerox-script-editorial-poster-style/style.json)
- <a id="prismatic-glass-animal-weekend-editorial"></a>[Prismatic Glass Animal Weekend Editorial](https://prompts.vigocreativeai.com/site/styles/prismatic-glass-animal-weekend-editorial/) · [style.json](styles/prismatic-glass-animal-weekend-editorial/style.json)
- <a id="retro-future-chrome-portrait-dossier"></a>[Retro Future Chrome Portrait Dossier](https://prompts.vigocreativeai.com/site/styles/retro-future-chrome-portrait-dossier/) · [style.json](styles/retro-future-chrome-portrait-dossier/style.json)
- <a id="sunlit-supermodel-nameplate-editorial"></a>[Sunlit Supermodel Nameplate Editorial](https://prompts.vigocreativeai.com/site/styles/sunlit-supermodel-nameplate-editorial/) · [style.json](styles/sunlit-supermodel-nameplate-editorial/style.json)
- <a id="quiet-luxury-furniture-nameplate-poster-style"></a>[Quiet Luxury Furniture Nameplate Poster Style](https://prompts.vigocreativeai.com/site/styles/quiet-luxury-furniture-nameplate-poster-style/) · [style.json](styles/quiet-luxury-furniture-nameplate-poster-style/style.json)
- <a id="kinetic-luxury-street-fashion-cover-style"></a>[Kinetic Luxury Street Fashion Cover Style](https://prompts.vigocreativeai.com/site/styles/kinetic-luxury-street-fashion-cover-style/) · [style.json](styles/kinetic-luxury-street-fashion-cover-style/style.json)
- <a id="sunlit-architectural-fashion-editorial"></a>[Sunlit Architectural Fashion Editorial](https://prompts.vigocreativeai.com/site/styles/sunlit-architectural-fashion-editorial/) · [style.json](styles/sunlit-architectural-fashion-editorial/style.json)
- <a id="luxury-perspective-checkerboard-editorial"></a>[Luxury Perspective Checkerboard Editorial](https://prompts.vigocreativeai.com/site/styles/luxury-perspective-checkerboard-editorial/) · [style.json](styles/luxury-perspective-checkerboard-editorial/style.json)
- <a id="mono-noir-type-portrait-poster-style"></a>[Mono Noir Type Portrait Poster Style](https://prompts.vigocreativeai.com/site/styles/mono-noir-type-portrait-poster-style/) · [style.json](styles/mono-noir-type-portrait-poster-style/style.json)
- <a id="tri-color-hardcut-portrait-poster-style"></a>[Tri Color Hardcut Portrait Poster Style](https://prompts.vigocreativeai.com/site/styles/tri-color-hardcut-portrait-poster-style/) · [style.json](styles/tri-color-hardcut-portrait-poster-style/style.json)
- <a id="folded-diamond-perspective-type-poster-style"></a>[Folded Diamond Perspective Type Poster Style](https://prompts.vigocreativeai.com/site/styles/folded-diamond-perspective-type-poster-style/) · [style.json](styles/folded-diamond-perspective-type-poster-style/style.json)
- <a id="soft-analog-future-editorial-poster-style"></a>[Soft Analog Future Editorial Poster](https://prompts.vigocreativeai.com/site/styles/soft-analog-future-editorial-poster-style/) · [style.json](styles/soft-analog-future-editorial-poster-style/style.json)

</details>

### Product + Campaign

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/cobalt-lime-run-brand-board"><img src="assets/thumbs/cobalt-lime-run-brand-board-16x9.jpg" alt="Cobalt Lime Run Brand Board preview"></a>
<p><strong><a href="styles/cobalt-lime-run-brand-board">Cobalt Lime Run Brand Board</a></strong><br>
<em>Flat-vector sports-nutrition brand board: a black-lined runner crossing a hand-cut cream paper wordmark on cobalt or acid lime, with liquid splashes, sparkle stars and white sticker badges.</em><br>
<a href="styles/cobalt-lime-run-brand-board/style.json">style.json</a> · <a href="docs/copy-prompts/cobalt-lime-run-brand-board.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/cobalt-lime-run-brand-board/">Web page</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/amber-ring-wearable-campaign"><img src="assets/thumbs/amber-ring-wearable-campaign-16x9.jpg" alt="Amber Ring Wearable Campaign preview"></a>
<p><strong><a href="styles/amber-ring-wearable-campaign">Amber Ring Wearable Campaign</a></strong><br>
<em>Premium sports-wearable launch: low-key studio photos of athletic hands and wrists on an amber-to-black glow, with frosted-glass rings and a geometric wordmark.</em><br>
<a href="styles/amber-ring-wearable-campaign/style.json">style.json</a> · <a href="docs/copy-prompts/amber-ring-wearable-campaign.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/amber-ring-wearable-campaign/">Web page</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/crimson-grid-gloss-macro-tech-poster-style"><img src="assets/thumbs/crimson-grid-gloss-macro-tech-poster-style-16x9.jpg" alt="Crimson Grid Gloss Macro Tech Poster preview"></a>
<p><strong><a href="styles/crimson-grid-gloss-macro-tech-poster-style">Crimson Grid Gloss Macro Tech Poster</a></strong><br>
<em>Dense retro-future poster pairing an oversized glossy macro photograph with a narrow technical rail, thin white rounded grids, saturated crimson field and light print grain.</em><br>
<a href="styles/crimson-grid-gloss-macro-tech-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/crimson-grid-gloss-macro-tech-poster-style.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/crimson-grid-gloss-macro-tech-poster-style/">Web page</a></p>
</td>
</tr>
</table>

<details>
<summary>All 50 Product + Campaign styles</summary>

- <a id="cobalt-lime-run-brand-board"></a>[Cobalt Lime Run Brand Board](https://prompts.vigocreativeai.com/site/styles/cobalt-lime-run-brand-board/) · [style.json](styles/cobalt-lime-run-brand-board/style.json)
- <a id="amber-ring-wearable-campaign"></a>[Amber Ring Wearable Campaign](https://prompts.vigocreativeai.com/site/styles/amber-ring-wearable-campaign/) · [style.json](styles/amber-ring-wearable-campaign/style.json)
- <a id="crimson-grid-gloss-macro-tech-poster-style"></a>[Crimson Grid Gloss Macro Tech Poster](https://prompts.vigocreativeai.com/site/styles/crimson-grid-gloss-macro-tech-poster-style/) · [style.json](styles/crimson-grid-gloss-macro-tech-poster-style/style.json)
- <a id="pink-anime-f1-driver-dossier-style"></a>[Pink Anime F1 Driver Dossier Style](https://prompts.vigocreativeai.com/site/styles/pink-anime-f1-driver-dossier-style/) · [style.json](styles/pink-anime-f1-driver-dossier-style/style.json)
- <a id="pink-anime-performance-car-spec-poster-style"></a>[Pink Anime Performance Car Spec Poster Style](https://prompts.vigocreativeai.com/site/styles/pink-anime-performance-car-spec-poster-style/) · [style.json](styles/pink-anime-performance-car-spec-poster-style/style.json)
- <a id="cyan-cream-barcode-sport-editorial"></a>[Cyan Cream Barcode Sport Editorial](https://prompts.vigocreativeai.com/site/styles/cyan-cream-barcode-sport-editorial/) · [style.json](styles/cyan-cream-barcode-sport-editorial/style.json)
- <a id="electric-blue-liquid-frame-product-poster-style"></a>[Electric Blue Liquid Frame Product Poster](https://prompts.vigocreativeai.com/site/styles/electric-blue-liquid-frame-product-poster-style/) · [style.json](styles/electric-blue-liquid-frame-product-poster-style/style.json)
- <a id="skyborne-woven-megasculpt-playground-style"></a>[Skyborne Woven Megasculpt Playground Style](https://prompts.vigocreativeai.com/site/styles/skyborne-woven-megasculpt-playground-style/) · [style.json](styles/skyborne-woven-megasculpt-playground-style/style.json)
- <a id="scarlet-pixel-megatype-product-poster-style"></a>[Scarlet Pixel Megatype Product Poster Style](https://prompts.vigocreativeai.com/site/styles/scarlet-pixel-megatype-product-poster-style/) · [style.json](styles/scarlet-pixel-megatype-product-poster-style/style.json)
- <a id="bold-black-type-fisheye-retail-poster-style"></a>[Bold Black Type Fisheye Retail Poster Style](https://prompts.vigocreativeai.com/site/styles/bold-black-type-fisheye-retail-poster-style/) · [style.json](styles/bold-black-type-fisheye-retail-poster-style/style.json)
- <a id="high-end-beverage-torn-paper-collage-style"></a>[High End Beverage Torn Paper Collage Style](https://prompts.vigocreativeai.com/site/styles/high-end-beverage-torn-paper-collage-style/) · [style.json](styles/high-end-beverage-torn-paper-collage-style/style.json)
- <a id="red-studio-sneaker-nameplate-editorial"></a>[Red Studio Sneaker Nameplate Editorial](https://prompts.vigocreativeai.com/site/styles/red-studio-sneaker-nameplate-editorial/) · [style.json](styles/red-studio-sneaker-nameplate-editorial/style.json)
- <a id="emerald-splash-blockbuster-ad-poster-style"></a>[Emerald Splash Blockbuster Ad Poster Style](https://prompts.vigocreativeai.com/site/styles/emerald-splash-blockbuster-ad-poster-style/) · [style.json](styles/emerald-splash-blockbuster-ad-poster-style/style.json)
- <a id="cloud-carnival-3d-game-banner-style"></a>[Cloud Carnival 3D Game Banner Style](https://prompts.vigocreativeai.com/site/styles/cloud-carnival-3d-game-banner-style/) · [style.json](styles/cloud-carnival-3d-game-banner-style/style.json)
- <a id="cute-pet-pool-party-3d-poster-style"></a>[Cute Pet Pool Party 3D Poster Style](https://prompts.vigocreativeai.com/site/styles/cute-pet-pool-party-3d-poster-style/) · [style.json](styles/cute-pet-pool-party-3d-poster-style/style.json)
- <a id="sunny-toy-splash-social-poster-style"></a>[Sunny Toy Splash Social Poster Style](https://prompts.vigocreativeai.com/site/styles/sunny-toy-splash-social-poster-style/) · [style.json](styles/sunny-toy-splash-social-poster-style/style.json)
- <a id="mint-cyber-gadget-festival-poster-style"></a>[Mint Cyber Gadget Festival Poster Style](https://prompts.vigocreativeai.com/site/styles/mint-cyber-gadget-festival-poster-style/) · [style.json](styles/mint-cyber-gadget-festival-poster-style/style.json)
- <a id="candy-plastic-retro-desk-diorama-style"></a>[Candy Plastic Retro Desk Diorama Style](https://prompts.vigocreativeai.com/site/styles/candy-plastic-retro-desk-diorama-style/) · [style.json](styles/candy-plastic-retro-desk-diorama-style/style.json)
- <a id="glossy-retro-terminal-toy-3d-style"></a>[Glossy Retro Terminal Toy 3D Style](https://prompts.vigocreativeai.com/site/styles/glossy-retro-terminal-toy-3d-style/) · [style.json](styles/glossy-retro-terminal-toy-3d-style/style.json)
- <a id="neon-yellow-doodle-market-banner-style"></a>[Neon Yellow Doodle Market Banner Style](https://prompts.vigocreativeai.com/site/styles/neon-yellow-doodle-market-banner-style/) · [style.json](styles/neon-yellow-doodle-market-banner-style/style.json)
- <a id="playful-3d-city-service-banner-style"></a>[Playful 3D City Service Banner Style](https://prompts.vigocreativeai.com/site/styles/playful-3d-city-service-banner-style/) · [style.json](styles/playful-3d-city-service-banner-style/style.json)
- <a id="white-space-plush-interface-poster-style"></a>[White Space Plush Interface Poster Style](https://prompts.vigocreativeai.com/site/styles/white-space-plush-interface-poster-style/) · [style.json](styles/white-space-plush-interface-poster-style/style.json)
- <a id="lime-blob-doodle-poster-style"></a>[Lime Blob Doodle Poster Style](https://prompts.vigocreativeai.com/site/styles/lime-blob-doodle-poster-style/) · [style.json](styles/lime-blob-doodle-poster-style/style.json)
- <a id="kinetic-slice"></a>[Kinetic Slice](https://prompts.vigocreativeai.com/site/styles/kinetic-slice/) · [style.json](styles/kinetic-slice/style.json)
- <a id="felt-motion-brand-campaign"></a><a id="felt-motion-brand-campaign-set-02"></a>[Felt Motion Brand Campaign](https://prompts.vigocreativeai.com/site/styles/felt-motion-brand-campaign/) · [style.json](styles/felt-motion-brand-campaign/style.json) · [Set 2](https://prompts.vigocreativeai.com/site/styles/felt-motion-brand-campaign-set-02/)
- <a id="kinetic-footwear-process"></a>[Kinetic Footwear Process](https://prompts.vigocreativeai.com/site/styles/kinetic-footwear-process/) · [style.json](styles/kinetic-footwear-process/style.json)
- <a id="sensory-footwear-lab"></a>[Sensory Footwear Lab](https://prompts.vigocreativeai.com/site/styles/sensory-footwear-lab/) · [style.json](styles/sensory-footwear-lab/style.json)
- <a id="vector-atelier"></a>[Visual OS 051 — Freeze the Gear](https://prompts.vigocreativeai.com/site/styles/vector-atelier/) · [style.json](styles/vector-atelier/style.json)
- <a id="vector-process-study"></a>[Vector Process Study](https://prompts.vigocreativeai.com/site/styles/vector-process-study/) · [style.json](styles/vector-process-study/style.json)
- <a id="neon-strip-low-angle-campaign"></a>[Neon Strip Low Angle Campaign](https://prompts.vigocreativeai.com/site/styles/neon-strip-low-angle-campaign/) · [style.json](styles/neon-strip-low-angle-campaign/style.json)
- <a id="foreshortened-gradient-impact-ad-style"></a>[Foreshortened Gradient Impact Ad Style](https://prompts.vigocreativeai.com/site/styles/foreshortened-gradient-impact-ad-style/) · [style.json](styles/foreshortened-gradient-impact-ad-style/style.json)
- <a id="pink-anime-motorcycle-spec-poster-style"></a>[Pink Anime Motorcycle Spec Poster Style](https://prompts.vigocreativeai.com/site/styles/pink-anime-motorcycle-spec-poster-style/) · [style.json](styles/pink-anime-motorcycle-spec-poster-style/style.json)
- <a id="red-yellow-product-trophy-collage-style"></a>[Red Yellow Product Trophy Collage Style](https://prompts.vigocreativeai.com/site/styles/red-yellow-product-trophy-collage-style/) · [style.json](styles/red-yellow-product-trophy-collage-style/style.json)
- <a id="liquid-chrome-clearance-poster-style"></a>[Liquid Chrome Clearance Poster Style](https://prompts.vigocreativeai.com/site/styles/liquid-chrome-clearance-poster-style/) · [style.json](styles/liquid-chrome-clearance-poster-style/style.json)
- <a id="sunlit-coastal-product-blitz"></a>[Sunlit Coastal Product Blitz](https://prompts.vigocreativeai.com/site/styles/sunlit-coastal-product-blitz/) · [style.json](styles/sunlit-coastal-product-blitz/style.json)
- <a id="monochrome-grid-sneaker-tech-spec"></a>[Monochrome Grid Sneaker Tech Spec](https://prompts.vigocreativeai.com/site/styles/monochrome-grid-sneaker-tech-spec/) · [style.json](styles/monochrome-grid-sneaker-tech-spec/style.json)
- <a id="jade-glyph-grocer-collage-poster-style"></a>[Jade Glyph Grocer Collage Poster Style](https://prompts.vigocreativeai.com/site/styles/jade-glyph-grocer-collage-poster-style/) · [style.json](styles/jade-glyph-grocer-collage-poster-style/style.json)
- <a id="market-brush-produce-poster-style"></a>[Market Brush Produce Poster Style](https://prompts.vigocreativeai.com/site/styles/market-brush-produce-poster-style/) · [style.json](styles/market-brush-produce-poster-style/style.json)
- <a id="folded-newspaper-product-ad-style"></a>[Folded Newspaper Product Ad Style](https://prompts.vigocreativeai.com/site/styles/folded-newspaper-product-ad-style/) · [style.json](styles/folded-newspaper-product-ad-style/style.json)
- <a id="black-cutout-food-card-ad-style"></a>[Black Cutout Food Card Ad](https://prompts.vigocreativeai.com/site/styles/black-cutout-food-card-ad-style/) · [style.json](styles/black-cutout-food-card-ad-style/style.json)
- <a id="multi-color-beverage-splash-ad-system-style"></a>[Multi-Color Beverage Splash Ad System Style](https://prompts.vigocreativeai.com/site/styles/multi-color-beverage-splash-ad-system-style/) · [style.json](styles/multi-color-beverage-splash-ad-system-style/style.json)
- <a id="yellow-black-manga-food-zine-ad-style"></a>[Yellow Black Manga Food Zine Ad Style](https://prompts.vigocreativeai.com/site/styles/yellow-black-manga-food-zine-ad-style/) · [style.json](styles/yellow-black-manga-food-zine-ad-style/style.json)
- <a id="acid-lime-3d-streetwear-type-poster-style"></a>[Acid Lime 3D Streetwear Type Poster Style](https://prompts.vigocreativeai.com/site/styles/acid-lime-3d-streetwear-type-poster-style/) · [style.json](styles/acid-lime-3d-streetwear-type-poster-style/style.json)
- <a id="electric-blue-silhouette-product-launch-style"></a>[Electric Blue Silhouette Product Launch Style](https://prompts.vigocreativeai.com/site/styles/electric-blue-silhouette-product-launch-style/) · [style.json](styles/electric-blue-silhouette-product-launch-style/style.json)
- <a id="sunny-3d-avatar-campaign-style"></a>[Sunny 3D Avatar Campaign Style](https://prompts.vigocreativeai.com/site/styles/sunny-3d-avatar-campaign-style/) · [style.json](styles/sunny-3d-avatar-campaign-style/style.json)
- <a id="neon-plush-gadget-pop-3d-style"></a>[Neon Plush Gadget Pop 3D Style](https://prompts.vigocreativeai.com/site/styles/neon-plush-gadget-pop-3d-style/) · [style.json](styles/neon-plush-gadget-pop-3d-style/style.json)
- <a id="blue-hud-macro-product-poster"></a>[Blue HUD Macro Creator Tech Poster](https://prompts.vigocreativeai.com/site/styles/blue-hud-macro-product-poster/) · [style.json](styles/blue-hud-macro-product-poster/style.json)
- <a id="warm-fisheye-product-impact-ad-style"></a>[Warm Fisheye Product Impact Ad Style](https://prompts.vigocreativeai.com/site/styles/warm-fisheye-product-impact-ad-style/) · [style.json](styles/warm-fisheye-product-impact-ad-style/style.json)
- <a id="plush-comic-toy-product-poster-style"></a>[Plush Comic Toy Product Poster Style](https://prompts.vigocreativeai.com/site/styles/plush-comic-toy-product-poster-style/) · [style.json](styles/plush-comic-toy-product-poster-style/style.json)

</details>
<!-- END GENERATED: all-styles -->

## Publishing Model

- One directory = one style
- New styles appear first in Featured Styles and the All Styles gallery, with full descriptions added to [docs/CATALOG.md](docs/CATALOG.md)
- Each `styles/<slug>/` folder contains only `style.json` plus two preview JPGs
- Gallery thumbnails and example-case images are in `assets/`, and the online gallery is in `site/`
- The full history is large; for a quick copy use `git clone --depth 1 https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook.git`
- Do not publish original reference images, watermarks, platform identifiers, QR codes, account handles, private prompts, or brand-owned assets without permission

## Contributing

New style submissions should follow the public package shape and validation rules in [CONTRIBUTING.md](CONTRIBUTING.md).

## Star History

<a href="https://star-history.com/#VigoZhao/AI-Visual-Prompt-Cookbook&Date">
  <picture>
    <source
      media="(prefers-color-scheme: dark)"
      srcset="https://api.star-history.com/svg?repos=VigoZhao/AI-Visual-Prompt-Cookbook&type=Date&theme=dark"
    >
    <source
      media="(prefers-color-scheme: light)"
      srcset="https://api.star-history.com/svg?repos=VigoZhao/AI-Visual-Prompt-Cookbook&type=Date"
    >
    <img
      alt="Star History Chart"
      src="https://api.star-history.com/svg?repos=VigoZhao/AI-Visual-Prompt-Cookbook&type=Date"
    >
  </picture>
</a>

## License

Code, scripts, and documentation are released under the [MIT License](LICENSE). The `style.json` prompt content is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — feel free to reuse and adapt with credit to [@VigoCreativeAI](https://x.com/VigoCreativeAI). Preview images are included as visual references only.
