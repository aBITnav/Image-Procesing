"""Segment a grayscale image using local mean/standard-deviation adaptive thresholding."""

from pathlib import Path
import sys
import cv2

DEFAULT_IMAGE = Path(__file__).resolve().parent / "samples" / "sample1l.png"
image_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_IMAGE
img = cv2.imread(str(image_path), 0)
if img is None:
    raise FileNotFoundError(f"Could not load image at {image_path}")

cv2.imshow("image",img)
cv2.waitKey(0)
cv2.destroyAllWindows()
h,v=img.shape

img2=img.copy()
k=25

for i in range(0,h-k):
    for j in range(0,v-k):
        arr=[]
        for x in range(k):
            for y in range(k):
                arr.append(img[i+x][j+y])
        mu=sum(arr)/len(arr)
        sd=(sum([((x-mu)**2) for x in arr])/len(arr))**0.5
        T=mu-0.2*sd-10;
        for x in range(k):
            for y in range(k):
                if img[i+x][j+y]<=T:
                    img2[i+x][j+y]=0
                else:
                    img2[i+x][j+y]=255
        
cv2.imshow("image",img2)
cv2.waitKey(0)
cv2.destroyAllWindows()