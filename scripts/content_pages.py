"""Chinese gallery page and the JSON prompt guide.

Called from seo_pages.build_all, so the publish commands stay the same and new
styles appear on the Chinese page as soon as they are in data/catalog.json.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import seo_pages as sp

ZH_URL = f"{sp.BASE_URL}/site/zh/"
GUIDE_URL = f"{sp.BASE_URL}/site/guides/json-prompts/"
EN_URL = f"{sp.BASE_URL}/site/"

ZH_CATEGORIES = {
    "Type Posters": ("字体海报", "大标题撑起整张画面，适合活动海报、封面和社媒主图。"),
    "Editorial + Minimal": ("编辑 + 极简", "杂志封面、画册和留白版式，适合安静、干净的画面。"),
    "Product + Campaign": ("产品 + 营销", "围绕真实产品做新品发布、广告和电商横幅。"),
    "Zine + Collage": ("Zine + 拼贴", "剪纸、复印颗粒和层层叠放的纸片，适合音乐、时尚和街头主题。"),
    "Photo + Doodle": ("照片 + 涂鸦", "真实照片上叠加手绘角色和线条，适合日常随拍和品牌社媒。"),
    "Travel + City": ("旅行 + 城市", "目的地海报、旅行日记和 vlog 封面。"),
}

ZH_FAQS = [
    ("什么是 style.json 提示词？", "它是一份结构化的提示词：版式、配色、字体和质感写死在文件里，主体、文字和画幅作为变量留给你填。同一份文件换不同主体，出来的图仍然像同一个系列。"),
    ("可以在哪些 AI 工具里用？", "把完整 JSON 粘贴到 ChatGPT（GPT Image 2）或 Gemini（Nano Banana Pro）。Midjourney 等只接受文本的工具，请在画廊里点 Copy text prompt，复制现成的文本提示词。"),
    ("怎样让一组图保持同一种风格？", "整组图使用同一份 style.json，只改 environment_variables 里的值，例如主体、标题和画幅，其余内容不要动。"),
    ("可以商用吗？", "可以。提示词采用 CC BY 4.0 许可，署名 @VigoCreativeAI 即可商用。预览图仅作视觉参考。"),
]

GUIDE_FAQS = [
    ("Does JSON make an image model draw better?", "Not by itself. JSON is a way to organise a prompt, and one published side-by-side test in Nano Banana Pro found no visible difference between a JSON prompt and the same prompt in plain language. What helps is having the look written down once and reused unchanged."),
    ("Should I paste the whole file or only the prompt_template?", "The whole file. The fidelity anchors, the list of things to avoid and the negative prompt are separate fields, and they carry much of the style."),
    ("What do I change between images?", "Only the values of the variables, such as SUBJECT, MAIN_TEXT and ASPECT_RATIO. Leave every other field as it is."),
    ("The result drifted from the preview. What now?", "Generate once more before you edit anything, because image models vary between runs. If it still drifts, ask the model to follow the style_fidelity_anchors strictly."),
]


def faq_block(faqs: list[tuple[str, str]]) -> str:
    return "\n".join(
        f"""        <details>
          <summary>{sp.esc(q)}</summary>
          <p>{sp.esc(a)}</p>
        </details>"""
        for q, a in faqs
    )


def faq_ld(faqs: list[tuple[str, str]], lang: str) -> dict[str, Any]:
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "inLanguage": lang,
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs
        ],
    }


def shell(*, lang: str, title: str, description: str, url: str, image: str, up: str, ld: list[Any], body: str, head: str = "", og_type: str = "website") -> str:
    ld_text = json.dumps(ld, ensure_ascii=False, indent=2).replace("</", "<\\/")
    t, d = sp.esc(title), sp.esc(description)
    return f"""<!doctype html>
