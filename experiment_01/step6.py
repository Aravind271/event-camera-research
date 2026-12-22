import numpy as np
import matplotlib.pyplot as plt

events = np.loadtxt("events.txt")

t = events[:, 0]
x = events[:, 1]
y = events[:, 2]
p = events[:, 3]

positive = p == 1
negative = p == 0

max_points = 30000

if len(events) > max_points:
    np.random.seed(0)
    indices = np.random.choice(len(events), max_points, replace=False)

    x_plot = x[indices]
    y_plot = y[indices]
    t_plot = t[indices]
    p_plot = p[indices]
else:
    x_plot = x
    y_plot = y
    t_plot = t
    p_plot = p

positive_plot = p_plot == 1
negative_plot = p_plot == 0

t_ms = (t_plot - np.min(t_plot)) * 1000.0

fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection="3d")

ax.scatter(
    x_plot[positive_plot],
    y_plot[positive_plot],
    t_ms[positive_plot],
    c="blue",
    s=1,
    label="Positive Events"
)

ax.scatter(
    x_plot[negative_plot],
    y_plot[negative_plot],
    t_ms[negative_plot],
    c="red",
    s=1,
    label="Negative Events"
)

ax.set_xlabel("X Coordinate")
ax.set_ylabel("Y Coordinate")
ax.set_zlabel("Elapsed Time (ms)")
ax.set_title("Spatiotemporal Event Point Cloud")
ax.legend()

plt.savefig("step6_result.png", dpi=300)
plt.show()

print("Total events:", len(events))
print("Plotted points:", len(x_plot))
print("Positive events:", np.sum(positive))
print("Negative events:", np.sum(negative))