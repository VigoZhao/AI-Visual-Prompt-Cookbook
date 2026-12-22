#!/usr/bin/env python3
"""Build the local static MVP for the style browser."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

import seo_pages
from search_terms import FAMILY_OVERRIDES, QUICK_TAGS, ZH_TERMS


ROOT = Path(__file__).resolve().parents[1]
STYLES_DIR = ROOT / "styles"
CATALOG_DATA = ROOT / "data" / "catalog.json"
SITE_DIR = ROOT / "site"
OUTPUT = SITE_DIR / "styles-data.js"
DETAIL_OUTPUT = SITE_DIR / "styles-detail.json"
SAMPLES_DIR = ROOT / "assets" / "samples"

SWITCHABLE_ASPECT_RATIOS = ("16:9", "9:16", "4:5", "5:4")
RATIO_RE = re.compile(r"\b(\d+:\d+)\b")
# Whole word plus common endings, so "print" matches "printed" but "tea" does not match "teaser".
TAG_SUFFIX = r"(?:s|es|ed|ing|able|ables|e)?\b"
VARIANT_RE = re.compile(r"^(?P<base>.+)-(?:set|part)-\d+$")

# The gallery loads in two steps so the first screen is fast:
#   styles-data.js     what the cards, filters and tag counts need (render-blocking, small)
#   styles-detail.json what search and the detail drawer add (fetched right after first render)
# Each style's full style.json is not embedded at all; site/app.js fetches
# ../styles/<slug>/style.json when a style is opened or copied. Paths that can be
# rebuilt from the slug are left out too (see expandStyle in site/app.js).
CARD_FIELDS = ("name", "slug", "category", "description", "tags", "family")
DETAIL_FIELDS = ("summary", "anchors", "variables", "aspectRatios", "similar")

GALLERY_CATEGORIES = (
    "Photo + Doodle",
    "Zine + Collage",
    "Type Posters",
    "Travel + City",
    "Editorial + Minimal",
    "Product + Campaign",
)


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return data


def read_catalog_order() -> tuple[list[str], dict[str, str], list[str]]:
    """Gallery order, short descriptions and Featured slugs from data/catalog.json (also the README source)."""
    data = load_json(CATALOG_DATA)
    order: list[str] = []
    descriptions: dict[str, str] = {}
    for entry in data.get("styles", []):
        order.append(entry["slug"])
        descriptions[entry["slug"]] = re.sub(r"\s+", " ", entry.get("summary", "")).strip()
    featured = [entry["slug"] for entry in data.get("featured", [])]
    return order, descriptions, featured


def first_text_list(items: Any, limit: int) -> list[str]:
    if not isinstance(items, list):
        return []
    result: list[str] = []
    for item in items:
        if isinstance(item, str) and item.strip():
            result.append(item.strip())
        if len(result) == limit:
            break
    return result


def aspect_ratios_for(data: dict[str, Any]) -> list[str]:
    env = data.get("environment_variables")
    text = ""
    if isinstance(env, dict) and isinstance(env.get("ASPECT_RATIO"), str):
        text = env["ASPECT_RATIO"]
    found: list[str] = []
    for ratio in RATIO_RE.findall(text):
        if ratio in SWITCHABLE_ASPECT_RATIOS and ratio not in found:
            found.append(ratio)
    return found or ["16:9", "9:16"]


def category_for(slug: str, data: dict[str, Any]) -> str:
    category = data.get("category")
    if category not in GALLERY_CATEGORIES:
        raise ValueError(
            f"{slug}: style.json category must be one of {list(GALLERY_CATEGORIES)}, got {category!r}"
        )
    return category


def tags_for(slug: str, name: str, summary: str) -> list[str]:
    haystack = f"{name} {summary} {slug.replace('-', ' ')}".lower()
    return [
        label
        for label, terms in QUICK_TAGS
        if any(re.search(r"\b" + re.escape(term) + TAG_SUFFIX, haystack) for term in terms)
    ]


def samples_for(slug: str, case_count: int) -> list[dict[str, Any]]:
    """Per-case images imported by scripts/import-samples.py, keyed by example index."""
    samples = []
    for index in range(case_count):
        stem = f"{index + 1:02d}"
        img16 = SAMPLES_DIR / slug / f"{stem}-16x9.webp"
        img9 = SAMPLES_DIR / slug / f"{stem}-9x16.webp"
        if img16.exists() and img9.exists():
            samples.append(
                {
                    "index": index,
                    "img16": f"../assets/samples/{slug}/{stem}-16x9.webp",
                    "img9": f"../assets/samples/{slug}/{stem}-9x16.webp",
                }
            )
    return samples


def family_key(slug: str, slugs: set[str]) -> str:
    if slug in FAMILY_OVERRIDES:
        return FAMILY_OVERRIDES[slug]
    match = VARIANT_RE.match(slug)
    return match.group("base") if match else slug


def assign_families(styles: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Group variant sets; returns {key: {name, members}} for families with 2+ members."""
    slugs = {s["slug"] for s in styles}
    groups: dict[str, list[dict[str, Any]]] = {}
    for style in styles:
        groups.setdefault(family_key(style["slug"], slugs), []).append(style)
    families = {}
    for key, members in groups.items():
        if len(members) < 2:
            continue
        # Name the family after its base style if published, else its oldest member.
        base = next((m for m in members if m["slug"] == key), members[-1])
        families[key] = {"name": base["name"], "members": [m["slug"] for m in members]}
        for member in members:
            member["family"] = key
    return families


