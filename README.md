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
  💬 Made something with a style? <a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/show-and-tell">Share it in Show and tell</a> · Want a style that isn't here? <a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/ideas">Request it</a>
</p>

## Quick Links

| Category | Good for | Start with |
| --- | --- | --- |
| Photo + Doodle | Social snapshots, lifestyle scenes, playful overlays | [Playful Mascot Doodle Snapshot](#playful-mascot-doodle-snapshot-style), [Cozy Bedroom Doodle Companion](#cozy-bedroom-doodle-companion-snapshot-style) |
| Zine + Collage | Fashion posters, music visuals, maximalist editorial layouts | [K-pop Apocalypse Ransom Zine](#k-pop-apocalypse-ransom-zine-style), [Y2K Grunge Hip-hop Cutout Poster](#y2k-grunge-hiphop-cutout-poster-style) |
| Type Posters | Big headline systems, loud campaign graphics, visual punch | [Impact Burst Halftone Comic Poster](#impact-burst-halftone-comic-poster-style), [Neon Kinetic Typographic Poster](#neon-kinetic-typographic-poster-style) |
| Travel + City | Destination posters, street scenes, urban diaries | [Clean Triptych Travel Vlog Thumbnail](#clean-triptych-travel-vlog-thumbnail-style), [Tokyo Kawaii Travel Collage Poster](#tokyo-kawaii-travel-collage-poster-style) |
| Editorial + Minimal | Cleaner compositions, structured layouts, quieter art direction | [Tri Color Hardcut Portrait Poster](#tri-color-hardcut-portrait-poster-style), [Soft Analog Future Editorial Poster](#soft-analog-future-editorial-poster-style) |
| Product + Campaign | Launch ads, product heroes, retail graphics | [Sunlit Coastal Product Blitz](#sunlit-coastal-product-blitz), [Electric Blue Silhouette Product Launch](#electric-blue-silhouette-product-launch-style) |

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
Six visual systems to start with. Every style ships as one JSON plus two preview images. Browse the complete set of 359 in the [All Styles](#all-styles) gallery below.

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/giant-visitors"><img src="assets/thumbs/giant-visitors-16x9.jpg" alt="Giant Visitors preview"></a>
<h3>Giant Visitors</h3>
<p>Advertising-poster images in which one gigantic flat hand-drawn animal has settled into a real documentary winter street photograph. Real snow lies on its back, people walk around its paws, and huge fluorescent yellow capitals sit behind its ears.</p>
<p><a href="styles/giant-visitors/style.json"><strong>Open style.json</strong></a> · <a href="docs/copy-prompts/giant-visitors.md">Copy Prompt</a> · <a href="styles/giant-visitors">Folder</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/small-heat"><img src="assets/thumbs/small-heat-16x9.jpg" alt="Small Heat preview"></a>
<h3>Small Heat</h3>
<p>Photographs of hand-painted blue-and-white ceramic tile panels showing one small winter moment of a person getting warm. The whole scene is cobalt brushwork on white glaze, and the only warm colour, a small touch of orange glaze, goes to the warm thing.</p>
<p><a href="styles/small-heat/style.json"><strong>Open style.json</strong></a> · <a href="docs/copy-prompts/small-heat.md">Copy Prompt</a> · <a href="styles/small-heat">Folder</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/honest-samplers"><img src="assets/thumbs/honest-samplers-16x9.jpg" alt="Honest Samplers preview"></a>
<h3>Honest Samplers</h3>
<p>Photographs of hand-embroidered linen samplers in the manner of an old family motto sampler, except the motto is an honest modern excuse. One small stitched motif, a two-line motto in backstitch capitals, a border of tiny crosses, four thread colours.</p>
<p><a href="styles/honest-samplers/style.json"><strong>Open style.json</strong></a> · <a href="docs/copy-prompts/honest-samplers.md">Copy Prompt</a> · <a href="styles/honest-samplers">Folder</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="styles/winter-mornings"><img src="assets/thumbs/winter-mornings-16x9.jpg" alt="Winter Mornings preview"></a>
<h3>Winter Mornings</h3>
<p>Three-ink risograph posters about dark winter mornings: one small sleepy person in tomato red and the single thing that rules their morning drawn as one gigantic flat cobalt object, with a tiny two-line label giving the thing and the time.</p>
<p><a href="styles/winter-mornings/style.json"><strong>Open style.json</strong></a> · <a href="docs/copy-prompts/winter-mornings.md">Copy Prompt</a> · <a href="styles/winter-mornings">Folder</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/cold-hands"><img src="assets/thumbs/cold-hands-16x9.jpg" alt="Cold Hands preview"></a>
<h3>Cold Hands</h3>
<p>Editorial character posters about how people keep their hands warm in winter. The hands, forearms or sleeves are drawn enormous and the person stays small, in hot pink, cobalt and emerald on off-white paper, with one small black caption.</p>
<p><a href="styles/cold-hands/style.json"><strong>Open style.json</strong></a> · <a href="docs/copy-prompts/cold-hands.md">Copy Prompt</a> · <a href="styles/cold-hands">Folder</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/hot-cold-figure-ground"><img src="assets/thumbs/hot-cold-figure-ground-16x9.jpg" alt="Hot Cold Figure-Ground preview"></a>
<h3>Hot Cold Figure-Ground</h3>
<p>One warm everyday object drawn as a flat orange-red silhouette; the pale background left inside or between its parts reads as a second, cold object. Two colours, one contradiction, nothing else.</p>
<p><a href="styles/hot-cold-figure-ground/style.json"><strong>Open style.json</strong></a> · <a href="docs/copy-prompts/hot-cold-figure-ground.md">Copy Prompt</a> · <a href="styles/hot-cold-figure-ground">Folder</a></p>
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
Browse all 359 styles below.

The complete library, including the featured styles above. Parts of a series share one card. For full descriptions and all file links per style, see [docs/CATALOG.md](docs/CATALOG.md).

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a id="giant-visitors"></a>
<a href="styles/giant-visitors"><img src="assets/thumbs/giant-visitors-16x9.jpg" alt="Giant Visitors preview"></a>
<p><strong><a href="styles/giant-visitors">Giant Visitors</a></strong><br>
<em>Advertising posters where one gigantic flat hand-drawn animal settles into a real documentary winter street photo, snow on its back, huge fluorescent yellow capitals behind.</em><br>
<a href="styles/giant-visitors/style.json">style.json</a> · <a href="docs/copy-prompts/giant-visitors.md">prompt</a> · <a href="styles/giant-visitors/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="small-heat"></a>
<a href="styles/small-heat"><img src="assets/thumbs/small-heat-16x9.jpg" alt="Small Heat preview"></a>
<p><strong><a href="styles/small-heat">Small Heat</a></strong><br>
<em>Photographs of hand-painted blue-and-white ceramic tile panels showing small winter moments of getting warm, with one touch of orange glaze on the warm thing.</em><br>
<a href="styles/small-heat/style.json">style.json</a> · <a href="docs/copy-prompts/small-heat.md">prompt</a> · <a href="styles/small-heat/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="honest-samplers"></a>
<a href="styles/honest-samplers"><img src="assets/thumbs/honest-samplers-16x9.jpg" alt="Honest Samplers preview"></a>
<p><strong><a href="styles/honest-samplers">Honest Samplers</a></strong><br>
<em>Photographs of hand-embroidered linen samplers stitching an honest modern excuse as the family motto: one small motif, backstitch capitals, a cross-stitch border, four thread colours.</em><br>
<a href="styles/honest-samplers/style.json">style.json</a> · <a href="docs/copy-prompts/honest-samplers.md">prompt</a> · <a href="styles/honest-samplers/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="winter-mornings"></a>
<a href="styles/winter-mornings"><img src="assets/thumbs/winter-mornings-16x9.jpg" alt="Winter Mornings preview"></a>
<p><strong><a href="styles/winter-mornings">Winter Mornings</a></strong><br>
<em>Three-ink risograph posters of dark winter mornings: a small sleepy person in tomato red beside one gigantic flat cobalt object, with a tiny two-line label.</em><br>
<a href="styles/winter-mornings/style.json">style.json</a> · <a href="docs/copy-prompts/winter-mornings.md">prompt</a> · <a href="styles/winter-mornings/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="cold-hands"></a>
<a href="styles/cold-hands"><img src="assets/thumbs/cold-hands-16x9.jpg" alt="Cold Hands preview"></a>
<p><strong><a href="styles/cold-hands">Cold Hands</a></strong><br>
<em>Colour-block character posters of keeping hands warm in winter: enormous hands, forearms or sleeves and a small person, in hot pink, cobalt and emerald with one small caption.</em><br>
<a href="styles/cold-hands/style.json">style.json</a> · <a href="docs/copy-prompts/cold-hands.md">prompt</a> · <a href="styles/cold-hands/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="hot-cold-figure-ground"></a>
<a href="styles/hot-cold-figure-ground"><img src="assets/thumbs/hot-cold-figure-ground-16x9.jpg" alt="Hot Cold Figure-Ground preview"></a>
<p><strong><a href="styles/hot-cold-figure-ground">Hot Cold Figure-Ground</a></strong><br>
<em>Two-colour figure-ground posters: a warm everyday object as a flat orange-red silhouette whose leftover pale space reads as a second, cold object.</em><br>
<a href="styles/hot-cold-figure-ground/style.json">style.json</a> · <a href="docs/copy-prompts/hot-cold-figure-ground.md">prompt</a> · <a href="styles/hot-cold-figure-ground/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="small-avoidances"></a>
<a href="styles/small-avoidances"><img src="assets/thumbs/small-avoidances-16x9.jpg" alt="I'll Reply Later preview"></a>
<p><strong><a href="styles/small-avoidances">I'll Reply Later</a></strong><br>
<em>Funny three-ink risograph posters of small avoidances: a deadpan person busies themselves while the thing they avoid looms as one gigantic cobalt shape.</em><br>
<a href="styles/small-avoidances/style.json">style.json</a> · <a href="docs/copy-prompts/small-avoidances.md">prompt</a> · <a href="styles/small-avoidances/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="pocket-worlds"></a>
<a href="styles/pocket-worlds"><img src="assets/thumbs/pocket-worlds-16x9.jpg" alt="Pocket Worlds preview"></a>
<p><strong><a href="styles/pocket-worlds">Pocket Worlds</a></strong><br>
<em>Witty three-ink risograph posters: an ordinary fridge, bag, drawer or pocket drawn huge in flat teal opens onto a full-colour miniature landscape with one tiny resting person.</em><br>
<a href="styles/pocket-worlds/style.json">style.json</a> · <a href="docs/copy-prompts/pocket-worlds.md">prompt</a> · <a href="styles/pocket-worlds/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="december-moods"></a>
<a href="styles/december-moods"><img src="assets/thumbs/december-moods-16x9.jpg" alt="December Moods preview"></a>
<p><strong><a href="styles/december-moods">December Moods</a></strong><br>
<em>Geometric colour-block character posters of December moods: the sense organ behind each mood is drawn largest, in hot pink, cobalt and emerald with one small black caption.</em><br>
<a href="styles/december-moods/style.json">style.json</a> · <a href="docs/copy-prompts/december-moods.md">prompt</a> · <a href="styles/december-moods/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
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
<td width="33%" valign="top">
<a id="said-vs-did"></a>
<a href="styles/said-vs-did"><img src="assets/thumbs/said-vs-did-16x9.jpg" alt="Said vs. Did preview"></a>
<p><strong><a href="styles/said-vs-did">Said vs. Did</a></strong><br>
<em>Funny three-ink risograph posters of year-end claims: a small deadpan person poses with proof while a giant cobalt shadow shows what they actually did.</em><br>
<a href="styles/said-vs-did/style.json">style.json</a> · <a href="docs/copy-prompts/said-vs-did.md">prompt</a> · <a href="styles/said-vs-did/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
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
<td width="33%" valign="top">
<a id="honest-shadows"></a>
<a href="styles/honest-shadows"><img src="assets/thumbs/honest-shadows-16x9.jpg" alt="Honest Shadows preview"></a>
<p><strong><a href="styles/honest-shadows">Honest Shadows</a></strong><br>
<em>Warm three-ink risograph posters: a small deadpan person behaves while a gigantic cobalt blue shadow does what they would rather do, with one tiny label stating the boring reality.</em><br>
<a href="styles/honest-shadows/style.json">style.json</a> · <a href="docs/copy-prompts/honest-shadows.md">prompt</a> · <a href="styles/honest-shadows/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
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
<tr>
<td width="33%" valign="top">
<a id="vermilion-marker-folk"></a>
<a id="vermilion-marker-folk-part-02"></a>
<a href="styles/vermilion-marker-folk"><img src="assets/thumbs/vermilion-marker-folk-16x9.jpg" alt="Vermilion Marker Folk preview"></a>
<p><strong><a href="styles/vermilion-marker-folk">Vermilion Marker Folk</a></strong><br>
<em>Full-bleed vermilion folk event posters with uneven thick black marker strokes, naive round-headed figures sharing one action, dense dot textures and a compact two-typeface hierarchy.</em><br>
<a href="styles/vermilion-marker-folk/style.json">style.json</a> · <a href="docs/copy-prompts/vermilion-marker-folk.md">prompt</a> · <a href="styles/vermilion-marker-folk/preview-9x16.jpg">9:16</a></p>
<p>Series: <a href="styles/vermilion-marker-folk-part-02">Part 2</a></p>
</td>
<td width="33%" valign="top">
<a id="salvage-signal-editorial"></a>
<a href="styles/salvage-signal-editorial"><img src="assets/thumbs/salvage-signal-editorial-16x9.jpg" alt="Salvage Signal Editorial preview"></a>
<p><strong><a href="styles/salvage-signal-editorial">Salvage Signal Editorial</a></strong><br>
<em>White-space industrial editorial posters with tactile salvage machinery and organic life, painted realism, vermilion condensed type and sparse technical marks.</em><br>
<a href="styles/salvage-signal-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/salvage-signal-editorial.md">prompt</a> · <a href="styles/salvage-signal-editorial/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="oxblood-halftone-manifesto"></a>
<a href="styles/oxblood-halftone-manifesto"><img src="assets/thumbs/oxblood-halftone-manifesto-16x9.jpg" alt="Oxblood Halftone Manifesto preview"></a>
<p><strong><a href="styles/oxblood-halftone-manifesto">Oxblood Halftone Manifesto</a></strong><br>
<em>Two-color oxblood and gray-white manifesto poster with coarse halftone photography crossing a modular grid, ultra-narrow tall type, generous white space and worn folded-paper texture.</em><br>
<a href="styles/oxblood-halftone-manifesto/style.json">style.json</a> · <a href="docs/copy-prompts/oxblood-halftone-manifesto.md">prompt</a> · <a href="styles/oxblood-halftone-manifesto/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="cobalt-lime-run-brand-board"></a>
<a href="styles/cobalt-lime-run-brand-board"><img src="assets/thumbs/cobalt-lime-run-brand-board-16x9.jpg" alt="Cobalt Lime Run Brand Board preview"></a>
<p><strong><a href="styles/cobalt-lime-run-brand-board">Cobalt Lime Run Brand Board</a></strong><br>
<em>Flat-vector sports-nutrition brand board: a black-lined runner crossing a hand-cut cream paper wordmark on cobalt or acid lime, with liquid splashes, sparkle stars and white sticker badges.</em><br>
<a href="styles/cobalt-lime-run-brand-board/style.json">style.json</a> · <a href="docs/copy-prompts/cobalt-lime-run-brand-board.md">prompt</a> · <a href="styles/cobalt-lime-run-brand-board/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="amber-ring-wearable-campaign"></a>
<a href="styles/amber-ring-wearable-campaign"><img src="assets/thumbs/amber-ring-wearable-campaign-16x9.jpg" alt="Amber Ring Wearable Campaign preview"></a>
<p><strong><a href="styles/amber-ring-wearable-campaign">Amber Ring Wearable Campaign</a></strong><br>
<em>Premium sports-wearable launch: low-key studio photos of athletic hands and wrists on an amber-to-black glow, with frosted-glass rings and a geometric wordmark.</em><br>
<a href="styles/amber-ring-wearable-campaign/style.json">style.json</a> · <a href="docs/copy-prompts/amber-ring-wearable-campaign.md">prompt</a> · <a href="styles/amber-ring-wearable-campaign/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="amber-scan-editorial"></a>
<a id="amber-scan-editorial-part-02"></a>
<a id="amber-scan-editorial-part-03"></a>
<a id="amber-scan-editorial-part-04"></a>
<a href="styles/amber-scan-editorial"><img src="assets/thumbs/amber-scan-editorial-16x9.jpg" alt="Amber Scan Editorial preview"></a>
<p><strong><a href="styles/amber-scan-editorial">Amber Scan Editorial</a></strong><br>
<em>Warm amber photography with horizontal slit-scan smears, giant softened headlines, small crisp white copy, thin orbit lines and light halftone on paper grain.</em><br>
<a href="styles/amber-scan-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/amber-scan-editorial.md">prompt</a> · <a href="styles/amber-scan-editorial/preview-9x16.jpg">9:16</a></p>
<p>Series: <a href="styles/amber-scan-editorial-part-02">Part 2</a> · <a href="styles/amber-scan-editorial-part-03">Part 3</a> · <a href="styles/amber-scan-editorial-part-04">Part 4</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="amber-scan-editorial-part-02-set-02"></a>
<a href="styles/amber-scan-editorial-part-02-set-02"><img src="assets/thumbs/amber-scan-editorial-part-02-set-02-16x9.jpg" alt="Amber Scan Editorial — Part 2 Set 02 preview"></a>
<p><strong><a href="styles/amber-scan-editorial-part-02-set-02">Amber Scan Editorial — Part 2 Set 02</a></strong><br>
<em>Part 2 Set 2: lifting weight, a surging dry ocean, mending weather and rebirth, in warm amber slit-scan photography with two-scale headlines and fine geometric lines.</em><br>
<a href="styles/amber-scan-editorial-part-02-set-02/style.json">style.json</a> · <a href="docs/copy-prompts/amber-scan-editorial-part-02-set-02.md">prompt</a> · <a href="styles/amber-scan-editorial-part-02-set-02/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="split-scan-editorial"></a>
<a href="styles/split-scan-editorial"><img src="assets/thumbs/split-scan-editorial-16x9.jpg" alt="Split Scan Editorial preview"></a>
<p><strong><a href="styles/split-scan-editorial">Split Scan Editorial</a></strong><br>
<em>Full-bleed sensuous fashion photography displaced into irregular vertical strips beneath intact white extended grotesk type, applied to music, material, botany and movement.</em><br>
<a href="styles/split-scan-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/split-scan-editorial.md">prompt</a> · <a href="styles/split-scan-editorial/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="velocity-type-sport"></a>
<a id="velocity-type-sport-part-02"></a>
<a id="velocity-type-sport-part-03"></a>
<a id="velocity-type-sport-part-04"></a>
<a id="velocity-type-sport-part-05"></a>
<a id="velocity-type-sport-part-06"></a>
<a id="velocity-type-sport-part-07"></a>
<a id="velocity-type-sport-part-08"></a>
<a id="velocity-type-sport-part-09"></a>
<a id="velocity-type-sport-part-10"></a>
<a id="velocity-type-sport-part-11"></a>
<a href="styles/velocity-type-sport"><img src="assets/thumbs/velocity-type-sport-16x9.jpg" alt="Velocity Type Sport preview"></a>
<p><strong><a href="styles/velocity-type-sport">Velocity Type Sport</a></strong><br>
<em>Extreme-perspective sports photos woven through giant white oblique type, with a bright color haze in a dark field.</em><br>
<a href="styles/velocity-type-sport/style.json">style.json</a> · <a href="docs/copy-prompts/velocity-type-sport.md">prompt</a> · <a href="styles/velocity-type-sport/preview-9x16.jpg">9:16</a></p>
<p>Series: <a href="styles/velocity-type-sport-part-02">Part 2</a> · <a href="styles/velocity-type-sport-part-03">Part 3</a> · <a href="styles/velocity-type-sport-part-04">Part 4</a> · <a href="styles/velocity-type-sport-part-05">Part 5</a> · <a href="styles/velocity-type-sport-part-06">Part 6</a> · <a href="styles/velocity-type-sport-part-07">Part 7</a> · <a href="styles/velocity-type-sport-part-08">Part 8</a> · <a href="styles/velocity-type-sport-part-09">Part 9</a> · <a href="styles/velocity-type-sport-part-10">Part 10</a> · <a href="styles/velocity-type-sport-part-11">Part 11</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="chromatic-gesture-characters"></a>
<a id="chromatic-gesture-characters-part-02"></a>
<a id="chromatic-gesture-characters-part-03"></a>
<a id="chromatic-gesture-characters-part-04"></a>
<a id="chromatic-gesture-characters-part-05"></a>
<a id="chromatic-gesture-characters-part-06"></a>
<a id="chromatic-gesture-characters-part-07"></a>
<a id="chromatic-gesture-characters-part-08"></a>
<a id="chromatic-gesture-characters-part-09"></a>
<a id="chromatic-gesture-characters-part-10"></a>
<a id="chromatic-gesture-characters-part-11"></a>
<a id="chromatic-gesture-characters-part-12"></a>
<a id="chromatic-gesture-characters-part-13"></a>
<a id="chromatic-gesture-characters-part-14"></a>
<a id="chromatic-gesture-characters-part-15"></a>
<a id="chromatic-gesture-characters-part-16"></a>
<a id="chromatic-gesture-characters-part-17"></a>
<a id="chromatic-gesture-characters-part-18"></a>
<a id="chromatic-gesture-characters-part-19"></a>
<a id="chromatic-gesture-characters-part-20"></a>
<a id="chromatic-gesture-characters-part-21"></a>
<a id="chromatic-gesture-characters-part-22"></a>
<a id="chromatic-gesture-characters-part-23"></a>
<a id="chromatic-gesture-characters-part-24"></a>
<a id="chromatic-gesture-characters-part-25"></a>
<a id="chromatic-gesture-characters-part-26"></a>
<a id="chromatic-gesture-characters-part-27"></a>
<a id="chromatic-gesture-characters-part-28"></a>
<a id="chromatic-gesture-characters-part-29"></a>
<a id="chromatic-gesture-characters-part-30"></a>
<a id="chromatic-gesture-characters-part-31"></a>
<a id="chromatic-gesture-characters-part-32"></a>
<a id="chromatic-gesture-characters-part-33"></a>
<a id="chromatic-gesture-characters-part-34"></a>
<a id="chromatic-gesture-characters-part-35"></a>
<a href="styles/chromatic-gesture-characters"><img src="assets/thumbs/chromatic-gesture-characters-16x9.jpg" alt="Chromatic Gesture Characters preview"></a>
<p><strong><a href="styles/chromatic-gesture-characters">Chromatic Gesture Characters</a></strong><br>
<em>Exaggerated geometric character posters with sculptural color blocks, minimal black faces, hot-pink clashes, airbrushed shadows and fine print grain.</em><br>
<a href="styles/chromatic-gesture-characters/style.json">style.json</a> · <a href="docs/copy-prompts/chromatic-gesture-characters.md">prompt</a> · <a href="styles/chromatic-gesture-characters/preview-9x16.jpg">9:16</a></p>
<p>Series: <a href="styles/chromatic-gesture-characters-part-02">Part 2</a> · <a href="styles/chromatic-gesture-characters-part-03">Part 3</a> · <a href="styles/chromatic-gesture-characters-part-04">Part 4</a> · <a href="styles/chromatic-gesture-characters-part-05">Part 5</a> · <a href="styles/chromatic-gesture-characters-part-06">Part 6</a> · <a href="styles/chromatic-gesture-characters-part-07">Part 7</a> · <a href="styles/chromatic-gesture-characters-part-08">Part 8</a> · <a href="styles/chromatic-gesture-characters-part-09">Part 9</a> · <a href="styles/chromatic-gesture-characters-part-10">Part 10</a> · <a href="styles/chromatic-gesture-characters-part-11">Part 11</a> · <a href="styles/chromatic-gesture-characters-part-12">Part 12</a> · <a href="styles/chromatic-gesture-characters-part-13">Part 13</a> · <a href="styles/chromatic-gesture-characters-part-14">Part 14</a> · <a href="styles/chromatic-gesture-characters-part-15">Part 15</a> · <a href="styles/chromatic-gesture-characters-part-16">Part 16</a> · <a href="styles/chromatic-gesture-characters-part-17">Part 17</a> · <a href="styles/chromatic-gesture-characters-part-18">Part 18</a> · <a href="styles/chromatic-gesture-characters-part-19">Part 19</a> · <a href="styles/chromatic-gesture-characters-part-20">Part 20</a> · <a href="styles/chromatic-gesture-characters-part-21">Part 21</a> · <a href="styles/chromatic-gesture-characters-part-22">Part 22</a> · <a href="styles/chromatic-gesture-characters-part-23">Part 23</a> · <a href="styles/chromatic-gesture-characters-part-24">Part 24</a> · <a href="styles/chromatic-gesture-characters-part-25">Part 25</a> · <a href="styles/chromatic-gesture-characters-part-26">Part 26</a> · <a href="styles/chromatic-gesture-characters-part-27">Part 27</a> · <a href="styles/chromatic-gesture-characters-part-28">Part 28</a> · <a href="styles/chromatic-gesture-characters-part-29">Part 29</a> · <a href="styles/chromatic-gesture-characters-part-30">Part 30</a> · <a href="styles/chromatic-gesture-characters-part-31">Part 31</a> · <a href="styles/chromatic-gesture-characters-part-32">Part 32</a> · <a href="styles/chromatic-gesture-characters-part-33">Part 33</a> · <a href="styles/chromatic-gesture-characters-part-34">Part 34</a> · <a href="styles/chromatic-gesture-characters-part-35">Part 35</a></p>
</td>
<td width="33%" valign="top">
<a id="chromatic-gesture-characters-part-27-set-02"></a>
<a href="styles/chromatic-gesture-characters-part-27-set-02"><img src="assets/thumbs/chromatic-gesture-characters-part-27-set-02-16x9.jpg" alt="Chromatic Gesture Characters — Part 27 Set 02 preview"></a>
<p><strong><a href="styles/chromatic-gesture-characters-part-27-set-02">Chromatic Gesture Characters — Part 27 Set 02</a></strong><br>
<em>Part 27 Set 2: a rhino with cloud horns, dice footprints, an opened heart and a palm cactus as exaggerated geometric figures in pink colour-clash grainy print.</em><br>
<a href="styles/chromatic-gesture-characters-part-27-set-02/style.json">style.json</a> · <a href="docs/copy-prompts/chromatic-gesture-characters-part-27-set-02.md">prompt</a> · <a href="styles/chromatic-gesture-characters-part-27-set-02/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="chromatic-gesture-characters-part-32-set-02"></a>
<a id="chromatic-gesture-characters-part-32-set-03"></a>
<a href="styles/chromatic-gesture-characters-part-32-set-02"><img src="assets/thumbs/chromatic-gesture-characters-part-32-set-02-16x9.jpg" alt="Chromatic Gesture Characters — Part 32 Set 02 preview"></a>
<p><strong><a href="styles/chromatic-gesture-characters-part-32-set-02">Chromatic Gesture Characters — Part 32 Set 02</a></strong><br>
<em>Part 32 Set 2: a reflection walking out of a mirror, a shadow doorway, a fold making volume and a giant balanced on blank space as exaggerated geometric figures in pink colour-clash grainy print.</em><br>
<a href="styles/chromatic-gesture-characters-part-32-set-02/style.json">style.json</a> · <a href="docs/copy-prompts/chromatic-gesture-characters-part-32-set-02.md">prompt</a> · <a href="styles/chromatic-gesture-characters-part-32-set-02/preview-9x16.jpg">9:16</a></p>
<p>Series: <a href="styles/chromatic-gesture-characters-part-32-set-03">Set 3</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="chromatic-gesture-characters-part-33-set-02"></a>
<a href="styles/chromatic-gesture-characters-part-33-set-02"><img src="assets/thumbs/chromatic-gesture-characters-part-33-set-02-16x9.jpg" alt="Chromatic Gesture Characters Part 33 Set 02 — Ordinary Things Unexpected Possibilities preview"></a>
<p><strong><a href="styles/chromatic-gesture-characters-part-33-set-02">Chromatic Gesture Characters Part 33 Set 02 — Ordinary Things Unexpected Possibilities</a></strong><br>
<em>Part 33 Set 2: a paperclip bird, candle butterfly, dice stairway and paint doorway as everyday objects with one impossible event, in monumental cut-shape print.</em><br>
<a href="styles/chromatic-gesture-characters-part-33-set-02/style.json">style.json</a> · <a href="docs/copy-prompts/chromatic-gesture-characters-part-33-set-02.md">prompt</a> · <a href="styles/chromatic-gesture-characters-part-33-set-02/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="chromatic-gesture-characters-part-36-set-02"></a>
<a href="styles/chromatic-gesture-characters-part-36-set-02"><img src="assets/thumbs/chromatic-gesture-characters-part-36-set-02-16x9.jpg" alt="Chromatic Gesture Characters Part36 Set02 — Inside Out preview"></a>
<p><strong><a href="styles/chromatic-gesture-characters-part-36-set-02">Chromatic Gesture Characters Part36 Set02 — Inside Out</a></strong><br>
<em>Part 36 Set 2: untangling brows, holding back a comment, releasing a breath and opening protective hands, shown through huge pink faces and compact blue-green bodies.</em><br>
<a href="styles/chromatic-gesture-characters-part-36-set-02/style.json">style.json</a> · <a href="docs/copy-prompts/chromatic-gesture-characters-part-36-set-02.md">prompt</a> · <a href="styles/chromatic-gesture-characters-part-36-set-02/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="chromatic-gesture-characters-part-36-set-03"></a>
<a href="styles/chromatic-gesture-characters-part-36-set-03"><img src="assets/thumbs/chromatic-gesture-characters-part-36-set-03-16x9.jpg" alt="Chromatic Gesture Characters Part36 Set03 — Beyond the Frame preview"></a>
<p><strong><a href="styles/chromatic-gesture-characters-part-36-set-03">Chromatic Gesture Characters Part36 Set03 — Beyond the Frame</a></strong><br>
<em>Part 36 Set 3: stretched human silhouettes pushing a frame open, meeting across distance, stepping out of a circuit and resting across pause bars, in pink, cobalt and emerald.</em><br>
<a href="styles/chromatic-gesture-characters-part-36-set-03/style.json">style.json</a> · <a href="docs/copy-prompts/chromatic-gesture-characters-part-36-set-03.md">prompt</a> · <a href="styles/chromatic-gesture-characters-part-36-set-03/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="chromatic-gesture-characters-part-36-set-04"></a>
<a href="styles/chromatic-gesture-characters-part-36-set-04"><img src="assets/thumbs/chromatic-gesture-characters-part-36-set-04-16x9.jpg" alt="Chromatic Gesture Characters Part36 Set04 — Small Rebellions preview"></a>
<p><strong><a href="styles/chromatic-gesture-characters-part-36-set-04">Chromatic Gesture Characters Part36 Set04 — Small Rebellions</a></strong><br>
<em>Part 36 Set 4: sparse surreal jokes: a reclining shadow, hands wringing a raincloud, a person emerging through paper and an anvil carried like a balloon.</em><br>
<a href="styles/chromatic-gesture-characters-part-36-set-04/style.json">style.json</a> · <a href="docs/copy-prompts/chromatic-gesture-characters-part-36-set-04.md">prompt</a> · <a href="styles/chromatic-gesture-characters-part-36-set-04/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="blue-veil-editorial"></a>
<a id="blue-veil-editorial-set-02"></a>
<a id="blue-veil-editorial-set-03"></a>
<a id="blue-veil-editorial-set-04"></a>
<a href="styles/blue-veil-editorial"><img src="assets/thumbs/blue-veil-editorial-16x9.jpg" alt="Blue Veil Editorial preview"></a>
<p><strong><a href="styles/blue-veil-editorial">Blue Veil Editorial</a></strong><br>
<em>Ice-blue monochrome photography seen through hammered glass: clear apertures cut into diffused midnight-blue masses, with compact white hand-cut lettering.</em><br>
<a href="styles/blue-veil-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/blue-veil-editorial.md">prompt</a> · <a href="styles/blue-veil-editorial/preview-9x16.jpg">9:16</a></p>
<p>Series: <a href="styles/blue-veil-editorial-set-02">Set 2</a> · <a href="styles/blue-veil-editorial-set-03">Set 3</a> · <a href="styles/blue-veil-editorial-set-04">Set 4</a></p>
</td>
<td width="33%" valign="top">
<a id="chromatic-halftone-haze"></a>
<a id="chromatic-halftone-haze-set-02"></a>
<a id="chromatic-halftone-haze-set-03"></a>
<a id="chromatic-halftone-haze-set-04"></a>
<a id="chromatic-halftone-haze-set-05"></a>
<a id="chromatic-halftone-haze-set-06"></a>
<a id="chromatic-halftone-haze-set-07"></a>
<a id="chromatic-halftone-haze-set-08"></a>
<a id="chromatic-halftone-haze-set-09"></a>
<a href="styles/chromatic-halftone-haze"><img src="assets/thumbs/chromatic-halftone-haze-16x9.jpg" alt="Chromatic Halftone Haze preview"></a>
<p><strong><a href="styles/chromatic-halftone-haze">Chromatic Halftone Haze</a></strong><br>
<em>High-contrast photography rebuilt from dense CMYK halftone dots, with creamy blurred megatype crossing the subject against sharp tight black text, in sound, force, bloom and concrete themes.</em><br>
<a href="styles/chromatic-halftone-haze/style.json">style.json</a> · <a href="docs/copy-prompts/chromatic-halftone-haze.md">prompt</a> · <a href="styles/chromatic-halftone-haze/preview-9x16.jpg">9:16</a></p>
<p>Series: <a href="styles/chromatic-halftone-haze-set-02">Set 2</a> · <a href="styles/chromatic-halftone-haze-set-03">Set 3</a> · <a href="styles/chromatic-halftone-haze-set-04">Set 4</a> · <a href="styles/chromatic-halftone-haze-set-05">Set 5</a> · <a href="styles/chromatic-halftone-haze-set-06">Set 6</a> · <a href="styles/chromatic-halftone-haze-set-07">Set 7</a> · <a href="styles/chromatic-halftone-haze-set-08">Set 8</a> · <a href="styles/chromatic-halftone-haze-set-09">Set 9</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="monumental-editorial-set-03"></a>
<a href="styles/monumental-editorial-set-03"><img src="assets/thumbs/monumental-editorial-set-03-16x9.jpg" alt="Monumental Editorial — Set 03 preview"></a>
<p><strong><a href="styles/monumental-editorial-set-03">Monumental Editorial — Set 03</a></strong><br>
<em>Set 3: wet clay, fire, sunlit architecture and airborne silk, in clean condensed white monumental type that shifts material, scale and color field per case.</em><br>
<a href="styles/monumental-editorial-set-03/style.json">style.json</a> · <a href="docs/copy-prompts/monumental-editorial-set-03.md">prompt</a> · <a href="styles/monumental-editorial-set-03/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="slice-signal-editorial"></a>
<a id="slice-signal-editorial-set-02"></a>
<a href="styles/slice-signal-editorial"><img src="assets/thumbs/slice-signal-editorial-16x9.jpg" alt="Slice Signal Editorial preview"></a>
<p><strong><a href="styles/slice-signal-editorial">Slice Signal Editorial</a></strong><br>
<em>Experimental editorial posters with oversized condensed headlines, scarlet blocks, and photograph subjects cut by vertical slices.</em><br>
<a href="styles/slice-signal-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/slice-signal-editorial.md">prompt</a> · <a href="styles/slice-signal-editorial/preview-9x16.jpg">9:16</a></p>
<p>Series: <a href="styles/slice-signal-editorial-set-02">Set 2</a></p>
</td>
<td width="33%" valign="top">
<a id="cream-curve-editorial"></a>
<a id="cream-curve-editorial-set-02"></a>
<a href="styles/cream-curve-editorial"><img src="assets/thumbs/cream-curve-editorial-16x9.jpg" alt="Cream Curve Editorial preview"></a>
<p><strong><a href="styles/cream-curve-editorial">Cream Curve Editorial</a></strong><br>
<em>Sunlit editorial posters shaped by monumental condensed cream lettering, elastic curves, and subject/type depth exchanges.</em><br>
<a href="styles/cream-curve-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/cream-curve-editorial.md">prompt</a> · <a href="styles/cream-curve-editorial/preview-9x16.jpg">9:16</a></p>
<p>Series: <a href="styles/cream-curve-editorial-set-02">Set 2</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="blurred-speed-megatype"></a>
<a href="styles/blurred-speed-megatype"><img src="assets/thumbs/blurred-speed-megatype-16x9.jpg" alt="Blurred Speed Megatype preview"></a>
<p><strong><a href="styles/blurred-speed-megatype">Blurred Speed Megatype</a></strong><br>
<em>Sports gear frozen in sharp close-up while long-exposure streaks, gradient color fields and giant white geometric type convey speed.</em><br>
<a href="styles/blurred-speed-megatype/style.json">style.json</a> · <a href="docs/copy-prompts/blurred-speed-megatype.md">prompt</a> · <a href="styles/blurred-speed-megatype/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="elastic-type-aperture"></a>
<a href="styles/elastic-type-aperture"><img src="assets/thumbs/elastic-type-aperture-16x9.jpg" alt="Elastic Type Aperture preview"></a>
<p><strong><a href="styles/elastic-type-aperture">Elastic Type Aperture</a></strong><br>
<em>Elastic white megatype on black opens a dynamic window around low-angle full-color street-life photography of riders, courts and movement.</em><br>
<a href="styles/elastic-type-aperture/style.json">style.json</a> · <a href="docs/copy-prompts/elastic-type-aperture.md">prompt</a> · <a href="styles/elastic-type-aperture/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="acid-serif-playground"></a>
<a href="styles/acid-serif-playground"><img src="assets/thumbs/acid-serif-playground-16x9.jpg" alt="Acid Serif Playground preview"></a>
<p><strong><a href="styles/acid-serif-playground">Acid Serif Playground</a></strong><br>
<em>Grainy ground-level lifestyle action layered with monumental white serif words, electric-green calligraphic interruptions and one playful tactile symbol per poster.</em><br>
<a href="styles/acid-serif-playground/style.json">style.json</a> · <a href="docs/copy-prompts/acid-serif-playground.md">prompt</a> · <a href="styles/acid-serif-playground/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="kinetic-ribbon-megatype"></a>
<a href="styles/kinetic-ribbon-megatype"><img src="assets/thumbs/kinetic-ribbon-megatype-16x9.jpg" alt="Kinetic Ribbon Megatype preview"></a>
<p><strong><a href="styles/kinetic-ribbon-megatype">Kinetic Ribbon Megatype</a></strong><br>
<em>Dark oversized italic type on cold white with a realistic floating subject and fluorescent 3D ribbons that become motion, scent or sound waves for each theme.</em><br>
<a href="styles/kinetic-ribbon-megatype/style.json">style.json</a> · <a href="docs/copy-prompts/kinetic-ribbon-megatype.md">prompt</a> · <a href="styles/kinetic-ribbon-megatype/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="gilded-extrusion-athlete-type"></a>
<a href="styles/gilded-extrusion-athlete-type"><img src="assets/thumbs/gilded-extrusion-athlete-type-16x9.jpg" alt="Gilded Extrusion Athlete Type preview"></a>
<p><strong><a href="styles/gilded-extrusion-athlete-type">Gilded Extrusion Athlete Type</a></strong><br>
<em>Black and warm-metal typography treated as spatial architecture, surfaces or sequential slices around athlete photography of fencers, gymnasts, volleyball and sprinters.</em><br>
<a href="styles/gilded-extrusion-athlete-type/style.json">style.json</a> · <a href="docs/copy-prompts/gilded-extrusion-athlete-type.md">prompt</a> · <a href="styles/gilded-extrusion-athlete-type/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="cyan-halftone-street-action"></a>
<a href="styles/cyan-halftone-street-action"><img src="assets/thumbs/cyan-halftone-street-action-16x9.jpg" alt="Cyan Halftone Street Action preview"></a>
<p><strong><a href="styles/cyan-halftone-street-action">Cyan Halftone Street Action</a></strong><br>
<em>Playful extreme-wide street-sport photography with cold cyan architecture, white diagonal repeat-text ribbons and oversized condensed type under a fine black halftone screen.</em><br>
<a href="styles/cyan-halftone-street-action/style.json">style.json</a> · <a href="docs/copy-prompts/cyan-halftone-street-action.md">prompt</a> · <a href="styles/cyan-halftone-street-action/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="kraft-interior-perspective-type"></a>
<a href="styles/kraft-interior-perspective-type"><img src="assets/thumbs/kraft-interior-perspective-type-16x9.jpg" alt="Kraft Interior Perspective Type preview"></a>
<p><strong><a href="styles/kraft-interior-perspective-type">Kraft Interior Perspective Type</a></strong><br>
<em>Immersive inside-package photography where folded kraft walls become the type stage around a bright opening, with a person and meaningful object crossing between outside and lens.</em><br>
<a href="styles/kraft-interior-perspective-type/style.json">style.json</a> · <a href="docs/copy-prompts/kraft-interior-perspective-type.md">prompt</a> · <a href="styles/kraft-interior-perspective-type/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="retro-grossout-pop-cartoon"></a>
<a href="styles/retro-grossout-pop-cartoon"><img src="assets/thumbs/retro-grossout-pop-cartoon-16x9.jpg" alt="Retro Gross-Out Pop Cartoon preview"></a>
<p><strong><a href="styles/retro-grossout-pop-cartoon">Retro Gross-Out Pop Cartoon</a></strong><br>
<em>Retro American novelty-cartoon poster with one oversized absurd character, elastic anatomy, huge slanted lettering, checkerboard bands, starbursts and a cream-red-yellow palette.</em><br>
<a href="styles/retro-grossout-pop-cartoon/style.json">style.json</a> · <a href="docs/copy-prompts/retro-grossout-pop-cartoon.md">prompt</a> · <a href="styles/retro-grossout-pop-cartoon/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="pastel-pulp-triptych-action-poster-style"></a>
<a href="styles/pastel-pulp-triptych-action-poster-style"><img src="assets/thumbs/pastel-pulp-triptych-action-poster-style-16x9.jpg" alt="Pastel Pulp Triptych Action Poster Style preview"></a>
<p><strong><a href="styles/pastel-pulp-triptych-action-poster-style">Pastel Pulp Triptych Action Poster Style</a></strong><br>
<em>Retro comic poster with overlapping panels, extreme close-ups, a full-body action beat, pastel cyan-pink-mustard blocking, heavy ink contours and distressed screenprint texture.</em><br>
<a href="styles/pastel-pulp-triptych-action-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/pastel-pulp-triptych-action-poster-style.md">prompt</a> · <a href="styles/pastel-pulp-triptych-action-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="neon-liquid-interface-dossier-style"></a>
<a href="styles/neon-liquid-interface-dossier-style"><img src="assets/thumbs/neon-liquid-interface-dossier-style-16x9.jpg" alt="Neon Liquid Interface Dossier preview"></a>
<p><strong><a href="styles/neon-liquid-interface-dossier-style">Neon Liquid Interface Dossier</a></strong><br>
<em>Cyber-editorial poster with a monumental monochrome portrait, liquid-metal anatomy, one molten neon color event, geometric type, halftone inspection lenses and fine interface annotations.</em><br>
<a href="styles/neon-liquid-interface-dossier-style/style.json">style.json</a> · <a href="docs/copy-prompts/neon-liquid-interface-dossier-style.md">prompt</a> · <a href="styles/neon-liquid-interface-dossier-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="gritty-mint-fisheye-newsstand-editorial"></a>
<a href="styles/gritty-mint-fisheye-newsstand-editorial"><img src="assets/thumbs/gritty-mint-fisheye-newsstand-editorial-16x9.jpg" alt="Gritty Mint Fisheye Newsstand Editorial preview"></a>
<p><strong><a href="styles/gritty-mint-fisheye-newsstand-editorial">Gritty Mint Fisheye Newsstand Editorial</a></strong><br>
<em>Late-1960s counterculture magazine cover with an oversized cream masthead, circular fisheye documentary photo, mint reflective surfaces, angled black captions and a red stamp.</em><br>
<a href="styles/gritty-mint-fisheye-newsstand-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/gritty-mint-fisheye-newsstand-editorial.md">prompt</a> · <a href="styles/gritty-mint-fisheye-newsstand-editorial/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="mint-low-angle-editorial"></a>
<a href="styles/mint-low-angle-editorial"><img src="assets/thumbs/mint-low-angle-editorial-16x9.jpg" alt="Mint Low-Angle Editorial preview"></a>
<p><strong><a href="styles/mint-low-angle-editorial">Mint Low-Angle Editorial</a></strong><br>
<em>Photographic editorial poster with a monumental low-angle portrait, fluorescent mint condensed type, smoky grey-lavender haze, masked headline depth and sparse asymmetric event info.</em><br>
<a href="styles/mint-low-angle-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/mint-low-angle-editorial.md">prompt</a> · <a href="styles/mint-low-angle-editorial/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="riot-ink-screenprint-collage"></a>
<a href="styles/riot-ink-screenprint-collage"><img src="assets/thumbs/riot-ink-screenprint-collage-16x9.jpg" alt="Riot Ink Screenprint Collage preview"></a>
<p><strong><a href="styles/riot-ink-screenprint-collage">Riot Ink Screenprint Collage</a></strong><br>
<em>Punk-zine poster with an oversized thresholded photo hero, carbon-black, acid-yellow, scarlet and cream spot inks, a monumental lower headline band and hand-painted screenprint distress.</em><br>
<a href="styles/riot-ink-screenprint-collage/style.json">style.json</a> · <a href="docs/copy-prompts/riot-ink-screenprint-collage.md">prompt</a> · <a href="styles/riot-ink-screenprint-collage/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="charcoal-volt-open-frame-photo-poster-style"></a>
<a href="styles/charcoal-volt-open-frame-photo-poster-style"><img src="assets/thumbs/charcoal-volt-open-frame-photo-poster-style-16x9.jpg" alt="Charcoal Volt Open-Frame Photo Poster Style preview"></a>
<p><strong><a href="styles/charcoal-volt-open-frame-photo-poster-style">Charcoal Volt Open-Frame Photo Poster Style</a></strong><br>
<em>Sparse low-key photo poster with a charcoal field, one bottom-centered subject, monumental volt-lime geometric type and a thin interrupted frame linking image and message.</em><br>
<a href="styles/charcoal-volt-open-frame-photo-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/charcoal-volt-open-frame-photo-poster-style.md">prompt</a> · <a href="styles/charcoal-volt-open-frame-photo-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="editorial-photo-mask-wordstack"></a>
<a href="styles/editorial-photo-mask-wordstack"><img src="assets/thumbs/editorial-photo-mask-wordstack-16x9.jpg" alt="Editorial Photo-Mask Wordstack preview"></a>
<p><strong><a href="styles/editorial-photo-mask-wordstack">Editorial Photo-Mask Wordstack</a></strong><br>
<em>Fashion-editorial poster with three stacked rows of monumental rounded grotesk letters clipping one continuous macro photograph, white gutters, vertical metadata and an oxblood-neutral palette.</em><br>
<a href="styles/editorial-photo-mask-wordstack/style.json">style.json</a> · <a href="docs/copy-prompts/editorial-photo-mask-wordstack.md">prompt</a> · <a href="styles/editorial-photo-mask-wordstack/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="violet-manga-character-dossier"></a>
<a href="styles/violet-manga-character-dossier"><img src="assets/thumbs/violet-manga-character-dossier-16x9.jpg" alt="Violet Manga Character Dossier preview"></a>
<p><strong><a href="styles/violet-manga-character-dossier">Violet Manga Character Dossier</a></strong><br>
<em>Collectible character-profile poster with a dominant cel-ink hero portrait, oversized cropped type, modular dossier panels, a narrow identity rail and violet-black print on warm white.</em><br>
<a href="styles/violet-manga-character-dossier/style.json">style.json</a> · <a href="docs/copy-prompts/violet-manga-character-dossier.md">prompt</a> · <a href="styles/violet-manga-character-dossier/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="white-halftone-megatype-fashion-poster-style"></a>
<a href="styles/white-halftone-megatype-fashion-poster-style"><img src="assets/thumbs/white-halftone-megatype-fashion-poster-style-16x9.jpg" alt="White Halftone Megatype Fashion Poster preview"></a>
<p><strong><a href="styles/white-halftone-megatype-fashion-poster-style">White Halftone Megatype Fashion Poster</a></strong><br>
<em>High-key fashion poster on a white halftone stage with one monumental ultra-condensed black headline, pale perspective echoes, event microcopy and a full-body subject with a sculptural prop.</em><br>
<a href="styles/white-halftone-megatype-fashion-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/white-halftone-megatype-fashion-poster-style.md">prompt</a> · <a href="styles/white-halftone-megatype-fashion-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="editorial-national-team-matchday-collage"></a>
<a href="styles/editorial-national-team-matchday-collage"><img src="assets/thumbs/editorial-national-team-matchday-collage-16x9.jpg" alt="Editorial National Team Matchday Collage preview"></a>
<p><strong><a href="styles/editorial-national-team-matchday-collage">Editorial National Team Matchday Collage</a></strong><br>
<em>Refined football matchday poster with warm paper space, an asymmetric stack of hard-edged photo panels, three athlete scales, a partly hidden display-serif word and sparse metadata.</em><br>
<a href="styles/editorial-national-team-matchday-collage/style.json">style.json</a> · <a href="docs/copy-prompts/editorial-national-team-matchday-collage.md">prompt</a> · <a href="styles/editorial-national-team-matchday-collage/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="noir-type-wall-statue-collage-style"></a>
<a href="styles/noir-type-wall-statue-collage-style"><img src="assets/thumbs/noir-type-wall-statue-collage-style-16x9.jpg" alt="Noir Type Wall Statue Collage Style preview"></a>
<p><strong><a href="styles/noir-type-wall-statue-collage-style">Noir Type Wall Statue Collage Style</a></strong><br>
<em>Dark streetwear drop poster with a repeated headline stacked into a full-canvas wall of heavy condensed rows, solid and outline, behind a monumental rust-bronze statue photo.</em><br>
<a href="styles/noir-type-wall-statue-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/noir-type-wall-statue-collage-style.md">prompt</a> · <a href="styles/noir-type-wall-statue-collage-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="neon-fluid-cyber-diagnostic-poster-style"></a>
<a href="styles/neon-fluid-cyber-diagnostic-poster-style"><img src="assets/thumbs/neon-fluid-cyber-diagnostic-poster-style-16x9.jpg" alt="Neon Fluid Cyber Diagnostic Poster preview"></a>
<p><strong><a href="styles/neon-fluid-cyber-diagnostic-poster-style">Neon Fluid Cyber Diagnostic Poster</a></strong><br>
<em>Retro-futurist technical dossier poster: monochrome industrial photo, one liquid-spectrum glow, cropped square type, circular magnifiers, circuit annotations and photocopy grain.</em><br>
<a href="styles/neon-fluid-cyber-diagnostic-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/neon-fluid-cyber-diagnostic-poster-style.md">prompt</a> · <a href="styles/neon-fluid-cyber-diagnostic-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="crimson-grid-gloss-macro-tech-poster-style"></a>
<a href="styles/crimson-grid-gloss-macro-tech-poster-style"><img src="assets/thumbs/crimson-grid-gloss-macro-tech-poster-style-16x9.jpg" alt="Crimson Grid Gloss Macro Tech Poster preview"></a>
<p><strong><a href="styles/crimson-grid-gloss-macro-tech-poster-style">Crimson Grid Gloss Macro Tech Poster</a></strong><br>
<em>Dense retro-future poster pairing an oversized glossy macro photograph with a narrow technical rail, thin white rounded grids, saturated crimson field and light print grain.</em><br>
<a href="styles/crimson-grid-gloss-macro-tech-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/crimson-grid-gloss-macro-tech-poster-style.md">prompt</a> · <a href="styles/crimson-grid-gloss-macro-tech-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="navy-crimson-halftone-character-dossier-style"></a>
<a href="styles/navy-crimson-halftone-character-dossier-style"><img src="assets/thumbs/navy-crimson-halftone-character-dossier-style-16x9.jpg" alt="Navy Crimson Halftone Character Dossier preview"></a>
<p><strong><a href="styles/navy-crimson-halftone-character-dossier-style">Navy Crimson Halftone Character Dossier</a></strong><br>
<em>Dense anime dossier poster with a large cel-shaded portrait, three narrow cinematic panels, cropped crimson lettering, paper-cut symbols and red trajectory lines on navy halftone.</em><br>
<a href="styles/navy-crimson-halftone-character-dossier-style/style.json">style.json</a> · <a href="docs/copy-prompts/navy-crimson-halftone-character-dossier-style.md">prompt</a> · <a href="styles/navy-crimson-halftone-character-dossier-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="electric-blue-selection-fashion-editorial"></a>
<a href="styles/electric-blue-selection-fashion-editorial"><img src="assets/thumbs/electric-blue-selection-fashion-editorial-16x9.jpg" alt="Electric Blue Selection Fashion Editorial preview"></a>
<p><strong><a href="styles/electric-blue-selection-fashion-editorial">Electric Blue Selection Fashion Editorial</a></strong><br>
<em>Monochrome fashion-magazine cover with an oversized blurred environmental portrait, a sharp color subject inset, condensed type and an electric-blue dashed selection marquee.</em><br>
<a href="styles/electric-blue-selection-fashion-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/electric-blue-selection-fashion-editorial.md">prompt</a> · <a href="styles/electric-blue-selection-fashion-editorial/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="pixel-select-editorial-cover"></a>
<a href="styles/pixel-select-editorial-cover"><img src="assets/thumbs/pixel-select-editorial-cover-16x9.jpg" alt="Pixel Select Editorial Cover preview"></a>
<p><strong><a href="styles/pixel-select-editorial-cover">Pixel Select Editorial Cover</a></strong><br>
<em>Fashion-magazine cover where a monochrome photo breaks into coarse pixel mosaic while a sharp soft-colored portrait sits in a vivid blue selection marquee, with oversize masthead type.</em><br>
<a href="styles/pixel-select-editorial-cover/style.json">style.json</a> · <a href="docs/copy-prompts/pixel-select-editorial-cover.md">prompt</a> · <a href="styles/pixel-select-editorial-cover/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="azure-distorted-serif-anime-editorial"></a>
<a href="styles/azure-distorted-serif-anime-editorial"><img src="assets/thumbs/azure-distorted-serif-anime-editorial-16x9.jpg" alt="Azure Distorted Serif Anime Editorial preview"></a>
<p><strong><a href="styles/azure-distorted-serif-anime-editorial">Azure Distorted Serif Anime Editorial</a></strong><br>
<em>Cool anime editorial poster pairing oversized distorted high-fashion serif type with quiet cel-shaded character scenes, cream margins, cyan architectural panels and navy shadows.</em><br>
<a href="styles/azure-distorted-serif-anime-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/azure-distorted-serif-anime-editorial.md">prompt</a> · <a href="styles/azure-distorted-serif-anime-editorial/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="monumental-cutout-travel-editorial"></a>
<a href="styles/monumental-cutout-travel-editorial"><img src="assets/thumbs/monumental-cutout-travel-editorial-16x9.jpg" alt="Monumental Cutout Travel Editorial preview"></a>
<p><strong><a href="styles/monumental-cutout-travel-editorial">Monumental Cutout Travel Editorial</a></strong><br>
<em>Retro travel-editorial poster with a monumental low-angle photo, oversized pale-blue type, a subject cutout crossing layers, a scenic photo window and aged-paper grain.</em><br>
<a href="styles/monumental-cutout-travel-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/monumental-cutout-travel-editorial.md">prompt</a> · <a href="styles/monumental-cutout-travel-editorial/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="acid-yellow-monument-punk-collage-style"></a>
<a href="styles/acid-yellow-monument-punk-collage-style"><img src="assets/thumbs/acid-yellow-monument-punk-collage-style-16x9.jpg" alt="Acid Yellow Monument Punk Collage preview"></a>
<p><strong><a href="styles/acid-yellow-monument-punk-collage-style">Acid Yellow Monument Punk Collage</a></strong><br>
<em>Dense underground-editorial poster with a monumental monochrome cutout, one horizontal photo splice, acid-yellow type attacks, technical micrographics and rough photocopy grain.</em><br>
<a href="styles/acid-yellow-monument-punk-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/acid-yellow-monument-punk-collage-style.md">prompt</a> · <a href="styles/acid-yellow-monument-punk-collage-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="minimal-grain-speedline-sports-poster"></a>
<a href="styles/minimal-grain-speedline-sports-poster"><img src="assets/thumbs/minimal-grain-speedline-sports-poster-16x9.jpg" alt="Minimal Grain Speedline Sports Poster preview"></a>
<p><strong><a href="styles/minimal-grain-speedline-sports-poster">Minimal Grain Speedline Sports Poster</a></strong><br>
<em>Sparse sports poster with an expansive warm-white grain field, one low high-contrast action photo, long horizontal speed bands, tiny tracked uppercase type and one accent color.</em><br>
<a href="styles/minimal-grain-speedline-sports-poster/style.json">style.json</a> · <a href="docs/copy-prompts/minimal-grain-speedline-sports-poster.md">prompt</a> · <a href="styles/minimal-grain-speedline-sports-poster/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="pink-anime-f1-driver-dossier-style"></a>
<a href="styles/pink-anime-f1-driver-dossier-style"><img src="assets/thumbs/pink-anime-f1-driver-dossier-style-16x9.jpg" alt="Pink Anime F1 Driver Dossier Style preview"></a>
<p><strong><a href="styles/pink-anime-f1-driver-dossier-style">Pink Anime F1 Driver Dossier Style</a></strong><br>
<em>Collectible F1 poster pairing an open-wheel car in low three-quarter view with an anime-cartoon driver holding a helmet, giant italic driver-name type and pink palette.</em><br>
<a href="styles/pink-anime-f1-driver-dossier-style/style.json">style.json</a> · <a href="docs/copy-prompts/pink-anime-f1-driver-dossier-style.md">prompt</a> · <a href="styles/pink-anime-f1-driver-dossier-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="pink-anime-performance-car-spec-poster-style"></a>
<a href="styles/pink-anime-performance-car-spec-poster-style"><img src="assets/thumbs/pink-anime-performance-car-spec-poster-style-16x9.jpg" alt="Pink Anime Performance Car Spec Poster Style preview"></a>
<p><strong><a href="styles/pink-anime-performance-car-spec-poster-style">Pink Anime Performance Car Spec Poster Style</a></strong><br>
<em>Collectible car dossier poster pairing a glossy low three-quarter performance car with a full-body cel-shaded anime heroine, giant italic model code on cream and hot magenta.</em><br>
<a href="styles/pink-anime-performance-car-spec-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/pink-anime-performance-car-spec-poster-style.md">prompt</a> · <a href="styles/pink-anime-performance-car-spec-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="neon-sky-fisheye-type-poster"></a>
<a href="styles/neon-sky-fisheye-type-poster"><img src="assets/thumbs/neon-sky-fisheye-type-poster-16x9.jpg" alt="Neon Sky Fisheye Type Poster preview"></a>
<p><strong><a href="styles/neon-sky-fisheye-type-poster">Neon Sky Fisheye Type Poster</a></strong><br>
<em>Photo poster from extreme low-angle fisheye shots, one foreshortened subject, enormous fluorescent-yellow grotesk type on a saturated cyan-blue field with grainy print finish.</em><br>
<a href="styles/neon-sky-fisheye-type-poster/style.json">style.json</a> · <a href="docs/copy-prompts/neon-sky-fisheye-type-poster.md">prompt</a> · <a href="styles/neon-sky-fisheye-type-poster/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="neon-teal-crimson-manga-slice-poster"></a>
<a href="styles/neon-teal-crimson-manga-slice-poster"><img src="assets/thumbs/neon-teal-crimson-manga-slice-poster-16x9.jpg" alt="Neon Teal Crimson Manga Slice Poster preview"></a>
<p><strong><a href="styles/neon-teal-crimson-manga-slice-poster">Neon Teal Crimson Manga Slice Poster</a></strong><br>
<em>Manga poster with a single foreshortened character, cyan-teal cel shading, deep navy shadows, crimson display lettering and thick black diagonal slices on pure black.</em><br>
<a href="styles/neon-teal-crimson-manga-slice-poster/style.json">style.json</a> · <a href="docs/copy-prompts/neon-teal-crimson-manga-slice-poster.md">prompt</a> · <a href="styles/neon-teal-crimson-manga-slice-poster/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="cyan-cream-barcode-sport-editorial"></a>
<a href="styles/cyan-cream-barcode-sport-editorial"><img src="assets/thumbs/cyan-cream-barcode-sport-editorial-16x9.jpg" alt="Cyan Cream Barcode Sport Editorial preview"></a>
<p><strong><a href="styles/cyan-cream-barcode-sport-editorial">Cyan Cream Barcode Sport Editorial</a></strong><br>
<em>High-energy sport ad poster with saturated low-angle fashion photography, massive black geometric headline type, cream margins, cyan color bands and barcode-like edge marks.</em><br>
<a href="styles/cyan-cream-barcode-sport-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/cyan-cream-barcode-sport-editorial.md">prompt</a> · <a href="styles/cyan-cream-barcode-sport-editorial/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="electric-blue-liquid-frame-product-poster-style"></a>
<a href="styles/electric-blue-liquid-frame-product-poster-style"><img src="assets/thumbs/electric-blue-liquid-frame-product-poster-style-16x9.jpg" alt="Electric Blue Liquid Frame Product Poster preview"></a>
<p><strong><a href="styles/electric-blue-liquid-frame-product-poster-style">Electric Blue Liquid Frame Product Poster</a></strong><br>
<em>Saturated blue commercial poster placing a clean central product and bold white type in a tilted window framed by glossy liquid product fragments, bubbles and droplets.</em><br>
<a href="styles/electric-blue-liquid-frame-product-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/electric-blue-liquid-frame-product-poster-style.md">prompt</a> · <a href="styles/electric-blue-liquid-frame-product-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="skyborne-woven-megasculpt-playground-style"></a>
<a href="styles/skyborne-woven-megasculpt-playground-style"><img src="assets/thumbs/skyborne-woven-megasculpt-playground-style-16x9.jpg" alt="Skyborne Woven Megasculpt Playground Style preview"></a>
<p><strong><a href="styles/skyborne-woven-megasculpt-playground-style">Skyborne Woven Megasculpt Playground Style</a></strong><br>
<em>Surreal high-altitude 3D poster with floating platforms over a cloud ocean, enormous white woven sculptures, tiny human figures, sky-blue gradients and optimistic advertising light.</em><br>
<a href="styles/skyborne-woven-megasculpt-playground-style/style.json">style.json</a> · <a href="docs/copy-prompts/skyborne-woven-megasculpt-playground-style.md">prompt</a> · <a href="styles/skyborne-woven-megasculpt-playground-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="scarlet-pixel-megatype-product-poster-style"></a>
<a href="styles/scarlet-pixel-megatype-product-poster-style"><img src="assets/thumbs/scarlet-pixel-megatype-product-poster-style-16x9.jpg" alt="Scarlet Pixel Megatype Product Poster Style preview"></a>
<p><strong><a href="styles/scarlet-pixel-megatype-product-poster-style">Scarlet Pixel Megatype Product Poster Style</a></strong><br>
<em>Product poster on off-white with colossal scarlet block type, an oversized isometric pixel-art product hero, thick stair-step outlines, arcade color panels and a hard shadow.</em><br>
<a href="styles/scarlet-pixel-megatype-product-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/scarlet-pixel-megatype-product-poster-style.md">prompt</a> · <a href="styles/scarlet-pixel-megatype-product-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="saturated-diagonal-poster"></a>
<a href="styles/saturated-diagonal-poster"><img src="assets/thumbs/saturated-diagonal-poster-16x9.jpg" alt="Saturated Diagonal Poster preview"></a>
<p><strong><a href="styles/saturated-diagonal-poster">Saturated Diagonal Poster</a></strong><br>
<em>Editorial poster with a single oversized cropped subject, hard diagonal color panels, monumental compressed type, sparse white icons and print-textured photomontage lighting.</em><br>
<a href="styles/saturated-diagonal-poster/style.json">style.json</a> · <a href="docs/copy-prompts/saturated-diagonal-poster.md">prompt</a> · <a href="styles/saturated-diagonal-poster/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="hot-orange-doodle-type-poster-style"></a>
<a href="styles/hot-orange-doodle-type-poster-style"><img src="assets/thumbs/hot-orange-doodle-type-poster-style-16x9.jpg" alt="Hot Orange Doodle Type Poster Style preview"></a>
<p><strong><a href="styles/hot-orange-doodle-type-poster-style">Hot Orange Doodle Type Poster Style</a></strong><br>
<em>Loud two-color screenprint poster with a hot orange field, oversized distressed black display type, thick cartoon line art and small hand-cut marks in a dense event hierarchy.</em><br>
<a href="styles/hot-orange-doodle-type-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/hot-orange-doodle-type-poster-style.md">prompt</a> · <a href="styles/hot-orange-doodle-type-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="electric-gradient-lowpoly-editorial-poster-style"></a>
<a href="styles/electric-gradient-lowpoly-editorial-poster-style"><img src="assets/thumbs/electric-gradient-lowpoly-editorial-poster-style-16x9.jpg" alt="Electric Gradient Lowpoly Editorial Poster Style preview"></a>
<p><strong><a href="styles/electric-gradient-lowpoly-editorial-poster-style">Electric Gradient Lowpoly Editorial Poster Style</a></strong><br>
<em>Sparse editorial poster with a rounded field, cobalt-to-violet gradients, one oversized low-poly subject, a heavy black negative-space block and acid-yellow sans type.</em><br>
<a href="styles/electric-gradient-lowpoly-editorial-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/electric-gradient-lowpoly-editorial-poster-style.md">prompt</a> · <a href="styles/electric-gradient-lowpoly-editorial-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="acid-yellow-brush-comic-zine-style"></a>
<a href="styles/acid-yellow-brush-comic-zine-style"><img src="assets/thumbs/acid-yellow-brush-comic-zine-style-16x9.jpg" alt="Acid Yellow Brush Comic Zine preview"></a>
<p><strong><a href="styles/acid-yellow-brush-comic-zine-style">Acid Yellow Brush Comic Zine</a></strong><br>
<em>Flat comic-zine poster on acid-yellow paper with huge black brush lettering, gray halftone shapes, pink rubber-hose cartoon figures and one grayscale photocopied prop insert.</em><br>
<a href="styles/acid-yellow-brush-comic-zine-style/style.json">style.json</a> · <a href="docs/copy-prompts/acid-yellow-brush-comic-zine-style.md">prompt</a> · <a href="styles/acid-yellow-brush-comic-zine-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="luminous-atlas-bureau"></a>
<a href="styles/luminous-atlas-bureau"><img src="assets/thumbs/luminous-atlas-bureau-16x9.jpg" alt="Luminous Atlas Bureau preview"></a>
<p><strong><a href="styles/luminous-atlas-bureau">Luminous Atlas Bureau</a></strong><br>
<em>Clean editorial poster with oversized black institutional type, pale paper, narrow archival marginalia and a single luminous violet-blue specimen rendered like a dream object.</em><br>
<a href="styles/luminous-atlas-bureau/style.json">style.json</a> · <a href="docs/copy-prompts/luminous-atlas-bureau.md">prompt</a> · <a href="styles/luminous-atlas-bureau/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="bold-black-type-fisheye-retail-poster-style"></a>
<a href="styles/bold-black-type-fisheye-retail-poster-style"><img src="assets/thumbs/bold-black-type-fisheye-retail-poster-style-16x9.jpg" alt="Bold Black Type Fisheye Retail Poster Style preview"></a>
<p><strong><a href="styles/bold-black-type-fisheye-retail-poster-style">Bold Black Type Fisheye Retail Poster Style</a></strong><br>
<em>Clean retail poster with massive black condensed type on white, studio cutout photography, fisheye product reach, saturated wardrobe accents and one circular sale badge.</em><br>
<a href="styles/bold-black-type-fisheye-retail-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/bold-black-type-fisheye-retail-poster-style.md">prompt</a> · <a href="styles/bold-black-type-fisheye-retail-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="grainy-ui-polaroid-lookbook-style"></a>
<a href="styles/grainy-ui-polaroid-lookbook-style"><img src="assets/thumbs/grainy-ui-polaroid-lookbook-style-16x9.jpg" alt="Grainy UI Polaroid Lookbook Style preview"></a>
<p><strong><a href="styles/grainy-ui-polaroid-lookbook-style">Grainy UI Polaroid Lookbook Style</a></strong><br>
<em>Vertical fashion-lookbook collage on a dark gritty field, with an oversized rounded social-card frame, layered instant photos, handwritten callouts, gray-blue type and clean product cutouts.</em><br>
<a href="styles/grainy-ui-polaroid-lookbook-style/style.json">style.json</a> · <a href="docs/copy-prompts/grainy-ui-polaroid-lookbook-style.md">prompt</a> · <a href="styles/grainy-ui-polaroid-lookbook-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="y2k-fisheye-ui-scribble-collage-style"></a>
<a href="styles/y2k-fisheye-ui-scribble-collage-style"><img src="assets/thumbs/y2k-fisheye-ui-scribble-collage-style-16x9.jpg" alt="Y2K Fisheye UI Scribble Collage Style preview"></a>
<p><strong><a href="styles/y2k-fisheye-ui-scribble-collage-style">Y2K Fisheye UI Scribble Collage Style</a></strong><br>
<em>Dense Y2K collage of fisheye flash photos, fictional desktop and mobile UI fragments, thick electric-blue marker contours, white graffiti handwriting and photocopy grain.</em><br>
<a href="styles/y2k-fisheye-ui-scribble-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/y2k-fisheye-ui-scribble-collage-style.md">prompt</a> · <a href="styles/y2k-fisheye-ui-scribble-collage-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="nocturne-luminous-folded-forms"></a>
<a href="styles/nocturne-luminous-folded-forms"><img src="assets/thumbs/nocturne-luminous-folded-forms-16x9.jpg" alt="Nocturne Luminous Folded Forms preview"></a>
<p><strong><a href="styles/nocturne-luminous-folded-forms">Nocturne Luminous Folded Forms</a></strong><br>
<em>Surreal literary-cover illustration with layered nocturnal terrain, glowing folded geometric objects, high-contrast serif type, cool teal grain and magenta-lime edge light.</em><br>
<a href="styles/nocturne-luminous-folded-forms/style.json">style.json</a> · <a href="docs/copy-prompts/nocturne-luminous-folded-forms.md">prompt</a> · <a href="styles/nocturne-luminous-folded-forms/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="blue-photocopy-sticker-zine-poster-style"></a>
<a href="styles/blue-photocopy-sticker-zine-poster-style"><img src="assets/thumbs/blue-photocopy-sticker-zine-poster-style-16x9.jpg" alt="Blue Photocopy Sticker Zine Poster preview"></a>
<p><strong><a href="styles/blue-photocopy-sticker-zine-poster-style">Blue Photocopy Sticker Zine Poster</a></strong><br>
<em>Raw 1990s street-zine poster on faded blue paper with jagged off-white sticker cutouts, crushed black photocopy collage, loose graffiti lettering, CMYK speckle and scanned flyer wear.</em><br>
<a href="styles/blue-photocopy-sticker-zine-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/blue-photocopy-sticker-zine-poster-style.md">prompt</a> · <a href="styles/blue-photocopy-sticker-zine-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="blue-slab-photo-editorial-poster-style"></a>
<a href="styles/blue-slab-photo-editorial-poster-style"><img src="assets/thumbs/blue-slab-photo-editorial-poster-style-16x9.jpg" alt="Blue Slab Photo Editorial Poster Style preview"></a>
<p><strong><a href="styles/blue-slab-photo-editorial-poster-style">Blue Slab Photo Editorial Poster Style</a></strong><br>
<em>Grainy editorial poster on warm cream paper with massive cobalt rounded slab type, one hard-edged teal photographic panel, sparse black microcopy and a small red stamp.</em><br>
<a href="styles/blue-slab-photo-editorial-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/blue-slab-photo-editorial-poster-style.md">prompt</a> · <a href="styles/blue-slab-photo-editorial-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="scarlet-cloth-marker-flyer-style"></a>
<a href="styles/scarlet-cloth-marker-flyer-style"><img src="assets/thumbs/scarlet-cloth-marker-flyer-style-16x9.jpg" alt="Scarlet Cloth Marker Flyer Style preview"></a>
<p><strong><a href="styles/scarlet-cloth-marker-flyer-style">Scarlet Cloth Marker Flyer Style</a></strong><br>
<em>Raw handmade flyer on scarlet cloth or paper with one oversized flat cutout-like object, rough black marker lettering, doodle callouts, wrinkles and nightlife-poster grain.</em><br>
<a href="styles/scarlet-cloth-marker-flyer-style/style.json">style.json</a> · <a href="docs/copy-prompts/scarlet-cloth-marker-flyer-style.md">prompt</a> · <a href="styles/scarlet-cloth-marker-flyer-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="shaggy-burst-ransom-collage-style"></a>
<a href="styles/shaggy-burst-ransom-collage-style"><img src="assets/thumbs/shaggy-burst-ransom-collage-style-16x9.jpg" alt="Shaggy Burst Ransom Collage preview"></a>
<p><strong><a href="styles/shaggy-burst-ransom-collage-style">Shaggy Burst Ransom Collage</a></strong><br>
<em>Outdoor action collage from a low fisheye view with shaggy tactile foreground forms, a tiny airborne subject, particle spray, torn red-blue paper type and screenprint grain.</em><br>
<a href="styles/shaggy-burst-ransom-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/shaggy-burst-ransom-collage-style.md">prompt</a> · <a href="styles/shaggy-burst-ransom-collage-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="cyan-motion-echo-type-poster-style"></a>
<a href="styles/cyan-motion-echo-type-poster-style"><img src="assets/thumbs/cyan-motion-echo-type-poster-style-16x9.jpg" alt="Cyan Motion Echo Type Poster Style preview"></a>
<p><strong><a href="styles/cyan-motion-echo-type-poster-style">Cyan Motion Echo Type Poster Style</a></strong><br>
<em>Flat cyan type poster with a tiny information grid, one enormous cropped lowercase word and stacked translucent echo trails falling like offset ink registration.</em><br>
<a href="styles/cyan-motion-echo-type-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/cyan-motion-echo-type-poster-style.md">prompt</a> · <a href="styles/cyan-motion-echo-type-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="mono-red-cutout-type-poster"></a>
<a href="styles/mono-red-cutout-type-poster"><img src="assets/thumbs/mono-red-cutout-type-poster-16x9.jpg" alt="Mono Red Cutout Type Poster preview"></a>
<p><strong><a href="styles/mono-red-cutout-type-poster">Mono Red Cutout Type Poster</a></strong><br>
<em>High-contrast monochrome photo poster with one huge deep-red condensed type layer, an extreme close crop and a single angular pasted fragment, like paper photomontage.</em><br>
<a href="styles/mono-red-cutout-type-poster/style.json">style.json</a> · <a href="docs/copy-prompts/mono-red-cutout-type-poster.md">prompt</a> · <a href="styles/mono-red-cutout-type-poster/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="scarlet-shard-photo-type-poster-style"></a>
<a href="styles/scarlet-shard-photo-type-poster-style"><img src="assets/thumbs/scarlet-shard-photo-type-poster-style-16x9.jpg" alt="Scarlet Shard Photo Type Poster Style preview"></a>
<p><strong><a href="styles/scarlet-shard-photo-type-poster-style">Scarlet Shard Photo Type Poster Style</a></strong><br>
<em>Editorial poster on a scarlet grain field with oversized white geometric shards, cyan-tinted cropped photography and stacked modern sans type around a fractured aperture.</em><br>
<a href="styles/scarlet-shard-photo-type-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/scarlet-shard-photo-type-poster-style.md">prompt</a> · <a href="styles/scarlet-shard-photo-type-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="hot-pink-manga-panel-action-cover-style"></a>
<a href="styles/hot-pink-manga-panel-action-cover-style"><img src="assets/thumbs/hot-pink-manga-panel-action-cover-style-16x9.jpg" alt="Hot Pink Manga Panel Cute Action Cover Style preview"></a>
<p><strong><a href="styles/hot-pink-manga-panel-action-cover-style">Hot Pink Manga Panel Cute Action Cover Style</a></strong><br>
<em>Cute-heroine action cover mixing a realistic close-lens female lead, black-and-white manga panel collage, oversized hot-pink tabloid type, acid-green scraps and gritty halftone damage.</em><br>
<a href="styles/hot-pink-manga-panel-action-cover-style/style.json">style.json</a> · <a href="docs/copy-prompts/hot-pink-manga-panel-action-cover-style.md">prompt</a> · <a href="styles/hot-pink-manga-panel-action-cover-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="dark-polaroid-social-card-collage-style"></a>
<a href="styles/dark-polaroid-social-card-collage-style"><img src="assets/thumbs/dark-polaroid-social-card-collage-style-16x9.jpg" alt="Dark Polaroid Social Card Collage Style preview"></a>
<p><strong><a href="styles/dark-polaroid-social-card-collage-style">Dark Polaroid Social Card Collage Style</a></strong><br>
<em>Dark grunge photo collage in a large rounded social-card frame, with layered instant snapshots, small product sketch cards, powder-blue script type and concrete texture.</em><br>
<a href="styles/dark-polaroid-social-card-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/dark-polaroid-social-card-collage-style.md">prompt</a> · <a href="styles/dark-polaroid-social-card-collage-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="blue-ink-riso-photo-collage-style"></a>
<a href="styles/blue-ink-riso-photo-collage-style"><img src="assets/thumbs/blue-ink-riso-photo-collage-style-16x9.jpg" alt="Blue Ink Riso Photo Collage Style preview"></a>
<p><strong><a href="styles/blue-ink-riso-photo-collage-style">Blue Ink Riso Photo Collage Style</a></strong><br>
<em>Warm off-white riso poster mixing grainy photographic cutout objects with cobalt circular serif type, wavy contour fields, small red letterpress blocks and checkerboard accents.</em><br>
<a href="styles/blue-ink-riso-photo-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/blue-ink-riso-photo-collage-style.md">prompt</a> · <a href="styles/blue-ink-riso-photo-collage-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="high-end-beverage-torn-paper-collage-style"></a>
<a href="styles/high-end-beverage-torn-paper-collage-style"><img src="assets/thumbs/high-end-beverage-torn-paper-collage-style-16x9.jpg" alt="High End Beverage Torn Paper Collage Style preview"></a>
<p><strong><a href="styles/high-end-beverage-torn-paper-collage-style">High End Beverage Torn Paper Collage Style</a></strong><br>
<em>Upscale beverage poster with layered torn paper, fibrous edges, ivory and kraft stock, absorbed drink stains, oversized ghost type, menu microtype and premium drink photography.</em><br>
<a href="styles/high-end-beverage-torn-paper-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/high-end-beverage-torn-paper-collage-style.md">prompt</a> · <a href="styles/high-end-beverage-torn-paper-collage-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="red-studio-sneaker-nameplate-editorial"></a>
<a href="styles/red-studio-sneaker-nameplate-editorial"><img src="assets/thumbs/red-studio-sneaker-nameplate-editorial-16x9.jpg" alt="Red Studio Sneaker Nameplate Editorial preview"></a>
<p><strong><a href="styles/red-studio-sneaker-nameplate-editorial">Red Studio Sneaker Nameplate Editorial</a></strong><br>
<em>Premium sports-fashion sneaker ad on a saturated red studio cyclorama with glossy reflections, monumental shoe scale, a human-product action and a compact upper-center nameplate.</em><br>
<a href="styles/red-studio-sneaker-nameplate-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/red-studio-sneaker-nameplate-editorial.md">prompt</a> · <a href="styles/red-studio-sneaker-nameplate-editorial/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="emerald-splash-blockbuster-ad-poster-style"></a>
<a href="styles/emerald-splash-blockbuster-ad-poster-style"><img src="assets/thumbs/emerald-splash-blockbuster-ad-poster-style-16x9.jpg" alt="Emerald Splash Blockbuster Ad Poster Style preview"></a>
<p><strong><a href="styles/emerald-splash-blockbuster-ad-poster-style">Emerald Splash Blockbuster Ad Poster Style</a></strong><br>
<em>High-energy product ad poster in saturated emerald green with giant white extruded block type, a diagonal glossy hero product, frozen transparent splashes and condensed italic headlines.</em><br>
<a href="styles/emerald-splash-blockbuster-ad-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/emerald-splash-blockbuster-ad-poster-style.md">prompt</a> · <a href="styles/emerald-splash-blockbuster-ad-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="cloud-carnival-3d-game-banner-style"></a>
<a href="styles/cloud-carnival-3d-game-banner-style"><img src="assets/thumbs/cloud-carnival-3d-game-banner-style-16x9.jpg" alt="Cloud Carnival 3D Game Banner Style preview"></a>
<p><strong><a href="styles/cloud-carnival-3d-game-banner-style">Cloud Carnival 3D Game Banner Style</a></strong><br>
<em>Bright mobile-game key visual with candy-colored cloud worlds, glossy chibi 3D mascots, floating fantasy rides and a left-heavy blue-white-yellow 3D title block.</em><br>
<a href="styles/cloud-carnival-3d-game-banner-style/style.json">style.json</a> · <a href="docs/copy-prompts/cloud-carnival-3d-game-banner-style.md">prompt</a> · <a href="styles/cloud-carnival-3d-game-banner-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="cute-pet-pool-party-3d-poster-style"></a>
<a href="styles/cute-pet-pool-party-3d-poster-style"><img src="assets/thumbs/cute-pet-pool-party-3d-poster-style-16x9.jpg" alt="Cute Pet Pool Party 3D Poster Style preview"></a>
<p><strong><a href="styles/cute-pet-pool-party-3d-poster-style">Cute Pet Pool Party 3D Poster Style</a></strong><br>
<em>Saturated summer event poster with toy-like pets in ultra-wide perspective, splashes, swim rings, neon yellow doodle lines and giant white italic headlines top and bottom.</em><br>
<a href="styles/cute-pet-pool-party-3d-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/cute-pet-pool-party-3d-poster-style.md">prompt</a> · <a href="styles/cute-pet-pool-party-3d-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="sunny-toy-splash-social-poster-style"></a>
<a href="styles/sunny-toy-splash-social-poster-style"><img src="assets/thumbs/sunny-toy-splash-social-poster-style-16x9.jpg" alt="Sunny Toy Splash Social Poster Style preview"></a>
<p><strong><a href="styles/sunny-toy-splash-social-poster-style">Sunny Toy Splash Social Poster Style</a></strong><br>
<em>Mobile youth-campaign poster with glossy toy-like 3D characters, a tilted rounded screen portal, saturated summer colors, thick block headline and playful sticker doodles.</em><br>
<a href="styles/sunny-toy-splash-social-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/sunny-toy-splash-social-poster-style.md">prompt</a> · <a href="styles/sunny-toy-splash-social-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="mint-cyber-gadget-festival-poster-style"></a>
<a href="styles/mint-cyber-gadget-festival-poster-style"><img src="assets/thumbs/mint-cyber-gadget-festival-poster-style-16x9.jpg" alt="Mint Cyber Gadget Festival Poster Style preview"></a>
<p><strong><a href="styles/mint-cyber-gadget-festival-poster-style">Mint Cyber Gadget Festival Poster Style</a></strong><br>
<em>Glossy C4D tech-festival poster with mint-turquoise gradient, oversized black block type, floating gadget sculptures, jelly bubbles, capsule icons and tiny UI badges.</em><br>
<a href="styles/mint-cyber-gadget-festival-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/mint-cyber-gadget-festival-poster-style.md">prompt</a> · <a href="styles/mint-cyber-gadget-festival-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="candy-plastic-retro-desk-diorama-style"></a>
<a href="styles/candy-plastic-retro-desk-diorama-style"><img src="assets/thumbs/candy-plastic-retro-desk-diorama-style-16x9.jpg" alt="Candy Plastic Retro Desk Diorama Style preview"></a>
<p><strong><a href="styles/candy-plastic-retro-desk-diorama-style">Candy Plastic Retro Desk Diorama Style</a></strong><br>
<em>High-saturation miniature tabletop 3D scene with glossy candy-plastic devices, toy-like props, dense desk ephemera, pixel-era nostalgia and bright daylight.</em><br>
<a href="styles/candy-plastic-retro-desk-diorama-style/style.json">style.json</a> · <a href="docs/copy-prompts/candy-plastic-retro-desk-diorama-style.md">prompt</a> · <a href="styles/candy-plastic-retro-desk-diorama-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="glossy-retro-terminal-toy-3d-style"></a>
<a href="styles/glossy-retro-terminal-toy-3d-style"><img src="assets/thumbs/glossy-retro-terminal-toy-3d-style-16x9.jpg" alt="Glossy Retro Terminal Toy 3D Style preview"></a>
<p><strong><a href="styles/glossy-retro-terminal-toy-3d-style">Glossy Retro Terminal Toy 3D Style</a></strong><br>
<em>Bright editorial 3D object poster with one oversized toy-like machine floating on neutral gray, glossy orange-red plastics, chunky retro hardware and playful cursor or sticker accents.</em><br>
<a href="styles/glossy-retro-terminal-toy-3d-style/style.json">style.json</a> · <a href="docs/copy-prompts/glossy-retro-terminal-toy-3d-style.md">prompt</a> · <a href="styles/glossy-retro-terminal-toy-3d-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="acid-lime-cutout-zine-poster-style"></a>
<a href="styles/acid-lime-cutout-zine-poster-style"><img src="assets/thumbs/acid-lime-cutout-zine-poster-style-16x9.jpg" alt="Acid Lime Cutout Zine Poster Style preview"></a>
<p><strong><a href="styles/acid-lime-cutout-zine-poster-style">Acid Lime Cutout Zine Poster Style</a></strong><br>
<em>Loud youth-collage poster with fluorescent acid-lime fields, black torn-paper borders, grayscale photocopy cutouts, ripped newsprint, checkerboard voids, starbursts and heavy gothic-graffiti lettering.</em><br>
<a href="styles/acid-lime-cutout-zine-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/acid-lime-cutout-zine-poster-style.md">prompt</a> · <a href="styles/acid-lime-cutout-zine-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="electric-blue-arcade-screenprint-poster-style"></a>
<a href="styles/electric-blue-arcade-screenprint-poster-style"><img src="assets/thumbs/electric-blue-arcade-screenprint-poster-style-16x9.jpg" alt="Electric Blue Arcade Screenprint Poster Style preview"></a>
<p><strong><a href="styles/electric-blue-arcade-screenprint-poster-style">Electric Blue Arcade Screenprint Poster Style</a></strong><br>
<em>High-energy flat comic poster with deep ultramarine backgrounds, acid-lime perspective streaks, distressed hot-red headlines, oversized first-person props and rough screenprint grain.</em><br>
<a href="styles/electric-blue-arcade-screenprint-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/electric-blue-arcade-screenprint-poster-style.md">prompt</a> · <a href="styles/electric-blue-arcade-screenprint-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="neon-lime-doodle-photo-collage-poster-style"></a>
<a href="styles/neon-lime-doodle-photo-collage-poster-style"><img src="assets/thumbs/neon-lime-doodle-photo-collage-poster-style-16x9.jpg" alt="Neon Lime Doodle Photo Collage Poster Style preview"></a>
<p><strong><a href="styles/neon-lime-doodle-photo-collage-poster-style">Neon Lime Doodle Photo Collage Poster Style</a></strong><br>
<em>Social poster collage on a full-bleed photo with dark green vignette, neon-lime hand-lettered headline, tilted blue and chartreuse stickers, black-and-white doodle mascots and marker loops.</em><br>
<a href="styles/neon-lime-doodle-photo-collage-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/neon-lime-doodle-photo-collage-poster-style.md">prompt</a> · <a href="styles/neon-lime-doodle-photo-collage-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="mint-bold-line-doodle-poster-style"></a>
<a href="styles/mint-bold-line-doodle-poster-style"><img src="assets/thumbs/mint-bold-line-doodle-poster-style-16x9.jpg" alt="Mint Bold Line Doodle Poster Style preview"></a>
<p><strong><a href="styles/mint-bold-line-doodle-poster-style">Mint Bold Line Doodle Poster Style</a></strong><br>
<em>Flat cheerful social poster on solid mint green with one oversized mascot-like object, very thick rounded black outlines, pale candy fills and a bold white footer band of condensed type.</em><br>
<a href="styles/mint-bold-line-doodle-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/mint-bold-line-doodle-poster-style.md">prompt</a> · <a href="styles/mint-bold-line-doodle-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="red-perspective-type-canyon-style"></a>
<a href="styles/red-perspective-type-canyon-style"><img src="assets/thumbs/red-perspective-type-canyon-style-16x9.jpg" alt="Red Perspective Type Canyon Style preview"></a>
<p><strong><a href="styles/red-perspective-type-canyon-style">Red Perspective Type Canyon Style</a></strong><br>
<em>Typographic poster in an extreme one-point perspective corridor: a red central trapezoid carries stacked white display type between black walls packed with warped micro ad text.</em><br>
<a href="styles/red-perspective-type-canyon-style/style.json">style.json</a> · <a href="docs/copy-prompts/red-perspective-type-canyon-style.md">prompt</a> · <a href="styles/red-perspective-type-canyon-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="neon-cutout-type-clash-poster-style"></a>
<a href="styles/neon-cutout-type-clash-poster-style"><img src="assets/thumbs/neon-cutout-type-clash-poster-style-16x9.jpg" alt="Neon Cutout Type Clash Poster Style preview"></a>
<p><strong><a href="styles/neon-cutout-type-clash-poster-style">Neon Cutout Type Clash Poster Style</a></strong><br>
<em>Loud flat poster with oversized black CJK-style type blocks, white outlined panels, neon paper-cut characters, sticker arrows and warning labels on a matte gray field.</em><br>
<a href="styles/neon-cutout-type-clash-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/neon-cutout-type-clash-poster-style.md">prompt</a> · <a href="styles/neon-cutout-type-clash-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="neon-yellow-doodle-market-banner-style"></a>
<a href="styles/neon-yellow-doodle-market-banner-style"><img src="assets/thumbs/neon-yellow-doodle-market-banner-style-16x9.jpg" alt="Neon Yellow Doodle Market Banner Style preview"></a>
<p><strong><a href="styles/neon-yellow-doodle-market-banner-style">Neon Yellow Doodle Market Banner Style</a></strong><br>
<em>Loud flat banner poster on highlighter yellow with oversized black block type, stacked bilingual text, cartoon object mascots, sticker labels and dense product-banner layout.</em><br>
<a href="styles/neon-yellow-doodle-market-banner-style/style.json">style.json</a> · <a href="docs/copy-prompts/neon-yellow-doodle-market-banner-style.md">prompt</a> · <a href="styles/neon-yellow-doodle-market-banner-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="playful-3d-city-service-banner-style"></a>
<a href="styles/playful-3d-city-service-banner-style"><img src="assets/thumbs/playful-3d-city-service-banner-style-16x9.jpg" alt="Playful 3D City Service Banner Style preview"></a>
<p><strong><a href="styles/playful-3d-city-service-banner-style">Playful 3D City Service Banner Style</a></strong><br>
<em>Bright urban-service banner with toy-like 3D characters, oversized pop signage, cream halftone space, glossy candy colors, slanted platforms, sticker labels and rounded display type.</em><br>
<a href="styles/playful-3d-city-service-banner-style/style.json">style.json</a> · <a href="docs/copy-prompts/playful-3d-city-service-banner-style.md">prompt</a> · <a href="styles/playful-3d-city-service-banner-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="white-space-plush-interface-poster-style"></a>
<a href="styles/white-space-plush-interface-poster-style"><img src="assets/thumbs/white-space-plush-interface-poster-style-16x9.jpg" alt="White Space Plush Interface Poster Style preview"></a>
<p><strong><a href="styles/white-space-plush-interface-poster-style">White Space Plush Interface Poster Style</a></strong><br>
<em>Sparse poster with huge white negative space, tiny black micro-navigation type and one centered plush sculpture cutout in fuzzy fibers, soft foam volume and saturated toy colors.</em><br>
<a href="styles/white-space-plush-interface-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/white-space-plush-interface-poster-style.md">prompt</a> · <a href="styles/white-space-plush-interface-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="noir-engraved-allegory-world-style"></a>
<a href="styles/noir-engraved-allegory-world-style"><img src="assets/thumbs/noir-engraved-allegory-world-style-16x9.jpg" alt="Noir Engraved Allegory World Style preview"></a>
<p><strong><a href="styles/noir-engraved-allegory-world-style">Noir Engraved Allegory World Style</a></strong><br>
<em>Monochrome allegorical engraving on a near-black field, one monumental foreground form, tiny narrative architecture and a radiant central object in dense cross-hatching and stipple.</em><br>
<a href="styles/noir-engraved-allegory-world-style/style.json">style.json</a> · <a href="docs/copy-prompts/noir-engraved-allegory-world-style.md">prompt</a> · <a href="styles/noir-engraved-allegory-world-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="lime-blob-doodle-poster-style"></a>
<a href="styles/lime-blob-doodle-poster-style"><img src="assets/thumbs/lime-blob-doodle-poster-style-16x9.jpg" alt="Lime Blob Doodle Poster Style preview"></a>
<p><strong><a href="styles/lime-blob-doodle-poster-style">Lime Blob Doodle Poster Style</a></strong><br>
<em>Sparse flat poster on full-bleed electric lime with oversized black blob-like hand-drawn subjects, thick uneven marker lines, white chunky props and rough handwritten headline blocks.</em><br>
<a href="styles/lime-blob-doodle-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/lime-blob-doodle-poster-style.md">prompt</a> · <a href="styles/lime-blob-doodle-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="cover-unit"></a>
<a href="styles/cover-unit"><img src="assets/thumbs/cover-unit-16x9.jpg" alt="Cover Unit preview"></a>
<p><strong><a href="styles/cover-unit">Cover Unit</a></strong><br>
<em>Fictional mecha anime film key art laid out like an animation monthly cover: ink-line cel-shaded work-frame robots on white paper, violet brush swashes, vermilion and amber blocks, masthead titles and a full cover info layer.</em><br>
<a href="styles/cover-unit/style.json">style.json</a> · <a href="docs/copy-prompts/cover-unit.md">prompt</a> · <a href="styles/cover-unit/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="paper-premiere"></a>
<a href="styles/paper-premiere"><img src="assets/thumbs/paper-premiere-16x9.jpg" alt="Paper Premiere preview"></a>
<p><strong><a href="styles/paper-premiere">Paper Premiere</a></strong><br>
<em>Fictional animated-film posters with cut-paper adult characters in oversized streetwear, a fixed paper-indigo-red-yolk palette, distressed display titles and a full movie-poster credit layer.</em><br>
<a href="styles/paper-premiere/style.json">style.json</a> · <a href="docs/copy-prompts/paper-premiere.md">prompt</a> · <a href="styles/paper-premiere/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="cobalt-pals"></a>
<a href="styles/cobalt-pals"><img src="assets/thumbs/cobalt-pals-16x9.jpg" alt="Cobalt Pals preview"></a>
<p><strong><a href="styles/cobalt-pals">Cobalt Pals</a></strong><br>
<em>Original white blob-animal mascot event posters on solid cobalt blue: thick black marker outlines, flat fills, yolk yellow props, bubblegum pink accents and a different hand-drawn title lettering per case.</em><br>
<a href="styles/cobalt-pals/style.json">style.json</a> · <a href="docs/copy-prompts/cobalt-pals.md">prompt</a> · <a href="styles/cobalt-pals/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="paddock-pop"></a>
<a href="styles/paddock-pop"><img src="assets/thumbs/paddock-pop-16x9.jpg" alt="Paddock Pop preview"></a>
<p><strong><a href="styles/paddock-pop">Paddock Pop</a></strong><br>
<em>Anime cel-shaded racing posters: ink-line drivers and machines, halftone shading, sticker cutouts with offset shadows, a custom title typeface and rotating bold base color per poster.</em><br>
<a href="styles/paddock-pop/style.json">style.json</a> · <a href="docs/copy-prompts/paddock-pop.md">prompt</a> · <a href="styles/paddock-pop/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="soft-giants"></a>
<a href="styles/soft-giants"><img src="assets/thumbs/soft-giants-16x9.jpg" alt="Soft Giants preview"></a>
<p><strong><a href="styles/soft-giants">Soft Giants</a></strong><br>
<em>Plush-and-vinyl 3D toy-mascot giants in wide-angle scale play: creatures peek, hang and loom over tiny worlds with fuzzy acid-lime spray titles, star-highlight eyes and rainbow light leaks.</em><br>
<a href="styles/soft-giants/style.json">style.json</a> · <a href="docs/copy-prompts/soft-giants.md">prompt</a> · <a href="styles/soft-giants/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="acid-parallax"></a>
<a href="styles/acid-parallax"><img src="assets/thumbs/acid-parallax-16x9.jpg" alt="Acid Parallax preview"></a>
<p><strong><a href="styles/acid-parallax">Acid Parallax</a></strong><br>
<em>Acid-yellow fisheye character posters: frame-breaking black type, wet blue brush gestures, magenta splatter, flat flower shapes and hand-drawn RGB misregistration around one adult original character.</em><br>
<a href="styles/acid-parallax/style.json">style.json</a> · <a href="docs/copy-prompts/acid-parallax.md">prompt</a> · <a href="styles/acid-parallax/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="acid-phase-operatives"></a>
<a href="styles/acid-phase-operatives"><img src="assets/thumbs/acid-phase-operatives-16x9.jpg" alt="Acid Phase Operatives preview"></a>
<p><strong><a href="styles/acid-phase-operatives">Acid Phase Operatives</a></strong><br>
<em>Sci-fi operative key visuals: acid fluorescent fields, cool-grey synthetic humans, coarse local halftone dots and diagonally sliced title tracks.</em><br>
<a href="styles/acid-phase-operatives/style.json">style.json</a> · <a href="docs/copy-prompts/acid-phase-operatives.md">prompt</a> · <a href="styles/acid-phase-operatives/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="kinetic-slice"></a>
<a href="styles/kinetic-slice"><img src="assets/thumbs/kinetic-slice-16x9.jpg" alt="Kinetic Slice preview"></a>
<p><strong><a href="styles/kinetic-slice">Kinetic Slice</a></strong><br>
<em>Restrained photographic sports-equipment editorials: soft overcast light, film grain, slow-shutter body ghosts around one sharp worn product, 40% quiet grey field and a small condensed title.</em><br>
<a href="styles/kinetic-slice/style.json">style.json</a> · <a href="docs/copy-prompts/kinetic-slice.md">prompt</a> · <a href="styles/kinetic-slice/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="oblique-interval"></a>
<a href="styles/oblique-interval"><img src="assets/thumbs/oblique-interval-16x9.jpg" alt="Oblique Interval preview"></a>
<p><strong><a href="styles/oblique-interval">Oblique Interval</a></strong><br>
<em>White-ground cultural posters with receding saturated colour panels, sliced arc-cut curves and mobile black grotesk type, unified by ultramarine and signal red.</em><br>
<a href="styles/oblique-interval/style.json">style.json</a> · <a href="docs/copy-prompts/oblique-interval.md">prompt</a> · <a href="styles/oblique-interval/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="nocturne-orbit-manga"></a>
<a href="styles/nocturne-orbit-manga"><img src="assets/thumbs/nocturne-orbit-manga-16x9.jpg" alt="Nocturne Orbit Manga preview"></a>
<p><strong><a href="styles/nocturne-orbit-manga">Nocturne Orbit Manga</a></strong><br>
<em>Playful adult night workers through an extreme circular fisheye: lens-touching faces and hands, densely wrapped workplaces, hard black ink with flat teal, coral and cream cel color.</em><br>
<a href="styles/nocturne-orbit-manga/style.json">style.json</a> · <a href="docs/copy-prompts/nocturne-orbit-manga.md">prompt</a> · <a href="styles/nocturne-orbit-manga/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="toner-riot"></a>
<a href="styles/toner-riot"><img src="assets/thumbs/toner-riot-16x9.jpg" alt="Toner Riot preview"></a>
<p><strong><a href="styles/toner-riot">Toner Riot</a></strong><br>
<em>Electric-green character key art crushed into coarse round screen and acid-lime square dither, with huge industrial titles and straight print splices.</em><br>
<a href="styles/toner-riot/style.json">style.json</a> · <a href="docs/copy-prompts/toner-riot.md">prompt</a> · <a href="styles/toner-riot/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="jade-scarlet-panel-press"></a>
<a href="styles/jade-scarlet-panel-press"><img src="assets/thumbs/jade-scarlet-panel-press-16x9.jpg" alt="Jade Scarlet Panel Press preview"></a>
<p><strong><a href="styles/jade-scarlet-panel-press">Jade Scarlet Panel Press</a></strong><br>
<em>Character-led neighborhood bulletin posters: scarlet comic panels and cream outlined capitals cut across jade grounds with black street-print silhouettes in staggered editorial modules.</em><br>
<a href="styles/jade-scarlet-panel-press/style.json">style.json</a> · <a href="docs/copy-prompts/jade-scarlet-panel-press.md">prompt</a> · <a href="styles/jade-scarlet-panel-press/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="sulphur-shift"></a>
<a href="styles/sulphur-shift"><img src="assets/thumbs/sulphur-shift-16x9.jpg" alt="Sulphur Shift preview"></a>
<p><strong><a href="styles/sulphur-shift">Sulphur Shift</a></strong><br>
<em>Sulphur-yellow shift-worker character posters: anime operators, oversized tools and perforated recorder strips colliding with a heavy black slab-serif word in rough riso-like print.</em><br>
<a href="styles/sulphur-shift/style.json">style.json</a> · <a href="docs/copy-prompts/sulphur-shift.md">prompt</a> · <a href="styles/sulphur-shift/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="ink-orbit-club"></a>
<a href="styles/ink-orbit-club"><img src="assets/thumbs/ink-orbit-club-16x9.jpg" alt="Ink Orbit Club preview"></a>
<p><strong><a href="styles/ink-orbit-club">Ink Orbit Club</a></strong><br>
<em>Flat, naive hand-inked maker posters in dense fisheye workshops: cold teal and grey-green rooms, fluorescent pink katakana and bold blue serif mastheads.</em><br>
<a href="styles/ink-orbit-club/style.json">style.json</a> · <a href="docs/copy-prompts/ink-orbit-club.md">prompt</a> · <a href="styles/ink-orbit-club/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="vermilion-jade-halftone"></a>
<a href="styles/vermilion-jade-halftone"><img src="assets/thumbs/vermilion-jade-halftone-16x9.jpg" alt="Vermilion Jade Halftone preview"></a>
<p><strong><a href="styles/vermilion-jade-halftone">Vermilion Jade Halftone</a></strong><br>
<em>Teal-green paper sci-fi film posters with giant vermilion CJK title glyphs, cream highlights and ink-black halftone, keeping occlusion, misregistration and print wear.</em><br>
<a href="styles/vermilion-jade-halftone/style.json">style.json</a> · <a href="docs/copy-prompts/vermilion-jade-halftone.md">prompt</a> · <a href="styles/vermilion-jade-halftone/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="salvage-body-editorial"></a>
<a href="styles/salvage-body-editorial"><img src="assets/thumbs/salvage-body-editorial-16x9.jpg" alt="Salvage Body Editorial preview"></a>
<p><strong><a href="styles/salvage-body-editorial">Salvage Body Editorial</a></strong><br>
<em>Speculative industrial fashion editorials: altered human silhouettes fused with oversized worn mechanical body interfaces, painterly abrasion, black clothing and signal-orange hardware isolated on white.</em><br>
<a href="styles/salvage-body-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/salvage-body-editorial.md">prompt</a> · <a href="styles/salvage-body-editorial/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="scarlet-outline-monument"></a>
<a href="styles/scarlet-outline-monument"><img src="assets/thumbs/scarlet-outline-monument-16x9.jpg" alt="Scarlet Outline Monument preview"></a>
<p><strong><a href="styles/scarlet-outline-monument">Scarlet Outline Monument</a></strong><br>
<em>Vermilion-red concept posters: grey sculptural paintings in dramatic perspective, giant slanted serif type split into solid letters behind and thin outlines in front, with black annotations.</em><br>
<a href="styles/scarlet-outline-monument/style.json">style.json</a> · <a href="docs/copy-prompts/scarlet-outline-monument.md">prompt</a> · <a href="styles/scarlet-outline-monument/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="fisheye-desktop-zine"></a>
<a href="styles/fisheye-desktop-zine"><img src="assets/thumbs/fisheye-desktop-zine-16x9.jpg" alt="Fisheye Desktop Zine preview"></a>
<p><strong><a href="styles/fisheye-desktop-zine">Fisheye Desktop Zine</a></strong><br>
<em>Tactile digital scrapbook: extreme fisheye cutout photos, charcoal grain, loose pencil outlines, clean off-white editorial type and tiny cyan desktop-file fragments.</em><br>
<a href="styles/fisheye-desktop-zine/style.json">style.json</a> · <a href="docs/copy-prompts/fisheye-desktop-zine.md">prompt</a> · <a href="styles/fisheye-desktop-zine/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="orange-type-street-editorial"></a>
<a href="styles/orange-type-street-editorial"><img src="assets/thumbs/orange-type-street-editorial-16x9.jpg" alt="Orange Type Street Editorial preview"></a>
<p><strong><a href="styles/orange-type-street-editorial">Orange Type Street Editorial</a></strong><br>
<em>Street-magazine collage on white paper: giant vermilion ultra-condensed type, photoreal figure cutouts, black headline islands, oval callouts and blue marker gestures driven by each action.</em><br>
<a href="styles/orange-type-street-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/orange-type-street-editorial.md">prompt</a> · <a href="styles/orange-type-street-editorial/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="pixel-weave-editorial"></a>
<a href="styles/pixel-weave-editorial"><img src="assets/thumbs/pixel-weave-editorial-16x9.jpg" alt="Pixel Weave Editorial preview"></a>
<p><strong><a href="styles/pixel-weave-editorial">Pixel Weave Editorial</a></strong><br>
<em>Analog editorial photography with local square pixel displacement, restless ivory cut-out lettering and a fine woven print grid across vinyl, motion, citrus and architecture.</em><br>
<a href="styles/pixel-weave-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/pixel-weave-editorial.md">prompt</a> · <a href="styles/pixel-weave-editorial/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="obsidian-signal-motion"></a>
<a href="styles/obsidian-signal-motion"><img src="assets/thumbs/obsidian-signal-motion-16x9.jpg" alt="Obsidian Signal Motion preview"></a>
<p><strong><a href="styles/obsidian-signal-motion">Obsidian Signal Motion</a></strong><br>
<em>Near-black photographic forms on cool white silence, one ember-orange translucent signal and stretched optical afterimages, set in restrained futuristic editorial type.</em><br>
<a href="styles/obsidian-signal-motion/style.json">style.json</a> · <a href="docs/copy-prompts/obsidian-signal-motion.md">prompt</a> · <a href="styles/obsidian-signal-motion/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="everyday-riso"></a>
<a id="everyday-riso-part-02"></a>
<a id="everyday-riso-part-03"></a>
<a id="everyday-riso-part-04"></a>
<a href="styles/everyday-riso"><img src="assets/thumbs/everyday-riso-16x9.jpg" alt="Everyday Riso preview"></a>
<p><strong><a href="styles/everyday-riso">Everyday Riso</a></strong><br>
<em>Three-ink risograph posters of one chunky rounded person doing a daily routine with exactly one absurdly oversized object, misregistration, halftone grain and a tiny corner label.</em><br>
<a href="styles/everyday-riso/style.json">style.json</a> · <a href="docs/copy-prompts/everyday-riso.md">prompt</a> · <a href="styles/everyday-riso/preview-9x16.jpg">9:16</a></p>
<p>Series: <a href="styles/everyday-riso-part-02">Part 2</a> · <a href="styles/everyday-riso-part-03">Part 3</a> · <a href="styles/everyday-riso-part-04">Part 4</a></p>
</td>
<td width="33%" valign="top">
<a id="acid-jolt-photo-collage"></a>
<a href="styles/acid-jolt-photo-collage"><img src="assets/thumbs/acid-jolt-photo-collage-16x9.jpg" alt="Acid Jolt Portrait Collage preview"></a>
<p><strong><a href="styles/acid-jolt-photo-collage">Acid Jolt Portrait Collage</a></strong><br>
<em>Punchy portrait posters mixing warm low-fi close-ups, blunt photo fragments, massive lemon-yellow lettering, and loose marker signals.</em><br>
<a href="styles/acid-jolt-photo-collage/style.json">style.json</a> · <a href="docs/copy-prompts/acid-jolt-photo-collage.md">prompt</a> · <a href="styles/acid-jolt-photo-collage/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="amber-orbit-editorial"></a>
<a href="styles/amber-orbit-editorial"><img src="assets/thumbs/amber-orbit-editorial-16x9.jpg" alt="Amber Orbit Editorial preview"></a>
<p><strong><a href="styles/amber-orbit-editorial">Amber Orbit Editorial</a></strong><br>
<em>Warm amber macros with ivory serif type and fine orbital lines, turning tactile details into quiet editorial stories.</em><br>
<a href="styles/amber-orbit-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/amber-orbit-editorial.md">prompt</a> · <a href="styles/amber-orbit-editorial/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="felt-motion-brand-campaign"></a>
<a id="felt-motion-brand-campaign-set-02"></a>
<a href="styles/felt-motion-brand-campaign"><img src="assets/thumbs/felt-motion-brand-campaign-16x9.jpg" alt="Felt Motion Brand Campaign preview"></a>
<p><strong><a href="styles/felt-motion-brand-campaign">Felt Motion Brand Campaign</a></strong><br>
<em>Intimate sports photographs with moody warm light, selective focus, and a white original logo plus two-line wordmark at center.</em><br>
<a href="styles/felt-motion-brand-campaign/style.json">style.json</a> · <a href="docs/copy-prompts/felt-motion-brand-campaign.md">prompt</a> · <a href="styles/felt-motion-brand-campaign/preview-9x16.jpg">9:16</a></p>
<p>Series: <a href="styles/felt-motion-brand-campaign-set-02">Set 2</a></p>
</td>
<td width="33%" valign="top">
<a id="monumental-editorial-set-02"></a>
<a href="styles/monumental-editorial-set-02"><img src="assets/thumbs/monumental-editorial-set-02-16x9.jpg" alt="Monumental Editorial — Set 02 preview"></a>
<p><strong><a href="styles/monumental-editorial-set-02">Monumental Editorial — Set 02</a></strong><br>
<em>Giant condensed white lettering colliding with tactile botanical, musical, food, and chrome-product photography.</em><br>
<a href="styles/monumental-editorial-set-02/style.json">style.json</a> · <a href="docs/copy-prompts/monumental-editorial-set-02.md">prompt</a> · <a href="styles/monumental-editorial-set-02/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="monumental-sport-editorial"></a>
<a href="styles/monumental-sport-editorial"><img src="assets/thumbs/monumental-sport-editorial-16x9.jpg" alt="Monumental Sport Editorial preview"></a>
<p><strong><a href="styles/monumental-sport-editorial">Monumental Sport Editorial</a></strong><br>
<em>Athletic photography colliding with monumental condensed white type on warm stone neutrals and deep black shapes.</em><br>
<a href="styles/monumental-sport-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/monumental-sport-editorial.md">prompt</a> · <a href="styles/monumental-sport-editorial/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="chromatic-impact-athlete"></a>
<a href="styles/chromatic-impact-athlete"><img src="assets/thumbs/chromatic-impact-athlete-16x9.jpg" alt="Chromatic Impact Athlete preview"></a>
<p><strong><a href="styles/chromatic-impact-athlete">Chromatic Impact Athlete</a></strong><br>
<em>High-contrast athletic posters colliding grayscale body photography, extreme perspective, and a single red-orange energy accent.</em><br>
<a href="styles/chromatic-impact-athlete/style.json">style.json</a> · <a href="docs/copy-prompts/chromatic-impact-athlete.md">prompt</a> · <a href="styles/chromatic-impact-athlete/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="kinetic-footwear-process"></a>
<a href="styles/kinetic-footwear-process"><img src="assets/thumbs/kinetic-footwear-process-16x9.jpg" alt="Kinetic Footwear Process preview"></a>
<p><strong><a href="styles/kinetic-footwear-process">Kinetic Footwear Process</a></strong><br>
<em>Motion-led footwear campaigns showing a shoe mechanism through action, sequential states, and tactile engineering close-ups.</em><br>
<a href="styles/kinetic-footwear-process/style.json">style.json</a> · <a href="docs/copy-prompts/kinetic-footwear-process.md">prompt</a> · <a href="styles/kinetic-footwear-process/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="sensory-footwear-lab"></a>
<a href="styles/sensory-footwear-lab"><img src="assets/thumbs/sensory-footwear-lab-16x9.jpg" alt="Sensory Footwear Lab preview"></a>
<p><strong><a href="styles/sensory-footwear-lab">Sensory Footwear Lab</a></strong><br>
<em>Minimal future-sport concepts pairing tactile podded outsoles with quiet athletic gestures, ice-cool architecture, and signal-coral accents.</em><br>
<a href="styles/sensory-footwear-lab/style.json">style.json</a> · <a href="docs/copy-prompts/sensory-footwear-lab.md">prompt</a> · <a href="styles/sensory-footwear-lab/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="vector-atelier"></a>
<a href="styles/vector-atelier"><img src="assets/thumbs/vector-atelier-16x9.jpg" alt="Visual OS 051 — Freeze the Gear preview"></a>
<p><strong><a href="styles/vector-atelier">Visual OS 051 — Freeze the Gear</a></strong><br>
<em>Full-bleed future-sport posters isolating one razor-sharp piece of gear against directional motion trails and a giant white slogan.</em><br>
<a href="styles/vector-atelier/style.json">style.json</a> · <a href="docs/copy-prompts/vector-atelier.md">prompt</a> · <a href="styles/vector-atelier/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="vector-process-study"></a>
<a href="styles/vector-process-study"><img src="assets/thumbs/vector-process-study-16x9.jpg" alt="Vector Process Study preview"></a>
<p><strong><a href="styles/vector-process-study">Vector Process Study</a></strong><br>
<em>Premium footwear process boards explaining load, flex, fit, and construction through sequential panels and tactile macros.</em><br>
<a href="styles/vector-process-study/style.json">style.json</a> · <a href="docs/copy-prompts/vector-process-study.md">prompt</a> · <a href="styles/vector-process-study/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="annotated-absence"></a>
<a href="styles/annotated-absence"><img src="assets/thumbs/annotated-absence-16x9.jpg" alt="Annotated Absence preview"></a>
<p><strong><a href="styles/annotated-absence">Annotated Absence</a></strong><br>
<em>Photographic subjects dissolve into white paper, kept as hand-traced contours, intimate word labels, and sparse gray fragments.</em><br>
<a href="styles/annotated-absence/style.json">style.json</a> · <a href="docs/copy-prompts/annotated-absence.md">prompt</a> · <a href="styles/annotated-absence/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="ink-body-manifesto"></a>
<a href="styles/ink-body-manifesto"><img src="assets/thumbs/ink-body-manifesto-16x9.jpg" alt="Ink Body Manifesto preview"></a>
<p><strong><a href="styles/ink-body-manifesto">Ink Body Manifesto</a></strong><br>
<em>Figures whose bodies are built from irregular black handwriting on pale paper, with compact heavy titles and sparse red marks.</em><br>
<a href="styles/ink-body-manifesto/style.json">style.json</a> · <a href="docs/copy-prompts/ink-body-manifesto.md">prompt</a> · <a href="styles/ink-body-manifesto/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="memory-fragment-portrait"></a>
<a href="styles/memory-fragment-portrait"><img src="assets/thumbs/memory-fragment-portrait-16x9.jpg" alt="Memory Fragment Portrait preview"></a>
<p><strong><a href="styles/memory-fragment-portrait">Memory Fragment Portrait</a></strong><br>
<em>Halftone portraits tiled by a white grid, with cells swapped for faded snapshots, blanks, and one fluorescent-pink memory.</em><br>
<a href="styles/memory-fragment-portrait/style.json">style.json</a> · <a href="docs/copy-prompts/memory-fragment-portrait.md">prompt</a> · <a href="styles/memory-fragment-portrait/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="portrait-as-terrain"></a>
<a href="styles/portrait-as-terrain"><img src="assets/thumbs/portrait-as-terrain-16x9.jpg" alt="Portrait as Terrain preview"></a>
<p><strong><a href="styles/portrait-as-terrain">Portrait as Terrain</a></strong><br>
<em>Monumental single-color landscapes made from human fragments, inhabited by tiny figures.</em><br>
<a href="styles/portrait-as-terrain/style.json">style.json</a> · <a href="docs/copy-prompts/portrait-as-terrain.md">prompt</a> · <a href="styles/portrait-as-terrain/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="acid-burst-motion-type"></a>
<a href="styles/acid-burst-motion-type"><img src="assets/thumbs/acid-burst-motion-type-16x9.jpg" alt="Acid Burst Motion Type preview"></a>
<p><strong><a href="styles/acid-burst-motion-type">Acid Burst Motion Type</a></strong><br>
<em>Wide-angle action posters with an enlarged near-lens object, saturated blue environmental depth, an acid-colored angular burst, and oversized lean type sweeping through the foreground.</em><br>
<a href="styles/acid-burst-motion-type/style.json">style.json</a> · <a href="docs/copy-prompts/acid-burst-motion-type.md">prompt</a> · <a href="styles/acid-burst-motion-type/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="cream-megatype-impact-editorial"></a>
<a href="styles/cream-megatype-impact-editorial"><img src="assets/thumbs/cream-megatype-impact-editorial-16x9.jpg" alt="Cream Megatype Impact Editorial preview"></a>
<p><strong><a href="styles/cream-megatype-impact-editorial">Cream Megatype Impact Editorial</a></strong><br>
<em>Close wide-angle action photography interlocked with enormous warm-cream condensed type, cobalt depth, and a compact rule-divided editorial rail.</em><br>
<a href="styles/cream-megatype-impact-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/cream-megatype-impact-editorial.md">prompt</a> · <a href="styles/cream-megatype-impact-editorial/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="duotone-step-window-editorial"></a>
<a href="styles/duotone-step-window-editorial"><img src="assets/thumbs/duotone-step-window-editorial-16x9.jpg" alt="Duotone Step Window Editorial preview"></a>
<p><strong><a href="styles/duotone-step-window-editorial">Duotone Step Window Editorial</a></strong><br>
<em>Oversized grotesk type and emphatic event numerals over a grainy action photograph selectively re-inked through hard-edged stepped color windows.</em><br>
<a href="styles/duotone-step-window-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/duotone-step-window-editorial.md">prompt</a> · <a href="styles/duotone-step-window-editorial/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="halftone-chroma-fragment-editorial"></a>
<a href="styles/halftone-chroma-fragment-editorial"><img src="assets/thumbs/halftone-chroma-fragment-editorial-16x9.jpg" alt="Halftone Chroma Fragment Editorial preview"></a>
<p><strong><a href="styles/halftone-chroma-fragment-editorial">Halftone Chroma Fragment Editorial</a></strong><br>
<em>High-contrast collages where monumental coarse halftones meet crisp color fragments, heavy display typography, and sparse handwritten marks.</em><br>
<a href="styles/halftone-chroma-fragment-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/halftone-chroma-fragment-editorial.md">prompt</a> · <a href="styles/halftone-chroma-fragment-editorial/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="neon-strip-low-angle-campaign"></a>
<a href="styles/neon-strip-low-angle-campaign"><img src="assets/thumbs/neon-strip-low-angle-campaign-16x9.jpg" alt="Neon Strip Low Angle Campaign preview"></a>
<p><strong><a href="styles/neon-strip-low-angle-campaign">Neon Strip Low Angle Campaign</a></strong><br>
<em>Product-led oblique photography on muted grey, with precise highlighter editorial typography and a distinct composition for every product.</em><br>
<a href="styles/neon-strip-low-angle-campaign/style.json">style.json</a> · <a href="docs/copy-prompts/neon-strip-low-angle-campaign.md">prompt</a> · <a href="styles/neon-strip-low-angle-campaign/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="op-stripe-card-editorial"></a>
<a href="styles/op-stripe-card-editorial"><img src="assets/thumbs/op-stripe-card-editorial-16x9.jpg" alt="Op Stripe Card Editorial preview"></a>
<p><strong><a href="styles/op-stripe-card-editorial">Op Stripe Card Editorial</a></strong><br>
<em>Playing-card editorial language with optical black ink ribbons, monumental high-contrast serif type, and a crisp colored figure on textured light paper.</em><br>
<a href="styles/op-stripe-card-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/op-stripe-card-editorial.md">prompt</a> · <a href="styles/op-stripe-card-editorial/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="skyward-condensed-action"></a>
<a href="styles/skyward-condensed-action"><img src="assets/thumbs/skyward-condensed-action-16x9.jpg" alt="Skyward Condensed Action preview"></a>
<p><strong><a href="styles/skyward-condensed-action">Skyward Condensed Action</a></strong><br>
<em>Worm-eye airborne sports photography against open cool blue sky, with monumental ultra-condensed fluorescent type occluded by a foreshortened silhouette.</em><br>
<a href="styles/skyward-condensed-action/style.json">style.json</a> · <a href="docs/copy-prompts/skyward-condensed-action.md">prompt</a> · <a href="styles/skyward-condensed-action/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="color-pop-interlocked-marker-type"></a>
<a href="styles/color-pop-interlocked-marker-type"><img src="assets/thumbs/color-pop-interlocked-marker-type-16x9.jpg" alt="Color Pop Interlocked Marker Type preview"></a>
<p><strong><a href="styles/color-pop-interlocked-marker-type">Color Pop Interlocked Marker Type</a></strong><br>
<em>Playful hand-drawn megatype posters with irregular interlocking colored letters, bold black marker contours, sparse doodles, and neutral paper.</em><br>
<a href="styles/color-pop-interlocked-marker-type/style.json">style.json</a> · <a href="docs/copy-prompts/color-pop-interlocked-marker-type.md">prompt</a> · <a href="styles/color-pop-interlocked-marker-type/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="grainy-envelope-flyer-collage"></a>
<a href="styles/grainy-envelope-flyer-collage"><img src="assets/thumbs/grainy-envelope-flyer-collage-16x9.jpg" alt="Grainy Envelope Flyer Collage preview"></a>
<p><strong><a href="styles/grainy-envelope-flyer-collage">Grainy Envelope Flyer Collage</a></strong><br>
<em>Tactile event posters with repeated photocopied flyers spilling from a saturated paper envelope, framed by cutout icons and spare black type.</em><br>
<a href="styles/grainy-envelope-flyer-collage/style.json">style.json</a> · <a href="docs/copy-prompts/grainy-envelope-flyer-collage.md">prompt</a> · <a href="styles/grainy-envelope-flyer-collage/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="monochrome-tech-grid-editorial"></a>
<a href="styles/monochrome-tech-grid-editorial"><img src="assets/thumbs/monochrome-tech-grid-editorial-16x9.jpg" alt="Monochrome Tech-Grid Editorial preview"></a>
<p><strong><a href="styles/monochrome-tech-grid-editorial">Monochrome Tech-Grid Editorial</a></strong><br>
<em>Severe black-and-white editorial posters with an oversized compressed headline, a dense technical micro-information grid, and one monumentally cropped documentary photograph.</em><br>
<a href="styles/monochrome-tech-grid-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/monochrome-tech-grid-editorial.md">prompt</a> · <a href="styles/monochrome-tech-grid-editorial/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="tangerine-type-helix-fisheye"></a>
<a href="styles/tangerine-type-helix-fisheye"><img src="assets/thumbs/tangerine-type-helix-fisheye-16x9.jpg" alt="Sculptural Type Helix — Refined preview"></a>
<p><strong><a href="styles/tangerine-type-helix-fisheye">Sculptural Type Helix — Refined</a></strong><br>
<em>Close wide-angle portraits wrapped by a descending sculptural 3D type helix, with strong near/far letter scale, unobstructed faces, and case-specific materials and palettes.</em><br>
<a href="styles/tangerine-type-helix-fisheye/style.json">style.json</a> · <a href="docs/copy-prompts/tangerine-type-helix-fisheye.md">prompt</a> · <a href="styles/tangerine-type-helix-fisheye/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="motorsport-technical-editorial"></a>
<a href="styles/motorsport-technical-editorial"><img src="assets/thumbs/motorsport-technical-editorial-16x9.jpg" alt="Motorsport Technical Editorial preview"></a>
<p><strong><a href="styles/motorsport-technical-editorial">Motorsport Technical Editorial</a></strong><br>
<em>High-energy motorsport editorial posters with dramatic racing photography, oversized condensed type, industrial info cards, and signal-yellow technical accents.</em><br>
<a href="styles/motorsport-technical-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/motorsport-technical-editorial.md">prompt</a> · <a href="styles/motorsport-technical-editorial/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="split-ink-monumental-editorial"></a>
<a href="styles/split-ink-monumental-editorial"><img src="assets/thumbs/split-ink-monumental-editorial-16x9.jpg" alt="Split Ink Monumental Editorial preview"></a>
<p><strong><a href="styles/split-ink-monumental-editorial">Split Ink Monumental Editorial</a></strong><br>
<em>High-contrast editorial collage with cream-and-vermilion split fields, monumental cropped black letter architecture, monochrome full-body subjects, and tactile screenprint texture.</em><br>
<a href="styles/split-ink-monumental-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/split-ink-monumental-editorial.md">prompt</a> · <a href="styles/split-ink-monumental-editorial/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="crimson-vanishing-point-editorial"></a>
<a href="styles/crimson-vanishing-point-editorial"><img src="assets/thumbs/crimson-vanishing-point-editorial-16x9.jpg" alt="Crimson Vanishing Point Editorial preview"></a>
<p><strong><a href="styles/crimson-vanishing-point-editorial">Crimson Vanishing Point Editorial</a></strong><br>
<em>Monochrome ultra-wide forced-perspective corridors with a lone silhouette walker, giant scarlet geometric letter planes receding toward the vanishing point, and motion-blurred crowds.</em><br>
<a href="styles/crimson-vanishing-point-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/crimson-vanishing-point-editorial.md">prompt</a> · <a href="styles/crimson-vanishing-point-editorial/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="retro-pop-sticker-cutout"></a>
<a href="styles/retro-pop-sticker-cutout"><img src="assets/thumbs/retro-pop-sticker-cutout-16x9.jpg" alt="Retro Pop Sticker Cutout preview"></a>
<p><strong><a href="styles/retro-pop-sticker-cutout">Retro Pop Sticker Cutout</a></strong><br>
<em>Retro-pop scrapbook posters with oversized yellow headline typography, scarlet offset shadows, thick white die-cut photo cutouts, textured cobalt-blue paper, and playful accent stickers.</em><br>
<a href="styles/retro-pop-sticker-cutout/style.json">style.json</a> · <a href="docs/copy-prompts/retro-pop-sticker-cutout.md">prompt</a> · <a href="styles/retro-pop-sticker-cutout/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="red-monochrome-editorial-grid"></a>
<a href="styles/red-monochrome-editorial-grid"><img src="assets/thumbs/red-monochrome-editorial-grid-16x9.jpg" alt="Red Monochrome Editorial Grid preview"></a>
<p><strong><a href="styles/red-monochrome-editorial-grid">Red Monochrome Editorial Grid</a></strong><br>
<em>Confrontational editorial posters with monumental condensed type, red-and-black duotone photography, rigid off-white gutters, and paper-like ink grain treated as equal grid modules.</em><br>
<a href="styles/red-monochrome-editorial-grid/style.json">style.json</a> · <a href="docs/copy-prompts/red-monochrome-editorial-grid.md">prompt</a> · <a href="styles/red-monochrome-editorial-grid/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="split-scorched-editorial-poster"></a>
<a href="styles/split-scorched-editorial-poster"><img src="assets/thumbs/split-scorched-editorial-poster-16x9.jpg" alt="Split Scorched Editorial Poster preview"></a>
<p><strong><a href="styles/split-scorched-editorial-poster">Split Scorched Editorial Poster</a></strong><br>
<em>High-contrast editorial campaign posters with a dark ember-lit cropped hero, an oversized foreground prop that breaks the dark-versus-paper seam, and a quiet warm-paper type field.</em><br>
<a href="styles/split-scorched-editorial-poster/style.json">style.json</a> · <a href="docs/copy-prompts/split-scorched-editorial-poster.md">prompt</a> · <a href="styles/split-scorched-editorial-poster/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="neon-scribble-editorial-poster"></a>
<a href="styles/neon-scribble-editorial-poster"><img src="assets/thumbs/neon-scribble-editorial-poster-16x9.jpg" alt="Neon Scribble Editorial Poster preview"></a>
<p><strong><a href="styles/neon-scribble-editorial-poster">Neon Scribble Editorial Poster</a></strong><br>
<em>Confrontational editorial posters with monumental ultra-condensed red type, a cropped black-and-white halftone portrait, offset photo fragments, and electric-blue and acid-green marker scribbles.</em><br>
<a href="styles/neon-scribble-editorial-poster/style.json">style.json</a> · <a href="docs/copy-prompts/neon-scribble-editorial-poster.md">prompt</a> · <a href="styles/neon-scribble-editorial-poster/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="vermilion-folk-screenprint-character-poster"></a>
<a href="styles/vermilion-folk-screenprint-character-poster"><img src="assets/thumbs/vermilion-folk-screenprint-character-poster-16x9.jpg" alt="Vermilion Folk Screenprint Character Poster preview"></a>
<p><strong><a href="styles/vermilion-folk-screenprint-character-poster">Vermilion Folk Screenprint Character Poster</a></strong><br>
<em>Hand-pulled theatrical screenprint posters with a monumental front-facing character, a limited vermilion-to-rose ink family, carved folk-pattern fills, and integrated hand-lettered type.</em><br>
<a href="styles/vermilion-folk-screenprint-character-poster/style.json">style.json</a> · <a href="docs/copy-prompts/vermilion-folk-screenprint-character-poster.md">prompt</a> · <a href="styles/vermilion-folk-screenprint-character-poster/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="primary-block-isometric-editorial-poster-style"></a>
<a href="styles/primary-block-isometric-editorial-poster-style"><img src="assets/thumbs/primary-block-isometric-editorial-poster-style-16x9.jpg" alt="Primary Block Isometric Editorial Poster Style preview"></a>
<p><strong><a href="styles/primary-block-isometric-editorial-poster-style">Primary Block Isometric Editorial Poster Style</a></strong><br>
<em>Crisp editorial posters built from a diagonal cluster of oversized rounded cuboids in oblique isometric depth, with primary-color top planes, oversized grotesk labels, and Swiss-style perimeter copy.</em><br>
<a href="styles/primary-block-isometric-editorial-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/primary-block-isometric-editorial-poster-style.md">prompt</a> · <a href="styles/primary-block-isometric-editorial-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="signal-red-contour-poster"></a>
<a href="styles/signal-red-contour-poster"><img src="assets/thumbs/signal-red-contour-poster-16x9.jpg" alt="Signal Red Contour Poster preview"></a>
<p><strong><a href="styles/signal-red-contour-poster">Signal Red Contour Poster</a></strong><br>
<em>Severe two-ink public-information posters with a near-black field, a monumental flat silhouette traced by an agitated signal-red contour, and detached white grotesk text fragments.</em><br>
<a href="styles/signal-red-contour-poster/style.json">style.json</a> · <a href="docs/copy-prompts/signal-red-contour-poster.md">prompt</a> · <a href="styles/signal-red-contour-poster/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="electric-yellow-cutout-megatype-poster-style"></a>
<a href="styles/electric-yellow-cutout-megatype-poster-style"><img src="assets/thumbs/electric-yellow-cutout-megatype-poster-style-16x9.jpg" alt="Electric Yellow Cutout Megatype Poster Style preview"></a>
<p><strong><a href="styles/electric-yellow-cutout-megatype-poster-style">Electric Yellow Cutout Megatype Poster Style</a></strong><br>
<em>High-impact pop ad posters placing an oversized photoreal cutout over monumental warped display lettering, on an electric-yellow field with black-and-cobalt type and severe cropping.</em><br>
<a href="styles/electric-yellow-cutout-megatype-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/electric-yellow-cutout-megatype-poster-style.md">prompt</a> · <a href="styles/electric-yellow-cutout-megatype-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="burnt-orange-halftone-hero-collage"></a>
<a href="styles/burnt-orange-halftone-hero-collage"><img src="assets/thumbs/burnt-orange-halftone-hero-collage-16x9.jpg" alt="Burnt Orange Halftone Hero Collage preview"></a>
<p><strong><a href="styles/burnt-orange-halftone-hero-collage">Burnt Orange Halftone Hero Collage</a></strong><br>
<em>Dense celebratory editorial posters with a flash-lit photographic hero cutout, burnt-orange screenprint panels, monumental condensed headlines, coarse halftone diagrams, and dry-brush lettering.</em><br>
<a href="styles/burnt-orange-halftone-hero-collage/style.json">style.json</a> · <a href="docs/copy-prompts/burnt-orange-halftone-hero-collage.md">prompt</a> · <a href="styles/burnt-orange-halftone-hero-collage/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="signal-red-petal-profile-editorial-cover"></a>
<a href="styles/signal-red-petal-profile-editorial-cover"><img src="assets/thumbs/signal-red-petal-profile-editorial-cover-16x9.jpg" alt="Signal Red Petal Profile Editorial Cover preview"></a>
<p><strong><a href="styles/signal-red-petal-profile-editorial-cover">Signal Red Petal Profile Editorial Cover</a></strong><br>
<em>Maximal indie-magazine covers with a fragmented signal-red masthead, a monumental flat-color side-profile portrait, and a right-heavy mantle of overlapping cobalt, coral, and pink petal lobes.</em><br>
<a href="styles/signal-red-petal-profile-editorial-cover/style.json">style.json</a> · <a href="docs/copy-prompts/signal-red-petal-profile-editorial-cover.md">prompt</a> · <a href="styles/signal-red-petal-profile-editorial-cover/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="cobalt-pop-cutout-editorial"></a>
<a href="styles/cobalt-pop-cutout-editorial"><img src="assets/thumbs/cobalt-pop-cutout-editorial-16x9.jpg" alt="Cobalt Pop Cutout Editorial preview"></a>
<p><strong><a href="styles/cobalt-pop-cutout-editorial">Cobalt Pop Cutout Editorial</a></strong><br>
<em>High-saturation editorial posters pairing a low-angle photographic cutout with oversized irregular orange lettering, a cobalt-to-sky-blue field, and flat green organic shapes.</em><br>
<a href="styles/cobalt-pop-cutout-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/cobalt-pop-cutout-editorial.md">prompt</a> · <a href="styles/cobalt-pop-cutout-editorial/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="crimson-noir-newsprint-editorial-style"></a>
<a href="styles/crimson-noir-newsprint-editorial-style"><img src="assets/thumbs/crimson-noir-newsprint-editorial-style-16x9.jpg" alt="Crimson Noir Newsprint Editorial preview"></a>
<p><strong><a href="styles/crimson-noir-newsprint-editorial-style">Crimson Noir Newsprint Editorial</a></strong><br>
<em>Prestige culture-magazine covers with a monumental grayscale portrait, narrow Didone display type, selective deep-crimson fragments, and a fibrous newsprint finish.</em><br>
<a href="styles/crimson-noir-newsprint-editorial-style/style.json">style.json</a> · <a href="docs/copy-prompts/crimson-noir-newsprint-editorial-style.md">prompt</a> · <a href="styles/crimson-noir-newsprint-editorial-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="electric-cobalt-motion-type-poster-style"></a>
<a href="styles/electric-cobalt-motion-type-poster-style"><img src="assets/thumbs/electric-cobalt-motion-type-poster-style-16x9.jpg" alt="Electric Cobalt Motion Type Poster preview"></a>
<p><strong><a href="styles/electric-cobalt-motion-type-poster-style">Electric Cobalt Motion Type Poster</a></strong><br>
<em>High-energy event posters with a full-bleed motion-smeared photo, a cobalt field, fluorescent-green ultra-condensed type, oversized lower-edge numerals, and analog print texture.</em><br>
<a href="styles/electric-cobalt-motion-type-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/electric-cobalt-motion-type-poster-style.md">prompt</a> · <a href="styles/electric-cobalt-motion-type-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="cobalt-torn-didone-portrait-editorial-style"></a>
<a href="styles/cobalt-torn-didone-portrait-editorial-style"><img src="assets/thumbs/cobalt-torn-didone-portrait-editorial-style-16x9.jpg" alt="Cobalt Torn Didone Portrait Editorial preview"></a>
<p><strong><a href="styles/cobalt-torn-didone-portrait-editorial-style">Cobalt Torn Didone Portrait Editorial</a></strong><br>
<em>Sparse fashion-editorial posters with a warm paper field, a centered halftone portrait, monumental cobalt Didone type, and an irregular torn-paper reveal.</em><br>
<a href="styles/cobalt-torn-didone-portrait-editorial-style/style.json">style.json</a> · <a href="docs/copy-prompts/cobalt-torn-didone-portrait-editorial-style.md">prompt</a> · <a href="styles/cobalt-torn-didone-portrait-editorial-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="foreshortened-gradient-impact-ad-style"></a>
<a href="styles/foreshortened-gradient-impact-ad-style"><img src="assets/thumbs/foreshortened-gradient-impact-ad-style-16x9.jpg" alt="Foreshortened Gradient Impact Ad Style preview"></a>
<p><strong><a href="styles/foreshortened-gradient-impact-ad-style">Foreshortened Gradient Impact Ad Style</a></strong><br>
<em>Kinetic worm's-eye ad posters with a monumental foreground product, a receding figure, giant edge-cropped diagonal neo-grotesk type, and a dark-to-luminous gradient field.</em><br>
<a href="styles/foreshortened-gradient-impact-ad-style/style.json">style.json</a> · <a href="docs/copy-prompts/foreshortened-gradient-impact-ad-style.md">prompt</a> · <a href="styles/foreshortened-gradient-impact-ad-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="vermilion-photocopy-tension-editorial"></a>
<a href="styles/vermilion-photocopy-tension-editorial"><img src="assets/thumbs/vermilion-photocopy-tension-editorial-16x9.jpg" alt="Vermilion Photocopy Tension Editorial preview"></a>
<p><strong><a href="styles/vermilion-photocopy-tension-editorial">Vermilion Photocopy Tension Editorial</a></strong><br>
<em>Confrontational posters built from one monumentally cropped near-binary photocopy photograph, a vertical condensed headline rail, compact annotations, and a single vermilion ink layer of sharp shards and edge-born organic forms.</em><br>
<a href="styles/vermilion-photocopy-tension-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/vermilion-photocopy-tension-editorial.md">prompt</a> · <a href="styles/vermilion-photocopy-tension-editorial/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="cobalt-xerox-script-editorial-poster-style"></a>
<a href="styles/cobalt-xerox-script-editorial-poster-style"><img src="assets/thumbs/cobalt-xerox-script-editorial-poster-style-16x9.jpg" alt="Cobalt Xerox Script Editorial Poster preview"></a>
<p><strong><a href="styles/cobalt-xerox-script-editorial-poster-style">Cobalt Xerox Script Editorial Poster</a></strong><br>
<em>Compressed cobalt posters where fragmented grotesk headlines, two enormous repeated outline-script words, an ambiguous macro halftone photo, a dark flat Xerox cutout, and dense microcopy collide edge to edge.</em><br>
<a href="styles/cobalt-xerox-script-editorial-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/cobalt-xerox-script-editorial-poster-style.md">prompt</a> · <a href="styles/cobalt-xerox-script-editorial-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="coral-window-megatype-motion-poster-style"></a>
<a href="styles/coral-window-megatype-motion-poster-style"><img src="assets/thumbs/coral-window-megatype-motion-poster-style-16x9.jpg" alt="Coral Window Megatype Motion Poster preview"></a>
<p><strong><a href="styles/coral-window-megatype-motion-poster-style">Coral Window Megatype Motion Poster</a></strong><br>
<em>Tactile motion posters built from a coral-red paper field, one pale-blue photographic window, colossal black condensed type crossing the image boundary, a single action subject, sparse micro labels, and one bold direction symbol.</em><br>
<a href="styles/coral-window-megatype-motion-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/coral-window-megatype-motion-poster-style.md">prompt</a> · <a href="styles/coral-window-megatype-motion-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="cobalt-megatype-roadside-travel-editorial-style"></a>
<a href="styles/cobalt-megatype-roadside-travel-editorial-style"><img src="assets/thumbs/cobalt-megatype-roadside-travel-editorial-style-16x9.jpg" alt="Cobalt Megatype Roadside Travel Editorial preview"></a>
<p><strong><a href="styles/cobalt-megatype-roadside-travel-editorial-style">Cobalt Megatype Roadside Travel Editorial</a></strong><br>
<em>Nostalgic roadside-travel posters combining cropped cobalt megatype, sparse locator graphics, warm straight-on architectural photography, cream uncoated paper, and one loose hand-painted word across the dark foreground.</em><br>
<a href="styles/cobalt-megatype-roadside-travel-editorial-style/style.json">style.json</a> · <a href="docs/copy-prompts/cobalt-megatype-roadside-travel-editorial-style.md">prompt</a> · <a href="styles/cobalt-megatype-roadside-travel-editorial-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="surreal-megatype-dossier-collage"></a>
<a href="styles/surreal-megatype-dossier-collage"><img src="assets/thumbs/surreal-megatype-dossier-collage-16x9.jpg" alt="Surreal Megatype Dossier Collage preview"></a>
<p><strong><a href="styles/surreal-megatype-dossier-collage">Surreal Megatype Dossier Collage</a></strong><br>
<em>Dense neo-editorial posters layering monumental white typography behind a centered surreal photographic cutout, framed by technical microcopy, ruled panels, celestial symbols, and coarse vintage grain on black.</em><br>
<a href="styles/surreal-megatype-dossier-collage/style.json">style.json</a> · <a href="docs/copy-prompts/surreal-megatype-dossier-collage.md">prompt</a> · <a href="styles/surreal-megatype-dossier-collage/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="urban-photo-ink-beast-collage-style"></a>
<a href="styles/urban-photo-ink-beast-collage-style"><img src="assets/thumbs/urban-photo-ink-beast-collage-style-16x9.jpg" alt="Urban Photo Ink Beast Collage Style preview"></a>
<p><strong><a href="styles/urban-photo-ink-beast-collage-style">Urban Photo Ink Beast Collage Style</a></strong><br>
<em>Surreal collage posters layering monumental flat-ink beasts and tiny figures over faded archival city photography, with cut-paper masses, hand-drawn contours, and sparse bright accents.</em><br>
<a href="styles/urban-photo-ink-beast-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/urban-photo-ink-beast-collage-style.md">prompt</a> · <a href="styles/urban-photo-ink-beast-collage-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="prismatic-glass-animal-weekend-editorial"></a>
<a href="styles/prismatic-glass-animal-weekend-editorial"><img src="assets/thumbs/prismatic-glass-animal-weekend-editorial-16x9.jpg" alt="Prismatic Glass Animal Weekend Editorial preview"></a>
<p><strong><a href="styles/prismatic-glass-animal-weekend-editorial">Prismatic Glass Animal Weekend Editorial</a></strong><br>
<em>Sparse black posters built around one oversized translucent glass animal with smoky depth, liquid-chrome edges, rainbow refractions, and futuristic micro-editorial weekend copy.</em><br>
<a href="styles/prismatic-glass-animal-weekend-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/prismatic-glass-animal-weekend-editorial.md">prompt</a> · <a href="styles/prismatic-glass-animal-weekend-editorial/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="sun-faded-scenic-editorial-poster"></a>
<a href="styles/sun-faded-scenic-editorial-poster"><img src="assets/thumbs/sun-faded-scenic-editorial-poster-16x9.jpg" alt="Sun-Faded Scenic Editorial Poster preview"></a>
<p><strong><a href="styles/sun-faded-scenic-editorial-poster">Sun-Faded Scenic Editorial Poster</a></strong><br>
<em>Nostalgic scenic travel posters with enormous warm-ivory condensed headlines, a flowing tangerine script accent, tiny magazine microcopy, and sun-faded analog film grain.</em><br>
<a href="styles/sun-faded-scenic-editorial-poster/style.json">style.json</a> · <a href="docs/copy-prompts/sun-faded-scenic-editorial-poster.md">prompt</a> · <a href="styles/sun-faded-scenic-editorial-poster/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="cyan-grain-macro-megatype-poster-style"></a>
<a href="styles/cyan-grain-macro-megatype-poster-style"><img src="assets/thumbs/cyan-grain-macro-megatype-poster-style-16x9.jpg" alt="Cyan Grain Macro Megatype Poster preview"></a>
<p><strong><a href="styles/cyan-grain-macro-megatype-poster-style">Cyan Grain Macro Megatype Poster</a></strong><br>
<em>Sparse experimental posters built from one radically enlarged macro photograph, a saturated cyan field, monumental interlocking white letterforms, and tactile analog print grain.</em><br>
<a href="styles/cyan-grain-macro-megatype-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/cyan-grain-macro-megatype-poster-style.md">prompt</a> · <a href="styles/cyan-grain-macro-megatype-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="retro-future-chrome-portrait-dossier"></a>
<a href="styles/retro-future-chrome-portrait-dossier"><img src="assets/thumbs/retro-future-chrome-portrait-dossier-16x9.jpg" alt="Retro Future Chrome Portrait Dossier preview"></a>
<p><strong><a href="styles/retro-future-chrome-portrait-dossier">Retro Future Chrome Portrait Dossier</a></strong><br>
<em>Retro-futurist editorial portrait posters with a technical dossier sidebar, an edge-cropped posterized face, liquid-chrome interruptions, optical diagrams, and coarse halftone print grain.</em><br>
<a href="styles/retro-future-chrome-portrait-dossier/style.json">style.json</a> · <a href="docs/copy-prompts/retro-future-chrome-portrait-dossier.md">prompt</a> · <a href="styles/retro-future-chrome-portrait-dossier/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="pink-anime-motorcycle-spec-poster-style"></a>
<a href="styles/pink-anime-motorcycle-spec-poster-style"><img src="assets/thumbs/pink-anime-motorcycle-spec-poster-style-16x9.jpg" alt="Pink Anime Motorcycle Spec Poster Style preview"></a>
<p><strong><a href="styles/pink-anime-motorcycle-spec-poster-style">Pink Anime Motorcycle Spec Poster Style</a></strong><br>
<em>Anime motorsport dossier posters pairing an original rider with a hero motorcycle, oversized italic model codes, a cream-and-magenta editorial grid, and a compact spec card.</em><br>
<a href="styles/pink-anime-motorcycle-spec-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/pink-anime-motorcycle-spec-poster-style.md">prompt</a> · <a href="styles/pink-anime-motorcycle-spec-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="xerox-neon-editorial-collage-style"></a>
<a href="styles/xerox-neon-editorial-collage-style"><img src="assets/thumbs/xerox-neon-editorial-collage-style-16x9.jpg" alt="Xerox Neon Editorial Collage preview"></a>
<p><strong><a href="styles/xerox-neon-editorial-collage-style">Xerox Neon Editorial Collage</a></strong><br>
<em>Photocopied editorial collage posters with a distressed black headline, a halftone photo cutout, cyan-green misregistration, fluorescent paint swashes, and marker scribbles.</em><br>
<a href="styles/xerox-neon-editorial-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/xerox-neon-editorial-collage-style.md">prompt</a> · <a href="styles/xerox-neon-editorial-collage-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="crimson-ink-manga-dossier"></a>
<a href="styles/crimson-ink-manga-dossier"><img src="assets/thumbs/crimson-ink-manga-dossier-16x9.jpg" alt="Crimson Ink Manga Dossier preview"></a>
<p><strong><a href="styles/crimson-ink-manga-dossier">Crimson Ink Manga Dossier</a></strong><br>
<em>High-density manga dossier posters with a foreshortened hero, distressed condensed headlines, newspaper sidebars, and a crimson-black-paper palette.</em><br>
<a href="styles/crimson-ink-manga-dossier/style.json">style.json</a> · <a href="docs/copy-prompts/crimson-ink-manga-dossier.md">prompt</a> · <a href="styles/crimson-ink-manga-dossier/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="lime-loop-megatype-action-poster-style"></a>
<a href="styles/lime-loop-megatype-action-poster-style"><img src="assets/thumbs/lime-loop-megatype-action-poster-style-16x9.jpg" alt="Lime Loop Megatype Action Poster preview"></a>
<p><strong><a href="styles/lime-loop-megatype-action-poster-style">Lime Loop Megatype Action Poster</a></strong><br>
<em>Studio action posters with an overhead subject, stacked dark-green megatype, a fluorescent-lime motion loop, and clean white space.</em><br>
<a href="styles/lime-loop-megatype-action-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/lime-loop-megatype-action-poster-style.md">prompt</a> · <a href="styles/lime-loop-megatype-action-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="yellow-graffiti-fisheye-manga-street-poster-style"></a>
<a href="styles/yellow-graffiti-fisheye-manga-street-poster-style"><img src="assets/thumbs/yellow-graffiti-fisheye-manga-street-poster-style-16x9.jpg" alt="Yellow Graffiti Fisheye Manga Street Poster Style preview"></a>
<p><strong><a href="styles/yellow-graffiti-fisheye-manga-street-poster-style">Yellow Graffiti Fisheye Manga Street Poster Style</a></strong><br>
<em>Fisheye street posters mixing manga ink cutouts, sprayed yellow graffiti type, pavement tag texture, and anxious character energy.</em><br>
<a href="styles/yellow-graffiti-fisheye-manga-street-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/yellow-graffiti-fisheye-manga-street-poster-style.md">prompt</a> · <a href="styles/yellow-graffiti-fisheye-manga-street-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="red-yellow-product-trophy-collage-style"></a>
<a href="styles/red-yellow-product-trophy-collage-style"><img src="assets/thumbs/red-yellow-product-trophy-collage-style-16x9.jpg" alt="Red Yellow Product Trophy Collage Style preview"></a>
<p><strong><a href="styles/red-yellow-product-trophy-collage-style">Red Yellow Product Trophy Collage Style</a></strong><br>
<em>Fast-food billboard collages with red-and-yellow blocks, glossy cutout products, and a trophy silhouette built from product objects.</em><br>
<a href="styles/red-yellow-product-trophy-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/red-yellow-product-trophy-collage-style.md">prompt</a> · <a href="styles/red-yellow-product-trophy-collage-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="manga-dossier-blueprint-poster"></a>
<a href="styles/manga-dossier-blueprint-poster"><img src="assets/thumbs/manga-dossier-blueprint-poster-16x9.jpg" alt="Manga Dossier Blueprint Poster preview"></a>
<p><strong><a href="styles/manga-dossier-blueprint-poster">Manga Dossier Blueprint Poster</a></strong><br>
<em>Manga dossier posters with cream margins, grayscale ink portraits, cobalt-blue technical panels, and editorial annotation rails.</em><br>
<a href="styles/manga-dossier-blueprint-poster/style.json">style.json</a> · <a href="docs/copy-prompts/manga-dossier-blueprint-poster.md">prompt</a> · <a href="styles/manga-dossier-blueprint-poster/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="red-black-manga-tabloid-poster-style"></a>
<a href="styles/red-black-manga-tabloid-poster-style"><img src="assets/thumbs/red-black-manga-tabloid-poster-style-16x9.jpg" alt="Red Black Manga Tabloid Poster Style preview"></a>
<p><strong><a href="styles/red-black-manga-tabloid-poster-style">Red Black Manga Tabloid Poster Style</a></strong><br>
<em>Dense red-black manga tabloids with cropped ink characters, editorial metadata blocks, halftone shading, and photocopy paper texture.</em><br>
<a href="styles/red-black-manga-tabloid-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/red-black-manga-tabloid-poster-style.md">prompt</a> · <a href="styles/red-black-manga-tabloid-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="ice-cyan-megatype-action-poster-style"></a>
<a href="styles/ice-cyan-megatype-action-poster-style"><img src="assets/thumbs/ice-cyan-megatype-action-poster-style-16x9.jpg" alt="Ice Cyan Megatype Action Poster Style preview"></a>
<p><strong><a href="styles/ice-cyan-megatype-action-poster-style">Ice Cyan Megatype Action Poster Style</a></strong><br>
<em>Ice-white action posters with oversized cyan megatype, ghost text layers, a cutout action photo, and chartreuse motion blur.</em><br>
<a href="styles/ice-cyan-megatype-action-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/ice-cyan-megatype-action-poster-style.md">prompt</a> · <a href="styles/ice-cyan-megatype-action-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="scarlet-megatype-action-collage-style"></a>
<a href="styles/scarlet-megatype-action-collage-style"><img src="assets/thumbs/scarlet-megatype-action-collage-style-16x9.jpg" alt="Scarlet Megatype Action Collage Style preview"></a>
<p><strong><a href="styles/scarlet-megatype-action-collage-style">Scarlet Megatype Action Collage Style</a></strong><br>
<em>Scarlet action key-art with diagonal block megatype, layered cutout subjects, hard graphic shadows, and controlled print grain.</em><br>
<a href="styles/scarlet-megatype-action-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/scarlet-megatype-action-collage-style.md">prompt</a> · <a href="styles/scarlet-megatype-action-collage-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="jagged-red-street-photo-event-poster-style"></a>
<a href="styles/jagged-red-street-photo-event-poster-style"><img src="assets/thumbs/jagged-red-street-photo-event-poster-style-16x9.jpg" alt="Jagged Red Street Photo Event Poster Style preview"></a>
<p><strong><a href="styles/jagged-red-street-photo-event-poster-style">Jagged Red Street Photo Event Poster Style</a></strong><br>
<em>High-impact street posters with black-and-white photo cores, jagged red-and-black display type, thick white gutters, and three-color print energy.</em><br>
<a href="styles/jagged-red-street-photo-event-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/jagged-red-street-photo-event-poster-style.md">prompt</a> · <a href="styles/jagged-red-street-photo-event-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="neon-stadium-3d-hero-type-poster-style"></a>
<a href="styles/neon-stadium-3d-hero-type-poster-style"><img src="assets/thumbs/neon-stadium-3d-hero-type-poster-style-16x9.jpg" alt="Neon Stadium 3D Hero Type Poster Style preview"></a>
<p><strong><a href="styles/neon-stadium-3d-hero-type-poster-style">Neon Stadium 3D Hero Type Poster Style</a></strong><br>
<em>Hyper-saturated 3D stadium posters with toy-like heroes, cropped condensed type, lime-and-purple fields, and motion-blurred debris.</em><br>
<a href="styles/neon-stadium-3d-hero-type-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/neon-stadium-3d-hero-type-poster-style.md">prompt</a> · <a href="styles/neon-stadium-3d-hero-type-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="dusk-cyan-layered-type-poster-style"></a>
<a href="styles/dusk-cyan-layered-type-poster-style"><img src="assets/thumbs/dusk-cyan-layered-type-poster-style-16x9.jpg" alt="Dusk Cyan Layered Type Poster Style preview"></a>
<p><strong><a href="styles/dusk-cyan-layered-type-poster-style">Dusk Cyan Layered Type Poster Style</a></strong><br>
<em>Full-bleed dusk photo posters with navy silhouettes, oversized cyan-and-white type, script swashes, and crisp vector icons.</em><br>
<a href="styles/dusk-cyan-layered-type-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/dusk-cyan-layered-type-poster-style.md">prompt</a> · <a href="styles/dusk-cyan-layered-type-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="electric-blue-cutout-manga-poster-style"></a>
<a href="styles/electric-blue-cutout-manga-poster-style"><img src="assets/thumbs/electric-blue-cutout-manga-poster-style-16x9.jpg" alt="Electric Blue Cutout Manga Poster Style preview"></a>
<p><strong><a href="styles/electric-blue-cutout-manga-poster-style">Electric Blue Cutout Manga Poster Style</a></strong><br>
<em>Electric-blue manga posters with white cutout geometry, rounded modular type, orange microtype, and a cel-shaded subject in exaggerated perspective.</em><br>
<a href="styles/electric-blue-cutout-manga-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/electric-blue-cutout-manga-poster-style.md">prompt</a> · <a href="styles/electric-blue-cutout-manga-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="y2k-streetwear-sticker-collage-style"></a>
<a href="styles/y2k-streetwear-sticker-collage-style"><img src="assets/thumbs/y2k-streetwear-sticker-collage-style-16x9.jpg" alt="Y2K Streetwear Sticker Collage Style preview"></a>
<p><strong><a href="styles/y2k-streetwear-sticker-collage-style">Y2K Streetwear Sticker Collage Style</a></strong><br>
<em>Dense Y2K street collages with cutout subjects, sticker props, comic typography, and saturated yellow-blue-green accents.</em><br>
<a href="styles/y2k-streetwear-sticker-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/y2k-streetwear-sticker-collage-style.md">prompt</a> · <a href="styles/y2k-streetwear-sticker-collage-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="cream-smoke-city-manga-poster-style"></a>
<a href="styles/cream-smoke-city-manga-poster-style"><img src="assets/thumbs/cream-smoke-city-manga-poster-style-16x9.jpg" alt="Cream Smoke City Manga Poster Style preview"></a>
<p><strong><a href="styles/cream-smoke-city-manga-poster-style">Cream Smoke City Manga Poster Style</a></strong><br>
<em>Manga ink city scenes with cream cloud masses, sparse teal frames, peach accents, and precise miniature urban architecture.</em><br>
<a href="styles/cream-smoke-city-manga-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/cream-smoke-city-manga-poster-style.md">prompt</a> · <a href="styles/cream-smoke-city-manga-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="red-yellow-grunge-skate-cover-style"></a>
<a href="styles/red-yellow-grunge-skate-cover-style"><img src="assets/thumbs/red-yellow-grunge-skate-cover-style-16x9.jpg" alt="Red Yellow Grunge Skate Cover Style preview"></a>
<p><strong><a href="styles/red-yellow-grunge-skate-cover-style">Red Yellow Grunge Skate Cover Style</a></strong><br>
<em>Raw red-and-yellow action-culture covers with flash-lit cutouts, warped headline type, boxed callouts, and analog print grit.</em><br>
<a href="styles/red-yellow-grunge-skate-cover-style/style.json">style.json</a> · <a href="docs/copy-prompts/red-yellow-grunge-skate-cover-style.md">prompt</a> · <a href="styles/red-yellow-grunge-skate-cover-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="monochrome-xerox-sports-dossier"></a>
<a href="styles/monochrome-xerox-sports-dossier"><img src="assets/thumbs/monochrome-xerox-sports-dossier-16x9.jpg" alt="Monochrome Xerox Sports Dossier preview"></a>
<p><strong><a href="styles/monochrome-xerox-sports-dossier">Monochrome Xerox Sports Dossier</a></strong><br>
<em>Black-and-white xerox sports dossiers with cropped subjects, inset photo panels, distressed condensed type, and press-kit grain.</em><br>
<a href="styles/monochrome-xerox-sports-dossier/style.json">style.json</a> · <a href="docs/copy-prompts/monochrome-xerox-sports-dossier.md">prompt</a> · <a href="styles/monochrome-xerox-sports-dossier/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="liquid-chrome-clearance-poster-style"></a>
<a href="styles/liquid-chrome-clearance-poster-style"><img src="assets/thumbs/liquid-chrome-clearance-poster-style-16x9.jpg" alt="Liquid Chrome Clearance Poster Style preview"></a>
<p><strong><a href="styles/liquid-chrome-clearance-poster-style">Liquid Chrome Clearance Poster Style</a></strong><br>
<em>High-impact clearance posters with glossy liquid-chrome 3D type, acid-lime gradients, sale-interface microcopy, and barcode-style retail panels.</em><br>
<a href="styles/liquid-chrome-clearance-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/liquid-chrome-clearance-poster-style.md">prompt</a> · <a href="styles/liquid-chrome-clearance-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="hot-ink-comic-poster"></a>
<a href="styles/hot-ink-comic-poster"><img src="assets/thumbs/hot-ink-comic-poster-16x9.jpg" alt="Hot Ink Comic Poster preview"></a>
<p><strong><a href="styles/hot-ink-comic-poster">Hot Ink Comic Poster</a></strong><br>
<em>Loud underground comic flyers with mustard fields, coral cutouts, heavy marker outlines, hand-lettered bubble type, and dense comic symbols.</em><br>
<a href="styles/hot-ink-comic-poster/style.json">style.json</a> · <a href="docs/copy-prompts/hot-ink-comic-poster.md">prompt</a> · <a href="styles/hot-ink-comic-poster/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="kinetic-editorial-photo-collage-style"></a>
<a href="styles/kinetic-editorial-photo-collage-style"><img src="assets/thumbs/kinetic-editorial-photo-collage-style-16x9.jpg" alt="Kinetic Editorial Photo Collage preview"></a>
<p><strong><a href="styles/kinetic-editorial-photo-collage-style">Kinetic Editorial Photo Collage</a></strong><br>
<em>High-energy action posters built from staggered photo tiles, a cutout motion subject, bold black condensed type, loose ink speed marks, and sparse line-art scaffolding.</em><br>
<a href="styles/kinetic-editorial-photo-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/kinetic-editorial-photo-collage-style.md">prompt</a> · <a href="styles/kinetic-editorial-photo-collage-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="sunlit-coastal-product-blitz"></a>
<a href="styles/sunlit-coastal-product-blitz"><img src="assets/thumbs/sunlit-coastal-product-blitz-16x9.jpg" alt="Sunlit Coastal Product Blitz preview"></a>
<p><strong><a href="styles/sunlit-coastal-product-blitz">Sunlit Coastal Product Blitz</a></strong><br>
<em>Sunlit photoreal coastal product ads with tropical botanicals, ocean-blue depth, distressed white brush type, dense label blocks, curved callouts, and gold seal badges.</em><br>
<a href="styles/sunlit-coastal-product-blitz/style.json">style.json</a> · <a href="docs/copy-prompts/sunlit-coastal-product-blitz.md">prompt</a> · <a href="styles/sunlit-coastal-product-blitz/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="monochrome-grid-sneaker-tech-spec"></a>
<a href="styles/monochrome-grid-sneaker-tech-spec"><img src="assets/thumbs/monochrome-grid-sneaker-tech-spec-16x9.jpg" alt="Monochrome Grid Sneaker Tech Spec preview"></a>
<p><strong><a href="styles/monochrome-grid-sneaker-tech-spec">Monochrome Grid Sneaker Tech Spec</a></strong><br>
<em>Black-and-white footwear tech-spec posters with an oversized sneaker hero, engineering grid, evidence panels, macro callouts, pixelated uppercase type, and coarse halftone print.</em><br>
<a href="styles/monochrome-grid-sneaker-tech-spec/style.json">style.json</a> · <a href="docs/copy-prompts/monochrome-grid-sneaker-tech-spec.md">prompt</a> · <a href="styles/monochrome-grid-sneaker-tech-spec/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="sky-blue-lucky-tag-doodle-poster-style"></a>
<a href="styles/sky-blue-lucky-tag-doodle-poster-style"><img src="assets/thumbs/sky-blue-lucky-tag-doodle-poster-style-16x9.jpg" alt="Sky Blue Lucky Tag Doodle Poster Style preview"></a>
<p><strong><a href="styles/sky-blue-lucky-tag-doodle-poster-style">Sky Blue Lucky Tag Doodle Poster Style</a></strong><br>
<em>Sky-blue doodle posters with chunky white type, a hanging lucky-tag plaque, thick black outlines, and one big playful mascot.</em><br>
<a href="styles/sky-blue-lucky-tag-doodle-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/sky-blue-lucky-tag-doodle-poster-style.md">prompt</a> · <a href="styles/sky-blue-lucky-tag-doodle-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="neon-type-photo-scribble-poster"></a>
<a href="styles/neon-type-photo-scribble-poster"><img src="assets/thumbs/neon-type-photo-scribble-poster-16x9.jpg" alt="Neon Type Photo Scribble Poster preview"></a>
<p><strong><a href="styles/neon-type-photo-scribble-poster">Neon Type Photo Scribble Poster</a></strong><br>
<em>Neon event posters with huge condensed type, documentary photo crops, and raw white scribble gestures.</em><br>
<a href="styles/neon-type-photo-scribble-poster/style.json">style.json</a> · <a href="docs/copy-prompts/neon-type-photo-scribble-poster.md">prompt</a> · <a href="styles/neon-type-photo-scribble-poster/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="loose-scribble-riso-print-style"></a>
<a href="styles/loose-scribble-riso-print-style"><img src="assets/thumbs/loose-scribble-riso-print-style-16x9.jpg" alt="Loose Scribble Riso Print Style preview"></a>
<p><strong><a href="styles/loose-scribble-riso-print-style">Loose Scribble Riso Print Style</a></strong><br>
<em>Sparse riso posters with wavering contours, overprint accents, handwritten margins, and visible paper grain.</em><br>
<a href="styles/loose-scribble-riso-print-style/style.json">style.json</a> · <a href="docs/copy-prompts/loose-scribble-riso-print-style.md">prompt</a> · <a href="styles/loose-scribble-riso-print-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="jade-glyph-grocer-collage-poster-style"></a>
<a href="styles/jade-glyph-grocer-collage-poster-style"><img src="assets/thumbs/jade-glyph-grocer-collage-poster-style-16x9.jpg" alt="Jade Glyph Grocer Collage Poster Style preview"></a>
<p><strong><a href="styles/jade-glyph-grocer-collage-poster-style">Jade Glyph Grocer Collage Poster Style</a></strong><br>
<em>Cream grocer posters with jade glyphs, vegetable silhouettes, and glossy produce-photo centerpieces.</em><br>
<a href="styles/jade-glyph-grocer-collage-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/jade-glyph-grocer-collage-poster-style.md">prompt</a> · <a href="styles/jade-glyph-grocer-collage-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="scarlet-court-photo-type-poster-style"></a>
<a href="styles/scarlet-court-photo-type-poster-style"><img src="assets/thumbs/scarlet-court-photo-type-poster-style-16x9.jpg" alt="Scarlet Court Photo Type Poster preview"></a>
<p><strong><a href="styles/scarlet-court-photo-type-poster-style">Scarlet Court Photo Type Poster</a></strong><br>
<em>Scarlet action posters with blue sports panels, cutout athletes, cream typography, and gritty print texture.</em><br>
<a href="styles/scarlet-court-photo-type-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/scarlet-court-photo-type-poster-style.md">prompt</a> · <a href="styles/scarlet-court-photo-type-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="sunlit-kinetic-block-type-photo-poster-style"></a>
<a href="styles/sunlit-kinetic-block-type-photo-poster-style"><img src="assets/thumbs/sunlit-kinetic-block-type-photo-poster-style-16x9.jpg" alt="Sunlit Kinetic Block Type Photo Poster preview"></a>
<p><strong><a href="styles/sunlit-kinetic-block-type-photo-poster-style">Sunlit Kinetic Block Type Photo Poster</a></strong><br>
<em>Sunlit sports editorials with oversized cream block type, diagonal photo crops, and bright sky fields.</em><br>
<a href="styles/sunlit-kinetic-block-type-photo-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/sunlit-kinetic-block-type-photo-poster-style.md">prompt</a> · <a href="styles/sunlit-kinetic-block-type-photo-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="scarlet-block-cutout-doodle-book-cover-style"></a>
<a href="styles/scarlet-block-cutout-doodle-book-cover-style"><img src="assets/thumbs/scarlet-block-cutout-doodle-book-cover-style-16x9.jpg" alt="Scarlet Block Cutout Doodle Book Cover Style preview"></a>
<p><strong><a href="styles/scarlet-block-cutout-doodle-book-cover-style">Scarlet Block Cutout Doodle Book Cover Style</a></strong><br>
<em>Literary white-paper covers with scarlet letterforms, central cutout objects, marker contours, and asymmetrical space.</em><br>
<a href="styles/scarlet-block-cutout-doodle-book-cover-style/style.json">style.json</a> · <a href="docs/copy-prompts/scarlet-block-cutout-doodle-book-cover-style.md">prompt</a> · <a href="styles/scarlet-block-cutout-doodle-book-cover-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="halftone-assemblage-metaphor-psa-poster-style"></a>
<a href="styles/halftone-assemblage-metaphor-psa-poster-style"><img src="assets/thumbs/halftone-assemblage-metaphor-psa-poster-style-16x9.jpg" alt="Halftone Assemblage Metaphor PSA Poster Style preview"></a>
<p><strong><a href="styles/halftone-assemblage-metaphor-psa-poster-style">Halftone Assemblage Metaphor PSA Poster Style</a></strong><br>
<em>Retro PSA posters where everyday materials form symbolic halftone silhouettes on aged paper.</em><br>
<a href="styles/halftone-assemblage-metaphor-psa-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/halftone-assemblage-metaphor-psa-poster-style.md">prompt</a> · <a href="styles/halftone-assemblage-metaphor-psa-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="school-grid-paper-cutout-poster"></a>
<a href="styles/school-grid-paper-cutout-poster"><img src="assets/thumbs/school-grid-paper-cutout-poster-16x9.jpg" alt="School Grid Paper Cutout Poster preview"></a>
<p><strong><a href="styles/school-grid-paper-cutout-poster">School Grid Paper Cutout Poster</a></strong><br>
<em>Nostalgic grid-paper posters with torn-paper cutout objects, handwritten notes, and soft shadows.</em><br>
<a href="styles/school-grid-paper-cutout-poster/style.json">style.json</a> · <a href="docs/copy-prompts/school-grid-paper-cutout-poster.md">prompt</a> · <a href="styles/school-grid-paper-cutout-poster/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="naive-marker-quote-card-style"></a>
<a href="styles/naive-marker-quote-card-style"><img src="assets/thumbs/naive-marker-quote-card-style-16x9.jpg" alt="Naive Marker Quote Card Style preview"></a>
<p><strong><a href="styles/naive-marker-quote-card-style">Naive Marker Quote Card Style</a></strong><br>
<em>Absurd quote-card posters with crude marker outlines, pastel panels, blue lettering, and object gags.</em><br>
<a href="styles/naive-marker-quote-card-style/style.json">style.json</a> · <a href="docs/copy-prompts/naive-marker-quote-card-style.md">prompt</a> · <a href="styles/naive-marker-quote-card-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="sky-blue-home-life-doodle-poster-style"></a>
<a href="styles/sky-blue-home-life-doodle-poster-style"><img src="assets/thumbs/sky-blue-home-life-doodle-poster-style-16x9.jpg" alt="Sky Blue Home Life Doodle Poster Style preview"></a>
<p><strong><a href="styles/sky-blue-home-life-doodle-poster-style">Sky Blue Home Life Doodle Poster Style</a></strong><br>
<em>Sky-blue home-life posters with house insets, giant black lettering, badges, and marker doodle scenes.</em><br>
<a href="styles/sky-blue-home-life-doodle-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/sky-blue-home-life-doodle-poster-style.md">prompt</a> · <a href="styles/sky-blue-home-life-doodle-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="playful-marker-grounding-poster-style"></a>
<a href="styles/playful-marker-grounding-poster-style"><img src="assets/thumbs/playful-marker-grounding-poster-style-16x9.jpg" alt="Playful Marker Grounding Poster Style preview"></a>
<p><strong><a href="styles/playful-marker-grounding-poster-style">Playful Marker Grounding Poster Style</a></strong><br>
<em>Playful grounding posters with cream margins, marker blocks, uneven keylines, big lettering, and mascot figures.</em><br>
<a href="styles/playful-marker-grounding-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/playful-marker-grounding-poster-style.md">prompt</a> · <a href="styles/playful-marker-grounding-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="rough-marker-monster-poster-style"></a>
<a href="styles/rough-marker-monster-poster-style"><img src="assets/thumbs/rough-marker-monster-poster-style-16x9.jpg" alt="Rough Marker Monster Poster Style preview"></a>
<p><strong><a href="styles/rough-marker-monster-poster-style">Rough Marker Monster Poster Style</a></strong><br>
<em>Naive monster posters with thick marker outlines, crayon fills, cream paper, and chunky handmade type.</em><br>
<a href="styles/rough-marker-monster-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/rough-marker-monster-poster-style.md">prompt</a> · <a href="styles/rough-marker-monster-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="cyan-red-shockwave-type-poster-style"></a>
<a href="styles/cyan-red-shockwave-type-poster-style"><img src="assets/thumbs/cyan-red-shockwave-type-poster-style-16x9.jpg" alt="Cyan Red Shockwave Type Poster Style preview"></a>
<p><strong><a href="styles/cyan-red-shockwave-type-poster-style">Cyan Red Shockwave Type Poster Style</a></strong><br>
<em>Cyan-red impact posters with giant block type, jagged shockwaves, yellow accents, and rotated microcopy.</em><br>
<a href="styles/cyan-red-shockwave-type-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/cyan-red-shockwave-type-poster-style.md">prompt</a> · <a href="styles/cyan-red-shockwave-type-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="fantasy-scribble-mascot-poster-style"></a>
<a href="styles/fantasy-scribble-mascot-poster-style"><img src="assets/thumbs/fantasy-scribble-mascot-poster-style-16x9.jpg" alt="Fantasy Scribble Mascot Poster Style preview"></a>
<p><strong><a href="styles/fantasy-scribble-mascot-poster-style">Fantasy Scribble Mascot Poster Style</a></strong><br>
<em>Naive fantasy mascot posters with neon marker fills, huge wobbly type, and dense scribbles.</em><br>
<a href="styles/fantasy-scribble-mascot-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/fantasy-scribble-mascot-poster-style.md">prompt</a> · <a href="styles/fantasy-scribble-mascot-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="crayon-catalog-doodle-poster-style"></a>
<a href="styles/crayon-catalog-doodle-poster-style"><img src="assets/thumbs/crayon-catalog-doodle-poster-style-16x9.jpg" alt="Crayon Catalog Doodle Poster Style preview"></a>
<p><strong><a href="styles/crayon-catalog-doodle-poster-style">Crayon Catalog Doodle Poster Style</a></strong><br>
<em>Sparse crayon catalog posters with red handmade headlines, simple doodles, and folded paper texture.</em><br>
<a href="styles/crayon-catalog-doodle-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/crayon-catalog-doodle-poster-style.md">prompt</a> · <a href="styles/crayon-catalog-doodle-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="blue-halftone-ransom-zine-poster-style"></a>
<a href="styles/blue-halftone-ransom-zine-poster-style"><img src="assets/thumbs/blue-halftone-ransom-zine-poster-style-16x9.jpg" alt="Blue Halftone Ransom Zine Poster Style preview"></a>
<p><strong><a href="styles/blue-halftone-ransom-zine-poster-style">Blue Halftone Ransom Zine Poster Style</a></strong><br>
<em>Cobalt ransom-zine posters with torn scraps, halftone cutouts, and marker lettering.</em><br>
<a href="styles/blue-halftone-ransom-zine-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/blue-halftone-ransom-zine-poster-style.md">prompt</a> · <a href="styles/blue-halftone-ransom-zine-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="market-brush-produce-poster-style"></a>
<a href="styles/market-brush-produce-poster-style"><img src="assets/thumbs/market-brush-produce-poster-style-16x9.jpg" alt="Market Brush Produce Poster Style preview"></a>
<p><strong><a href="styles/market-brush-produce-poster-style">Market Brush Produce Poster Style</a></strong><br>
<em>Farmers-market produce posters with giant glossy crops, rough brush type, and ivory paper space.</em><br>
<a href="styles/market-brush-produce-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/market-brush-produce-poster-style.md">prompt</a> · <a href="styles/market-brush-produce-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="folded-newspaper-product-ad-style"></a>
<a href="styles/folded-newspaper-product-ad-style"><img src="assets/thumbs/folded-newspaper-product-ad-style-16x9.jpg" alt="Folded Newspaper Product Ad Style preview"></a>
<p><strong><a href="styles/folded-newspaper-product-ad-style">Folded Newspaper Product Ad Style</a></strong><br>
<em>Folded newspaper advertorials with oversized product cutouts, dense columns, stamps, and antique-gold type.</em><br>
<a href="styles/folded-newspaper-product-ad-style/style.json">style.json</a> · <a href="docs/copy-prompts/folded-newspaper-product-ad-style.md">prompt</a> · <a href="styles/folded-newspaper-product-ad-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="sunlit-supermodel-nameplate-editorial"></a>
<a href="styles/sunlit-supermodel-nameplate-editorial"><img src="assets/thumbs/sunlit-supermodel-nameplate-editorial-16x9.jpg" alt="Sunlit Supermodel Nameplate Editorial preview"></a>
<p><strong><a href="styles/sunlit-supermodel-nameplate-editorial">Sunlit Supermodel Nameplate Editorial</a></strong><br>
<em>Sunlit supermodel editorials with outdoor texture, nameplate details, and clean lower-third type.</em><br>
<a href="styles/sunlit-supermodel-nameplate-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/sunlit-supermodel-nameplate-editorial.md">prompt</a> · <a href="styles/sunlit-supermodel-nameplate-editorial/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="black-cutout-food-card-ad-style"></a>
<a href="styles/black-cutout-food-card-ad-style"><img src="assets/thumbs/black-cutout-food-card-ad-style-16x9.jpg" alt="Black Cutout Food Card Ad preview"></a>
<p><strong><a href="styles/black-cutout-food-card-ad-style">Black Cutout Food Card Ad</a></strong><br>
<em>Black food-card ads with brush lettering, cutout photography, and street-snack print texture.</em><br>
<a href="styles/black-cutout-food-card-ad-style/style.json">style.json</a> · <a href="docs/copy-prompts/black-cutout-food-card-ad-style.md">prompt</a> · <a href="styles/black-cutout-food-card-ad-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="kinetic-geometric-doodle-cutouts"></a>
<a href="styles/kinetic-geometric-doodle-cutouts"><img src="assets/thumbs/kinetic-geometric-doodle-cutouts-16x9.jpg" alt="Kinetic Geometric Doodle Cutouts preview"></a>
<p><strong><a href="styles/kinetic-geometric-doodle-cutouts">Kinetic Geometric Doodle Cutouts</a></strong><br>
<em>Playful geometric doodle cutouts with flat color pieces, loose lines, and paper grain.</em><br>
<a href="styles/kinetic-geometric-doodle-cutouts/style.json">style.json</a> · <a href="docs/copy-prompts/kinetic-geometric-doodle-cutouts.md">prompt</a> · <a href="styles/kinetic-geometric-doodle-cutouts/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="quiet-luxury-furniture-nameplate-poster-style"></a>
<a href="styles/quiet-luxury-furniture-nameplate-poster-style"><img src="assets/thumbs/quiet-luxury-furniture-nameplate-poster-style-16x9.jpg" alt="Quiet Luxury Furniture Nameplate Poster Style preview"></a>
<p><strong><a href="styles/quiet-luxury-furniture-nameplate-poster-style">Quiet Luxury Furniture Nameplate Poster Style</a></strong><br>
<em>Quiet luxury furniture nameplates with forest-green type, catalog chips, and warm studio restraint.</em><br>
<a href="styles/quiet-luxury-furniture-nameplate-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/quiet-luxury-furniture-nameplate-poster-style.md">prompt</a> · <a href="styles/quiet-luxury-furniture-nameplate-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="kinetic-luxury-street-fashion-cover-style"></a>
<a href="styles/kinetic-luxury-street-fashion-cover-style"><img src="assets/thumbs/kinetic-luxury-street-fashion-cover-style-16x9.jpg" alt="Kinetic Luxury Street Fashion Cover Style preview"></a>
<p><strong><a href="styles/kinetic-luxury-street-fashion-cover-style">Kinetic Luxury Street Fashion Cover Style</a></strong><br>
<em>Street-fashion cover editorials with motion-blurred architecture, luxury garments, and wide-spaced serif type.</em><br>
<a href="styles/kinetic-luxury-street-fashion-cover-style/style.json">style.json</a> · <a href="docs/copy-prompts/kinetic-luxury-street-fashion-cover-style.md">prompt</a> · <a href="styles/kinetic-luxury-street-fashion-cover-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="sunlit-architectural-fashion-editorial"></a>
<a href="styles/sunlit-architectural-fashion-editorial"><img src="assets/thumbs/sunlit-architectural-fashion-editorial-16x9.jpg" alt="Sunlit Architectural Fashion Editorial preview"></a>
<p><strong><a href="styles/sunlit-architectural-fashion-editorial">Sunlit Architectural Fashion Editorial</a></strong><br>
<em>Sunlit fashion editorials with low-angle architecture, warm stone, and elongated silhouettes.</em><br>
<a href="styles/sunlit-architectural-fashion-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/sunlit-architectural-fashion-editorial.md">prompt</a> · <a href="styles/sunlit-architectural-fashion-editorial/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="multi-color-beverage-splash-ad-system-style"></a>
<a href="styles/multi-color-beverage-splash-ad-system-style"><img src="assets/thumbs/multi-color-beverage-splash-ad-system-style-16x9.jpg" alt="Multi-Color Beverage Splash Ad System Style preview"></a>
<p><strong><a href="styles/multi-color-beverage-splash-ad-system-style">Multi-Color Beverage Splash Ad System Style</a></strong><br>
<em>Color-varied beverage launch ads with giant white 3D type and frozen splash motion.</em><br>
<a href="styles/multi-color-beverage-splash-ad-system-style/style.json">style.json</a> · <a href="docs/copy-prompts/multi-color-beverage-splash-ad-system-style.md">prompt</a> · <a href="styles/multi-color-beverage-splash-ad-system-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="yellow-black-manga-food-zine-ad-style"></a>
<a href="styles/yellow-black-manga-food-zine-ad-style"><img src="assets/thumbs/yellow-black-manga-food-zine-ad-style-16x9.jpg" alt="Yellow Black Manga Food Zine Ad Style preview"></a>
<p><strong><a href="styles/yellow-black-manga-food-zine-ad-style">Yellow Black Manga Food Zine Ad Style</a></strong><br>
<em>Black-yellow manga food zine ads with warped type and glossy hero objects.</em><br>
<a href="styles/yellow-black-manga-food-zine-ad-style/style.json">style.json</a> · <a href="docs/copy-prompts/yellow-black-manga-food-zine-ad-style.md">prompt</a> · <a href="styles/yellow-black-manga-food-zine-ad-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="neon-outdoor-diary-longform-collage-style"></a>
<a href="styles/neon-outdoor-diary-longform-collage-style"><img src="assets/thumbs/neon-outdoor-diary-longform-collage-style-16x9.jpg" alt="Neon Outdoor Diary Longform Collage Style preview"></a>
<p><strong><a href="styles/neon-outdoor-diary-longform-collage-style">Neon Outdoor Diary Longform Collage Style</a></strong><br>
<em>Longform outdoor diary collages with acid-green type and torn field-note panels.</em><br>
<a href="styles/neon-outdoor-diary-longform-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/neon-outdoor-diary-longform-collage-style.md">prompt</a> · <a href="styles/neon-outdoor-diary-longform-collage-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="acid-lime-3d-streetwear-type-poster-style"></a>
<a href="styles/acid-lime-3d-streetwear-type-poster-style"><img src="assets/thumbs/acid-lime-3d-streetwear-type-poster-style-16x9.jpg" alt="Acid Lime 3D Streetwear Type Poster Style preview"></a>
<p><strong><a href="styles/acid-lime-3d-streetwear-type-poster-style">Acid Lime 3D Streetwear Type Poster Style</a></strong><br>
<em>Glossy C4D streetwear campaigns with black block type and acid-lime accents.</em><br>
<a href="styles/acid-lime-3d-streetwear-type-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/acid-lime-3d-streetwear-type-poster-style.md">prompt</a> · <a href="styles/acid-lime-3d-streetwear-type-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="electric-blue-silhouette-product-launch-style"></a>
<a href="styles/electric-blue-silhouette-product-launch-style"><img src="assets/thumbs/electric-blue-silhouette-product-launch-style-16x9.jpg" alt="Electric Blue Silhouette Product Launch Style preview"></a>
<p><strong><a href="styles/electric-blue-silhouette-product-launch-style">Electric Blue Silhouette Product Launch Style</a></strong><br>
<em>Premium black-and-blue product launches with glowing silhouettes and cropped type.</em><br>
<a href="styles/electric-blue-silhouette-product-launch-style/style.json">style.json</a> · <a href="docs/copy-prompts/electric-blue-silhouette-product-launch-style.md">prompt</a> · <a href="styles/electric-blue-silhouette-product-launch-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="luxury-perspective-checkerboard-editorial"></a>
<a href="styles/luxury-perspective-checkerboard-editorial"><img src="assets/thumbs/luxury-perspective-checkerboard-editorial-16x9.jpg" alt="Luxury Perspective Checkerboard Editorial preview"></a>
<p><strong><a href="styles/luxury-perspective-checkerboard-editorial">Luxury Perspective Checkerboard Editorial</a></strong><br>
<em>Luxury editorials with checkerboard perspective, script typography, and polished white space.</em><br>
<a href="styles/luxury-perspective-checkerboard-editorial/style.json">style.json</a> · <a href="docs/copy-prompts/luxury-perspective-checkerboard-editorial.md">prompt</a> · <a href="styles/luxury-perspective-checkerboard-editorial/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="sunny-3d-avatar-campaign-style"></a>
<a href="styles/sunny-3d-avatar-campaign-style"><img src="assets/thumbs/sunny-3d-avatar-campaign-style-16x9.jpg" alt="Sunny 3D Avatar Campaign Style preview"></a>
<p><strong><a href="styles/sunny-3d-avatar-campaign-style">Sunny 3D Avatar Campaign Style</a></strong><br>
<em>Sunny campaign 3D avatars with blue skies, bold type, and neon motion marks.</em><br>
<a href="styles/sunny-3d-avatar-campaign-style/style.json">style.json</a> · <a href="docs/copy-prompts/sunny-3d-avatar-campaign-style.md">prompt</a> · <a href="styles/sunny-3d-avatar-campaign-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="y2k-mirror-ui-scribble-collage-style"></a>
<a href="styles/y2k-mirror-ui-scribble-collage-style"><img src="assets/thumbs/y2k-mirror-ui-scribble-collage-style-16x9.jpg" alt="Y2K Mirror UI Scribble Collage Style preview"></a>
<p><strong><a href="styles/y2k-mirror-ui-scribble-collage-style">Y2K Mirror UI Scribble Collage Style</a></strong><br>
<em>Flash-photo Y2K collages with mirror UI panels and electric-blue scribbles.</em><br>
<a href="styles/y2k-mirror-ui-scribble-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/y2k-mirror-ui-scribble-collage-style.md">prompt</a> · <a href="styles/y2k-mirror-ui-scribble-collage-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="neon-plush-gadget-pop-3d-style"></a>
<a href="styles/neon-plush-gadget-pop-3d-style"><img src="assets/thumbs/neon-plush-gadget-pop-3d-style-16x9.jpg" alt="Neon Plush Gadget Pop 3D Style preview"></a>
<p><strong><a href="styles/neon-plush-gadget-pop-3d-style">Neon Plush Gadget Pop 3D Style</a></strong><br>
<em>Neon toy-product 3D renders with plush mascots and chunky gadget props.</em><br>
<a href="styles/neon-plush-gadget-pop-3d-style/style.json">style.json</a> · <a href="docs/copy-prompts/neon-plush-gadget-pop-3d-style.md">prompt</a> · <a href="styles/neon-plush-gadget-pop-3d-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="blue-lime-kinetic-comic-type-poster-style"></a>
<a href="styles/blue-lime-kinetic-comic-type-poster-style"><img src="assets/thumbs/blue-lime-kinetic-comic-type-poster-style-16x9.jpg" alt="Blue Lime Kinetic Comic Type Poster Style preview"></a>
<p><strong><a href="styles/blue-lime-kinetic-comic-type-poster-style">Blue Lime Kinetic Comic Type Poster Style</a></strong><br>
<em>Electric-blue comic posters with lime speech panels and massive black type.</em><br>
<a href="styles/blue-lime-kinetic-comic-type-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/blue-lime-kinetic-comic-type-poster-style.md">prompt</a> · <a href="styles/blue-lime-kinetic-comic-type-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="blue-chinese-perspective-type-canyon-style"></a>
<a href="styles/blue-chinese-perspective-type-canyon-style"><img src="assets/thumbs/blue-chinese-perspective-type-canyon-style-16x9.jpg" alt="Blue Chinese Perspective Type Canyon Style preview"></a>
<p><strong><a href="styles/blue-chinese-perspective-type-canyon-style">Blue Chinese Perspective Type Canyon Style</a></strong><br>
<em>Blue perspective corridors with stacked Chinese display type.</em><br>
<a href="styles/blue-chinese-perspective-type-canyon-style/style.json">style.json</a> · <a href="docs/copy-prompts/blue-chinese-perspective-type-canyon-style.md">prompt</a> · <a href="styles/blue-chinese-perspective-type-canyon-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="rough-ink-music-doodle-poster-style"></a>
<a href="styles/rough-ink-music-doodle-poster-style"><img src="assets/thumbs/rough-ink-music-doodle-poster-style-16x9.jpg" alt="Rough Ink Music Doodle Poster Style preview"></a>
<p><strong><a href="styles/rough-ink-music-doodle-poster-style">Rough Ink Music Doodle Poster Style</a></strong><br>
<em>Hand-inked music posters with brush lettering and playful doodles.</em><br>
<a href="styles/rough-ink-music-doodle-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/rough-ink-music-doodle-poster-style.md">prompt</a> · <a href="styles/rough-ink-music-doodle-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="mono-noir-type-portrait-poster-style"></a>
<a href="styles/mono-noir-type-portrait-poster-style"><img src="assets/thumbs/mono-noir-type-portrait-poster-style-16x9.jpg" alt="Mono Noir Type Portrait Poster Style preview"></a>
<p><strong><a href="styles/mono-noir-type-portrait-poster-style">Mono Noir Type Portrait Poster Style</a></strong><br>
<em>Black-and-white editorial portraits with massive lowercase type.</em><br>
<a href="styles/mono-noir-type-portrait-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/mono-noir-type-portrait-poster-style.md">prompt</a> · <a href="styles/mono-noir-type-portrait-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="bold-block-mascot-poster-style"></a>
<a href="styles/bold-block-mascot-poster-style"><img src="assets/thumbs/bold-block-mascot-poster-style-16x9.jpg" alt="Bold Block Mascot Poster Style preview"></a>
<p><strong><a href="styles/bold-block-mascot-poster-style">Bold Block Mascot Poster Style</a></strong><br>
<em>Flat mascot posters with chunky block type and sticker figures.</em><br>
<a href="styles/bold-block-mascot-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/bold-block-mascot-poster-style.md">prompt</a> · <a href="styles/bold-block-mascot-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="blue-hud-macro-product-poster"></a>
<a href="styles/blue-hud-macro-product-poster"><img src="assets/thumbs/blue-hud-macro-product-poster-16x9.jpg" alt="Blue HUD Macro Creator Tech Poster preview"></a>
<p><strong><a href="styles/blue-hud-macro-product-poster">Blue HUD Macro Creator Tech Poster</a></strong><br>
<em>Glossy macro product posters with blue HUD launch graphics.</em><br>
<a href="styles/blue-hud-macro-product-poster/style.json">style.json</a> · <a href="docs/copy-prompts/blue-hud-macro-product-poster.md">prompt</a> · <a href="styles/blue-hud-macro-product-poster/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="warm-fisheye-product-impact-ad-style"></a>
<a href="styles/warm-fisheye-product-impact-ad-style"><img src="assets/thumbs/warm-fisheye-product-impact-ad-style-16x9.jpg" alt="Warm Fisheye Product Impact Ad Style preview"></a>
<p><strong><a href="styles/warm-fisheye-product-impact-ad-style">Warm Fisheye Product Impact Ad Style</a></strong><br>
<em>Warm fisheye product ads with bold Chinese social-commerce type.</em><br>
<a href="styles/warm-fisheye-product-impact-ad-style/style.json">style.json</a> · <a href="docs/copy-prompts/warm-fisheye-product-impact-ad-style.md">prompt</a> · <a href="styles/warm-fisheye-product-impact-ad-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="olive-scribble-sports-poster-style"></a>
<a href="styles/olive-scribble-sports-poster-style"><img src="assets/thumbs/olive-scribble-sports-poster-style-16x9.jpg" alt="Olive Scribble Sports Poster Style preview"></a>
<p><strong><a href="styles/olive-scribble-sports-poster-style">Olive Scribble Sports Poster Style</a></strong><br>
<em>Handmade sports posters with olive blocks and kinetic scribbles.</em><br>
<a href="styles/olive-scribble-sports-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/olive-scribble-sports-poster-style.md">prompt</a> · <a href="styles/olive-scribble-sports-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="bold-anime-reaction-thumbnail-style"></a>
<a href="styles/bold-anime-reaction-thumbnail-style"><img src="assets/thumbs/bold-anime-reaction-thumbnail-style-16x9.jpg" alt="Bold Anime Reaction Thumbnail Style preview"></a>
<p><strong><a href="styles/bold-anime-reaction-thumbnail-style">Bold Anime Reaction Thumbnail Style</a></strong><br>
<em>High-impact anime thumbnails with bold yellow reaction typography.</em><br>
<a href="styles/bold-anime-reaction-thumbnail-style/style.json">style.json</a> · <a href="docs/copy-prompts/bold-anime-reaction-thumbnail-style.md">prompt</a> · <a href="styles/bold-anime-reaction-thumbnail-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="turquoise-red-techno-manga-poster-style"></a>
<a href="styles/turquoise-red-techno-manga-poster-style"><img src="assets/thumbs/turquoise-red-techno-manga-poster-style-16x9.jpg" alt="Turquoise Red Techno Manga Poster Style preview"></a>
<p><strong><a href="styles/turquoise-red-techno-manga-poster-style">Turquoise Red Techno Manga Poster Style</a></strong><br>
<em>Retro techno-manga posters with turquoise hardware and red lettering.</em><br>
<a href="styles/turquoise-red-techno-manga-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/turquoise-red-techno-manga-poster-style.md">prompt</a> · <a href="styles/turquoise-red-techno-manga-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="chromatic-fisheye-orbit-pop-poster-style"></a>
<a href="styles/chromatic-fisheye-orbit-pop-poster-style"><img src="assets/thumbs/chromatic-fisheye-orbit-pop-poster-style-16x9.jpg" alt="Chromatic Fisheye Orbit Pop Poster Style preview"></a>
<p><strong><a href="styles/chromatic-fisheye-orbit-pop-poster-style">Chromatic Fisheye Orbit Pop Poster Style</a></strong><br>
<em>Pop fisheye posters with orbiting type and chromatic arcs.</em><br>
<a href="styles/chromatic-fisheye-orbit-pop-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/chromatic-fisheye-orbit-pop-poster-style.md">prompt</a> · <a href="styles/chromatic-fisheye-orbit-pop-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="naive-marker-psa-poster-style"></a>
<a href="styles/naive-marker-psa-poster-style"><img src="assets/thumbs/naive-marker-psa-poster-style-16x9.jpg" alt="Naive Marker PSA Poster Style preview"></a>
<p><strong><a href="styles/naive-marker-psa-poster-style">Naive Marker PSA Poster Style</a></strong><br>
<em>Friendly civic PSA posters with naive marker drawings.</em><br>
<a href="styles/naive-marker-psa-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/naive-marker-psa-poster-style.md">prompt</a> · <a href="styles/naive-marker-psa-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="blue-bubble-fisheye-action-poster-style"></a>
<a href="styles/blue-bubble-fisheye-action-poster-style"><img src="assets/thumbs/blue-bubble-fisheye-action-poster-style-16x9.jpg" alt="Blue Bubble Fisheye Action Poster Style preview"></a>
<p><strong><a href="styles/blue-bubble-fisheye-action-poster-style">Blue Bubble Fisheye Action Poster Style</a></strong><br>
<em>Youth action posters with blue bubble type and fisheye photos.</em><br>
<a href="styles/blue-bubble-fisheye-action-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/blue-bubble-fisheye-action-poster-style.md">prompt</a> · <a href="styles/blue-bubble-fisheye-action-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="cozy-bedroom-doodle-companion-snapshot-style"></a>
<a href="styles/cozy-bedroom-doodle-companion-snapshot-style"><img src="assets/thumbs/cozy-bedroom-doodle-companion-snapshot-style-16x9.jpg" alt="Cozy Bedroom Doodle Companion Snapshot Style preview"></a>
<p><strong><a href="styles/cozy-bedroom-doodle-companion-snapshot-style">Cozy Bedroom Doodle Companion Snapshot Style</a></strong><br>
<em>Low-light bedroom snapshots with quiet doodle companion energy.</em><br>
<a href="styles/cozy-bedroom-doodle-companion-snapshot-style/style.json">style.json</a> · <a href="docs/copy-prompts/cozy-bedroom-doodle-companion-snapshot-style.md">prompt</a> · <a href="styles/cozy-bedroom-doodle-companion-snapshot-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="surreal-fish-doodle-landmark-photo-collage-style"></a>
<a href="styles/surreal-fish-doodle-landmark-photo-collage-style"><img src="assets/thumbs/surreal-fish-doodle-landmark-photo-collage-style-16x9.jpg" alt="Surreal Fish Doodle Landmark Photo Collage Style preview"></a>
<p><strong><a href="styles/surreal-fish-doodle-landmark-photo-collage-style">Surreal Fish Doodle Landmark Photo Collage Style</a></strong><br>
<em>Landmark travel photos remixed with folk-art fish doodles.</em><br>
<a href="styles/surreal-fish-doodle-landmark-photo-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/surreal-fish-doodle-landmark-photo-collage-style.md">prompt</a> · <a href="styles/surreal-fish-doodle-landmark-photo-collage-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="plush-comic-toy-product-poster-style"></a>
<a href="styles/plush-comic-toy-product-poster-style"><img src="assets/thumbs/plush-comic-toy-product-poster-style-16x9.jpg" alt="Plush Comic Toy Product Poster Style preview"></a>
<p><strong><a href="styles/plush-comic-toy-product-poster-style">Plush Comic Toy Product Poster Style</a></strong><br>
<em>Toy-product posters with fuzzy plush heroes and comic typography.</em><br>
<a href="styles/plush-comic-toy-product-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/plush-comic-toy-product-poster-style.md">prompt</a> · <a href="styles/plush-comic-toy-product-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="rough-animation-pet-sketch-storyboard-style"></a>
<a href="styles/rough-animation-pet-sketch-storyboard-style"><img src="assets/thumbs/rough-animation-pet-sketch-storyboard-style-16x9.jpg" alt="Rough Animation Pet Sketch Storyboard Style preview"></a>
<p><strong><a href="styles/rough-animation-pet-sketch-storyboard-style">Rough Animation Pet Sketch Storyboard Style</a></strong><br>
<em>Loose pet-comedy storyboard frames with warm sketch texture.</em><br>
<a href="styles/rough-animation-pet-sketch-storyboard-style/style.json">style.json</a> · <a href="docs/copy-prompts/rough-animation-pet-sketch-storyboard-style.md">prompt</a> · <a href="styles/rough-animation-pet-sketch-storyboard-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="tri-color-hardcut-portrait-poster-style"></a>
<a href="styles/tri-color-hardcut-portrait-poster-style"><img src="assets/thumbs/tri-color-hardcut-portrait-poster-style-16x9.jpg" alt="Tri Color Hardcut Portrait Poster Style preview"></a>
<p><strong><a href="styles/tri-color-hardcut-portrait-poster-style">Tri Color Hardcut Portrait Poster Style</a></strong><br>
<em>Three-color portrait posters built from hard-edged cutout planes.</em><br>
<a href="styles/tri-color-hardcut-portrait-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/tri-color-hardcut-portrait-poster-style.md">prompt</a> · <a href="styles/tri-color-hardcut-portrait-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="clean-triptych-travel-vlog-thumbnail-style"></a>
<a href="styles/clean-triptych-travel-vlog-thumbnail-style"><img src="assets/thumbs/clean-triptych-travel-vlog-thumbnail-style-16x9.jpg" alt="Clean Triptych Travel Vlog Thumbnail Style preview"></a>
<p><strong><a href="styles/clean-triptych-travel-vlog-thumbnail-style">Clean Triptych Travel Vlog Thumbnail Style</a></strong><br>
<em>Clean travel thumbnails with three photo panels and soft notes.</em><br>
<a href="styles/clean-triptych-travel-vlog-thumbnail-style/style.json">style.json</a> · <a href="docs/copy-prompts/clean-triptych-travel-vlog-thumbnail-style.md">prompt</a> · <a href="styles/clean-triptych-travel-vlog-thumbnail-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="playful-mascot-doodle-snapshot-style"></a>
<a href="styles/playful-mascot-doodle-snapshot-style"><img src="assets/thumbs/playful-mascot-doodle-snapshot-style-16x9.jpg" alt="Playful Mascot Doodle Snapshot Style preview"></a>
<p><strong><a href="styles/playful-mascot-doodle-snapshot-style">Playful Mascot Doodle Snapshot Style</a></strong><br>
<em>Real-life snapshots layered with mascot stickers and doodles.</em><br>
<a href="styles/playful-mascot-doodle-snapshot-style/style.json">style.json</a> · <a href="docs/copy-prompts/playful-mascot-doodle-snapshot-style.md">prompt</a> · <a href="styles/playful-mascot-doodle-snapshot-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="teenage-skate-scribble-screenprint-poster-style"></a>
<a href="styles/teenage-skate-scribble-screenprint-poster-style"><img src="assets/thumbs/teenage-skate-scribble-screenprint-poster-style-16x9.jpg" alt="Teenage Skate Scribble Screenprint Poster Style preview"></a>
<p><strong><a href="styles/teenage-skate-scribble-screenprint-poster-style">Teenage Skate Scribble Screenprint Poster Style</a></strong><br>
<em>Retro skate posters with scribbled borders and screenprint grit.</em><br>
<a href="styles/teenage-skate-scribble-screenprint-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/teenage-skate-scribble-screenprint-poster-style.md">prompt</a> · <a href="styles/teenage-skate-scribble-screenprint-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="impact-burst-halftone-comic-poster-style"></a>
<a href="styles/impact-burst-halftone-comic-poster-style"><img src="assets/thumbs/impact-burst-halftone-comic-poster-style-16x9.jpg" alt="Impact Burst Halftone Comic Poster Style preview"></a>
<p><strong><a href="styles/impact-burst-halftone-comic-poster-style">Impact Burst Halftone Comic Poster Style</a></strong><br>
<em>Loud comic posters with impact type and halftone bursts.</em><br>
<a href="styles/impact-burst-halftone-comic-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/impact-burst-halftone-comic-poster-style.md">prompt</a> · <a href="styles/impact-burst-halftone-comic-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="sunburst-fisheye-bubble-type-poster-style"></a>
<a href="styles/sunburst-fisheye-bubble-type-poster-style"><img src="assets/thumbs/sunburst-fisheye-bubble-type-poster-style-16x9.jpg" alt="Sunburst Fisheye Bubble Type Poster Style preview"></a>
<p><strong><a href="styles/sunburst-fisheye-bubble-type-poster-style">Sunburst Fisheye Bubble Type Poster Style</a></strong><br>
<em>Summer fisheye posters with sunny bubble typography.</em><br>
<a href="styles/sunburst-fisheye-bubble-type-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/sunburst-fisheye-bubble-type-poster-style.md">prompt</a> · <a href="styles/sunburst-fisheye-bubble-type-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="backseat-transit-doodle-letter-poster-style"></a>
<a href="styles/backseat-transit-doodle-letter-poster-style"><img src="assets/thumbs/backseat-transit-doodle-letter-poster-style-16x9.jpg" alt="Backseat Transit Doodle Letter Poster Style preview"></a>
<p><strong><a href="styles/backseat-transit-doodle-letter-poster-style">Backseat Transit Doodle Letter Poster Style</a></strong><br>
<em>Transit photos turned into energetic hand-lettered travel posters.</em><br>
<a href="styles/backseat-transit-doodle-letter-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/backseat-transit-doodle-letter-poster-style.md">prompt</a> · <a href="styles/backseat-transit-doodle-letter-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="analog-sticker-diary-portrait-poster-style"></a>
<a href="styles/analog-sticker-diary-portrait-poster-style"><img src="assets/thumbs/analog-sticker-diary-portrait-poster-style-16x9.jpg" alt="Analog Sticker Diary Portrait Poster Style preview"></a>
<p><strong><a href="styles/analog-sticker-diary-portrait-poster-style">Analog Sticker Diary Portrait Poster Style</a></strong><br>
<em>Nostalgic diary portraits with stickers and distressed lettering.</em><br>
<a href="styles/analog-sticker-diary-portrait-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/analog-sticker-diary-portrait-poster-style.md">prompt</a> · <a href="styles/analog-sticker-diary-portrait-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="folded-diamond-perspective-type-poster-style"></a>
<a href="styles/folded-diamond-perspective-type-poster-style"><img src="assets/thumbs/folded-diamond-perspective-type-poster-style-16x9.jpg" alt="Folded Diamond Perspective Type Poster Style preview"></a>
<p><strong><a href="styles/folded-diamond-perspective-type-poster-style">Folded Diamond Perspective Type Poster Style</a></strong><br>
<em>Minimal diamond-aperture posters with folded perspective typography.</em><br>
<a href="styles/folded-diamond-perspective-type-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/folded-diamond-perspective-type-poster-style.md">prompt</a> · <a href="styles/folded-diamond-perspective-type-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="gothic-cat-doodle-photo-collage-style"></a>
<a href="styles/gothic-cat-doodle-photo-collage-style"><img src="assets/thumbs/gothic-cat-doodle-photo-collage-style-16x9.jpg" alt="Gothic Cat Doodle Photo Collage Style preview"></a>
<p><strong><a href="styles/gothic-cat-doodle-photo-collage-style">Gothic Cat Doodle Photo Collage Style</a></strong><br>
<em>Dramatic architecture photos with playful cartoon creature overlays.</em><br>
<a href="styles/gothic-cat-doodle-photo-collage-style/style.json">style.json</a> · <a href="docs/copy-prompts/gothic-cat-doodle-photo-collage-style.md">prompt</a> · <a href="styles/gothic-cat-doodle-photo-collage-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="k-pop-apocalypse-ransom-zine-style"></a>
<a href="styles/k-pop-apocalypse-ransom-zine-style"><img src="assets/thumbs/k-pop-apocalypse-ransom-zine-style-16x9.jpg" alt="K-Pop Apocalypse Ransom Zine Style preview"></a>
<p><strong><a href="styles/k-pop-apocalypse-ransom-zine-style">K-Pop Apocalypse Ransom Zine Style</a></strong><br>
<em>Maximal K-pop zines with ransom type and sticker blocks.</em><br>
<a href="styles/k-pop-apocalypse-ransom-zine-style/style.json">style.json</a> · <a href="docs/copy-prompts/k-pop-apocalypse-ransom-zine-style.md">prompt</a> · <a href="styles/k-pop-apocalypse-ransom-zine-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="metro-doodle-snapshot-diary-style"></a>
<a href="styles/metro-doodle-snapshot-diary-style"><img src="assets/thumbs/metro-doodle-snapshot-diary-style-16x9.jpg" alt="Metro Doodle Snapshot Diary preview"></a>
<p><strong><a href="styles/metro-doodle-snapshot-diary-style">Metro Doodle Snapshot Diary</a></strong><br>
<em>Crowded transit snapshots layered with marker doodles and oversized comic faces.</em><br>
<a href="styles/metro-doodle-snapshot-diary-style/style.json">style.json</a> · <a href="docs/copy-prompts/metro-doodle-snapshot-diary-style.md">prompt</a> · <a href="styles/metro-doodle-snapshot-diary-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="mountain-trail-monster-doodle-poster-style"></a>
<a href="styles/mountain-trail-monster-doodle-poster-style"><img src="assets/thumbs/mountain-trail-monster-doodle-poster-style-16x9.jpg" alt="Mountain Trail Monster Doodle Poster Style preview"></a>
<p><strong><a href="styles/mountain-trail-monster-doodle-poster-style">Mountain Trail Monster Doodle Poster Style</a></strong><br>
<em>Outdoor hiking photos remixed with monster companions and annotations.</em><br>
<a href="styles/mountain-trail-monster-doodle-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/mountain-trail-monster-doodle-poster-style.md">prompt</a> · <a href="styles/mountain-trail-monster-doodle-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="neon-doodle-gallery-snapshot-style"></a>
<a href="styles/neon-doodle-gallery-snapshot-style"><img src="assets/thumbs/neon-doodle-gallery-snapshot-style-16x9.jpg" alt="Neon Doodle Gallery Snapshot preview"></a>
<p><strong><a href="styles/neon-doodle-gallery-snapshot-style">Neon Doodle Gallery Snapshot</a></strong><br>
<em>Phone photos covered in hot neon diary doodles.</em><br>
<a href="styles/neon-doodle-gallery-snapshot-style/style.json">style.json</a> · <a href="docs/copy-prompts/neon-doodle-gallery-snapshot-style.md">prompt</a> · <a href="styles/neon-doodle-gallery-snapshot-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="neon-kinetic-typographic-poster-style"></a>
<a href="styles/neon-kinetic-typographic-poster-style"><img src="assets/thumbs/neon-kinetic-typographic-poster-style-16x9.jpg" alt="Neon Kinetic Typographic Poster preview"></a>
<p><strong><a href="styles/neon-kinetic-typographic-poster-style">Neon Kinetic Typographic Poster</a></strong><br>
<em>Outdoor editorial posters with warped neon kinetic typography.</em><br>
<a href="styles/neon-kinetic-typographic-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/neon-kinetic-typographic-poster-style.md">prompt</a> · <a href="styles/neon-kinetic-typographic-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="orange-brush-mascot-action-poster-style"></a>
<a href="styles/orange-brush-mascot-action-poster-style"><img src="assets/thumbs/orange-brush-mascot-action-poster-style-16x9.jpg" alt="Orange Brush Mascot Action Poster Style preview"></a>
<p><strong><a href="styles/orange-brush-mascot-action-poster-style">Orange Brush Mascot Action Poster Style</a></strong><br>
<em>Sparse mascot illustrations with orange brush texture and print grain.</em><br>
<a href="styles/orange-brush-mascot-action-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/orange-brush-mascot-action-poster-style.md">prompt</a> · <a href="styles/orange-brush-mascot-action-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="photo-illustration-overlay-poster-style"></a>
<a href="styles/photo-illustration-overlay-poster-style"><img src="assets/thumbs/photo-illustration-overlay-poster-style-16x9.jpg" alt="Photo Illustration Overlay Poster preview"></a>
<p><strong><a href="styles/photo-illustration-overlay-poster-style">Photo Illustration Overlay Poster</a></strong><br>
<em>City photos composited with saturated 2D character overlays.</em><br>
<a href="styles/photo-illustration-overlay-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/photo-illustration-overlay-poster-style.md">prompt</a> · <a href="styles/photo-illustration-overlay-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="plush-city-festival-mobile-poster-style"></a>
<a href="styles/plush-city-festival-mobile-poster-style"><img src="assets/thumbs/plush-city-festival-mobile-poster-style-16x9.jpg" alt="Plush City Festival Mobile Poster preview"></a>
<p><strong><a href="styles/plush-city-festival-mobile-poster-style">Plush City Festival Mobile Poster</a></strong><br>
<em>Mobile city-event posters with fuzzy mascots and app-card framing.</em><br>
<a href="styles/plush-city-festival-mobile-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/plush-city-festival-mobile-poster-style.md">prompt</a> · <a href="styles/plush-city-festival-mobile-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="pop-bubble-letter-photo-poster-style"></a>
<a href="styles/pop-bubble-letter-photo-poster-style"><img src="assets/thumbs/pop-bubble-letter-photo-poster-style-16x9.jpg" alt="Pop Bubble Letter Photo Poster Style preview"></a>
<p><strong><a href="styles/pop-bubble-letter-photo-poster-style">Pop Bubble Letter Photo Poster Style</a></strong><br>
<em>Fashion photo posters framed by candy-colored bubble letters.</em><br>
<a href="styles/pop-bubble-letter-photo-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/pop-bubble-letter-photo-poster-style.md">prompt</a> · <a href="styles/pop-bubble-letter-photo-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="soft-analog-future-editorial-poster-style"></a>
<a href="styles/soft-analog-future-editorial-poster-style"><img src="assets/thumbs/soft-analog-future-editorial-poster-style-16x9.jpg" alt="Soft Analog Future Editorial Poster preview"></a>
<p><strong><a href="styles/soft-analog-future-editorial-poster-style">Soft Analog Future Editorial Poster</a></strong><br>
<em>Quiet analog-future editorials with grids and retro technology.</em><br>
<a href="styles/soft-analog-future-editorial-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/soft-analog-future-editorial-poster-style.md">prompt</a> · <a href="styles/soft-analog-future-editorial-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="subway-doodle-photo-hybrid-style"></a>
<a href="styles/subway-doodle-photo-hybrid-style"><img src="assets/thumbs/subway-doodle-photo-hybrid-style-16x9.jpg" alt="Subway Doodle Photo Hybrid preview"></a>
<p><strong><a href="styles/subway-doodle-photo-hybrid-style">Subway Doodle Photo Hybrid</a></strong><br>
<em>Subway photos overlaid with social-media-style cartoon doodles and handwritten notes.</em><br>
<a href="styles/subway-doodle-photo-hybrid-style/style.json">style.json</a> · <a href="docs/copy-prompts/subway-doodle-photo-hybrid-style.md">prompt</a> · <a href="styles/subway-doodle-photo-hybrid-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="tokyo-kawaii-travel-collage-poster-style"></a>
<a href="styles/tokyo-kawaii-travel-collage-poster-style"><img src="assets/thumbs/tokyo-kawaii-travel-collage-poster-style-16x9.jpg" alt="Tokyo Kawaii Travel Collage Poster preview"></a>
<p><strong><a href="styles/tokyo-kawaii-travel-collage-poster-style">Tokyo Kawaii Travel Collage Poster</a></strong><br>
<em>Maximal Tokyo travel collages with manga bubbles and stickers.</em><br>
<a href="styles/tokyo-kawaii-travel-collage-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/tokyo-kawaii-travel-collage-poster-style.md">prompt</a> · <a href="styles/tokyo-kawaii-travel-collage-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="urban-transit-doodle-diary-style"></a>
<a href="styles/urban-transit-doodle-diary-style"><img src="assets/thumbs/urban-transit-doodle-diary-style-16x9.jpg" alt="Urban Transit Doodle Diary Style preview"></a>
<p><strong><a href="styles/urban-transit-doodle-diary-style">Urban Transit Doodle Diary Style</a></strong><br>
<em>Public-space photos remixed with bold foreground gestures and travel diary notes.</em><br>
<a href="styles/urban-transit-doodle-diary-style/style.json">style.json</a> · <a href="docs/copy-prompts/urban-transit-doodle-diary-style.md">prompt</a> · <a href="styles/urban-transit-doodle-diary-style/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="y2k-grunge-hiphop-cutout-poster-style"></a>
<a href="styles/y2k-grunge-hiphop-cutout-poster-style"><img src="assets/thumbs/y2k-grunge-hiphop-cutout-poster-style-16x9.jpg" alt="Y2K Grunge Hip-Hop Cutout Poster Style preview"></a>
<p><strong><a href="styles/y2k-grunge-hiphop-cutout-poster-style">Y2K Grunge Hip-Hop Cutout Poster Style</a></strong><br>
<em>Y2K hip-hop collage posters with acid type and photocopy grit.</em><br>
<a href="styles/y2k-grunge-hiphop-cutout-poster-style/style.json">style.json</a> · <a href="docs/copy-prompts/y2k-grunge-hiphop-cutout-poster-style.md">prompt</a> · <a href="styles/y2k-grunge-hiphop-cutout-poster-style/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
</table>
<!-- END GENERATED: all-styles -->

## Publishing Model

- One directory = one style
- New styles appear first in Featured Styles and the All Styles gallery, with full descriptions added to [docs/CATALOG.md](docs/CATALOG.md)
- Main branch contains only `style.json` plus two preview JPGs per style
- Full galleries are not included in this repository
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
