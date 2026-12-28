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
  <img alt="风格数量" src="https://img.shields.io/badge/styles-359-ff5a7a?style=flat-square">
  <img alt="预览图" src="https://img.shields.io/badge/previews-718-4cc9f0?style=flat-square">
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
  🖼️ <strong><a href="https://prompts.vigocreativeai.com/site/zh/">中文画廊</a></strong> · <a href="https://prompts.vigocreativeai.com/site/">英文画廊（可搜索）</a> · 或浏览下方 <a href="#all-styles">All Styles 画廊</a> / <a href="docs/CATALOG.md">完整目录</a>。
</p>

<p align="center">
  🕹️ <strong><a href="https://visualos.vigocreativeai.com/">逛逛 Paper Arcade 纸上游戏厅</a></strong> · 每台机器就是一个风格，全部免费。
</p>

<p align="center">
  💬 用这里的风格做了图？<a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/show-and-tell">来 Show and tell 晒一晒</a> · 想要还没有的风格？<a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/ideas">在这里许愿</a>
</p>

**同一个 JSON，不同主题。** 下面四张图都来自同一个 [Giant Visitors](styles/giant-visitors) `style.json`，只替换了变量。

<table>
<tr>
<td width="25%"><img src="assets/samples/giant-visitors/01-16x9.webp" alt="Giant Visitors example: Stay In"></td>
<td width="25%"><img src="assets/samples/giant-visitors/02-16x9.webp" alt="Giant Visitors example: Go Slow"></td>
<td width="25%"><img src="assets/samples/giant-visitors/03-16x9.webp" alt="Giant Visitors example: Not Today"></td>
<td width="25%"><img src="assets/samples/giant-visitors/04-16x9.webp" alt="Giant Visitors example: Sleep In"></td>
</tr>
</table>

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
先看这 6 个风格。每个风格都保持轻量：一个 JSON 加两张预览图。完整 359 个风格见[在线画廊](https://prompts.vigocreativeai.com/site/)或英文 README 的 [All Styles](README.md#all-styles)。

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/giant-visitors"><img src="assets/thumbs/giant-visitors-16x9.jpg" alt="Giant Visitors preview"></a>
<h3>Giant Visitors</h3>
<p>Advertising-poster images in which one gigantic flat hand-drawn animal has settled into a real documentary winter street photograph. Real snow lies on its back, people walk around its paws, and huge fluorescent yellow capitals sit behind its ears.</p>
<p><a href="styles/giant-visitors/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/giant-visitors.md">复制提示词</a> · <a href="https://prompts.vigocreativeai.com/site/styles/giant-visitors/">网页</a> · <a href="styles/giant-visitors">目录</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/small-heat"><img src="assets/thumbs/small-heat-16x9.jpg" alt="Small Heat preview"></a>
<h3>Small Heat</h3>
<p>Photographs of hand-painted blue-and-white ceramic tile panels showing one small winter moment of a person getting warm. The whole scene is cobalt brushwork on white glaze, and the only warm colour, a small touch of orange glaze, goes to the warm thing.</p>
<p><a href="styles/small-heat/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/small-heat.md">复制提示词</a> · <a href="https://prompts.vigocreativeai.com/site/styles/small-heat/">网页</a> · <a href="styles/small-heat">目录</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/honest-samplers"><img src="assets/thumbs/honest-samplers-16x9.jpg" alt="Honest Samplers preview"></a>
<h3>Honest Samplers</h3>
<p>Photographs of hand-embroidered linen samplers in the manner of an old family motto sampler, except the motto is an honest modern excuse. One small stitched motif, a two-line motto in backstitch capitals, a border of tiny crosses, four thread colours.</p>
<p><a href="styles/honest-samplers/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/honest-samplers.md">复制提示词</a> · <a href="https://prompts.vigocreativeai.com/site/styles/honest-samplers/">网页</a> · <a href="styles/honest-samplers">目录</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="styles/winter-mornings"><img src="assets/thumbs/winter-mornings-16x9.jpg" alt="Winter Mornings preview"></a>
<h3>Winter Mornings</h3>
<p>Three-ink risograph posters about dark winter mornings: one small sleepy person in tomato red and the single thing that rules their morning drawn as one gigantic flat cobalt object, with a tiny two-line label giving the thing and the time.</p>
<p><a href="styles/winter-mornings/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/winter-mornings.md">复制提示词</a> · <a href="https://prompts.vigocreativeai.com/site/styles/winter-mornings/">网页</a> · <a href="styles/winter-mornings">目录</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/cold-hands"><img src="assets/thumbs/cold-hands-16x9.jpg" alt="Cold Hands preview"></a>
<h3>Cold Hands</h3>
<p>Editorial character posters about how people keep their hands warm in winter. The hands, forearms or sleeves are drawn enormous and the person stays small, in hot pink, cobalt and emerald on off-white paper, with one small black caption.</p>
<p><a href="styles/cold-hands/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/cold-hands.md">复制提示词</a> · <a href="https://prompts.vigocreativeai.com/site/styles/cold-hands/">网页</a> · <a href="styles/cold-hands">目录</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/hot-cold-figure-ground"><img src="assets/thumbs/hot-cold-figure-ground-16x9.jpg" alt="Hot Cold Figure-Ground preview"></a>
<h3>Hot Cold Figure-Ground</h3>
<p>One warm everyday object drawn as a flat orange-red silhouette; the pale background left inside or between its parts reads as a second, cold object. Two colours, one contradiction, nothing else.</p>
<p><a href="styles/hot-cold-figure-ground/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/hot-cold-figure-ground.md">复制提示词</a> · <a href="https://prompts.vigocreativeai.com/site/styles/hot-cold-figure-ground/">网页</a> · <a href="styles/hot-cold-figure-ground">目录</a></p>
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
下面是最新的 9 个风格。全部 359 个风格请看[在线画廊](https://prompts.vigocreativeai.com/site/)、英文 README 的 [All Styles](README.md#all-styles)，或带完整描述的 [docs/CATALOG.md](docs/CATALOG.md)。

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a id="giant-visitors"></a>
<a href="styles/giant-visitors"><img src="assets/thumbs/giant-visitors-16x9.jpg" alt="Giant Visitors preview"></a>
<p><strong><a href="styles/giant-visitors">Giant Visitors</a></strong><br>
<em>广告海报：一只巨大的扁平手绘动物住进真实的冬日街拍里，背上落着真雪，耳后是巨大的荧光黄大写字。</em><br>
<a href="styles/giant-visitors/style.json">style.json</a> · <a href="docs/copy-prompts/giant-visitors.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/giant-visitors/">网页</a></p>
</td>
<td width="33%" valign="top">
<a id="small-heat"></a>
<a href="styles/small-heat"><img src="assets/thumbs/small-heat-16x9.jpg" alt="Small Heat preview"></a>
<p><strong><a href="styles/small-heat">Small Heat</a></strong><br>
<em>手绘青花瓷砖画的实拍照片，描绘冬天取暖的小瞬间，只有让人暖起来的那件东西点一抹橙釉。</em><br>
<a href="styles/small-heat/style.json">style.json</a> · <a href="docs/copy-prompts/small-heat.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/small-heat/">网页</a></p>
</td>
<td width="33%" valign="top">
<a id="honest-samplers"></a>
<a href="styles/honest-samplers"><img src="assets/thumbs/honest-samplers-16x9.jpg" alt="Honest Samplers preview"></a>
<p><strong><a href="styles/honest-samplers">Honest Samplers</a></strong><br>
<em>手工刺绣亚麻格言布的实拍照片，把一句诚实的现代借口绣成家训：一个小图案、回针大写字、十字绣边框、四种线色。</em><br>
<a href="styles/honest-samplers/style.json">style.json</a> · <a href="docs/copy-prompts/honest-samplers.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/honest-samplers/">网页</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="winter-mornings"></a>
<a href="styles/winter-mornings"><img src="assets/thumbs/winter-mornings-16x9.jpg" alt="Winter Mornings preview"></a>
<p><strong><a href="styles/winter-mornings">Winter Mornings</a></strong><br>
<em>冬日黑暗早晨的三色孔版印刷海报，番茄红的小小困倦人物旁是一个巨大扁平的钴蓝物件，配两行小标签。</em><br>
<a href="styles/winter-mornings/style.json">style.json</a> · <a href="docs/copy-prompts/winter-mornings.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/winter-mornings/">网页</a></p>
</td>
<td width="33%" valign="top">
<a id="cold-hands"></a>
<a href="styles/cold-hands"><img src="assets/thumbs/cold-hands-16x9.jpg" alt="Cold Hands preview"></a>
<p><strong><a href="styles/cold-hands">Cold Hands</a></strong><br>
<em>冬天暖手主题的色块角色海报，手、前臂或袖子画得巨大而人很小，亮粉、钴蓝、翠绿配一行小黑字。</em><br>
<a href="styles/cold-hands/style.json">style.json</a> · <a href="docs/copy-prompts/cold-hands.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/cold-hands/">网页</a></p>
</td>
<td width="33%" valign="top">
<a id="hot-cold-figure-ground"></a>
<a href="styles/hot-cold-figure-ground"><img src="assets/thumbs/hot-cold-figure-ground-16x9.jpg" alt="Hot Cold Figure-Ground preview"></a>
<p><strong><a href="styles/hot-cold-figure-ground">Hot Cold Figure-Ground</a></strong><br>
<em>双色图底反转海报，一件温暖的日常物品画成扁平橙红剪影，剩下的浅色空白读出另一件冰冷的东西。</em><br>
<a href="styles/hot-cold-figure-ground/style.json">style.json</a> · <a href="docs/copy-prompts/hot-cold-figure-ground.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/hot-cold-figure-ground/">网页</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="small-avoidances"></a>
<a href="styles/small-avoidances"><img src="assets/thumbs/small-avoidances-16x9.jpg" alt="I'll Reply Later preview"></a>
<p><strong><a href="styles/small-avoidances">I'll Reply Later</a></strong><br>
<em>关于小小逃避的幽默三色孔版印刷海报，面无表情的小人忙着别的事，被逃避的东西化作一个巨大的钴蓝形状压在头顶。</em><br>
<a href="styles/small-avoidances/style.json">style.json</a> · <a href="docs/copy-prompts/small-avoidances.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/small-avoidances/">网页</a></p>
</td>
<td width="33%" valign="top">
<a id="pocket-worlds"></a>
<a href="styles/pocket-worlds"><img src="assets/thumbs/pocket-worlds-16x9.jpg" alt="Pocket Worlds preview"></a>
<p><strong><a href="styles/pocket-worlds">Pocket Worlds</a></strong><br>
<em>机智的三色孔版印刷海报，冰箱、包、抽屉或口袋用平涂青绿画得巨大，打开后是一整片彩色微缩风景和一个歇着的小人。</em><br>
<a href="styles/pocket-worlds/style.json">style.json</a> · <a href="docs/copy-prompts/pocket-worlds.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/pocket-worlds/">网页</a></p>
</td>
<td width="33%" valign="top">
<a id="december-moods"></a>
<a href="styles/december-moods"><img src="assets/thumbs/december-moods-16x9.jpg" alt="December Moods preview"></a>
<p><strong><a href="styles/december-moods">December Moods</a></strong><br>
<em>十二月情绪主题的几何色块角色海报，把对应情绪的感官器官画得最大，亮粉、钴蓝、翠绿配一行小黑字。</em><br>
<a href="styles/december-moods/style.json">style.json</a> · <a href="docs/copy-prompts/december-moods.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/december-moods/">网页</a></p>
</td>
</tr>
</table>
<!-- END GENERATED: all-styles -->

## 发布规则

- 一个目录 = 一种风格
- 新风格会优先出现在精选风格和 All Styles 画廊中，完整描述同步添加到 [docs/CATALOG.md](docs/CATALOG.md)
- 每个 `styles/<slug>/` 文件夹只放 `style.json` 和两张预览 JPG
- 画廊缩略图和示例图放在 `assets/`，在线画廊放在 `site/`
- 完整历史体积较大，只想快速下载可以用 `git clone --depth 1 https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook.git`
- 不发布原始参考图、水印、平台标识、二维码、账号信息、私有提示词，或未经授权的品牌素材

## Contributing

提交新风格时，请遵循 [CONTRIBUTING.md](CONTRIBUTING.md) 中的公开包结构、校验规则和 PR checklist。

## 许可证

代码、脚本和文档采用 [MIT 许可证](LICENSE)。`style.json` 的提示词内容采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 授权——欢迎注明出处 [@VigoCreativeAI](https://x.com/VigoCreativeAI) 后复用和改编。预览图仅作为视觉参考随仓库展示。
