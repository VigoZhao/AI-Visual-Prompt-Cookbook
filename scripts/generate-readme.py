#!/usr/bin/env python3
"""Generate the style galleries in all six READMEs, docs/STYLE-INDEX.md and docs/CATALOG.md.

Single source of truth:
  - data/catalog.json    gallery order (newest first), short gallery summaries
                         (optionally translated), and the six Featured styles
  - styles/*/style.json  style names and full summaries

This script rewrites, in every README*.md:
  - the region between the BEGIN/END GENERATED: featured markers
  - the region between the BEGIN/END GENERATED: all-styles markers
    (one card per category plus links to the gallery, the style index and the
    catalog. Images are kept few on purpose: GitHub loads all of them.)
and rewrites docs/STYLE-INDEX.md (every style by name) and docs/CATALOG.md
(full descriptions) completely.

Multi-part series (<base>-part-NN / <base>-set-NN, the same rule the online
gallery uses) are folded: one list line for the series in the index, and the parts collapsed under the base style in docs/CATALOG.md.

To publish a new style, add it to the top of "styles" in data/catalog.json
(and to "featured" if it should be featured), then run this script. Never edit
the generated regions by hand: CI regenerates them and fails if they differ.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
STYLES_DIR = ROOT / "styles"
CATALOG_DATA = ROOT / "data" / "catalog.json"
CATALOG_MD = ROOT / "docs" / "CATALOG.md"
INDEX_MD = ROOT / "docs" / "STYLE-INDEX.md"

FEATURED_COUNT = 6
COLUMNS = 3
# Same order as the online gallery (GALLERY_CATEGORIES in scripts/build-pages-mvp.py).
# Each maps to what it is good for, shown on its README card.
CATEGORIES = {
    "Photo + Doodle": "Social snapshots, lifestyle scenes, playful overlays",
    "Zine + Collage": "Fashion posters, music visuals, maximalist layouts",
    "Type Posters": "Big headlines, loud campaign graphics",
    "Travel + City": "Destination posters, street scenes, urban diaries",
    "Editorial + Minimal": "Cleaner compositions, quieter art direction",
    "Product + Campaign": "Launch ads, product heroes, retail graphics",
}
GALLERY_URL = "https://prompts.vigocreativeai.com/site/"
VARIANT_RE = re.compile(r"^(?P<base>.+)-(?P<kind>set|part)-(?P<number>\d+)$")

LANGS: dict[str, dict[str, Any]] = {
    "en": {
        "file": "README.md",
        "gallery": GALLERY_URL,
        "featured_intro": "Six styles to start with. Each one is a single JSON file with two preview images.",
        "all_intro": "**{count} styles in six categories.** See them all with previews and search in the [online gallery]({gallery}), by name in the [style index](docs/STYLE-INDEX.md), or with full descriptions in the [catalog](docs/CATALOG.md).",
        "count": "{n} styles",
        "open": "Open style.json",
        "copy": "Copy Prompt",
        "folder": "Folder",
        "page": "Web page",
    },
    "zh-CN": {
        "file": "README.zh-CN.md",
        "gallery": "https://prompts.vigocreativeai.com/site/zh/",
        "category_url": "https://prompts.vigocreativeai.com/site/zh/#{slug}",
        "featured_intro": "先看这 6 个风格。每个风格都是一个 JSON 文件，配两张预览图。",
        "all_intro": "**6 个分类，共 {count} 个风格**。在[在线画廊]({gallery})里看预览，在[风格目录](docs/STYLE-INDEX.md)里按名称查找，或在[完整目录](docs/CATALOG.md)里看详细描述（目录为英文）。",
        "count": "{n} 个风格",
        "open": "打开 style.json",
        "copy": "复制提示词",
        "folder": "目录",
        "page": "网页",
        "categories": (
            "社交照片、生活场景、俏皮涂鸦",
            "时尚海报、音乐视觉、拼贴排版",
            "大标题、强冲击力的宣传图",
            "目的地海报、街景、城市日记",
            "干净构图、安静的视觉方向",
            "新品广告、产品主图、零售物料",
        ),
    },
    "zh-TW": {
        "file": "README.zh-TW.md",
        "gallery": "https://prompts.vigocreativeai.com/site/",
        "featured_intro": "先看這 6 個風格。每個風格都是一個 JSON 檔案，配兩張預覽圖。",
        "all_intro": "**6 個分類，共 {count} 個風格**。在[線上畫廊]({gallery})裡看預覽和搜尋，在[風格目錄](docs/STYLE-INDEX.md)裡按名稱查找，或在[完整目錄](docs/CATALOG.md)裡看詳細描述（目錄為英文）。",
        "count": "{n} 個風格",
        "open": "打開 style.json",
        "copy": "複製提示詞",
        "folder": "目錄",
        "page": "網頁",
        "categories": (
            "社群照片、生活場景、俏皮塗鴉",
            "時尚海報、音樂視覺、拼貼排版",
            "大標題、強衝擊力的宣傳圖",
            "目的地海報、街景、城市日記",
            "乾淨構圖、安靜的視覺方向",
            "新品廣告、產品主圖、零售物料",
        ),
    },
    "ja": {
        "file": "README.ja.md",
        "gallery": "https://prompts.vigocreativeai.com/site/",
        "featured_intro": "まずはこの 6 つから。どのスタイルも、JSON ファイル 1 つとプレビュー画像 2 枚で構成されています。",
        "all_intro": "**6 カテゴリ、全 {count} スタイル**。プレビューと検索は[オンラインギャラリー]({gallery})、名前の一覧は[スタイル索引](docs/STYLE-INDEX.md)、詳しい説明は[カタログ](docs/CATALOG.md)にあります（いずれも英語）。",
        "count": "{n} スタイル",
        "open": "style.json を開く",
        "copy": "プロンプトをコピー",
        "folder": "フォルダ",
        "page": "ウェブページ",
        "categories": (
            "SNS 写真、日常の風景、遊び心のある落書き",
            "ファッションポスター、音楽ビジュアル、コラージュ",
            "大きな見出し、力強いキャンペーン画像",
            "旅先のポスター、街の風景、都市日記",
            "すっきりした構図、静かなアートディレクション",
            "発売広告、商品メインビジュアル、店頭販促",
        ),
    },
    "ko": {
        "file": "README.ko.md",
        "gallery": "https://prompts.vigocreativeai.com/site/",
        "featured_intro": "먼저 이 6가지 스타일을 살펴보세요. 각 스타일은 JSON 파일 하나와 미리보기 이미지 두 장으로 구성됩니다.",
        "all_intro": "**6개 카테고리, 총 {count}개 스타일.** 미리보기와 검색은 [온라인 갤러리]({gallery}), 이름 목록은 [스타일 색인](docs/STYLE-INDEX.md), 자세한 설명은 [카탈로그](docs/CATALOG.md)에서 볼 수 있습니다(모두 영어).",
        "count": "{n}개 스타일",
        "open": "style.json 열기",
        "copy": "프롬프트 복사",
        "folder": "폴더",
        "page": "웹페이지",
        "categories": (
            "소셜 사진, 일상 장면, 장난스러운 낙서",
            "패션 포스터, 음악 비주얼, 콜라주 레이아웃",
            "큰 헤드라인, 강렬한 캠페인 그래픽",
            "여행지 포스터, 거리 풍경, 도시 일기",
            "깔끔한 구도, 차분한 아트 디렉션",
            "출시 광고, 제품 대표 이미지, 매장 홍보물",
        ),
    },
    "id": {
        "file": "README.id.md",
        "gallery": "https://prompts.vigocreativeai.com/site/",
        "featured_intro": "Enam gaya untuk memulai. Setiap gaya berisi satu file JSON dan dua gambar preview.",
        "all_intro": "**{count} gaya dalam enam kategori.** Lihat semuanya dengan preview dan pencarian di [galeri online]({gallery}), menurut nama di [indeks gaya](docs/STYLE-INDEX.md), atau dengan deskripsi lengkap di [katalog](docs/CATALOG.md) (dalam bahasa Inggris).",
        "count": "{n} gaya",
        "open": "Buka style.json",
        "copy": "Salin Prompt",
        "folder": "Folder",
        "page": "Halaman web",
        "categories": (
            "Foto sosial, suasana sehari-hari, coretan jenaka",
            "Poster fesyen, visual musik, tata letak kolase",
            "Judul besar, grafis kampanye yang lantang",
            "Poster destinasi, suasana jalan, diari kota",
            "Komposisi bersih, arahan visual yang tenang",
            "Iklan peluncuran, foto utama produk, materi ritel",
        ),
    },
}

TABLE_COMMENT = "<!-- HTML table used for rich image+link cells -->"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def load_styles() -> dict[str, dict[str, Any]]:
    styles = {}
    for path in sorted(STYLES_DIR.glob("*/style.json")):
        styles[path.parent.name] = json.loads(path.read_text(encoding="utf-8"))
    return styles


def load_catalog(styles: dict[str, dict[str, Any]]) -> dict[str, Any]:
    data = json.loads(CATALOG_DATA.read_text(encoding="utf-8"))
    order = [entry["slug"] for entry in data["styles"]]
    duplicates = sorted({slug for slug in order if order.count(slug) > 1})
    if duplicates:
        fail(f"data/catalog.json lists these styles more than once: {duplicates}")
    missing = sorted(set(styles) - set(order))
    if missing:
        fail(f"styles/ folders missing from data/catalog.json \"styles\" (add them at the top): {missing}")
    unknown = sorted(set(order) - set(styles))
    if unknown:
        fail(f"data/catalog.json lists styles with no styles/<slug>/style.json: {unknown}")
    for entry in data["styles"]:
        if not entry.get("summary", "").strip():
            fail(f"data/catalog.json: {entry['slug']} needs a short \"summary\"")
        for lang in entry.get("summary_i18n", {}):
            if lang not in LANGS or lang == "en":
                fail(f"data/catalog.json: {entry['slug']} has unknown summary_i18n language {lang!r}")
    featured = [entry["slug"] for entry in data["featured"]]
    if len(featured) != FEATURED_COUNT or len(set(featured)) != FEATURED_COUNT:
        fail(f"data/catalog.json \"featured\" must list exactly {FEATURED_COUNT} distinct styles, got {featured}")
    unknown = sorted(set(featured) - set(styles))
    if unknown:
        fail(f"data/catalog.json \"featured\" lists unknown styles: {unknown}")
    return data


def series_groups(data: dict[str, Any]) -> list[list[dict[str, Any]]]:
    """Group catalog entries into series, in gallery order.

    A <base>-part-NN / <base>-set-NN style joins the group of <base> when <base>
    is published; the group sits where its first member does. Everything else
    is a group of one.
    """
    slugs = {entry["slug"] for entry in data["styles"]}
    groups: dict[str, list[dict[str, Any]]] = {}
    for entry in data["styles"]:
        match = VARIANT_RE.match(entry["slug"])
        key = match.group("base") if match and match.group("base") in slugs else entry["slug"]
        groups.setdefault(key, []).append(entry)
    for key, members in groups.items():
        members.sort(key=lambda entry: (entry["slug"] != key, part_number(entry["slug"]), entry["slug"]))
    return list(groups.values())


def part_number(slug: str) -> int:
    match = VARIANT_RE.match(slug)
    return int(match.group("number")) if match else 0


def part_label(slug: str) -> str:
    match = VARIANT_RE.match(slug)
    return f"{match.group('kind').capitalize()} {int(match.group('number'))}"


def rows(cells: list[str]) -> list[str]:
    lines = ["<table>"]
    for start in range(0, len(cells), COLUMNS):
        lines.append("<tr>")
        lines.extend(cells[start : start + COLUMNS])
        lines.append("</tr>")
    lines.append("</table>")
    return lines


def page_url(slug: str) -> str:
    return f"{GALLERY_URL}styles/{slug}/"


def featured_block(lang_code: str, data: dict[str, Any], styles: dict[str, dict[str, Any]]) -> str:
    lang = LANGS[lang_code]
    translated = {entry["slug"]: entry.get("summary_i18n", {}).get(lang_code) for entry in data["styles"]}
    cells = []
    for entry in data["featured"]:
        slug = entry["slug"]
        name = styles[slug]["style_name"]
        description = translated[slug] or entry.get("description") or styles[slug]["style_summary"]
        cells.append(
            "\n".join(
                [
                    '<td width="33%" valign="top">',
                    f'<a href="styles/{slug}"><img src="assets/thumbs/{slug}-16x9.jpg" alt="{name} preview"></a>',
                    f"<h3>{name}</h3>",
                    f"<p>{description}</p>",
                    f'<p><a href="styles/{slug}/style.json"><strong>{lang["open"]}</strong></a>'
                    f' · <a href="docs/copy-prompts/{slug}.md">{lang["copy"]}</a>'
                    f' · <a href="{page_url(slug)}">{lang["page"]}</a>'
                    f' · <a href="styles/{slug}">{lang["folder"]}</a></p>',
                    "</td>",
                ]
            )
        )
    count = len(data["styles"])
    intro = lang["featured_intro"].format(count=count, gallery=lang["gallery"])
    return "\n".join([intro, "", TABLE_COMMENT, "", *rows(cells)])


def style_list_item(members: list[dict[str, Any]], styles: dict[str, dict[str, Any]]) -> str:
    """One text line per series: page link, style.json link, and links to the other parts."""
    slug = members[0]["slug"]
    anchors = "".join(f'<a id="{entry["slug"]}"></a>' for entry in members)
    line = f"- {anchors}[{styles[slug]['style_name']}]({page_url(slug)}) · [style.json](../styles/{slug}/style.json)"
    if len(members) > 1:
        line += " · " + ", ".join(f"[{part_label(entry['slug'])}]({page_url(entry['slug'])})" for entry in members[1:])
    return line


def groups_by_category(
    data: dict[str, Any], styles: dict[str, dict[str, Any]]
) -> list[tuple[str, list[list[dict[str, Any]]]]]:
    groups = series_groups(data)
    known = {styles[members[0]["slug"]]["category"] for members in groups}
    if known - set(CATEGORIES):
        fail(f"unknown style.json category: {sorted(known - set(CATEGORIES))}")
    by_category = [
        (category, [members for members in groups if styles[members[0]["slug"]]["category"] == category])
        for category in CATEGORIES
    ]
    return [(category, members_in) for category, members_in in by_category if members_in]


def category_slug(category: str) -> str:
    return category.lower().replace(" + ", "-").replace(" ", "-")


def all_styles_block(lang_code: str, data: dict[str, Any], styles: dict[str, dict[str, Any]]) -> str:
    lang = LANGS[lang_code]
    good_for = dict(zip(CATEGORIES, lang.get("categories", CATEGORIES.values()), strict=True))
    featured = {entry["slug"] for entry in data["featured"]}
    cells = []
    for category, members_in in groups_by_category(data, styles):
        total = sum(len(members) for members in members_in)
        # Featured styles already have a card above, so show the next newest one here.
        slug = next((members[0]["slug"] for members in members_in if members[0]["slug"] not in featured), members_in[0][0]["slug"])
        url = lang.get("category_url", GALLERY_URL + "category/{slug}/").format(slug=category_slug(category))
        cells.append(
            "\n".join(
                [
                    '<td width="33%" valign="top">',
                    f'<a href="{url}"><img src="assets/thumbs/{slug}-16x9.jpg" alt="{category} example: {styles[slug]["style_name"]}"></a>',
                    f'<p><strong><a href="{url}">{category}</a></strong> · {lang["count"].format(n=total)}<br>',
                    f"{good_for[category]}</p>",
                    "</td>",
                ]
            )
        )
    intro = lang["all_intro"].format(count=len(data["styles"]), gallery=lang["gallery"])
    # The READMEs used to list styles here. Keep every #<slug> anchor so older links still land on this section.
    anchors = "".join(f'<a id="{entry["slug"]}"></a>' for entry in data["styles"])
    return "\n".join([anchors + intro, "", TABLE_COMMENT, "", *rows(cells)])


def write_index(data: dict[str, Any], styles: dict[str, dict[str, Any]]) -> None:
    lines = [
        "# Style Index",
        "",
        f"All {len(data['styles'])} styles by name, newest first in each category. Parts of a series share one line."
        f" For previews and search, open the [online gallery]({GALLERY_URL}). For full descriptions, see the [catalog](CATALOG.md).",
        "",
        "[← Back to README](../README.md)",
    ]
    for category, members_in in groups_by_category(data, styles):
        total = sum(len(members) for members in members_in)
        lines += ["", f"## {category}", "", f"{total} styles. {CATEGORIES[category]}.", ""]
        lines += [style_list_item(members, styles) for members in members_in]
    lines += ["", "[← Back to README](../README.md)"]
    INDEX_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def replace_region(text: str, name: str, body: str, path: Path) -> str:
    pattern = re.compile(
        rf"(<!-- BEGIN GENERATED: {name} [^\n]*-->\n).*?(\n<!-- END GENERATED: {name} -->)",
        re.DOTALL,
    )
    if not pattern.search(text):
        fail(f"{path.name} is missing the BEGIN/END GENERATED: {name} markers")
    return pattern.sub(lambda m: m.group(1) + body + m.group(2), text, count=1)


def write_readmes(data: dict[str, Any], styles: dict[str, dict[str, Any]]) -> None:
    for code, lang in LANGS.items():
        path = ROOT / lang["file"]
        text = path.read_text(encoding="utf-8")
        text = replace_region(text, "featured", featured_block(code, data, styles), path)
        text = replace_region(text, "all-styles", all_styles_block(code, data, styles), path)
        path.write_text(text, encoding="utf-8")


def catalog_entry(slug: str, styles: dict[str, dict[str, Any]], heading: str) -> list[str]:
    name = styles[slug]["style_name"]
    return [
        f"{heading} {name}",
        "",
        f'<a href="../styles/{slug}"><img src="../assets/thumbs/{slug}-16x9.jpg" width="720" alt="{name} preview"></a>',
        "",
        styles[slug]["style_summary"],
        "",
        f"Files: [style.json](../styles/{slug}/style.json)"
        f" · [Copy Prompt](copy-prompts/{slug}.md)"
        f" · [16:9 preview](../styles/{slug}/preview-16x9.jpg)"
        f" · [9:16 preview](../styles/{slug}/preview-9x16.jpg)"
        f" · [Web page]({page_url(slug)})"
        f" · [Folder](../styles/{slug})",
        "",
    ]


def write_catalog(data: dict[str, Any], styles: dict[str, dict[str, Any]]) -> None:
    lines = [
        "# Style Catalog — Full Details",
        "",
        f"Complete descriptions and all file links for each of the {len(data['styles'])} styles."
        " Parts of a series are collapsed under the first style of the series."
        f" For a visual gallery with search, see the [online gallery]({GALLERY_URL}).",
        "",
        "[← Back to README](../README.md)",
        "",
    ]
    for members in series_groups(data):
        lines += catalog_entry(members[0]["slug"], styles, "###")
        if len(members) > 1:
            lines += [
                "<details>",
                f"<summary>{len(members) - 1} more in this series: "
                + ", ".join(part_label(entry["slug"]) for entry in members[1:])
                + "</summary>",
                "",
            ]
            for entry in members[1:]:
                lines += catalog_entry(entry["slug"], styles, "####")
            lines += ["</details>", ""]
        lines += ["---", ""]
    lines.append("[← Back to README](../README.md)")
    CATALOG_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    styles = load_styles()
    data = load_catalog(styles)
    write_readmes(data, styles)
    write_index(data, styles)
    write_catalog(data, styles)
    print(f"PASS: wrote {len(LANGS)} READMEs, docs/STYLE-INDEX.md and docs/CATALOG.md with {len(data['styles'])} styles")


if __name__ == "__main__":
    main()
