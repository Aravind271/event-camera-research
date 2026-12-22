
import os
import numpy as np
import matplotlib.pyplot as plt

# 1. Define file paths
base_dir = os.path.dirname(os.path.abspath(__file__))

events_path = os.path.join(base_dir, "events.txt")

image_path = os.path.join(
    base_dir, "images", "frame_00000000.png"
)

# 2. Define the time interval
start_time = 0.001
end_time = 0.027

selected_events = []

# 3. Read events within the selected time interval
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

# 4. Convert events into a NumPy array
events = np.array(selected_events)

if len(events) == 0:
    raise ValueError("No events found in this time interval.")

# 5. Separate positive and negative events
positive = events[events[:, 3] == 1]
negative = events[events[:, 3] == 0]

# 6. Print experimental statistics
print("------ EXPERIMENT RESULTS ------")
print("Start time:", start_time, "seconds")
print("End time:", end_time, "seconds")
print("Duration:", round((end_time - start_time) * 1000, 3), "ms")
print("Total events:", len(events))
print("Positive events:", len(positive))
print("Negative events:", len(negative))

# 7. Load the conventional grayscale image
image = plt.imread(image_path)

# 8. Create two side-by-side plots
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# 9. Display the conventional frame
axes[0].imshow(image, cmap="gray")
axes[0].set_title("Conventional Frame - 0.001 s")
axes[0].axis("off")

# 10. Plot positive events
axes[1].scatter(
    positive[:, 1],
    positive[:, 2],
    c="blue",
    s=1,
    label="Positive Events"
)

# 11. Plot negative events
axes[1].scatter(
    negative[:, 1],
    negative[:, 2],
    c="red",
    s=1,
    label="Negative Events"
)

# 12. Configure the event visualization
axes[1].set_xlim(-0.5, image.shape[1] - 0.5)
axes[1].set_ylim(image.shape[0] - 0.5, -0.5)
axes[1].set_aspect("equal")

axes[1].set_title("Event Data - 0.001 to 0.027 s")
axes[1].set_xlabel("X Coordinate")
axes[1].set_ylabel("Y Coordinate")
axes[1].legend()

# 13. Adjust the layout
plt.tight_layout()

# 14. Save the experimental result
output_path = os.path.join(
    base_dir, "lesson3_result.png"
)

plt.savefig(output_path, dpi=200)

print("Result saved to:", output_path)

# 15. Display the plots
plt.show()