<html lang="{lang}">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{t}</title>
    <meta name="description" content="{d}">
    <link rel="canonical" href="{url}">{head}
    <meta property="og:type" content="{og_type}">
    <meta property="og:site_name" content="AI Visual Prompt Cookbook">
    <meta property="og:title" content="{t}">
    <meta property="og:description" content="{d}">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{image}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:site" content="@VigoCreativeAI">
    <link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
    <link rel="apple-touch-icon" href="{up}favicon-180.png">
    <script>
      try {{
        document.documentElement.dataset.theme = localStorage.getItem("cookbook-theme") || "dark";
      }} catch {{
        document.documentElement.dataset.theme = "dark";
      }}
    </script>
    <link rel="stylesheet" href="{up}style-page.css?v=8">
    <script type="application/ld+json">
{ld_text}
    </script>
  </head>
  <body>
    <main class="sp-shell">
{body}
    </main>
    {sp.ANALYTICS}
  </body>
</html>
"""


def zh_page(styles: list[dict[str, Any]], categories: list[str], zh: dict[str, str]) -> str:
    count = len(styles)
    title = f"AI 绘图提示词大全：{count} 种海报与视觉风格（Nano Banana Pro、GPT Image 2）"
    description = f"{count} 种可复用的 AI 图像风格提示词，附中文说明和预览图。复制一份 style.json，粘贴到 Gemini、ChatGPT，换上自己的主体和文字即可出图。免费，可商用。"
    sections, jumps = [], []
    for category in categories:
        members = [s for s in styles if s["category"] == category]
        name, intro = ZH_CATEGORIES.get(category, (category, ""))
        anchor = sp.HUBS["categories"][category]["slug"]
        jumps.append(f'<a href="#{anchor}">{sp.esc(name)} {len(members)}</a>')
        cards = "\n".join(
            f"""          <a class="related-card" href="../styles/{sp.esc(s['slug'])}/">
            <img src="../../assets/cards/{sp.esc(s['slug'])}.webp" alt="{sp.esc(s['name'])}：{sp.esc(zh.get(s['slug'], name))}" loading="lazy" width="360" height="640">
            <span>{sp.esc(s['name'])}<small>{sp.esc(zh.get(s['slug'], ''))}</small></span>
          </a>"""
            for s in members
        )
        sections.append(f"""      <section class="sp-related" id="{anchor}">
        <h2>{sp.esc(name)}提示词（{len(members)}）</h2>
        <p class="sp-note">{sp.esc(intro)}</p>
        <div class="related-grid hub-grid">
{cards}
        </div>
      </section>""")
    ld = [
        {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": title,
            "description": description,
            "url": ZH_URL,
            "inLanguage": "zh-Hans",
            "isPartOf": {"@type": "WebSite", "name": "AI Visual Prompt Cookbook", "url": EN_URL},
            "mainEntity": {
                "@type": "ItemList",
                "numberOfItems": count,
                "itemListElement": [
                    {"@type": "ListItem", "position": i + 1, "url": sp.page_url(s["slug"]), "name": s["name"]}
                    for i, s in enumerate(styles)
                ],
            },
        },
        faq_ld(ZH_FAQS, "zh-Hans"),
    ]
    body = f"""      <nav class="sp-crumbs" aria-label="面包屑">
        <a href="../" lang="en" hreflang="en">AI Visual Prompt Cookbook</a>
        <span aria-hidden="true">/</span>
        <span aria-current="page">中文</span>
      </nav>

      <header class="sp-hero hub-hero">
        <p class="sp-eyebrow">{count} 种风格 · 复制即用</p>
        <h1>AI 绘图风格提示词库</h1>
        <p class="sp-lede">每种风格都是一份 style.json：版式、配色、字体和质感已经写好，你只需要换主体和文字。粘贴到 Gemini（Nano Banana Pro）或 ChatGPT（GPT Image 2）就能出图。</p>
        <div class="sp-actions">
          <a class="sp-button primary" href="../">打开可搜索的画廊</a>
          <a class="sp-button" href="{sp.REPO_URL}/blob/main/README.zh-CN.md">GitHub 中文说明</a>
          <a class="sp-button" href="{sp.ARCADE_URL}">🕹 Paper Arcade 纸上游戏厅</a>
        </div>
      </header>

      <section class="sp-about">
        <h2>怎么用</h2>
        <ol class="sp-steps">
          <li>打开一种风格，点 <strong>Copy style.json</strong>。</li>
          <li>把整段 JSON 粘贴到 ChatGPT 或 Gemini。</li>
          <li>说明你的主体、标题文字和画幅（16:9 或 9:16），然后生成。</li>
        </ol>
      </section>

      <nav class="sp-hub-links" aria-label="分类">
        <p>{" ".join(jumps)}</p>
      </nav>

