"""Static, crawlable outputs for the style browser.

Called by build-pages-mvp.py. Writes one HTML page per style under
site/styles/<slug>/, plus sitemap.xml, llms.txt and the static parts of
site/index.html (featured cards, about text, FAQ, plain-link style index).
Everything here is derived from the same style
list as site/styles-data.js, so it stays in sync on every build.
"""

from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path
from typing import Any

from image_size import jpeg_size

BASE_URL = "https://prompts.vigocreativeai.com"
REPO_URL = "https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook"
ARCADE_URL = "https://visualos.vigocreativeai.com/"
# style.json content is CC BY 4.0; the MIT LICENSE file covers code and docs (see README "License").
PROMPT_LICENSE_URL = "https://creativecommons.org/licenses/by/4.0/"
AUTHOR = "Vigo Zhao"
AUTHOR_URL = "https://x.com/VigoCreativeAI"
MODELS = "Nano Banana Pro, GPT Image 2, Midjourney"
DATA_DIR = Path(__file__).resolve().parents[1] / "data"
STYLES_DIR = Path(__file__).resolve().parents[1] / "styles"


def _load(name: str) -> dict[str, Any]:
    return json.loads((DATA_DIR / name).read_text(encoding="utf-8"))


# Search phrase per style (data/seo-phrases.json) and hub page copy (data/seo-hubs.json).
PHRASES: dict[str, str] = {k: v for k, v in _load("seo-phrases.json").items() if not k.startswith("_")}
HUBS: dict[str, Any] = _load("seo-hubs.json")
# Simplified Chinese one-line summaries (data/catalog.json "summary_i18n"."zh-CN"), shown under
# the English lede on each style page. Optional: a style without one just has no Chinese line.
ZH_SUMMARIES: dict[str, str] = {
    entry["slug"]: entry["summary_i18n"]["zh-CN"].strip()
    for entry in _load("catalog.json").get("styles", [])
    if entry.get("summary_i18n", {}).get("zh-CN", "").strip()
}


# Dates from data/catalog.json (written by publish-style.py), shown on style pages and in sitemap.xml.
PUBLISHED: dict[str, str] = {}
MODIFIED: dict[str, str] = {}
for _entry in _load("catalog.json").get("styles", []):
    if _entry.get("published"):
        PUBLISHED[_entry["slug"]] = _entry["published"]
        MODIFIED[_entry["slug"]] = _entry.get("updated") or _entry["published"]


def phrase_for(style: dict[str, Any]) -> str:
    phrase = PHRASES.get(style["slug"])
    if not phrase:
        raise ValueError(f"{style['slug']}: add a search phrase to data/seo-phrases.json")
    return phrase


def title_case(text: str) -> str:
    small = {"and", "or", "of", "on", "with", "to", "a", "the", "in"}
    out = []
    for i, word in enumerate(text.split()):
        if word in {"3d", "2d", "y2k", "psa", "hud", "cjk", "k-pop"}:
            out.append(word.upper() if word != "k-pop" else "K-Pop")
        elif i and word in small:
            out.append(word)
        else:
            out.append("-".join(part[:1].upper() + part[1:] for part in word.split("-")))
    return " ".join(out)


def category_hub_url(category: str) -> str:
    return f"{BASE_URL}/site/category/{HUBS['categories'][category]['slug']}/"


def tag_hub_url(tag: str) -> str:
    return f"{BASE_URL}/site/tag/{HUBS['tags'][tag]['slug']}/"


def style_title(style: dict[str, Any]) -> str:
    """Search phrase first, invented style name last."""
    phrase = title_case(phrase_for(style))
    name = re.sub(r"\s+Style$", "", style["name"])
    if set(phrase_for(style).split()) <= set(name.lower().replace("-", " ").split()) | {"-"}:
        return f"{name} AI Prompt (JSON)"
    full = f"{phrase} AI Prompt — {name}"
    # Keep titles inside Google's ~65-character display; the style name stays in the H1.
    return full if len(full) <= 65 else f"{phrase} AI Prompt (JSON)"

