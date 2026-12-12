import numpy as np
import matplotlib.pyplot as plt

from scipy.optimize import brentq
from scipy.special import jv, kv

a = 4.1             # core radius, um
wavelength = 1.55   # vacuum wavelength, um

n1 = 1.45
NA = 0.12

n2 = np.sqrt(n1**2 - NA**2)

k0 = 2*np.pi/wavelength
V = k0*a*NA

def residual(u):

    w = np.sqrt(V**2-u**2)

    return (
        u*jv(1, u)/jv(0, u)
        - w*kv(1, w)/kv(0, w)
    )

upper = min(V, 2.4048255577)

u = brentq(
    residual,
    1e-9,
    upper-1e-9
)

w = np.sqrt(V**2-u**2)

neff = np.sqrt(
    n2**2 + NA**2*(w/V)**2
)

r = np.linspace(0, 30, 6001)

E = np.empty_like(r)

core = r <= a
cladding = ~core

E[core] = jv(0, u*r[core]/a)

E[cladding] = (
    jv(0, u)
    * kv(0, w*r[cladding]/a)
    / kv(0, w)
)

intensity = np.abs(E)**2

integrate = getattr(
    np, "trapezoid", None
)

if integrate is None:
    integrate = np.trapz

total = integrate(
    intensity*r, r
)

core_fraction = integrate(
    intensity[core]*r[core],
    r[core]
)/total

print("Cladding index:", n2)
print("V-number:", V)
print("Effective index:", neff)
print("Core intensity-integral fraction:", core_fraction)

plt.plot(r, intensity, label="LP01 intensity")

plt.axvline(
    a,
    linestyle="--",
    label="Core boundary"
)

plt.xlabel("Radial position (um)")
plt.ylabel("Normalized intensity")
plt.grid(alpha=0.25)
plt.legend()
plt.show()