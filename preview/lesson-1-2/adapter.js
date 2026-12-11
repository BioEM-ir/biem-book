const waveIsPersian = document.documentElement.lang === "fa";
const waveText = (text) => waveIsPersian && Object.hasOwn(persian, text) ? persian[text] : text;

function revealWaveEquation() {
  if (!location.hash.startsWith("#eq-1-2-")) return;
  const equation = document.getElementById(location.hash.slice(1));
  if (!equation) return;
  const hidden = equation.closest("details:not([open])");
  if (!hidden) return;
  hidden.open = true;
  equation.scrollIntoView({block: "start"});
}

function mountWaveLesson() {
  const root = document.querySelector(".wave-lesson");
  for (const node of root.querySelectorAll("[data-math]")) {
    window.katex.render(node.dataset.tex, node, {
      displayMode: node.dataset.math === "block",
      throwOnError: true,
      strict: "ignore",
    });
  }
  root.dataset.mathReady = "true";
  revealWaveEquation();
  window.addEventListener("hashchange", revealWaveEquation);

  const download = root.querySelector("#download-lesson");
  download?.addEventListener("click", () => {
    const link = document.createElement("a");
    link.href = download.dataset.originalUrl;
    link.download = download.dataset.filename;
    download.after(link);
    link.click();
    link.remove();
  });
}
