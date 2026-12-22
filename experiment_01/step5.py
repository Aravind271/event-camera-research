import numpy as np
import matplotlib.pyplot as plt

events = np.loadtxt("events.txt")

t = events[:, 0]
x = events[:, 1]
y = events[:, 2]
p = events[:, 3]

positive = p == 1
negative = p == 0

plt.figure(figsize=(10, 7))

plt.scatter(
    x[positive], y[positive],
    c="blue", s=0.1, label="Positive"
)

plt.scatter(
    x[negative], y[negative],
    c="red", s=0.1, label="Negative"
)

plt.xlim(-0.5, 239.5)
plt.ylim(179.5, -0.5)
plt.gca().set_aspect("equal")

plt.xlabel("X")
plt.ylabel("Y")
plt.title("Complete Event Stream")
plt.legend()

plt.savefig("step5_result.png", dpi=300)
plt.show()