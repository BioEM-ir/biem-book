"""Generate original teaching plots for Lessons 1.3 and 1.4."""
from io import BytesIO
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
BLUE, ORANGE, GREEN = "#1f59af", "#b65a19", "#207158"
plt.rcParams.update({
    "figure.facecolor": "#f5f8fc", "axes.facecolor": "#f5f8fc",
    "axes.edgecolor": "#456383", "axes.labelcolor": "#163454",
    "xtick.color": "#163454", "ytick.color": "#163454",
    "grid.color": "#c7d7e7", "font.size": 11,
})


def save(figure, lesson, name):
    buffer = BytesIO()
    figure.savefig(buffer, format="png", dpi=125)
    plt.close(figure)
    directory = ROOT / "preview" / f"lesson-1-{lesson}" / "media"
    directory.mkdir(parents=True, exist_ok=True)
    with Image.open(buffer) as image:
        image.convert("RGB").save(directory / name, quality=91, method=6)


def make_figures():
    figure, axes = plt.subplots(1, 2, figsize=(8, 3.328), layout="constrained", sharey=True)
    for axis, width, extent, label, color in zip(
        axes, (1, 2 * np.log(2) / np.pi), (1.55, .7), (r"$t$ (ps)", r"$\nu-\nu_0$ (THz)"),
        (BLUE, ORANGE), strict=True,
    ):
        x = np.linspace(-extent, extent, 501)
        y = np.exp(-4 * np.log(2) * (x / width)**2)
        axis.plot(x, y, color=color, lw=2.3)
        axis.fill_between(x, y, color=color, alpha=.12)
        axis.annotate("", (width / 2, .5), (-width / 2, .5),
                      arrowprops={"arrowstyle": "<->", "color": "#163454"})
        axis.text(0, .54, f"{width:.3g}", ha="center", color="#163454")
        axis.grid(axis="y", alpha=.55)
        axis.set(xlabel=label, ylim=(0, 1.08), xlim=(-extent, extent))
    axes[0].set_ylabel(r"$I/I_{\mathrm{max}}$")
    save(figure, 3, "gaussian-bandwidth.webp")

    ratio = np.logspace(-2, 2, 600)
    reflectance = ((ratio - 1) / (ratio + 1))**2
    figure, axis = plt.subplots(figsize=(8, 3.328), layout="constrained")
    axis.semilogx(ratio, reflectance * 100, color=BLUE, lw=2.4)
    axis.fill_between(ratio, reflectance * 100, color=BLUE, alpha=.13)
    axis.scatter(1, 0, color=ORANGE, zorder=5, clip_on=False)
    axis.axvline(1, color=ORANGE, lw=1, linestyle="--")
    axis.set(xlabel=r"$Z_2/Z_1$", ylabel=r"$R$ (%)", ylim=(0, 102))
    axis.grid(alpha=.55)
    save(figure, 4, "acoustic-reflectance.webp")

    depth = np.linspace(0, 10, 201)
    figure, axis = plt.subplots(figsize=(8, 3.328), layout="constrained")
    for frequency, color, style in [(2, BLUE, "-"), (5, ORANGE, "--"), (10, GREEN, "-.")]:
        fraction = 10 ** (-2 * 0.5 * frequency * depth / 10)
        axis.semilogy(depth, fraction, linestyle=style, color=color, lw=2.2, label=f"{frequency} MHz")
    axis.legend(loc="lower left", frameon=False, ncol=3, fontsize=9)
    axis.set(xlabel=r"$d$ (cm)", ylabel=r"$I_{\mathrm{echo}}/I_0$", xlim=(0, 10), ylim=(1e-10, 1.1))
    axis.grid(alpha=.55)
    save(figure, 4, "acoustic-attenuation.webp")


if __name__ == "__main__":
    make_figures()
