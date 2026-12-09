<h1 align="center">AI Visual Prompt Cookbook</h1>

<p align="center">
  <img src="assets/hero-collage.jpg" alt="AI Visual Prompt Cookbook showcase">
</p>

<p align="center">
  <a href="README.md">English</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.zh-TW.md">繁體中文</a> |
  <a href="README.ja.md">日本語</a> |
  <a href="README.ko.md">한국어</a> |
  Bahasa Indonesia
</p>

<p align="center">
  <img alt="Styles" src="https://img.shields.io/badge/styles-351-ff5a7a?style=flat-square">
  <img alt="Previews" src="https://img.shields.io/badge/previews-702-4cc9f0?style=flat-square">
  <img alt="Format" src="https://img.shields.io/badge/format-style.json-111111?style=flat-square">
  <img alt="Languages" src="https://img.shields.io/badge/languages-6-f7b801?style=flat-square">
</p>

<p align="center">
  <strong>Salin satu JSON, dapatkan satu gaya.</strong> Masukkan <code>style.json</code> ke ChatGPT, Claude, Nano Banana Pro, atau workflow gambar berbasis LLM lain. Ganti variabelnya, pertahankan sistem visualnya.
</p>

<p align="center">
  Ini adalah pustaka gaya prompt visual siap pakai untuk generasi gambar AI. Setiap gaya disusun sebagai <code>style.json</code> yang mudah digunakan ulang, lengkap dengan preview landscape dan portrait.
</p>

<p align="center">
  Curated by <a href="https://x.com/VigoCreativeAI">@VigoCreativeAI</a>, structured with assistance from OpenAI Codex. Star repo ini untuk mengikuti rilis gaya baru.
</p>

<p align="center">
  🖼️ <strong><a href="https://prompts.vigocreativeai.com/site/">Jelajahi galeri online</a></strong> · atau lihat <a href="#all-styles">galeri All Styles</a> / <a href="docs/CATALOG.md">katalog lengkap</a> di bawah.
</p>

<p align="center">
  💬 Sudah membuat sesuatu dengan gaya ini? <a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/show-and-tell">Bagikan di Show and tell</a> · Ingin gaya yang belum ada? <a href="https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook/discussions/categories/ideas">Ajukan permintaan</a>
</p>

## Tautan Cepat

| Kategori | Cocok untuk | Mulai dari |
| --- | --- | --- |
| Foto + Doodle | Foto sosial, adegan lifestyle, overlay stiker yang playful | [Playful Mascot Doodle Snapshot](styles/playful-mascot-doodle-snapshot-style), [Subway Doodle Photo Hybrid](styles/subway-doodle-photo-hybrid-style) |
| Zine + Kolase | Poster fashion, visual musik, layout editorial maksimalis | [K-pop Apocalypse Ransom Zine](styles/k-pop-apocalypse-ransom-zine-style), [Y2K Grunge Hip-hop Cutout Poster](styles/y2k-grunge-hiphop-cutout-poster-style) |
| Poster Tipografi | Headline besar, grafik kampanye yang keras, visual impact | [Impact Burst Halftone Comic Poster](styles/impact-burst-halftone-comic-poster-style), [Neon Kinetic Typographic Poster](styles/neon-kinetic-typographic-poster-style) |
| Travel + Kota | Poster destinasi, scene jalanan, diary visual perkotaan | [Clean Triptych Travel Vlog Thumbnail](styles/clean-triptych-travel-vlog-thumbnail-style), [Tokyo Kawaii Travel Collage Poster](styles/tokyo-kawaii-travel-collage-poster-style) |
| Editorial + Minimal | Komposisi bersih, layout terstruktur, arahan visual yang lebih tenang | [Tri Color Hardcut Portrait Poster](styles/tri-color-hardcut-portrait-poster-style), [Soft Analog Future Editorial Poster](styles/soft-analog-future-editorial-poster-style) |

## Kenapa Proyek Ini Ada

Banyak prompt gambar AI hanya berupa teks sekali pakai: sulit digunakan ulang, sulit dibandingkan, dan sulit diiterasi secara stabil. Repo ini memakai pendekatan berbeda: setiap gaya visual dipecah menjadi `style.json` yang terstruktur. Saat subjek berubah, struktur visualnya tetap konsisten.

## Mulai Cepat

