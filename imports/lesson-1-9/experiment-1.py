import numpy as np
import matplotlib.pyplot as plt

from scipy.optimize import brentq

# All lengths in micrometres
n1 = 1.50
n2 = 1.44

d = 4.0
a = d / 2

wavelength = 1.55
k0 = 2*np.pi / wavelength

V = k0*a*np.sqrt(n1**2 - n2**2)

def solve_te_mode(m, V):

    lower = m*np.pi/2
    upper = min(V, (m+1)*np.pi/2)

    if V <= lower:
        return None

    def residual(u):
        return (
            u*np.tan(u-lower)
            - np.sqrt(max(0, V**2-u**2))
        )

    eps = 1e-11

    u = brentq(
        residual,
        lower + eps,
        upper - eps
    )

    w = np.sqrt(V**2-u**2)

    neff = np.sqrt(
        n2**2
        + (n1**2-n2**2)*(w/V)**2
    )

    return u, w, neff

x = np.linspace(-12, 12, 4001)

plt.figure(figsize=(9, 5))

plt.axvspan(
    -a, a,
    alpha=0.12,
    label="Core"
)

number_of_modes = int(np.ceil(2*V/np.pi))

print("V-number:", V)
print("Bound TE modes:", number_of_modes)

for m in range(number_of_modes):

    u, w, neff = solve_te_mode(m, V)

    y = x/a
    abs_y = np.abs(y)

    if m % 2 == 0:

        E = np.where(
            abs_y <= 1,
            np.cos(u*y),
            np.cos(u)
            * np.exp(-w*(abs_y-1))
        )

    else:

        E = np.where(
            abs_y <= 1,
            np.sin(u*y),
            np.sign(y)*np.sin(u)
            * np.exp(-w*(abs_y-1))
        )

    E = E / np.max(np.abs(E))

    print(
        f"TE{m}: "
        f"neff = {neff:.6f}, "
        f"decay depth = {a/w:.4f} um"
    )

    plt.plot(
        x, E,
        label=f"TE{m}, neff={neff:.4f}"
    )

plt.xlabel("Transverse position (um)")
plt.ylabel("Normalized signed electric field")
plt.title("Symmetric slab TE eigenmodes")
plt.grid(alpha=0.25)
plt.legend()
plt.show()