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

event_image = np.ones((180, 240, 3))

event_image[positive] = [0, 0, 1]
event_image[negative] = [1, 0, 0]

plt.imshow(event_image)
plt.title("Brightness Change Detection")
plt.xlabel("X")
plt.ylabel("Y")
plt.savefig("step3_result.png", dpi=200)
plt.show()