const root = document.documentElement;
const preferenceKey = "bioem.preferences.v1";
const progressKey = "bioem.reading.v1";
const defaults = {
  standard: { course: true, outline: true },
  focus: { course: false, outline: false },
  lab: { course: false, outline: false },
  lecture: { course: false, outline: true },
};
const mobile = matchMedia("(max-width: 850px)");

function readState(key) {
  try {
    const value = JSON.parse(localStorage.getItem(key) || "{}");
    return value && typeof value === "object" && !Array.isArray(value) ? value : {};
  } catch {
    return {};
  }
}

function saveState(key, value) {
  try { localStorage.setItem(key, JSON.stringify(value)); } catch {}
}

const preferences = readState(preferenceKey);

function mountTheme() {
  const button = document.querySelector("[data-theme-button]");
  function apply() {
    const theme = preferences.theme === "dark" ? "dark" : "light";
    root.dataset.theme = theme;
    button.setAttribute("aria-pressed", String(theme === "dark"));
  }
  button.hidden = false;
  button.addEventListener("click", () => {
    preferences.theme = root.dataset.theme === "dark" ? "light" : "dark";
    saveState(preferenceKey, preferences);
    apply();
  });
  apply();
}

function mountReader(reader) {
  const grid = reader.querySelector(".reader-grid");
  const toolbar = reader.querySelector(".reader-toolbar");
  const selector = reader.querySelector("[data-mode-select]");
  const panels = Object.fromEntries([...grid.querySelectorAll(".reader-panel")].map((panel) => [panel.id.split("-")[0], panel]));
  const toggles = Object.fromEntries([...toolbar.querySelectorAll("[data-panel-toggle]")].map((button) => [button.dataset.panelToggle, button]));
  const background = [
    document.querySelector(".site-header"), document.querySelector(".site-footer"),
    document.querySelector(".skip-link"), document.querySelector("main"), toolbar,
  ];
  let drawer = "";
  let mode = Object.hasOwn(defaults, preferences.mode) ? preferences.mode : "standard";

  function apply() {
    const settings = { ...defaults[mode], ...preferences.panels?.[mode] };
    root.dataset.mode = mode;
    selector.value = mode;
    root.toggleAttribute("data-drawer", Boolean(drawer));
    background.forEach((element) => { element.inert = Boolean(drawer); });
    for (const [name, panel] of Object.entries(panels)) {
      const open = mobile.matches ? drawer === name : settings[name];
      panel.hidden = !open;
      toggles[name].setAttribute("aria-expanded", String(open));
      grid.toggleAttribute(`data-hide-${name}`, !open);
      if (drawer === name) {
        panel.setAttribute("role", "dialog");
        panel.setAttribute("aria-modal", "true");
      } else {
        panel.removeAttribute("role");
        panel.removeAttribute("aria-modal");
      }
    }
  }

  function closeDrawer(restoreFocus = true) {
    const previous = drawer;
    drawer = "";
    apply();
    if (restoreFocus && previous) toggles[previous].focus();
  }

  for (const [name, button] of Object.entries(toggles)) {
    button.hidden = false;
    button.addEventListener("click", () => {
      if (mobile.matches) {
        drawer = name;
        apply();
        panels[name].querySelector("[data-panel-close]").focus();
      } else {
        const open = button.getAttribute("aria-expanded") === "true";
        preferences.panels = { ...preferences.panels,
          [mode]: { ...preferences.panels?.[mode], [name]: !open } };
        saveState(preferenceKey, preferences);
        apply();
      }
    });
    panels[name].querySelector("[data-panel-close]").addEventListener("click", () => closeDrawer());
  }

  selector.parentElement.hidden = false;
  selector.addEventListener("change", () => {
    mode = selector.value;
    preferences.mode = mode;
    saveState(preferenceKey, preferences);
    apply();
  });
  mobile.addEventListener("change", () => closeDrawer(Boolean(drawer)));
  document.addEventListener("pointerdown", (event) => {
    if (drawer && !panels[drawer].contains(event.target)) closeDrawer();
  });
  document.addEventListener("keydown", (event) => {
    if (!drawer) return;
    if (event.key === "Escape") {
      event.preventDefault();
      closeDrawer();
    }
    if (event.key === "Tab") {
      const focusable = [...panels[drawer].querySelectorAll("button, summary, a[href]")]
        .filter((element) => {
          const disclosure = element.closest("details:not([open])");
          return element.getClientRects().length && (!disclosure || element.matches("summary"));
        });
      const first = focusable[0];
      const last = focusable.at(-1);
      const edge = event.shiftKey ? first : last;
      if (document.activeElement === edge) {
        event.preventDefault();
        (event.shiftKey ? last : first).focus();
      }
    }
  });
  const links = [...reader.querySelectorAll(".outline-panel a[href^='#']")];
  const headings = links.map((link) => document.getElementById(link.hash.slice(1)));
  function highlight() {
    if (!links.length) return;
    const threshold = document.querySelector(".site-header").getBoundingClientRect().height + 45;
    let active = 0;
    for (const [index, heading] of headings.entries()) {
      if (heading && heading.getBoundingClientRect().top <= threshold) active = index;
    }
    const linked = links.findIndex((link) => link.hash === location.hash);
    if (linked > active && headings[linked]?.getBoundingClientRect().top < innerHeight * .85) {
      active = linked;
    }
    links.forEach((link, index) => {
      if (index === active) link.setAttribute("aria-current", "location");
      else link.removeAttribute("aria-current");
    });
  }
  let pending = false;
  window.addEventListener("scroll", () => {
    if (pending) return;
    pending = true;
    requestAnimationFrame(() => { pending = false; highlight(); });
  }, { passive: true });
  window.addEventListener("hashchange", highlight);
  for (const [index, link] of links.entries()) {
    link.addEventListener("click", () => {
      if (drawer) closeDrawer(false);
      if (headings[index]) {
        headings[index].tabIndex = -1;
        headings[index].focus({ preventScroll: true });
      }
    });
  }
  const print = reader.querySelector("[data-print]");
  if (print) {
    print.hidden = false;
    print.addEventListener("click", () => window.print());
  }
  apply();
  highlight();
}

