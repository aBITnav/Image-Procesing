"""Apply custom mean (box) averaging filters of kernel sizes 3x3, 5x5, 7x7, and 9x9."""

from pathlib import Path
import sys
import cv2

DEFAULT_IMAGE = Path(__file__).resolve().parent / "samples" / "sample3.png"
image_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_IMAGE
img = cv2.imread(str(image_path), 0)
if img is None:
    raise FileNotFoundError(f"Could not load image at {image_path}")

cv2.imshow("image",img)
cv2.waitKey(0)
cv2.destroyAllWindows()

h,v=img.shape


#############################################################################
img2=img.copy()
k=3

for i in range(h-k):
    for j in range(v-k):
        s=0
        for x in range(k):
            for y in range(k):
                s+=(img[i+x][j+y])/(k*k)
        avg=s
        img2[i][j]=avg
        
cv2.imshow("image",img2)
cv2.waitKey(0)
cv2.destroyAllWindows()

#############################################################################
img2=img.copy()
k=5

for i in range(h-k):
    for j in range(v-k):
        s=0
        for x in range(k):
            for y in range(k):
                s+=(img[i+x][j+y])/(k*k)
        avg=s
        img2[i][j]=avg
        
cv2.imshow("image",img2)
cv2.waitKey(0)
cv2.destroyAllWindows()
#############################################################################
img2=img.copy()
k=7

for i in range(h-k):
    for j in range(v-k):
        s=0
        for x in range(k):
            for y in range(k):
                s+=(img[i+x][j+y])/(k*k)
        avg=s
        img2[i][j]=avg
        
cv2.imshow("image",img2)
cv2.waitKey(0)
cv2.destroyAllWindows()
#############################################################################
img2=img.copy()
k=9

for i in range(h-k):
    for j in range(v-k):
        s=0
        for x in range(k):
            for y in range(k):
                s+=(img[i+x][j+y])/(k*k)
        avg=s
        img2[i][j]=avg
        
cv2.imshow("image",img2)
cv2.waitKey(0)
cv2.destroyAllWindows()

#############################################################################
