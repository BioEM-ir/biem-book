"""Educational mitochondrial gradient balance with four 15-second phases.

Run with Python 3 to write a CSV, or use --plot with matplotlib installed.
Values are illustrative. Rates are expressed in inverse seconds.
"""
import argparse
import csv


def simulate(pump=0.8, atp=0.6, leak=0.15, high_atp=1.2, high_leak=1.0, dt=0.01):
    phases = [(pump, atp, leak), (pump, high_atp, leak), (pump, atp, high_leak), (0, atp, leak)]
    if not 0 < dt <= 1 or any(rate < 0 for phase in phases for rate in phase):
        raise ValueError("Use nonnegative rate constants and 0 < dt <= 1 second.")
    steps = round(15 / dt)
    dt = 15 / steps
    if dt * max(map(sum, phases)) > 1:
        raise ValueError("Use a smaller time step for these rate constants.")
    rate_sum = sum(phases[0])
    g = pump / rate_sum if rate_sum else 0
    for phase, (p, a, l) in enumerate(phases):
        for step in range(steps):
            yield phase * 15 + step * dt, g, a * g, l * g
            g += dt * (p * (1 - g) - a * g - l * g)
    yield 60, g, atp * g, leak * g


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pump", type=float, default=0.8)
    parser.add_argument("--atp", type=float, default=0.6)
    parser.add_argument("--leak", type=float, default=0.15)
    parser.add_argument("--high-atp", type=float, default=1.2)
    parser.add_argument("--high-leak", type=float, default=1.0)
    parser.add_argument("--output", default="gradient_balance.csv")
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    rows = list(simulate(args.pump, args.atp, args.leak, args.high_atp, args.high_leak))
    labels = ["Time (s)", "Normalized gradient", "ATP-related flux", "Leak-related flux"]
    with open(args.output, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(labels)
        writer.writerows(rows)
    if args.plot:
        import matplotlib.pyplot as plt
        time, *series = zip(*rows)
        for label, values in zip(labels[1:], series):
            plt.plot(time, values, label=label)
        plt.xlabel(labels[0])
        plt.ylabel("Gradient or flux (normalized units)")
        plt.legend()
        plt.show()


if __name__ == "__main__":
    main()
