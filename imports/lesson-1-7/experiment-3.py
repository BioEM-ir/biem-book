import numpy as np
import matplotlib.pyplot as plt

from matplotlib.animation import FuncAnimation
from IPython.display import HTML

# Position measured in wavelengths
x = np.linspace(-2, 2, 31)
z = np.linspace(-2, 2, 31)

X, Z = np.meshgrid(x, z)

R = np.hypot(X, Z)
mask = R < 0.12

safe_R = np.where(mask, 1.0, R)

nx = X/safe_R
nz = Z/safe_R

u = 2*np.pi*safe_R

def electric_field(phase):

    # Retarded phase
    psi = phase-u

    # Static-like and induction contributions
    a = (
        np.cos(psi)/u**3
        - np.sin(psi)/u**2
    )

    # Radiation contribution
    b = -np.cos(psi)/u

    Ex = 3*nx*nz*a + nx*nz*b

    Ez = (
        (3*nz**2-1)*a
        + (nz**2-1)*b
    )

    Ex = np.where(mask, 0, Ex)
    Ez = np.where(mask, 0, Ez)

    magnitude = np.hypot(Ex, Ez)

    # Compressed arrow length for visualization
    length = 0.08*np.log10(1+100*magnitude)
    length = np.minimum(length, 0.12)

    denominator = np.maximum(magnitude, 1e-20)

    return (
        Ex/denominator*length,
        Ez/denominator*length
    )

fig, ax = plt.subplots(figsize=(7, 7))

Ex, Ez = electric_field(0)

arrows = ax.quiver(
    X, Z, Ex, Ez,
    angles="xy",
    scale_units="xy",
    scale=1
)

ax.set_xlim(-2.2, 2.2)
ax.set_ylim(-2.2, 2.2)
ax.set_aspect("equal")

ax.set_xlabel("x / wavelength")
ax.set_ylabel("z / wavelength")
ax.set_title("Time-dependent electric dipole field")

ax.plot([0, 0], [-0.08, 0.08], linewidth=4)

def update(frame):

    phase = 2*np.pi*frame/60

    Ex, Ez = electric_field(phase)
    arrows.set_UVC(Ex, Ez)

    return arrows,

ani = FuncAnimation(
    fig,
    update,
    frames=60,
    interval=60,
    blit=True
)

plt.close(fig)

HTML(ani.to_jshtml())