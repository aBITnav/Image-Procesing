"""Apply Sauvola local adaptive thresholding to a grayscale image."""

from pathlib import Path
import sys
import cv2
import numpy as np

DEFAULT_IMAGE = Path(__file__).resolve().parent / "samples" / "sample1.png"
image_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_IMAGE
img = cv2.imread(str(image_path), 0)
if img is None:
    raise FileNotFoundError(f"Could not load image at {image_path}")
#img = cv2.equalizeHist(img)

h,v=img.shape

w=3 #from input
k=0.34
R=img.std()

img2=img.copy()

cv2.imshow("image",img)
cv2.waitKey(0)
cv2.destroyAllWindows()

for i in range(h-w):
    for j in range(v-w):
        arr=[]
        for x in range(w):
            for y in range(w):
                arr.append(img[i+x][j+y])
        arr=np.array(arr)
        m=arr.mean()
        sd=arr.std()
        t=m*(1+k*(sd/R-1))
        if img[i][j]<=t:
            img2[i+w//2][j+w//2]=0
        else:
            img2[i+w//2][j+w//2]=255
        
        
cv2.imshow("image",img2)
cv2.waitKey(0)
cv2.destroyAllWindows()