{chr(10).join(sections)}

      <section class="sp-faq">
        <h2>常见问题</h2>
{faq_block(ZH_FAQS)}
      </section>

      <footer class="sp-footer">
        由 <a href="{sp.AUTHOR_URL}">{sp.AUTHOR}（@VigoCreativeAI）</a> 策划整理 ·
        <a href="{sp.REPO_URL}">GitHub</a>
      </footer>"""
    return shell(
        lang="zh-Hans", title=title, description=description, url=ZH_URL,
        image=f"{sp.BASE_URL}/assets/og-card.jpg", up="../", ld=ld, body=body, head=hreflang(),
    )


def hreflang() -> str:
    return f"""
    <link rel="alternate" hreflang="en" href="{EN_URL}">
    <link rel="alternate" hreflang="zh-Hans" href="{ZH_URL}">
    <link rel="alternate" hreflang="x-default" href="{EN_URL}">"""


def guide_page(styles: list[dict[str, Any]], featured: list[str]) -> str:
    title = "How to Use JSON Prompts in Nano Banana Pro, GPT Image 2 and Midjourney"
    description = "Paste a style.json into Gemini or ChatGPT, change only the variables, and keep one look across a whole set of images. With steps and an example."
    by_slug = {s["slug"]: s for s in styles}
    picks = [by_slug[slug] for slug in featured if slug in by_slug]
    cards = "\n".join(
        f"""          <a class="related-card" href="../../styles/{sp.esc(s['slug'])}/">
            <img src="../../../assets/thumbs/{sp.esc(s['slug'])}-16x9.webp" alt="{sp.esc(sp.title_case(sp.phrase_for(s)))} — {sp.esc(s['name'])}" loading="lazy" width="640" height="360">
            <span>{sp.esc(s['name'])}</span>
          </a>"""
        for s in picks
    )
    example = sp.esc("""SUBJECT = a tired architect with silver hair
