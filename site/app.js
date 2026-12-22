const data = window.COOKBOOK_STYLES || { styles: [], categories: [], styleCount: 0 };

// styles-data.js only carries what the cards need (see scripts/build-pages-mvp.py).
// Paths are rebuilt from the slug here; search and drawer fields arrive from
// styles-detail.json, and each style.json is fetched when it is first needed.
function expandStyle(style) {
  const slug = style.slug;
  style.preview16 = `../styles/${slug}/preview-16x9.jpg`;
  style.preview9 = `../styles/${slug}/preview-9x16.jpg`;
  style.thumb16 = `../assets/thumbs/${slug}-16x9.webp`;
  style.styleJson = `../styles/${slug}/style.json`;
  style.copyPromptDoc = `../docs/copy-prompts/${slug}.md`;
  style.folder = `../styles/${slug}/`;
  style.tags = style.tags || [];
  style.samples = (style.samples || []).map((index) => {
    const stem = String(index + 1).padStart(2, "0");
    return {
      index,
      img16: `../assets/samples/${slug}/${stem}-16x9.webp`,
      img9: `../assets/samples/${slug}/${stem}-9x16.webp`,
    };
  });
}

data.styles.forEach(expandStyle);
const stylesBySlug = new Map(data.styles.map((style) => [style.slug, style]));

let detailDataReady = false;
let detailDataPromise = null;

// Search text, anchors, variables, ratios and similar styles for every style.
function loadDetailData() {
  if (!detailDataPromise) {
    detailDataPromise = fetch(data.detailUrl || "styles-detail.json")
      .then((response) => {
        if (!response.ok) throw new Error(`styles-detail.json: ${response.status}`);
        return response.json();
      })
      .then((extra) => {
        data.zhTerms = extra.zhTerms || {};
        for (const [slug, fields] of Object.entries(extra.styles || {})) {
          const style = stylesBySlug.get(slug);
          if (style) Object.assign(style, fields);
        }
        detailDataReady = true;
        // Results shown while this was missing searched card text only; refresh them.
        if (state.query.trim()) renderResults();
      })
      .catch((error) => {
        detailDataPromise = null;
        throw error;
      });
  }
  return detailDataPromise;
}

const jsonTextPromises = new Map();

function loadJsonText(style) {
  if (typeof style.jsonText === "string") return Promise.resolve(style.jsonText);
  let promise = jsonTextPromises.get(style.slug);
  if (!promise) {
    promise = fetch(style.styleJson)
      .then((response) => {
        if (!response.ok) throw new Error(`${style.styleJson}: ${response.status}`);
        return response.text();
      })
      .then((text) => {
        style.jsonText = text;
        return text;
      })
      .catch((error) => {
        jsonTextPromises.delete(style.slug);
        throw error;
      });
    jsonTextPromises.set(style.slug, promise);
  }
  return promise;
}

function isStyleReady(style) {
  return detailDataReady && typeof style.jsonText === "string";
}

function loadStyle(style) {
  if (isStyleReady(style)) return Promise.resolve(hydrate(style));
  return Promise.all([loadDetailData(), loadJsonText(style)]).then(() => hydrate(style));
}

// Run make() now if the style is loaded, otherwise once it is.
function whenStyleReady(style, make) {
  return isStyleReady(style) ? make() : loadStyle(style).then(make);
}

const RESERVED_HASHES = new Set(["", "curator", "featuredTitle", "aboutTitle", "galleryTitle", "faqTitle", "howto"]);
const REPO_URL = "https://github.com/VigoZhao/AI-Visual-Prompt-Cookbook";
const CJK = /[\u3400-\u9fff]/;
const PORTRAIT_RATIOS = new Set(["9:16", "4:5"]);
const LANDSCAPE_RATIOS = new Set(["16:9", "5:4"]);

function categoryFromUrl() {
  try {
    const category = new URLSearchParams(location.search).get("category");
    if (category === "All" || data.categories.includes(category)) return category;
  } catch {
    // Ignore malformed query strings and fall back to All.
  }
  return "All";
}

const state = {
  query: "",
  category: categoryFromUrl(),
  tag: "",
};

const detailState = {
  slug: "",
  exampleIndex: 0,
  ratio: "16:9",
};

const searchInput = document.querySelector("#searchInput");
const categoryStrip = document.querySelector("#categoryStrip");
const tagStrip = document.querySelector("#tagStrip");
const featuredSection = document.querySelector(".featured-section");
const aboutSection = document.querySelector(".about-section");
const galleryTitle = document.querySelector("#galleryTitle");
const featuredGrid = document.querySelector("#featuredGrid");
const styleGrid = document.querySelector("#styleGrid");
const resultCount = document.querySelector("#resultCount");
const activeFilter = document.querySelector("#activeFilter");
const emptyState = document.querySelector("#emptyState");
const detailPanel = document.querySelector("#detailPanel");
const detailSheet = document.querySelector(".detail-sheet");
const detailContent = document.querySelector("#detailContent");
const toast = document.querySelector("#toast");
const pullSwitch = document.querySelector("#themePullSwitch");
let isPullAnimating = false;
let ignoreUrlSync = false;

