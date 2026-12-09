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
  <img alt="风格数量" src="https://img.shields.io/badge/styles-351-ff5a7a?style=flat-square">
  <img alt="预览图" src="https://img.shields.io/badge/previews-702-4cc9f0?style=flat-square">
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
先看这 6 个风格。每个风格都保持轻量：一个 JSON 加两张预览图。完整 351 个风格见[在线画廊](https://prompts.vigocreativeai.com/site/)或英文 README 的 [All Styles](README.md#all-styles)。

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/december-moods"><img src="assets/thumbs/december-moods-16x9.jpg" alt="December Moods preview"></a>
<h3>December Moods</h3>
<p>Chromatic Gesture Characters posters about December moods: a figure built from a few big colour shapes on off-white paper, where the sense organ that belongs to the mood is drawn largest (an eavesdropping ear, a nose that smells pie, a yawning mouth, feet sticking out of a short blanket). Instantly readable and friendly, never grotesque. Hot pink to coral skin, cobalt and emerald clothing, and one small black caption.</p>
<p><a href="styles/december-moods/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/december-moods.md">复制提示词</a> · <a href="styles/december-moods">目录</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/december-oversized"><img src="assets/thumbs/december-oversized-16x9.jpg" alt="December Oversized preview"></a>
<h3>December Oversized</h3>
<p>Chromatic Gesture Characters posters about small December moments: a figure built from a few big colour shapes on off-white paper, where the hand or body part doing the job is drawn gigantic and the object it deals with is tiny. Hot pink to coral skin, cobalt and emerald clothing, and one small black caption.</p>
<p><a href="styles/december-oversized/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/december-oversized.md">复制提示词</a> · <a href="styles/december-oversized">目录</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/small-comforts"><img src="assets/thumbs/small-comforts-16x9.jpg" alt="Small Comforts preview"></a>
<h3>Small Comforts</h3>
<p>Warm, cute everyday-life risograph posters about winter comforts: one ordinary person at normal size does a small cosy thing while exactly one winter object is absurdly oversized (a scarf, a quilt, a mandarin, a sock). Three inks on cream paper (warm orange, olive green, near-black details), brown only where orange overprints olive, and one tiny two-line black label.</p>
<p><a href="styles/small-comforts/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/small-comforts.md">复制提示词</a> · <a href="styles/small-comforts">目录</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="styles/said-vs-did"><img src="assets/thumbs/said-vs-did-16x9.jpg" alt="Said vs. Did preview"></a>
<h3>Said vs. Did</h3>
<p>Warm, funny everyday-life risograph posters about year-end claims: one small deadpan person poses with the proof of what they say they did this year, while their gigantic cobalt blue shadow shows what they actually did. Three inks on cream paper, and one tiny label that is the claim, plus the year.</p>
<p><a href="styles/said-vs-did/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/said-vs-did.md">复制提示词</a> · <a href="styles/said-vs-did">目录</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/december-oversized-2"><img src="assets/thumbs/december-oversized-2-16x9.jpg" alt="December Oversized 2 preview"></a>
<h3>December Oversized 2</h3>
<p>Chromatic Gesture Characters posters about small December moments: a figure built from a few big colour shapes on off-white paper, where the one body part doing the job is drawn gigantic and the object it deals with is tiny. Hot pink to coral skin, cobalt and emerald clothing, and one small black caption.</p>
<p><a href="styles/december-oversized-2/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/december-oversized-2.md">复制提示词</a> · <a href="styles/december-oversized-2">目录</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/on-my-way"><img src="assets/thumbs/on-my-way-16x9.jpg" alt="On My Way preview"></a>
<h3>On My Way</h3>
<p>Warm, funny everyday-life risograph posters about the small lies we text: one small deadpan person, fully dressed, calmly types on a phone while their gigantic cobalt blue shadow shows where they really still are (asleep, in the shower, half dressed, on the sofa). Three inks on cream paper, and one tiny label that is the message they just sent, plus the time.</p>
<p><a href="styles/on-my-way/style.json"><strong>打开 style.json</strong></a> · <a href="docs/copy-prompts/on-my-way.md">复制提示词</a> · <a href="styles/on-my-way">目录</a></p>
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
下面是最新的 9 个风格。全部 351 个风格请看[在线画廊](https://prompts.vigocreativeai.com/site/)、英文 README 的 [All Styles](README.md#all-styles)，或带完整描述的 [docs/CATALOG.md](docs/CATALOG.md)。

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a id="december-moods"></a>
<a href="styles/december-moods"><img src="assets/thumbs/december-moods-16x9.jpg" alt="December Moods preview"></a>
<p><strong><a href="styles/december-moods">December Moods</a></strong><br>
<em>十二月情绪主题的几何色块角色海报，把对应情绪的感官器官画得最大，亮粉、钴蓝、翠绿配一行小黑字。</em><br>
<a href="styles/december-moods/style.json">style.json</a> · <a href="docs/copy-prompts/december-moods.md">prompt</a> · <a href="styles/december-moods/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="december-oversized"></a>
<a href="styles/december-oversized"><img src="assets/thumbs/december-oversized-16x9.jpg" alt="December Oversized preview"></a>
<p><strong><a href="styles/december-oversized">December Oversized</a></strong><br>
<em>十二月小瞬间的色块角色海报，一只巨大的手或身体部位对付一个极小的物件，亮粉、钴蓝、翠绿印在米白纸上。</em><br>
<a href="styles/december-oversized/style.json">style.json</a> · <a href="docs/copy-prompts/december-oversized.md">prompt</a> · <a href="styles/december-oversized/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="small-comforts"></a>
<a href="styles/small-comforts"><img src="assets/thumbs/small-comforts-16x9.jpg" alt="Small Comforts preview"></a>
<p><strong><a href="styles/small-comforts">Small Comforts</a></strong><br>
<em>冬日小确幸的三色孔版印刷海报，普通人身边只有一件被放大到离谱的围巾、被子、橘子或袜子，暖橙与橄榄绿印在奶油色纸上。</em><br>
<a href="styles/small-comforts/style.json">style.json</a> · <a href="docs/copy-prompts/small-comforts.md">prompt</a> · <a href="styles/small-comforts/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="said-vs-did"></a>
<a href="styles/said-vs-did"><img src="assets/thumbs/said-vs-did-16x9.jpg" alt="Said vs. Did preview"></a>
<p><strong><a href="styles/said-vs-did">Said vs. Did</a></strong><br>
<em>年终总结主题的三色孔版印刷海报，面无表情的小人摆出“证据”，巨大的钴蓝影子却照出今年真正干了什么。</em><br>
<a href="styles/said-vs-did/style.json">style.json</a> · <a href="docs/copy-prompts/said-vs-did.md">prompt</a> · <a href="styles/said-vs-did/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="december-oversized-2"></a>
<a href="styles/december-oversized-2"><img src="assets/thumbs/december-oversized-2-16x9.jpg" alt="December Oversized 2 preview"></a>
<p><strong><a href="styles/december-oversized-2">December Oversized 2</a></strong><br>
<em>十二月色块角色海报第二组，一个巨大的身体部位对付极小的物件，从最后一刻买礼物到解灯串，配一行小黑字。</em><br>
<a href="styles/december-oversized-2/style.json">style.json</a> · <a href="docs/copy-prompts/december-oversized-2.md">prompt</a> · <a href="styles/december-oversized-2/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="on-my-way"></a>
<a href="styles/on-my-way"><img src="assets/thumbs/on-my-way-16x9.jpg" alt="On My Way preview"></a>
<p><strong><a href="styles/on-my-way">On My Way</a></strong><br>
<em>关于消息里小谎话的三色孔版印刷海报，穿戴整齐的小人淡定打字，巨大的钴蓝影子却露出他其实还在哪里。</em><br>
<a href="styles/on-my-way/style.json">style.json</a> · <a href="docs/copy-prompts/on-my-way.md">prompt</a> · <a href="styles/on-my-way/preview-9x16.jpg">9:16</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="honest-shadows"></a>
<a href="styles/honest-shadows"><img src="assets/thumbs/honest-shadows-16x9.jpg" alt="Honest Shadows preview"></a>
<p><strong><a href="styles/honest-shadows">Honest Shadows</a></strong><br>
<em>温暖幽默的三色孔版印刷海报，面无表情的小人规规矩矩，巨大的钴蓝影子却在做他真正想做的事，配一个陈述无聊现实的小标签。</em><br>
<a href="styles/honest-shadows/style.json">style.json</a> · <a href="docs/copy-prompts/honest-shadows.md">prompt</a> · <a href="styles/honest-shadows/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="tourney-cover"></a>
<a href="styles/tourney-cover"><img src="assets/thumbs/tourney-cover-16x9.jpg" alt="Tourney Cover preview"></a>
<p><strong><a href="styles/tourney-cover">Tourney Cover</a></strong><br>
<em>虚构中世纪极限运动的仿复古体育杂志封面，披甲运动员身着纹章赛车涂装，上压巨大藏青哥特体刊头和绯红封面标题。</em><br>
<a href="styles/tourney-cover/style.json">style.json</a> · <a href="docs/copy-prompts/tourney-cover.md">prompt</a> · <a href="styles/tourney-cover/preview-9x16.jpg">9:16</a></p>
</td>
<td width="33%" valign="top">
<a id="thread-bloom"></a>
<a href="styles/thread-bloom"><img src="assets/thumbs/thread-bloom-16x9.jpg" alt="Thread Bloom preview"></a>
<p><strong><a href="styles/thread-bloom">Thread Bloom</a></strong><br>
<em>艺术院线电影主视觉，黑白人像照片上手绣潦草的彩线花朵，衬纯钴蓝底，配朱红窄体衬线片名。</em><br>
<a href="styles/thread-bloom/style.json">style.json</a> · <a href="docs/copy-prompts/thread-bloom.md">prompt</a> · <a href="styles/thread-bloom/preview-9x16.jpg">9:16</a></p>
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
