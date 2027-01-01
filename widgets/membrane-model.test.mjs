import {test} from "node:test";
import assert from "node:assert/strict";
import {nernst, inwardEnergy, ghk, sphereCharge, steadyCircuit, passiveAt,
  openProbability, coupling, markovTrace, integratePassive} from "../imports/lesson-2-4/models.mjs";

const near = (a, b, eps = .01) => assert.ok(Math.abs(a - b) < eps, a + " ≉ " + b);

test("Nernst and electrochemical driving energy share the sign convention", () => {
  const ek = nernst(140, 5, 1);
  near(ek, -89.02);
  near(inwardEnergy(140, 5, ek, 1).total, 0);
  assert.ok(inwardEnergy(140, 5, -70, 1).total > 0);
  assert.ok(nernst(10, 110, -1) < 0);
});

test("GHK reference voltage and its one-ion limits", () => {
  near(ghk(1, .04, .45, 5), -67.29);
  near(ghk(1, 0, 0, 5), nernst(140, 5, 1));
  near(ghk(0, 1, 0, 5), nernst(12, 145, 1));
  near(ghk(0, 0, 1, 5), nernst(10, 110, -1));
  assert.equal(ghk(0, 0, 0, 5), null);
});

test("Spherical capacitance and charge scale with area", () => {
  const small = sphereCharge(5, 1, -70), large = sphereCharge(20, 1, -70);
  near(sphereCharge(10, 1, -70).capacitance, 12.566);
  near(large.charge / small.charge, 16);
  near(small.percent / large.percent, 4);
});

test("Circuit balances current and the Euler solution converges", () => {
  const circuit = steadyCircuit([5, .6, 1.5], 5);
  near(circuit.total, 0, 1e-8);
  assert.ok(circuit.branches.some(current => Math.abs(current) > 1));
  near(passiveAt(35, 20, 2, 40, 25), -51.642);
  near(passiveAt(0, 20, 2, 40, 25), -70);
  assert.ok(integratePassive(20, 2, 40, 25, .01).peakError <
    integratePassive(20, 2, 40, 25, .5).peakError);
});

test("Channel activation, cell coupling and seeded channel traces", () => {
  near(openProbability(-30, -30, 8), .5);
  assert.deepEqual(coupling(-20, 2, 3), {v2: -50, current: 60});
  assert.deepEqual(coupling(-20, 0, 3), {v2: -70, current: 0});
  assert.deepEqual(markovTrace(.35, 7, 12), markovTrace(.35, 7, 12));
  assert.notDeepEqual(markovTrace(.35, 7, 12), markovTrace(.35, 7, 13));
  near(markovTrace(.35, 7, 12, 50000).reduce((a,b) => a+b, 0) / 50000, .35, .03);
});
