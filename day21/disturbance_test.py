
import matplotlib.pyplot as plt
from pid_controller import simulate_pid

cases = [
    ("P", 2.0, 0.0, 0.0),
    ("PI", 2.0, 0.5, 0.0),
    ("PD", 2.0, 0.0, 2.0),
    ("PID", 2.0, 0.5, 2.0)
]

for name, kp, ki, kd in cases:
    t, x, v, u = simulate_pid(
        kp, ki, kd,
        disturbance=-2.0
    )

    plt.plot(t, x, label=name)

plt.axhline(10, color="black", linestyle="--",
            label="Target")

plt.axvline(10, color="red", linestyle=":",
            label="Disturbance")

plt.xlabel("Time (s)")
plt.ylabel("Position (m)")
plt.title("Disturbance Rejection")
plt.legend()
plt.grid()
plt.show()
