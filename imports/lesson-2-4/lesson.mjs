import {E_CHARGE, IONS, nernst, inwardEnergy, ghk, sphereCharge, steadyCircuit, passiveAt,
  openProbability, coupling, markovTrace, integratePassive} from "./models.mjs";

(() => {
  const root = document.querySelector(".membrane-lesson");
  if (!root) return;
  const fa = document.documentElement.lang === "fa";
  const t = (en, persian) => fa ? persian : en;
  const data = JSON.parse(root.querySelector("#membrane-data").textContent);
  const display = value => data.ui?.[String(value).trim()] ?? value;
  const number = (value, places = 2) => value.toLocaleString(fa ? "fa-IR" : "en", {maximumFractionDigits: places});
  const fixed = (value, places = 2) => value.toFixed(places).replace("-", "−");
  function el(tag, text, cls) {
    const node = document.createElement(tag);
    if (text !== undefined) node.textContent = display(text);
    if (cls) node.className = cls;
    return node;
  }
  function button(parent, name, click) {
    const node = el("button", name);
    node.type = "button";
    node.addEventListener("click", click);
    parent.append(node);
    return node;
  }
  function group(parent, cls = "membrane-controls") {
    const node = el("div", undefined, cls);
    parent.append(node);
    return node;
  }
  function row(parent, name, input) {
    const wrap = el("label", undefined, "membrane-input");
    wrap.append(el("span", name), input);
    parent.append(wrap);
    return wrap;
  }
  function select(parent, name, options, update) {
    const field = el("select");
    options.forEach(([value, label]) => field.add(new Option(display(label), value)));
    row(parent, name, field);
    field.addEventListener("change", update);
    return field;
  }
  function toggle(parent, name, update, checked = true) {
    const field = el("input");
    Object.assign(field, {type: "checkbox", checked});
    row(parent, name, field).classList.add("membrane-toggle");
    field.addEventListener("change", update);
    return field;
  }
  function slider(parent, name, value, min, max, step, unit, update) {
    const field = el("input");
    Object.assign(field, {type: "range", min, max, step, value});
    const label = row(parent, name, field);
    const out = el("output");
    label.firstChild.after(out);
    function render() {
      out.textContent = number(+field.value) + (unit ? " " + unit : "");
      field.setAttribute("aria-valuetext", out.textContent);
    }
    field.addEventListener("input", () => { render(); update(); });
    render();
    return {get value() { return Number(field.value); }, set value(next) { field.value = next; render(); }};
  }
  function numeric(parent, name, value, min, max, update) {
    const field = el("input");
    Object.assign(field, {type: "number", min, max, step: "any", value});
    row(parent, name, field);
    field.addEventListener("input", update);
    return field;
  }
  function results(parent, labels) {
    const bar = group(parent, "membrane-results");
    bar.setAttribute("aria-live", "polite");
    const fields = labels.map(label => {
      const field = el("output");
      group(bar, "membrane-result").append(el("span", label), field);
      return field;
    });
    return (...values) => fields.forEach((field, i) => { field.textContent = display(values[i] ?? "—"); });
  }
  const lab = (index) => root.querySelector('[data-membrane-lab="' + index + '"]');
  const actions = (host) => group(host, "membrane-actions");
  function note(host, content = "") {
    const node = el("p", content, "membrane-note");
    host.append(node);
    return node;
  }
  const voltage = t("Membrane voltage", "ولتاژ غشا");
  const inside = t("Inside (mM)", "غلظت داخل (mM)");
  const outside = t("Outside (mM)", "غلظت خارج (mM)");
  const restore = t("Restore reference values", "بازنشانی مقادیر مرجع");
  const ionList = IONS.map((ion, i) => [i, ion.name]);
  const direction = (value) => Math.abs(value) < 1e-8 ? t("Balanced", "متعادل")
    : value > 0 ? t("Outward", "به خارج") : t("Inward", "به داخل");
  const timeMs = t("Time (ms)", "زمان (ms)");
  const conductance = t("Conductance", "رسانایی");
  const channelOpen = t("Channel is open", "کانال باز است");
  if (document.fullscreenEnabled) {
    for (const simulation of root.querySelectorAll("[data-membrane-simulation]")) {
      const screen = simulation.querySelector(".membrane-simulation-screen");
      button(simulation.querySelector("figcaption"), t("Full screen", "تمام‌صفحه"), () =>
        screen.requestFullscreen().catch(() => {}));
    }
  }

  function svg(parent, name, height = 220) {
    const node = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    node.setAttribute("viewBox", "0 0 640 " + height);
    node.setAttribute("role", "img");
    node.setAttribute("aria-label", name);
    node.classList.add("membrane-graphic");
    parent.append(node);
    return node;
  }
  const escape = (x) => String(x).replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll('"', "&quot;");
  const word = (x, y, value, align = "middle") =>
    '<text x="' + x + '" y="' + y + '" text-anchor="' + align + '">' + escape(value) + '</text>';
  const line = (x1, y1, x2, y2, cls = "axis") =>
    '<line x1="' + x1 + '" x2="' + x2 + '" y1="' + y1 + '" y2="' + y2 + '" class="' + cls + '"/>';
  const dot = (x, y, r = 6, cls = "point") =>
    '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" class="' + cls + '"/>';
  const box = (x, y, w, h, cls) =>
    '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="8" class="' + cls + '"/>';
  const samples = (from, to, count, fn) => Array.from({length: count + 1}, (_, i) => {
    const x = from + (to - from) * i / count;
    return [x, fn(x)];
  });
  function plot(drawing, {curves = [], xl, yl, xRange, yRange, marker, points = []}) {
    const [xa, xb] = xRange, [ya, yb] = yRange;
    const fx = x => 76 + 530 * (x - xa) / (xb - xa);
    const fy = y => 179 - 150 * (y - ya) / (yb - ya);
    let art = line(76, 29, 76, 179) + line(76, 179, 606, 179);
    for (let i = 0; i <= 5; i++) {
      const x = xa + (xb - xa) * i / 5, y = ya + (yb - ya) * i / 5;
      art += line(76, fy(y), 606, fy(y), "grid") + word(67, fy(y) + 4, number(y, 3), "end") + word(fx(x), 199, number(x, 2));
    }
    art += word(340, 217, xl) + word(76, 20, yl, "start");
    curves.forEach((series, i) => {
      const coords = series.map(([x, y]) => fx(x).toFixed(2) + "," + fy(y).toFixed(2)).join(" ");
      art += '<polyline class="' + (i ? "curve second" : "curve") + '" points="' + coords + '"/>';
    });
    if (typeof marker === "number") art += line(fx(marker), 29, fx(marker), 179, "guide");
    for (const [x, y] of points) art += dot(fx(x), fy(y));
    drawing.innerHTML = art;
  }
  function membrane(y = 102, gap = false) {
    let art = box(63, y - 22, 514, 48, "core");
    for (let i = 0; i < 21; i++) {
      const x = 70 + i * 25;
      if (gap && Math.abs(x - 320) < 44) continue;
      art += line(x, y - 16, x - 3, y - 1, "tail") + line(x, y + 20, x + 3, y + 5, "tail") +
        dot(x, y - 21, 6, "head") + dot(x, y + 25, 6, "head");
    }
    return art;
  }
  function story(host, stages, render) {
    const tools = actions(host);
    const field = select(tools, t("Stage", "مرحله"), stages.map(([name], i) => [i, (i + 1) + " · " + name]), update);
    const back = button(tools, t("Previous", "قبلی"), () => { field.selectedIndex--; update(); });
    const next = button(tools, t("Next", "بعدی"), () => { field.selectedIndex++; update(); });
    function update() {
      const i = field.selectedIndex;
      back.disabled = i === 0;
      next.disabled = i === stages.length - 1;
      render(i, stages[i][1]);
    }
    update();
  }

  for (const index of [1, 3]) {
    const host = lab(index), tools = group(host);
    const parts = data.anatomy[index].map(item => [item[Number(fa)], item[2 + Number(fa)]]);
    const field = select(tools, t("Select a component", "بخش ساختاری"), parts.map(([name], i) => [i, name]), update);
    if (index === 3) field.value = "1";
    const open = index === 3 ? toggle(tools, channelOpen, update) : null;
    const drawing = svg(host, t("Membrane cross-section", "برش ساختار غشا"));
    const output = results(host, [t("Selected component", "بخش انتخاب‌شده")]);
    function update() {
      const i = Number(field.value);
      let art = membrane(103, index === 3);
      if (index === 1) {
        art += box(170, 72, 39, 67, "protein") + box(276, 60, 42, 84, "protein") +
          box(380, 72, 39, 67, "protein") + box(118, 94, 10, 25, "gate");
        const x = [490, 190, 297, 400, 123][i];
        art += line(x, 149, x, 174, "guide");
      } else {
        const xy = [[320, 45], [320, 76], [320, 110], [320, 147], [275, 102]][i];
        art += box(263, 55, 33, 99, "protein") + box(344, 55, 33, 99, "protein") +
          box(298, 71, 16, 10, "gate") + box(326, 71, 16, 10, "gate") +
          (open.checked ? dot(320, 117, 8) : box(292, 142, 56, 12, "gate")) + dot(...xy, 15, "target");
      }
      drawing.innerHTML = art + word(320, 197, parts[i][0]);
      output(parts[i][1]);
    }
    update();
  }
  {
    const host = lab("ion-concentrations");
    const drawing = svg(host, t("Ion concentrations on a logarithmic scale", "غلظت یون‌ها در مقیاس لگاریتمی"));
    const fx = x => 118 + 63 * (Math.log10(x) + 4);
    let art = word(320, 211, t("Concentration (mM, logarithmic)", "غلظت (mM، لگاریتمی)"));
    for (let i = -4; i <= 3; i++) art += line(fx(10 ** i), 24, fx(10 ** i), 169, "grid") +
      word(fx(10 ** i), 190, String(10 ** i));
    IONS.forEach((ion, i) => {
      const y = 44 + i * 34;
      art += word(62, y + 5, ion.name) + line(fx(ion.inside), y, fx(ion.outside), y) +
        dot(fx(ion.inside), y) + box(fx(ion.outside) - 5, y - 5, 10, 10, "gate");
    });
    drawing.innerHTML = art;
    note(host, t("Circle: inside. Square: outside. Numeric values appear in the table above.", "دایره نشان‌دهندهٔ داخل و مربع نشان‌دهندهٔ خارج سلول است."));
  }
  for (const index of [2, 7]) {
    const host = lab(index), tools = group(host);
    const ion = select(tools, t("Ion", "یون"), ionList, resetIon);
    const a = numeric(tools, inside, 140, .000001, 1000, update);
    const b = numeric(tools, outside, 5, .000001, 1000, update);
    const param = index === 2 ? slider(tools, voltage, -70, -160, 100, 1, "mV", update)
      : slider(tools, t("Temperature", "دما"), 310, 270, 350, 1, "K", update);
    const open = index === 2 ? toggle(tools, channelOpen, update) : null;
    const drawing = svg(host, t("Electrochemical balance", "تعادل الکتروشیمیایی"));
    const output = results(host, index === 2 ? [t("Chemical ΔG inward", "ΔG شیمیایی به داخل"),
      t("Electrical ΔG inward", "ΔG الکتریکی به داخل"), t("Total ΔG inward", "ΔG کل به داخل"),
      t("Net movement", "جهت خالص حرکت")] : [t("Equilibrium potential", "پتانسیل تعادلی"), "cₒ / cᵢ"]);
    button(actions(host), restore, () => { param.value = index === 2 ? -70 : 310; if (open) open.checked = true; resetIon(); });
    function resetIon() {
      a.value = IONS[ion.value].inside;
      b.value = IONS[ion.value].outside;
      update();
    }
    function update() {
      const spec = IONS[ion.value], ci = a.valueAsNumber, co = b.valueAsNumber;
      if (!a.validity.valid || !b.validity.valid || !(ci > 0 && co > 0)) {
        drawing.replaceChildren();
        return output(t("Enter positive concentrations", "غلظت‌های مثبت وارد کنید"));
      }
      if (index === 2) {
        const {chemical, electrical, total} = inwardEnergy(ci, co, param.value, spec.z);
        output(...[chemical, electrical, total].map(x => fixed(x) + " kJ/mol"),
          open.checked ? direction(total) : t("Channel closed", "کانال بسته است"));
        drawing.innerHTML = membrane(103, open.checked) + word(320, 100, !open.checked ? "·" : total > 0 ? "↑" : "↓") +
          word(320, 49, spec.name + " · " + number(co, 6) + " mM") + word(320, 170, spec.name + " · " + number(ci, 6) + " mM");
      } else {
        const ratio = Math.log10(co / ci), bound = Math.max(2, Math.ceil(Math.abs(ratio)));
        const fn = x => nernst(1, 10 ** x, spec.z, param.value);
        const max = Math.abs(fn(bound));
        const e = nernst(ci, co, spec.z, param.value);
        output(fixed(e) + " mV", (co / ci).toPrecision(5));
        plot(drawing, {curves: [samples(-bound, bound, 40, fn)], xRange: [-bound, bound], yRange: [-max, max],
          marker: ratio, points: [[ratio, e]], xl: "log₁₀(cₒ / cᵢ)", yl: "Eᵢ (mV)"});
      }
    }
    update();
  }

  {
    const host = lab(4), drawing = svg(host, t("Sodium–potassium pump cycle", "چرخهٔ پمپ سدیم–پتاسیم"));
    const info = note(host);
    const output = results(host, [t("Completed cycles", "چرخه‌های کامل"), "ATP",
      t("Na⁺ exported", "سدیم خارج‌شده"), t("K⁺ imported", "پتاسیم واردشده"), t("Net charge after completed cycles", "بار خالص چرخه‌های کامل")]);
    let step = 0, cycles = 0;
    const tools = actions(host);
    button(tools, t("Next molecular step", "گام مولکولی بعدی"), () => { step = (step + 1) % 6; if (step === 5) cycles++; update(); });
    button(tools, t("Reset", "بازنشانی"), () => { step = cycles = 0; update(); });
    function update() {
      const [name, detail] = data.pump[step][Number(fa)];
      info.textContent = number(step + 1) + "/6 · " + name + " · " + detail;
      output(number(cycles), number(cycles + Number(step >= 1 && step < 5)),
        number(3 * (cycles + Number(step >= 2 && step < 5))), number(2 * cycles), number(cycles) + " e");
      drawing.innerHTML = membrane(100, true) + box(278, step >= 2 && step <= 4 ? 53 : 83, 84, 76, "protein") +
        word(320, 105, step <= 2 ? "3 Na⁺" : "2 K⁺") + word(320, 197, name);
    }
    update();
  }
  {
    const host = lab(5), tools = group(host);
    const pumps = slider(tools, t("Functioning pumps", "پمپ‌های فعال"), 100000, 0, 1000000, 1000, "", update);
    const rate = slider(tools, t("Turnover per pump", "نرخ چرخهٔ هر پمپ"), 100, 1, 200, 1, "s⁻¹", update);
    const output = results(host, [t("Outward current", "جریان خروجی"), "ATP/s", "Na⁺/s", "K⁺/s"]);
    function update() {
      const cycles = pumps.value * rate.value;
      output(fixed(E_CHARGE * cycles * 1e12, 3) + " pA", number(cycles), number(3 * cycles), number(2 * cycles));
    }
    update();
  }
  {
    const host = lab(6), drawing = svg(host, t("Emergence of a potassium equilibrium voltage", "شکل‌گیری ولتاژ تعادل پتاسیم"));
    const output = results(host, [t("Illustrative voltage", "ولتاژ نمونه"), t("What happens", "فرایند")]);
    story(host, data.chargeStages.map(row => row[Number(fa)]), (i, detail) => {
      drawing.innerHTML = membrane(100, i > 0) + word(320, 50, "K⁺ · 5 mM") + word(320, 177, "K⁺ · 140 mM") +
        (i > 0 ? word(320, 102, i === 3 ? "⇅" : "↑") : "") +
        (i > 1 ? word(455, 63, "+   +   +") + word(455, 150, "−   −   −") : "");
      output(fixed([0, -16, -55, nernst(140, 5, 1)][i], 1) + " mV", detail);
    });
  }
  {
    const host = lab(8), tools = group(host);
    const k = slider(tools, "Pₖ", 1, 0, 2, .01, "", update);
    const na = slider(tools, "Pₙₐ", .04, 0, 2, .01, "", update);
    const cl = slider(tools, "P꜀ₗ", .45, 0, 2, .01, "", update);
    const level = slider(tools, t("Extracellular K⁺", "پتاسیم برون‌سلولی"), 5, 1, 80, 1, "mM", update);
    const output = results(host, [t("GHK membrane voltage", "ولتاژ غشا از معادلهٔ GHK")]);
    const presets = actions(host);
    [t("Reference cell", "سلول مرجع"), "K⁺", "Na⁺", "Cl⁻"].forEach((name, i) => button(presets, name, () => {
      [k.value, na.value, cl.value] = [[1, .04, .45], [1, 0, 0], [0, 1, 0], [0, 0, 1]][i];
      level.value = 5;
      update();
    }));
    function update() {
      const value = ghk(k.value, na.value, cl.value, level.value);
      output(value === null ? t("Undefined with no permeant ions", "بدون یون تراوا تعریف نمی‌شود") : fixed(value) + " mV");
    }
    update();
  }
  {
    const host = lab(9), tools = group(host);
    const radius = slider(tools, t("Cell radius", "شعاع سلول"), 10, 1, 40, 1, "µm", update);
    const specific = slider(tools, t("Specific capacitance", "ظرفیت ویژهٔ غشا"), 1, .3, 3, .1, "µF/cm²", update);
    const v = slider(tools, voltage, -70, -130, 70, 1, "mV", update);
    const drawing = svg(host, t("Spherical cell and charge signs", "سلول کروی و علامت بارها"));
    const output = results(host, [t("Total capacitance", "ظرفیت کل"), t("Charge magnitude per side", "قدر مطلق بار هر طرف"),
      t("Elementary-charge equivalents", "بارهای بنیادی هم‌ارز"), t("Charge / total K⁺", "بار نسبت به کل پتاسیم")]);
    function update() {
      const {capacitance, charge, carriers, percent} = sphereCharge(radius.value, specific.value, v.value);
      const r = 35 + radius.value;
      drawing.innerHTML = dot(320, 111, r, "protein") + word(320, 116, fixed(v.value, 0) + " mV") +
        word(320 - r - 28, 116, v.value < 0 ? "+" : v.value > 0 ? "−" : "·");
      output(fixed(capacitance) + " pF", fixed(charge, 3) + " pC", carriers.toExponential(3), percent.toFixed(5) + "%");
    }
    update();
  }
  {
    const host = lab(10), tools = group(host);
    const ion = select(tools, t("Ion", "یون"), ionList, update);
    const g = slider(tools, conductance, 20, 1, 100, 1, "pS", update);
    const v = slider(tools, voltage, -40, -150, 150, 1, "mV", update);
    const open = toggle(tools, channelOpen, update);
    const drawing = svg(host, t("Single-channel current–voltage curve", "منحنی جریان–ولتاژ تک‌کانال"));
    const output = results(host, [t("Equilibrium potential", "پتانسیل تعادلی"), t("Single-channel current", "جریان تک‌کانال"),
      t("Conventional current direction", "جهت جریان قراردادی"), t("Net ion movement", "جهت خالص حرکت یون")]);
    function update() {
      const spec = IONS[ion.value];
      const fn = value => open.checked ? g.value * (value - spec.fixed) / 1000 : 0;
      const current = fn(v.value);
      const limit = Math.max(1, Math.abs(fn(-150)), Math.abs(fn(150)));
      plot(drawing, {curves: [samples(-150, 150, 40, fn)], xRange: [-150, 150], yRange: [-limit, limit],
        marker: spec.fixed, points: [[v.value, current]], xl: "Vₘ (mV)", yl: "I (pA)"});
      output(fixed(spec.fixed, 0) + " mV", fixed(current, 3) + " pA",
        open.checked ? direction(current) : t("No flow", "بدون عبور"),
        open.checked ? direction(current * spec.z) : t("No flow", "بدون عبور"));
    }
    update();
  }
  {
    const host = lab(11), tools = group(host), defaults = [5, .6, 1.5];
    const gs = defaults.map((value, i) => slider(tools, "g · " + IONS[i].name, value, 0, 18, .1, "nS", update));
    const pump = slider(tools, t("Outward pump current", "جریان خروجی پمپ"), 5, 0, 40, 1, "pA", update);
    const output = results(host, [t("Steady voltage", "ولتاژ پایا"), t("Net outward current", "جریان خالص رو به خارج"),
      ...IONS.slice(0, 3).map(ion => "I · " + ion.name)]);
    button(actions(host), restore, () => { gs.forEach((g, i) => { g.value = defaults[i]; }); pump.value = 5; update(); });
    function update() {
      const state = steadyCircuit(gs.map(g => g.value), pump.value);
      if (!state) return output(t("No passive conductance", "رسانایی غیرفعال صفر است"));
      output(fixed(state.voltage) + " mV", fixed(Math.abs(state.total) < 1e-9 ? 0 : state.total, 4) + " pA",
        ...state.branches.map(i => fixed(i) + " pA"));
    }
    update();
  }
  function passiveControls(host, comparison = false) {
    const tools = group(host);
    const cap = slider(tools, t("Total membrane capacitance", "ظرفیت کل غشا"), 20, 5, 60, 1, "pF", update);
    const g = slider(tools, conductance, 2, .5, 8, .1, "nS", update);
    const current = slider(tools, t("Inward injected current", "جریان تزریقی به داخل"), 40, -80, 120, 1, "pA", update);
    const duration = slider(tools, t("Pulse duration", "مدت پالس"), 25, 5, 60, 1, "ms", update);
    const dt = comparison ? select(tools, t("Euler time step (ms)", "گام زمانی اویلر (ms)"),
      [[.5, "0.5"], [.2, "0.2"], [.1, "0.1"], [.01, "0.01"]], update) : null;
    if (dt) dt.value = "0.01";
    const drawing = svg(host, t("Passive membrane voltage response", "پاسخ ولتاژ غشای غیرفعال"));
    const output = results(host, [t("Time constant", "ثابت زمانی"), t("Input resistance", "مقاومت ورودی"),
      t("Sustained current voltage", "ولتاژ جریان پایدار"), t("Voltage at pulse end", "ولتاژ انتهای پالس"),
      ...(comparison ? [t("Maximum Euler error", "بیشینهٔ خطای اویلر")] : [])]);
    function update() {
      const values = [cap.value, g.value, current.value, duration.value];
      const curves = [samples(0, 100, 250, time => passiveAt(time, ...values))];
      const integration = dt ? integratePassive(...values, Number(dt.value)) : null;
      if (integration) curves.push(integration.points);
      const ys = curves.flat().map(point => point[1]);
      plot(drawing, {curves, xRange: [0, 100], yRange: [Math.min(-75, ...ys) - 2, Math.max(-65, ...ys) + 2],
        marker: 10 + duration.value, xl: timeMs, yl: "Vₘ (mV)"});
      output(fixed(cap.value / g.value) + " ms", fixed(1000 / g.value, 0) + " MΩ",
        fixed(-70 + current.value / g.value, 1) + " mV", fixed(passiveAt(10 + duration.value, ...values)) + " mV",
        ...(integration ? [fixed(integration.peakError, 6) + " mV"] : []));
    }
    update();
    if (comparison) note(host, t("Solid curve: analytical solution. Dashed curve: forward Euler.",
      "منحنی پیوسته حل تحلیلی و خط‌چین روش اویلر است."));
  }
  passiveControls(lab(12));
  {
    const host = lab(13), tools = group(host);
    const v = slider(tools, voltage, -40, -150, 70, 1, "mV", update);
    const half = slider(tools, t("Half-activation voltage", "ولتاژ نیمه‌فعال‌سازی"), -30, -100, 40, 1, "mV", update);
    const slope = slider(tools, t("Slope parameter", "پارامتر شیب"), 8, 1, 30, 1, "mV", update);
    const drawing = svg(host, t("Boltzmann activation curve", "منحنی فعال‌سازی بولتزمن"));
    const output = results(host, [t("Activation probability", "احتمال فعال‌سازی"), t("Expected activated per 100", "تعداد فعال از ۱۰۰")]);
    function update() {
      const fn = x => 100 * openProbability(x, half.value, slope.value);
      const p = fn(v.value);
      plot(drawing, {curves: [samples(-150, 70, 180, fn)], xRange: [-150, 70], yRange: [0, 100],
        marker: v.value, points: [[v.value, p]], xl: "Vₘ (mV)", yl: "P (%)"});
      output(fixed(p, 1) + "%", fixed(p, 1));
    }
    update();
  }
  {
    const host = lab(14), drawing = svg(host, t("Illustrative action potential", "شکل موج نمونهٔ پتانسیل عمل"));
    const output = results(host, [t("Molecular events", "رویدادهای مولکولی")]);
    const profile = [[0, -70], [1, -56], [1.65, 0], [2, 35], [2.4, 17], [3, -62], [3.7, -82], [4.5, -76], [6, -70]];
    const selected = [0, 1, 2, 3, 5, 6, 8];
    story(host, data.actionStages.map(row => row[Number(fa)]), (i, detail) => {
      plot(drawing, {curves: [profile], xRange: [0, 6], yRange: [-100, 50], points: [profile[selected[i]]],
        xl: timeMs, yl: "Vₘ (mV)"});
      output(detail);
    });
  }
  {
    const host = lab(15), tools = group(host);
    const v1 = slider(tools, t("Cell 1 voltage", "ولتاژ سلول ۱"), -20, -110, 50, 1, "mV", update);
    const gj = slider(tools, t("Junctional conductance", "رسانایی اتصال"), 2, 0, 10, .1, "nS", update);
    const g2 = slider(tools, t("Cell 2 membrane conductance", "رسانایی غشای سلول ۲"), 3, .1, 12, .1, "nS", update);
    const drawing = svg(host, t("Two electrically coupled cells", "دو سلول با اتصال الکتریکی"));
    const output = results(host, [t("Cell 2 steady voltage", "ولتاژ پایای سلول ۲"), t("Current from cell 1 to 2", "جریان از سلول ۱ به ۲")]);
    function update() {
      const state = coupling(v1.value, gj.value, g2.value);
      drawing.innerHTML = dot(174, 108, 57, "protein") + dot(464, 108, 57, "protein") +
        line(231, 108, 407, 108, "guide") + word(320, 96, "gⱼ = " + number(gj.value) + " nS") +
        word(174, 113, fixed(v1.value, 0) + " mV") + word(464, 113, fixed(state.v2, 1) + " mV");
      output(fixed(state.v2) + " mV", fixed(state.current) + " pA");
    }
    update();
  }
  {
    const host = lab(16), tools = group(host);
    let seed = 12;
    const v = slider(tools, t("Holding voltage", "ولتاژ نگهدارنده"), -40, -140, 80, 1, "mV", update);
    const g = slider(tools, conductance, 20, 1, 80, 1, "pS", update);
    const p = slider(tools, t("Target open probability", "احتمال باز بودن هدف"), 35, 0, 100, 1, "%", update);
    const tau = slider(tools, t("State correlation time", "زمان هم‌بستگی حالت"), 7, 1, 45, 1, "ms", update);
    const drawing = svg(host, t("Synthetic channel current recording", "ثبت ساختگی جریان کانال"));
    const output = results(host, [t("Open-state current", "جریان حالت باز"), t("Observed open fraction", "کسر بازبودن مشاهده‌شده"),
      t("Measured mean", "میانگین اندازه‌گیری‌شده"), t("Expected mean", "میانگین مورد انتظار")]);
    const buttons = actions(host);
    button(buttons, t("Generate another trace", "تولید ردّ جریان دیگر"), () => { seed++; update(); });
    button(buttons, t("Reset", "بازنشانی"), () => { seed = 12; v.value = -40; g.value = 20; p.value = 35; tau.value = 7; update(); });
    function update() {
      const amplitude = g.value * (v.value + 89) / 1000;
      const states = markovTrace(p.value / 100, tau.value, seed);
      const measured = states.reduce((sum, state) => sum + state, 0) / states.length;
      const points = states.flatMap((state, i) => [[i, state * amplitude], [i + 1, state * amplitude]]);
      plot(drawing, {curves: [points], xRange: [0, states.length], yRange: [Math.min(-.1, amplitude * 1.15), Math.max(.1, amplitude * 1.15)],
        xl: timeMs, yl: "I (pA)"});
      output(fixed(amplitude) + " pA", fixed(measured * 100, 1) + "%", fixed(measured * amplitude, 3) + " pA",
        fixed(amplitude * p.value / 100, 3) + " pA");
    }
    update();
  }
  {
    const host = lab(17), drawing = svg(host, t("Synthetic current–voltage measurements", "اندازه‌گیری ساختگی جریان–ولتاژ"));
    const points = Array.from({length: 8}, (_, i) => [-120 + i * 20, -.8 + i * .4]);
    plot(drawing, {xRange: [-120, 30], yRange: [-1, 2.5], points, xl: "Vₘ (mV)", yl: "I (pA)"});
    const tools = group(host);
    const g = numeric(tools, t("Unitary conductance (pS)", "رسانایی تک‌کانال (pS)"), "", 0, 999, () => {});
    const e = numeric(tools, t("Reversal potential (mV)", "پتانسیل وارونگی (mV)"), "", -200, 200, () => {});
    const output = results(host, [t("Feedback", "بازخورد")]);
    button(actions(host), t("Check results", "بررسی پاسخ"), () => {
      const right = Math.abs(g.valueAsNumber - 20) <= .1 && Math.abs(e.valueAsNumber + 80) <= .1;
      output(right ? t("Correct. A 20 mV step changes current by 0.4 pA, and current reverses at −80 mV.",
        "درست است. تغییر ۲۰ میلی‌ولت، جریان را به‌اندازهٔ ۰٫۴ پیکوآمپر تغییر می‌دهد. پتانسیل وارونگی ۸۰− میلی‌ولت است.")
        : t("Use the slope between two points and the voltage where current reaches zero.",
          "شیب بین دو نقطه و ولتاژ متناظر با جریان صفر را به دست آورید."));
    });
  }
  passiveControls(lab(18), true);

  const storagePrefix = "bioem-lesson-2-4-";
  function readSaved(key, fallback) {
    try { return JSON.parse(localStorage.getItem(storagePrefix + key)) ?? fallback; }
    catch { return fallback; }
  }
  function save(key, value) {
    try { localStorage.setItem(storagePrefix + key, JSON.stringify(value)); }
    catch { /* Export remains available when the browser restricts storage. */ }
  }
  function download(name, data) {
    const url = URL.createObjectURL(new Blob([JSON.stringify(data, null, 2)], {type: "application/json"}));
    const a = el("a");
    Object.assign(a, {href: url, download: name});
    a.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  function structureViewer(host, tools) {
    const description = t("Deposited carbon-alpha backbone", "ردّ اتم‌های آلفای کربن");
    const board = svg(host, description, 370);
    const azimuth = slider(tools, t("Azimuth", "زاویهٔ افقی"), 25, -180, 180, 1, "°", draw);
    const elevation = slider(tools, t("Elevation", "زاویهٔ عمودی"), 20, -90, 90, 1, "°", draw);
    const zoom = slider(tools, t("Zoom", "بزرگ‌نمایی"), 100, 50, 230, 1, "%", draw);
    let trace, center, span;
    let drag;
    board.classList.add("rotatable");
    board.addEventListener("pointerdown", event => {
      drag = [event.clientX, event.clientY, azimuth.value, elevation.value];
      board.setPointerCapture(event.pointerId);
    });
    board.addEventListener("pointermove", event => {
      if (!drag) return;
      const angle = drag[2] + event.clientX - drag[0];
      azimuth.value = ((angle + 180) % 360 + 360) % 360 - 180;
      elevation.value = Math.max(-90, Math.min(90, drag[3] + event.clientY - drag[1]));
      draw();
    });
    board.addEventListener("lostpointercapture", () => { drag = undefined; });

    function draw() {
      const s = 157 * zoom.value / 100 / span;
      const a = azimuth.value * Math.PI / 180, p = elevation.value * Math.PI / 180;
      const cosA = Math.cos(a), sinA = Math.sin(a), cosP = Math.cos(p), sinP = Math.sin(p);
      const segments = [];
      Object.values(trace.chains).forEach((chain, i) => {
        let last, projected;
        for (const coord of chain) {
          const [x, y, z] = coord.map((value, axis) => value - center[axis]);
          const u = x * cosA + z * sinA, w = z * cosA - x * sinA;
          const next = [320 + s * u, 185 - s * (y * cosP - w * sinP), y * sinP + w * cosP];
          if (last && Math.hypot(...coord.map((value, j) => value - last[j])) < 5) {
            segments.push({start: projected, end: next, cls: "backbone chain-" + (i % 6)});
          }
          last = coord;
          projected = next;
        }
      });
      segments.sort((a, b) => a.start[2] - b.start[2]);
      board.innerHTML = segments.map(({start, end, cls}) => line(...start.slice(0, 2), ...end.slice(0, 2), cls)).join("");
    }

    return entry => {
      trace = entry;
      const xyz = Object.values(trace.chains).flat();
      center = [0, 1, 2].map(i => xyz.reduce((sum, coord) => sum + coord[i], 0) / xyz.length);
      span = Math.max(...xyz.map(coord => Math.hypot(...coord.map((x, i) => x - center[i]))));
      board.setAttribute("aria-label", description + " · " + trace.id);
      draw();
    };
  }

  // Mount the in-text 3D views as readers approach them. The coordinates and
  // controls are part of the lesson, including in the downloadable edition.
  const inlineStructures = root.querySelectorAll("[data-membrane-structure]");
  function mountStructure(host) {
    const entry = data.structures.find(model => model.id === host.dataset.membraneStructure);
    structureViewer(host, group(host))(entry);
  }
  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver(entries => {
      for (const {target, isIntersecting} of entries) {
        if (isIntersecting) {
          observer.unobserve(target);
          mountStructure(target);
        }
      }
    }, {rootMargin: "240px"});
    inlineStructures.forEach(host => observer.observe(host));
  } else {
    inlineStructures.forEach(mountStructure);
  }

  {
    const host = lab(19), tools = group(host);
    const field = select(tools, t("Experimental structure", "ساختار تجربی"), data.structures.map((entry, i) => [i,
      (fa ? entry.fa : entry.label) + " · " + entry.id]), update);
    const display = structureViewer(host, tools);
    const info = note(host), links = actions(host);
    const notes = el("textarea");
    notes.rows = 4;
    row(host, t("Observations and BioEM interpretation", "مشاهدات و تفسیر زیست‌الکترومغناطیسی"), notes);
    const output = results(host, [t("Structures with observations", "ساختارهای بررسی‌شده")]);
    const observations = readSaved("structures", {});
    let trace;
    notes.addEventListener("input", () => { observations[trace.id] = notes.value; save("structures", observations); updateCount(); });
    button(actions(host), t("Export molecular laboratory notes", "دریافت یادداشت‌های آزمایشگاه"), () =>
      download("lesson-2-4-structure-notes.json", observations));
    function updateCount() {
      output(number(Object.values(observations).filter(text => text.trim()).length) + " / 5");
    }
    function update() {
      trace = data.structures[field.value];
      notes.value = observations[trace.id] ?? "";
      info.textContent = [trace.id, trace.method, trace.resolution, trace.organism, fa ? trace.taskFa : trace.task].filter(Boolean).join(" · ");
      links.replaceChildren();
      for (const [part, title] of [["structure", t("RCSB record and authors", "رکورد و مؤلفان RCSB")],
        ["3d-view", t("Full RCSB 3D viewer", "نمایش کامل سه‌بعدی RCSB")]]) {
        const a = el("a", title);
        Object.assign(a, {href: "https://www.rcsb.org/" + part + "/" + trace.id, target: "_blank", rel: "noopener noreferrer"});
        links.append(a);
      }
      updateCount();
      display(trace);
    }
    update();
    note(host, t("Drag the structure or use the angle sliders. Deposited Cα coordinates from the PDB archive (CC0). Gaps mark unresolved or discontinuous portions.",
      "مدل را بکشید یا از لغزنده‌های زاویه استفاده کنید. مختصات کربن آلفا از آرشیو PDB (CC0) است. فاصله‌ها نشان‌دهندهٔ بخش‌های حل‌نشده یا ناپیوسته‌اند."));
  }
  {
    const host = lab("exam"), nav = actions(host), questionArea = group(host, "membrane-question");
    const status = note(host);
    status.setAttribute("role", "status");
    let answers = readSaved("answers", {});
    let score = readSaved("score", null);
    let at = 0;
    const steps = data.questions.map((_, i) => button(nav, number(i + 1), () => { at = i; render(); }));
    const tools = actions(host);
    const previous = button(tools, t("Previous", "قبلی"), () => { at--; render(); });
    const next = button(tools, t("Next", "بعدی"), () => { at++; render(); });
    button(tools, t("Submit examination", "ثبت آزمون"), () => {
      if (Object.keys(answers).length !== data.questions.length) {
        status.textContent = t("Answer all 20 questions before submitting.", "پیش از ثبت، به هر ۲۰ پرسش پاسخ دهید.");
        return;
      }
      score = data.questions.filter((record, i) => answers[i] === record[0]).length;
      save("score", score);
      render();
    });
    button(tools, t("Restart examination", "شروع دوبارهٔ آزمون"), () => {
      answers = {};
      score = null;
      at = 0;
      save("answers", answers);
      save("score", score);
      render();
    });
    function updateStatus() {
      status.textContent = (score === null ? "" : t("Score", "امتیاز") + " " + number(score) + "/20 · ") +
        number(Object.keys(answers).length) + "/20 " + t("answered", "پاسخ داده شده");
      steps.forEach((choice, i) => choice.classList.toggle("answered", Object.hasOwn(answers, i)));
    }
    function render() {
      const [correct, en, persian] = data.questions[at];
      const [prompt, feedback, ...options] = fa ? persian : en;
      const field = el("fieldset");
      field.append(el("legend", prompt));
      options.forEach((choice, i) => {
        const input = el("input");
        Object.assign(input, {type: "radio", name: "membrane-exam", value: i, checked: i === answers[at], disabled: score !== null});
        const broker = el("label", undefined, "membrane-choice");
        broker.append(input, document.createTextNode(choice));
        field.append(broker);
        input.addEventListener("change", () => { answers[at] = i; save("answers", answers); updateStatus(); });
      });
      questionArea.replaceChildren(field);
      if (score !== null) note(questionArea, t("Answer", "پاسخ") + " · " + options[correct] + " · " + feedback);
      previous.disabled = !at;
      next.disabled = at === data.questions.length - 1;
      steps.forEach((step, i) => step.setAttribute("aria-pressed", String(i === at)));
      updateStatus();
    }
    render();
  }
  {
    const host = lab("checklist"), all = [];
    const completed = readSaved("progress", {});
    const bar = el("progress");
    bar.max = 42;
    bar.setAttribute("aria-label", t("Milestone completion", "پیشرفت یادگیری"));
    host.append(bar);
    const output = results(host, [t("Milestones", "اهداف یادگیری"), t("Homework", "تمرین‌ها")]);
    let section, index = 0;
    data.milestones.forEach((name, i) => {
      if (name.startsWith("####")) {
        section = el("fieldset");
        section.append(el("legend", fa ? data.milestonesFa[i] : name.replace(/^#+ /, "").replaceAll("**", "")));
        host.append(section);
      } else {
        check(section, "milestone-" + ++index, fa ? data.milestonesFa[i] : name);
      }
    });
    root.querySelectorAll("[data-homework]").forEach((node, i) =>
      check(node, "homework-" + (i + 1), t("Mark assignment complete", "علامت‌گذاری تمرین به‌عنوان انجام‌شده")));
    const tools = actions(host);
    button(tools, t("Export progress", "دریافت گزارش پیشرفت"), () =>
      download("lesson-2-4-progress.json", {completed, examScore: readSaved("score", null)}));
    button(tools, t("Reset checklist", "بازنشانی فهرست"), () => {
      for (const item of all) if (item.key.startsWith("milestone")) {
        delete completed[item.key]; item.field.checked = false;
      }
      save("progress", completed);
      refresh();
    });
    function check(parent, key, title) {
      const field = toggle(parent, title, () => { completed[key] = field.checked; save("progress", completed); refresh(); }, !!completed[key]);
      all.push({key, field});
    }
    function refresh() {
      bar.value = all.filter(item => item.key.startsWith("milestone") && item.field.checked).length;
      output(number(bar.value) + " / 42", number(all.filter(item => item.key.startsWith("homework") && item.field.checked).length) + " / 10");
    }
    refresh();
  }
  const exterior = t("Extracellular fluid", "مایع برون‌سلولی"), interior = t("Intracellular fluid", "مایع درون‌سلولی");
  for (const frame of root.querySelectorAll("[data-membrane-figure]")) {
    const i = Number(frame.dataset.membraneFigure);
    const drawing = svg(frame, frame.getAttribute("aria-label"));
    if (i === 1) {
      drawing.innerHTML = box(167, 49, 305, 138, "protein") + word(320, 26, exterior + " · Na⁺") +
        word(320, 115, interior + " · K⁺") + word(320, 146, "Vₘ < 0") + word(320, 208, t("Cell boundary", "مرز سلول"));
    } else if ([3, 6, 7].includes(i)) {
      drawing.innerHTML = membrane(104) + word(320, 31, exterior) + word(320, 200, interior) +
        (i === 3 ? word(320, 109, t("Hydrophobic core", "هستهٔ آب‌گریز"))
          : word(320, 64, "+     +     +     +") + word(320, 160, "−     −     −     −")) +
        (i === 7 ? word(560, 67, "E ↓") : "");
    } else if (i === 8) {
      let art = line(93, 39, 544, 39) + line(93, 179, 544, 179);
      ["Cₘ", "gₖ", "gₙₐ", "g꜀ₗ", "Iₚᵤₘₚ"].forEach((tag, j) => {
        const x = 120 + 100 * j;
        art += line(x, 39, x, 78);
        if (j === 0) art += line(x - 20, 84, x + 20, 84) + line(x - 20, 96, x + 20, 96) + line(x, 96, x, 179);
        else if (j === 4) art += dot(x, 104, 22, "target") + word(x, 110, "↓") + line(x, 126, x, 179);
        else {
          art += box(x - 18, 78, 36, 23, "protein") + line(x, 101, x, 122) +
            line(x - 15, 123, x + 15, 123) + line(x - 9, 133, x + 9, 133) + line(x, 133, x, 179);
          art += word(x + 24, 132, ["", "Eₖ", "Eₙₐ", "E꜀ₗ"][j], "start");
        }
        art += word(x + 25, 68, tag);
      });
      drawing.innerHTML = art + word(95, 29, t("Inside", "داخل"), "start") + word(95, 205, t("Outside", "خارج"), "start");
    } else if (i === 9) {
      const names = [t("Closed", "بسته"), t("Open", "باز"), t("Inactivated", "غیرفعال")];
      drawing.innerHTML = names.map((name, j) => {
        const x = 120 + 200 * j;
        return box(x - 42, 67, 25, 72, "protein") + box(x + 17, 67, 25, 72, "protein") +
          (j === 1 ? word(x, 106, "↓") : box(x - 18, 106 + 12 * j, 36, 11, "gate")) + word(x, 174, name);
      }).join("");
    } else if (i === 11) {
      plot(drawing, {curves: [samples(0, 100, 200, time => passiveAt(time, 20, 2, 40, 25))],
        xRange: [0, 100], yRange: [-75, -45], marker: 35, xl: timeMs, yl: "Vₘ (mV)"});
    } else if (i === 12) {
      const items = [t("Structure", "ساختار"), t("Selective transport", "انتقال انتخابی"),
        t("Voltage", "ولتاژ"), t("Excitability", "تحریک‌پذیری")];
      drawing.innerHTML = items.map((title, j) => box(10 + 158 * j, 72, 143, 65, "protein") +
        word(81 + 158 * j, 111, title) + (j < 3 ? word(160 + 158 * j, 111, "→") : "")).join("");
    }
  }
})();
