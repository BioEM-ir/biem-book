const extendedPersian = document.documentElement.lang === "fa";
const normalizeExtended = text => String(text ?? "").trim().replace(/\s+/g, " ");

function extendedLabel(text) {
  if (!extendedPersian) return text;
  const source = normalizeExtended(text);
  if (!source) return text;
  let translation = extendedFa[source];
  if (!translation) {
    const numbered = source.match(/^(\d+\.) (.+)$/);
    const answered = source.match(/^(\d+)\s*\/\s*(\d+) answered$/);
    const completed = source.match(/^(\d+) of (\d+) learning tasks completed$/);
    const score = source.match(/^(?:Score|Your result|Result)\s*[:—]\s*(.+)$/);
    const feedback = source.match(/^(Correct|Incorrect|Correct answer)(?:[. :]|\s+—\s+)\s*(.+)$/);
    if (numbered && extendedFa[numbered[2]]) translation = numbered[1] + " " + extendedFa[numbered[2]];
    if (answered) translation = answered[1] + "/" + answered[2] + " پاسخ داده شده";
    if (completed) translation = completed[1] + " مورد از " + completed[2] + " فعالیت مطالعه انجام شد";
    if (score) translation = "نتیجهٔ ارزشیابی: " + score[1];
    if (feedback) translation = extendedFa[feedback[1]] + " — " + (extendedFa[feedback[2]] || feedback[2]);
  }
  return translation ? text.replace(text.trim(), translation) : text;
}

function labelChart(chart, fallback) {
  if (chart.hasAttribute("aria-label")) {
    chart.setAttribute("aria-label", extendedLabel(chart.getAttribute("aria-label")));
    return;
  }
  const text = [...chart.querySelectorAll("text,title")].map(node => extendedLabel(node.textContent)).join(" · ");
  if (text || fallback) {
    chart.setAttribute("role", "img");
    chart.setAttribute("aria-label", text || fallback);
  }
}

function labelControl(input, widget) {
  const preceding = input.previousElementSibling;
  const labelElement = input.labels?.[0];
  const name = labelElement?.querySelector("span")?.firstChild?.textContent
    || labelElement?.textContent
    || preceding?.querySelector(".label, .ui-label")?.textContent
    || preceding?.firstElementChild?.textContent
    || preceding?.textContent
    || input.closest(".control, .slider, .ui-row, .row, .ui-box")?.querySelector("label, .ui-text, b, strong, small")?.textContent
    || input.parentElement.previousElementSibling?.textContent;
  const fallback = widget.querySelector("[role=heading],h3,h4,.title,.ui-title")?.textContent || widget.id;
  const existing = normalizeExtended(input.getAttribute("aria-label"));
  const label = existing && existing !== "Adjust parameter" && existing !== "Select field"
    ? existing : normalizeExtended(name) || normalizeExtended(fallback) || existing;
  if (label) input.setAttribute("aria-label", extendedLabel(label));
}

function refreshExtendedWidget(widget) {
  for (const title of widget.querySelectorAll(".ui-title, .title")) {
    if (title.closest("p,li,button,label")) continue;
    if (!title.matches("h1,h2,h3,h4")) {
      title.setAttribute("role", "heading");
      title.setAttribute("aria-level", "3");
    }
  }
  for (const chart of widget.querySelectorAll("svg")) {
    const fallback = widget.querySelector("h3,.title,.ui-title")?.textContent || widget.id;
    labelChart(chart, extendedLabel(fallback));
  }
  for (const control of widget.querySelectorAll("input[type=range], select")) labelControl(control, widget);
  if (!extendedPersian) return;
  for (const option of widget.querySelectorAll("option:not([value])")) option.value = option.value;
  const texts = document.createTreeWalker(widget, NodeFilter.SHOW_TEXT, {
    acceptNode: node => node.parentElement.closest("script,style,math,pre,code")
      ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT,
  });
  for (let node = texts.nextNode(); node; node = texts.nextNode()) {
    const translation = extendedLabel(node.nodeValue);
    if (node.nodeValue !== translation) node.nodeValue = translation;
  }
  for (const item of widget.querySelectorAll("[title]")) item.title = extendedLabel(item.title);
}

function watchExtendedWidget(widget) {
  const options = {childList: true, subtree: true, characterData: true};
  const observer = new MutationObserver(() => {
    observer.disconnect();
    refreshExtendedWidget(widget);
    observer.observe(widget, options);
  });
  refreshExtendedWidget(widget);
  observer.observe(widget, options);
}
for (const widget of extendedRoot.querySelectorAll("[data-authored-widget]")) watchExtendedWidget(widget);
for (const chart of extendedRoot.querySelectorAll("svg")) {
  if (!chart.closest("[data-authored-widget]")) {
    labelChart(chart, extendedLabel(chart.closest("figure")?.querySelector("figcaption")?.textContent || ""));
    refreshExtendedWidget(chart);
  }
}
for (const play of extendedRoot.querySelectorAll(".play")) {
  if (!extendedPersian) continue;
  const refresh = () => {
    const translated = extendedLabel(play.textContent);
    if (translated !== play.textContent) play.textContent = translated;
  };
  refresh();
  const observer = new MutationObserver(refresh);
  observer.observe(play, {childList: true, characterData: true});
}

for (const element of extendedRoot.querySelectorAll("[data-math]")) {
  window.katex.render(element.dataset.tex, element, {
    displayMode: element.dataset.math === "block", strict: "ignore", throwOnError: true,
  });
}
extendedRoot.dataset.mathReady = "true";

function revealExtendedEquation() {
  const anchor = location.hash.slice(1);
  const chapter = extendedRoot.dataset.chapter || "1";
  if (!anchor.startsWith(`eq-${chapter}-${extendedRoot.dataset.lesson}-`)) return;
  const equation = document.getElementById(anchor);
  if (!equation) return;
  let opened = false;
  for (let parent = equation.parentElement; parent && parent !== extendedRoot; parent = parent.parentElement) {
    if (parent.matches("details:not([open])")) {
      parent.open = true;
      opened = true;
    }
  }
  if (opened) equation.scrollIntoView({block: "start"});
}
revealExtendedEquation();
window.addEventListener("hashchange", revealExtendedEquation);

const extendedDialog = extendedRoot.querySelector(".extended-copy");
const extendedTextarea = extendedDialog.querySelector("textarea");
const extendedStatus = extendedDialog.querySelector(".status");

async function copyExtendedText(text, button) {
  try {
    await navigator.clipboard.writeText(text);
    const original = button.textContent;
    button.textContent = extendedLabel("Copied");
    setTimeout(() => { button.textContent = original; }, 1200);
  } catch {
    extendedTextarea.value = text;
    if (!extendedDialog.open) extendedDialog.showModal();
    extendedTextarea.select();
  }
}

extendedDialog.querySelector(".copy").addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(extendedTextarea.value);
    extendedStatus.textContent = extendedLabel("Copied");
  } catch {
    extendedTextarea.select();
    if (document.execCommand("copy")) extendedStatus.textContent = extendedLabel("Copied");
  }
});
extendedDialog.addEventListener("close", () => { extendedStatus.textContent = ""; });

extendedRoot.addEventListener("click", (event) => {
  const button = event.target.closest("[data-copy-code]");
  if (button) copyExtendedText(button.closest(".codewrap").querySelector("pre code").textContent, button);
  const offline = event.target.closest("#download-lesson");
  if (offline) {
    const link = document.createElement("a");
    link.href = offline.dataset.originalUrl;
    link.download = offline.dataset.filename;
    offline.after(link);
    link.click();
    link.remove();
  }
});