# Cloudflare Web Analytics beacon for prompts.vigocreativeai.com (the token is public by design).
ANALYTICS = (
    "<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
    "data-cf-beacon='{\"token\": \"8aeae43b7eea4bf991a493b61ca89f1a\"}'></script><!-- End Cloudflare Web Analytics -->"
)


esc = html.escape
DANGLING_WORDS = {"a", "an", "the", "and", "or", "of", "on", "in", "with", "to", "for", "from", "by", "at", "as", "one", "its"}
ANCHOR_TAG = re.compile(r"^\[[A-Z]+\]\s*")


def meta_description(text: str, limit: int = 155) -> str:
    """Whole sentences or clauses that fit in a search result, never cut mid-phrase with "…"."""
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= limit:
        return text
    head = text[:limit]
    for pattern, shortest in ((r"[.!?](?=\s)", 60), (r"[;:](?=\s)|\s[—–-](?=\s)", 70), (r",(?=\s)", 60)):
        ends = [m.start() for m in re.finditer(pattern, head) if m.start() >= shortest]
        if ends:
            return head[: ends[-1]].rstrip(" ,;:—–-.") + "."
    words = head.rsplit(" ", 1)[0].split()
    while words and words[-1].lower().strip(",;:") in DANGLING_WORDS:
        words.pop()
    return " ".join(words).rstrip(",;:—–-") + "."


def with_suffix(description: str, suffixes: tuple[str, ...], limit: int = 155) -> str:
    """Add the first suffix that still fits."""
    for suffix in suffixes:
        if len(description) + 1 + len(suffix) <= limit:
            return f"{description} {suffix}"
    return description


def page_url(slug: str) -> str:
    return f"{BASE_URL}/site/styles/{slug}/"


def label_for(key: str) -> str:
    return key.replace("_", " ").lower()


def json_ld(style: dict[str, Any]) -> str:
    url = page_url(style["slug"])
    data = [
        {
            "@context": "https://schema.org",
            "@type": "CreativeWork",
            "name": f"{style['name']} — AI image style prompt",
            "description": style["description"],
            "url": url,
            "image": [
                f"{BASE_URL}/styles/{style['slug']}/preview-16x9.jpg",
                f"{BASE_URL}/styles/{style['slug']}/preview-9x16.jpg",
            ],
            "genre": style["category"],
            "keywords": f"{phrase_for(style)} prompt, {style['name']}, {style['category']}, AI image prompt, style.json, {MODELS}",
            "encodingFormat": "application/json",
            "author": {"@type": "Person", "name": AUTHOR, "url": AUTHOR_URL},
            "isPartOf": {"@type": "Collection", "name": "AI Visual Prompt Cookbook", "url": f"{BASE_URL}/site/"},
            "license": PROMPT_LICENSE_URL,
            **({"datePublished": PUBLISHED[style["slug"]], "dateModified": MODIFIED[style["slug"]]} if style["slug"] in PUBLISHED else {}),
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "AI Visual Prompt Cookbook", "item": f"{BASE_URL}/site/"},
                {"@type": "ListItem", "position": 2, "name": style["category"], "item": category_hub_url(style["category"])},
                {"@type": "ListItem", "position": 3, "name": style["name"], "item": url},
            ],
        },
    ]
    # "</" inside a script block would end it early.
    return json.dumps(data, ensure_ascii=False, indent=2).replace("</", "<\\/")


def related_for(style: dict[str, Any], styles: list[dict[str, Any]], limit: int = 6) -> list[dict[str, Any]]:
    """Other sets of the same family first, then the precomputed similar styles."""
    by_slug = {s["slug"]: s for s in styles}
    family = [s for s in styles if style.get("family") and s.get("family") == style["family"] and s["slug"] != style["slug"]]
    similar = [by_slug[slug] for slug in style.get("similar", []) if slug in by_slug]
    return (family + similar)[:limit]


def case_label(name: str) -> str:
    if re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)+", name):
        return " ".join(part.capitalize() for part in name.split("-"))
    return name


