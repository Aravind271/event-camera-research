import numpy as np
import matplotlib.pyplot as plt

threshold = 0.15
fps = 24
events = []

first_frame = plt.imread("0001.png")
reference = np.log(np.maximum(first_frame, 1e-6))
previous = reference.copy()

for i in range(2, 26):

    frame = plt.imread(f"{i:04d}.png")
    current = np.log(np.maximum(frame, 1e-6))

    change = current - reference

    counts = np.floor(
        np.abs(change) / threshold
    ).astype(int)

    ys, xs = np.where(counts > 0)

    start_time = (i - 2) / fps

    for y, x in zip(ys, xs):

        direction = 1 if change[y, x] > 0 else -1
        polarity = 1 if direction == 1 else 0

        for j in range(counts[y, x]):

            target = reference[y, x] + direction * threshold

            difference = current[y, x] - previous[y, x]

            if difference != 0:
                fraction = (target - previous[y, x]) / difference
                fraction = np.clip(fraction, 0, 1)
            else:
                fraction = 1.0

            timestamp = start_time + fraction / fps

            events.append((timestamp, x, y, polarity))

            reference[y, x] = target

    previous = current.copy()

events.sort(key=lambda event: event[0])

with open("events.txt", "w") as file:
    for t, x, y, p in events:
        file.write(f"{t:.9f} {x} {y} {p}\n")

positive = sum(event[3] == 1 for event in events)
negative = sum(event[3] == 0 for event in events)

print("Total events:", len(events))
print("Positive events:", positive)
print("Negative events:", negative)
print("Dataset saved: events.txt")

print("\nFirst 10 events:")

for event in events[:10]:
    print(event)