import numpy as np
import matplotlib.pyplot as plt

eps0 = 8.8541878128e-12
f = np.logspace(1, 11, 1200)
w = 2*np.pi*f

eps_inf = 4.0
sigma_dc = 0.2
terms = [(5000, 1e-2), (200, 1e-6), (50, 8e-12)]

eps = np.full(f.shape, eps_inf, dtype=complex)
for delta_eps, tau in terms:
    eps += delta_eps/(1 + 1j*w*tau)

sigma_eff = sigma_dc + w*eps0*(-eps.imag)
eps_eff = eps - 1j*sigma_dc/(w*eps0)

fig, ax = plt.subplots(2, 1, figsize=(8, 7), sharex=True)
ax[0].loglog(f, eps.real, label="Real permittivity")
ax[0].loglog(f, -eps_eff.imag, label="Total loss factor")
ax[0].set_ylabel("Relative permittivity")
ax[0].legend()
ax[1].loglog(f, sigma_eff)
ax[1].set_xlabel("Frequency (Hz)")
ax[1].set_ylabel("Effective conductivity (S/m)")
for a in ax:
    a.grid(True, which="both", alpha=.2)
plt.tight_layout()
plt.show()
