import os
import OpenEXR
import numpy as np
import matplotlib.pyplot as plt

base_dir = os.path.dirname(os.path.abspath(__file__))

depth_path = os.path.join(
    base_dir, "depthmaps", "frame_00000000.exr"
)

# Read depth map
with OpenEXR.File(depth_path) as file:
    depth = file.channels()["Z"].pixels

# Select valid depth values
valid = np.isfinite(depth) & (depth > 0)

# Print depth information
print("------ DEPTH MAP RESULTS ------")
print("Resolution:", depth.shape)
print("Minimum depth:", np.min(depth[valid]))
print("Maximum depth:", np.max(depth[valid]))
print("Average depth:", np.mean(depth[valid]))
print("Valid pixels:", np.sum(valid))

# Display depth map
plt.figure(figsize=(8, 6))
plt.imshow(np.where(valid, depth, np.nan), cmap="viridis")
plt.colorbar(label="Depth")
plt.title("Frame 0 - Ground Truth Depth Map")
plt.xlabel("X Coordinate")
plt.ylabel("Y Coordinate")

plt.tight_layout()
plt.savefig(
    os.path.join(base_dir, "lesson7_depth.png"),
    dpi=200
)

plt.show()