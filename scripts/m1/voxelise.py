"""Surface voxelisation of the obstacle STL onto the 10 mm M1 grid -> out/occ_raw.npy (True = solid).
Thin-walled boxes become hollow shells; their interiors stay air."""
import numpy as np, trimesh, sys
stl=sys.argv[1]
lo=np.array([-0.469,-0.384,0.0]); L=np.array([0.938,0.768,1.732]); N=np.round(L/0.01).astype(int); d=L/N
m=trimesh.load(stl)
tri=m.triangles  # (n,3,3)
occ=np.zeros(N,bool)
step=0.003
def mark(p):
    i=np.floor((p-lo)/d).astype(int); ok=np.all((i>=0)&(i<N),1); i=i[ok]; occ[i[:,0],i[:,1],i[:,2]]=True
mark(tri.reshape(-1,3))
e=np.max(np.linalg.norm(tri-np.roll(tri,1,axis=1),axis=2),1)
ns=np.ceil(e/step).astype(int)
for n in np.unique(ns):
    if n<=1: continue
    T=tri[ns==n]
    a,b=np.meshgrid(np.arange(n+1),np.arange(n+1)); k=(a+b)<=n; u=a[k]/n; v=b[k]/n; w=1-u-v
    for s in range(0,len(T),20000):
        t=T[s:s+20000]
        P=t[:,0,None,:]*w[None,:,None]+t[:,1,None,:]*u[None,:,None]+t[:,2,None,:]*v[None,:,None]
        mark(P.reshape(-1,3))
print('grid',N,'solid cells',occ.sum(),'air',(~occ).sum())
np.save('out/occ_raw.npy',occ)
