import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)
# Units: micrometers and seconds
D = 10.0
dt = 0.001
T = 1.0
n_particles = 5000
n_steps = int(T / dt)
positions = np.zeros((n_particles, 3))
times = np.arange(n_steps + 1) * dt
msd = np.zeros(n_steps + 1)
trajectory = np.zeros((n_steps + 1, 3))
for i in range(1, n_steps + 1):
    displacement = np.sqrt(2 * D * dt) * rng.normal(
        size=(n_particles, 3)
    )
    positions += displacement
    msd[i] = np.mean(
        np.sum(positions**2, axis=1)
    )
    trajectory[i] = positions[0]
plt.figure(figsize=(7, 5))
plt.plot(times, msd, label="Brownian simulation")

# Edition continuation: the pasted export ends immediately above.
plt.plot(times, 6 * D * times, "--", label="Theory: 6Dt")
plt.xlabel("Time (s)")
plt.ylabel("Mean-square displacement (µm²)")
plt.legend()
plt.tight_layout()

fig = plt.figure(figsize=(6, 5))
ax = fig.add_subplot(projection="3d")
ax.plot(*trajectory.T, linewidth=1)
ax.set(xlabel="x (µm)", ylabel="y (µm)", zlabel="z (µm)")
plt.show()
