<h1 align="center">AI Visual Prompt Cookbook</h1>

<p align="center">
  <img src="assets/hero-collage.jpg" alt="AI Visual Prompt Cookbook showcase">
</p>

<p align="center">
  <a href="README.md">English</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.zh-TW.md">繁體中文</a> |
  <a href="README.ja.md">日本語</a> |
  한국어 |
  <a href="README.id.md">Bahasa Indonesia</a>
</p>

<p align="center">
  <img alt="Styles" src="https://img.shields.io/badge/styles-359-ff5a7a?style=flat-square">
  <img alt="Previews" src="https://img.shields.io/badge/previews-718-4cc9f0?style=flat-square">
  <img alt="Format" src="https://img.shields.io/badge/format-style.json-111111?style=flat-square">
  <img alt="Languages" src="https://img.shields.io/badge/languages-6-f7b801?style=flat-square">
</p>

<p align="center">
  <strong>JSON 하나를 복사하면 하나의 스타일을 얻을 수 있습니다.</strong> <code>style.json</code> 을 ChatGPT, Claude, Nano Banana Pro 또는 원하는 LLM 이미지 워크플로에 넣고 변수만 바꾸면 시각 시스템을 유지할 수 있습니다.
</p>

<p align="center">
  AI 이미지 생성을 위한 재사용 가능한 비주얼 프롬프트 스타일 라이브러리입니다. 각 스타일은 바로 쓸 수 있는 <code>style.json</code> 과 가로/세로 미리보기 이미지로 정리되어 있습니다.
</p>

<p align="center">
  Curated by <a href="https://x.com/VigoCreativeAI">@VigoCreativeAI</a>, structured with assistance from OpenAI Codex. 새 스타일 업데이트를 보려면 이 저장소를 Star 해 주세요.
</p>

<p align="center">
  🖼️ <strong><a href="https://prompts.vigocreativeai.com/site/">온라인 갤러리</a></strong> · 또는 아래 <a href="#all-styles">All Styles 갤러리</a> / <a href="docs/CATALOG.md">전체 카탈로그</a>를 확인하세요.
</p>

<p align="center">
  🕹️ <strong><a href="https://visualos.vigocreativeai.com/">Paper Arcade 둘러보기</a></strong> · 기계 한 대가 스타일 하나입니다. 모두 무료입니다.
</p>

<p align="center">
  💬 스타일로 만든 작품이 있다면 <a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/show-and-tell">Show and tell에 공유하세요</a> · 원하는 스타일이 없다면 <a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/ideas">요청하기</a>
</p>

**하나의 JSON, 다양한 주제.** 아래 네 이미지는 모두 같은 [Giant Visitors](styles/giant-visitors) `style.json`에서 나왔으며, 변수만 바꿨습니다.

<table>
<tr>
<td width="25%"><img src="assets/samples/giant-visitors/01-16x9.webp" alt="Giant Visitors example: Stay In"></td>
<td width="25%"><img src="assets/samples/giant-visitors/02-16x9.webp" alt="Giant Visitors example: Go Slow"></td>
<td width="25%"><img src="assets/samples/giant-visitors/03-16x9.webp" alt="Giant Visitors example: Not Today"></td>
<td width="25%"><img src="assets/samples/giant-visitors/04-16x9.webp" alt="Giant Visitors example: Sleep In"></td>
</tr>
</table>

## 빠른 링크