function setTheme(theme) {
  const nextTheme = theme === "light" ? "light" : "dark";
  document.documentElement.dataset.theme = nextTheme;
  try {
    localStorage.setItem("cookbook-theme", nextTheme);
  } catch {
    // The theme still updates for this page load if storage is unavailable.
  }
  if (pullSwitch) {
    const targetTheme = nextTheme === "light" ? "dark" : "light";
    pullSwitch.setAttribute("aria-pressed", String(nextTheme === "light"));
    pullSwitch.setAttribute("aria-label", `Pull to switch to ${targetTheme} theme`);
    pullSwitch.title = `Pull to switch to ${targetTheme} theme`;
  }
}

function toggleThemeWithPull() {
  if (isPullAnimating) return;
  isPullAnimating = true;
  const currentTheme = document.documentElement.dataset.theme === "light" ? "light" : "dark";
  const nextTheme = currentTheme === "light" ? "dark" : "light";
  if (pullSwitch) {
    pullSwitch.classList.add("lamp-pull--pulling");
    window.setTimeout(() => {
      setTheme(nextTheme);
    }, 150);
    window.setTimeout(() => {
      pullSwitch.classList.remove("lamp-pull--pulling");
      pullSwitch.style.removeProperty("--pull-scale");
      pullSwitch.style.removeProperty("--bead-offset");
      isPullAnimating = false;
    }, 400);
    return;
  }
  setTheme(nextTheme);
  isPullAnimating = false;
}

function setupPullSwitch() {
  if (!pullSwitch) return;
  let startY = 0;
  let pullDistance = 0;
  let isDragging = false;
  let suppressClick = false;
  let activePointerId = null;

  function beginPull(clientY) {
    if (isPullAnimating) return false;
    isDragging = true;
    suppressClick = false;
    pullDistance = 0;
    startY = clientY;
    return true;
  }

  function updatePull(clientY) {
    if (!isDragging) return;
    pullDistance = Math.max(0, Math.min(42, clientY - startY));
    if (pullDistance > 2) suppressClick = true;
    pullSwitch.style.setProperty("--pull-scale", String(1 + pullDistance / 80));
    pullSwitch.style.setProperty("--bead-offset", `${pullDistance}px`);
  }

  function finishPull() {
    if (!isDragging) return;
    isDragging = false;
    activePointerId = null;
    const shouldToggle = pullDistance >= 22;
    pullSwitch.style.removeProperty("--pull-scale");
    pullSwitch.style.removeProperty("--bead-offset");
    if (shouldToggle) toggleThemeWithPull();
  }

  pullSwitch.addEventListener("pointerdown", (event) => {
    if (!beginPull(event.clientY)) return;
    activePointerId = event.pointerId;
    pullSwitch.setPointerCapture(event.pointerId);
  });

  pullSwitch.addEventListener("pointermove", (event) => {
    if (activePointerId !== event.pointerId) return;
    updatePull(event.clientY);
  });

  pullSwitch.addEventListener("pointerup", finishPull);
  pullSwitch.addEventListener("pointercancel", finishPull);

  pullSwitch.addEventListener("mousedown", (event) => {
    if (activePointerId !== null || event.button !== 0) return;
    beginPull(event.clientY);
  });

  document.addEventListener("mousemove", (event) => {
    if (activePointerId !== null) return;
    updatePull(event.clientY);
  });

  document.addEventListener("mouseup", () => {
    if (activePointerId !== null) return;
    finishPull();
  });

  pullSwitch.addEventListener(
    "touchstart",
    (event) => {
      if (activePointerId !== null || event.touches.length === 0) return;
      beginPull(event.touches[0].clientY);
    },
    { passive: true },
  );

  pullSwitch.addEventListener(
    "touchmove",
    (event) => {
      if (activePointerId !== null || event.touches.length === 0) return;
      updatePull(event.touches[0].clientY);
    },
    { passive: true },
  );

  pullSwitch.addEventListener("touchend", () => {
    if (activePointerId !== null) return;
    finishPull();
  });

  pullSwitch.addEventListener("click", (event) => {
    event.stopPropagation();
    if (suppressClick) {
      suppressClick = false;
      return;
    }
    toggleThemeWithPull();
  });
}

function normalize(text) {
  return ` ${String(text).toLowerCase().replace(/[^a-z0-9\u3400-\u9fff]+/g, " ").trim()} `;
}

// Terms match at the start of a word ("mang" finds manga); terms of 3 letters
// or fewer must match a whole word so "red" does not hit "redesign".
function termPattern(term) {
  const clean = normalize(term).trimEnd();
  return clean.trim().length <= 3 ? `${clean} ` : clean;
}

function haystackFor(style) {
  // Variable names are left out on purpose: every style declares PRODUCT_OR_PROP etc.
  if (style.haystack) return style.haystack;
  const haystack = normalize(
    [style.name, style.slug, style.category, style.description, style.summary || "", (style.anchors || []).join(" "), style.tags.join(" ")].join(" "),
  );
  // Only cache once styles-detail.json has added the summary and anchors.
  if (detailDataReady) style.haystack = haystack;
  return haystack;
}

// Each query word becomes a group of alternatives; a style must match every group.
// Chinese words are expanded through data.zhTerms (e.g. 海报 → poster).
function queryGroups(query) {
  const groups = [];
  for (const word of query.toLowerCase().split(/\s+/).filter(Boolean)) {
    if (CJK.test(word)) {
      const found = Object.entries(data.zhTerms || {}).filter(([zh]) => word.includes(zh));
      if (found.length) {
        for (const [, terms] of found) groups.push(terms);
        continue;
      }
    }
    groups.push([word]);
  }
  return groups.map((terms) => terms.map((term) => termPattern(term)));
}

