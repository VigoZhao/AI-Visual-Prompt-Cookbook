<h1 align="center">AI Visual Prompt Cookbook</h1>

<p align="center">
  <img src="assets/hero-collage.jpg" alt="AI Visual Prompt Cookbook 風格展示">
</p>

<p align="center">
  <a href="README.md">English</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  繁體中文 |
  <a href="README.ja.md">日本語</a> |
  <a href="README.ko.md">한국어</a> |
  <a href="README.id.md">Bahasa Indonesia</a>
</p>

<p align="center">
  <img alt="風格數量" src="https://img.shields.io/badge/styles-359-ff5a7a?style=flat-square">
  <img alt="預覽圖" src="https://img.shields.io/badge/previews-718-4cc9f0?style=flat-square">
  <img alt="格式" src="https://img.shields.io/badge/format-style.json-111111?style=flat-square">
  <img alt="語言" src="https://img.shields.io/badge/languages-6-f7b801?style=flat-square">
</p>

<p align="center">
  <strong>複製一個 JSON，得到一種風格。</strong> 把一個 <code>style.json</code> 放進 ChatGPT、Claude、Nano Banana Pro、即夢或其他 LLM 圖像工作流，替換變數，保留完整視覺系統。
</p>

<p align="center">
  這是一個面向 AI 圖像生成的可重用視覺提示詞風格庫：每個風格都整理成可直接使用的 <code>style.json</code>，並配套橫向與直向預覽圖，方便瀏覽、複製和二次生成。
</p>

<p align="center">
  由 <a href="https://x.com/VigoCreativeAI">@VigoCreativeAI</a> 策劃整理，並在 OpenAI Codex 協助下結構化。Star 這個倉庫即可追蹤新的風格更新。
</p>

<p align="center">
  🖼️ <strong><a href="https://prompts.vigocreativeai.com/site/">線上畫廊</a></strong> · 或瀏覽下方 <a href="#all-styles">All Styles 畫廊</a> / <a href="docs/CATALOG.md">完整目錄</a>。
</p>

<p align="center">
  🕹️ <strong><a href="https://visualos.vigocreativeai.com/">逛逛 Paper Arcade 紙上遊戲廳</a></strong> · 每台機器就是一個風格，全部免費。
</p>

<p align="center">
  💬 用這裡的風格做了圖？<a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/show-and-tell">來 Show and tell 曬一曬</a> · 想要還沒有的風格？<a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/ideas">在這裡許願</a>
</p>

**同一個 JSON，不同主題。** 下面四張圖都來自同一個 [Giant Visitors](styles/giant-visitors) `style.json`，只替換了變數。

<table>
<tr>
<td width="25%"><img src="assets/samples/giant-visitors/01-16x9.webp" alt="Giant Visitors example: Stay In"></td>
<td width="25%"><img src="assets/samples/giant-visitors/02-16x9.webp" alt="Giant Visitors example: Go Slow"></td>
<td width="25%"><img src="assets/samples/giant-visitors/03-16x9.webp" alt="Giant Visitors example: Not Today"></td>
<td width="25%"><img src="assets/samples/giant-visitors/04-16x9.webp" alt="Giant Visitors example: Sleep In"></td>
</tr>
</table>

## 快速入口

| 分類 | 適合做什麼 | 先看這些 |
| --- | --- | --- |
| 照片 + 塗鴉 | 社交隨拍、生活方式場景、輕快貼紙覆蓋層 | [Playful Mascot Doodle Snapshot](styles/playful-mascot-doodle-snapshot-style), [Subway Doodle Photo Hybrid](styles/subway-doodle-photo-hybrid-style) |
| Zine + 拼貼 | 時尚海報、音樂視覺、極繁編輯版式 | [K-pop Apocalypse Ransom Zine](styles/k-pop-apocalypse-ransom-zine-style), [Y2K Grunge Hip-hop Cutout Poster](styles/y2k-grunge-hiphop-cutout-poster-style) |
| 字體海報 | 大標題系統、高衝擊廣告圖、強烈視覺識別 | [Impact Burst Halftone Comic Poster](styles/impact-burst-halftone-comic-poster-style), [Neon Kinetic Typographic Poster](styles/neon-kinetic-typographic-poster-style) |
| 旅行 + 城市 | 目的地海報、街頭場景、城市視覺日記 | [Clean Triptych Travel Vlog Thumbnail](styles/clean-triptych-travel-vlog-thumbnail-style), [Tokyo Kawaii Travel Collage Poster](styles/tokyo-kawaii-travel-collage-poster-style) |
| 編輯 + 極簡 | 更乾淨的構圖、結構化版面、安靜的藝術指導 | [Tri Color Hardcut Portrait Poster](styles/tri-color-hardcut-portrait-poster-style), [Soft Analog Future Editorial Poster](styles/soft-analog-future-editorial-poster-style) |

