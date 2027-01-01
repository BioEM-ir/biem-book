import {protonDrive, atpAccounting, steadyGradient, oxygenAccounting, fluorescence, gradientTrace} from "./models.mjs";

(() => {
  const root = document.querySelector(".mitochondria-lesson");
  const data = JSON.parse(root.querySelector("#mitochondria-data").textContent);
  const display = value => data.ui?.[String(value).trim()] ?? value;
  const fa = document.documentElement.lang === "fa";
  const t = (en, persian) => fa ? persian : en;
  const lab = id => root.querySelector('[data-mito-lab="' + id + '"]');
  const previous = t("Previous", "قبلی");
  const next = t("Next", "بعدی");
  const reset = t("Reset", "بازنشانی");
  root.querySelectorAll(".mito-load-video").forEach(button => {
    button.addEventListener("click", () => {
      const notice = button.nextElementSibling;
      if (!navigator.onLine) {
        notice.hidden = false;
        return;
      }
      const frame = notice.nextElementSibling;
      frame.src = frame.dataset.mitoVideo;
      frame.hidden = false;
      button.hidden = true;
      notice.hidden = true;
      frame.focus();
    });
  });
  const fmt = (n, decimals = 1) => n.toFixed(decimals).replace("-", "−");
  function add(host, tag, content, cls) {
    const node = document.createElement(tag);
    if (content !== undefined) node.textContent = display(content);
    if (cls) node.className = cls;
    host.append(node);
    return node;
  }
  const group = host => add(host, "div", undefined, "membrane-controls");
  const actions = host => add(host, "div", undefined, "membrane-actions");
  const note = (host, content) => add(host, "p", content, "membrane-note");
  function button(host, label, action) {
    const node = add(host, "button", label);
    node.type = "button";
    node.addEventListener("click", action);
    return node;
  }
  function select(host, label, options, change) {
    const wrap = add(host, "label", label, "membrane-input");
    const input = add(wrap, "select");
    options.forEach((value, i) => input.add(new Option(display(value), i)));
    input.addEventListener("change", change);
    return input;
  }
  function sliders(host, specs, update) {
    const controls = group(host);
    const fields = specs.map(([label, initial, min, max, step = 1, unit = ""]) => {
      const row = add(controls, "label", undefined, "membrane-input");
      add(row, "span", label);
      const value = add(row, "span", undefined, "mito-slider-value");
      const input = add(row, "input");
      Object.assign(input, {type: "range", min, max, step, value: initial});
      function show() {
        value.textContent = input.value + (unit ? " " + unit : "");
        input.setAttribute("aria-valuetext", value.textContent);
      }
      show();
      input.addEventListener("input", () => { show(); refresh(); });
      return {input, show, initial};
    });
    function refresh() { update(...fields.map(({input}) => +input.value)); }
    refresh();
    return {
      refresh,
      set(values = fields.map(({initial}) => initial)) {
        fields.forEach(({input, show}, i) => { input.value = values[i]; show(); });
        refresh();
      },
    };
  }
  function results(host, labels) {
    const grid = add(host, "div", undefined, "membrane-results");
    grid.setAttribute("aria-live", "polite");
    const fields = labels.map(label => {
      const cell = add(grid, "div", label, "membrane-result");
      return add(cell, "output");
    });
    return (...values) => fields.forEach((field, i) => { field.textContent = display(values[i]); });
  }
  function graphic(host, label, height = 220) {
    const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    svg.setAttribute("viewBox", "0 0 640 " + height);
    svg.setAttribute("aria-label", display(label));
    svg.setAttribute("role", "img");
    svg.classList.add("membrane-graphic");
    host.append(svg);
    return svg;
  }
  const text = (x, y, label) => '<text x="' + x + '" y="' + y + '" text-anchor="middle">' + String(display(label)).replaceAll("&", "&amp;").replaceAll("<", "&lt;") + '</text>';
  const path = (d, cls = "curve") => '<path d="' + d + '" class="' + cls + '"/>';
  const circle = (x, y, r, cls = "point") => '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" class="' + cls + '"/>';
  const rect = (x, y, w, h, cls = "protein") => '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="8" class="' + cls + '"/>';
  function flow(labels, active = -1) {
    const gap = 600 / labels.length;
    return labels.map((label, i) => {
      const x = 20 + i * gap;
      const link = i ? path("M " + (x - 12) + " 72 h 12", "axis") : "";
      return link + rect(x, 49, gap - 12, 46, i === active ? "mito-active" : "protein") +
        text(x + (gap - 12) / 2, 78, label);
    }).join("");
  }
  function sequence(host, labels, render, initial = 0) {
    const choices = actions(host);
    let at = initial;
    const steps = labels.map((label, i) => button(choices, label, () => show(i)));
    const navigation = actions(host);
    const back = button(navigation, previous, () => show(at - 1));
    const forward = button(navigation, next, () => show(at + 1));
    const view = add(host, "div", undefined, "mito-step");
    view.setAttribute("aria-live", "polite");
    function show(i) {
      at = i;
      back.disabled = at === 0;
      forward.disabled = at === labels.length - 1;
      steps.forEach((step, index) => step.setAttribute("aria-pressed", index === at));
      view.replaceChildren();
      render(view, i);
    }
    show(at);
  }
  function describe(view, label, content) {
    view.dir = fa ? "rtl" : "ltr";
    view.lang = fa ? "fa" : "en";
    add(view, "strong", label);
    add(view, "p", content);
  }

  {
    const host = lab("check");
    add(host, "p", "A cell can no longer regenerate ATP. Why does it eventually lose normal function?");
    const explanation = note(host);
    explanation.setAttribute("aria-live", "polite");
    ["Its atoms immediately lose their electrons.",
     "It cannot continuously support many energy-dependent molecular processes.",
     "All its chemical bonds immediately break.",
     "ATP is its only structural material."].forEach((choice, i) => {
      button(actions(host), choice, () => {
        explanation.textContent = i === 1
          ? t("Correct. Cells need usable energy to sustain molecular work and organization.", "درست است. کار مولکولی و حفظ سازمان سلول به انرژی نیاز دارد.")
          : t("Try again. Think about the work ATP hydrolysis supports.", "دوباره تلاش کنید. به کارهایی فکر کنید که با مصرف ATP انجام می‌شوند.");
      });
    });
  }
  {
    const host = lab(1);
    const enzyme = select(group(host), t("Inhibit an enzyme", "مهار آنزیم"), [t("None", "هیچ"), "E₁", "E₂", "E₃"], () => input.refresh());
    const board = graphic(host, "Linear metabolic pathway from A to D", 150);
    const show = results(host, [t("Product output (units)", "محصول (واحد)"), t("Potential accumulation", "انباشت احتمالی")]);
    const input = sliders(host, [[t("Input supply", "ورودی"), 10, 0, 20]], supply => {
      const blocked = +enzyme.value;
      board.innerHTML = flow(["A", "B", "C", "D"], blocked && supply ? blocked - 1 : -1) +
        text(320, 132, blocked ? "E" + blocked + " blocked" : "All reactions available");
      show(blocked ? 0 : supply, blocked && supply ? "ABC"[blocked - 1] : t("None assumed", "بدون انباشت"));
    });
  }
  {
    const host = lab(2);
    const show = results(host, [t("Net ΔG (kJ/mol)", "ΔG خالص (kJ/mol)"), t("Thermodynamic direction", "جهت ترمودینامیکی")]);
    sliders(host, [[t("Process requirement", "انرژی لازم"), 20, 0, 160, 1, "kJ/mol"],
      [t("Available per ATP", "انرژی هر ATP"), 50, 20, 80, 1, "kJ/mol"], ["ATP", 1, 0, 5]],
      (process, energy, n) => {
        const net = process - energy * n;
        show(fmt(net, 0), net < 0 ? t("Favorable", "مطلوب") : net > 0 ? t("Unfavorable", "نامطلوب") : t("Balanced", "متعادل"));
      });
  }
  sequence(lab(3), [t("Initial", "آغاز"), t("Transfer", "انتقال"), t("Final", "پایان")], (view, i) => {
    graphic(view, "Electron moving from donor to acceptor", 180).innerHTML =
      rect(95, 55, 160, 70) + rect(385, 55, 160, 70) + path("M 255 90 h 130", "axis") +
      circle([175, 320, 465][i], 75, 12) + text(175, 114, i === 2 ? "Oxidized donor" : "Donor") +
      text(465, 114, i === 2 ? "Reduced acceptor" : "Acceptor");
    note(view, ["Electron associated with the donor.", "Electron transfer through interacting molecular orbitals.",
      "The donor is oxidized and the acceptor is reduced."][i]);
  });

  function anatomy(board, i) {
    board.innerHTML =
      '<ellipse cx="320" cy="111" rx="244" ry="81" class="' + (i === 0 ? "mito-active" : "protein") + '"/>' +
      '<ellipse cx="320" cy="111" rx="220" ry="62" class="' + (i === 1 ? "mito-active" : "mito-matrix") + '"/>' +
      [188, 254, 320, 386, 452].map((x, j) => path("M " + x + " " + (j % 2 ? 52 : 170) +
        " q -23 " + (j % 2 ? 120 : -120) + " 18 0", i === 2 ? "target" : "curve")).join("") +
      text(320, 44, i === 3 ? "Intermembrane space" : "") +
      text(320, 117, i === 4 ? "Matrix" : "") +
      '<ellipse cx="383" cy="112" rx="19" ry="9" class="' + (i === 5 ? "target" : "axis") + '"/>' +
      [222, 279, 331, 421].map(x => circle(x, 139, i === 6 ? 6 : 3)).join("");
  }
  const anatomyNames = ["Outer membrane", "Inner membrane", "Cristae", "Intermembrane space", "Matrix", "Mitochondrial DNA", "Mitochondrial ribosomes"];
  sequence(lab(4), anatomyNames.map((name, i) => t(name, ["غشای بیرونی","غشای داخلی","کریستاها","فضای بین‌غشایی","ماتریکس","DNA میتوکندری","ریبوزوم‌ها"][i])),
    (view, i) => {
      anatomy(graphic(view, "Mitochondrial cross-section with " + anatomyNames[i] + " highlighted"), i);
      describe(view, anatomyNames[i], ["Interfaces with the cytosol and mediates metabolite movement and protein import.",
        "Selective membrane that houses the respiratory chain and ATP synthase.", "Folds of the inner membrane that provide area and organize respiration.",
        "Space outside the inner membrane into which respiratory complexes translocate protons.", "Internal compartment containing many metabolic enzymes.",
        "Mitochondrial genome organized in nucleoids.", "Translate proteins encoded by mitochondrial DNA."][i]);
    }, 2);
  {
    const host = lab(5);
    const board = graphic(host, "Idealized rectangular crista folds", 180);
    const show = results(host, [t("Contour length (arbitrary units)", "طول پیرامون"), t("Relative length", "طول نسبی")]);
    sliders(host, [[t("Folds", "چین‌ها"), 5, 0, 12], [t("Depth (arbitrary units)", "عمق"), 60, 0, 100]], (n, depth) => {
      const width = 520 / (n || 1);
      const shape = Array.from({length: n}, () => " h " + width / 4 + " v " + (-depth) +
        " h " + width / 2 + " v " + depth + " h " + width / 4).join("");
      board.innerHTML = path("M 60 140 " + (n ? shape : "h 520"));
      show(220 + 2 * n * depth, fmt(1 + 2 * n * depth / 220, 2) + "×");
    });
  }
  const stages = ["Glycolysis", "Pyruvate oxidation", "Citric acid cycle", "Oxidative phosphorylation"];
  sequence(lab(6), stages.map((_, i) => t("Stage ", "مرحلهٔ ") + (i + 1)), (view, i) =>
    describe(view, stages[i], ["Cytosol. Glucose supplies 2 pyruvate, 2 net ATP and 2 NADH.",
      "Matrix. 2 pyruvate produce 2 acetyl-CoA, 2 CO₂ and 2 NADH.",
      "Matrix. 2 turns yield 4 CO₂, 6 NADH, 2 FAD-linked pairs and 2 GTP or ATP.",
      "Inner membrane. Electron transfer to oxygen powers proton pumping. ATP synthase uses the gradient."][i]));
  {
    const host = lab(7);
    const show = results(host, [t("ATP investment", "ATP مصرفی"), t("ATP production", "ATP تولیدی"),
      t("Net ATP", "ATP خالص"), "NADH", t("Pyruvate", "پیرووات")]);
    sliders(host, [[t("Glucose molecules", "مولکول گلوکز"), 1, 1, 20]], n => show("−" + (2*n), "+" + (4*n), 2*n, 2*n, 2*n));
  }
  const cycle = [
    ["Citrate formation", "Acetyl-CoA combines with oxaloacetate to form citrate (6 C). CoA is released."],
    ["Isomerization", "Citrate is rearranged to isocitrate (6 C)."],
    ["First oxidative decarboxylation", "Isocitrate yields α-ketoglutarate (5 C), CO₂ and NADH."],
    ["Second oxidative decarboxylation", "α-Ketoglutarate yields succinyl-CoA (4 C), CO₂ and NADH."],
    ["Substrate-level phosphorylation", "Succinyl-CoA yields succinate (4 C) and GTP or ATP."],
    ["Succinate oxidation", "Succinate yields fumarate (4 C). Electrons pass via enzyme-bound FAD to ubiquinone."],
    ["Hydration", "Fumarate is hydrated to malate (4 C)."],
    ["Oxaloacetate regeneration", "Malate is oxidized to oxaloacetate (4 C), producing NADH."],
  ];
  sequence(lab(8), cycle.map((_, i) => String(i + 1)), (view, i) => describe(view, ...cycle[i]));
  const proteins = ["Complex I", "Complex II", "Ubiquinone", "Complex III", "Cytochrome c", "Complex IV"];
  sequence(lab(9), proteins, (view, i) => describe(view, proteins[i], [
    "Transfers a pair of electrons from NADH to ubiquinone. Conventional translocation: 4 H⁺ per pair.",
    "Transfers succinate-derived electrons to ubiquinone. No proton pumping.",
    "Lipid-soluble carrier shared by Complex I and Complex II electron entry.",
    "Transfers electrons to cytochrome c through the Q cycle. Conventional bookkeeping: 4 H⁺ per pair.",
    "Mobile protein carrying one electron at a time toward Complex IV.",
    "Reduces O₂ to water. Conventional bookkeeping: 2 H⁺ translocated per electron pair.",
  ][i]));
  {
    const host = lab(10);
    const route = select(group(host), t("Electron entry", "ورود الکترون"), ["NADH", t("Succinate", "سوکسینات")], restart);
    const board = graphic(host, "Electron-pair route through respiratory proteins", 150);
    const show = results(host, [t("Stage", "مرحله"), t("Accumulated H⁺ equivalents per pair", "معادل پروتون جابه‌جا شده")]);
    let at = 0;
    const controls = actions(host);
    button(controls, reset, restart);
    const advance = button(controls, t("Advance electron transfer", "پیشروی انتقال الکترون"), () => { at++; draw(); });
    function restart() { at = 0; draw(); }
    function draw() {
      const succinate = +route.value;
      const names = [succinate ? "Succinate" : "NADH", succinate ? "II" : "I", "Q", "III", "Cyt c", "IV", "O₂"];
      const h = [0, succinate ? 0 : 4, 0, 4, 0, 2, 0];
      board.innerHTML = flow(names, at);
      show(names[at], h.slice(0, at + 1).reduce((a, b) => a + b, 0));
      advance.disabled = at === names.length - 1;
    }
    draw();
  }
  {
    const host = lab(11);
    const board = graphic(host, "Proton activity and potential on either side of the inner membrane", 184);
    const show = results(host, [t("Chemical (mV)", "سهم شیمیایی (mV)"), t("Inward drive (mV)", "نیروی محرک (mV)"),
      t("Inward ΔG (kJ/mol)", "ΔG ورود (kJ/mol)"), t("Favored direction", "جهت مطلوب")]);
    const input = sliders(host, [[t("IMS potential relative to matrix", "پتانسیل فضای بین‌غشایی نسبت به ماتریکس"), 150, -220, 220, 1, "mV"],
      [t("Matrix pH", "pH ماتریکس"), 7.8, 6, 9, 0.1], [t("IMS pH", "pH فضای بین‌غشایی"), 7.2, 6, 9, 0.1],
      [t("Temperature", "دما"), 310, 273, 330, 1, "K"]], (v, matrix, ims, temp) => {
      const {chemicalMv, inwardMv, energy} = protonDrive(v, matrix, ims, temp);
      show(fmt(chemicalMv), fmt(inwardMv), fmt(energy, 2), Math.abs(inwardMv) < 1e-8 ? t("Balanced", "متعادل") :
        inwardMv > 0 ? t("Into matrix", "به ماتریکس") : t("Out of matrix", "به خارج ماتریکس"));
      const protons = (count, y) => Array.from({length: count}, (_, i) => circle(95 + i * 36, y, 4)).join("");
      board.innerHTML = text(320, 29, "IMS · pH " + ims) + protons(Math.round(5 + (8 - ims)*5), 54) +
        rect(55, 75, 530, 24) + protons(Math.round(5 + (8 - matrix)*5), 121) + text(320, 159, "Matrix · pH " + matrix);
    });
    const presets = actions(host);
    button(presets, reset, () => input.set());
    button(presets, t("Electrical only", "فقط الکتریکی"), () => input.set([150, 7.2, 7.2, 310]));
    button(presets, t("Remove electrical difference", "حذف اختلاف پتانسیل"), () => input.set([0, 7.8, 7.2, 310]));
    button(presets, t("Remove both", "حذف هر دو اختلاف"), () => input.set([0, 7.2, 7.2, 310]));
  }

  function rotor(board, angle, count = 8) {
    const radians = angle / 180 * Math.PI;
    const sites = ["L", "T", "O"];
    const phase = Math.floor(angle % 360 / 120);
    const ring = Array.from({length: count}, (_, i) => {
      const theta = radians + 2 * Math.PI * i / count;
      return circle(174 + 72 * Math.cos(theta), 127 + 72 * Math.sin(theta), 9, i ? "point" : "gate");
    }).join("");
    board.innerHTML = '<circle cx="174" cy="127" r="77" class="protein"/>' + ring +
      path("M 174 127 l " + 58*Math.cos(radians) + " " + 58*Math.sin(radians), "target") +
      text(174, 237, "Fₒ · c-ring") + text(468, 237, "F₁ · catalytic sites") +
      sites.map((_, i) => rect(362 + i * 72, 92, 63, 73, i === phase ? "mito-active" : "protein") +
        text(394 + i * 72, 134, sites[(i + phase) % 3])).join("") + text(320, 29, angle + "°");
  }
  {
    const host = lab(12);
    const board = graphic(host, "ATP synthase rotor and three binding-change states", 254);
    const control = sliders(host, [[t("Rotor angle", "زاویهٔ چرخانه"), 0, 0, 360, 1, "°"]], angle => rotor(board, angle));
    const modes = actions(host);
    let timer;
    let angle = 0;
    button(modes, t("Manual exploration", "کاوش دستی"), () => { clearInterval(timer); timer = undefined; });
    button(modes, t("Continuous rotation", "چرخش پیوسته"), () => {
      if (!timer) timer = setInterval(() => { angle = (angle + 3) % 360; control.set([angle]); }, 60);
    });
    [0,120,240,360].forEach(degrees => button(modes, degrees + "°", () => {
      clearInterval(timer);
      timer = undefined;
      angle = degrees;
      control.set([angle]);
    }));
  }
  {
    const host = lab(13);
    const board = graphic(host, "ATP synthase ring stoichiometry", 254);
    const show = results(host, [t("H⁺ per revolution", "پروتون در هر دور"), t("Intrinsic H⁺ per ATP", "پروتون به ازای ATP")]);
    sliders(host, [[t("c-ring subunits", "زیرواحد حلقهٔ c"), 8, 8, 16]], n => { rotor(board, 0, n); show(n, fmt(n/3, 2)); });
  }
  {
    const host = lab(14);
    const shuttle = select(group(host), t("Cytosolic NADH shuttle", "شاتل NADH سیتوزولی"),
      ["Malate–aspartate", "Glycerol-3-phosphate"], () => input.refresh());
    const show = results(host, [t("Glycolysis ATP", "ATP گلیکولیز"), t("Cycle ATP/GTP", "ATP/GTP چرخه"),
      t("Cytosolic NADH", "NADH سیتوزولی"), t("Matrix NADH", "NADH ماتریکس"), t("FAD-linked equivalents", "معادل FAD"),
      t("Total ATP equivalents", "کل معادل ATP"), t("ATP per glucose", "ATP به ازای گلوکز")]);
    const input = sliders(host, [[t("Glucose molecules", "مولکول گلوکز"), 1, 1, 20],
      [t("ATP per matrix NADH", "ATP از NADH ماتریکس"), 2.5, 0.5, 4, 0.1],
      [t("ATP per Q-entry pair", "ATP از ورود به Q"), 1.5, 0.5, 3, 0.1]],
      (glucose, n, q) => show(...atpAccounting(glucose, n, q, +shuttle.value ? "glycerol" : "malate").map(x => fmt(x))));
    button(actions(host), reset, () => { shuttle.value = 0; input.set(); });
  }
  {
    const host = lab(15);
    const show = results(host, [t("Gradient level", "اندازهٔ گرادیان"), t("ATP-related flux", "شار مرتبط با ATP"), t("Leak-related flux", "شار نشت")]);
    const input = sliders(host, [[t("Respiratory capacity", "ظرفیت تنفسی"), 80, 0, 150],
      [t("ATP demand", "تقاضای ATP"), 60, 0, 150], [t("Proton leak", "نشت پروتون"), 15, 0, 150]], (p, a, l) => {
      const [g, atp, leak] = steadyGradient(p, a, l);
      show(fmt(100*g, 0) + "%", fmt(atp), fmt(leak));
    });
    const presets = actions(host);
    [[t("Baseline", "خط پایه"), [80,60,15]], [t("High ATP demand", "تقاضای زیاد ATP"), [80,120,15]],
      [t("High proton leak", "نشت زیاد پروتون"), [80,60,100]], [t("No respiratory supply", "بدون پمپاژ"), [0,60,15]]]
      .forEach(([label, values]) => button(presets, label, () => input.set(values)));
  }
  {
    const host = lab(16);
    const mode = select(group(host), t("Mitochondrial remodeling", "تغییر شکل میتوکندری"), [t("Fusion", "همجوشی"), t("Fission", "شکافت")], render);
    const target = add(host, "div");
    function render() {
      target.replaceChildren();
      sequence(target, ["1", "2", "3"], (view, i) => {
        const phase = +mode.value ? 2 - i : i;
        const board = graphic(view, "Mitochondrial morphology during remodeling", 180);
        board.innerHTML = phase === 2 ? rect(110, 53, 420, 72) : phase === 1 ?
          path("M 110 86 C 110 32 252 42 307 72 Q 320 88 333 72 C 388 42 530 32 530 86 C 530 144 388 137 333 107 Q 320 91 307 107 C 253 137 110 144 110 86 Z", "protein") :
          rect(100, 53, 194, 72) + rect(346, 53, 194, 72);
        note(view, (+mode.value ? ["Connected mitochondrion", "Membrane constriction", "Separated mitochondria"] :
          ["Separated mitochondria", "Outer- and inner-membrane remodeling", "Connected mitochondrion"])[i]);
      });
    }
    render();
  }

  function stored(key, fallback) {
    try { return JSON.parse(localStorage.getItem("bioem23-" + key)) ?? fallback; }
    catch { return fallback; }
  }
  function save(key, value) {
    try { localStorage.setItem("bioem23-" + key, JSON.stringify(value)); }
    catch { /* The controls still work in browsers that block local storage. */ }
  }
  function download(name, text) {
    const link = document.createElement("a");
    link.href = URL.createObjectURL(new Blob([text], {type: "text/plain;charset=utf-8"}));
    link.download = name;
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 5000);
  }
  async function copy(value, status, filename) {
    try {
      await navigator.clipboard.writeText(value);
      status.textContent = t("Copied", "کپی شد");
    } catch {
      download(filename, value);
      status.textContent = t("Saved as a text file", "به‌صورت فایل متنی ذخیره شد");
    }
  }
  function worksheet(host, key, labelPairs, title, downloadOnly = false) {
    const values = stored(key, {});
    function fields(parent, sheet) {
      const area = group(parent);
      const show = results(parent, [t("Fields completed", "موارد تکمیل‌شده")]);
      const current = values[sheet] ??= Array(labelPairs.length).fill("");
      const update = () => show(current.filter(value => value.trim()).length + " / " + current.length);
      labelPairs.forEach(([en, persian], i) => {
        const label = add(area, "label", t(en, persian), "membrane-input");
        const field = add(label, i >= 3 ? "textarea" : "input");
        if (field.tagName === "TEXTAREA") field.rows = 3;
        field.value = current[i];
        field.addEventListener("input", () => { current[i] = field.value; save(key, values); update(); });
      });
      update();
    }
    const area = add(host, "div");
    let selection;
    if (downloadOnly) {
      selection = select(group(host), t("Structure", "ساختار"), data.structures.map(entry => entry.id + " · " + t(entry.label, entry.fa)), render);
    }
    function render() {
      area.replaceChildren();
      fields(area, selection ? data.structures[+selection.value].id : "Tom20");
    }
    render();
    const tools = actions(host);
    const status = add(tools, "span");
    status.setAttribute("role", "status");
    button(tools, title, () => {
      const report = Object.entries(values).map(([sheet, current]) => [sheet,
        ...labelPairs.map(([label], i) => label + ": " + (current[i] || ""))].join("\n")).join("\n\n");
      if (downloadOnly) download(key + ".txt", report);
      else copy(report, status, key + ".txt");
    });
  }
  worksheet(lab(17), "microscopy", [["Specimen or cell type", "نمونه یا نوع سلول"],
    ["Fluorescently labeled structure", "ساختار نشان‌دار"], ["Dominant morphology", "شکل غالب"],
    ["Motion or changes", "حرکت یا تغییرات"], ["Interpretation", "تفسیر"], ["Limitations", "محدودیت‌ها"]],
    t("Copy laboratory record", "کپی دفتر آزمایشگاه"));
  worksheet(lab(18), "structures", [["Experimental method", "روش تجربی"], ["Reported resolution", "تفکیک‌پذیری"],
    ["Organism", "جاندار"], ["Molecular organization and functional interpretation", "آرایش مولکولی و تفسیر کارکرد"]],
    t("Export molecular observations", "دریافت یادداشت‌های ساختاری"), true);

  function structure(host) {
    const entry = data.structures.find(model => model.id === host.dataset.mitoStructure);
    const board = add(host, "canvas", undefined, "membrane-graphic rotatable mito-structure-canvas");
    board.width = 960;
    board.height = 555;
    board.setAttribute("role", "img");
    board.setAttribute("aria-label", t(entry.label, entry.fa) + " · " + entry.id);
    const ctx = board.getContext("2d");
    note(host, [entry.method, entry.organism, entry.resolution].join(" · "));
    const chains = Object.values(entry.chains);
    const points = chains.flat();
    const center = [0,1,2].map(axis => points.reduce((sum, point) => sum + point[axis], 0) / points.length);
    const span = points.reduce((max, point) => Math.max(max,
      Math.hypot(...point.map((coordinate, axis) => coordinate - center[axis]))), 0);
    const palette = ["#377bab", "#d27c54", "#5a9c8b", "#9d75b6", "#a58b41", "#4d9ec2"];
    let angles = [25, 20, 100];
    let lastDrag;
    sliders(host, [[t("Azimuth", "زاویهٔ افقی"), 25, -180, 180, 1, "°"],
      [t("Elevation", "زاویهٔ عمودی"), 20, -90, 90, 1, "°"],
      [t("Zoom", "بزرگ‌نمایی"), 100, 55, 240, 1, "%"]], (azimuth, elevation, zoom) => {
      angles = [azimuth, elevation, zoom];
      const a = azimuth * Math.PI / 180;
      const e = elevation * Math.PI / 180;
      const scale = 2.45 * zoom / span;
      const cosA = Math.cos(a), sinA = Math.sin(a), cosE = Math.cos(e), sinE = Math.sin(e);
      ctx.clearRect(0, 0, board.width, board.height);
      ctx.lineWidth = 2.2;
      ctx.lineJoin = "round";
      chains.forEach((chain, index) => {
        let last;
        ctx.beginPath();
        ctx.strokeStyle = palette[index % palette.length];
        for (const point of chain) {
          const x = point[0] - center[0], y = point[1] - center[1], z = point[2] - center[2];
          const u = x * cosA + z * sinA, w = z * cosA - x * sinA;
          const px = 480 + scale * u, py = 277 - scale * (y * cosE - w * sinE);
          if (last && Math.hypot(point[0]-last[0], point[1]-last[1], point[2]-last[2]) < 4.8) ctx.lineTo(px, py);
          else ctx.moveTo(px, py);
          last = point;
        }
        ctx.stroke();
      });
    });
    const [azimuth, elevation] = host.querySelectorAll('input[type="range"]');
    board.addEventListener("pointerdown", event => {
      lastDrag = [event.clientX, event.clientY, ...angles];
      board.setPointerCapture(event.pointerId);
    });
    board.addEventListener("pointermove", event => {
      if (!lastDrag) return;
      const horizontal = lastDrag[2] + event.clientX - lastDrag[0];
      azimuth.value = ((horizontal + 180) % 360 + 360) % 360 - 180;
      elevation.value = Math.max(-90, Math.min(90, lastDrag[3] + event.clientY - lastDrag[1]));
      azimuth.dispatchEvent(new Event("input"));
      elevation.dispatchEvent(new Event("input"));
    });
    board.addEventListener("lostpointercapture", () => { lastDrag = null; });
  }
  const viewerObserver = new IntersectionObserver(entries => {
    entries.filter(entry => entry.isIntersecting).forEach(({target}) => {
      viewerObserver.unobserve(target);
      structure(target);
    });
  }, {rootMargin: "360px"});
  root.querySelectorAll("[data-mito-structure]").forEach(viewer => viewerObserver.observe(viewer));

  function plot(board, rows, maximum, series, xLabel, yLabel) {
    const start = rows[0][0], end = rows.at(-1)[0];
    const x = v => 73 + 530 * (v - start) / (end - start);
    const y = v => 200 - 163 * v / maximum;
    const steps = [0, 0.25, 0.5, 0.75, 1];
    board.innerHTML = path("M 73 37 v 163 h 530", "axis") +
      steps.map(v => path("M 73 " + y(v * maximum) + " h 530", "grid") +
        text(43, y(v*maximum) + 5, fmt(v*maximum, maximum > 4 ? 0 : 2)) +
        text(x(start + (end-start)*v), 226, fmt(start + (end-start)*v, end > 4 ? 0 : 1))).join("") +
      text(328, 254, xLabel) + text(332, 24, yLabel) +
      series.map((cls, i) => path(rows.map((row, j) => (j ? "L " : "M ") +
        fmt(x(row[0]), 3) + " " + fmt(y(row[1+i]), 3)).join(" "), cls)).join("");
  }
  {
    const host = lab(19);
    const board = graphic(host, "Four synthetic oxygen consumption measurements", 272);
    const show = results(host, [t("Basal mitochondrial OCR", "OCR پایهٔ میتوکندری"), t("ATP-linked OCR", "OCR مرتبط با ATP"),
      t("Leak-associated OCR", "OCR مرتبط با نشت"), t("Maximal mitochondrial OCR", "بیشینهٔ OCR میتوکندری"),
      t("Spare respiratory capacity", "ظرفیت تنفسی ذخیره"), t("Apparent efficiency", "بازده ظاهری")]);
    const labels = [t("Initial OCR", "مصرف اکسیژن اولیه"), t("After ATP synthase inhibition", "پس از مهار سنتاز ATP"),
      t("Peak uncoupled OCR", "بیشینهٔ OCR"), t("Residual OCR", "OCR باقی‌مانده")];
    const input = sliders(host, labels.map((label, i) => [label, [100,35,160,15][i], 0, 240]), (...values) => {
      plot(board, values.map((value, i) => [i+1, value]), 240, ["curve"], "Measurement stage", "OCR · relative units");
      show(...oxygenAccounting(...values).map((value, i) => value === null ? "—" : i === 5 ? fmt(value) + "%" : fmt(value, 0)));
    });
    button(actions(host), t("Restore example data", "بازگردانی دادهٔ نمونه"), () => input.set());
  }
  {
    const host = lab(20);
    const show = results(host, [t("Ideal concentration ratio", "نسبت ایده‌آل غلظت"), t("Total signal index", "نمایهٔ سیگنال کل")]);
    sliders(host, [[t("Matrix-negative potential magnitude", "بزرگی پتانسیل منفی ماتریکس"), 150, 0, 220, 1, "mV"],
      [t("Relative mitochondrial volume", "حجم نسبی میتوکندری"), 1, 0.1, 3, 0.1, "×"]],
      (v, volume) => { const [ratio, total] = fluorescence(v, volume); show(fmt(ratio) + "×", fmt(total)); });
  }
  {
    const host = lab(21);
    const graph = root.querySelector('[data-mito-figure="14"]');
    const board = graphic(graph, "Normalized gradient, ATP-related flux and leak-related flux over 60 seconds", 272);
    const show = results(host, [t("Initial gradient", "گرادیان اولیه"), t("Gradient at 60 s", "گرادیان در ثانیهٔ ۶۰")]);
    const input = sliders(host, [[t("Respiratory pump", "پمپاژ تنفسی"), 0.8, 0, 2, 0.05, "s⁻¹"],
      [t("ATP demand", "تقاضای ATP"), 0.6, 0, 2, 0.05, "s⁻¹"], [t("Proton leak", "نشت پروتون"), 0.15, 0, 2, 0.05, "s⁻¹"],
      [t("Demand at 15–30 s", "تقاضا در ۱۵ تا ۳۰ ثانیه"), 1.2, 0, 3, 0.05, "s⁻¹"],
      [t("Leak at 30–45 s", "نشت در ۳۰ تا ۴۵ ثانیه"), 1, 0, 3, 0.05, "s⁻¹"]], (...values) => {
      const rows = gradientTrace(...values);
      plot(board, rows, Math.max(0.8, ...rows.flatMap(row => row.slice(1))), ["curve", "curve second", "curve mito-leak"],
        "Time (s)", "Normalized gradient and fluxes");
      show(fmt(rows[0][1], 3), fmt(rows.at(-1)[1], 5));
    });
    const legend = add(graph, "div", undefined, "mito-legend");
    ["Normalized gradient", "ATP-related flux", "Leak-related flux"].forEach((label, i) => add(legend, "span", label, "series-" + i));
    button(actions(host), reset, () => input.set());
  }

  {
    const host = lab("exam");
    const questions = data.questions;
    const chosen = stored("exam", {});
    let index = 0;
    let graded = false;
    const progress = add(host, "p");
    progress.setAttribute("role", "status");
    const steps = actions(host);
    const buttons = questions.map((question, i) => button(steps, String(i + 1), () => { index = i; render(); }));
    const view = add(host, "fieldset", undefined, "membrane-question");
    view.lang = fa ? "fa" : "en";
    view.dir = fa ? "rtl" : "ltr";
    const controls = actions(host);
    const back = button(controls, previous, () => { index--; render(); });
    const forward = button(controls, next, () => { index++; render(); });
    button(controls, t("Submit examination", "ثبت آزمون"), () => { graded = true; render(); });
    button(controls, reset, () => {
      Object.keys(chosen).forEach(key => delete chosen[key]);
      save("exam", chosen);
      graded = false;
      index = 0;
      render();
    });
    const feedback = note(host);
    feedback.setAttribute("role", "status");
    function update() {
      progress.textContent = t("Question ", "پرسش ") + (index + 1) + " / 20 · " +
        Object.keys(chosen).length + t(" answered", " پاسخ");
      buttons.forEach((node, i) => {
        node.classList.toggle("answered", Object.hasOwn(chosen, i));
        node.setAttribute("aria-pressed", i === index);
      });
      if (graded) {
        const score = questions.filter((question, i) => chosen[i] === question[1]).length;
        const question = questions[index];
        feedback.textContent = t("Score ", "امتیاز ") + score + " / 20 · " + question[2][question[1]] + ". " + question[3];
      } else feedback.textContent = "";
    }
    function render() {
      view.replaceChildren();
      const [prompt, , options] = questions[index];
      add(view, "legend", prompt);
      options.forEach((choice, i) => {
        const label = add(view, "label", undefined, "membrane-choice");
        const input = add(label, "input");
        Object.assign(input, {type: "radio", name: "mito-exam-answer", checked: chosen[index] === i});
        label.append(document.createTextNode(choice));
        input.addEventListener("change", () => { chosen[index] = i; save("exam", chosen); update(); });
      });
      back.disabled = index === 0;
      forward.disabled = index === questions.length - 1;
      update();
    }
    render();
  }

  function checklist(host, key, entries, containerFor) {
    const selected = new Set(stored(key, []));
    const show = results(host, [t("Completed", "تکمیل‌شده")]);
    const bar = add(host, "progress");
    bar.max = entries.length;
    bar.setAttribute("aria-label", t("Completion", "پیشرفت"));
    const fields = entries.map((label, i) => {
      const row = add(containerFor(i), "label", undefined, "membrane-toggle");
      const input = add(row, "input");
      input.type = "checkbox";
      input.checked = selected.has(i);
      row.prepend(document.createTextNode(label));
      input.addEventListener("change", () => {
        if (input.checked) selected.add(i);
        else selected.delete(i);
        update();
      });
      return input;
    });
    function update() {
      bar.value = selected.size;
      show(selected.size + " / " + entries.length);
      save(key, [...selected]);
    }
    update();
    const controls = actions(host);
    const status = add(controls, "span");
    status.setAttribute("role", "status");
    button(controls, t("Copy progress record", "کپی گزارش پیشرفت"), () =>
      copy(entries.map((label, i) => (selected.has(i) ? "[x] " : "[ ] ") + label).join("\n"), status, key + ".txt"));
    button(controls, reset, () => {
      selected.clear();
      fields.forEach(input => { input.checked = false; });
      update();
    });
  }
  const homework = [...root.querySelectorAll("[data-mito-homework]")];
  checklist(lab("homework"), "homework", homework.map((_, i) => t("Mark assignment ", "تمرین ") + (i+1) +
    t(" complete", " انجام شد")), i => homework[i]);
  {
    const host = lab("progress");
    const entries = [];
    const containers = [];
    let fieldset;
    data.milestones.forEach(line => {
      if (line.startsWith("####")) {
        fieldset = add(host, "fieldset");
        add(fieldset, "legend", line.replace(/^#### \*\*|\*\*$/g, ""));
      } else {
        entries.push(line);
        containers.push(fieldset);
      }
    });
    checklist(host, "milestones", entries, i => containers[i]);
  }
})();
