"""Laboratory 18. Compare forward Euler to the analytical pulse response."""
import argparse
import math


def reference(time, capacitance, conductance, current, duration):
    tau = capacitance / conductance
    during = min(duration, max(0.0, time - 10.0))
    after = max(0.0, time - 10.0 - duration)
    return -70 - current / conductance * math.expm1(-during / tau) * math.exp(-after / tau)


def simulate(capacitance=20.0, conductance=2.0, current=40.0, duration=25.0, dt=0.01):
    """Use pF, nS, pA and ms so that voltage is returned in mV."""
    if capacitance <= 0 or conductance <= 0 or not 0 < dt < capacitance / conductance:
        raise ValueError("Use positive C and g and choose 0 < dt < C/g.")
    steps = math.ceil(100 / dt)
    times = [0.0]
    voltages = [-70.0]
    for index in range(steps):
        start = index * dt
        finish = min((index + 1) * dt, 100.0)
        overlap = max(0.0, min(finish, 10.0 + duration) - max(start, 10.0))
        voltage = voltages[-1]
        updated = voltage + (current * overlap - (finish - start) * conductance * (voltage + 70)) / capacitance
        times.append(finish)
        voltages.append(updated)
    exact = [reference(time, capacitance, conductance, current, duration) for time in times]
    return times, voltages, exact


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capacitance", type=float, default=20.0, help="pF")
    parser.add_argument("--conductance", type=float, default=2.0, help="nS")
    parser.add_argument("--current", type=float, default=40.0, help="pA")
    parser.add_argument("--duration", type=float, default=25.0, help="ms")
    parser.add_argument("--dt", type=float, default=0.01, help="ms")
    parser.add_argument("--plot", action="store_true", help="Display figure with Matplotlib")
    args = parser.parse_args()
    times, numeric, exact = simulate(args.capacitance, args.conductance, args.current, args.duration, args.dt)
    print(f"Time constant: {args.capacitance / args.conductance:.3f} ms")
    print(f"Voltage at pulse end: {reference(10 + args.duration, args.capacitance, args.conductance, args.current, args.duration):.3f} mV")
    print(f"Maximum absolute Euler error: {max(abs(a - b) for a, b in zip(numeric, exact, strict=True)):.6f} mV")
    if args.plot:
        import matplotlib.pyplot as plt

        plt.plot(times, exact, label="Analytical")
        plt.plot(times, numeric, "--", label="Forward Euler")
        plt.xlabel("Time (ms)")
        plt.ylabel("Membrane voltage (mV)")
        plt.axvspan(10, 10 + args.duration, color="0.8", alpha=.4, label="Current pulse")
        plt.legend()
        plt.show()


if __name__ == "__main__":
    main()
