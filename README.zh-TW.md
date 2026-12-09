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
  <img alt="風格數量" src="https://img.shields.io/badge/styles-351-ff5a7a?style=flat-square">
  <img alt="預覽圖" src="https://img.shields.io/badge/previews-702-4cc9f0?style=flat-square">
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
  💬 用這裡的風格做了圖？<a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/show-and-tell">來 Show and tell 曬一曬</a> · 想要還沒有的風格？<a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/ideas">在這裡許願</a>
</p>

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
先看這 6 個風格。每個風格都保持輕量：一個 JSON 加兩張預覽圖。完整 351 個風格見[線上畫廊](https://prompts.vigocreativeai.com/site/)或英文 README 的 [All Styles](README.md#all-styles)。

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/december-moods"><img src="assets/thumbs/december-moods-16x9.jpg" alt="December Moods preview"></a>
<h3>December Moods</h3>
<p>Chromatic Gesture Characters posters about December moods: a figure built from a few big colour shapes on off-white paper, where the sense organ that belongs to the mood is drawn largest (an eavesdropping ear, a nose that smells pie, a yawning mouth, feet sticking out of a short blanket). Instantly readable and friendly, never grotesque. Hot pink to coral skin, cobalt and emerald clothing, and one small black caption.</p>
<p><a href="styles/december-moods/style.json"><strong>打開 style.json</strong></a> · <a href="docs/copy-prompts/december-moods.md">複製提示詞</a> · <a href="styles/december-moods">目錄</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/december-oversized"><img src="assets/thumbs/december-oversized-16x9.jpg" alt="December Oversized preview"></a>
<h3>December Oversized</h3>
<p>Chromatic Gesture Characters posters about small December moments: a figure built from a few big colour shapes on off-white paper, where the hand or body part doing the job is drawn gigantic and the object it deals with is tiny. Hot pink to coral skin, cobalt and emerald clothing, and one small black caption.</p>
<p><a href="styles/december-oversized/style.json"><strong>打開 style.json</strong></a> · <a href="docs/copy-prompts/december-oversized.md">複製提示詞</a> · <a href="styles/december-oversized">目錄</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/small-comforts"><img src="assets/thumbs/small-comforts-16x9.jpg" alt="Small Comforts preview"></a>
<h3>Small Comforts</h3>
<p>Warm, cute everyday-life risograph posters about winter comforts: one ordinary person at normal size does a small cosy thing while exactly one winter object is absurdly oversized (a scarf, a quilt, a mandarin, a sock). Three inks on cream paper (warm orange, olive green, near-black details), brown only where orange overprints olive, and one tiny two-line black label.</p>
<p><a href="styles/small-comforts/style.json"><strong>打開 style.json</strong></a> · <a href="docs/copy-prompts/small-comforts.md">複製提示詞</a> · <a href="styles/small-comforts">目錄</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="styles/said-vs-did"><img src="assets/thumbs/said-vs-did-16x9.jpg" alt="Said vs. Did preview"></a>
<h3>Said vs. Did</h3>
<p>Warm, funny everyday-life risograph posters about year-end claims: one small deadpan person poses with the proof of what they say they did this year, while their gigantic cobalt blue shadow shows what they actually did. Three inks on cream paper, and one tiny label that is the claim, plus the year.</p>
<p><a href="styles/said-vs-did/style.json"><strong>打開 style.json</strong></a> · <a href="docs/copy-prompts/said-vs-did.md">複製提示詞</a> · <a href="styles/said-vs-did">目錄</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/december-oversized-2"><img src="assets/thumbs/december-oversized-2-16x9.jpg" alt="December Oversized 2 preview"></a>
<h3>December Oversized 2</h3>
<p>Chromatic Gesture Characters posters about small December moments: a figure built from a few big colour shapes on off-white paper, where the one body part doing the job is drawn gigantic and the object it deals with is tiny. Hot pink to coral skin, cobalt and emerald clothing, and one small black caption.</p>
<p><a href="styles/december-oversized-2/style.json"><strong>打開 style.json</strong></a> · <a href="docs/copy-prompts/december-oversized-2.md">複製提示詞</a> · <a href="styles/december-oversized-2">目錄</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/on-my-way"><img src="assets/thumbs/on-my-way-16x9.jpg" alt="On My Way preview"></a>
<h3>On My Way</h3>
<p>Warm, funny everyday-life risograph posters about the small lies we text: one small deadpan person, fully dressed, calmly types on a phone while their gigantic cobalt blue shadow shows where they really still are (asleep, in the shower, half dressed, on the sofa). Three inks on cream paper, and one tiny label that is the message they just sent, plus the time.</p>
<p><a href="styles/on-my-way/style.json"><strong>打開 style.json</strong></a> · <a href="docs/copy-prompts/on-my-way.md">複製提示詞</a> · <a href="styles/on-my-way">目錄</a></p>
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
下面是最新的 9 個風格。全部 351 個風格請看[線上畫廊](https://prompts.vigocreativeai.com/site/)、英文 README 的 [All Styles](README.md#all-styles)，或帶完整描述的 [docs/CATALOG.md](docs/CATALOG.md)。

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

## 發布規則

- 一個目錄 = 一種風格
- 新風格會優先出現在精選風格和 All Styles 畫廊中，完整描述同步添加到 [docs/CATALOG.md](docs/CATALOG.md)
- main 分支只放每個風格的 `style.json` 和兩張預覽 JPG
- 完整圖庫不放在這個倉庫中
- 不發布原始參考圖、水印圖、平台標識、QR code、帳號資訊、私有提示詞，或未經授權的品牌素材

## Contributing

提交新風格時，請遵循 [CONTRIBUTING.md](CONTRIBUTING.md) 中的公開包結構、校驗規則和 PR checklist。

## 授權

程式碼、腳本和文件採用 [MIT 授權](LICENSE)。`style.json` 的提示詞內容採用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 授權——歡迎註明出處 [@VigoCreativeAI](https://x.com/VigoCreativeAI) 後複用和改編。預覽圖僅作為視覺參考隨倉庫展示。