def assign_similar(styles: list[dict[str, Any]], limit: int = 6) -> None:
    """Rank other styles by shared quick tags (+ same category); skip own family."""
    for style in styles:
        own_family = style.get("family")
        scored = []
        for position, other in enumerate(styles):
            if other["slug"] == style["slug"] or (own_family and other.get("family") == own_family):
                continue
            score = 2 * len(set(style["tags"]) & set(other["tags"])) + (other["category"] == style["category"])
            if score:
                scored.append((-score, position, other["slug"]))
        # One pick per family so a multi-set family does not fill the row.
        picked, families_used = [], set()
        by_slug = {s["slug"]: s for s in styles}
        for _, _, slug in sorted(scored):
            fam = by_slug[slug].get("family")
            if fam and fam in families_used:
                continue
            families_used.add(fam)
            picked.append(slug)
            if len(picked) == limit:
                break
        style["similar"] = picked


def compact_json(value: Any) -> str:
    """One line per style: small to download, and git diffs stay readable."""
    if isinstance(value, dict) and "styles" in value:
        head = {key: item for key, item in value.items() if key != "styles"}
        styles = value["styles"]
        if isinstance(styles, dict):
            rows = [json.dumps(slug, ensure_ascii=False) + ":" + _dumps(item) for slug, item in styles.items()]
            body = "{\n" + ",\n".join(rows) + "\n}"
        else:
            body = "[\n" + ",\n".join(_dumps(item) for item in styles) + "\n]"
        return _dumps(head)[:-1] + (',' if head else '') + '"styles":' + body + "}"
    return _dumps(value)


