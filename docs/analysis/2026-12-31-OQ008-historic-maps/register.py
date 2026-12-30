import csv,numpy as np
z=np.loadtxt('ties.csv',delimiter=',',skiprows=1); u=z[:,1:3]; v=z[:,3:5]; A=np.c_[u,np.ones(len(u))]; m=np.linalg.lstsq(A,v,rcond=None)[0]
print('fit',m)
for i in range(len(A)):
 k=np.arange(len(A))!=i
 dx=A[i]@np.linalg.lstsq(A[k],v[k],rcond=None)[0]-v[i]
 print(i+1,'LOO',dx.round(2),'norm',round(np.linalg.norm(dx),2))
for u in ((630,357),(627,432)):
 w=np.r_[u,1]@m
 print('target', u,w,'orig',np.array([5500,6350])+2.5*w)
print('rms fit in 1907 display px',np.mean(np.sum((A@m-v)**2,axis=1))**.5)
errs=[]
for i in range(len(A)):
 k=np.arange(len(A))!=i
 errs.append(np.linalg.norm(A[i]@np.linalg.lstsq(A[k],v[k],rcond=None)[0]-v[i]))
print('loo rms,max in 1907 display px',np.mean(np.square(errs))**.5,max(errs))
