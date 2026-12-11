export const PHASE_VELOCITY = 1;

export function waveMetrics(frequency, velocity = PHASE_VELOCITY) {
  if (!Number.isFinite(frequency) || frequency <= 0 ||
      !Number.isFinite(velocity) || velocity <= 0) {
    throw new RangeError("Frequency and phase velocity must be finite and positive.");
  }
  return {
    wavelength: velocity / frequency,
    period: 1 / frequency,
    angularFrequency: 2 * Math.PI * frequency,
  };
}

export function fieldAt(position, time, {
  frequency, amplitude, phase, velocity = PHASE_VELOCITY,
}) {
  const { wavelength, angularFrequency } = waveMetrics(frequency, velocity);
  return amplitude * Math.cos(2 * Math.PI * position / wavelength -
    angularFrequency * time + phase * Math.PI / 180);
}
