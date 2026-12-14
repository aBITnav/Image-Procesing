"""Detect straight line segments using Canny edge detection and Probabilistic Hough Transform."""

from pathlib import Path
import sys
import cv2
import numpy as np

DEFAULT_IMAGE = (
    Path(__file__).resolve().parent.parent / "edge_detection" / "samples" / "sample1.jpeg"
)
image_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_IMAGE
img = cv2.imread(str(image_path), 0)
if img is None:
    raise FileNotFoundError(f"Could not load image at {image_path}")

cv2.imshow("image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

edges = cv2.Canny(img, 50, 150)
minLineLength = 100
maxLineGap = 10
lines = cv2.HoughLinesP(edges, 1, np.pi / 180, 100, minLineLength=minLineLength, maxLineGap=maxLineGap)

output = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
if lines is not None:
    for line in lines:
        x1, y1, x2, y2 = line[0]
        cv2.line(output, (x1, y1), (x2, y2), (0, 255, 0), 2)

cv2.imshow("Hough lines", output)
cv2.waitKey(0)
cv2.destroyAllWindows()
