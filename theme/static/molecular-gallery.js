function molecularGallery(captions, root) {
  "use strict";
  root ??= document.querySelector(".molecular-lesson");
  const fa = document.documentElement.lang === "fa";
  const t = (en, persian) => fa ? persian : en;
  const number = value => value.toLocaleString(fa ? "fa-IR" : "en");
  const onlineEdition = !!root.querySelector("#download-lesson");
  const media = [...root.querySelectorAll("[data-image-line]")].map((node, index) => {
    const line = node.dataset.imageLine;
    const link = node.querySelector('a[href^="https://images.openai.com/static-rsc-4/"]:not([data-image-trigger])');
    const local = node.matches(".linked-figure") ? null : node.querySelector("img");
    return {node, index, line, link, local, title: captions[line][Number(fa)]};
  });
  const create = (tag, cls, text) => {
    const element = document.createElement(tag);
    if (cls) element.className = cls;
    if (text) element.textContent = text;
    return element;
  };
  function button(label, fn, cls) {
    const el = create("button", cls, label);
    el.type = "button";
    el.addEventListener("click", fn);
    return el;
  }

  const hero = root.querySelector(".hero");
  const tools = hero.querySelector(".hero-tools");
  const intro = create("div", "molecular-intro");
  const galleryButton = button(t("Image gallery", "نگارخانه") + " · " + number(media.length),
    () => show(0), "gallery-open");
  tools.prepend(galleryButton);
  const labMenu = create("select", "lab-menu");
  const labLink = tools.querySelector('a[href="#virtual-lab-1"]');
  labMenu.setAttribute("aria-label", t("Go to a virtual laboratory", "رفتن به آزمایشگاه مجازی"));
  const headings = [...root.querySelectorAll('[id^="virtual-lab-"]')];
  labMenu.add(new Option(t("Virtual laboratories", "آزمایشگاه‌های مجازی") + " · " + number(headings.length), ""));
  for (const heading of headings) {
    const topic = heading.dataset.labLabel || heading.textContent.split("—").pop().trim();
    const index = heading.id.slice("virtual-lab-".length);
    labMenu.add(new Option(number(Number(index)) + " · " + topic, heading.id));
  }
  labMenu.addEventListener("change", () => {
    if (!labMenu.value) return;
    const target = document.getElementById(labMenu.value);
    labMenu.selectedIndex = 0;
    location.hash = target.id;
    target.focus({preventScroll: true});
    target.scrollIntoView();
  });
  labLink.replaceWith(labMenu);
  // Keep the source preface and equation index close at hand without pushing the cover down.
  const meta = root.querySelector(".meta");
  if (meta) {
    intro.append(...root.querySelectorAll(".equation-index, .preface"));
    if (intro.childNodes.length) meta.after(intro);
  }

  const modal = create("dialog", "molecular-viewer");
  modal.setAttribute("aria-label", t("Lesson image gallery", "نگارخانهٔ درس"));
  const head = create("div", "viewer-head");
  const close = button(t("Close", "بستن"), () => modal.close());
  close.autofocus = true;
  const picker = create("select");
  picker.setAttribute("aria-label", t("Choose image", "انتخاب تصویر"));
  const count = create("span", "viewer-count");
  count.dir = "ltr";
  count.setAttribute("aria-live", "polite");
  const stage = create("div", "viewer-stage");
  const footer = create("div", "viewer-footer");
  const zooms = create("div", "viewer-controls");
  zooms.dir = "ltr";
  const switcher = create("div", "viewer-controls");
  const previous = button(fa ? "→" : "←", () => move(-1));
  const next = button(fa ? "←" : "→", () => move(1));
  previous.setAttribute("aria-label", t("Previous image", "تصویر قبلی"));
  next.setAttribute("aria-label", t("Next image", "تصویر بعدی"));
  const smaller = button("−", () => zoom(1 / 1.4));
  const larger = button("+", () => zoom(1.4));
  smaller.setAttribute("aria-label", t("Zoom out", "کوچک‌نمایی"));
  larger.setAttribute("aria-label", t("Zoom in", "بزرگ‌نمایی"));
  const fit = button(t("Fit", "اندازهٔ قاب"), () => zoom(1 / scale));
  const variant = button("", () => render(!original));
  const jump = button(t("Find in lesson", "نمایش در درس"), () => {
    const item = media[current];
    modal.close();
    location.hash = item.node.id;
    item.node.scrollIntoView({block: "center"});
    item.trigger?.focus({preventScroll:true});
  });
  const source = create("a", "", t("Open original link", "باز کردن پیوند اصلی"));
  source.target = "_blank";
  source.rel = "noopener noreferrer";
  const description = create("div", "viewer-description");
  const credit = create("div", "viewer-credit");
  head.append(picker, close);
  switcher.append(previous, count, next);
  zooms.append(smaller, fit, larger);
  footer.append(switcher, zooms, variant, jump, source);
  modal.append(head, stage, footer, description, credit);
  root.append(modal);
  let current = 0, original = false, art, scale = 1, x = 0, y = 0;
  let pointers = new Map(), distance = 0;
  function paint() {
    const maxX = Math.max(0, (art.clientWidth * scale - stage.clientWidth) / 2);
    const maxY = Math.max(0, (art.clientHeight * scale - stage.clientHeight) / 2);
    x = Math.min(maxX, Math.max(-maxX, x));
    y = Math.min(maxY, Math.max(-maxY, y));
    art.style.transform = 'translate(' + x + 'px,' + y + 'px) scale(' + scale + ')';
    stage.classList.toggle("magnified", scale > 1);
    smaller.disabled = scale <= 1;
    larger.disabled = scale >= 8;
    fit.textContent = scale <= 1 ? t("Fit", "اندازهٔ قاب") : number(Math.round(scale * 100)) + "%";
    fit.setAttribute("aria-label", t("Fit image to viewer", "جا دادن تصویر در قاب"));
  }
  function zoom(factor, offsetX = 0, offsetY = 0) {
    const last = scale;
    scale = Math.min(8, Math.max(1, scale * factor));
    x = offsetX - (offsetX - x) * scale / last;
    y = offsetY - (offsetY - y) * scale / last;
    paint();
  }
  stage.addEventListener("wheel", event => {
    if (event.ctrlKey || event.metaKey) return;
    event.preventDefault();
    const r = stage.getBoundingClientRect();
    zoom(event.deltaY < 0 ? 1.15 : 1 / 1.15, event.clientX-r.left-r.width/2, event.clientY-r.top-r.height/2);
  }, {passive:false});
  stage.addEventListener("dblclick", () => zoom(scale > 1 ? 1 / scale : 2));
  function gap() {
    const [a, b] = pointers.values();
    return Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY);
  }
  stage.addEventListener("pointerdown", event => {
    if (event.target.closest("button,a")) return;
    stage.setPointerCapture(event.pointerId);
    pointers.set(event.pointerId, event);
    if (pointers.size === 2) distance = gap();
  });
  stage.addEventListener("pointermove", event => {
    const last = pointers.get(event.pointerId);
    if (!last) return;
    pointers.set(event.pointerId, event);
    if (pointers.size === 2) {
      const now = gap();
      if (distance > 0) zoom(now / distance);
      distance = now;
    } else {
      x += event.clientX - last.clientX;
      y += event.clientY - last.clientY;
      paint();
    }
  });
  stage.addEventListener("lostpointercapture", event => pointers.delete(event.pointerId));
  modal.addEventListener("keydown", event => {
    if (event.target.matches("select") || event.metaKey || event.ctrlKey || event.altKey) return;
    if (event.shiftKey && event.key.startsWith("Arrow")) {
      x += event.key === "ArrowLeft" ? 45 : event.key === "ArrowRight" ? -45 : 0;
      y += event.key === "ArrowUp" ? 45 : event.key === "ArrowDown" ? -45 : 0;
      paint();
    } else if (event.key === "ArrowRight") move(fa ? -1 : 1);
    else if (event.key === "ArrowLeft") move(fa ? 1 : -1);
    else if (event.key === "+" || event.key === "=") zoom(1.4);
    else if (event.key === "-") zoom(1 / 1.4);
    else if (event.key === "0") zoom(1 / scale);
    else return;
    event.preventDefault();
  });
  modal.addEventListener("close", () => {
    stage.replaceChildren();
    pointers.clear();
  });
  window.addEventListener("resize", () => { if (modal.open) paint(); });
  picker.addEventListener("change", () => show(picker.selectedIndex));
  function move(delta) {
    show((current + media.length + delta) % media.length);
  }
  function show(index, preferOriginal = false) {
    current = index;
    if (!modal.open) modal.showModal();
    render(preferOriginal || !media[current].local);
  }
  function render(useOriginal) {
    original = useOriginal;
    const item = media[current];
    picker.selectedIndex = current;
    count.textContent = number(current + 1) + " / " + number(media.length);
    source.href = item.link.href;
    variant.hidden = !item.local;
    variant.textContent = original ? t("Book figure", "شکل کتاب") : t("Original preview", "پیش‌نمایش اصلی");
    description.textContent = original ? item.title : item.local.alt;
    credit.textContent = original
      ? t("Linked preview · ", "پیش‌نمایش پیوندشده · ") + item.sourceTitle
      : item.attribution;
    const status = create("div", "viewer-status", t("Loading image…", "در حال بارگیری تصویر…"));
    status.setAttribute("role", "status");
    stage.replaceChildren(status);
    const image = new Image();
    art = image;
    image.alt = description.textContent;
    image.draggable = false;
    image.referrerPolicy = "no-referrer";
    image.onload = () => {
      if (image !== art || !modal.open) return;
      status.remove();
      stage.append(image);
      paint();
    };
    image.onerror = () => {
      if (image !== art || !modal.open) return;
      status.textContent = t("Image unavailable. Check your connection or open the source link.",
        "تصویر در دسترس نیست. اتصال اینترنت را بررسی کنید یا پیوند اصلی را باز کنید.");
      status.append(button(t("Retry", "تلاش دوباره"), () => render(original)));
    };
    scale = 1;
    x = y = 0;
    paint();
    image.src = original ? item.link.href : item.local.src;
  }

  // Linked previews keep their original URLs. Never fetch them automatically from the offline book.
  const sourceText = t("Source", "منبع");
  const openText = t("Enlarge", "بزرگ‌نمایی");
  function enhanceEmbeddedPreview(item) {
    const opener = item.node.querySelector("[data-image-trigger]");
    const image = opener.querySelector("img");
    const trigger = button("", () => show(item.index, true), "preview-button");
    trigger.setAttribute("aria-label", openText + " · " + item.title);
    opener.replaceWith(trigger);
    trigger.append(image);
    item.trigger = trigger;
    function showUnavailable() {
      trigger.classList.add("missing");
      const retry = t("Retry image", "تلاش دوباره برای تصویر");
      trigger.textContent = retry;
      trigger.setAttribute("aria-label", retry + " · " + item.title);
    }
    image.addEventListener("error", showUnavailable, {once: true});
    if (image.complete && !image.naturalWidth) showUnavailable();
  }

  function addPreview(item) {
    const details = item.node;
    const figure = create("figure", "linked-figure");
    const trigger = button("", () => show(item.index, true), "preview-button");
    trigger.setAttribute("aria-label", openText + " · " + item.title);
    const caption = create("figcaption");
    const summary = details.querySelector("summary");
    const originalTitle = create("strong", "", summary.textContent);
    summary.textContent = sourceText;
    summary.after(originalTitle);
    details.before(figure);
    figure.dataset.imageLine = item.line;
    delete details.dataset.imageLine;
    caption.append(create("span", "preview-title", item.title), details);
    figure.append(trigger, caption);
    item.node = figure;
    item.trigger = trigger;
    if (onlineEdition) {
      const image = new Image();
      image.loading = "lazy";
      image.decoding = "async";
      image.referrerPolicy = "no-referrer";
      image.alt = item.title;
      const hint = create("span", "preview-hint", t("Loading preview…", "بارگیری تصویر…"));
      image.onload = () => hint.remove();
      image.onerror = () => {
        image.remove();
        trigger.classList.add("missing");
        hint.textContent = t("Retry online preview", "تلاش دوباره برای پیش‌نمایش");
      };
      trigger.append(hint, image);
      image.src = item.link.href;
    } else {
      trigger.classList.add("missing");
      trigger.textContent = t("View online preview", "نمایش پیش‌نمایش آنلاین");
    }
  }

  for (const item of media) {
    const figure = item.node;
    const {index, local, title} = item;
    picker.add(new Option(number(index + 1) + " · " + title, String(index)));
    const sourceLabel = figure.querySelector(".source-reference strong") ?? figure.querySelector("summary");
    item.sourceTitle = sourceLabel?.textContent.trim() || title;
    if (item.sourceTitle.includes("reCAPTCHA")) item.sourceTitle = t("Source unidentified", "منبع نامشخص");
    if (figure.matches(".linked-figure")) enhanceEmbeddedPreview(item);
    else if (figure.matches("details")) addPreview(item);
    else {
      const caption = figure.querySelector("figcaption");
      item.attribution = caption.textContent.split(item.link.textContent)[0].trim();
      const openPreview = button(t("View original preview", "نمایش پیش‌نمایش اصلی"),
        () => show(index, true), "view-original");
      if (local) {
        const trigger = figure.querySelector("[data-figure]");
        trigger.removeAttribute("data-figure");
        trigger.addEventListener("click", () => show(index));
        item.trigger = trigger;
        if (index === 0) {
          local.loading = "eager";
          local.fetchPriority = "high";
        }
      } else item.trigger = openPreview;
      caption.append(openPreview);
    }
    item.node.id = "picture-" + item.line;
  }

  // Keep consecutive comparisons together. Preserve full attribution and the unaltered lesson sequence.
  for (const item of media) {
    const node = item.node;
    if (!node.parentElement.matches("article, .membrane-lesson, [data-gallery-group]") || !node.matches(".linked-figure,.extended-figure") ||
        node.querySelector("video")) continue;
    const peers = [node];
    let sibling = node.nextElementSibling;
    while (sibling?.matches(".linked-figure,.extended-figure") && !sibling.querySelector("video")) {
      peers.push(sibling);
      sibling = sibling.nextElementSibling;
    }
    if (peers.length === 1) continue;
    const row = create("div", item.index === 0 ? "preview-row preview-cover" : "preview-row");
    node.before(row);
    for (const peer of peers) {
      const caption = peer.querySelector("figcaption");
      if (peer.matches(".extended-figure")) {
        const details = create("details", "source-reference");
        details.append(create("summary", "", sourceText), ...caption.childNodes);
        const title = peer.querySelector("img").alt;
        caption.append(create("span", "preview-title", peer === node && item.index === 0 ? item.title : title), details);
      }
      row.append(peer);
    }
  }
}