def samples_block(style: dict[str, Any]) -> str:
    samples = style.get("samples") or []
    if len(samples) < 2:
        return ""
    examples = json.loads(style["jsonText"]).get("examples") or []
    figures = []
    for sample in samples:
        item = examples[sample["index"]] if sample["index"] < len(examples) else {}
        label = case_label(str(item.get("case_name") or f"Example {sample['index'] + 1}"))
        src = "../../" + sample["img16"]  # data paths are relative to site/
        figures.append(
            f"""          <figure>
            <img src="{esc(src)}" alt="{esc(style['name'])} — example: {esc(label)}" loading="lazy" width="800" height="450">
            <figcaption>{esc(label)}</figcaption>
          </figure>"""
        )
    return f"""
      <section class="sp-cases" aria-label="Example cases">
        <h2>{len(samples)} example cases</h2>
        <p>Same style.json, different subjects. Each case's values are in the <code>examples</code> section of the JSON.</p>
        <div class="sp-case-grid">
{chr(10).join(figures)}
        </div>
      </section>
"""


def preview_size(slug: str, ratio: str) -> str:
    """width/height attributes, so the browser reserves the space before the image loads."""
    width, height = jpeg_size(STYLES_DIR / slug / f"preview-{ratio}.jpg")
    return f'width="{width}" height="{height}"'


def style_page(style: dict[str, Any], styles: list[dict[str, Any]]) -> str:
    slug = style["slug"]
    name = style["name"]
    title = style_title(style)
    phrase = title_case(phrase_for(style))
    hub = HUBS["categories"][style["category"]]["slug"]
    description = with_suffix(
        meta_description(style["description"]),
        (f"Free style.json for {MODELS}.", "Free style.json prompt.", "Free JSON prompt."),
    )
    url = page_url(slug)
    og_image = f"{BASE_URL}/styles/{slug}/preview-16x9.jpg"

    dates = ""
    if slug in PUBLISHED:
        dates = f'Published <time datetime="{PUBLISHED[slug]}">{PUBLISHED[slug]}</time>'
        if MODIFIED[slug] != PUBLISHED[slug]:
            dates += f' · Updated <time datetime="{MODIFIED[slug]}">{MODIFIED[slug]}</time>'
        dates = f'\n        <p class="sp-dates">{dates}</p>'
    size16, size9 = (preview_size(slug, ratio) for ratio in ("16x9", "9x16"))

    zh = ZH_SUMMARIES.get(slug)
    zh_lede = f'\n        <p class="sp-lede-zh" lang="zh-Hans"><span class="sp-lang-tag">中文</span>{esc(zh)}</p>' if zh else ""
    anchors = "\n".join(f"          <li>{esc(ANCHOR_TAG.sub('', a))}</li>" for a in style["anchors"])
    variables = "".join(f"<li><code>{esc(v)}</code> <span>{esc(label_for(v))}</span></li>" for v in style["variables"])
    related = "\n".join(
        f"""        <a class="related-card" href="../{esc(r['slug'])}/">
          <img src="../../../assets/thumbs/{esc(r['slug'])}-16x9.webp" alt="{esc(r['name'])} style preview" loading="lazy" width="640" height="360">
          <span>{esc(r['name'])}</span>
        </a>"""
        for r in related_for(style, styles)
    )

    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(description)}">
    <link rel="canonical" href="{url}">
    <meta property="og:type" content="article">
    <meta property="og:site_name" content="AI Visual Prompt Cookbook">
    <meta property="og:title" content="{esc(title)}">
    <meta property="og:description" content="{esc(description)}">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{og_image}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{esc(title)}">
    <meta name="twitter:description" content="{esc(description)}">
    <meta name="twitter:image" content="{og_image}">
    <meta name="twitter:site" content="@VigoCreativeAI">
    <link rel="icon" href="../../favicon.svg" type="image/svg+xml">
    <link rel="apple-touch-icon" href="../../favicon-180.png">
    <script>
      try {{
        document.documentElement.dataset.theme = localStorage.getItem("cookbook-theme") || "dark";
      }} catch {{
        document.documentElement.dataset.theme = "dark";
      }}
    </script>
    <link rel="stylesheet" href="../../style-page.css?v=8">
    <script type="application/ld+json">
{json_ld(style)}
    </script>
  </head>
  <body>
    <main class="sp-shell">
      <nav class="sp-crumbs" aria-label="Breadcrumb">
        <a href="../../">AI Visual Prompt Cookbook</a>
        <span aria-hidden="true">/</span>
        <a href="../../category/{esc(hub)}/">{esc(style['category'])}</a>
        <span aria-hidden="true">/</span>
        <span aria-current="page">{esc(name)}</span>
      </nav>

      <header class="sp-hero">
        <p class="sp-eyebrow"><a href="../../category/{esc(hub)}/">{esc(style['category'])}</a> · AI image style prompt</p>
        <h1>{esc(name)}<span class="sp-h1-sub">{esc(phrase)} prompt</span></h1>
        <p class="sp-lede">{esc(style['description'])}</p>{zh_lede}
        <div class="sp-actions">
          <button class="sp-button primary" type="button" data-copy-json>Copy style.json</button>
          <a class="sp-button" href="{REPO_URL}" title="Star the repo to get new style drops">★ Star on GitHub</a>
          <a class="sp-button" href="../../#{esc(slug)}">Open in gallery</a>
          <a class="sp-button" href="{ARCADE_URL}#{esc(slug)}" title="See this style on its own machine in the Paper Arcade">🕹 Paper Arcade</a>
          <a class="sp-button" href="{REPO_URL}/tree/main/styles/{esc(slug)}">View on GitHub</a>
        </div>{dates}
      </header>

      <section class="sp-previews" aria-label="Example images">
        <figure class="wide">
          <img src="../../../styles/{esc(slug)}/preview-16x9.jpg" alt="{esc(name)} — example AI image, 16:9" {size16} fetchpriority="high">
          <figcaption>16:9 example</figcaption>
        </figure>
        <figure class="tall">
          <img src="../../../styles/{esc(slug)}/preview-9x16.jpg" alt="{esc(name)} — example AI image, 9:16" {size9} loading="lazy">
          <figcaption>9:16 example</figcaption>
        </figure>
      </section>

