"""Re-read three pre-selected groups of five consecutive contours on MAP-364.
Input: published 1984 replica TIFF, not screenshots. Does not georeference the map.
Usage: python reproduce.py 002275675-0026_o.zif
Dependencies: Pillow, NumPy, SciPy.
"""
import hashlib,sys
from PIL import Image
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks
fn=sys.argv[1]
assert hashlib.sha256(open(fn,'rb').read()).hexdigest()=='494ba6c02ef9ef7df1c6853b80f0ed94d8457320da2f837b0d53ac743cddce43'
im=Image.open(fn).convert('RGB')
assert im.size==(6346,5984)
print('row_y,range_start,range_end_exclusive,contour_x1,contour_x2,contour_x3,contour_x4,contour_x5,span_px')
for y,x0,x1 in [(2170,1436,1507),(2240,1462,1528),(2460,1540,1593)]:
    rgb=np.asarray(im.crop((x0,y-1,x1,y+2)),dtype=float)
    s=gaussian_filter1d(rgb.mean(axis=(0,2)),1.0)
    peaks,_=find_peaks(-s,distance=4,prominence=3)
    x=peaks+x0
    assert len(x)==5,x
    print(','.join(map(str,[y,x0,x1,*x,x[-1]-x[0]])))
