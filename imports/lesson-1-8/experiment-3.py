import numpy as np
import matplotlib.pyplot as plt

Z0 = 50.0
R = 50.0
Q = 20.0

f = np.linspace(0.7e9, 1.3e9, 4001)

resonances = [1.0e9, 0.9e9, 0.8e9]

for f0 in resonances:

    x = f / f0

    ZA = R * (
        1 + 1j * Q * (x - 1/x)
    )

    Gamma = (ZA-Z0)/(ZA+Z0)

    S11_dB = 20*np.log10(
        np.maximum(np.abs(Gamma), 1e-5)
    )

    plt.plot(
        f/1e9,
        S11_dB,
        label=f"f0 = {f0/1e9:.2f} GHz"
    )

plt.axhline(
    -10,
    linestyle="--",
    label="-10 dB threshold"
)

plt.xlabel("Frequency (GHz)")
plt.ylabel("S11 (dB)")
plt.ylim(-50, 0)
plt.legend()
plt.grid(True)
plt.show()