## 為什麼做這個項目

多數 AI 圖像提示詞都是一次性的文字塊：難以重用、難以比較，也難以穩定迭代。這個項目採用另一種方式：把每一種視覺風格拆解成結構化的 `style.json`，你可以把它放進 ChatGPT、Claude 或其他 LLM 圖像生成流程中。換主題時，風格結構仍然保持穩定。

## 快速開始

1. 瀏覽 [精選風格](#精選風格)、[快速入口](#快速入口) 或 [All Styles](#all-styles)。
2. 打開某個風格目錄，複製裡面的 `style.json`。
3. 把完整 JSON 放進 ChatGPT Images 2、Nano Banana Pro 或其他端到端多模態圖像模型。
4. 根據 `environment_variables` 裡的變數說明填寫你的變數值，或直接修改 `examples[*].values` 裡的案例值。
5. 生成最終圖像。

參見下面的 [Complete Example](#complete-example)，查看完整的輸入到輸出示例。

### Recommended Image Models

每個 `style.json` 都是為多模態圖像模型寫的：它們能讀完一段很長的結構化提示詞，再一步生成最終圖像。目前效果最好的是這兩個：

| 模型 | 在哪裡用 | 為什麼適合 style.json |
| --- | --- | --- |
| **GPT Image 2**<br>OpenAI ChatGPT Images 2.0，`gpt-image-2` | ChatGPT，或 OpenAI Images API | 出圖前會先把整段 JSON 推理一遍，版式規則、配色鎖定和文字位都能照做。文字渲染非常準，適合海報、封面這類大標題風格。 |
| **Nano Banana Pro**<br>Google Gemini 3 Pro Image | Gemini App、Google AI Studio、Vertex AI | 最高 4K 輸出，多語言文字清晰。支援多張參考圖，可以放入你自己的產品、角色或人像照片，風格仍由 JSON 鎖定。 |

使用建議：

- 貼上完整 JSON，不要只貼 `prompt_template`：`style_fidelity_anchors`、`do` / `avoid` 和 `negative_prompt` 才是讓風格穩定的關鍵。
- 把 `ASPECT_RATIO` 設為 `16:9` 或 `9:16`（和預覽圖一致），再讓模型生成圖片。
- 結果跑偏時，先重新生成一次再改 JSON，兩個模型每次出圖都會有差異。

**用 Midjourney 或其他只接受文字的工具？** 它們讀不了 JSON。請使用 [docs/copy-prompts](docs/copy-prompts/) 裡每個風格現成的文字提示詞，或[線上畫廊](https://prompts.vigocreativeai.com/site/)裡的 **Copy text prompt** 按鈕。

## Complete Example

### 輸入 → 輸出演示

這個示例使用 [Mono Noir Type Portrait Poster Style](styles/mono-noir-type-portrait-poster-style/)。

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

## 複製提示詞入口

想先快速試效果？可以打開自動生成的 [Copy Prompt Library](docs/copy-prompts/README.md)，每個風格都有一段可直接複製的簡版提示詞。完整可重用風格系統仍然保留在各自的 `style.json` 裡。

## 精選風格

<!-- BEGIN GENERATED: featured (generated by scripts/generate-readme.py from data/catalog.json; do not edit by hand) -->
先看這 6 個風格。每個風格都保持輕量：一個 JSON 加兩張預覽圖。完整 359 個風格見[線上畫廊](https://prompts.vigocreativeai.com/site/)或英文 README 的 [All Styles](README.md#all-styles)。

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/giant-visitors"><img src="assets/thumbs/giant-visitors-16x9.jpg" alt="Giant Visitors preview"></a>
<h3>Giant Visitors</h3>
<p>Advertising-poster images in which one gigantic flat hand-drawn animal has settled into a real documentary winter street photograph. Real snow lies on its back, people walk around its paws, and huge fluorescent yellow capitals sit behind its ears.</p>
<p><a href="styles/giant-visitors/style.json"><strong>打開 style.json</strong></a> · <a href="docs/copy-prompts/giant-visitors.md">複製提示詞</a> · <a href="https://prompts.vigocreativeai.com/site/styles/giant-visitors/">網頁</a> · <a href="styles/giant-visitors">目錄</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/small-heat"><img src="assets/thumbs/small-heat-16x9.jpg" alt="Small Heat preview"></a>
<h3>Small Heat</h3>
<p>Photographs of hand-painted blue-and-white ceramic tile panels showing one small winter moment of a person getting warm. The whole scene is cobalt brushwork on white glaze, and the only warm colour, a small touch of orange glaze, goes to the warm thing.</p>
<p><a href="styles/small-heat/style.json"><strong>打開 style.json</strong></a> · <a href="docs/copy-prompts/small-heat.md">複製提示詞</a> · <a href="https://prompts.vigocreativeai.com/site/styles/small-heat/">網頁</a> · <a href="styles/small-heat">目錄</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/honest-samplers"><img src="assets/thumbs/honest-samplers-16x9.jpg" alt="Honest Samplers preview"></a>
<h3>Honest Samplers</h3>
<p>Photographs of hand-embroidered linen samplers in the manner of an old family motto sampler, except the motto is an honest modern excuse. One small stitched motif, a two-line motto in backstitch capitals, a border of tiny crosses, four thread colours.</p>
<p><a href="styles/honest-samplers/style.json"><strong>打開 style.json</strong></a> · <a href="docs/copy-prompts/honest-samplers.md">複製提示詞</a> · <a href="https://prompts.vigocreativeai.com/site/styles/honest-samplers/">網頁</a> · <a href="styles/honest-samplers">目錄</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="styles/winter-mornings"><img src="assets/thumbs/winter-mornings-16x9.jpg" alt="Winter Mornings preview"></a>
<h3>Winter Mornings</h3>
<p>Three-ink risograph posters about dark winter mornings: one small sleepy person in tomato red and the single thing that rules their morning drawn as one gigantic flat cobalt object, with a tiny two-line label giving the thing and the time.</p>
<p><a href="styles/winter-mornings/style.json"><strong>打開 style.json</strong></a> · <a href="docs/copy-prompts/winter-mornings.md">複製提示詞</a> · <a href="https://prompts.vigocreativeai.com/site/styles/winter-mornings/">網頁</a> · <a href="styles/winter-mornings">目錄</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/cold-hands"><img src="assets/thumbs/cold-hands-16x9.jpg" alt="Cold Hands preview"></a>
<h3>Cold Hands</h3>
<p>Editorial character posters about how people keep their hands warm in winter. The hands, forearms or sleeves are drawn enormous and the person stays small, in hot pink, cobalt and emerald on off-white paper, with one small black caption.</p>
<p><a href="styles/cold-hands/style.json"><strong>打開 style.json</strong></a> · <a href="docs/copy-prompts/cold-hands.md">複製提示詞</a> · <a href="https://prompts.vigocreativeai.com/site/styles/cold-hands/">網頁</a> · <a href="styles/cold-hands">目錄</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/hot-cold-figure-ground"><img src="assets/thumbs/hot-cold-figure-ground-16x9.jpg" alt="Hot Cold Figure-Ground preview"></a>
<h3>Hot Cold Figure-Ground</h3>
<p>One warm everyday object drawn as a flat orange-red silhouette; the pale background left inside or between its parts reads as a second, cold object. Two colours, one contradiction, nothing else.</p>
<p><a href="styles/hot-cold-figure-ground/style.json"><strong>打開 style.json</strong></a> · <a href="docs/copy-prompts/hot-cold-figure-ground.md">複製提示詞</a> · <a href="https://prompts.vigocreativeai.com/site/styles/hot-cold-figure-ground/">網頁</a> · <a href="styles/hot-cold-figure-ground">目錄</a></p>
</td>
</tr>
</table>
<!-- END GENERATED: featured -->

## 文件結構

```text
styles/<style-slug>/
  style.json          # 機器可讀的提示詞風格模板
  preview-16x9.jpg    # 橫向預覽圖
  preview-9x16.jpg    # 直向預覽圖
```

## style.json v2.1 / v2.2

每個 `style.json` 都是自包含的：把完整文件複製給 LLM，然後根據 `environment_variables` 的變數說明填寫新值，或直接改寫某個 `examples[*].values` 案例。

- `prompt_template` 是帶 `{VARIABLE}` 佔位符的可重用風格提示詞。
- `environment_variables` 聲明模板裡可使用的所有變數。
- 較新的風格帶有 `"schema_version": "2.2"`，只宣告模板真正用到的變數（如 `SUBJECT`、`MAIN_TEXT`、`DESIGN_DIRECTION`）；較早的 v2.1 風格使用固定的 10 個標準變數。
- `examples` 提供可直接改寫的案例；每個案例只包含 `case_name` 和 `values`。
- `style_fidelity_anchors` 和 `source_content_to_avoid` 分別說明要保留的風格錨點，以及不能複製的源內容。
- `negative_prompt` 用來排除水印、Logo、直接複刻源圖和偏離風格的輸出。

倉庫不會保存 `prompt_9x16`、`prompt_16x9` 或 `full_prompt` 這類渲染後的完整提示詞。它們可以在生成時由 `prompt_template` 和變數值臨時推導出來，讓 JSON 更輕，也不容易過期。

校驗命令：

```bash
python3 scripts/validate-style-json.py .
```

## All Styles

<!-- BEGIN GENERATED: all-styles (generated by scripts/generate-readme.py from data/catalog.json; do not edit by hand) -->
下面是最新的 9 個風格。全部 359 個風格請看[線上畫廊](https://prompts.vigocreativeai.com/site/)、英文 README 的 [All Styles](README.md#all-styles)，或帶完整描述的 [docs/CATALOG.md](docs/CATALOG.md)。

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a id="giant-visitors"></a>
<a href="styles/giant-visitors"><img src="assets/thumbs/giant-visitors-16x9.jpg" alt="Giant Visitors preview"></a>
<p><strong><a href="styles/giant-visitors">Giant Visitors</a></strong><br>
<em>Advertising posters where one gigantic flat hand-drawn animal settles into a real documentary winter street photo, snow on its back, huge fluorescent yellow capitals behind.</em><br>
<a href="styles/giant-visitors/style.json">style.json</a> · <a href="docs/copy-prompts/giant-visitors.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/giant-visitors/">網頁</a></p>
</td>
<td width="33%" valign="top">
<a id="small-heat"></a>
<a href="styles/small-heat"><img src="assets/thumbs/small-heat-16x9.jpg" alt="Small Heat preview"></a>
<p><strong><a href="styles/small-heat">Small Heat</a></strong><br>
<em>Photographs of hand-painted blue-and-white ceramic tile panels showing small winter moments of getting warm, with one touch of orange glaze on the warm thing.</em><br>
<a href="styles/small-heat/style.json">style.json</a> · <a href="docs/copy-prompts/small-heat.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/small-heat/">網頁</a></p>
</td>
<td width="33%" valign="top">
<a id="honest-samplers"></a>
<a href="styles/honest-samplers"><img src="assets/thumbs/honest-samplers-16x9.jpg" alt="Honest Samplers preview"></a>
<p><strong><a href="styles/honest-samplers">Honest Samplers</a></strong><br>
<em>Photographs of hand-embroidered linen samplers stitching an honest modern excuse as the family motto: one small motif, backstitch capitals, a cross-stitch border, four thread colours.</em><br>
<a href="styles/honest-samplers/style.json">style.json</a> · <a href="docs/copy-prompts/honest-samplers.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/honest-samplers/">網頁</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="winter-mornings"></a>
<a href="styles/winter-mornings"><img src="assets/thumbs/winter-mornings-16x9.jpg" alt="Winter Mornings preview"></a>
<p><strong><a href="styles/winter-mornings">Winter Mornings</a></strong><br>
<em>Three-ink risograph posters of dark winter mornings: a small sleepy person in tomato red beside one gigantic flat cobalt object, with a tiny two-line label.</em><br>
<a href="styles/winter-mornings/style.json">style.json</a> · <a href="docs/copy-prompts/winter-mornings.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/winter-mornings/">網頁</a></p>
</td>
<td width="33%" valign="top">
<a id="cold-hands"></a>
<a href="styles/cold-hands"><img src="assets/thumbs/cold-hands-16x9.jpg" alt="Cold Hands preview"></a>
<p><strong><a href="styles/cold-hands">Cold Hands</a></strong><br>
<em>Colour-block character posters of keeping hands warm in winter: enormous hands, forearms or sleeves and a small person, in hot pink, cobalt and emerald with one small caption.</em><br>
<a href="styles/cold-hands/style.json">style.json</a> · <a href="docs/copy-prompts/cold-hands.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/cold-hands/">網頁</a></p>
</td>
<td width="33%" valign="top">
<a id="hot-cold-figure-ground"></a>
<a href="styles/hot-cold-figure-ground"><img src="assets/thumbs/hot-cold-figure-ground-16x9.jpg" alt="Hot Cold Figure-Ground preview"></a>
<p><strong><a href="styles/hot-cold-figure-ground">Hot Cold Figure-Ground</a></strong><br>
<em>Two-colour figure-ground posters: a warm everyday object as a flat orange-red silhouette whose leftover pale space reads as a second, cold object.</em><br>
<a href="styles/hot-cold-figure-ground/style.json">style.json</a> · <a href="docs/copy-prompts/hot-cold-figure-ground.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/hot-cold-figure-ground/">網頁</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="small-avoidances"></a>
<a href="styles/small-avoidances"><img src="assets/thumbs/small-avoidances-16x9.jpg" alt="I'll Reply Later preview"></a>
<p><strong><a href="styles/small-avoidances">I'll Reply Later</a></strong><br>
<em>Funny three-ink risograph posters of small avoidances: a deadpan person busies themselves while the thing they avoid looms as one gigantic cobalt shape.</em><br>
<a href="styles/small-avoidances/style.json">style.json</a> · <a href="docs/copy-prompts/small-avoidances.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/small-avoidances/">網頁</a></p>
</td>
<td width="33%" valign="top">
<a id="pocket-worlds"></a>
<a href="styles/pocket-worlds"><img src="assets/thumbs/pocket-worlds-16x9.jpg" alt="Pocket Worlds preview"></a>
<p><strong><a href="styles/pocket-worlds">Pocket Worlds</a></strong><br>
<em>Witty three-ink risograph posters: an ordinary fridge, bag, drawer or pocket drawn huge in flat teal opens onto a full-colour miniature landscape with one tiny resting person.</em><br>
<a href="styles/pocket-worlds/style.json">style.json</a> · <a href="docs/copy-prompts/pocket-worlds.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/pocket-worlds/">網頁</a></p>
</td>
<td width="33%" valign="top">
<a id="december-moods"></a>
<a href="styles/december-moods"><img src="assets/thumbs/december-moods-16x9.jpg" alt="December Moods preview"></a>
<p><strong><a href="styles/december-moods">December Moods</a></strong><br>
<em>Geometric colour-block character posters of December moods: the sense organ behind each mood is drawn largest, in hot pink, cobalt and emerald with one small black caption.</em><br>
<a href="styles/december-moods/style.json">style.json</a> · <a href="docs/copy-prompts/december-moods.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/december-moods/">網頁</a></p>
</td>
</tr>
</table>
<!-- END GENERATED: all-styles -->

## 發布規則

- 一個目錄 = 一種風格
- 新風格會優先出現在精選風格和 All Styles 畫廊中，完整描述同步添加到 [docs/CATALOG.md](docs/CATALOG.md)
- 每個 `styles/<slug>/` 資料夾只放 `style.json` 和兩張預覽 JPG
- 畫廊縮圖和範例圖放在 `assets/`，線上畫廊放在 `site/`
- 完整歷史體積較大，只想快速下載可以用 `git clone --depth 1 https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook.git`
- 不發布原始參考圖、水印圖、平台標識、QR code、帳號資訊、私有提示詞，或未經授權的品牌素材

## Contributing

提交新風格時，請遵循 [CONTRIBUTING.md](CONTRIBUTING.md) 中的公開包結構、校驗規則和 PR checklist。

## 授權

程式碼、腳本和文件採用 [MIT 授權](LICENSE)。`style.json` 的提示詞內容採用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 授權——歡迎註明出處 [@VigoCreativeAI](https://x.com/VigoCreativeAI) 後複用和改編。預覽圖僅作為視覺參考隨倉庫展示。
