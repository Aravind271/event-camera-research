import matplotlib.pyplot as plt
import numpy as np

frame1 = plt.imread("0001.png")
frame2 = plt.imread("0002.png")

threshold = 0.15

log1 = np.log(np.maximum(frame1, 1e-6))
log2 = np.log(np.maximum(frame2, 1e-6))

change = log2 - log1

positive = change >= threshold
negative = change <= -threshold

print("Positive pixels:", np.sum(positive))
print("Negative pixels:", np.sum(negative))
print("Maximum log change:", np.max(change))
print("Minimum log change:", np.min(change))