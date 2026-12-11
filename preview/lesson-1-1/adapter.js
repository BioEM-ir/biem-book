// The static export and the interactive renderer share the same presentation adapter.
function lessonText(value) {
  if (document.documentElement.lang !== "fa") return value;
  const key = value.replace(/\s+/g, " ").trim();
  const match = key.match(/^Permanent link to Equation ([\d.]+)$/);
  const answered = key.match(/^(\d+\/\d+) answered$/);
  const correct = key.match(/^Correct answer: (.+)$/);
  const translation = Object.hasOwn(persianLesson, key) ? persianLesson[key]
    : match ? "پیوند پایدار به معادلهٔ " + match[1]
    : answered ? answered[1] + " پاسخ داده‌شده"
    : correct ? "پاسخ درست: " + lessonText(correct[1])
    : value;
  return value.replace(/\S(?:[\s\S]*\S)?/, translation.trim());
}

function localizeLesson(root) {
  if (!root || document.documentElement.lang !== "fa") return;
  const textNodes = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
    acceptNode: (text) => text.parentElement.closest(".tex") ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT,
  });
  for (let text; (text = textNodes.nextNode());) {
    const raw = text.data;
    text.data = lessonText(raw);
    if (text.data === raw && text.parentElement.matches(".radio span, .ui-title, .lesson-equation-number")
      && /\d/.test(raw)) {
      text.parentElement.dir = "ltr";
    }
  }
  for (const element of root.querySelectorAll("[alt], [title], [aria-label], [placeholder]")) {
    for (const attr of ["alt", "title", "aria-label", "placeholder"]) {
      if (element.hasAttribute(attr)) element.setAttribute(attr, lessonText(element.getAttribute(attr)));
    }
  }
}

function markLectureCallout(element, kind, title) {
  const label = document.createElement("span");
  label.className = "lecture-callout-label";
  label.textContent = title;
  element.classList.add("lecture-callout", "lecture-" + kind);
  element.prepend(label);
}

function adaptLessonPart(section, partIndex) {
  const syllabus = section.querySelector(".ui-card");
  if (partIndex === 1 && syllabus) syllabus.id = "syllabus-source";
  const membraneExample = partIndex === 54;
  if (membraneExample) markLectureCallout(section, "example", "Worked example · Membrane electric field");
  for (const paragraph of section.querySelectorAll(":scope > p")) {
    if (paragraph.textContent.startsWith("However, this does not mean magnetic fields")) {
      markLectureCallout(paragraph, "caution", "Caution");
    }
  }
  [...section.querySelectorAll("h1, h2, h3")].forEach((original, index) => {
    let heading = original;
    if (original.tagName === "H1") {
      heading = document.createElement("h2");
      heading.append(...original.childNodes);
      original.replaceWith(heading);
    }
    heading.id = `lesson-section-${partIndex + 1}-${index + 1}`;
  });

  for (const table of section.querySelectorAll("table")) {
    const scroller = document.createElement("div");
    scroller.className = "table-scroll";
    scroller.tabIndex = 0;
    scroller.setAttribute("role", "region");
    scroller.setAttribute("aria-label", "Scrollable lesson table");
    table.before(scroller);
    scroller.append(table);
  }

  [...section.querySelectorAll('.tex[data-display="true"]')].forEach((math, index) => {
    const row = document.createElement("span");
    row.className = "lesson-equation";
    math.before(row);
    row.append(math);
    math.tabIndex = 0;
    math.setAttribute("role", "group");
    math.setAttribute("aria-label", "Displayed equation");

    const entry = equationReferences[`${partIndex}:${index}`];
    if (!entry) return;
    row.classList.add("is-numbered");
    row.id = entry.anchor;
    const link = document.createElement("a");
    link.className = "lesson-equation-number";
    link.href = `#${entry.anchor}`;
    link.setAttribute("aria-label", `Permanent link to Equation ${entry.number}`);
    link.textContent = `(${entry.number})`;
    row.append(link);

    const paragraph = row.parentElement;
    if (!membraneExample && paragraph.matches("p") && math.dataset.tex.trim().startsWith("\\boxed{")) {
      markLectureCallout(paragraph, "equation", "Key equation");
    }
  });

  for (const figure of section.querySelectorAll("figure.visual")) {
    const supplement = previewMedia[figure.title];
    const imageLink = figure.querySelector(".image-link");
    const original = imageLink.querySelector("img");
    const caption = figure.querySelector("figcaption");
    if (publicEdition && original) {
      const fileLink = document.createElement("a");
      fileLink.href = original.getAttribute("src");
      fileLink.dataset.originalImage = "";
      fileLink.target = "_blank";
      fileLink.rel = "noopener";
      fileLink.textContent = "Original image file";
      caption.append(" · ", fileLink);
      original.remove();
    }
    if (!supplement) continue;

    const picture = document.createElement("img");
    picture.loading = "lazy";
    picture.decoding = "async";
    picture.src = supplement.src;
    picture.alt = supplement.alt;
    picture.setAttribute("onload", "this.previousElementSibling.hidden=true");
    picture.setAttribute("onerror", "this.hidden=true");
    picture.dataset.supplement = "";
    imageLink.insertBefore(picture, publicEdition ? null : original);

    const credit = document.createElement("span");
    credit.className = "pilot-visual-credit";
    const attribution = document.createElement("a");
    attribution.href = supplement.source;
    attribution.target = "_blank";
    attribution.rel = "noopener";
    attribution.textContent = supplement.credit;
    const license = document.createElement("a");
    license.href = supplement.license_url;
    license.target = "_blank";
    license.rel = "noopener";
    license.textContent = supplement.license;
    credit.append("Image credit · ", attribution, " · ", license);
    caption.append(credit);
  }
  localizeLesson(section);
}

function typesetLessonMath(root) {
  for (const math of root.querySelectorAll(".tex")) {
    if (math.querySelector(".katex")) continue;
    // Some generated widget captions escaped the TeX command backslash twice.
    const latex = math.dataset.tex.replace(/\\\\(?=[A-Za-z])/g, "\\");
    window.katex.render(latex, math, {
      displayMode: math.dataset.display === "true",
      throwOnError: true,
      strict: "ignore",
    });
  }
}

function revealReferencedEquation() {
  if (!location.hash.startsWith("#eq-1-1-")) return;
  const target = document.getElementById(location.hash.slice(1));
  if (!target) return;
  const details = target.closest("details:not([open])");
  if (details) {
    details.open = true;
    target.scrollIntoView({ block: "start" });
  }
}
window.addEventListener("hashchange", revealReferencedEquation);
