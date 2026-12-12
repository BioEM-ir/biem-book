import numpy as np
import matplotlib.pyplot as plt

# Fundamental constants
c = 299792458.0
eps0 = 8.8541878128e-12

# Ideal electric dipole parameters
f = 100e6
p0 = 1e-12
omega = 2*np.pi*f

theta = np.linspace(0, np.pi, 4001)

# Average radiation intensity in W/sr
U = (
    omega**4 * p0**2 * np.sin(theta)**2
    / (32*np.pi**2*eps0*c**3)
)

# Numerically integrate over the sphere
P_numeric = (
    2*np.pi
    * np.trapezoid(U*np.sin(theta), theta)
)

# Analytical total radiated power
P_analytic = (
    p0**2 * omega**4
    / (12*np.pi*eps0*c**3)
)

print("Numerical power:", P_numeric, "W")
print("Analytical power:", P_analytic, "W")

error = abs(P_numeric-P_analytic)/P_analytic
print("Relative error:", error)

# Normalized radiation pattern
angle = np.linspace(0, 2*np.pi, 721)

fig, ax = plt.subplots(
    subplot_kw={"projection": "polar"},
    figsize=(6, 6)
)

ax.plot(angle, np.sin(angle)**2)
ax.set_theta_zero_location("N")
ax.set_title("Electric dipole power pattern")

plt.show()