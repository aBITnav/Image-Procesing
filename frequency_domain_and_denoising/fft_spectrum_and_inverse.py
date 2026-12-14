"""Visualize the 2D FFT spectrum, centered spectrum, and inverse FFT reconstruction."""

from pathlib import Path
import sys
import cv2
import numpy as np
import matplotlib.pyplot as plt

DEFAULT_IMAGE = Path(__file__).resolve().parent / "samples" / "nature.jpg"
image_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_IMAGE

plt.figure(figsize=(6.4 * 5, 4.8 * 5), constrained_layout=False)

img_c1 = cv2.imread(str(image_path), 0)
if img_c1 is None:
    raise FileNotFoundError(f"Could not load image at {image_path}")
img_c2 = np.fft.fft2(img_c1)
img_c3 = np.fft.fftshift(img_c2)
img_c4 = np.fft.ifftshift(img_c3)
img_c5 = np.fft.ifft2(img_c4)

plt.subplot(151), plt.imshow(img_c1, "gray"), plt.title("Original Image")
plt.subplot(152), plt.imshow(np.log(1+np.abs(img_c2)), "gray"), plt.title("Spectrum")
plt.subplot(153), plt.imshow(np.log(1+np.abs(img_c3)), "gray"), plt.title("Centered Spectrum")
plt.subplot(154), plt.imshow(np.log(1+np.abs(img_c4)), "gray"), plt.title("Decentralized")
plt.subplot(155), plt.imshow(np.abs(img_c5), "gray"), plt.title("Processed Image")

plt.show()