const KB = 1.380649e-23;
const PROTON_MOMENT = 1.41060679736e-26;
const BOHR_MAGNETON = 9.2740100657e-24;
const MU0 = 4 * Math.PI * 1e-7;
const magnetization = (susceptibilityPpm, fieldT) => susceptibilityPpm * 1e-6 * fieldT / MU0;
const radians = degrees => degrees * Math.PI / 180;
const thermalRatio = (moment, fieldT, temperature) => moment * fieldT / (KB * temperature);

function protonMagnetism(fieldT, temperature, waterFraction) {
  const polarization = Math.tanh(thermalRatio(PROTON_MOMENT, fieldT, temperature));
  const population = 2 * 6.02214076e23 * waterFraction / 0.01801528;
  const difference = polarization * population;
  return [polarization, population, difference, PROTON_MOMENT * difference * 1000];
}

function bloodSusceptibility(hematocrit, saturation) {
  return 3.4 * hematocrit * (1 - saturation);
}

function crystalMoment(diameterNm) {
  return 4.8e5 * Math.PI / 6 * (diameterNm * 1e-9) ** 3;
}

function torque(moment, fieldT, angle) {
  return Math.abs(moment * fieldT * Math.sin(radians(angle)));
}

function singletYield(frequencyMHz, lifetimeMicroseconds) {
  return 0.5 * (1 + 1 / (1 + (2 * Math.PI * frequencyMHz * lifetimeMicroseconds) ** 2));
}

function motionalVoltage(fieldT, speed, separationMm, angle) {
  const electric = Math.abs(speed * fieldT * Math.sin(radians(angle)));
  return [electric * separationMm, electric];
}

function induction(amplitudeMt, frequencyHz, radiusCm) {
  const rate = 2 * Math.PI * frequencyHz * amplitudeMt * 1e-3;
  return [0.005 * radiusCm * rate, rate];
}

function orientationDistribution(ratio) {
  const increment = Math.PI / 240;
  const samples = Array.from({length: 241}, (_, i) => {
    const theta = i * increment;
    return [theta, Math.exp(ratio * (Math.cos(theta) - 1)) * Math.sin(theta)];
  });
  const integral = samples.slice(1).reduce((sum, point, i) => sum + increment * (point[1] + samples[i][1]) / 2, 0);
  return samples.map(([theta, weight]) => [theta, weight / integral]);
}

function meanAlignment(ratio) {
  return ratio < 1e-3 ? ratio / 3 - ratio ** 3 / 45 : 1 / Math.tanh(ratio) - 1 / ratio;
}

export {PROTON_MOMENT, BOHR_MAGNETON, magnetization, radians, thermalRatio, protonMagnetism,
  bloodSusceptibility, crystalMoment, torque, singletYield, motionalVoltage, induction, orientationDistribution, meanAlignment};
