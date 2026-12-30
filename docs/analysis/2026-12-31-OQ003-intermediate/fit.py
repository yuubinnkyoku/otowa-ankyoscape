import numpy as np
p=np.array([[393,731],[504,1007],[276,772],[499,692],[610,970],[669,869]],float)
q=np.array([[588,608],[727,784],[515,675],[654,551],[810,725],[824,635]],float)
def fit(ids):
 # full affine
 h=np.c_[p,np.ones(len(p))]
 return np.linalg.lstsq(h[ids],q[ids],rcond=None)[0]
ids=list(range(len(p))); T=fit(ids)
print(np.c_[p,np.ones(len(p))]@T-q)
for j in ids:
 ix=[i for i in ids if i!=j]
 print(j,np.r_[p[j],1]@fit(ix)-q[j])
for xy in [[413,901],[390,884],[435,917]]:
 coords=np.r_[xy,1]@T
 print(xy,coords,'target zif',coords*np.array([1650/1200,1730/1258])+[4400,8150],'target inset',coords*np.array([1650/1200,1730/1258])+[-640,-730])
def target(x,y,T=T):
 z=(np.array([x,y,1])@T)*np.array([1650/1200,1730/1258])+[-640,-730]
 return tuple(z.round().astype(int))
cor=[target(*x) for x in [(390,884),(435,884),(435,917),(390,917)]]
print('corners',cor)
err=np.linalg.norm(np.c_[p,np.ones(len(p))]@T-q,axis=1); loo=[np.linalg.norm(np.r_[p[i],1]@fit([j for j in ids if j!=i])-q[i]) for i in ids]
print('rms',np.sqrt(np.mean(err**2)),'loo-rms',np.sqrt(np.mean(np.array(loo)**2)),'loo-max',max(loo))
for sel in [[0,1,2],[0,2,3,5],[0,1,3,4],[0,1,3,4,5]]:
 print('selected',sel,'inset',target(413,901,fit(sel)))
