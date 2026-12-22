import numpy as np
import matplotlib.pyplot as plt

events = np.loadtxt("events.txt")

t = events[:, 0]
x = events[:, 1]
y = events[:, 2]
p = events[:, 3]

positive = p == 1
negative = p == 0

total = len(events)

unique_pixels = np.unique(
    events[:, 1:3], axis=0
)

active_pixels = len(unique_pixels)

print("Total events:", total)
print("Positive events:", np.sum(positive))
print("Negative events:", np.sum(negative))

print("First timestamp:", np.min(t))
print("Last timestamp:", np.max(t))

print("Active pixels:", active_pixels)

print("Active pixel percentage:",
      active_pixels / 43200 * 100)

print("Average events per second:", total / 1.0)

print("\nDataset validation:")

print("Valid X coordinates:",
      np.all((x >= 0) & (x < 240)))

print("Valid Y coordinates:",
      np.all((y >= 0) & (y < 180)))

print("Valid polarities:",
      np.all((p == 0) | (p == 1)))

print("Sorted timestamps:",
      np.all(np.diff(t) >= 0))

print("Valid timestamp range:",
      np.all((t >= 0) & (t <= 1)))

bins = np.linspace(0, 1, 21)

plt.figure(figsize=(10, 5))

plt.hist(t[positive], bins=bins,
         color="blue", alpha=0.6,
         label="Positive")

plt.hist(t[negative], bins=bins,
         color="red", alpha=0.6,
         label="Negative")

plt.xlabel("Time (seconds)")
plt.ylabel("Number of events")
plt.title("Event Distribution Over Time")
plt.legend()
plt.tight_layout()

plt.savefig("step7_result.png", dpi=300)
plt.show()