1. Jelajahi [Gaya Unggulan](#gaya-unggulan), [Tautan Cepat](#tautan-cepat), atau [All Styles](#all-styles).
2. Buka folder gaya yang kamu suka, lalu salin `style.json`.
3. Tempel seluruh JSON ke ChatGPT Images 2, Nano Banana Pro, atau model gambar multimodal end-to-end lain.
4. Isi nilai untuk variabel yang dideklarasikan di `environment_variables`, atau edit salah satu case di `examples[*].values`.
5. Buat gambar final.

Lihat [Complete Example](#complete-example) di bawah untuk walkthrough input-ke-output penuh.

### Recommended Image Models

Setiap `style.json` ditulis untuk model gambar multimodal yang bisa membaca prompt terstruktur yang panjang dan menghasilkan gambar final dalam satu langkah. Dua model yang paling cocok saat ini:

| Model | Tempat memakainya | Kenapa cocok untuk style.json |
| --- | --- | --- |
| **GPT Image 2**<br>OpenAI ChatGPT Images 2.0, `gpt-image-2` | ChatGPT, atau OpenAI Images API | Menalar seluruh JSON sebelum menggambar, jadi aturan tata letak, kunci warna, dan slot teks diikuti. Tipografinya sangat akurat, cocok untuk poster, sampul, dan gaya yang mengandalkan judul besar. |
| **Nano Banana Pro**<br>Google Gemini 3 Pro Image | Aplikasi Gemini, Google AI Studio, Vertex AI | Output hingga 4K dan teks multibahasa yang bersih. Menerima beberapa gambar referensi, jadi kamu bisa menambahkan foto produk, karakter, atau wajahmu sendiri sementara JSON menjaga gayanya. |

Tips untuk keduanya:

- Tempel seluruh JSON, bukan hanya `prompt_template`: `style_fidelity_anchors`, `do` / `avoid`, dan `negative_prompt` yang menjaga gaya tetap konsisten.
- Atur `ASPECT_RATIO` ke `16:9` atau `9:16` sesuai preview, lalu minta model membuat gambarnya.
- Jika hasilnya melenceng, generate ulang sekali sebelum mengubah JSON; kedua model bervariasi di setiap percobaan.

**Memakai Midjourney atau alat yang hanya menerima teks?** Alat itu tidak bisa membaca JSON. Gunakan prompt teks siap pakai untuk setiap gaya di [docs/copy-prompts](docs/copy-prompts/) atau tombol **Copy text prompt** di [galeri online](https://prompts.vigocreativeai.com/site/).

## Complete Example

### Walkthrough Input → Output

Contoh ini memakai [Mono Noir Type Portrait Poster Style](styles/mono-noir-type-portrait-poster-style/).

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

Ingin mencoba versi singkat dulu? Buka [Copy Prompt Library](docs/copy-prompts/README.md) untuk prompt siap salin per gaya. Sistem gaya lengkap yang reusable tetap berada di setiap `style.json`.

## Gaya Unggulan

<!-- BEGIN GENERATED: featured (generated by scripts/generate-readme.py from data/catalog.json; do not edit by hand) -->
Enam sistem visual ini cocok untuk memulai. Setiap gaya berisi satu JSON dan dua gambar preview. Jelajahi 351 gaya lengkap di [galeri online](https://prompts.vigocreativeai.com/site/) atau [All Styles](README.md#all-styles) di README bahasa Inggris.

<!-- HTML table used for rich image+link cells -->

<table>
<tr>
<td width="33%" valign="top">
<a href="styles/december-moods"><img src="assets/thumbs/december-moods-16x9.jpg" alt="December Moods preview"></a>
<h3>December Moods</h3>
<p>Chromatic Gesture Characters posters about December moods: a figure built from a few big colour shapes on off-white paper, where the sense organ that belongs to the mood is drawn largest (an eavesdropping ear, a nose that smells pie, a yawning mouth, feet sticking out of a short blanket). Instantly readable and friendly, never grotesque. Hot pink to coral skin, cobalt and emerald clothing, and one small black caption.</p>
<p><a href="styles/december-moods/style.json"><strong>Buka style.json</strong></a> · <a href="docs/copy-prompts/december-moods.md">Salin Prompt</a> · <a href="styles/december-moods">Folder</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/december-oversized"><img src="assets/thumbs/december-oversized-16x9.jpg" alt="December Oversized preview"></a>
<h3>December Oversized</h3>
<p>Chromatic Gesture Characters posters about small December moments: a figure built from a few big colour shapes on off-white paper, where the hand or body part doing the job is drawn gigantic and the object it deals with is tiny. Hot pink to coral skin, cobalt and emerald clothing, and one small black caption.</p>
<p><a href="styles/december-oversized/style.json"><strong>Buka style.json</strong></a> · <a href="docs/copy-prompts/december-oversized.md">Salin Prompt</a> · <a href="styles/december-oversized">Folder</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/small-comforts"><img src="assets/thumbs/small-comforts-16x9.jpg" alt="Small Comforts preview"></a>
<h3>Small Comforts</h3>
<p>Warm, cute everyday-life risograph posters about winter comforts: one ordinary person at normal size does a small cosy thing while exactly one winter object is absurdly oversized (a scarf, a quilt, a mandarin, a sock). Three inks on cream paper (warm orange, olive green, near-black details), brown only where orange overprints olive, and one tiny two-line black label.</p>
<p><a href="styles/small-comforts/style.json"><strong>Buka style.json</strong></a> · <a href="docs/copy-prompts/small-comforts.md">Salin Prompt</a> · <a href="styles/small-comforts">Folder</a></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="styles/said-vs-did"><img src="assets/thumbs/said-vs-did-16x9.jpg" alt="Said vs. Did preview"></a>
<h3>Said vs. Did</h3>
<p>Warm, funny everyday-life risograph posters about year-end claims: one small deadpan person poses with the proof of what they say they did this year, while their gigantic cobalt blue shadow shows what they actually did. Three inks on cream paper, and one tiny label that is the claim, plus the year.</p>
<p><a href="styles/said-vs-did/style.json"><strong>Buka style.json</strong></a> · <a href="docs/copy-prompts/said-vs-did.md">Salin Prompt</a> · <a href="styles/said-vs-did">Folder</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/december-oversized-2"><img src="assets/thumbs/december-oversized-2-16x9.jpg" alt="December Oversized 2 preview"></a>
<h3>December Oversized 2</h3>
<p>Chromatic Gesture Characters posters about small December moments: a figure built from a few big colour shapes on off-white paper, where the one body part doing the job is drawn gigantic and the object it deals with is tiny. Hot pink to coral skin, cobalt and emerald clothing, and one small black caption.</p>
<p><a href="styles/december-oversized-2/style.json"><strong>Buka style.json</strong></a> · <a href="docs/copy-prompts/december-oversized-2.md">Salin Prompt</a> · <a href="styles/december-oversized-2">Folder</a></p>
</td>
<td width="33%" valign="top">
<a href="styles/on-my-way"><img src="assets/thumbs/on-my-way-16x9.jpg" alt="On My Way preview"></a>
<h3>On My Way</h3>
<p>Warm, funny everyday-life risograph posters about the small lies we text: one small deadpan person, fully dressed, calmly types on a phone while their gigantic cobalt blue shadow shows where they really still are (asleep, in the shower, half dressed, on the sofa). Three inks on cream paper, and one tiny label that is the message they just sent, plus the time.</p>
<p><a href="styles/on-my-way/style.json"><strong>Buka style.json</strong></a> · <a href="docs/copy-prompts/on-my-way.md">Salin Prompt</a> · <a href="styles/on-my-way">Folder</a></p>
</td>
</tr>
</table>
<!-- END GENERATED: featured -->

## Struktur Paket

```text
styles/<style-slug>/
  style.json          # Template gaya prompt yang dapat dibaca mesin
  preview-16x9.jpg    # Preview landscape
  preview-9x16.jpg    # Preview portrait
```

## style.json v2.1 / v2.2

Setiap `style.json` bersifat mandiri: salin seluruh file ke LLM, lalu isi nilai untuk variabel yang dideklarasikan di `environment_variables` atau edit salah satu case di `examples[*].values`.

- `prompt_template` adalah prompt gaya reusable dengan placeholder `{VARIABLE}`.
- `environment_variables` mendeklarasikan semua placeholder yang dapat dipakai template.
- Gaya yang lebih baru memakai `"schema_version": "2.2"` dan hanya mendeklarasikan variabel yang dipakai template-nya (misalnya `SUBJECT`, `MAIN_TEXT`, `DESIGN_DIRECTION`); gaya v2.1 yang lebih lama memakai sepuluh variabel standar.
- `examples` berisi kasus siap edit; setiap kasus hanya menyimpan `case_name` dan `values`.
- `style_fidelity_anchors` dan `source_content_to_avoid` menjelaskan apa yang harus dipertahankan dan apa yang tidak boleh disalin.
- `negative_prompt` membantu menghindari watermark, logo, rekreasi sumber langsung, dan output yang keluar dari gaya.

Prompt final seperti `prompt_9x16`, `prompt_16x9`, atau `full_prompt` sengaja tidak disimpan. Prompt itu dibuat saat generasi dari `prompt_template` dan nilai yang dipilih, sehingga JSON tetap ringkas dan tidak mudah basi.

Validasi pustaka dengan:

```bash
python3 scripts/validate-style-json.py .
```

## All Styles

<!-- BEGIN GENERATED: all-styles (generated by scripts/generate-readme.py from data/catalog.json; do not edit by hand) -->
Berikut 9 gaya terbaru. Untuk semua 351 gaya, lihat [galeri online](https://prompts.vigocreativeai.com/site/), [All Styles](README.md#all-styles) di README bahasa Inggris, atau [docs/CATALOG.md](docs/CATALOG.md) dengan deskripsi lengkap.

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

## Model Publikasi

- Satu direktori = satu gaya
- Gaya baru muncul lebih dulu di Gaya Unggulan dan galeri All Styles, dengan deskripsi lengkap ditambahkan ke [docs/CATALOG.md](docs/CATALOG.md)
- Branch main hanya berisi `style.json` dan dua preview JPG per gaya
- Galeri lengkap tidak disertakan di repo ini
- Jangan memublikasikan gambar referensi asli, watermark, identitas platform, QR code, handle akun, prompt privat, atau aset brand tanpa izin

## Contributing

Pengiriman gaya baru harus mengikuti struktur paket publik, aturan validasi, dan PR checklist di [CONTRIBUTING.md](CONTRIBUTING.md).

## Lisensi

Kode, skrip, dan dokumentasi dirilis di bawah [Lisensi MIT](LICENSE). Konten prompt `style.json` dilisensikan di bawah [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — silakan gunakan ulang dan adaptasi dengan kredit ke [@VigoCreativeAI](https://x.com/VigoCreativeAI). Gambar preview disertakan sebagai referensi visual saja.
