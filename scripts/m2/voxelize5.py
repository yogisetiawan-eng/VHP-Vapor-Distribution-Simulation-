import trimesh, numpy as np, json
m=trimesh.load('/home/user/vhp/out/obstacles_mm2m.stl')
X0,X1,Y0,Y1,Z0,Z1=-0.469,0.469,-0.384,0.384,0.0,1.732
N=np.array([188,154,348]); lo=np.array([X0,Y0,Z0]); d=(np.array([X1,Y1,Z1])-lo)/N
print('cell',d, 'area m2',m.area)
occ=np.zeros(N,bool)
tri=m.triangles; area=m.area_faces
h=d.min()/3
n=np.ceil(area/(h*h)).astype(int)+1
print('samples',n.sum())
rng=np.random.default_rng(0)
def mark(p):
    idx=np.floor((p-lo)/d).astype(int)
    ok=np.all((idx>=0)&(idx<N),axis=1); idx=idx[ok]
    occ[idx[:,0],idx[:,1],idx[:,2]]=True
mark(m.vertices)
# chunked sampling
rep=np.repeat(np.arange(len(tri)),n)
for s in range(0,len(rep),5_000_000):
    r=rep[s:s+5_000_000]; u=rng.random((len(r),2)); f=u.sum(1)>1; u[f]=1-u[f]
    t=tri[r]; p=t[:,0]+u[:,0:1]*(t[:,1]-t[:,0])+u[:,1:2]*(t[:,2]-t[:,0]); mark(p)
# also edge midpoints of long edges handled by sampling
np.save('/home/user/vhp/out/occ_5mm.npy',occ)
print('solid voxels',occ.sum(),occ.mean())
