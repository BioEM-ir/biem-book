// Input units follow the controls. Outward conventional ionic current is positive.
const R = 8.314462618;
const F = 96485.33212;
const E_CHARGE = 1.602176634e-19;
const AVOGADRO = 6.02214076e23;
const IONS = [
  {name: "K⁺", z: 1, inside: 140, outside: 5, fixed: -89},
  {name: "Na⁺", z: 1, inside: 12, outside: 145, fixed: 67},
  {name: "Cl⁻", z: -1, inside: 10, outside: 110, fixed: -64},
  {name: "Ca²⁺", z: 2, inside: 0.0001, outside: 1.2, fixed: 126}
];

function nernst(inside, outside, z, temperature = 310) {
  return 1000 * R * temperature / (z * F) * Math.log(outside / inside);
}

function inwardEnergy(inside, outside, voltage, z) {
  const chemical = R * 310 * Math.log(inside / outside) / 1000;
  const electrical = z * F * voltage / 1e6;
  return {chemical, electrical, total: chemical + electrical};
}

function ghk(pK, pNa, pCl, kOut) {
  const top = pK * kOut + pNa * IONS[1].outside + pCl * IONS[2].inside;
  const bottom = pK * IONS[0].inside + pNa * IONS[1].inside + pCl * IONS[2].outside;
  return top > 0 && bottom > 0 ? 1000 * R * 310 / F * Math.log(top / bottom) : null;
}

function sphereCharge(radius, specific, voltage) {
  const area = 4 * Math.PI * radius ** 2 * 1e-12;
  const capacitance = specific * 0.01 * area * 1e12;
  const charge = capacitance * Math.abs(voltage) / 1000;
  const carriers = charge * 1e-12 / E_CHARGE;
  const potassium = 140 * 4 * Math.PI / 3 * (radius * 1e-6) ** 3 * AVOGADRO;
  return {capacitance, charge, carriers, percent: 100 * carriers / potassium};
}

function steadyCircuit(conductances, pump) {
  const equilibrium = IONS.slice(0, 3).map(ion => nernst(ion.inside, ion.outside, ion.z));
  const sum = conductances.reduce((a, b) => a + b, 0);
  if (!sum) return null;
  const voltage = (conductances.reduce((weighted, g, i) => weighted + g * equilibrium[i], 0) - pump) / sum;
  const branches = conductances.map((g, i) => g * (voltage - equilibrium[i]));
  return {voltage, branches, total: branches.reduce((a, b) => a + b, pump)};
}

function passiveAt(t, capacitance, conductance, current, duration, onset = 10) {
  const tau = capacitance / conductance;
  const during = Math.min(duration, Math.max(0, t - onset));
  const after = Math.max(0, t - onset - duration);
  return -70 + current / conductance * -Math.expm1(-during / tau) * Math.exp(-after / tau);
}

function openProbability(voltage, half, slope) {
  return 1 / (1 + Math.exp(-(voltage - half) / slope));
}

function coupling(v1, gj, g2) {
  const v2 = (gj * v1 - 70 * g2) / (gj + g2);
  return {v2, current: gj * (v1 - v2)};
}

function markovTrace(probability, correlation, seed, length = 400) {
  let state = seed >>> 0;
  const random = () => {
    state = (Math.imul(state, 1664525) + 1013904223) >>> 0;
    return state / 4294967296;
  };
  const relaxation = -Math.expm1(-1 / correlation);
  let open = random() < probability;
  const samples = [];
  for (let i = 0; i < length; i++) {
    samples.push(Number(open));
    if (random() < relaxation * (open ? 1 - probability : probability)) open = !open;
  }
  return samples;
}

function integratePassive(capacitance, conductance, current, duration, dt) {
  const end = 100;
  const steps = Math.round(end / dt);
  const values = [[0, -70]];
  const stride = Math.max(1, Math.ceil(steps / 500));
  let voltage = -70;
  let peakError = 0;
  for (let i = 0; i < steps; i++) {
    const t = i * dt;
    // Integrate over the fraction of this time step for which the pulse is on.
    const overlap = Math.max(0, Math.min(t + dt, 10 + duration) - Math.max(t, 10));
    voltage += (current * overlap - dt * conductance * (voltage + 70)) / capacitance;
    const time = (i + 1) * dt;
    peakError = Math.max(peakError, Math.abs(voltage - passiveAt(time, capacitance, conductance, current, duration)));
    if ((i + 1) % stride === 0 || i + 1 === steps) values.push([time, voltage]);
  }
  return {points: values, peakError};
}

export {F, E_CHARGE, IONS, nernst, inwardEnergy, ghk, sphereCharge, steadyCircuit, passiveAt,
  openProbability, coupling, markovTrace, integratePassive};
