"""Compute the horizontal mirror image of a grayscale image."""

from pathlib import Path
import sys
import cv2

DEFAULT_IMAGE = Path(__file__).resolve().parent / "samples" / "sample1.png"
image_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_IMAGE
img = cv2.imread(str(image_path), 0)
if img is None:
    raise FileNotFoundError(f"Could not load image at {image_path}")

cv2.imshow("image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

h, v = img.shape

flip = img.copy()

for x in range(h):
    flip[x] = img[x][::-1]

cv2.imshow("image", flip)
cv2.waitKey(0)
cv2.destroyAllWindows()
