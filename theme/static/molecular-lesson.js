function molecularLabel(text) {
  const translated = extendedLabel(text);
  if (!extendedPersian || translated !== text) return translated;
  const source = normalizeExtended(text);
  const assessment = source.match(/^Question (\d+) of (\d+) · (\d+) answered(?: · Score (\d+)\/(\d+))?$/);
  if (assessment) {
    const [, position, total, answered, score, maximum] = assessment;
    return `پرسش ${position} از ${total} · ${answered} پاسخ داده شده`
      + (score === undefined ? "" : ` · نمره ${score}/${maximum}`);
  }
  const jump = source.match(/^Question (\d+)(, answered)?$/);
  if (jump) return `پرسش ${jump[1]}${jump[2] ? "، پاسخ داده شده" : ""}`;
  const count = source.match(/^(\d+) \/ (\d+) milestones$/);
  if (count) return `${count[1]} هدف از ${count[2]} هدف یادگیری انجام شده است`;
  const stage = source.match(/^Step (\d+) of (\d+)$/);
  if (stage) return `گام ${stage[1]} از ${stage[2]}`;
  return text;
}

function trackMolecularReading() {
  const headings = [...extendedRoot.querySelectorAll("h2[id]")].filter(heading => !heading.closest("details"));
  const resume = extendedRoot.querySelector("#resume");
  const previous = headings.find(heading => heading.id === state.lastHeading);
  resume.disabled = !previous;
  if (previous) {
    resume.addEventListener("click", () => {
      history.replaceState(null, "", "#" + previous.id);
      previous.scrollIntoView();
    });
  }

  let pending = false;
  let saveTimer;
  function update() {
    pending = false;
    if (scrollY <= 100) return;
    const distance = document.documentElement.scrollHeight - innerHeight;
    if (distance > 0) state.read = Math.max(state.read, Math.min(100, Math.round(100 * scrollY / distance)));
    const current = headings.findLast(heading => heading.getBoundingClientRect().top <= 104);
    if (current) state.lastHeading = current.id;
    clearTimeout(saveTimer);
    saveTimer = setTimeout(save, 180);
  }

  addEventListener("scroll", () => {
    if (pending) return;
    pending = true;
    requestAnimationFrame(update);
  }, {passive: true});
  addEventListener("pagehide", save);
}