function matchesQuery(style, groups) {
  const haystack = haystackFor(style);
  return groups.every((terms) => terms.some((term) => haystack.includes(term)));
}

function isFiltering() {
  return Boolean(state.query.trim()) || state.category !== "All" || Boolean(state.tag);
}

function visibleStyles() {
  const groups = queryGroups(state.query.trim());
  return data.styles.filter((style) => {
    const categoryMatch = state.category === "All" || style.category === state.category;
    const tagMatch = !state.tag || style.tags.includes(state.tag);
    return categoryMatch && tagMatch && matchesQuery(style, groups);
  });
}

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function labelFor(key) {
  return key
    .toLowerCase()
    .split("_")
    .map((part) => part.charAt(0).toUpperCase() + part.slice(1))
    .join(" ");
}

function caseLabel(name) {
  return /^[a-z0-9]+(-[a-z0-9]+)+$/.test(name)
    ? name.split("-").map((part) => part.charAt(0).toUpperCase() + part.slice(1)).join(" ")
    : name;
}

function sampleFor(style, index) {
  return (style.samples || []).find((sample) => sample.index === index) || null;
}

function familyOf(style) {
  return style && style.family ? (data.families || {})[style.family] || null : null;
}

// Collapse variant sets into their newest member unless the visitor is filtering.
function collapseFamilies(styles) {
  const seen = new Set();
  return styles.filter((style) => {
    if (!style.family) return true;
    if (seen.has(style.family)) return false;
    seen.add(style.family);
    return true;
  });
}

function setLabel(style, family) {
  const match = style.slug.match(/-(?:set|part)-(\d+)$/);
  if (match) return `Set ${match[1].padStart(2, "0")}`;
  return family.members.length > 1 ? "Set 01" : style.name;
}

function miniCards(slugs, activeSlug = "", family = null) {
  return slugs
    .map(findStyle)
    .filter(Boolean)
    .map((item) => {
      const active = item.slug === activeSlug;
      return `<button class="mini-card${active ? " is-active" : ""}" type="button" data-open-detail="${escapeHtml(item.slug)}"${active ? ' aria-current="true"' : ""}>
        <img src="${escapeHtml(item.thumb16 || item.preview16)}" alt="" loading="lazy" width="640" height="360">
        <span>${escapeHtml(family ? setLabel(item, family) : item.name)}</span>
      </button>`;
    })
    .join("");
}

function findStyle(slug) {
  return stylesBySlug.get(slug);
}

function hydrate(style) {
  if (!style || style.hydrated) return style;
  const parsed = JSON.parse(style.jsonText);
  const examples = Array.isArray(parsed.examples) ? parsed.examples : [];
  style.promptTemplate = typeof parsed.prompt_template === "string" ? parsed.prompt_template : "";
  style.env = parsed.environment_variables && typeof parsed.environment_variables === "object"
    ? parsed.environment_variables
    : {};
  style.examples = examples.map((item, index) => {
    const values = item && typeof item.values === "object" && item.values ? item.values : {};
    const cleanValues = {};
    for (const [key, value] of Object.entries(values)) {
      if (typeof value === "string") cleanValues[key] = value;
    }
    return {
      name: typeof item?.case_name === "string" && item.case_name.trim()
        ? item.case_name.trim()
        : `Example ${index + 1}`,
      values: cleanValues,
    };
  });
  if (!style.examples.length) {
    style.examples = [{ name: "Custom example", values: {} }];
  }
  style.fidelityAnchors = Array.isArray(parsed.style_fidelity_anchors)
    ? parsed.style_fidelity_anchors.filter((item) => typeof item === "string")
    : style.anchors || [];
  style.sourceAvoid = Array.isArray(parsed.source_content_to_avoid)
    ? parsed.source_content_to_avoid.filter((item) => typeof item === "string")
    : [];
  style.negativePrompt = typeof parsed.negative_prompt === "string" ? parsed.negative_prompt : "";
  style.hydrated = true;
  return style;
}

function defaultRatio(style) {
  const ratios = style.aspectRatios || [];
  for (const ratio of ["16:9", "9:16", "4:5", "5:4"]) {
    if (ratios.includes(ratio)) return ratio;
  }
  return ratios[0] || "16:9";
}

function exampleAt(style, index) {
  hydrate(style);
  const examples = style.examples;
  return examples[Math.max(0, Math.min(index, examples.length - 1))];
}

function fillValues(style, example, ratio) {
  hydrate(style);
  const values = { ...(example?.values || {}) };
  values.ASPECT_RATIO = ratio;
  if (!values.STYLE_FIDELITY_ANCHORS && style.fidelityAnchors.length) {
    values.STYLE_FIDELITY_ANCHORS = style.fidelityAnchors.join(" ");
  }
  if (!values.SOURCE_CONTENT_TO_AVOID && style.sourceAvoid.length) {
    values.SOURCE_CONTENT_TO_AVOID = style.sourceAvoid.join("; ");
  }
  if (!values.NEGATIVE_PROMPT && style.negativePrompt) {
    values.NEGATIVE_PROMPT = style.negativePrompt;
  }
  return values;
}

function filledPrompt(style, example, ratio) {
  hydrate(style);
  const values = fillValues(style, example, ratio);
  const template = style.promptTemplate;
  if (!template) return shortCopyPrompt(style, example, ratio);
  return template.replace(/\{([A-Z][A-Z0-9_]*)\}/g, (match, key) => {
    if (!Object.prototype.hasOwnProperty.call(values, key)) return match;
    const value = values[key];
    return value === undefined || value === null || value === "" ? match : String(value);
  });
}