def _dumps(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def build() -> None:
    catalog_order, catalog_descriptions, featured_slugs = read_catalog_order()
    style_paths = {path.parent.name: path for path in STYLES_DIR.glob("*/style.json")}
    ordered_slugs = [slug for slug in catalog_order if slug in style_paths]
    ordered_slugs.extend(sorted(slug for slug in style_paths if slug not in ordered_slugs))

    styles: list[dict[str, Any]] = []
    for slug in ordered_slugs:
        json_text = style_paths[slug].read_text(encoding="utf-8")
        data = load_json(style_paths[slug])
        name = str(data.get("style_name", slug)).strip()
        summary = str(data.get("style_summary", "")).strip()
        env = data.get("environment_variables")
        variables = list(env.keys()) if isinstance(env, dict) else []

        styles.append(
            {
                "name": name,
                "slug": slug,
                "category": category_for(slug, data),
                "description": catalog_descriptions.get(slug) or summary,
                "summary": summary,
                "preview16": f"../styles/{slug}/preview-16x9.jpg",
                "preview9": f"../styles/{slug}/preview-9x16.jpg",
                "thumb16": f"../assets/thumbs/{slug}-16x9.webp",
                "samples": samples_for(slug, len(data.get("examples") or [])),
                "tags": tags_for(slug, name, summary),
                "styleJson": f"../styles/{slug}/style.json",
                "copyPromptDoc": f"../docs/copy-prompts/{slug}.md",
                "folder": f"../styles/{slug}/",
                "anchors": first_text_list(data.get("style_fidelity_anchors"), 6),
                "variables": variables,
                "aspectRatios": aspect_ratios_for(data),
                "jsonText": json_text,
            }
        )

    families = assign_families(styles)
    assign_similar(styles)
    used_categories = {style["category"] for style in styles}
    payload = {
        "styleCount": len(styles),
        "categories": [category for category in GALLERY_CATEGORIES if category in used_categories],
        "quickTags": [label for label, _ in QUICK_TAGS if any(label in s["tags"] for s in styles)],
        "zhTerms": ZH_TERMS,
        "families": families,
        "featured": [slug for slug in featured_slugs if slug in style_paths],
        "styles": styles,
    }
    SITE_DIR.mkdir(exist_ok=True)
    detail = {
        "zhTerms": payload["zhTerms"],
        "styles": {style["slug"]: {key: style[key] for key in DETAIL_FIELDS} for style in styles},
    }
    detail_text = compact_json(detail) + "\n"
    DETAIL_OUTPUT.write_text(detail_text, encoding="utf-8")
    detail_digest = hashlib.sha1(detail_text.encode("utf-8")).hexdigest()[:10]
    cards = []
    for style in styles:
        card = {key: style[key] for key in CARD_FIELDS if style.get(key)}
        card["samples"] = [sample["index"] for sample in style["samples"]]
        cards.append(card)
    index_payload = {key: value for key, value in payload.items() if key not in ("zhTerms", "styles")}
    index_payload["detailUrl"] = f"styles-detail.json?v={detail_digest}"
    index_payload["styles"] = cards
    OUTPUT.write_text(
        "window.COOKBOOK_STYLES = " + compact_json(index_payload) + ";\n",
        encoding="utf-8",
    )
    # Cache-bust the data file and keep the hand-written style counts in index.html current.
    digest = hashlib.sha1(OUTPUT.read_bytes()).hexdigest()[:10]
    app_digest = hashlib.sha1((SITE_DIR / "app.js").read_bytes()).hexdigest()[:10]
    index_html = SITE_DIR / "index.html"
    text = re.sub(r"styles-data\.js\?v=[^\"]+", f"styles-data.js?v={digest}", index_html.read_text(encoding="utf-8"))
    text = re.sub(r"app\.js\?v=[^\"]+", f"app.js?v={app_digest}", text)
    text = re.sub(r"(Browse )\d+( (?:plug-and-play|reusable))", rf"\g<1>{len(styles)}\2", text)
    text = re.sub(r"(Cookbook — )\d+\+?( )", rf"\g<1>{len(styles)}\2", text)
    index_html.write_text(text, encoding="utf-8")
    seo_pages.build_all(ROOT, SITE_DIR, styles, payload["categories"], payload["featured"], families)
    print(f"PASS: wrote {OUTPUT.relative_to(ROOT)} and {DETAIL_OUTPUT.relative_to(ROOT)} with {len(styles)} styles")
    print(f"PASS: wrote {len(styles)} style pages, sitemap.xml and llms.txt")


if __name__ == "__main__":
    build()
