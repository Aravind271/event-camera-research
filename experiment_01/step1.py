import matplotlib.pyplot as plt
import numpy as np

frame1 = plt.imread("0001.png")
frame2 = plt.imread("0002.png")

print("Frame 1 shape:", frame1.shape)
print("Frame 2 shape:", frame2.shape)

print("Minimum intensity:", np.min(frame1))
print("Maximum intensity:", np.max(frame1))

print("Pixel (100, 50) in Frame 1:", frame1[50, 100])
print("Pixel (100, 50) in Frame 2:", frame2[50, 100])