LOCATION = a dim concrete studio after midnight
MAIN_TEXT = focus / outlasts / noise.
ASPECT_RATIO = 16:9""")
    ld = [
        {
            "@context": "https://schema.org",
            "@type": "TechArticle",
            "headline": title,
            "description": description,
            "url": GUIDE_URL,
            "inLanguage": "en",
            "image": f"{sp.BASE_URL}/assets/og-card.jpg",
            "author": {"@type": "Person", "name": sp.AUTHOR, "url": sp.AUTHOR_URL},
            "isPartOf": {"@type": "WebSite", "name": "AI Visual Prompt Cookbook", "url": EN_URL},
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "AI Visual Prompt Cookbook", "item": EN_URL},
                {"@type": "ListItem", "position": 2, "name": "JSON prompt guide", "item": GUIDE_URL},
            ],
        },
        faq_ld(GUIDE_FAQS, "en"),
    ]
    body = f"""      <nav class="sp-crumbs" aria-label="Breadcrumb">
        <a href="../../">AI Visual Prompt Cookbook</a>
        <span aria-hidden="true">/</span>
        <span aria-current="page">JSON prompt guide</span>
      </nav>

      <header class="sp-hero hub-hero">
        <p class="sp-eyebrow">Guide</p>
        <h1>How to use JSON prompts for AI images</h1>
        <p class="sp-lede">A JSON prompt keeps the look of an image in fixed fields and the subject in variables. Paste the whole file into Gemini or ChatGPT, change only the variables, and every image in the set shares one style.</p>
      </header>

      <article class="sp-about sp-article">
        <h2>Nano Banana Pro (Gemini)</h2>
        <ol class="sp-steps">
          <li>Open a style and press <strong>Copy style.json</strong>.</li>
          <li>Paste the whole JSON into the Gemini app or Google AI Studio.</li>
          <li>Under it, write your subject, your headline in quotation marks, and the aspect ratio.</li>
          <li>Attach a photo if you want your own product or person in the picture, then generate.</li>
        </ol>
        <p>Google's <a href="https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana">prompting guide</a> lists 16:9 and 9:16 among the supported ratios, allows up to 14 reference images in one prompt, and recommends putting the words you want rendered in quotes.</p>

        <h2>GPT Image 2 (ChatGPT)</h2>
        <p>Paste the same file into ChatGPT and state your values in one message. Ask for one image at a time when the headline matters, and check the spelling before you move on to the next variation.</p>

        <h2>Midjourney and other text-only tools</h2>
        <p>These expect a plain sentence, not a file. Use the <strong>Copy text prompt</strong> button in the <a href="../../">gallery</a>, which fills in an example case and gives you normal text, or take one from the <a href="{sp.REPO_URL}/tree/main/docs/copy-prompts">copy prompt library</a>.</p>

        <h2>What a style.json contains</h2>
        <ul>
          <li><code>prompt_template</code>: the full prompt with blanks such as <code>{{SUBJECT}}</code> and <code>{{MAIN_TEXT}}</code></li>
          <li><code>environment_variables</code>: what each blank means</li>
          <li><code>style_fidelity_anchors</code>: the traits that must stay visible</li>
          <li><code>source_content_to_avoid</code> and <code>negative_prompt</code>: what to keep out</li>
          <li><code>examples</code>: finished sets of values you can copy and edit</li>
        </ul>
        <p>A set of values for the <a href="../../styles/mono-noir-type-portrait-poster-style/">Mono Noir Type Portrait Poster</a> looks like this:</p>
        <pre class="sp-pre">{example}</pre>

        <h2>What JSON does not do</h2>
        <p>The brackets are not a quality switch. <a href="https://chasejarvis.com/blog/does-json-prompting-actually-work-tested-with-nano-banana/">One side-by-side test</a> in Nano Banana Pro got essentially the same picture from a JSON prompt and from its plain-language version. The benefit is practical: the style is written once, so you can reuse it, compare two versions and hand it to someone else without rewriting anything.</p>
      </article>

      <section class="sp-related">
        <h2>Styles to try first</h2>
        <div class="related-grid">
{cards}
        </div>
        <p><a href="../../">Browse all {len(styles)} styles →</a></p>
      </section>

      <section class="sp-faq">
        <h2>FAQ</h2>
{faq_block(GUIDE_FAQS)}
      </section>

      <footer class="sp-footer">
        Curated by <a href="{sp.AUTHOR_URL}">{sp.AUTHOR} (@VigoCreativeAI)</a> ·
        <a href="{sp.REPO_URL}">AI Visual Prompt Cookbook on GitHub</a>
      </footer>"""
    return shell(
        lang="en", title=title, description=description, url=GUIDE_URL,
        image=f"{sp.BASE_URL}/assets/og-card.jpg", up="../../", ld=ld, body=body, og_type="article",
    )


def write_content_pages(site_dir: Path, styles: list[dict[str, Any]], categories: list[str], featured: list[str]) -> None:
    catalog = json.loads((sp.DATA_DIR / "catalog.json").read_text(encoding="utf-8"))
    zh = {e["slug"]: e.get("summary_i18n", {}).get("zh-CN", "") for e in catalog["styles"]}
    for path, text in (
        (site_dir / "zh" / "index.html", zh_page(styles, categories, zh)),
        (site_dir / "guides" / "json-prompts" / "index.html", guide_page(styles, featured)),
    ):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
