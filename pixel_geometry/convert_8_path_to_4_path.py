"""Convert a 1-pixel-thick 8-connected path into a 4-connected path."""

from pathlib import Path
import sys
import cv2

DEFAULT_IMAGE = Path(__file__).resolve().parent / "samples" / "sample1.png"
image_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_IMAGE
img = cv2.imread(str(image_path), 0)
if img is None:
    raise FileNotFoundError(f"Could not load image at {image_path}")

cv2.imshow("image",img)
cv2.waitKey(0)
cv2.destroyAllWindows()

h,v=img.shape

for x in range(h-1):
    for y in range(v-1):
        if img[x][y]==255 and img[x+1][y+1]==255 and img[x][y+1]==0:
            img[x][y+1]=255
        if img[x][y]==255 and img[x+1][y+1]==255 and img[x+1][y]==0:
            img[x+1][y]=255
        
cv2.imshow("image",img)
cv2.waitKey(0)
cv2.destroyAllWindows()