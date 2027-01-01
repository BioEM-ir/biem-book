"""Calculate illustrative blood susceptibility differences relative to fully oxygenated blood."""
import argparse
import csv


def susceptibility(hematocrit, saturation):
    if not 0 <= hematocrit <= 1 or not 0 <= saturation <= 1:
        raise ValueError("Hematocrit and saturation must be fractions between 0 and 1.")
    return 3.4 * hematocrit * (1 - saturation)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hematocrit", type=float, nargs="+", default=[0.30, 0.40, 0.45, 0.50])
    parser.add_argument("--output", default="blood_susceptibility.csv")
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    saturations = [index / 200 for index in range(201)]
    curves = [[susceptibility(hct, saturation) for saturation in saturations] for hct in args.hematocrit]
    labels = [f"Hematocrit {100 * hct:g}%" for hct in args.hematocrit]
    with open(args.output, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Saturation (%)", *(label + " (SI ppm)" for label in labels)])
        writer.writerows(zip((100 * saturation for saturation in saturations), *curves))
    if args.plot:
        import matplotlib.pyplot as plt
        for label, curve in zip(labels, curves):
            plt.plot([100 * saturation for saturation in saturations], curve, label=label)
        plt.xlabel("Hemoglobin oxygen saturation (%)")
        plt.ylabel("Susceptibility increase (SI ppm)")
        plt.legend()
        plt.show()


if __name__ == "__main__":
    main()
