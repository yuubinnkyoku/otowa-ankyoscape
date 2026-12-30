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
from scipy.ndimage import gaussian_filter1d
for lat in [35.716053,35.715750,35.715331,35.715000,35.714700,35.714400]:
 lons=np.linspace(139.7295,139.7345,151); zz=np.array([val(xy(lat,l)) for l in lons])
 h=gaussian_filter1d(zz,4) # 4 samples at 3.0 m = 12 m along cross section only
 q=np.argmax(h);print(lat,round(lons[q],6),round(h[q],2),"W/E diff", round(h[q]-h[0],2), round(h[q]-h[-1],2))
 print("samples",np.round(h[::15],1).tolist())
 mask=h>=h[q]-.5; q0=q1=q
 while q0>0 and mask[q0-1]:q0-=1
 while q1<len(h)-1 and mask[q1+1]:q1+=1
 print("crest-band0.5",round(lons[q0],6),round(lons[q1],6))


for smooth in (0,2,4,6):
 intervals=[]; peaks=[]
 for lat in [35.716053,35.715750,35.715331,35.715000,35.714700,35.714400]:
  lons=np.linspace(139.7295,139.7345,151)
  h=np.array([val(xy(lat,l)) for l in lons]); h=gaussian_filter1d(h,smooth) if smooth else h
  q=np.argmax(h); q0=q1=q
  while q0>0 and h[q0-1]>=h[q]-.5:q0-=1
  while q1<len(h)-1 and h[q1+1]>=h[q]-.5:q1+=1
  intervals.append((lons[q0],lons[q1]));peaks.append(float(lons[q]))
 print(smooth,peaks, [round(max(i[0] for i in intervals),6),round(min(i[1] for i in intervals),6)])