| 카테고리 | 적합한 용도 | 먼저 볼 스타일 |
| --- | --- | --- |
| 사진 + 드로잉 | 소셜 스냅, 라이프스타일 장면, 장난스러운 스티커 오버레이 | [Playful Mascot Doodle Snapshot](styles/playful-mascot-doodle-snapshot-style), [Subway Doodle Photo Hybrid](styles/subway-doodle-photo-hybrid-style) |
| Zine + 콜라주 | 패션 포스터, 음악 비주얼, 맥시멀 에디토리얼 레이아웃 | [K-pop Apocalypse Ransom Zine](styles/k-pop-apocalypse-ransom-zine-style), [Y2K Grunge Hip-hop Cutout Poster](styles/y2k-grunge-hiphop-cutout-poster-style) |
| 타이포그래피 포스터 | 큰 헤드라인, 강한 캠페인 그래픽, 시각적 임팩트 | [Impact Burst Halftone Comic Poster](styles/impact-burst-halftone-comic-poster-style), [Neon Kinetic Typographic Poster](styles/neon-kinetic-typographic-poster-style) |
| 여행 + 도시 | 여행지 포스터, 거리 장면, 도시 비주얼 다이어리 | [Clean Triptych Travel Vlog Thumbnail](styles/clean-triptych-travel-vlog-thumbnail-style), [Tokyo Kawaii Travel Collage Poster](styles/tokyo-kawaii-travel-collage-poster-style) |
| 에디토리얼 + 미니멀 | 깔끔한 구성, 구조적인 레이아웃, 차분한 아트 디렉션 | [Tri Color Hardcut Portrait Poster](styles/tri-color-hardcut-portrait-poster-style), [Soft Analog Future Editorial Poster](styles/soft-analog-future-editorial-poster-style) |

## 이 프로젝트를 만든 이유

대부분의 AI 이미지 프롬프트는 한 번 쓰고 버리는 텍스트 덩어리라 재사용, 비교, 반복 개선이 어렵습니다. 이 저장소는 각 비주얼 스타일을 구조화된 `style.json` 으로 분해합니다. 주제는 바꿔도 스타일 구조는 유지할 수 있습니다.

## 빠른 시작

