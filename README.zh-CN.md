<h1 align="center">AI Visual Prompt Cookbook</h1>

<p align="center">
  <img src="assets/hero-collage.jpg" alt="AI Visual Prompt Cookbook 风格展示">
</p>

<p align="center">
  <a href="README.md">English</a> |
  简体中文 |
  <a href="README.zh-TW.md">繁體中文</a> |
  <a href="README.ja.md">日本語</a> |
  <a href="README.ko.md">한국어</a> |
  <a href="README.id.md">Bahasa Indonesia</a>
</p>

<p align="center">
  <img alt="风格数量" src="https://img.shields.io/badge/styles-344-ff5a7a?style=flat-square">
  <img alt="预览图" src="https://img.shields.io/badge/previews-688-4cc9f0?style=flat-square">
  <img alt="格式" src="https://img.shields.io/badge/format-style.json-111111?style=flat-square">
  <img alt="语言" src="https://img.shields.io/badge/languages-6-f7b801?style=flat-square">
</p>

<p align="center">
  <strong>复制一个 JSON，得到一种风格。</strong> 把一个 <code>style.json</code> 放进 ChatGPT、Claude、Nano Banana Pro、即梦或其他 LLM 图像工作流，替换变量，保留完整视觉系统。
</p>

<p align="center">
  这是一个面向 AI 图像生成的可复用视觉提示词风格库：每个风格都被整理成可直接使用的 <code>style.json</code>，并配套横竖两张预览图，方便浏览、复制和二次生成。
</p>

<p align="center">
  由 <a href="https://x.com/VigoCreativeAI">@VigoCreativeAI</a> 策划整理，并在 OpenAI Codex 的协助下结构化。Star 这个仓库可以持续关注新的风格更新。
</p>

<p align="center">
  🖼️ <strong><a href="https://prompts.vigocreativeai.com/site/">在线画廊</a></strong> · 或浏览下方 <a href="#all-styles">All Styles 画廊</a> / <a href="docs/CATALOG.md">完整目录</a>。
</p>

<p align="center">
  💬 用这里的风格做了图？<a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/show-and-tell">来 Show and tell 晒一晒</a> · 想要还没有的风格？<a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/ideas">在这里许愿</a>
</p>

## 快速入口

| 分类 | 适合做什么 | 先看这些 |
| --- | --- | --- |
| 照片 + 涂鸦 | 社交随拍、生活方式场景、轻快贴纸覆盖层 | [Playful Mascot Doodle Snapshot](styles/playful-mascot-doodle-snapshot-style), [Subway Doodle Photo Hybrid](styles/subway-doodle-photo-hybrid-style) |
| Zine + 拼贴 | 时尚海报、音乐视觉、极繁编辑排版 | [K-pop Apocalypse Ransom Zine](styles/k-pop-apocalypse-ransom-zine-style), [Y2K Grunge Hip-hop Cutout Poster](styles/y2k-grunge-hiphop-cutout-poster-style) |
| 字体海报 | 大标题系统、高冲击广告图、视觉冲击 | [Impact Burst Halftone Comic Poster](styles/impact-burst-halftone-comic-poster-style), [Neon Kinetic Typographic Poster](styles/neon-kinetic-typographic-poster-style) |
| 旅行 + 城市 | 目的地海报、街头场景、城市视觉日记 | [Clean Triptych Travel Vlog Thumbnail](styles/clean-triptych-travel-vlog-thumbnail-style), [Tokyo Kawaii Travel Collage Poster](styles/tokyo-kawaii-travel-collage-poster-style) |
| 编辑 + 极简 | 更干净的构图、结构化版式、安静的艺术指导 | [Tri Color Hardcut Portrait Poster](styles/tri-color-hardcut-portrait-poster-style), [Soft Analog Future Editorial Poster](styles/soft-analog-future-editorial-poster-style) |

## 为什么做这个项目

大多数 AI 图像提示词都是一次性的文本块：难复用、难比较，也难稳定迭代。这个项目采用另一种方式：把每一种视觉风格拆解成结构化的 `style.json`，你可以把它放进 ChatGPT、Claude 或其他 LLM 图像生成流程里。换主题时，风格结构仍然保持稳定。

## 快速开始