function shortCopyPrompt(style, example, ratio) {
  hydrate(style);
  const values = fillValues(style, example, ratio);
  const skip = new Set(["STYLE_FIDELITY_ANCHORS", "SOURCE_CONTENT_TO_AVOID", "NEGATIVE_PROMPT"]);
  const keys = [];
  for (const key of style.variables || []) {
    if (!skip.has(key) && values[key]) keys.push(key);
  }
  for (const key of Object.keys(values)) {
    if (!skip.has(key) && values[key] && !keys.includes(key)) keys.push(key);
  }

  const lines = [
    `Use the "${style.name}" visual style as the locked visual system.`,
    "",
    `Create a ${ratio} image.`,
    "",
  ];
  for (const key of keys) {
    lines.push(`${labelFor(key)}: ${values[key]}`);
  }
  if (style.summary) {
    lines.push("", "Style direction:", style.summary);
  }
  const anchors = (style.anchors || []).slice(0, 5);
  if (anchors.length) {
    lines.push("", "Keep visible:");
    for (const anchor of anchors) lines.push(`- ${anchor}`);
  }
  if (style.negativePrompt) {
    lines.push("", "Avoid:", style.negativePrompt);
  }
  lines.push(
    "",
    "Do not copy source content, real logos, watermarks, platform UI, QR codes, or exact",
    "reference layouts. Keep the visual system, but change the subject, text, and scene.",
  );
  return lines.join("\n").trim();
}

// Needs the style loaded first (see loadStyle).
function selectionFor(slug) {
  const style = hydrate(findStyle(slug));
  if (!style) return null;
  if (detailState.slug === slug) {
    return {
      style,
      example: exampleAt(style, detailState.exampleIndex),
      ratio: detailState.ratio,
    };
  }
  return {
    style,
    example: exampleAt(style, 0),
    ratio: defaultRatio(style),
  };
}

function cardTemplate(style, featured = false, collapsed = false) {
  const cardClass = featured ? "style-card featured" : "style-card";
  // Featured cards sit near the top of the page, so their images load right away.
  const loading = featured ? "eager" : "lazy";
  const family = collapsed ? familyOf(style) : null;
  const familyBadge = family ? `<span class="family-badge">${family.members.length} sets</span>` : "";
  return `
    <article class="${cardClass}" data-slug="${escapeHtml(style.slug)}">
      <button class="preview-button" type="button" data-open-detail="${escapeHtml(style.slug)}" aria-label="Open ${escapeHtml(style.name)}">
        <img src="${escapeHtml(style.thumb16 || style.preview16)}" alt="${escapeHtml(style.name)} preview" width="640" height="360" loading="${loading}" decoding="async">
        ${style.samples && style.samples.length > 1 ? `<span class="sample-badge">${style.samples.length} examples</span>` : ""}
        ${familyBadge}
      </button>
      <div class="card-body">
        <span class="category-label">${escapeHtml(style.category)}</span>
        <h3><a class="card-title" href="styles/${escapeHtml(style.slug)}/" data-open-detail="${escapeHtml(style.slug)}">${escapeHtml(style.name)}</a></h3>
        <p class="card-description">${escapeHtml(style.description)}</p>
        <div class="card-actions">
          <button class="action-button primary" type="button" data-copy-json="${escapeHtml(style.slug)}" title="For ChatGPT, Gemini or Claude">Copy style.json</button>
          <button class="action-button" type="button" data-copy-filled="${escapeHtml(style.slug)}" title="For Midjourney and other image tools">Copy text prompt</button>
        </div>
      </div>
    </article>
  `;
}

function renderCategories() {
  const categories = ["All", ...data.categories];
  categoryStrip.innerHTML = categories
    .map((category) => {
      const active = category === state.category ? " is-active" : "";
      return `<button class="category-button${active}" type="button" data-category="${escapeHtml(category)}">${escapeHtml(category)}</button>`;
    })
    .join("");
}

function renderTags() {
  if (!tagStrip) return;
  const tags = data.quickTags || [];
  tagStrip.innerHTML = tags
    .map((tag) => {
      const active = tag === state.tag ? " is-active" : "";
      const count = data.styles.filter((style) => style.tags.includes(tag)).length;
      return `<button class="tag-button${active}" type="button" data-tag="${escapeHtml(tag)}" aria-pressed="${active ? "true" : "false"}">${escapeHtml(tag)} <span>${count}</span></button>`;
    })
    .join("");
}

function renderFeatured() {
  // Already in index.html (featured_cards in scripts/seo_pages.py, same markup as cardTemplate).
  if (featuredGrid.querySelector(".style-card")) return;
  // Curated in data/catalog.json "featured"; fall back to the six newest families.
  const curated = (data.featured || []).map(findStyle).filter(Boolean);
  const picks = curated.length ? curated : collapseFamilies(data.styles).slice(0, 6);
  featuredGrid.innerHTML = picks.map((style) => cardTemplate(style, true, true)).join("");
}

function renderGrid() {
  // Searching needs the summaries and anchors from styles-detail.json; wait for them
  // (usually already here), or search the card text alone if they fail to load.
  if (state.query.trim() && !detailDataReady) {
    loadDetailData().then(renderGrid, renderResults);
    return;
  }
  renderResults();
}

