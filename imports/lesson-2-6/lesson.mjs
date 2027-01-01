import {PROTON_MOMENT, BOHR_MAGNETON, magnetization, radians, thermalRatio, protonMagnetism,
  bloodSusceptibility, crystalMoment, torque, singletYield, motionalVoltage, induction, orientationDistribution, meanAlignment} from "./models.mjs";
import {mountStudy} from "./study.mjs";

(() => {
  const root = document.querySelector(".magnetic-lesson");
  const data = JSON.parse(root.querySelector("#magnetic-data").textContent);
  const display = value => data.ui?.[String(value).trim()] ?? value;
  const t = (en, fa) => document.documentElement.lang === "fa" ? fa : en;
  const lab = id => root.querySelector('[data-magnetic-lab="' + id + '"]');
  const fmt = (n, decimals = 2) => (Math.abs(n) < 0.5 * 10 ** -decimals ? 0 : n).toFixed(decimals).replace("-", "−");
  const exp = (n, decimals = 3) => n.toExponential(decimals);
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
    const fields = specs.map(([label, initial, min, max, step = 1, unit = ""]) => {
      const row = add(host, "label", undefined, "membrane-input");
      add(row, "span", label);
      const value = add(row, "span", undefined, "magnetic-slider-value");
      const input = add(row, "input");
      Object.assign(input, {type: "range", min, max, step, value: initial});
      function show() {
        value.textContent = input.value + (unit ? " " + unit : "");
        input.setAttribute("aria-valuetext", value.textContent);
      }
      show();
      return {input, show, initial};
    });
    function refresh() { update(...fields.map(({input}) => +input.value)); }
    fields.forEach(({input, show}) => input.addEventListener("input", () => { show(); refresh(); }));
    refresh();
    return {
      fields: fields.map(({input}) => input),
      refresh,
      set(values = fields.map(({initial}) => initial)) {
        fields.forEach(({input, show}, i) => { input.value = values[i] ?? input.value; show(); });
        refresh();
      },
    };
  }
  function results(host, labels) {
    const grid = add(host, "div", undefined, "membrane-results");
    grid.setAttribute("aria-live", "polite");
    const fields = labels.map(label => add(add(grid, "div", label, "membrane-result"), "output"));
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
  const label = (x, y, value) => '<text x="' + x + '" y="' + y + '" text-anchor="middle">' + String(display(value)).replaceAll("&", "&amp;").replaceAll("<", "&lt;") + '</text>';
  const path = (d, cls = "curve") => '<path d="' + d + '" class="' + cls + '"/>';
  const circle = (x, y, r, cls = "point") => '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" class="' + cls + '"/>';
  const rect = (x, y, w, h, cls = "protein") => '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="8" class="' + cls + '"/>';
  const fieldLabel = t("Static field", "میدان ایستا");
  const temperature = t("Temperature", "دما");
  const angleLabel = t("Angle", "زاویه");
  const hematocrit = t("Hematocrit", "هماتوکریت");
  const saturation = t("Oxygen saturation", "اشباع اکسیژن");
  const showResults = (host, labels) => results(host, labels.map(pair => Array.isArray(pair) ? t(...pair) : pair));

  function plot(board, series, settings) {
    const {xmax, ymax, xLabel, yLabel, ymin = 0, xUnit = "", xDecimals = 0, yDecimals = 2} = settings;
    const x = value => 77 + 526 * value / xmax;
    const y = value => 195 - 151 * (value - ymin) / (ymax - ymin);
    const ticks = [0,0.25,0.5,0.75,1];
    board.innerHTML = path("M 77 44 v 151 h 526", "axis") +
      ticks.map(tick => {
        const yTick = ymin + (ymax - ymin) * tick;
        const xTick = tick * xmax;
        return path("M 77 " + y(yTick) + " h 526", "grid") + label(42, y(yTick) + 5, fmt(yTick,yDecimals)) +
          label(x(xTick), 217, fmt(xTick,xDecimals) + xUnit);
      }).join("") + label(340, 26, yLabel) + label(340, 248, xLabel) +
      series.map((points, index) => path(points.map(([u, v], i) => (i ? "L " : "M ") +
        x(u).toFixed(2) + " " + y(v).toFixed(2)).join(" "), "curve mag-series-" + index)).join("");
  }
  function legend(host, names) {
    const panel = add(host, "div", undefined, "mag-legend");
    names.forEach((name, i) => add(panel, "span", name, "mag-legend-" + i));
  }
  function sequence(host, titles, display, start = 0) {
    const steps = actions(host);
    const controls = actions(host);
    const panel = add(host, "div", undefined, "mag-step");
    panel.setAttribute("aria-live", "polite");
    let index = start;
    const buttons = titles.map((title, i) => button(steps, title, () => render(i)));
    const back = button(controls, t("Previous", "قبلی"), () => render(index - 1));
    const forward = button(controls, t("Next", "بعدی"), () => render(index + 1));
    function render(i) {
      index = i;
      back.disabled = i === 0;
      forward.disabled = i === titles.length - 1;
      buttons.forEach((control, j) => control.setAttribute("aria-pressed", i === j));
      panel.replaceChildren();
      display(panel, i);
    }
    render(start);
  }

  {
    const host = lab(1);
    const materials = [t("Water", "آب"), t("Illustrative weak diamagnet", "دیامغناطیس ضعیف نمونه"),
      t("Illustrative weak paramagnet", "پارامغناطیس ضعیف نمونه")];
    const controls = group(host);
    const sample = select(controls, t("Material", "ماده"), materials, () => input.refresh());
    const board = graphic(host, "Induced magnetic moment direction relative to the applied field");
    const show = showResults(host, [["Volume susceptibility (ppm SI)", "پذیرفتاری حجمی (ppm SI)"], ["Magnetization (A/m)", "مغناطش (A/m)"]]);
    const input = sliders(controls, [[fieldLabel, 3, 0, 7, .1, "T"]], field => {
      const ppm = [-9.05,-4,4][+sample.value];
      const strength = magnetization(ppm, field);
      const direction = strength < 0 ? t("Opposes applied field", "خلاف میدان") : strength > 0 ?
        t("Follows applied field", "هم‌جهت میدان") : t("Zero magnetization", "مغناطش صفر");
      board.innerHTML = rect(163, 62, 314, 75) + label(320, 107, materials[+sample.value]) +
        label(320, 175, direction);
      show(fmt(ppm) + " ppm", fmt(strength) + " A/m");
    });
  }
  {
    const host = lab(2);
    const show = showResults(host, [["Thermal polarization", "قطبش گرمایی"], ["Hydrogen nuclei in 1 L specimen", "هسته‌های هیدروژن نمونه"],
      ["Net population difference", "اختلاف جمعیت اسپینی"], ["Magnetization per specimen volume", "مغناطش واحد حجم"]]);
    const input = sliders(group(host), [[fieldLabel, 3, 0, 9.4, .1, "T"], [temperature, 310, 260, 340, 1, "K"],
      [t("Water volume fraction", "کسر حجمی آب"), 75, 0, 100, 1, "%"]], (field, temp, water) => {
      const [p, n, diff, m] = protonMagnetism(field, temp, water / 100);
      show(fmt(p * 1e6) + " ppm", exp(n), exp(diff), exp(m) + " A/m");
    });
    const presets = actions(host);
    [1.5,3,7].forEach(field => button(presets, field + " T", () => input.set([field])));
  }
  {
    const host = lab(3);
    const controls = group(host);
    const names = [t("Alpha subunits", "زیرواحدهای آلفا"), t("Beta subunits", "زیرواحدهای بتا"),
      t("Heme groups", "گروه‌های هِم"), t("Iron centers", "مراکز آهن"), t("Bound oxygen", "اکسیژن متصل")];
    const part = select(controls, t("Highlight molecular component", "برجسته‌سازی جزء مولکولی"), names, () => input.refresh());
    part.value = 2;
    const board = graphic(host, "Schematic of the four hemoglobin subunits and heme sites", 270);
    const text = note(host);
    const show = results(host, [t("Occupied oxygen sites", "جایگاه‌های دارای اکسیژن")]);
    const input = sliders(controls, [[t("Bound oxygen molecules", "مولکول‌های اکسیژن متصل"), 4, 0, 4]], bound => {
      const key = +part.value;
      const sites = [[247,79], [393,79], [247,188], [393,188]];
      board.innerHTML = sites.map(([x, y], i) => circle(x,y,57, i%2 === key ? "mag-highlight" : "protein") +
        circle(x,y,19, key === 2 ? "mag-highlight" : "mag-site") + circle(x,y,7,key === 3 ? "target" : "gate") +
        (i < bound ? circle(x+23,y-20,8,key === 4 ? "target" : "point") : "") +
        label(x-29,y+32, i%2 ? "β" : "α")).join("");
      text.textContent = display(["Two alpha globin chains contribute one heme each.", "Two beta globin chains contribute one heme each.",
        "The four heme groups provide four reversible oxygen-binding sites.", "Each heme includes an iron center.",
        "Occupancy here represents a chosen count of bound oxygen molecules."][key]);
      show(bound + " / 4");
    });
  }
  {
    const host = lab(4);
    const show = showResults(host, [["Deoxygenated sites", "جایگاه‌های بدون اکسیژن"],
      ["Susceptibility increase vs fully oxygenated blood", "افزایش پذیرفتاری نسبت به خون کاملاً اکسیژن‌دار"]]);
    sliders(group(host), [[saturation, 70, 0, 100, 1,"%"], [hematocrit,45,0,70,1,"%"]], (y,hct) =>
      show((100-y) + "%", fmt(bloodSusceptibility(hct/100,y/100),3) + " ppm"));
  }
  {
    const host = lab(5);
    const board = graphic(host, "Idealized crystal chain", 140);
    const show = showResults(host, [["Moment per crystal", "گشتاور دوقطبی هر بلور"], ["Net chain moment", "گشتاور دوقطبی زنجیره"]]);
    sliders(group(host), [[t("Crystals", "تعداد بلورها"),20,1,35], [t("Equivalent diameter", "قطر معادل"),45,20,90,1,"nm"],
      [t("Alignment factor", "ضریب هم‌راستایی"),100,0,100,1,"%"]], (count, diameter, alignment) => {
      const m = crystalMoment(diameter);
      const gap = Math.min(42, 550 / count);
      board.innerHTML = rect(32,38,576,54) +
        Array.from({length:count}, (_,i) => circle(320+gap*(i-(count-1)/2),65,Math.min(14,gap*.38),i % 2 ? "mag-site" : "point")).join("") +
        label(320,119,count+" crystals · "+alignment+"%");
      show(exp(m)+" A·m²", exp(m*count*alignment/100)+" A·m²");
    });
  }
  {
    const host = lab(6);
    const board = graphic(host, "Bacterial moment at an angle to a uniform magnetic field", 236);
    const show = showResults(host, [["Magnetic torque", "گشتاور مغناطیسی"], ["Magnetic-to-thermal energy scale", "نسبت انرژی مغناطیسی به گرمایی"]]);
    const input = sliders(group(host), [[t("Bacterial moment", "گشتاور دوقطبی باکتری"),4,.1,10,.1,"×10⁻¹⁶ A·m²"],
      [fieldLabel,50,0,200,1,"µT"],[angleLabel,60,0,180,1,"°"]], (m,field,angle) => {
      board.innerHTML = path("M 95 118 h 450","guide") + label(506,102,"B") +
        '<g transform="rotate('+(-angle)+' 320 118)">'+rect(237,99,166,38)+
        [275,298,321,344,367].map(x => circle(x,118,5)).join("")+'</g>'+label(320,215,angle+"°");
      show(exp(torque(m*1e-16,field*1e-6,angle))+" N·m",fmt(thermalRatio(m*1e-16,field*1e-6,298))+" kBT");
    });
    button(actions(host),t("Show aligned orientation","نمایش هم‌راستایی"),() => input.set([undefined,undefined,0]));
  }
  {
    const host = lab(7);
    const controls = group(host);
    const row = add(controls,"label",t("Field strength (µT)","شدت میدان (µT)"),"membrane-input");
    const strength = add(row,"input");
    Object.assign(strength,{type:"number",min:0,max:7e6,step:"any",value:50});
    const board = graphic(host,"Log-scale comparison of molecular and collective dipole energy",235);
    const names = [t("Single proton","پروتون منفرد"),t("One Bohr magneton","یک مگنتون بور"),
      t("45 nm magnetite crystal","بلور مگنتیت ۴۵ نانومتری"),t("Bacterial chain","زنجیرهٔ باکتری")];
    const show = results(host,names);
    const input = sliders(controls,[[temperature,298,260,340,1,"K"]],temp => {
      const field = Math.min(7e6, Math.max(0,+strength.value)) * 1e-6;
      const values = [PROTON_MOMENT,BOHR_MAGNETON,crystalMoment(45),4e-16].map(m => thermalRatio(m,field,temp));
      const x = value => 66 + 515 * (Math.max(-12,Math.min(7,Math.log10(value))) + 12) / 19;
      board.innerHTML = path("M 66 190 h 515","axis")+path("M "+x(1)+" 40 v 150","guide")+
        label(66,219,"10⁻¹²")+label(x(1),219,"mB = kBT")+label(581,219,"10⁷")+
        values.map((value,i) => path("M 66 "+(62+i*34)+" H "+x(value))+circle(x(value),62+i*34,6)+
          label(42,67+i*34,i+1)).join("");
      show(...values.map(x=>exp(x,2)));
    });
    strength.addEventListener("input",input.refresh);
    [[t("Earth: 50 µT","زمین: ۵۰ µT"),50],["MRI: 3 T",3e6],["MRI: 7 T",7e6]].forEach(([name,value]) =>
      button(actions(host),name,() => {strength.value=value;input.refresh();}));
  }
  {
    const host = lab(8);
    const options = group(host);
    const key = add(options,"label",t("Reverse field vector","معکوس کردن میدان"),"membrane-input membrane-toggle");
    const reverse = add(key,"input");
    reverse.type="checkbox";
    const board=graphic(host,"Oriented field vector and polarity symmetry");
    const show=showResults(host,[["Polarity-sensitive output","خروجی وابسته به قطبیت"],["Axis-sensitive output","خروجی وابسته به محور"]]);
    const input=sliders(options,[[t("Field inclination","میل میدان"),45,0,180,1,"°"]],angle=>{
      const a=radians(angle);
      const sign=reverse.checked?-1:1;
      const x=320+120*Math.cos(a)*sign,y=113-95*Math.sin(a)*sign;
      board.innerHTML=path("M 174 113 h 292","axis")+path("M 320 113 L "+x+" "+y)+circle(x,y,8)+
        label(320,202,(reverse.checked?t("Reversed field","میدان معکوس"):t("Original field","میدان اصلی"))+" · "+angle+"°");
      show(fmt(sign*Math.cos(a),3),fmt(Math.cos(a)**2,3));
    });
    reverse.addEventListener("change",input.refresh);
  }
  const radical = [
    ["Ground-state molecular system","A flavin-containing protein is in its initial molecular state."],
    ["Light absorption","The flavin absorbs light and enters an excited state."],
    ["Electron transfer","A nearby electron donor transfers an electron, leading to a spin-correlated radical pair."],
    ["Spin evolution","Interactions among spins and the external field can alter the singlet and triplet populations."],
    ["Competing chemical products","Spin-selective reactions can turn population changes into differences in product yields."],
    ["Proposed signal","A biochemical state might connect to sensory signaling. The downstream pathway remains under investigation."],
  ];
  const vestibular = [
    ["Endogenous ionic current","Normal ion transport creates electrical currents in the vestibular environment."],
    ["Static magnetic field","The field intersects the motion of ionic charge."],
    ["Lorentz force","A force on ionic current can be transferred to the surrounding endolymph."],
    ["Mechanical transduction","Fluid pressure can displace the cupula and alter hair-cell stimulation."],
    ["Sensory response","Altered afferent signals can contribute to perceived rotation or nystagmus."],
  ];
  for (const [id, stages] of [[9,radical],[12,vestibular]]) {
    sequence(lab(id),stages.map((_,i)=>String(i+1)),(panel,i)=>{
      add(panel,"strong",stages[i][0]);
      add(panel,"p",stages[i][1]);
      const board=graphic(panel,id===9?"Proposed spin-chemical sequence":"Proposed vestibular transduction sequence",137);
      const gap=550/stages.length;
      board.innerHTML=path("M 75 58 h 489","axis")+stages.map((_,j)=>circle(79+j*gap,58,j===i?18:11,j===i?"mag-highlight":"protein")+
        label(79+j*gap,65,j+1)).join("")+label(320,112,t("Stage","مرحله")+" "+(i+1)+" / "+stages.length);
    });
  }
  {
    const host=lab(10);
    const board=graphic(host,"Singlet and survival probability versus time",265);
    legend(host,["Singlet probability","Survival probability"]);
    const show=showResults(host,[["Singlet product","محصول تک‌تایی"],["Triplet product","محصول سه‌تایی"]]);
    sliders(group(host),[[t("Mixing frequency","فرکانس اختلاط"),.2,0,2,.01,"MHz"],
      [t("Mean lifetime","عمر میانگین"),1,.1,8,.1,"µs"]],(f,tau)=>{
      const end=5*tau;
      const time=Array.from({length:481},(_,i)=>end*i/480);
      plot(board,[time.map(x=>[x,Math.cos(Math.PI*f*x)**2]),time.map(x=>[x,Math.exp(-x/tau)])],
        {xmax:end,ymax:1,xLabel:"Time (µs)",yLabel:"Probability",xDecimals:1});
      const singlet=singletYield(f,tau);
      show(fmt(100*singlet,1)+"%",fmt(100*(1-singlet),1)+"%");
    });
  }
  {
    const host=lab(11);
    const board=graphic(host,"Motional charge separation across an idealized vessel",175);
    const show=showResults(host,[["Ideal transverse voltage","ولتاژ عرضی ایده‌آل"],["Motional electric field","میدان الکتریکی حرکتی"]]);
    sliders(group(host),[[fieldLabel,3,0,7,.1,"T"],[t("Fluid speed","تندی مایع"),.5,0,2,.01,"m/s"],
      [t("Transverse separation","فاصلهٔ عرضی"),20,1,50,1,"mm"],[angleLabel,90,0,180,1,"°"]],(b,v,d,a)=>{
      const [voltage,electric]=motionalVoltage(b,v,d,a);
      board.innerHTML=rect(81,43,478,73)+label(320,86,"Bulk flow · "+fmt(v)+" m/s")+
        label(320,30,voltage>1e-9?"−  −  −  −  −  −":"0")+label(320,146,voltage>1e-9?"+  +  +  +  +  +":"0");
      show(fmt(voltage)+" mV",fmt(electric,3)+" V/m");
    });
  }
  {
    const host=lab(13);
    const board=graphic(host,"Magnetic flux density over time",265);
    const show=showResults(host,[["Peak induced electric field","بیشینهٔ میدان الکتریکی القایی"],["Peak dB/dt","بیشینهٔ نرخ تغییر میدان"]]);
    const input=sliders(group(host),[[t("Peak flux density","بیشینهٔ چگالی شار"),1,0,10,.1,"mT"],
      [t("Frequency","فرکانس"),50,0,200,1,"Hz"],[t("Region radius","شعاع ناحیه"),5,0,15,.5,"cm"]],(b,f,r)=>{
      const [e,rate]=induction(b,f,r);
      const maximum=Math.max(1,b);
      const time=Array.from({length:481},(_,i)=>50*i/480);
      plot(board,[time.map(ms=>[ms,f===0?b:b*Math.sin(2*Math.PI*f*ms/1000)])],
        {xmax:50,ymin:-maximum,ymax:maximum,xLabel:"Time (ms)",yLabel:"B (mT)",yDecimals:1});
      show(fmt(e,4)+" V/m",fmt(rate,3)+" T/s");
    });
    button(actions(host),t("Remove time variation","حذف تغییر زمانی"),()=>input.set([undefined,0]));
  }
  {
    const host=lab(16);
    const board=graphic(host,"Illustrative active swimming and bacterial reorientation",210);
    const input=sliders(group(host),[[t("Time after field reversal","زمان پس از معکوس‌شدن میدان"),0,0,100,.5,"%"]],percent=>{
      const phase=percent/100;
      const theta=Math.PI*phase;
      const x=320+141*Math.sin(theta),y=105-66*Math.cos(theta);
      board.innerHTML=path("M 180 171 H 320 C 508 171 508 39 320 39 H 180","axis")+
        '<g transform="rotate('+(-180*phase)+' '+x+' '+y+')">'+rect(x-34,y-12,68,24)+
        [x-13,x,x+13].map(c=>circle(c,y,3)).join("")+'</g>'+label(320,202,t("Illustrative trajectory","مسیر شماتیک"));
    });
    let frame;
    const tools=actions(host);
    button(tools,t("Play example","اجرای نمونه"),()=>{
      cancelAnimationFrame(frame);
      const start=performance.now();
      function animate(now){
        const position=Math.min(100,(now-start)/38);
        input.set([position]);
        if(position<100)frame=requestAnimationFrame(animate);
      }
      frame=requestAnimationFrame(animate);
    });
    button(tools,t("Reset","بازنشانی"),()=>{cancelAnimationFrame(frame);input.set();});
  }
  {
    const host=lab(17);
    const board=graphic(host,"Equilibrium distribution of orientation angle",265);
    legend(host,["Selected ξ","ξ = 0"]);
    const reference=orientationDistribution(0).map(([angle,value])=>[angle*180/Math.PI,value]);
    const show=showResults(host,[["Mean alignment ⟨cos θ⟩","میانگین هم‌راستایی"],["Magnetic energy scale","مقیاس انرژی مغناطیسی"]]);
    const input=sliders(group(host),[[t("Magnetic-to-thermal energy ratio ξ","نسبت انرژی ξ"),4.86,0,14,.01]],ratio=>{
      const points=orientationDistribution(ratio).map(([angle,value])=>[angle*180/Math.PI,value]);
      const maximum=Math.max(.6,...points.map(point=>point[1]));
      plot(board,[points,reference],{xmax:180,ymax:maximum,xLabel:"Polar angle θ (°)",yLabel:"Orientation density (rad⁻¹)"});
      show(fmt(meanAlignment(ratio),3),fmt(ratio)+" kBT");
    });
    const tools=actions(host);
    [[t("Thermally random","گرمایی تصادفی"),0],[t("Bacterial example","نمونهٔ باکتری"),4.86],[t("Strong alignment","هم‌راستایی قوی"),12]]
      .forEach(([name,value])=>button(tools,name,()=>input.set([value])));
  }
  {
    const host=lab(18);
    const graph=root.querySelector("[data-mag-figure='12']");
    const board=graphic(graph,"Blood susceptibility increase versus oxygen saturation",265);
    const curves=[.30,.40,.45,.50].map(hct=>Array.from({length:101},(_,i)=>[i,bloodSusceptibility(hct,i/100)]));
    legend(graph,["Hct 30%","Hct 40%","Hct 45%","Hct 50%","Selected pair"]);
    const show=showResults(host,[["Susceptibility difference","تفاوت پذیرفتاری"],["Saturation inferred for measured Δχ","اشباع برآوردشده با Δχ"]]);
    sliders(group(host),[[hematocrit,40,1,70,1,"%"],[saturation,62.5,0,100,.5,"%"],
      [t("Illustrative measured Δχ","Δχ اندازه‌گیری‌شدهٔ نمونه"),.51,0,2.4,.01,"ppm"]],(hct,y,measurement)=>{
      const difference=bloodSusceptibility(hct/100,y/100);
      const inferred=100*(1-measurement/(3.4*hct/100));
      plot(board,curves,{xmax:100,ymax:2.4,xLabel:"Oxygen saturation (%)",yLabel:"Susceptibility increase (SI ppm)"});
      board.innerHTML += circle(77+526*y/100,195-151*difference/2.4,7,"mag-selected");
      show(fmt(difference,3)+" ppm",inferred<0?t("Outside model range","بیرون بازهٔ مدل"):fmt(inferred,1)+"%");
    });
  }

  mountStudy({root,data,t,lab,add,group,actions,note,button,select,results,sequence});
})();
