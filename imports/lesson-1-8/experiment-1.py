import numpy as np
import matplotlib.pyplot as plt

theta = np.linspace(0, np.pi, 6001)

def wire_pattern(theta, L_lambda):
    """
    Angular field factor for a thin wire
    with prescribed sinusoidal current.
    """
    s = np.sin(theta)

    numerator = (
        np.cos(np.pi * L_lambda * np.cos(theta))
        - np.cos(np.pi * L_lambda)
    )

    return np.divide(
        numerator,
        s,
        out=np.zeros_like(theta),
        where=np.abs(s) > 1e-10
    )

lengths = [0.1, 0.5, 1.25, 1.5, 2.5]

fig, ax = plt.subplots(
    figsize=(7, 7),
    subplot_kw={"projection": "polar"}
)

for L_lambda in lengths:

    F = wire_pattern(theta, L_lambda)
    power = np.abs(F)**2

    D_max = (
        2 * np.max(power)
        / np.trapezoid(
            power * np.sin(theta), theta
        )
    )

    print(
        f"L/lambda = {L_lambda:.2f}, "
        f"D = {D_max:.4f}, "
        f"D_dBi = {10*np.log10(D_max):.3f}"
    )

    # Extend the polar plot to a full circle.
    theta_full = np.concatenate([
        theta,
        theta[1:] + np.pi
    ])

    F_full = wire_pattern(
        theta_full, L_lambda
    )

    normalized = (
        np.abs(F_full)**2
        / np.max(power)
    )

    ax.plot(
        theta_full,
        normalized,
        label=f"L/lambda = {L_lambda}"
    )

ax.set_theta_zero_location("N")
ax.set_title("Thin-wire antenna power patterns")
ax.legend(loc="upper left", bbox_to_anchor=(1, 1))

plt.show()