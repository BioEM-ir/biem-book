import numpy as np
import matplotlib.pyplot as plt

eps0 = 8.8541878128e-12
# Frequency
f = np.logspace(2, 8, 1200)
omega = 2 * np.pi * f
# Cell geometry
a = 10e-6
d = 5e-9
b = a - d
nu = (b / a)**3
# Representative illustrative parameters
sigma_i = 0.5
sigma_e = 1.5
sigma_s = 1e-7
er_i = 60.0
er_e = 80.0
er_s = 5.65

def complex_permittivity(er, sigma):
    return eps0 * er - 1j * sigma / omega

ei = complex_permittivity(er_i, sigma_i)
ee = complex_permittivity(er_e, sigma_e)
es = complex_permittivity(er_s, sigma_s)
# Coated-sphere equivalent permittivity
ec = es * (
    ei + 2 * es + 2 * nu * (ei - es)
    # Edition continuation: the pasted export ends immediately above.
) / (
    ei + 2 * es - nu * (ei - es)
)
k = (ec - ee) / (ec + 2 * ee)

plt.semilogx(f, k.real, label="Re K")
plt.semilogx(f, k.imag, "--", label="Im K")
plt.axhline(0, color="0.5", linewidth=1)
plt.xlabel("Frequency (Hz)")
plt.ylabel("Clausius–Mossotti factor")
plt.legend()
plt.tight_layout()
plt.show()
