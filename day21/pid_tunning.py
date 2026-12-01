import matplotlib.pyplot as plt

from pid_controller import (
    simulate_pid,
    calculate_metrics
)

cases = [
    (0.5, 0.5, 2.0),
    (2.0, 0.5, 2.0),
    (8.0, 0.5, 2.0),
    (2.0, 0.0, 2.0),
    (2.0, 2.0, 2.0),
    (2.0, 0.5, 0.0),
    (2.0, 0.5, 8.0)
]

for kp, ki, kd in cases:

    t, x, v, u = simulate_pid(
        kp, ki, kd
    )

    metrics = calculate_metrics(t, x)

    print(f"Kp={kp}, Ki={ki}, Kd={kd}")
    print(metrics)

    plt.plot(
        t, x,
        label=f"{kp}, {ki}, {kd}"
    )

plt.axhline(10, color="black", linestyle="--")
plt.xlabel("Time (s)")
plt.ylabel("Position (m)")
plt.legend()
plt.grid()
plt.show()