const GAS_CONSTANT = 8.314462618;
const FARADAY = 96485.33212;

function protonDrive(electricalMv, matrixPh, imsPh, temperature) {
  const chemicalMv = 1000 * Math.LN10 * GAS_CONSTANT * temperature / FARADAY * (matrixPh - imsPh);
  const inwardMv = electricalMv + chemicalMv;
  return {chemicalMv, inwardMv, energy: -FARADAY * inwardMv / 1e6};
}

function atpAccounting(glucose, matrixYield, ubiquinoneYield, shuttle) {
  const yields = [2, 2, 2 * (shuttle === "malate" ? matrixYield : ubiquinoneYield),
    8 * matrixYield, 2 * ubiquinoneYield].map(x => glucose * x);
  const total = yields.reduce((sum, value) => sum + value, 0);
  return [...yields, total, total / glucose];
}

function steadyGradient(pump, demand, leak) {
  const g = pump / (pump + demand + leak || 1);
  return [g, demand * g, leak * g];
}

function oxygenAccounting(initial, inhibited, peak, residual) {
  const basal = initial - residual;
  const linked = initial - inhibited;
  return [basal, linked, inhibited - residual, peak - residual, peak - initial,
    basal > 0 ? 100 * linked / basal : null];
}

function fluorescence(electricalMv, relativeVolume) {
  const ratio = Math.exp(FARADAY * electricalMv / (1000 * GAS_CONSTANT * 310));
  return [ratio, ratio * relativeVolume];
}

function gradientTrace(pump, demand, leak, highDemand, highLeak) {
  const phases = [[pump, demand, leak], [pump, highDemand, leak],
    [pump, demand, highLeak], [0, demand, leak]];
  let [g] = steadyGradient(pump, demand, leak);
  const rows = [];
  let elapsed = 0;
  for (const [p, a, l] of phases) {
    const [target] = steadyGradient(p, a, l);
    for (let step = 0; step <= 60; step++) {
      const t = step / 4;
      const gradient = target + (g - target) * Math.exp(-(p + a + l) * t);
      rows.push([elapsed + t, gradient, a * gradient, l * gradient]);
    }
    elapsed += 15;
    g = rows.at(-1)[1];
  }
  return rows;
}

export {protonDrive, atpAccounting, steadyGradient, oxygenAccounting, fluorescence, gradientTrace};