function normalize(text) {
  return text.toLowerCase().normalize("NFKD").replace(/\p{M}/gu, "")
    .replace(/[يى]/g, "ی").replace(/ك/g, "ک").replace(/\u200c/g, "");
}

const isPersian = root.lang === "fa";

function mountFieldPreview(preview) {
  const picture = preview.querySelector(".hero-illustration");
  const button = preview.querySelector(".field-toggle");
  const field = preview.querySelector(".applied-field");
  function apply(on) {
    field.hidden = !on;
    button.setAttribute("aria-pressed", String(on));
  }
  button.hidden = false;
  button.addEventListener("click", () => apply(field.hidden));
  picture.addEventListener("wheel", (event) => {
    if (!event.ctrlKey && event.deltaY) apply(event.deltaY > 0);
  }, { passive: true });
}

function mountSearch() {
  const button = document.querySelector("[data-search-open]");
  const dialog = document.querySelector("[data-search-dialog]");
  const input = dialog.querySelector("input");
  const results = dialog.querySelector("[data-search-results]");
  const status = dialog.querySelector("[data-search-status]");
  let index;

  function render() {
    results.replaceChildren();
    const query = normalize(input.value.trim());
    if (!query) {
      status.textContent = isPersian ? "موضوع یا عنوان یک درس را وارد کنید." : "Enter a topic or lesson title.";
      return;
    }
    if (!Array.isArray(index)) {
      status.textContent = index === false
        ? (isPersian ? "جست‌وجو موقتاً در دسترس نیست." : "Search is temporarily unavailable.")
        : (isPersian ? "در حال بارگیری فهرست جست‌وجو…" : "Loading the search index…");
      return;
    }
    const words = query.split(/\s+/);
    const matches = index.map((row) => {
      const title = normalize(row.title);
      const description = normalize(`${row.description} ${row.text}`);
      if (!words.every((word) => title.includes(word) || description.includes(word))) return null;
      return { row, rank: Number(title.includes(query)) * 10 + words.filter((word) => title.includes(word)).length };
    }).filter(Boolean).sort((a, b) => b.rank - a.rank);
    const visible = matches.slice(0, 12);
    status.textContent = isPersian
      ? (visible.length ? `${visible.length} نتیجه از ${matches.length} مورد` : "نتیجه‌ای یافت نشد.")
      : !visible.length ? "No results found." : matches.length > visible.length
      ? `Showing ${visible.length} of ${matches.length} results. Refine your search to see others.`
      : `${visible.length} ${visible.length === 1 ? "result" : "results"}.`;
    for (const { row } of visible) {
      const item = document.createElement("li");
      const link = document.createElement("a");
      link.href = row.route;
      link.textContent = row.title;
      if (row.description) {
        const caption = document.createElement("small");
        caption.textContent = row.description;
        link.append(caption);
      }
      item.append(link);
      results.append(item);
    }
  }
  async function open() {
    if (dialog.open || root.hasAttribute("data-drawer")) return;
    dialog.showModal();
    input.focus();
    if (Array.isArray(index)) return;
    index = null;
    render();
    try {
      const response = await fetch(dialog.dataset.index);
      if (!response.ok) throw new Error("Search index unavailable");
      index = await response.json();
    } catch { index = false; }
    render();
  }

  button.hidden = false;
  button.addEventListener("click", open);
  dialog.querySelector("[data-search-close]").addEventListener("click", () => dialog.close());
  dialog.addEventListener("close", () => button.focus());
  input.addEventListener("input", render);
  dialog.addEventListener("keydown", (event) => {
    if (!["ArrowDown", "ArrowUp"].includes(event.key)) return;
    const links = [...results.querySelectorAll("a")];
    const current = links.indexOf(document.activeElement);
    const target = event.key === "ArrowDown" ? links[current + 1] : current > 0 ? links[current - 1] : input;
    if (target) {
      event.preventDefault();
      target.focus();
    }
  });
  document.addEventListener("keydown", (event) => {
    if (event.defaultPrevented || event.target.closest("input, textarea, select, [contenteditable]")) return;
    if (event.key === "/" && !event.ctrlKey && !event.metaKey && !event.altKey ||
        event.key.toLowerCase() === "k" && (event.ctrlKey || event.metaKey)) {
      event.preventDefault();
      open();
    }
  });
}

