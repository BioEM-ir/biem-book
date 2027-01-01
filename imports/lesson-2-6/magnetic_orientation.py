"""Calculate normalized three-dimensional orientation densities for fixed dipoles."""
import argparse
import csv
from math import cos, exp, pi, sin


BOLTZMANN = 1.380649e-23
MOMENTS = {
    "One Bohr magneton": 9.274e-24,
    "Ideal magnetic nanoparticle": 2.3e-17,
    "Magnetosome chain": 4.0e-16,
}


def distribution(moment, field, temperature, steps=1000):
    if temperature <= 0 or field < 0 or steps < 2:
        raise ValueError("Use a positive temperature, nonnegative field and at least two intervals.")
    ratio = moment * field / (BOLTZMANN * temperature)
    interval = pi / steps
    angles = [i * interval for i in range(steps + 1)]
    weights = [exp(ratio * (cos(angle) - 1)) * sin(angle) for angle in angles]
    integral = interval * (sum(weights[1:-1]) + (weights[0] + weights[-1]) / 2)
    if integral <= 0:
        raise ValueError("Increase the angular resolution for this field and moment.")
    density = [weight / integral for weight in weights]
    moments = [cos(angle) * value for angle, value in zip(angles, density)]
    alignment = interval * (sum(moments[1:-1]) + (moments[0] + moments[-1]) / 2)
    return angles, density, alignment


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--field-ut", type=float, default=50.0)
    parser.add_argument("--kelvin", type=float, default=298.0)
    parser.add_argument("--output", default="magnetic_orientation.csv")
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    angles = []
    curves = []
    for label, moment in MOMENTS.items():
        angles, density, mean = distribution(moment, args.field_ut * 1e-6, args.kelvin)
        curves.append(density)
        print(f"{label}: mean cos(theta) = {mean:.6f}")
    with open(args.output, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Angle (rad)", *MOMENTS])
        writer.writerows(zip(angles, *curves))
    if args.plot:
        import matplotlib.pyplot as plt
        for label, curve in zip(MOMENTS, curves):
            plt.plot(angles, curve, label=label)
        plt.xlabel("Angle (rad)")
        plt.ylabel("Orientation density (rad⁻¹)")
        plt.legend()
        plt.show()


if __name__ == "__main__":
    main()
