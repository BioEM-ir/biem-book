import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from IPython.display import HTML

# Physical and numerical parameters
L = 10.0
v = 1.0
Nx = 401
x = np.linspace(0, L, Nx)
dx = x[1] - x[0]
C = 0.9
dt = C * dx / v
Nt = 600

# Initial displacement and velocity
u = np.exp(-((x - L / 2) / 0.5)**2)
u[[0, -1]] = 0

# Construct the previous time step using
# zero initial velocity
u_old = u.copy()
u_old[1:-1] += 0.5 * C**2 * (
    u[2:] - 2*u[1:-1] + u[:-2]
)
history = [u.copy()]

# Finite-difference time stepping
for n in range(Nt):
    u_new = np.zeros_like(u)
    # Reconstructed continuation of the pasted code.
    u_new[1:-1] = (
        2*u[1:-1] - u_old[1:-1]
        + C**2 * (u[2:] - 2*u[1:-1] + u[:-2])
    )
    u_old, u = u, u_new
    history.append(u.copy())

fig, ax = plt.subplots(figsize=(8, 3.2))
line, = ax.plot(x, history[0], color="#1764a8", lw=2)
ax.set(xlim=(0, L), ylim=(-1.1, 1.1),
       xlabel="Position (m)", ylabel="Displacement")
ax.grid(alpha=0.25)
title = ax.set_title("")


def update(frame):
    line.set_ydata(history[frame])
    title.set_text(f"Fixed-end string · t = {frame * dt:.2f} s")
    return line, title


animation = FuncAnimation(
    fig, update, frames=range(0, Nt + 1, 4), interval=45, blit=True
)
animation_html = animation.to_jshtml()
plt.close(fig)

# Release native plotting resources once the notebook animation is embedded.
del animation, fig, ax, line, title
from gc import collect
collect()

HTML(animation_html)
