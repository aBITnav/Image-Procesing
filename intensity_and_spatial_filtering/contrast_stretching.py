"""Apply min-max linear contrast stretching to a grayscale image."""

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

mmin = int(img.min())
mmax = int(img.max())
scale = 255.0 / (mmax - mmin) if mmax > mmin else 1.0

for i in range(h):
    for j in range(v):
        img[i][j] = int((int(img[i][j]) - mmin) * scale)

cv2.imshow("image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
