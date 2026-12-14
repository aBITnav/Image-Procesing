"""Apply Otsu thresholding and compute the topological Euler number of a binary image."""

from pathlib import Path
import sys
import cv2
from skimage.measure import euler_number

DEFAULT_IMAGE = Path(__file__).resolve().parent / "samples" / "sample3.png"
image_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_IMAGE
img = cv2.imread(str(image_path), 0)
if img is None:
    raise FileNotFoundError(f"Could not load image at {image_path}")
cv2.imshow("image",img)
cv2.waitKey(0)
cv2.destroyAllWindows()
h,v=img.shape

ret, img = cv2.threshold(img, 120, 255, cv2.THRESH_BINARY + 
                                            cv2.THRESH_OTSU)  

cv2.imshow("image",img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# connectivity=2 corresponds to 8-connectivity in 2D
eulno = euler_number(img, connectivity=2)

print(eulno)