import urllib.request, math, functools, statistics, hashlib
R=6371008.8; N=256*2**15
@functools.cache
def tile(x,y):
 url=f'https://cyberjapandata.gsi.go.jp/xyz/dem5a/15/{x}/{y}.txt'
 raw=urllib.request.urlopen(url,timeout=25).read()
 print('tile',x,y,hashlib.sha256(raw).hexdigest())
 return [[float(p) if p!='e' else float('nan') for p in row.split(',')] for row in raw.decode().strip().splitlines()]
def elev(lat,lon):
 i=int((lon+180)/360*N); j=int((1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*N)
 return tile(i//256,j//256)[j%256][i%256]
for j in range(21):
 lat=35.711+j*0.00025; anc=139.7325-0.0002*min(10,j)-0.00015*max(0,j-10)
 z=[elev(lat,anc+d/(math.cos(math.radians(lat))*math.pi*R/180)) for d in range(-700,705,5)]
 def first(a,q,s):
  for d in range(5,701,5):
   v=a[140+s*(d//5-1)]; w=a[140+s*d//5]
   if v<q<=w: return d-5+5*(q-v)/(w-v)
 def stats(a,low,high):
  out=[]
  for s in [-1,1]:
   a0,a1=first(a,low,s),first(a,high,s)
   if a0 is None or a1 is None: out.append(None); continue
   out.append([round(a0,1),round(a1,1),round(a1-a0,1),round(100*(high-low)/(a1-a0),1)])
  return out
 sf=[statistics.median(z[max(0,i-2):i+3]) for i in range(len(z))]
 def contiguous(arr,s):
  b=arr[140:] if s==1 else arr[140::-1]
  for i in range(1,len(b)-2):
   if b[i-1]<20<=min(b[i:i+3]):
    hi=5*(i-1+(20-b[i-1])/(b[i]-b[i-1]))
    for j in range(i,0,-1):
     if b[j-1]<12<=b[j]:
      lo=5*(j-1+(12-b[j-1])/(b[j]-b[j-1]))
      return round(hi-lo,1)
 raw=stats(z,12,20); med=stats(sf,12,20);
 print(f'{lat:.5f}',f'{anc:.5f}',z[140],raw[0][2] if raw[0] else None,raw[1][2] if raw[1] else None,med[0][2] if med[0] else None,med[1][2] if med[1] else None,contiguous(sf,-1),contiguous(sf,1))
