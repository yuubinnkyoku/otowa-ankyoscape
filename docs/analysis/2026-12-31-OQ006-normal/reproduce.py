"""OQ-006: local normal sections of the current DEM, not palaeotopography."""
import csv, functools, hashlib, math, statistics, urllib.request
from pathlib import Path
R=6371008.8; C=math.pi*R/180; LAT=35.7135; LON=139.7305; CL=math.cos(math.radians(LAT)); N=256*2**15
ROOT=Path(__file__).resolve().parent
hashes={}
@functools.cache
def tile(x,y):
    url=f'https://cyberjapandata.gsi.go.jp/xyz/dem5a/15/{x}/{y}.txt'
    raw=urllib.request.urlopen(url,timeout=40).read(); hashes[x,y]=hashlib.sha256(raw).hexdigest()
    return [[float(p) if p!='e' else float('nan') for p in row.split(',')] for row in raw.decode().strip().splitlines()]
def ll(x,y):return LAT+y/C,LON+x/(CL*C)
def xy(lat,lon):return (lon-LON)*CL*C,(lat-LAT)*C
def elev(x,y):
    lat,lon=ll(x,y); i=int((lon+180)/360*N);j=int((1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*N)
    return tile(i//256,j//256)[j%256][i%256]
D=list(range(-700,705,5))
def profile(x,y,vx,vy):return [elev(x+d*vx,y+d*vy) for d in D]
def smooth(z):return [statistics.median(z[max(0,i-2):i+3]) for i in range(len(z))]
def first(a,q):
    for i in range(1,len(a)):
        if a[i-1]<q<=a[i]:return 5*(i-1+(q-a[i-1])/(a[i]-a[i-1]))
def width(z,s,lo,hi,mode):
    a=z[140:] if s==1 else z[140::-1]
    if not a[0]<lo:return None
    if mode!='sustained':
        l,h=first(a,lo),first(a,hi)
        return None if l is None or h is None else h-l
    for i in range(1,len(a)-2):
        if a[i-1]<hi<=min(a[i:i+3]):
            h=5*(i-1+(hi-a[i-1])/(a[i]-a[i-1]))
            for j in range(i,0,-1):
                if a[j-1]<lo<=a[j]:return h-5*(j-1+(lo-a[j-1])/(a[j]-a[j-1]))
def fit_slope(points,j):
    k=min(max(j-2,0),len(points)-5); q=points[k:k+5]
    xm=statistics.mean(x for x,y in q); ym=statistics.mean(y for x,y in q)
    return sum((x-xm)*(y-ym) for x,y in q)/sum((y-ym)**2 for x,y in q)
anchors=[]; midpoints=[]; rows=[]; centers=[]; missing=[]
for j in range(21):
    lat=35.711+j*0.00025; lon=139.7325-0.0002*min(10,j)-0.00015*max(0,j-10)
    x,y=xy(lat,lon); anchors.append((x,y)); z=smooth(profile(x,y,1,0)); w=first(z[140::-1],12); e=first(z[140:],12)
    assert w is not None and e is not None and z[140]<12
    midpoints.append((x+(e-w)/2,y))
for name,pts in [('anchor-ew',anchors),('anchor-normal',anchors),('midpoint-normal',midpoints)]:
    for j,(x,y) in enumerate(pts):
        m=0 if name=='anchor-ew' else fit_slope(pts,j)
        vx=1/math.hypot(1,m); vy=-m*vx
        z=profile(x,y,vx,vy); zz=smooth(z); lat,lon=ll(x,y)
        centers.append([name,j,lat,lon,m,-math.degrees(math.atan(m)),z[140]])
        for lo,hi in [(11,19),(12,20),(13,21)]:
            for mode,a in [('raw',z),('median5',zz),('sustained',zz)]:
                if any(math.isnan(v) for v in a):raise ValueError('missing elevation')
                w,e=width(a,-1,lo,hi,mode),width(a,1,lo,hi,mode)
                rows.append([name,j,lo,hi,mode,None if w is None else round(w,3),None if e is None else round(e,3)])
                for side,value,b in [('west',w,a[140::-1]),('east',e,a[140:])]:
                    if value is None:missing.append([name,j,lo,hi,mode,side,round(b[0],3),round(max(b),3),'center >= low' if b[0]>=lo else ('high not reached' if max(b)<hi else 'no sustained rise')])
with (ROOT/'widths.csv').open('w') as f:
    wr=csv.writer(f,lineterminator="\n");wr.writerow(['method','index','low_m','high_m','mode','west_m','east_m']);wr.writerows(rows)
with (ROOT/'missing.csv').open('w') as f:
    wr=csv.writer(f,lineterminator="\n");wr.writerow(['method','index','low_m','high_m','mode','side','center_m','max_m','reason']);wr.writerows(missing)
with (ROOT/'centers.csv').open('w') as f:
    wr=csv.writer(f,lineterminator="\n");wr.writerow(['method','index','latitude','longitude','dx_dy','angle_N_of_E_deg','center_elevation_m']);wr.writerows(centers)
with (ROOT/'tiles.sha256').open('w') as f:
    for (x,y),h in sorted(hashes.items()):f.write(f'{h}  https://cyberjapandata.gsi.go.jp/xyz/dem5a/15/{x}/{y}.txt\n')
for name in ['anchor-ew','anchor-normal','midpoint-normal']:
    for lo,hi in [(11,19),(12,20),(13,21)]:
        for mode in ['raw','median5','sustained']:
            a=[(i,w,e) for n,i,l,h,t,w,e in rows if n==name and l==lo and h==hi and t==mode and w is not None and e is not None]
            print(name,lo,hi,mode,'valid',len(a),'east-shorter',sum(e<w for _,w,e in a),'medians W/E',*(round(statistics.median(v[k] for v in a),2) for k in [1,2]),'exceptions',[i for i,w,e in a if e>=w])