{samples_block(style)}
      <div class="sp-columns">
        <section>
          <h2>What this style does</h2>
          <p>{esc(style['summary'])}</p>
          <h2>Signature traits</h2>
          <ul class="sp-anchors">
{anchors}
          </ul>
{tag_links(style)}
        </section>
        <aside>
          <h2>How to use</h2>
          <p class="sp-note"><a href="../../guides/json-prompts/">Full guide to JSON prompts →</a></p>
          <ol class="sp-steps">
            <li>Copy the <code>style.json</code> below.</li>
            <li>Paste it into ChatGPT, Gemini or Claude, or any LLM image workflow ({esc(MODELS)}).</li>
            <li>Swap the variables for your own subject and generate.</li>
          </ol>
          <h2>Variables</h2>
          <ul class="sp-vars">{variables}</ul>
        </aside>
      </div>

      <section class="sp-json">
        <div class="sp-json-head">
          <h2>style.json</h2>
          <button class="sp-button primary" type="button" data-copy-json>Copy</button>
        </div>
        <pre id="styleJson">{esc(style['jsonText'].rstrip())}</pre>
      </section>

      <section class="sp-related">
        <h2>Similar styles</h2>
        <div class="related-grid">
{related}
        </div>
        <p><a href="../../">Browse all {len(styles)} styles →</a></p>
      </section>

      <footer class="sp-footer">
        Curated by <a href="{AUTHOR_URL}">{AUTHOR} (@VigoCreativeAI)</a> ·
        <a href="{REPO_URL}">AI Visual Prompt Cookbook on GitHub</a> ·
        <a href="{ARCADE_URL}">Paper Arcade, the playable version</a>
      </footer>
    </main>
    <div class="sp-toast" id="toast" role="status" aria-live="polite"></div>
    <script>
      document.querySelectorAll("[data-copy-json]").forEach((button) => {{
        button.addEventListener("click", async () => {{
          const text = document.getElementById("styleJson").textContent;
          let ok = false;
          try {{ await navigator.clipboard.writeText(text); ok = true; }} catch {{}}
          const toast = document.getElementById("toast");
          toast.textContent = ok ? "Copied style.json" : "Copy failed. Select the JSON and copy it manually.";
          toast.classList.add("show");
          setTimeout(() => toast.classList.remove("show"), 1800);
        }});
      }});
    </script>
    {ANALYTICS}
  </body>
