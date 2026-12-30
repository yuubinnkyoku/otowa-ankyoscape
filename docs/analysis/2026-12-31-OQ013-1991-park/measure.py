"""Pixel measurements selected from the official 1991 drawing, not survey data."""
from decimal import Decimal as D
scale=D(1542-1239)/10
x0,x1,y0,y1=499,689,827,1018
cx=D(x0+x1)/2;cy=D(y0+y1)/2
print("px/m",scale)
print("landscape frame m",round(D(x1-x0)/scale,2),round(D(y1-y0)/scale,2))
print("center inset m",round((cx-405)/scale,2),round((1052-cy)/scale,2))
old=sum(map(D,["74.45","149.31","288.33","71.99"]))
new=D("122.27")+D("122.49")-D("37.47")-D("39.31")
assert old==D("584.08") and new==D("167.98")
print("old/new m2",old,new)