async function mountReadingProgress() {
  const mark = document.querySelector("[data-mark-read]");
  const summary = document.querySelector("[data-progress-summary]");
  if (!mark && !summary) return;
  const state = readState(progressKey);
  let completed = new Set(Array.isArray(state.completed) ? state.completed : []);
  const route = document.body.dataset.route;
  if (mark) {
    state.last = route;
    const status = document.querySelector("[data-read-status]");
    function update() {
      const read = completed.has(route);
      mark.setAttribute("aria-pressed", String(read));
      status.textContent = isPersian
        ? (read ? "در این دستگاه خوانده شده است." : "در انتظار تکمیل.")
        : (read ? "Read on this device." : "Awaiting completion.");
      saveState(progressKey, { ...state, completed: [...completed] });
    }
    mark.hidden = false;
    mark.addEventListener("click", () => {
      if (completed.has(route)) completed.delete(route);
      else completed.add(route);
      update();
    });
    update();
    return;
  }
  try {
    const response = await fetch(new URL(isPersian ? "progress-fa.json" : "progress.json", import.meta.url));
    if (!response.ok) return;
    const lessons = await response.json();
    const continueLink = document.querySelector("[data-continue]");
    function update() {
      const count = lessons.filter((lesson) => completed.has(lesson.route)).length;
      summary.textContent = isPersian
        ? `${count} درس از ${lessons.length} درس در این دستگاه خوانده شده است.`
        : `${count} of ${lessons.length} lessons read on this device.`;
      const next = lessons.find((lesson) => lesson.route === state.last && !completed.has(lesson.route)) ||
        lessons.find((lesson) => !completed.has(lesson.route)) || lessons[0];
      continueLink.href = next.url;
    }
    const reset = document.querySelector("[data-progress-reset]");
    reset.hidden = false;
    reset.addEventListener("click", () => {
      completed = new Set();
      delete state.last;
      saveState(progressKey, { completed: [] });
      update();
    });
    update();
  } catch {}
}

root.dataset.enhanced = "";
const language = document.querySelector(".language-switch");
if (document.body.dataset.status === "published" && /^#(?:eq-1-1-|lesson-section-)/.test(location.hash)) {
  language.hash = location.hash;
}
window.addEventListener("hashchange", () => {
  if (document.body.dataset.status === "published") {
    language.hash = /^#(?:eq-1-1-|lesson-section-)/.test(location.hash) ? location.hash : "";
  }
});
mountTheme();
mountSearch();
const fieldPreview = document.querySelector("[data-field-preview]");
if (fieldPreview) mountFieldPreview(fieldPreview);
const reader = document.querySelector("[data-reader]");
if (reader) mountReader(reader);
mountReadingProgress();
if (document.body.dataset.kind === "demo") {
  const { mountDemo } = await import("./demo/demo.mjs");
  mountDemo();
}
