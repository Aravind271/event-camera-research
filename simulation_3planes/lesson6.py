import os
import numpy as np
import matplotlib.pyplot as plt

# File path
base_dir = os.path.dirname(os.path.abspath(__file__))
events_path = os.path.join(base_dir, "events.txt")

# Time interval
start_time = 0.001
end_time = 0.027

selected_events = []

# Read events
with open(events_path, "r") as file:
    for line in file:
        t, x, y, p = line.split()

        t = float(t)
        x = int(x)
        y = int(y)
        p = int(p)

        if t >= end_time:
            break

        if t >= start_time:
            selected_events.append([t, x, y, p])

events = np.array(selected_events)

# Separate positive and negative events
positive = events[events[:, 3] == 1]
negative = events[events[:, 3] == 0]

# Create 3D plot
fig = plt.figure(figsize=(12, 9))
ax = fig.add_subplot(111, projection="3d")

# Plot positive events
ax.scatter(
    positive[:, 1],
    positive[:, 2],
    (positive[:, 0] - start_time) * 1000,
    c="blue",
    s=1,
    label="Positive Events"
)

# Plot negative events
ax.scatter(
    negative[:, 1],
    negative[:, 2],
    (negative[:, 0] - start_time) * 1000,
    c="red",
    s=1,
    label="Negative Events"
)

# Configure axes
ax.set_xlabel("X Coordinate")
ax.set_ylabel("Y Coordinate")
ax.set_zlabel("Elapsed Time (ms)")

ax.set_xlim(0, 239)
ax.set_ylim(179, 0)
ax.set_zlim(0, 26)

ax.set_title("Spatiotemporal Event Point Cloud")
ax.legend()

print("------ EXPERIMENT RESULTS ------")
print("Total points:", len(events))
print("Positive events:", len(positive))
print("Negative events:", len(negative))

# Save result
output_path = os.path.join(
    base_dir, "lesson6_result.png"
)

plt.savefig(output_path, dpi=200)
plt.show()