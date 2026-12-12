function cellLabel(text) {
  const translated = extendedLabel(text);
  if (!extendedPersian || translated !== text) return translated;
  const source = normalizeExtended(text);
  const position = source.match(/^Question (\d+) of (\d+) · (\d+) answered$/);
  if (position) {
    return `پرسش ${position[1]} از ${position[2]} · ${position[3]} پاسخ داده شده`;
  }
  const score = source.match(/^Score (\d+) \/ (\d+) · Question (\d+) of (\d+)$/);
  if (score) {
    return `نمره ${score[1]} از ${score[2]} · پرسش ${score[3]} از ${score[4]}`;
  }
  const question = source.match(/^Go to question (\d+)(?: \((answered|unanswered)\))?$/);
  if (question) {
    const status = {answered: " (پاسخ داده شده)", unanswered: " (بی‌پاسخ)"};
    return `رفتن به پرسش ${question[1]}${status[question[2]] || ""}`;
  }
  const milestones = source.match(/^(\d+) of (\d+) learning milestones completed$/);
  if (milestones) {
    return `${milestones[1]} مورد از ${milestones[2]} هدف یادگیری انجام شده است`;
  }
  return text;
}

function trackCellReading() {
  const headings = [...extendedRoot.querySelectorAll("[data-section][id]")];
  const resume = extendedRoot.querySelector("#resume");
  let pending = false;
  let saveTimer;

  function showResume() {
    const section = headings.find(heading => heading.id === state.lastHeading);
    resume.hidden = !section;
    if (section) resume.href = "#" + section.id;
  }

  function update() {
    pending = false;
    if (scrollY <= 100) return;
    const distance = document.documentElement.scrollHeight - innerHeight;
    if (distance > 0) state.read = Math.max(state.read, Math.min(100, Math.round(100 * scrollY / distance)));
    const current = headings.findLast(heading => heading.getBoundingClientRect().top <= 104);
    if (current) state.lastHeading = current.id;
    showResume();
    clearTimeout(saveTimer);
    saveTimer = setTimeout(save, 180);
  }

  addEventListener("scroll", () => {
    if (pending) return;
    pending = true;
    requestAnimationFrame(update);
  }, {passive: true});
  addEventListener("pagehide", save);
  showResume();
  if (!persisted) {
    $("#storage-status").textContent = cellLabel("Browser storage is unavailable. Export progress to keep a copy.");
  }
}
