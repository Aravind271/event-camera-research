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

# Reconstruct Frame 1
log_image = np.log(np.maximum(frame0, 1e-6))

event_count = 0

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
            elif p == 0:
                log_image[y, x] -= C

            event_count += 1

reconstructed = np.clip(np.exp(log_image), 0, 1)

# Calculate absolute error for every pixel
baseline_error = np.abs(frame0 - frame1)

reconstruction_error = np.abs(
    reconstructed - frame1
)

# Calculate Mean Absolute Error
baseline_mae = np.mean(baseline_error)

reconstruction_mae = np.mean(
    reconstruction_error
)

# Calculate percentage improvement
if baseline_mae > 0:
    improvement = (
        (baseline_mae - reconstruction_mae)
        / baseline_mae
    ) * 100
else:
    improvement = None

# Print experimental results
print("------ ACCURACY RESULTS ------")
print("Total events:", event_count)
print("Baseline MAE:", baseline_mae)
print("Reconstruction MAE:", reconstruction_mae)

print("Baseline MAE (0-255):", baseline_mae * 255)
print("Reconstruction MAE (0-255):",
      reconstruction_mae * 255)

if improvement is not None:
    print("Error reduction (%):", improvement)

# Display images
fig, axes = plt.subplots(2, 3, figsize=(15, 9))

axes[0, 0].imshow(frame0, cmap="gray", vmin=0, vmax=1)
axes[0, 0].set_title("Original Frame 0")

axes[0, 1].imshow(
    reconstructed, cmap="gray", vmin=0, vmax=1
)
axes[0, 1].set_title("Reconstructed Frame 1")

axes[0, 2].imshow(frame1, cmap="gray", vmin=0, vmax=1)
axes[0, 2].set_title("Actual Frame 1")

# Use the same color scale for both error maps
max_error = max(
    np.max(baseline_error),
    np.max(reconstruction_error),
    1e-6
)

axes[1, 0].imshow(
    baseline_error,
    cmap="hot",
    vmin=0,
    vmax=max_error
)
axes[1, 0].set_title("Error Without Events")

error_plot = axes[1, 1].imshow(
    reconstruction_error,
    cmap="hot",
    vmin=0,
    vmax=max_error
)
axes[1, 1].set_title("Error With Events")

fig.colorbar(
    error_plot,
    ax=[axes[1, 0], axes[1, 1]],
    orientation="horizontal",
    fraction=0.05
)

# Display numerical comparison
axes[1, 2].bar(
    ["Without Events", "With Events"],
    [baseline_mae, reconstruction_mae],
    color=["gray", "steelblue"]
)

axes[1, 2].set_title("MAE Comparison")
axes[1, 2].set_ylabel("Mean Absolute Error")

for ax in axes[0]:
    ax.axis("off")

axes[1, 0].axis("off")
axes[1, 1].axis("off")

fig.subplots_adjust(hspace=0.35, wspace=0.3)

output_path = os.path.join(
    base_dir, "lesson5_result.png"
)

plt.savefig(output_path, dpi=200)

print("Result saved to:", output_path)

plt.show()