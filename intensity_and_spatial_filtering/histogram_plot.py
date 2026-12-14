"""Compute and visualize the grayscale intensity histogram of an image."""

from pathlib import Path
import sys
import cv2
import numpy as np
import matplotlib.pyplot as plt

DEFAULT_IMAGE = Path(__file__).resolve().parent / "samples" / "sample2.png"
image_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_IMAGE
img = cv2.imread(str(image_path), 0)
if img is None:
    raise FileNotFoundError(f"Could not load image at {image_path}")
cv2.imshow("image",img)
cv2.waitKey(0)
cv2.destroyAllWindows()

histr = cv2.calcHist([img],[0],None,[256],[0,256]) 
plt.plot(histr) 
plt.show()

flat = img.flatten()

def cumsum(a):
    a = iter(a)
    b = [next(a)]
    for i in a:
        b.append(b[-1] + i)
    return np.array(b)


#img = cv2.equalizeHist(img) 
cv2.imshow("image",img)
cv2.waitKey(0)
cv2.destroyAllWindows()

histr = cv2.calcHist([img],[0],None,[256],[0,256]) 
plt.plot(histr) 
plt.show()