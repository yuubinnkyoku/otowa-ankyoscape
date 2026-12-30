"""Read manual road junction pairs in controls.csv; all positions in XYZ mosaic pixels."""
import csv, math
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
rows=list(csv.DictReader((HERE/'controls.csv').open()))
old=np.array([[float(r['historic_x']),float(r['historic_y'])] for r in rows])
now=np.array([[float(r['modern_x']),float(r['modern_y'])] for r in rows])
q=np.column_stack([old,np.ones(len(old))]); m=np.linalg.lstsq(q,now,rcond=None)[0]
S=256*2**17; origin=np.array([116410*256,51597*256]); scale=40075016.686/S*math.cos(math.radians(35.715))
def ll(p): x,y=p+origin;return math.degrees(math.atan(math.sinh(math.pi*(1-2*y/S)))),360*x/S-180
def xy(lat,lon):return S*np.array([(lon+180)/360,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2])-origin
def stats(delta): d=np.linalg.norm(delta,axis=1)*scale;return tuple(round(float(x),3) for x in (np.mean(d**2)**.5,max(d)))
delta=now-old; print('mean difference px',delta.mean(axis=0)); print('translation rms/max m',stats(delta-delta.mean(axis=0)));print('affine rms/max m',stats(q@m-now));e=[]
for i in range(len(old)):
 keep=np.arange(len(old))!=i
 e.append(q[i]@np.linalg.lstsq(q[keep],now[keep],rcond=None)[0]-now[i])
print('affine leave-one-out rms/max m',stats(e))
p=xy(35.71478732582174,139.7354095056653)
print('B naive xy',p,'inverse registered xy',(p-m[2])@np.linalg.inv(m[:2]))
for xy0 in [[692,259],[691,303]]:print('approximate pond center',xy0,'modern latlon',ll(np.r_[xy0,1]@m))
