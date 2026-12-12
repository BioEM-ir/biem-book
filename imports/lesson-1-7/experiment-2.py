import numpy as np
import matplotlib.pyplot as plt

theta = np.linspace(0, np.pi, 120)
phi = np.linspace(0, 2*np.pi, 240)

TH, PH = np.meshgrid(theta, phi)

# Radial coordinate represents normalized power
R = np.sin(TH)**2

X = R*np.sin(TH)*np.cos(PH)
Y = R*np.sin(TH)*np.sin(PH)
Z = R*np.cos(TH)

fig = plt.figure(figsize=(8, 7))
ax = fig.add_subplot(111, projection="3d")

ax.plot_surface(
    X, Y, Z,
    cmap="viridis",
    linewidth=0,
    alpha=0.85
)

# Dipole axis
ax.plot(
    [0, 0], [0, 0], [-1, 1],
    color="black",
    linestyle="--"
)

ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("z")

ax.set_box_aspect([1, 1, 1])
ax.set_xlim(-1, 1)
ax.set_ylim(-1, 1)
ax.set_zlim(-1, 1)

ax.set_title("3D electric dipole radiation pattern")
plt.show()