"""Generate variable-length Shannon-Fano codes from grayscale intensity frequencies."""

from pathlib import Path
import sys
import cv2
import numpy as np

DEFAULT_IMAGE = (
    Path(__file__).resolve().parent.parent
    / "intensity_and_spatial_filtering"
    / "samples"
    / "sample2.png"
)
image_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_IMAGE
img = cv2.imread(str(image_path), 0)
if img is None:
    raise FileNotFoundError(f"Could not load image at {image_path}")
h,w=img.shape
ar=np.zeros(256,dtype = int)

for i in range(h):
    for j in range(w):
        ar[img[i][j]]+=1
        
a=[]
intensity=[]

for i in range(10,51,10):
    intensity.append(i)
    a.append(round(ar[i]/455.625))
    
n=len(a)
code=[""]*n


def shan(l,r,s,cur):
    if l==r:
        code[l]=cur
        return
    x=0
    i=l
    while i<r and x<=s:
        x+=a[i]
        i+=1
    t=s/2
    cur0=cur+"1"
    cur1=cur+"0"
    shan(l,i-1,t,cur0)
    shan(i,r,t,cur1)
    

shan(0,4,32,"")
code=code[::-1]

for i in range(n):
    print(intensity[i],a[i],code[i])