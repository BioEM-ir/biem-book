import test from "node:test";
import assert from "node:assert/strict";
import { fieldAt, waveMetrics } from "./wave-model.mjs";

const closeTo = (actual, expected) => assert.ok(Math.abs(actual - expected) < 1e-10);
const start = { frequency: 2, amplitude: 1.5, phase: 0 };

test("metrics use phase velocity, frequency, and the correct units", () => {
  const metrics = waveMetrics(2);
  closeTo(metrics.wavelength, 0.5);
  closeTo(metrics.period, 0.5);
  closeTo(metrics.angularFrequency, 4 * Math.PI);
  closeTo(waveMetrics(2, 4).wavelength, 2);
});

test("field repeats over one wavelength and one period", () => {
  closeTo(fieldAt(0, 0, start), 1.5);
  closeTo(fieldAt(0.125, 0, start), 0);
  closeTo(fieldAt(0.25, 0, start), -1.5);
  closeTo(fieldAt(0.5, 0, start), 1.5);
  closeTo(fieldAt(0, 0.5, start), 1.5);
  closeTo(fieldAt(0.125, 0.125, start), 1.5);
});

test("phase is specified in degrees", () => {
  closeTo(fieldAt(0, 0, { ...start, phase: 180 }), -1.5);
  closeTo(fieldAt(0, 0, { ...start, phase: 360 }), 1.5);
});

test("invalid frequency and velocity fail explicitly", () => {
  for (const frequency of [0, -1, Infinity, NaN]) assert.throws(() => waveMetrics(frequency), RangeError);
  assert.throws(() => waveMetrics(1, 0), RangeError);
});
