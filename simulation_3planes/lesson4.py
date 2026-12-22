import os
import numpy as np
import matplotlib.pyplot as plt

# File paths
base_dir = os.path.dirname(os.path.abspath(__file__))

events_path = os.path.join(base_dir, "events.txt")

frame0_path = os.path.join(
    base_dir, "images", "frame_00000000.png"
)

frame1_path = os.path.join(
    base_dir, "images", "frame_00000001.png"
)

# Experiment parameters
start_time = 0.001
end_time = 0.027
C = 0.15

# Load grayscale images
def load_image(path):
    image = plt.imread(path).astype(np.float64)

    if image.ndim == 3:
        image = np.mean(image[:, :, :3], axis=2)

    return image

frame0 = load_image(frame0_path)
frame1 = load_image(frame1_path)

# Convert initial image into log brightness
log_image = np.log(np.maximum(frame0, 1e-6))

# Initialize event counters
positive_count = 0
negative_count = 0

# Process events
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

            if p == 1:
                log_image[y, x] += C
                positive_count += 1

            elif p == 0:
                log_image[y, x] -= C
                negative_count += 1

# Convert back to normal brightness
reconstructed = np.exp(log_image)

# Keep image values within valid range
reconstructed = np.clip(reconstructed, 0, 1)

# Print results
print("------ RECONSTRUCTION RESULTS ------")
print("Positive events:", positive_count)
print("Negative events:", negative_count)
print("Total events:", positive_count + negative_count)
print("Contrast threshold:", C)

# Display three images
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

axes[0].imshow(frame0, cmap="gray", vmin=0, vmax=1)
axes[0].set_title("Original Frame 0")
axes[0].axis("off")

axes[1].imshow(reconstructed, cmap="gray", vmin=0, vmax=1)
axes[1].set_title("Reconstructed Frame 1")
axes[1].axis("off")

axes[2].imshow(frame1, cmap="gray", vmin=0, vmax=1)
axes[2].set_title("Actual Frame 1")
axes[2].axis("off")

plt.tight_layout()

output_path = os.path.join(
    base_dir, "lesson4_result.png"
)

plt.savefig(output_path, dpi=200)

print("Result saved to:", output_path)

plt.show()