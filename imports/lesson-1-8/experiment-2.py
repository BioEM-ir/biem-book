import numpy as np

eta0 = 376.730313668

theta = np.linspace(
    1e-7, np.pi - 1e-7, 100000
)

F = (
    np.cos(np.pi/2 * np.cos(theta))
    / np.sin(theta)
)

integral = np.trapezoid(
    F**2 * np.sin(theta),
    theta
)

R_rad = eta0 / (2*np.pi) * integral

D_max = (
    2 * np.max(F**2) / integral
)

print(f"Radiation resistance: {R_rad:.4f} ohm")
print(f"Maximum directivity: {D_max:.4f}")
print(
    f"Directivity: {10*np.log10(D_max):.4f} dBi"
)