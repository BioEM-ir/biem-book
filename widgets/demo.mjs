import { fieldAt, waveMetrics } from "./wave-model.mjs";

const isPersian = document.documentElement.lang === "fa";

function drawWave(canvas, parameters) {
  const width = canvas.clientWidth;
  const height = canvas.clientHeight;
  if (!width || !height) return;
  const scale = window.devicePixelRatio || 1;
  canvas.width = Math.round(width * scale);
  canvas.height = Math.round(height * scale);
  const context = canvas.getContext("2d");
  if (!context) return;
  context.setTransform(scale, 0, 0, scale, 0, 0);
  const colors = getComputedStyle(canvas);
  const left = 48;
  const top = 14;
  const right = width - 16;
  const bottom = height - 40;
  const x = (position) => left + position / 2 * (right - left);
  const y = (field) => top + (2.2 - field) / 4.4 * (bottom - top);

  context.clearRect(0, 0, width, height);
  context.font = isPersian ? "12px Vazirmatn Variable, sans-serif" : "12px system-ui, sans-serif";
  context.direction = "ltr";
  context.fillStyle = colors.getPropertyValue("--plot-axis").trim();
  context.strokeStyle = colors.getPropertyValue("--plot-grid").trim();
  context.lineWidth = 1;
  for (const tick of [-2, -1, 0, 1, 2]) {
    context.beginPath();
    context.moveTo(left, y(tick));
    context.lineTo(right, y(tick));
    context.stroke();
    context.textAlign = "right";
    context.fillText(String(tick), left - 7, y(tick) + 4);
  }
  context.textAlign = "center";
  for (const tick of [0, .5, 1, 1.5, 2]) {
    context.beginPath();
    context.moveTo(x(tick), top);
    context.lineTo(x(tick), bottom);
    context.stroke();
    context.fillText(tick.toFixed(1), x(tick), bottom + 15);
  }
  context.fillText(isPersian ? "موقعیت (m)" : "Position (m)", (left + right) / 2, height - 6);
  context.save();
  context.translate(12, (top + bottom) / 2);
  context.rotate(-Math.PI / 2);
  context.fillText(isPersian ? "میدان (V/m)" : "Field (V/m)", 0, 0);
  context.restore();

  context.strokeStyle = colors.getPropertyValue("--plot-axis").trim();
  context.beginPath();
  context.moveTo(left, top);
  context.lineTo(left, bottom);
  context.lineTo(right, bottom);
  context.stroke();

  context.strokeStyle = colors.getPropertyValue("--plot-blue").trim();
  context.lineWidth = 2.5;
  context.beginPath();
  context.moveTo(x(0), y(fieldAt(0, 0, parameters)));
  for (let point = 1; point <= 480; point += 1) {
    const position = point / 240;
    context.lineTo(x(position), y(fieldAt(position, 0, parameters)));
  }
  context.stroke();
}

function mountWave(widget) {
  const form = widget.querySelector("form");
  const canvas = widget.querySelector("canvas");
  const controls = [...form.querySelectorAll("input[type=range]")];
  const controlUnits = { frequency: "Hz", amplitude: "V/m", phase: "°" };
  const metricUnits = { wavelength: "m", period: "s", angularFrequency: "rad/s" };
  function render() {
    const parameters = {};
    for (const input of controls) {
      parameters[input.name] = input.valueAsNumber;
      const output = form.querySelector(`output[for="${input.id}"]`);
      const label = `${input.valueAsNumber} ${controlUnits[input.name]}`;
      if (output.value !== label) output.value = label;
      input.setAttribute("aria-valuetext", label);
    }
    const metrics = waveMetrics(parameters.frequency);
    for (const [name, value] of Object.entries(metrics)) {
      widget.querySelector(`[data-metric="${name}"]`).textContent =
        `${value.toFixed(3)} ${metricUnits[name]}`;
    }
    const amplitude = parameters.amplitude;
    const wavelength = metrics.wavelength.toFixed(3);
    const phase = parameters.phase;
    canvas.setAttribute("aria-label", isPersian
      ? `میدان شبیه‌سازی‌شده بر حسب موقعیت از صفر تا دو متر. دامنه ${amplitude} ولت بر متر، طول موج ${wavelength} متر، فاز ${phase} درجه.`
      : `Simulated field versus position from 0 to 2 m. Amplitude ${amplitude} V/m, wavelength ${wavelength} m, phase ${phase} degrees.`);
    drawWave(canvas, parameters);
  }
  form.addEventListener("input", render);
  form.addEventListener("reset", () => requestAnimationFrame(render));
  new MutationObserver(render).observe(document.documentElement, {
    attributes: true, attributeFilter: ["data-theme"],
  });
  widget.hidden = false;
  new ResizeObserver(render).observe(canvas);
  render();
}

function mountAssessment(form) {
  const feedback = form.querySelector("[data-feedback]");
  form.addEventListener("change", () => { feedback.textContent = ""; });
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const correct = new FormData(form).get("wavelength") === "half";
    feedback.textContent = isPersian
      ? (correct ? "درست است. دو برابر شدن بسامد طول موج را نصف می‌کند." : "دوباره تلاش کنید. سرعت فاز ثابت است.")
      : correct
      ? "Correct. Doubling frequency halves the wavelength at fixed velocity."
      : "Try again. Consider what happens to velocity divided by frequency.";
  });
  form.hidden = false;
}

export function mountDemo() {
  document.querySelectorAll("[data-wave]").forEach(mountWave);
  document.querySelectorAll("[data-assessment]").forEach(mountAssessment);
}
