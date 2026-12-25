import test from "node:test";
import assert from "node:assert/strict";
import { chain, dipole } from "../imports/lesson-2-5/models.mjs";

test("Steady voltages obey current balance across the seven cardiac cells", () => {
  for (const weak of [true, false]) {
    const v = chain(5, 2, weak);
    assert.equal(v[0], -20);
    const conductance = i => weak && i === 2 ? 0.25 : 5;
    for (let i = 1; i < v.length; i++) {
      const current = 2 * (v[i] + 85) + conductance(i-1) * (v[i] - v[i-1])
        + (i < 6 ? conductance(i) * (v[i] - v[i+1]) : 0);
      assert.ok(Math.abs(current) < 1e-10);
    }
  }
  assert.equal(chain(5, 2, false)[6].toFixed(2), "-82.61");
  assert.ok(chain(5, 2, true)[6] < chain(5, 2, false)[6]);
});

test("Potential in microvolts uses mm, nA·m and S/m", () => {
  const phi = (x, y) => dipole(x, y, 20, 0.3);
  assert.equal(phi(15, 15 * Math.sqrt(3)).toFixed(2), "5.10");
  assert.equal(phi(20, 0), 0);
  assert.equal(phi(0, 40), phi(0, 20) / 4);
  assert.equal((phi(-10, 50) + phi(10, 50)).toFixed(3), "4.002");
  assert.equal(phi(-10, 50) - phi(10, 50), 0);
  assert.notEqual(phi(10, 50) - phi(30, 50), 0);
});
