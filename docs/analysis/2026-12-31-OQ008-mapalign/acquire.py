import math, pathlib, concurrent.futures, urllib.request,hashlib,sys
from PIL import Image,ImageDraw
from io import BytesIO
def xy(lat,lon,z=17):
 n=2**z*256
 return (lon+180)/360*n,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)*n/2
z=17; x0,y0=map(lambda k:int(k)//256,xy(35.7173,139.7298)); x1,y1=map(lambda k:int(k)//256,xy(35.7118,139.7405))
print(x0,y0,x1,y1)
def go(o):
 layer,url,x,y=o
 raw=urllib.request.urlopen(url.format(z=z,x=x,y=y),timeout=25).read()
 p=pathlib.Path(f'{layer}_{z}_{x}_{y}.png');p.write_bytes(raw); im=Image.open(BytesIO(raw)).convert('RGB');return layer,x,y,im
layers={'old':'https://boiledorange73.sakura.ne.jp/ws/tile/Tokyo5000-900913/{z}/{x}/{y}.png','now':'https://cyberjapandata.gsi.go.jp/xyz/std/{z}/{x}/{y}.png'}
ims={L:Image.new('RGB',((x1-x0+1)*256,(y1-y0+1)*256)) for L in layers}
for L,x,y,im in concurrent.futures.ThreadPoolExecutor(8).map(go,[(L,u,x,y) for L,u in layers.items() for x in range(x0,x1+1) for y in range(y0,y1+1)]):ims[L].paste(im,((x-x0)*256,(y-y0)*256))
for L,i in ims.items():
 i.save(f'{L}.png')
 for dx in range(0,i.width,100):ImageDraw.Draw(i).text((dx,10),str(dx),fill='red')
 xy0=xy(35.71478732582174,139.7354095056653); a,b=(int(xy0[0]-x0*256),int(xy0[1]-y0*256)); print(L,i.size,a,b);ImageDraw.Draw(i).ellipse((a-9,b-9,a+9,b+9),outline='magenta',width=2);i.save(f'{L}_mark.png')
