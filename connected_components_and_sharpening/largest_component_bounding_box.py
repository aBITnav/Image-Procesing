"""Threshold a grayscale image, bound the largest 8-connected component, and apply median filtering."""

from pathlib import Path
import sys
import cv2
import statistics as st

DEFAULT_IMAGE = Path(__file__).resolve().parent / "samples" / "sample1.png"
image_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_IMAGE
img = cv2.imread(str(image_path), 0)
if img is None:
    raise FileNotFoundError(f"Could not load image at {image_path}")

cv2.imshow("image",img)
cv2.waitKey(0)
cv2.destroyAllWindows()

h,v=img.shape





############################ BW ########################################

def gray_to_bin(img,th):
    for i in range(h):
        for j in range(v):
            if img[i][j]>=th:
                img[i][j]=255
            else:
                img[i][j]=0
    return img

bwimg=img.copy()

bwimg=gray_to_bin(bwimg,170)
cv2.imshow("image",bwimg)
cv2.waitKey(0)
cv2.destroyAllWindows()

############################## MAX Component and Rectangle #######################################

def com(img):
    mnr, mnc, mxr, mxc, mx = 0, 0, 0, 0, 0
    for i in range(len(img)):
        for j in range(len(img[0])):
            if img[i][j] == 255:
                stats = [0, len(img), len(img[0]), 0, 0]
                dfs(img, i, j, stats)
                c, p, q, r, s = stats
                if c > mx:
                    mx = c
                    mnr, mnc, mxr, mxc = p, q, r, s
    return mx, mnr, mnc, mxr, mxc


def dfs(img, i, j, stats):
    stack = [(i, j)]
    rows, cols = len(img), len(img[0])
    while stack:
        ci, cj = stack.pop()
        if ci < 0 or cj < 0 or ci >= rows or cj >= cols or img[ci][cj] != 255:
            continue
        stats[0] += 1
        img[ci][cj] = 0
        stats[1] = min(stats[1], ci)
        stats[2] = min(stats[2], cj)
        stats[3] = max(stats[3], ci)
        stats[4] = max(stats[4], cj)
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                if di != 0 or dj != 0:
                    stack.append((ci + di, cj + dj))

temp=bwimg.copy()
mx,mnr,mnc,mxr,mxc=com(temp)

for i in range(mnc,mxc+1):
    bwimg[mnr][i]=100
    bwimg[mxr][i]=100

cv2.imshow("image",bwimg)
cv2.waitKey(0)
cv2.destroyAllWindows()


############################ Median ########################################

k=3
for i in range(h-k):
    for j in range(v-k):
        arr=[]
        for x in range(k):
            for y in range(k):
                arr.append(img[i+x][j+y])
        median=st.median(arr)
        bwimg[i][j]=median
        