1. 浏览 [精选风格](#精选风格)、[快速入口](#快速入口) 或 [All Styles](#all-styles)。
2. 打开某个风格目录，复制里面的 `style.json`。
3. 把完整 JSON 放进 ChatGPT Images 2、Nano Banana Pro 或其他端到端多模态图像模型。
4. 根据 `environment_variables` 里的变量说明填写你的变量值，或直接修改 `examples[*].values` 里的案例值。
5. 生成最终图像。

参见下面的 [Complete Example](#complete-example)，查看完整的输入到输出示例。

### Recommended Image Models

每个 `style.json` 都是为多模态图像模型写的：它们能读完一段很长的结构化提示词，再一步生成最终图像。目前效果最好的是这两个：

| 模型 | 在哪里用 | 为什么适合 style.json |
| --- | --- | --- |
| **GPT Image 2**<br>OpenAI ChatGPT Images 2.0，`gpt-image-2` | ChatGPT，或 OpenAI Images API | 出图前会先把整段 JSON 推理一遍，版式规则、配色锁定和文字位都能照做。文字渲染非常准，适合海报、封面这类大标题风格。 |
| **Nano Banana Pro**<br>Google Gemini 3 Pro Image | Gemini App、Google AI Studio、Vertex AI | 最高 4K 输出，多语言文字清晰。支持多张参考图，可以放入你自己的产品、角色或人像照片，风格仍由 JSON 锁定。 |

使用建议：

- 粘贴完整 JSON，不要只贴 `prompt_template`：`style_fidelity_anchors`、`do` / `avoid` 和 `negative_prompt` 才是让风格稳定的关键。
- 把 `ASPECT_RATIO` 设为 `16:9` 或 `9:16`（和预览图一致），再让模型生成图片。
- 结果跑偏时，先重新生成一次再改 JSON，两个模型每次出图都会有差异。

**用 Midjourney 或其他只接受文本的工具？** 它们读不了 JSON。请使用 [docs/copy-prompts](docs/copy-prompts/) 里每个风格现成的文本提示词，或[在线画廊](https://prompts.vigocreativeai.com/site/)里的 **Copy text prompt** 按钮。

## Complete Example

### 输入 → 输出演示

这个示例使用 [Mono Noir Type Portrait Poster Style](styles/mono-noir-type-portrait-poster-style/)。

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

## 复制提示词入口

想先快速试效果？可以打开自动生成的 [Copy Prompt Library](docs/copy-prompts/README.md)，每个风格都有一段可直接复制的简版提示词。完整可复用风格系统仍然保留在各自的 `style.json` 里。

## 精选风格

<!-- BEGIN GENERATED: featured (generated by scripts/generate-readme.py from data/catalog.json; do not edit by hand) -->
先看这 6 个风格。每个风格都保持轻量：一个 JSON 加两张预览图。完整 344 个风格见[在线画廊](https://prompts.vigocreativeai.com/site/)或英文 README 的 [All Styles](README.md#all-styles)。

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/tourney-cover"><img src="assets/thumbs/tourney-cover-16x9.jpg" alt="Tourney Cover preview"></a>
<h3>Tourney Cover</h3>
<p>Fake vintage sports-magazine covers for invented medieval extreme sports: a painterly-realistic adult athlete in polished plate armour painted with heraldic enamel racing livery, overlapping a huge navy blackletter masthead on off-white paper, with crimson blackletter cover lines, a 1500s issue date and a barcode block.</p>
<p><a href="styles/tourney-cover/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/tourney-cover.md">复制提示词</a> · <a href="styles/tourney-cover">目录</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/thread-bloom"><img src="assets/thumbs/thread-bloom-16x9.jpg" alt="Thread Bloom preview"></a>
<h3>Thread Bloom</h3>
<p>Arthouse film key art where a tight black-and-white photographic portrait is hand-embroidered with loose, scribbly thread flowers in vermilion, lemon, cobalt, sage and lavender, set on a flat cobalt field with a white paper border and a vermilion condensed-serif title.</p>
<p><a href="styles/thread-bloom/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/thread-bloom.md">复制提示词</a> · <a href="styles/thread-bloom">目录</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/loudmouth-gig-ink-h3"><img src="assets/thumbs/loudmouth-gig-ink-h3-16x9.jpg" alt="Loudmouth Gig Ink H3 preview"></a>
<h3>Loudmouth Gig Ink H3</h3>
<p>Hand-drawn underground gig posters: one giant shouting ink cartoon hero, flat hot pink, lemon yellow and cyan spot colours on cream paper, wobbly marker and brush lettering with the event info drawn into the picture.</p>
<p><a href="styles/loudmouth-gig-ink-h3/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/loudmouth-gig-ink-h3.md">复制提示词</a> · <a href="styles/loudmouth-gig-ink-h3">目录</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="styles/roughhouse-pop-h3"><img src="assets/thumbs/roughhouse-pop-h3-16x9.jpg" alt="Roughhouse Pop H3 preview"></a>
<h3>Roughhouse Pop H3</h3>
<p>A loud adult movement campaign fusing colour-band typography, monochrome photo cutouts, body-entangled flat doodles and serif lettering hijacked by neon scribbles.</p>
<p><a href="styles/roughhouse-pop-h3/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/roughhouse-pop-h3.md">复制提示词</a> · <a href="styles/roughhouse-pop-h3">目录</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/modular-current-print"><img src="assets/thumbs/modular-current-print-16x9.jpg" alt="Modular Current Print preview"></a>
<h3>Modular Current Print</h3>
<p>Bold two- or three-ink geometric exhibition posters: a densely packed, flowing motif zone occupies roughly half the poster; open ivory paper outside it supplies the silence.</p>
<p><a href="styles/modular-current-print/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/modular-current-print.md">复制提示词</a> · <a href="styles/modular-current-print">目录</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/scarlet-ink-operative-dossiers"><img src="assets/thumbs/scarlet-ink-operative-dossiers-16x9.jpg" alt="Scarlet Ink Operative Dossiers preview"></a>
<h3>Scarlet Ink Operative Dossiers</h3>
<p>Segmented scarlet character dossiers with compact cream-on-black archive tabs, Swiss rails, local acid-yellow ink evidence and cold cinematic graphite 3D heroes.</p>
<p><a href="styles/scarlet-ink-operative-dossiers/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/scarlet-ink-operative-dossiers.md">复制提示词</a> · <a href="styles/scarlet-ink-operative-dossiers">目录</a></p>
</td>
</tr>
</table>
<!-- END GENERATED: featured -->

## 文件结构

```text
styles/<style-slug>/
  style.json          # 机器可读的提示词风格模板
  preview-16x9.jpg    # 横屏预览图
  preview-9x16.jpg    # 竖屏预览图
```

## style.json v2.1 / v2.2

每个 `style.json` 都是自包含的：把完整文件复制给 LLM，然后根据 `environment_variables` 的变量说明填写新值，或直接改写某个 `examples[*].values` 案例。

- `prompt_template` 是带 `{VARIABLE}` 占位符的可复用风格提示词。
- `environment_variables` 声明模板里可使用的所有变量。
- 较新的风格带有 `"schema_version": "2.2"`，只声明模板真正用到的变量（如 `SUBJECT`、`MAIN_TEXT`、`DESIGN_DIRECTION`）；较早的 v2.1 风格使用固定的 10 个标准变量。
- `examples` 提供可直接改写的案例；每个案例只包含 `case_name` 和 `values`。
- `style_fidelity_anchors` 和 `source_content_to_avoid` 分别说明要保留的风格锚点，以及不能复制的源内容。
- `negative_prompt` 用来排除水印、Logo、直接复刻源图和偏离风格的输出。

仓库不会保存 `prompt_9x16`、`prompt_16x9` 或 `full_prompt` 这类渲染后的完整提示词。它们可以在生成时由 `prompt_template` 和变量值临时推导出来，这样 JSON 更轻，也不容易过期。

校验命令：

```bash
python3 scripts/validate-style-json.py .
```

## All Styles

<!-- BEGIN GENERATED: all-styles (generated by scripts/generate-readme.py from data/catalog.json; do not edit by hand) -->
下面是最新的 9 个风格。全部 344 个风格请看[在线画廊](https://prompts.vigocreativeai.com/site/)、英文 README 的 [All Styles](README.md#all-styles)，或带完整描述的 [docs/CATALOG.md](docs/CATALOG.md)。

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

## 发布规则

- 一个目录 = 一种风格
- 新风格会优先出现在精选风格和 All Styles 画廊中，完整描述同步添加到 [docs/CATALOG.md](docs/CATALOG.md)
- main 分支只放每个风格的 `style.json` 和两张预览 JPG
- 完整图库不放在这个仓库里
- 不发布原始参考图、水印、平台标识、二维码、账号信息、私有提示词，或未经授权的品牌素材

## Contributing

提交新风格时，请遵循 [CONTRIBUTING.md](CONTRIBUTING.md) 中的公开包结构、校验规则和 PR checklist。

## 许可证

代码、脚本和文档采用 [MIT 许可证](LICENSE)。`style.json` 的提示词内容采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 授权——欢迎注明出处 [@VigoCreativeAI](https://x.com/VigoCreativeAI) 后复用和改编。预览图仅作为视觉参考随仓库展示。