function renderResults() {
  const styles = visibleStyles();
  const filtering = isFiltering();
  const cards = filtering ? styles : collapseFamilies(styles);
  styleGrid.innerHTML = cards.map((style) => cardTemplate(style, false, !filtering)).join("");
  resultCount.textContent = `${styles.length} of ${data.styleCount} styles`;
  const filters = [state.category === "All" ? "" : state.category, state.tag].filter(Boolean);
  activeFilter.textContent = filters.length ? filters.join(" · ") : "All categories";
  if (featuredSection) featuredSection.hidden = filtering;
  if (aboutSection) aboutSection.hidden = filtering;
  if (galleryTitle) galleryTitle.textContent = filtering ? "Results" : "All Styles";
  emptyState.hidden = styles.length > 0;
  emptyState.textContent = CJK.test(state.query)
    ? "No matching styles. Try another word, or search in English (e.g. poster, manga, product)."
    : "No matching styles. Try a broader word or clear a filter.";
}

function choiceButtons(items, selected, attrName) {
  return items
    .map((item, index) => {
      const value = typeof item === "string" ? item : String(index);
      const label = typeof item === "string" ? item : item.name;
      const active = value === String(selected) ? " is-active" : "";
      return `<button class="choice-button${active}" type="button" data-${attrName}="${escapeHtml(value)}" aria-pressed="${active ? "true" : "false"}">${escapeHtml(label)}</button>`;
    })
    .join("");
}

function variableRows(style, values) {
  const keys = [...(style.variables || [])];
  for (const key of Object.keys(values)) {
    if (!keys.includes(key)) keys.push(key);
  }
  if (!keys.length) return `<p class="empty-note">No variables declared.</p>`;
  return `
    <dl class="variable-table">
      ${keys
        .map((key) => {
          const description = typeof style.env[key] === "string" ? style.env[key] : "";
          const value = values[key];
          const valueHtml = value
            ? escapeHtml(value)
            : `<span class="empty-value">not in this example</span>`;
          return `
            <div class="variable-row">
              <dt>
                <code>${escapeHtml(key)}</code>
                ${description ? `<span>${escapeHtml(description)}</span>` : ""}
              </dt>
              <dd>${valueHtml}</dd>
            </div>
          `;
        })
        .join("")}
    </dl>
  `;
}

function detailTemplate(style) {
  hydrate(style);
  const example = exampleAt(style, detailState.exampleIndex);
  const ratio = detailState.ratio;
  const values = fillValues(style, example, ratio);
  const landscapeOn = LANDSCAPE_RATIOS.has(ratio);
  const portraitOn = PORTRAIT_RATIOS.has(ratio);
  const landscapeCaption = ratio === "5:4" ? "16:9 preview · stand-in for 5:4" : "16:9";
  const portraitCaption = ratio === "4:5" ? "9:16 preview · stand-in for 4:5" : "9:16";
  const filled = filledPrompt(style, example, ratio);
  const family = familyOf(style);
  const familyBlock = family
    ? `<div class="family-block">
        <h3>${family.members.length} sets in this family</h3>
        <div class="mini-grid mini-grid--family">${miniCards(family.members, style.slug, family)}</div>
      </div>`
    : "";
  const similarBlock = (style.similar || []).length
    ? `<h3>Similar styles</h3>
      <div class="mini-grid">${miniCards(style.similar)}</div>`
    : "";
  const sample = sampleFor(style, detailState.exampleIndex);
  const img16 = sample ? sample.img16 : style.preview16;
  const img9 = sample ? sample.img9 : style.preview9;
  const caseLabelText = caseLabel(example.name);
  const casePicker = (style.samples || []).length > 1
    ? `<div class="case-grid" role="group" aria-label="Example case">
        ${style.examples
          .map((item, index) => {
            const itemSample = sampleFor(style, index);
            if (!itemSample) return "";
            const active = index === detailState.exampleIndex;
            return `<button class="case-button${active ? " is-active" : ""}" type="button" data-example-index="${index}" aria-pressed="${active}">
              <img src="${escapeHtml(itemSample.img16)}" alt="" loading="lazy" width="160" height="90">
              <span>${escapeHtml(caseLabel(item.name))}</span>
            </button>`;
          })
          .join("")}
      </div>`
    : `<div class="choice-strip" role="group" aria-label="Example case">
        ${choiceButtons(style.examples.map((item) => caseLabel(item.name)), caseLabelText, "example-label")}
      </div>`;

  return `
    <div class="detail-content">
      <span class="category-label">${escapeHtml(style.category)}</span>
      <h2>${escapeHtml(style.name)}</h2>
      <p>${escapeHtml(style.summary || style.description)}</p>
      ${familyBlock}
      <div class="detail-actions detail-actions--top">
        <button class="action-button primary" type="button" data-copy-json="${escapeHtml(style.slug)}">Copy style.json</button>
        <button class="action-button" type="button" data-copy-filled="${escapeHtml(style.slug)}">Copy text prompt</button>
      </div>
      <p class="copy-legend"><strong>style.json</strong> → paste into ChatGPT, Gemini or Claude. <strong>Text prompt</strong> → paste into Midjourney or any image tool; it uses the example case and ratio selected below.</p>

      <div class="detail-controls">
        <div class="control-block">
          <h3>Example case</h3>
          ${casePicker}
        </div>
        <div class="control-block">
          <h3>Aspect ratio</h3>
          <div class="choice-strip" role="group" aria-label="Aspect ratio">
            ${choiceButtons(style.aspectRatios, ratio, "aspect-ratio")}
          </div>
        </div>
      </div>

      <div class="detail-images">
        <figure class="preview-frame${landscapeOn ? " is-emphasized" : ""}">
          <img src="${escapeHtml(img16)}" alt="${escapeHtml(style.name)} — ${escapeHtml(caseLabelText)}, 16:9">
          <figcaption>${escapeHtml(sample ? `${caseLabelText} · ${landscapeCaption}` : landscapeCaption)}</figcaption>
        </figure>
        <figure class="preview-frame preview-frame--portrait${portraitOn ? " is-emphasized" : ""}">
          <img src="${escapeHtml(img9)}" alt="${escapeHtml(style.name)} — ${escapeHtml(caseLabelText)}, 9:16">
          <figcaption>${escapeHtml(portraitCaption)}</figcaption>
        </figure>
      </div>

      ${similarBlock}

      <h3>Style Anchors</h3>
      <ul class="anchor-list">
        ${style.anchors.map((anchor) => `<li>${escapeHtml(anchor)}</li>`).join("")}
      </ul>

      <h3>Variables</h3>
      ${variableRows(style, values)}

      <h3>Text prompt</h3>
      <pre class="filled-prompt" id="filledPromptPreview">${escapeHtml(filled)}</pre>

      <div class="detail-actions">
        <button class="action-button primary" type="button" data-copy-json="${escapeHtml(style.slug)}">Copy style.json</button>
        <button class="action-button" type="button" data-copy-filled="${escapeHtml(style.slug)}">Copy text prompt</button>
        <button class="action-button" type="button" data-copy-prompt="${escapeHtml(style.slug)}" title="A short brief for chat assistants">Copy short brief</button>
        <a class="card-link" href="${escapeHtml(style.styleJson)}">Open style.json</a>
        <a class="card-link" href="styles/${escapeHtml(style.slug)}/">Style page</a>
        <a class="card-link" href="${escapeHtml(style.copyPromptDoc)}">Prompt doc</a>
        <a class="card-link" href="${escapeHtml(style.folder)}">Folder</a>
      </div>
    </div>
  `;
}

