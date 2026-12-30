import math, urllib.request, hashlib, io, functools, numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
from concurrent.futures import ThreadPoolExecutor
z=15; N=256*2**z; marks={"A":(35.714970,139.734029),"B":(35.71478732582174,139.7354095056653),"C":(35.7153146,139.7373112),"D":(35.716053,139.732814),"E":(35.715331,139.732442),"F":(35.715271,139.732006)}
def xy(lat,lon):return np.array([(lon+180)/360*N-.5,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)*N/2-.5])
def ll(x,y):return (math.degrees(math.atan(math.sinh(math.pi*(1-2*(y+.5)/N)))),(x+.5)/N*360-180)
pix=40075016.68558/N*math.cos(math.radians(35.715))
@functools.cache
def tile(tx,ty):
 u=f"https://cyberjapandata.gsi.go.jp/xyz/dem5a_png/{z}/{tx}/{ty}.png"
 b=urllib.request.urlopen(u,timeout=25).read()
 digest=hashlib.sha256(b).hexdigest()
 expected={(29102,12899):'358acd41a7b376adad5f568475db58a99ce108c27f6c8afc5101baa3ce9d9cd2',(29103,12899):'62072a54d0d747b1f70a41386ddd6bb1ed3eb921755413871869e88031ab6439'}
 assert digest==expected[(tx,ty)], (u,digest)
 print('TILE',u,digest)
 a=np.array(Image.open(io.BytesIO(b)).convert("RGB")).astype(np.int32)
 v=a[:,:,0]*65536+a[:,:,1]*256+a[:,:,2]; return np.where(v==8388608,np.nan,np.where(v>8388608,v-16777216,v)*.01)
def pval(x,y):
 return tile(x//256,y//256)[y%256,x%256]
def val(p):
 x,y=p; i=int(x);j=int(y);f=x-i;g=y-j
 return (1-f)*(1-g)*pval(i,j)+(1-f)*g*pval(i,j+1)+f*(1-g)*pval(i+1,j)+f*g*pval(i+1,j+1)
P={k:xy(*v) for k,v in marks.items()}
print("pix",pix)
import heapq
from scipy.ndimage import gaussian_filter
from scipy.sparse.csgraph import dijkstra
def run(k1,k2):
 a=P[k1];b=P[k2]; d=(b-a)/np.linalg.norm(b-a); s=np.array([-d[1],d[0]])
 x0,y0=np.floor(np.minimum(a,b)-35).astype(int);x1,y1=np.ceil(np.maximum(a,b)+35).astype(int)
 Y,X=np.mgrid[y0:y1+1,x0:x1+1];raw=np.array([[pval(x,y) for x in range(x0,x1+1)] for y in range(y0,y1+1)])
 for sigma in (0,1,2):
  dem=gaussian_filter(raw,sigma) if sigma else raw
  for width in (12,25,50,100):
   ok=((X-a[0])*d[0]+(Y-a[1])*d[1]>=-3)&((X-a[0])*d[0]+(Y-a[1])*d[1]<=np.linalg.norm(b-a)+3)&(np.abs((X-a[0])*s[0]+(Y-a[1])*s[1])*pix<=width)
   src=tuple(np.round(a-[x0,y0]).astype(int));dst=tuple(np.round(b-[x0,y0]).astype(int));A=dem[src[1],src[0]];B=dem[dst[1],dst[0]]
   def cost(kind,src,dst):
    start=dem[src[1],src[0]] if kind=="sill" else 0;H=[(start,src)];best={src:start};par={}
    while H:
     r,p=heapq.heappop(H)
     if r!=best[p]:continue
     if p==dst:break
     for dx,dy in [(i,j) for i in (-1,0,1) for j in (-1,0,1) if i or j]:
      x,y=p[0]+dx,p[1]+dy;h=(x,y)
      if x<0 or y<0 or y>=dem.shape[0] or x>=dem.shape[1] or not ok[y,x]:continue
      c=max(r,dem[y,x]) if kind=="sill" else r+max(0,dem[y,x]-dem[p[1],p[0]])
      if c<best.get(h,np.inf):best[h]=c;par[h]=p;heapq.heappush(H,(c,h))
    return best[dst]
   print(k1+k2,sigma,width,round(A,2),round(B,2),round(cost("sill",src,dst)-A,2),round(cost("ascent",src,dst),2))
run("A","B");run("B","C")


for k,p in P.items():
 print("point",k,round(val(p),2),"box5x5med/all", np.round(np.percentile([val(p+[i,j]) for i in [-2,-1,0,1,2] for j in [-2,-1,0,1,2]],[0,50,100]),2))
