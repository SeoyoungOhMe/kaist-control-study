
import numpy as np
import matplotlib.pyplot as plt


def calculate_metrics(t, x, target=10.0):

    # Maximum overshoot (%)
    overshoot = max(0.0, (np.max(x) - target)
                    / abs(target) * 100)

    # Final absolute error
    final_error = abs(target - x[-1])

    # 2% settling time
    tolerance = 0.02 * abs(target)

    outside = np.where(
        np.abs(x - target) > tolerance
    )[0]

    if len(outside) == 0:
        settling_time = 0.0
    elif outside[-1] == len(x) - 1:
        settling_time = None
    else:
        settling_time = t[outside[-1] + 1]

    return {
        "overshoot_percent": overshoot,
        "settling_time": settling_time,
        "final_error": final_error
    }

def simulate_pid(kp, ki, kd, disturbance=0.0):
    # Simulation parameters
    dt = 0.01
    T = 30.0
    t = np.arange(0, T + dt, dt)

    # Plant parameters
    m = 1.0
    c = 0.5
    target = 10.0

    # State variables
    x = np.zeros(len(t))
    v = np.zeros(len(t))
    u = np.zeros(len(t))

    integral = 0.0
    prev_error = target - x[0]

    for i in range(len(t) - 1):

        # 1. Calculate error
        error = target - x[i]

        # 2. Calculate PID terms
        integral += error * dt
        derivative = (error - prev_error) / dt

        P = kp * error
        I = ki * integral
        D = kd * derivative

        # 3. Control input
        u[i] = P + I + D

        # 4. External disturbance after 10 seconds
        d = disturbance if t[i] >= 10 else 0.0

        # 5. Plant dynamics
        a = (u[i] - c * v[i] + d) / m

        # 6. Euler integration
        x[i + 1] = x[i] + v[i] * dt
        v[i + 1] = v[i] + a * dt

        prev_error = error

    u[-1] = u[-2]

    return t, x, v, u


if __name__ == "__main__":

    cases = [
        ("P", 2.0, 0.0, 0.0),
        ("PI", 2.0, 0.5, 0.0),
        ("PD", 2.0, 0.0, 2.0),
        ("PID", 2.0, 0.5, 2.0)
    ]

    for name, kp, ki, kd in cases:
        t, x, v, u = simulate_pid(kp, ki, kd)
        plt.plot(t, x, label=name)

    t, x, v, u = simulate_pid(2.0, 0.5, 2.0)

    metrics = calculate_metrics(t, x)

    print(metrics)

    plt.axhline(10, color="black", linestyle="--",
                label="Target")
    plt.xlabel("Time (s)")
    plt.ylabel("Position (m)")
    plt.title("Controller Comparison")
    plt.legend()
    plt.grid()
    plt.show()