function hashFragment() {
  try {
    return decodeURIComponent(location.hash.replace(/^#/, ""));
  } catch {
    return null;
  }
}

function slugFromUrl() {
  const params = new URLSearchParams(location.search);
  const querySlug = params.get("style");
  if (querySlug && findStyle(querySlug)) return querySlug;
  const hash = hashFragment();
  if (hash === null || RESERVED_HASHES.has(hash)) return null;
  const fromPrefix = hash.startsWith("style/") ? hash.slice(6) : hash;
  return findStyle(fromPrefix) ? fromPrefix : null;
}

function writeStyleUrl(slug, replace = false) {
  const url = new URL(location.href);
  url.searchParams.delete("style");
  url.hash = slug ? encodeURIComponent(slug) : "";
  ignoreUrlSync = true;
  history[replace ? "replaceState" : "pushState"]({ style: slug || "" }, "", url);
  window.setTimeout(() => {
    ignoreUrlSync = false;
  }, 0);
}

function syncCategoryUrl() {
  const url = new URL(location.href);
  if (state.category === "All") url.searchParams.delete("category");
  else url.searchParams.set("category", state.category);
  ignoreUrlSync = true;
  history.replaceState(history.state, "", url);
  window.setTimeout(() => {
    ignoreUrlSync = false;
  }, 0);
}

function setDetailOpen(open) {
  detailPanel.classList.toggle("is-open", open);
  detailPanel.setAttribute("aria-hidden", open ? "false" : "true");
  document.body.classList.toggle("detail-open", open);
}

function renderDetail() {
  const style = findStyle(detailState.slug);
  if (!style || !isStyleReady(style)) return;
  const scroll = detailSheet ? detailSheet.scrollTop : 0;
  detailContent.innerHTML = detailTemplate(style);
  if (detailSheet) detailSheet.scrollTop = scroll;
}

let detailRequest = 0;

// Shown while style.json loads; the preview images start downloading right away.
function detailPlaceholder(style, message) {
  const sample = sampleFor(style, 0);
  return `
    <div class="detail-content">
      <span class="category-label">${escapeHtml(style.category)}</span>
      <h2>${escapeHtml(style.name)}</h2>
      <p>${escapeHtml(style.summary || style.description)}</p>
      <p class="empty-note" role="status">${message}</p>
      <div class="detail-images">
        <figure class="preview-frame">
          <img src="${escapeHtml(sample ? sample.img16 : style.preview16)}" alt="${escapeHtml(style.name)}, 16:9">
        </figure>
        <figure class="preview-frame preview-frame--portrait">
          <img src="${escapeHtml(sample ? sample.img9 : style.preview9)}" alt="${escapeHtml(style.name)}, 9:16">
        </figure>
      </div>
    </div>
  `;
}

function openDetail(slug, options = {}) {
  const style = findStyle(slug);
  if (!style) return;
  const request = ++detailRequest;
  if (!isStyleReady(style)) {
    // Open the drawer at once and fill it when style.json arrives.
    detailState.slug = "";
    detailContent.innerHTML = detailPlaceholder(style, "Loading…");
    if (detailSheet) detailSheet.scrollTop = 0;
    setDetailOpen(true);
    if (!options.fromUrl) writeStyleUrl(slug, options.replace);
    loadStyle(style).then(
      () => {
        if (request === detailRequest) openDetail(slug, { fromUrl: true });
      },
      () => {
        if (request !== detailRequest) return;
        detailContent.innerHTML = detailPlaceholder(
          style,
          `Could not load this style. Check your connection and try again, or <a href="${escapeHtml(style.styleJson)}">open style.json</a>.`,
        );
      },
    );
    return;
  }
  hydrate(style);
  const sameStyle = detailState.slug === slug && detailPanel.classList.contains("is-open");
  detailState.slug = slug;
  if (!sameStyle) {
    detailState.exampleIndex = 0;
    detailState.ratio = defaultRatio(style);
  }
  if (style.aspectRatios.length && !style.aspectRatios.includes(detailState.ratio)) {
    detailState.ratio = defaultRatio(style);
  }
  renderDetail();
  if (!sameStyle && detailSheet) detailSheet.scrollTop = 0;
  setDetailOpen(true);
  if (!options.fromUrl) writeStyleUrl(slug, options.replace);
}

function closeDetail(options = {}) {
  detailRequest++;
  setDetailOpen(false);
  detailState.slug = "";
  if (!options.fromUrl) writeStyleUrl("", options.replace);
}

function showToast(message, { withStar = false } = {}) {
  toast.textContent = message;
  toast.classList.toggle("has-link", withStar);
  if (withStar) {
    const link = document.createElement("a");
    link.href = REPO_URL;
    link.target = "_blank";
    link.rel = "noopener";
    link.textContent = "★ Star on GitHub for new drops";
    toast.append(" ", link);
  }
  toast.classList.add("is-visible");
  window.clearTimeout(showToast.timer);
  showToast.timer = window.setTimeout(() => {
    toast.classList.remove("is-visible");
  }, withStar ? 6000 : 2600);
}

// Ask for a star once per browser session, right after the first successful copy.
function shouldAskForStar() {
  try {
    if (sessionStorage.getItem("cookbook-star-asked")) return false;
    sessionStorage.setItem("cookbook-star-asked", "1");
    return true;
  } catch {
    return false;
  }
}

async function loadStarCount() {
  const target = document.querySelector("#starCount");
  if (!target) return;
  let count = null;
  try {
    count = sessionStorage.getItem("cookbook-stars");
  } catch {
    // Storage may be blocked; fall through to the network.
  }
  if (!count) {
    try {
      const response = await fetch("https://api.github.com/repos/VigoZhao/AI-Visual-Prompt-Cookbook");
      if (response.ok) count = String((await response.json()).stargazers_count ?? "");
      try {
        if (count) sessionStorage.setItem("cookbook-stars", count);
      } catch {
        // Not cached; harmless.
      }
    } catch {
      return;
    }
  }
  if (count) target.textContent = Number(count).toLocaleString("en-US");
}

function fallbackCopy(text) {
  const area = document.createElement("textarea");
  area.value = text;
  area.setAttribute("readonly", "");
  area.style.position = "fixed";
  area.style.opacity = "0";
  document.body.append(area);
  try {
    area.select();
    return document.execCommand("copy");
  } finally {
    area.remove();
  }
}

function copySucceeded(message) {
  const text = typeof message === "function" ? message() : message;
  showToast(`✓ ${text}`, { withStar: shouldAskForStar() });
}

let latestCopyId = 0;

// source is the text, or a promise of it while the style is still loading.
async function copyText(source, message) {
  const copyId = ++latestCopyId;
  let text = typeof source === "string" ? source : null;
  if (text === null) {
    // Give the clipboard the pending text so Safari still counts this as the click's copy.
    if (window.isSecureContext && navigator.clipboard && navigator.clipboard.write && typeof ClipboardItem !== "undefined") {
      try {
        const blob = Promise.resolve(source).then((value) => new Blob([value], { type: "text/plain" }));
        blob.catch(() => {}); // A load failure is reported below, not as an unhandled rejection.
        await Promise.race([
          navigator.clipboard.write([new ClipboardItem({ "text/plain": blob })]),
          new Promise((_, reject) => {
            window.setTimeout(() => reject(new Error("clipboard timeout")), 10000);
          }),
        ]);
        copySucceeded(message);
        return;
      } catch {
        // Fall back to waiting for the text and copying it the usual way.
      }
    }
    try {
      text = await source;
    } catch {
      if (copyId === latestCopyId) showToast("Could not load this style. Check your connection and try again.");
      return;
    }
    // A newer copy started while this one waited; don't overwrite it.
    if (copyId !== latestCopyId) return;
  }
  let copied = false;
  if (navigator.clipboard && window.isSecureContext) {
    try {
      await Promise.race([
        navigator.clipboard.writeText(text),
        new Promise((_, reject) => {
          window.setTimeout(() => reject(new Error("clipboard timeout")), 400);
        }),
      ]);
      copied = true;
    } catch {
      copied = false;
    }
  }
  if (!copied) {
    try {
      copied = fallbackCopy(text);
    } catch {
      copied = false;
    }
  }
  if (!copied) {
    showToast("Copy failed. Please copy the text manually.");
    return;
  }
  copySucceeded(message);
}

async function copyJson(slug) {
  const style = findStyle(slug);
  if (!style) return;
  const source = typeof style.jsonText === "string" ? style.jsonText : loadJsonText(style);
  await copyText(source, `Copied ${style.name} style.json`);
}

async function copyFilled(slug) {
  const style = findStyle(slug);
  if (!style) return;
  let ratio = "";
  await copyText(
    whenStyleReady(style, () => {
      const selection = selectionFor(slug);
      ratio = selection.ratio;
      return filledPrompt(selection.style, selection.example, selection.ratio);
    }),
    () => `Copied ${style.name} text prompt (${ratio})`,
  );
}

async function copyPrompt(slug) {
  const style = findStyle(slug);
  if (!style) return;
  await copyText(
    whenStyleReady(style, () => {
      const selection = selectionFor(slug);
      return shortCopyPrompt(selection.style, selection.example, selection.ratio);
    }),
    `Copied short brief for ${style.name}`,
  );
}

// Start loading a style as soon as the visitor points at, focuses or touches it,
// so it is usually ready by the time they click.
const PREFETCH_TARGET = "[data-slug], [data-open-detail], [data-copy-json], [data-copy-filled], [data-copy-prompt]";
let hoverTimer = 0;

function slugAt(target) {
  const element = target instanceof Element ? target.closest(PREFETCH_TARGET) : null;
  if (!element) return "";
  const { slug, openDetail: open, copyJson: json, copyFilled: filled, copyPrompt: prompt } = element.dataset;
  return slug || open || json || filled || prompt || "";
}

function prefetchStyle(slug) {
  const style = findStyle(slug);
  if (style && !isStyleReady(style)) loadStyle(style).catch(() => {});
}

document.addEventListener("pointerover", (event) => {
  window.clearTimeout(hoverTimer);
  const slug = slugAt(event.target);
  if (slug) hoverTimer = window.setTimeout(() => prefetchStyle(slug), 80);
});

for (const type of ["pointerdown", "touchstart", "focusin"]) {
  document.addEventListener(type, (event) => {
    const slug = slugAt(event.target);
    if (slug) prefetchStyle(slug);
  }, { passive: true });
}

function syncDetailFromUrl() {
  if (ignoreUrlSync) return;
  const slug = slugFromUrl();
  if (slug) {
    openDetail(slug, { fromUrl: true });
    const params = new URLSearchParams(location.search);
    const hash = hashFragment();
    if (params.has("style") || (hash && hash.startsWith("style/"))) {
      writeStyleUrl(slug, true);
    }
  } else if (detailPanel.classList.contains("is-open")) {
    closeDetail({ fromUrl: true });
  }
}

document.addEventListener("click", (event) => {
  const categoryButton = event.target.closest("[data-category]");
  if (categoryButton) {
    state.category = categoryButton.dataset.category;
    syncCategoryUrl();
    renderCategories();
    renderGrid();
    return;
  }

  const tagButton = event.target.closest("[data-tag]");
  if (tagButton) {
    state.tag = state.tag === tagButton.dataset.tag ? "" : tagButton.dataset.tag;
    renderTags();
    renderGrid();
    return;
  }

  const labelButton = event.target.closest("[data-example-label]");
  if (labelButton && detailState.slug) {
    const style = findStyle(detailState.slug);
    const index = style.examples.findIndex((item) => caseLabel(item.name) === labelButton.dataset.exampleLabel);
    detailState.exampleIndex = Math.max(0, index);
    renderDetail();
    return;
  }

  const exampleButton = event.target.closest("[data-example-index]");
  if (exampleButton && detailState.slug) {
    detailState.exampleIndex = Number(exampleButton.dataset.exampleIndex);
    renderDetail();
    return;
  }

  const ratioButton = event.target.closest("[data-aspect-ratio]");
  if (ratioButton && detailState.slug) {
    detailState.ratio = ratioButton.dataset.aspectRatio;
    renderDetail();
    return;
  }

  const detailButton = event.target.closest("[data-open-detail]");
  if (detailButton) {
    // Card titles are links to the style page: a plain click opens the drawer,
    // a modified click opens the page in a new tab as usual.
    if (detailButton.matches("a[href]")) {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
    }
    openDetail(detailButton.dataset.openDetail);
    return;
  }

  const jsonButton = event.target.closest("[data-copy-json]");
  if (jsonButton) {
    copyJson(jsonButton.dataset.copyJson);
    return;
  }

  const filledButton = event.target.closest("[data-copy-filled]");
  if (filledButton) {
    copyFilled(filledButton.dataset.copyFilled);
    return;
  }

  const copyButton = event.target.closest("[data-copy-prompt]");
  if (copyButton) {
    copyPrompt(copyButton.dataset.copyPrompt);
    return;
  }

  if (event.target.closest("[data-close-detail]")) {
    closeDetail();
  }
});

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") closeDetail();
});

window.addEventListener("hashchange", syncDetailFromUrl);
window.addEventListener("popstate", syncDetailFromUrl);

searchInput.addEventListener("focus", () => {
  loadDetailData().catch(() => {});
});

searchInput.addEventListener("input", () => {
  state.query = searchInput.value;
  renderGrid();
});

const howto = document.querySelector("#howto");
if (howto && window.matchMedia("(max-width: 560px)").matches) howto.open = false;

setupPullSwitch();
setTheme(document.documentElement.dataset.theme);
renderCategories();
renderTags();
renderFeatured();
renderGrid();
syncDetailFromUrl();
loadStarCount();

// Fetch the search and drawer data once the first screen has loaded.
if (document.readyState === "complete") loadDetailData().catch(() => {});
else window.addEventListener("load", () => loadDetailData().catch(() => {}), { once: true });
