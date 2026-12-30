"""2 control points: sensitivity illustration only, not georeferencing validation."""
import math
def z(x,y): return complex(-y,-x)  # pixel axes after 90° clockwise, north up
p=(1885,7900); q=(4019,5005); t=(2114,5246)
a=(35.722106,139.713342); b=(35.711880,139.726246)
lat,lon=a
scale=math.cos(math.radians(lat))
v=complex((b[1]-lon)*scale,b[0]-lat)
r=(z(*t)-z(*p))/(z(*q)-z(*p))*v
sim=(lat+r.imag,lon+r.real/scale)
axis=(lat+(t[0]-p[0])/(q[0]-p[0])*(b[0]-lat),lon+(t[1]-p[1])/(q[1]-p[1])*(b[1]-lon))
diff=111195*math.hypot(sim[0]-axis[0],(sim[1]-axis[1])*scale)
print(f"similarity diagnostic {sim[0]:.6f} {sim[1]:.6f}")
print(f"axis scale diagnostic {axis[0]:.6f} {axis[1]:.6f}")
print(f"separation {diff:.1f} m (neither is a validated coordinate)")
