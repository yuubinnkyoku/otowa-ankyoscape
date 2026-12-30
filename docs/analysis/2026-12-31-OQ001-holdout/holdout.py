"""Independent holdout, NOT a reconstructed river location. Python 3 standard library."""
import math
p,q=(1885,7900),(4019,5005); a,b=(35.722106,139.713342),(35.711880,139.726246)
k=math.cos(math.radians(a[0]))
def z(t):return complex(-t[1],-t[0])
def model(t):
    v=complex((b[1]-a[1])*k,b[0]-a[0])
    r=(z(t)-z(p))/(z(q)-z(p))*v
    return (a[0]+r.imag,a[1]+r.real/k),(a[0]+(t[0]-p[0])/(q[0]-p[0])*(b[0]-a[0]),a[1]+(t[1]-p[1])/(q[1]-p[1])*(b[1]-a[1]))
def dist(u,v):return 111195*math.hypot(u[0]-v[0],(u[1]-v[1])*k)
observed=(35.723930,139.713547);t=(1361,7936)
for name,pred in zip(["similarity","axis"],model(t)):
    print(name, "map estimate",*[round(v,6) for v in pred],"temple-POI residual metres",round(dist(pred,observed),1))
# Numeric sensitivity only to selecting one pixel position inside the 4-sided hall symbol.
for name,idx in [('similarity',0),('axis',1)]:
    vals=[dist(model((t[0]+dx,t[1]+dy))[idx],observed) for dx in [-15,0,15] for dy in [-15,0,15]]
    print(name, "9 pixel picks +/-15 in each old axis; residual range metres",round(min(vals),1),round(max(vals),1))