</html>
"""


def tag_links(style: dict[str, Any]) -> str:
    tags = [t for t in style.get("tags", []) if t in HUBS["tags"]]
    if not tags:
        return ""
    links = " ".join(
        f'<a href="../../tag/{esc(HUBS["tags"][t]["slug"])}/">{esc(t)}</a>' for t in tags
    )
    return f'          <p class="sp-tags">More like this: {links}</p>'


def hub_members(styles: list[dict[str, Any]], kind: str, key: str) -> list[dict[str, Any]]:
    if kind == "category":
        return [s for s in styles if s["category"] == key]
    return [s for s in styles if key in s.get("tags", [])]


def hub_page(kind: str, key: str, hub: dict[str, Any], styles: list[dict[str, Any]]) -> str:
    members = hub_members(styles, kind, key)
    url = f"{BASE_URL}/site/{kind}/{hub['slug']}/"
    title = hub["title"]
    description = with_suffix(
        meta_description(f"{len(members)} {hub['h1'][0].lower()}{hub['h1'][1:]}. {hub['intro']}"),
        (f"Free style.json files for {MODELS}.", "Free style.json files."),
    )
    og_image = f"{BASE_URL}/styles/{members[0]['slug']}/preview-16x9.jpg"
    # First sentence on top, the rest below the grid, so phones show images on the first screen.
    lede, _, more = hub["intro"].partition(". ")
    lede = lede.rstrip(".") + "."
    about = f"""
      <section class="sp-about">
        <h2>About these prompts</h2>
        <p>{esc(more)}</p>
      </section>
""" if more else ""
    faqs = hub["faqs"] + [HUBS["shared_faq"]]
    cards = "\n".join(
        f"""        <a class="related-card" href="../../styles/{esc(s['slug'])}/">
          <img src="../../../assets/cards/{esc(s['slug'])}.webp" alt="{esc(title_case(phrase_for(s)))} — {esc(s['name'])}" loading="lazy" width="360" height="640">
          <span>{esc(s['name'])}<small>{esc(phrase_for(s))}</small></span>
        </a>"""
        for s in members
    )
    others_cat = " ".join(
        f'<a href="../../category/{esc(h["slug"])}/">{esc(k)}</a>'
        for k, h in HUBS["categories"].items()
        if not (kind == "category" and k == key)
    )
    others_tag = " ".join(
        f'<a href="../../tag/{esc(h["slug"])}/">{esc(k)}</a>'
        for k, h in HUBS["tags"].items()
        if not (kind == "tag" and k == key)
    )
    faq_html = "\n".join(
        f"""        <details>
          <summary>{esc(q)}</summary>
          <p>{esc(a)}</p>
        </details>"""
        for q, a in faqs
    )
    ld = [
        {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": title,
            "description": hub["intro"],
            "url": url,
            "isPartOf": {"@type": "WebSite", "name": "AI Visual Prompt Cookbook", "url": f"{BASE_URL}/site/"},
            "mainEntity": {
                "@type": "ItemList",
                "numberOfItems": len(members),
                "itemListElement": [
                    {"@type": "ListItem", "position": i + 1, "url": page_url(s["slug"]), "name": s["name"]}
                    for i, s in enumerate(members)
                ],
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "AI Visual Prompt Cookbook", "item": f"{BASE_URL}/site/"},
                {"@type": "ListItem", "position": 2, "name": key, "item": url},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs
            ],
        },
    ]
    ld_text = json.dumps(ld, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(description)}">
    <link rel="canonical" href="{url}">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="AI Visual Prompt Cookbook">
    <meta property="og:title" content="{esc(title)}">
    <meta property="og:description" content="{esc(description)}">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{og_image}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{esc(title)}">
    <meta name="twitter:description" content="{esc(description)}">
    <meta name="twitter:image" content="{og_image}">
    <meta name="twitter:site" content="@VigoCreativeAI">
    <link rel="icon" href="../../favicon.svg" type="image/svg+xml">
    <link rel="apple-touch-icon" href="../../favicon-180.png">
    <script>
      try {{
        document.documentElement.dataset.theme = localStorage.getItem("cookbook-theme") || "dark";
      }} catch {{
        document.documentElement.dataset.theme = "dark";
      }}
    </script>
    <link rel="stylesheet" href="../../style-page.css?v=8">
    <script type="application/ld+json">
{ld_text}
    </script>
  </head>
  <body>
    <main class="sp-shell">
      <nav class="sp-crumbs" aria-label="Breadcrumb">
        <a href="../../">AI Visual Prompt Cookbook</a>
        <span aria-hidden="true">/</span>
        <span aria-current="page">{esc(key)}</span>
      </nav>

      <header class="sp-hero hub-hero">
        <p class="sp-eyebrow">{len(members)} styles · copy-paste style.json</p>
        <h1>{esc(hub['h1'])}</h1>
        <p class="sp-lede">{esc(lede)}</p>
        <div class="sp-actions">
          <a class="sp-button primary" href="../../">Browse all {len(styles)} styles</a>
          <a class="sp-button" href="{ARCADE_URL}" title="Walk through every style as a machine in an ink-on-paper arcade">🕹 Paper Arcade</a>
          <a class="sp-button" href="{REPO_URL}" title="Star the repo to get new style drops">★ Star on GitHub</a>
        </div>
      </header>

      <section class="sp-related">
        <h2>{esc(key)} styles</h2>
        <div class="related-grid hub-grid">
{cards}
        </div>
      </section>
{about}
      <section class="sp-faq">
        <h2>FAQ</h2>
{faq_html}
      </section>

      <section class="sp-hub-links">
        <h2>More collections</h2>
        <p>{others_cat}</p>
        <p>{others_tag}</p>
      </section>

      <footer class="sp-footer">
        Curated by <a href="{AUTHOR_URL}">{AUTHOR} (@VigoCreativeAI)</a> ·
        <a href="{REPO_URL}">AI Visual Prompt Cookbook on GitHub</a> ·
        <a href="{ARCADE_URL}">Paper Arcade, the playable version</a>
      </footer>
    </main>
    {ANALYTICS}
  </body>
</html>
"""


