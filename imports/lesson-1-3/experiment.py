import numpy as np
import matplotlib.pyplot as plt

f = np.logspace(0, 10, 2000)
w = 2*np.pi*f

# Illustrative parameters, not measured tissue data
tau_m = 1e-3
tau_d = 1e-6
eps_inf, delta_eps = 5, 75

H = 1/(1 + 1j*w*tau_m)
eps = eps_inf + delta_eps/(1 + 1j*w*tau_d)

fig, ax = plt.subplots(2, 1, figsize=(8, 7), sharex=True)
ax[0].semilogx(f, abs(H))
ax[0].set_ylabel('Membrane response magnitude')
ax[0].axvline(1/(2*np.pi*tau_m), ls='--')
ax[1].semilogx(f, eps.real, label="Real permittivity")
ax[1].semilogx(f, -eps.imag, label="Loss factor")
ax[1].axvline(1/(2*np.pi*tau_d), ls='--')
ax[1].set_xlabel('Frequency (Hz)')
ax[1].set_ylabel('Relative permittivity')
ax[1].legend()
for a in ax:
    a.grid(True, which='both', alpha=.2)
plt.tight_layout()
plt.show()
