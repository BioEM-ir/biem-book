const compactRoot = document.querySelector(".compact-lesson");
const compactPersian = document.documentElement.lang === "fa";
const compactLabel = (label) => compactPersian && Object.hasOwn(lessonPersian, label) ? lessonPersian[label] : label;

function localizeLabel(label) {
  const meaning = label.trim().replace(/\s+/g, " ");
  const exact = compactLabel(meaning);
  if (exact !== meaning) return label.replace(label.trim(), exact);
  const question = meaning.match(/^(\d+\.) (.*)$/);
  if (question) return label.replace(meaning, question[1] + " " + compactLabel(question[2]));
  const feedback = meaning.match(/^(Correct|Correct answer: .+?)(?: — |\. )(.+)$/);
  if (feedback) return localizeLabel(feedback[1]) + " — " + compactLabel(feedback[2]);
  if (meaning.startsWith("Correct answer: ")) {
    return "پاسخ درست: " + compactLabel(meaning.slice(16));
  }
  const tally = meaning.match(/^(\d+\/12) answered$/);
  if (tally) return tally[1] + " پاسخ داده شده";
  const result = meaning.match(/^Your result: (.*)$/);
  if (result) return "نتیجهٔ شما: " + result[1];
  const progress = meaning.match(/^(\d+) of (\d+)(?: learning objectives)? completed$/);
  if (progress) return progress[1] + " هدف از " + progress[2] + " هدف یادگیری تکمیل شد";
  const wavelength = meaning.match(/^Wavelength: (.*)$/);
  if (wavelength) return "طول موج: \u2066" + wavelength[1] + "\u2069";
  const ratio = meaning.match(/^EM wavelength is ([\d,.]+) times larger in this model\.$/);
  if (ratio) return "طول موج الکترومغناطیسی در این مدل " + ratio[1] + " برابر بزرگ‌تر است.";
  if (meaning.startsWith("Angle = ")) return "زاویه = " + meaning.slice(8);
  const lessonProgress = meaning.match(/^(Lesson 1\.6 progress) — (.*)$/);
  if (lessonProgress) return compactLabel(lessonProgress[1]) + " — " + lessonProgress[2];
  const samples = meaning.match(/^(\d+) samples$/);
  if (samples) return samples[1] + " نمونه";
  const membrane = meaning.match(/^Membrane: ([\d.]+) nm$/);
  if (membrane) return "غشا: " + membrane[1] + " نانومتر";
  const component = meaning.match(/^(\d+) Hz · Amplitude ([\d.]+)$/);
  if (component) return component[1] + " هرتز · دامنه " + component[2];
  return label;
}

function refreshWidget(widget) {
  for (const chart of widget.querySelectorAll("svg")) {
    if (chart.hasAttribute("aria-label")) continue;
    const plotLabels = Array.from(chart.querySelectorAll("text"), (node) => localizeLabel(node.textContent));
    const title = widget.querySelector("h3")?.textContent ||
      widget.previousElementSibling?.textContent || widget.id;
    chart.setAttribute("role", "img");
    chart.setAttribute("aria-label", plotLabels.join(" · ") || localizeLabel(title));
  }
  if (!compactPersian) return;
  for (const option of widget.querySelectorAll("option:not([value])")) option.value = option.value;
  const texts = document.createTreeWalker(widget, NodeFilter.SHOW_TEXT);
  for (let node = texts.nextNode(); node; node = texts.nextNode()) {
    const translated = localizeLabel(node.nodeValue);
    if (node.nodeValue !== translated) node.nodeValue = translated;
  }
  for (const label of widget.querySelectorAll("input[aria-label]")) {
    label.setAttribute("aria-label", localizeLabel(label.getAttribute("aria-label")));
  }
}

for (const widget of compactRoot.querySelectorAll("[data-authored-widget]")) {
  if (widget.querySelector(".controls")) widget.classList.add("lab");
  const observe = () => observer.observe(widget, {childList: true, subtree: true});
  const observer = new MutationObserver(() => {
    observer.disconnect();
    refreshWidget(widget);
    observe();
  });
  refreshWidget(widget);
  observe();
}

for (const node of compactRoot.querySelectorAll("[data-math]")) {
  window.katex.render(node.dataset.tex, node, {
    displayMode: node.dataset.math === "block",
    strict: "ignore",
    throwOnError: true,
  });
}
compactRoot.dataset.mathReady = "true";

function revealSolutionEquation() {
  if (!location.hash.startsWith("#eq-1-" + compactRoot.dataset.lesson + "-")) return;
  const equation = document.getElementById(location.hash.slice(1));
  const solution = equation?.closest("details:not([open])");
  if (solution) {
    solution.open = true;
    equation.scrollIntoView({block: "start"});
  }
}
revealSolutionEquation();
window.addEventListener("hashchange", revealSolutionEquation);

const copyPython = compactRoot.querySelector("[data-copy-python]");
copyPython.addEventListener("click", async () => {
  const code = compactRoot.querySelector("pre code");
  try {
    await navigator.clipboard.writeText(code.textContent);
    copyPython.textContent = compactLabel("Copied Python");
  } catch {
    const selection = window.getSelection();
    const range = document.createRange();
    range.selectNodeContents(code);
    selection.removeAllRanges();
    selection.addRange(range);
    copyPython.textContent = compactLabel("Code selected");
  }
});

const offlineButton = compactRoot.querySelector("#download-lesson");
offlineButton?.addEventListener("click", () => {
  const link = document.createElement("a");
  link.href = offlineButton.dataset.originalUrl;
  link.download = offlineButton.dataset.filename;
  offlineButton.after(link);
  link.click();
  link.remove();
});