def hub_list(styles: list[dict[str, Any]]) -> list[tuple[str, str, dict[str, Any]]]:
    """(kind, key, hub) for every hub that has at least one style."""
    out = []
    for kind, group in (("category", HUBS["categories"]), ("tag", HUBS["tags"])):
        for key, hub in group.items():
            if hub_members(styles, kind, key):
                out.append((kind, key, hub))
    return out


def write_hub_pages(site_dir: Path, styles: list[dict[str, Any]]) -> None:
    for kind in ("category", "tag"):
        kind_dir = site_dir / kind
        if kind_dir.exists():
            shutil.rmtree(kind_dir)
    for kind, key, hub in hub_list(styles):
        out = site_dir / kind / hub["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(hub_page(kind, key, hub, styles), encoding="utf-8")


def write_style_pages(site_dir: Path, styles: list[dict[str, Any]]) -> None:
    pages_dir = site_dir / "styles"
    pages_dir.mkdir(exist_ok=True)
    keep = {s["slug"] for s in styles}
    for child in pages_dir.iterdir():
        if child.is_dir() and child.name not in keep:
            shutil.rmtree(child)
    for style in styles:
        out = pages_dir / style["slug"] / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(style_page(style, styles), encoding="utf-8")


def write_sitemap(root: Path, styles: list[dict[str, Any]]) -> None:
    def newest(members: list[dict[str, Any]]) -> str:
        return max((MODIFIED.get(s["slug"], "") for s in members), default="")

    urls = [
        (f"{BASE_URL}/site/", newest(styles)),
        (f"{BASE_URL}/site/zh/", newest(styles)),
        (f"{BASE_URL}/site/guides/json-prompts/", ""),
    ]
    urls += [
        (f"{BASE_URL}/site/{kind}/{hub['slug']}/", newest(hub_members(styles, kind, key)))
        for kind, key, hub in hub_list(styles)
    ]
    urls += [(page_url(s["slug"]), MODIFIED.get(s["slug"], "")) for s in styles]
    # Both previews of each style, so image search can find them.
    images = {
        page_url(s["slug"]): "".join(
            f"<image:image><image:loc>{BASE_URL}/styles/{esc(s['slug'])}/preview-{ratio}.jpg</image:loc></image:image>"
            for ratio in ("16x9", "9x16")
        )
        for s in styles
    }
    body = "\n".join(
        f"  <url><loc>{esc(url)}</loc>{f'<lastmod>{modified}</lastmod>' if modified else ''}{images.get(url, '')}</url>"
        for url, modified in urls
    )
    (root / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        f"{body}\n</urlset>\n",
        encoding="utf-8",
    )


def write_llms_txt(root: Path, styles: list[dict[str, Any]], categories: list[str]) -> None:
    lines = [
        "# AI Visual Prompt Cookbook",
        "",
        f"> {len(styles)} plug-and-play visual style packs for AI image generation ({MODELS}, ChatGPT, Gemini, Claude).",
        "> Each style is one structured style.json: paste it into an LLM image workflow, replace the variables, keep the look.",
        "",
        f"Curated by {AUTHOR} ({AUTHOR_URL}). Source: {REPO_URL}",
        "",
        "## How to use a style",
        "",
        "1. Pick a style below and open its page, or fetch its raw style.json.",
        "2. Paste the whole JSON into the chat or image workflow.",
        "3. Replace the values in `environment_variables` (subject, headline text, aspect ratio...) and generate.",
        "",
        f"- [Online gallery]({BASE_URL}/site/): searchable previews of every style",
        f"- [How to use JSON prompts]({BASE_URL}/site/guides/json-prompts/): steps for Nano Banana Pro, GPT Image 2 and Midjourney",
        f"- [中文画廊]({BASE_URL}/site/zh/): every style with a Chinese summary",
        f"- [Paper Arcade]({ARCADE_URL}): the same {len(styles)} styles as an interactive ink-on-paper arcade hall, one machine per style, free to use",
        f"- [Catalog]({REPO_URL}/blob/main/docs/CATALOG.md): full list with categories",
        "",
        "## Collections",
        "",
    ]
    for kind, key, hub in hub_list(styles):
        lines.append(f"- [{hub['h1']}]({BASE_URL}/site/{kind}/{hub['slug']}/): {key}")
    lines.append("")
    for category in categories:
        lines += [f"## {category}", ""]
        for s in styles:
            if s["category"] == category:
                lines.append(
                    f"- [{s['name']}]({page_url(s['slug'])}): {meta_description(s['description'], 220)} "
                    f"Raw JSON: {BASE_URL}/styles/{s['slug']}/style.json"
                )
        lines.append("")
    (root / "llms.txt").write_text("\n".join(lines), encoding="utf-8")


def inject_block(text: str, marker: str, body: str) -> str:
    """Replace what is between <!-- marker:START ... --> and <!-- marker:END -->."""
    pattern = rf"(<!-- {re.escape(marker)}:START[^>]*-->\n).*?([ \t]*<!-- {re.escape(marker)}:END -->)"
    text, count = re.subn(pattern, lambda m: f"{m.group(1)}{body}\n{m.group(2)}", text, flags=re.DOTALL)
    if count != 1:
        raise ValueError(f"site/index.html must have the {marker} markers exactly once, found {count}")
    return text


def style_index(styles: list[dict[str, Any]], categories: list[str]) -> str:
    groups = []
    for category in categories:
        links = "\n".join(
            f'            <li><a href="styles/{esc(s["slug"])}/">{esc(s["name"])}</a></li>'
            for s in styles
            if s["category"] == category
        )
        groups.append(
            f"""        <div class="index-group">
          <h3>{esc(category)}</h3>
          <ul>
{links}
          </ul>
        </div>"""
        )
    hub_links = " ".join(
        f'<a href="{kind}/{esc(hub["slug"])}/">{esc(key)}</a>' for kind, key, hub in hub_list(styles)
    )
    groups.insert(0, f'        <p class="index-hubs">Collections: {hub_links}</p>')
    return "\n".join(groups)


def featured_cards(styles: list[dict[str, Any]], featured: list[str], families: dict[str, dict[str, Any]]) -> str:
    """The Featured cards as plain HTML. Keep the markup the same as cardTemplate() in site/app.js."""
    by_slug = {s["slug"]: s for s in styles}
    picks = [by_slug[slug] for slug in featured]
    if not picks:
        # Same fallback as app.js: the newest style of each of the first six families.
        seen: set[str] = set()
        for s in styles:
            key = s.get("family") or s["slug"]
            if key not in seen:
                seen.add(key)
                picks.append(s)
            if len(picks) == 6:
                break
    cards = []
    for i, s in enumerate(picks):
        slug, name = esc(s["slug"]), esc(s["name"])
        badges = ""
        if len(s["samples"]) > 1:
            badges += f'\n            <span class="sample-badge">{len(s["samples"])} examples</span>'
        if s.get("family"):
            badges += f'\n            <span class="family-badge">{len(families[s["family"]]["members"])} sets</span>'
        priority = ' fetchpriority="high"' if i == 0 else ""
        cards.append(
            f"""        <article class="style-card featured" data-slug="{slug}">
          <button class="preview-button" type="button" data-open-detail="{slug}" aria-label="Open {name}">
            <img src="../assets/thumbs/{slug}-16x9.webp" alt="{name} preview" width="640" height="360" loading="eager" decoding="async"{priority}>{badges}
          </button>
          <div class="card-body">
            <span class="category-label">{esc(s["category"])}</span>
            <h3><a class="card-title" href="styles/{slug}/" data-open-detail="{slug}">{name}</a></h3>
            <p class="card-description">{esc(s["description"])}</p>
            <div class="card-actions">
              <button class="action-button primary" type="button" data-copy-json="{slug}" title="For ChatGPT, Gemini or Claude">Copy style.json</button>
              <button class="action-button" type="button" data-copy-filled="{slug}" title="For Midjourney and other image tools">Copy text prompt</button>
            </div>
          </div>
        </article>"""
        )
    return "\n".join(cards)


def home_about(categories: list[str]) -> str:
    home = HUBS["home"]
    paragraphs = "\n".join(f"            <p>{esc(text)}</p>" for text in home["about"])
    start = "\n".join(
        f'              <li><a href="category/{esc(HUBS["categories"][key]["slug"])}/">{esc(key)}</a> {esc(text)}</li>'
        for key, text in home["start"].items()
        if key in categories
    )
    return f"""        <div class="about-grid">
          <div>
{paragraphs}
          </div>
          <div>
            <h3>Where to start</h3>
            <ul>
{start}
            </ul>
          </div>
        </div>"""


def home_faq() -> str:
    faqs = [HUBS["shared_faq"], *HUBS["home"]["faqs"]]
    items = "\n".join(
        f"""          <details>
            <summary>{esc(q)}</summary>
            <p>{esc(a)}</p>
          </details>"""
        for q, a in faqs
    )
    ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs
        ],
    }
    ld_text = json.dumps(ld, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return f"""        <div class="faq-list">
{items}
        </div>
        <script type="application/ld+json">
{ld_text}
        </script>"""


def inject_home(
    index_html: Path,
    styles: list[dict[str, Any]],
    categories: list[str],
    featured: list[str],
    families: dict[str, dict[str, Any]],
) -> None:
    text = index_html.read_text(encoding="utf-8")
    text = inject_block(text, "HOME-FEATURED", featured_cards(styles, featured, families))
    text = inject_block(text, "HOME-ABOUT", home_about(categories))
    text = inject_block(text, "HOME-FAQ", home_faq())
    text = inject_block(text, "STYLE-INDEX", style_index(styles, categories))
    index_html.write_text(text, encoding="utf-8")


def build_all(
    root: Path,
    site_dir: Path,
    styles: list[dict[str, Any]],
    categories: list[str],
    featured: list[str],
    families: dict[str, dict[str, Any]],
) -> None:
    write_style_pages(site_dir, styles)
    write_hub_pages(site_dir, styles)
    # Imported here because content_pages reads constants and helpers from this module.
    import content_pages

    content_pages.write_content_pages(site_dir, styles, categories, featured)
    write_sitemap(root, styles)
    write_llms_txt(root, styles, categories)
    inject_home(site_dir / "index.html", styles, categories, featured, families)