1. [추천 스타일](#추천-스타일), [빠른 링크](#빠른-링크), [All Styles](#all-styles)를 둘러봅니다.
2. 원하는 스타일 폴더를 열고 `style.json` 을 복사합니다.
3. 전체 JSON 을 ChatGPT Images 2, Nano Banana Pro 또는 다른 엔드투엔드 멀티모달 이미지 모델에 붙여 넣습니다.
4. `environment_variables` 에 선언된 변수에 값을 지정하거나 `examples[*].values` 의 사례 값을 수정합니다.
5. 최종 이미지를 생성합니다.

전체 입력에서 출력까지의 흐름은 아래 [Complete Example](#complete-example)을 참고하세요.

### Recommended Image Models

모든 `style.json`은 긴 구조화 프롬프트를 읽고 최종 이미지를 한 번에 생성할 수 있는 멀티모달 이미지 모델을 위해 작성되었습니다. 현재 가장 잘 맞는 모델은 다음 두 가지입니다.

| 모델 | 사용 위치 | style.json에 잘 맞는 이유 |
| --- | --- | --- |
| **GPT Image 2**<br>OpenAI ChatGPT Images 2.0, `gpt-image-2` | ChatGPT 또는 OpenAI Images API | 그리기 전에 JSON 전체를 추론하므로 레이아웃 규칙, 색상 고정, 텍스트 슬롯을 잘 따릅니다. 타이포그래피가 매우 정확해 포스터·커버처럼 헤드라인이 중요한 스타일에 적합합니다. |
| **Nano Banana Pro**<br>Google Gemini 3 Pro Image | Gemini 앱, Google AI Studio, Vertex AI | 최대 4K 출력과 선명한 다국어 텍스트. 여러 장의 참조 이미지를 받을 수 있어 내 제품·캐릭터·인물 사진을 넣어도 JSON이 스타일을 유지합니다. |

사용 팁:

- `prompt_template`만이 아니라 JSON 전체를 붙여 넣으세요. `style_fidelity_anchors`, `do` / `avoid`, `negative_prompt`가 스타일 일관성을 지켜 줍니다.
- `ASPECT_RATIO`를 미리보기와 같은 `16:9` 또는 `9:16`으로 설정한 뒤 이미지 생성을 요청하세요.
- 결과가 어긋나면 JSON을 고치기 전에 한 번 더 생성해 보세요. 두 모델 모두 실행마다 차이가 있습니다.

**Midjourney 등 텍스트 전용 도구를 쓰나요?** JSON을 읽지 못합니다. [docs/copy-prompts](docs/copy-prompts/)에 있는 스타일별 텍스트 프롬프트나 [온라인 갤러리](https://prompts.vigocreativeai.com/site/)의 **Copy text prompt** 버튼을 사용하세요.

## Complete Example

### 입력 → 출력 워크스루

이 예시는 [Mono Noir Type Portrait Poster Style](styles/mono-noir-type-portrait-poster-style/)을 사용합니다.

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

짧은 버전부터 먼저 써 보고 싶다면 자동 생성된 [Copy Prompt Library](docs/copy-prompts/README.md) 를 열면 됩니다. 각 스타일마다 바로 복사해 쓸 수 있는 간단한 프롬프트가 있습니다. 전체 재사용 스타일 시스템은 계속 각 `style.json` 에 있습니다.

## 추천 스타일

<!-- BEGIN GENERATED: featured (generated by scripts/generate-readme.py from data/catalog.json; do not edit by hand) -->
이 6개 스타일로 시작하면 라이브러리의 범위를 빠르게 이해할 수 있습니다. 모든 스타일은 JSON 하나와 미리보기 이미지 두 장으로 구성됩니다. 전체 359개는 [온라인 갤러리](https://prompts.vigocreativeai.com/site/) 또는 영어 README의 [All Styles](README.md#all-styles)에서 볼 수 있습니다.

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/giant-visitors"><img src="assets/thumbs/giant-visitors-16x9.jpg" alt="Giant Visitors preview"></a>
<h3>Giant Visitors</h3>
<p>Advertising-poster images in which one gigantic flat hand-drawn animal has settled into a real documentary winter street photograph. Real snow lies on its back, people walk around its paws, and huge fluorescent yellow capitals sit behind its ears.</p>
<p><a href="styles/giant-visitors/style.json"><strong>style.json 열기</strong></a> · <a href="docs/copy-prompts/giant-visitors.md">프롬프트 복사</a> · <a href="https://prompts.vigocreativeai.com/site/styles/giant-visitors/">웹페이지</a> · <a href="styles/giant-visitors">폴더</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/small-heat"><img src="assets/thumbs/small-heat-16x9.jpg" alt="Small Heat preview"></a>
<h3>Small Heat</h3>
<p>Photographs of hand-painted blue-and-white ceramic tile panels showing one small winter moment of a person getting warm. The whole scene is cobalt brushwork on white glaze, and the only warm colour, a small touch of orange glaze, goes to the warm thing.</p>
<p><a href="styles/small-heat/style.json"><strong>style.json 열기</strong></a> · <a href="docs/copy-prompts/small-heat.md">프롬프트 복사</a> · <a href="https://prompts.vigocreativeai.com/site/styles/small-heat/">웹페이지</a> · <a href="styles/small-heat">폴더</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/honest-samplers"><img src="assets/thumbs/honest-samplers-16x9.jpg" alt="Honest Samplers preview"></a>
<h3>Honest Samplers</h3>
<p>Photographs of hand-embroidered linen samplers in the manner of an old family motto sampler, except the motto is an honest modern excuse. One small stitched motif, a two-line motto in backstitch capitals, a border of tiny crosses, four thread colours.</p>
<p><a href="styles/honest-samplers/style.json"><strong>style.json 열기</strong></a> · <a href="docs/copy-prompts/honest-samplers.md">프롬프트 복사</a> · <a href="https://prompts.vigocreativeai.com/site/styles/honest-samplers/">웹페이지</a> · <a href="styles/honest-samplers">폴더</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="styles/winter-mornings"><img src="assets/thumbs/winter-mornings-16x9.jpg" alt="Winter Mornings preview"></a>
<h3>Winter Mornings</h3>
<p>Three-ink risograph posters about dark winter mornings: one small sleepy person in tomato red and the single thing that rules their morning drawn as one gigantic flat cobalt object, with a tiny two-line label giving the thing and the time.</p>
<p><a href="styles/winter-mornings/style.json"><strong>style.json 열기</strong></a> · <a href="docs/copy-prompts/winter-mornings.md">프롬프트 복사</a> · <a href="https://prompts.vigocreativeai.com/site/styles/winter-mornings/">웹페이지</a> · <a href="styles/winter-mornings">폴더</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/cold-hands"><img src="assets/thumbs/cold-hands-16x9.jpg" alt="Cold Hands preview"></a>
<h3>Cold Hands</h3>
<p>Editorial character posters about how people keep their hands warm in winter. The hands, forearms or sleeves are drawn enormous and the person stays small, in hot pink, cobalt and emerald on off-white paper, with one small black caption.</p>
<p><a href="styles/cold-hands/style.json"><strong>style.json 열기</strong></a> · <a href="docs/copy-prompts/cold-hands.md">프롬프트 복사</a> · <a href="https://prompts.vigocreativeai.com/site/styles/cold-hands/">웹페이지</a> · <a href="styles/cold-hands">폴더</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/hot-cold-figure-ground"><img src="assets/thumbs/hot-cold-figure-ground-16x9.jpg" alt="Hot Cold Figure-Ground preview"></a>
<h3>Hot Cold Figure-Ground</h3>
<p>One warm everyday object drawn as a flat orange-red silhouette; the pale background left inside or between its parts reads as a second, cold object. Two colours, one contradiction, nothing else.</p>
<p><a href="styles/hot-cold-figure-ground/style.json"><strong>style.json 열기</strong></a> · <a href="docs/copy-prompts/hot-cold-figure-ground.md">프롬프트 복사</a> · <a href="https://prompts.vigocreativeai.com/site/styles/hot-cold-figure-ground/">웹페이지</a> · <a href="styles/hot-cold-figure-ground">폴더</a></p>
</td>
</tr>
</table>
<!-- END GENERATED: featured -->

## 패키지 구조

```text
styles/<style-slug>/
  style.json          # 기계가 읽을 수 있는 프롬프트 스타일 템플릿
  preview-16x9.jpg    # 가로 미리보기
  preview-9x16.jpg    # 세로 미리보기
```

## style.json v2.1 / v2.2

각 `style.json` 은 자체 완결형입니다. 파일 전체를 LLM 에 복사한 뒤 `environment_variables` 에 선언된 변수에 값을 지정하거나 `examples[*].values` 의 사례 값을 수정하면 됩니다.

- `prompt_template` 은 `{VARIABLE}` 플레이스홀더가 있는 재사용 가능한 스타일 프롬프트입니다.
- `environment_variables` 는 템플릿에서 사용할 수 있는 모든 변수를 선언합니다.
- 새 스타일은 `"schema_version": "2.2"`를 가지며 템플릿에서 실제로 쓰는 변수만 선언합니다(예: `SUBJECT`, `MAIN_TEXT`, `DESIGN_DIRECTION`). 이전 v2.1 스타일은 10개의 표준 변수를 사용합니다.
- `examples` 는 바로 수정할 수 있는 사례이며, 각 사례는 `case_name` 과 `values` 만 저장합니다.
- `style_fidelity_anchors` 와 `source_content_to_avoid` 는 유지해야 할 스타일 요소와 복사하면 안 되는 원본 요소를 구분합니다.
- `negative_prompt` 는 워터마크, 로고, 원본 직접 재현, 스타일 이탈을 줄입니다.

`prompt_9x16`, `prompt_16x9`, `full_prompt` 같은 렌더링된 전체 프롬프트는 저장하지 않습니다. 생성 시점에 `prompt_template` 과 선택한 값으로 만들기 때문에 JSON 이 가볍고 오래 유지됩니다.

검증 명령:

```bash
python3 scripts/validate-style-json.py .
```

## All Styles

<!-- BEGIN GENERATED: all-styles (generated by scripts/generate-readme.py from data/catalog.json; do not edit by hand) -->
아래는 최신 9개 스타일입니다. 전체 359개 스타일은 [온라인 갤러리](https://prompts.vigocreativeai.com/site/), 영어 README의 [All Styles](README.md#all-styles), 또는 전체 설명이 있는 [docs/CATALOG.md](docs/CATALOG.md)에서 볼 수 있습니다.

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a id="giant-visitors"></a>
<a href="styles/giant-visitors"><img src="assets/thumbs/giant-visitors-16x9.jpg" alt="Giant Visitors preview"></a>
<p><strong><a href="styles/giant-visitors">Giant Visitors</a></strong><br>
<em>Advertising posters where one gigantic flat hand-drawn animal settles into a real documentary winter street photo, snow on its back, huge fluorescent yellow capitals behind.</em><br>
<a href="styles/giant-visitors/style.json">style.json</a> · <a href="docs/copy-prompts/giant-visitors.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/giant-visitors/">웹페이지</a></p>
</td>
<td width="33%" valign="top">
<a id="small-heat"></a>
<a href="styles/small-heat"><img src="assets/thumbs/small-heat-16x9.jpg" alt="Small Heat preview"></a>
<p><strong><a href="styles/small-heat">Small Heat</a></strong><br>
<em>Photographs of hand-painted blue-and-white ceramic tile panels showing small winter moments of getting warm, with one touch of orange glaze on the warm thing.</em><br>
<a href="styles/small-heat/style.json">style.json</a> · <a href="docs/copy-prompts/small-heat.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/small-heat/">웹페이지</a></p>
</td>
<td width="33%" valign="top">
<a id="honest-samplers"></a>
<a href="styles/honest-samplers"><img src="assets/thumbs/honest-samplers-16x9.jpg" alt="Honest Samplers preview"></a>
<p><strong><a href="styles/honest-samplers">Honest Samplers</a></strong><br>
<em>Photographs of hand-embroidered linen samplers stitching an honest modern excuse as the family motto: one small motif, backstitch capitals, a cross-stitch border, four thread colours.</em><br>
<a href="styles/honest-samplers/style.json">style.json</a> · <a href="docs/copy-prompts/honest-samplers.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/honest-samplers/">웹페이지</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="winter-mornings"></a>
<a href="styles/winter-mornings"><img src="assets/thumbs/winter-mornings-16x9.jpg" alt="Winter Mornings preview"></a>
<p><strong><a href="styles/winter-mornings">Winter Mornings</a></strong><br>
<em>Three-ink risograph posters of dark winter mornings: a small sleepy person in tomato red beside one gigantic flat cobalt object, with a tiny two-line label.</em><br>
<a href="styles/winter-mornings/style.json">style.json</a> · <a href="docs/copy-prompts/winter-mornings.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/winter-mornings/">웹페이지</a></p>
</td>
<td width="33%" valign="top">
<a id="cold-hands"></a>
<a href="styles/cold-hands"><img src="assets/thumbs/cold-hands-16x9.jpg" alt="Cold Hands preview"></a>
<p><strong><a href="styles/cold-hands">Cold Hands</a></strong><br>
<em>Colour-block character posters of keeping hands warm in winter: enormous hands, forearms or sleeves and a small person, in hot pink, cobalt and emerald with one small caption.</em><br>
<a href="styles/cold-hands/style.json">style.json</a> · <a href="docs/copy-prompts/cold-hands.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/cold-hands/">웹페이지</a></p>
</td>
<td width="33%" valign="top">
<a id="hot-cold-figure-ground"></a>
<a href="styles/hot-cold-figure-ground"><img src="assets/thumbs/hot-cold-figure-ground-16x9.jpg" alt="Hot Cold Figure-Ground preview"></a>
<p><strong><a href="styles/hot-cold-figure-ground">Hot Cold Figure-Ground</a></strong><br>
<em>Two-colour figure-ground posters: a warm everyday object as a flat orange-red silhouette whose leftover pale space reads as a second, cold object.</em><br>
<a href="styles/hot-cold-figure-ground/style.json">style.json</a> · <a href="docs/copy-prompts/hot-cold-figure-ground.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/hot-cold-figure-ground/">웹페이지</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="small-avoidances"></a>
<a href="styles/small-avoidances"><img src="assets/thumbs/small-avoidances-16x9.jpg" alt="I'll Reply Later preview"></a>
<p><strong><a href="styles/small-avoidances">I'll Reply Later</a></strong><br>
<em>Funny three-ink risograph posters of small avoidances: a deadpan person busies themselves while the thing they avoid looms as one gigantic cobalt shape.</em><br>
<a href="styles/small-avoidances/style.json">style.json</a> · <a href="docs/copy-prompts/small-avoidances.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/small-avoidances/">웹페이지</a></p>
</td>
<td width="33%" valign="top">
<a id="pocket-worlds"></a>
<a href="styles/pocket-worlds"><img src="assets/thumbs/pocket-worlds-16x9.jpg" alt="Pocket Worlds preview"></a>
<p><strong><a href="styles/pocket-worlds">Pocket Worlds</a></strong><br>
<em>Witty three-ink risograph posters: an ordinary fridge, bag, drawer or pocket drawn huge in flat teal opens onto a full-colour miniature landscape with one tiny resting person.</em><br>
<a href="styles/pocket-worlds/style.json">style.json</a> · <a href="docs/copy-prompts/pocket-worlds.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/pocket-worlds/">웹페이지</a></p>
</td>
<td width="33%" valign="top">
<a id="december-moods"></a>
<a href="styles/december-moods"><img src="assets/thumbs/december-moods-16x9.jpg" alt="December Moods preview"></a>
<p><strong><a href="styles/december-moods">December Moods</a></strong><br>
<em>Geometric colour-block character posters of December moods: the sense organ behind each mood is drawn largest, in hot pink, cobalt and emerald with one small black caption.</em><br>
<a href="styles/december-moods/style.json">style.json</a> · <a href="docs/copy-prompts/december-moods.md">prompt</a> · <a href="https://prompts.vigocreativeai.com/site/styles/december-moods/">웹페이지</a></p>
</td>
</tr>
</table>
<!-- END GENERATED: all-styles -->

## 게시 모델

- 하나의 디렉터리 = 하나의 스타일
- 새 스타일은 추천 스타일과 All Styles 갤러리에 먼저 표시하고, 전체 설명은 [docs/CATALOG.md](docs/CATALOG.md)에 추가합니다
- 각 `styles/<slug>/` 폴더에는 `style.json`과 JPG 미리보기 두 장만 포함합니다
- 갤러리 썸네일과 예시 이미지는 `assets/`에, 온라인 갤러리는 `site/`에 있습니다
- 전체 기록은 용량이 크므로 빠르게 받으려면 `git clone --depth 1 https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook.git`을 사용하세요
- 원본 레퍼런스 이미지, 워터마크, 플랫폼 식별자, QR 코드, 계정 핸들, 비공개 프롬프트, 허가되지 않은 브랜드 자산은 게시하지 않습니다

## Contributing

새 스타일 제출은 [CONTRIBUTING.md](CONTRIBUTING.md)의 공개 패키지 구조, 검증 규칙, PR checklist 를 따라야 합니다.

## 라이선스

코드, 스크립트, 문서는 [MIT 라이선스](LICENSE)를 따릅니다. `style.json` 프롬프트 내용은 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 라이선스입니다 — [@VigoCreativeAI](https://x.com/VigoCreativeAI) 출처 표기 후 자유롭게 재사용·변형할 수 있습니다. 미리보기 이미지는 시각 참고용으로 포함되어 있습니다.
