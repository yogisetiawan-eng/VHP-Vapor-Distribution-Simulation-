"""Export one case (single snapshot) for the solution presentation.
Usage: export_sol.py <caseDir> <flowTimeDir> <resultsDir> <webOutDir> [snapKey]
vol.bin  uint8: relative dose * 125 (1.00 -> 125), 255 = solid
stream.bin: float32 speeds, then int16 xyz in mm
"""
import sys, os, json, numpy as np
sys.path.insert(0,'/home/user/vhp/scripts')
from foamio import read_field

def gz(path, raw):
    """Write raw bytes as path + '.gz' (the web viewer unpacks them; Pages does not compress .bin)."""
    import gzip
    with open(path + '.gz', 'wb') as fh, gzip.GzipFile(fileobj=fh, mode='wb', mtime=0) as g:
        g.write(raw)
case,tdir,res,web = sys.argv[1:5]
snap = sys.argv[5] if len(sys.argv)>5 else 'ppm_900'
os.makedirs(web,exist_ok=True)
fl=np.load(os.environ.get('FLUID','/home/user/vhp/out/fluid.npy')); N=np.array(fl.shape)
lo=np.array([-0.469,-0.384,0.0]); L=np.array([0.938,0.768,1.732]); d=L/N
gidx=np.nonzero(fl.transpose(2,1,0).ravel())[0]
gi=np.stack([gidx%N[0],(gidx//N[0])%N[1],gidx//(N[0]*N[1])],1)
xc=lo+(gi+0.5)*d
meta=json.load(open('/home/user/vhp/out/geom_meta.json'))
inbox=np.zeros(len(gi),bool)
for b in meta['encl'].values():
    b=np.array(b)*1e-3; inbox|=np.all((xc>=b[[0,2,4]])&(xc<=b[[1,3,5]]),1)
p=np.load(res+'/results.npz')[snap].astype(np.float64)
med=float(np.median(p[~inbox]))
rel=p/max(med,1e-9)
f=2; M=-(-N//f)
def coarse(v):
    s=np.zeros(M.prod()); c=np.zeros(M.prod())
    j=gi//f; k=j[:,0]+M[0]*(j[:,1]+M[1]*j[:,2])
    np.add.at(s,k,v); np.add.at(c,k,1)
    out=np.full(M.prod(),np.nan); ok=c>=2; out[ok]=s[ok]/c[ok]; return out
r=coarse(rel)
vol=np.where(np.isnan(r),255,np.clip(np.round(r*125),0,250)).astype(np.uint8)
vol.tofile(web+'/vol.bin')
U,_=read_field(f'{case}/{tdir}/U',3)
G=np.zeros((*N,3),np.float32); G[gi[:,0],gi[:,1],gi[:,2]]=U
def vel(q):
    i=np.floor((q-lo)/d-0.5).astype(int); t=(q-lo)/d-0.5-i; v=np.zeros((len(q),3))
    for dx in (0,1):
        for dy in (0,1):
            for dz in (0,1):
                ii=np.clip(i+[dx,dy,dz],0,N-1)
                w=(t[:,0] if dx else 1-t[:,0])*(t[:,1] if dy else 1-t[:,1])*(t[:,2] if dz else 1-t[:,2])
                v+=w[:,None]*G[ii[:,0],ii[:,1],ii[:,2]]
    return v
def inside(q):
    i=np.floor((q-lo)/d).astype(int); ok=np.all((i>=0)&(i<N),1)
    r=np.zeros(len(q),bool); r[ok]=fl[i[ok,0],i[ok,1],i[ok,2]]; return r
rng=np.random.default_rng(1); speed=np.linalg.norm(U,axis=1)
w=(speed+speed.mean()); cand=rng.choice(len(gi),700,replace=False,p=w/w.sum())
seeds=np.vstack([xc[cand], np.array([-0.348,-0.375,0.140])+rng.normal(0,0.012,(40,3))*[1,.2,1]])
lines=[]
for direction in (1,-1):
    q=seeds.copy(); alive=inside(q); pts=[q.copy()]
    for _ in range(420):
        v=vel(q); s=np.linalg.norm(v,axis=1)+1e-9
        h=0.006/s[:,None]*direction
        q=np.where(alive[:,None],q+h*vel(q+0.5*h*v),q)
        alive&=inside(q)&(s>1e-4)
        pts.append(np.where(alive[:,None],q,np.nan))
    P=np.stack(pts,1)
    if direction==-1: P=P[:,::-1]
    lines.append(P)
P=np.concatenate([lines[1][:,:-1],lines[0]],1)
op=[];osp=[];offs=[0]
for k in range(len(P)):
    q=P[k][~np.isnan(P[k][:,0])]
    if len(q)<15: continue
    q=q[::2]; op.append(q); osp.append(np.linalg.norm(vel(q),axis=1)); offs.append(offs[-1]+len(q))
pts=(np.concatenate(op)*1000).astype(np.int16); spd=np.concatenate(osp).astype(np.float32)
gz(web+'/stream.bin',spd.tobytes()+pts.tobytes())
boxes=[]
for k,b in meta['encl'].items():
    bb=np.array(b)*1e-3
    m=np.all((xc>=bb[[0,2,4]])&(xc<=bb[[1,3,5]]),1)
    boxes.append(dict(name=k,bbox_mm=[float(x) for x in b],dose=round(float(rel[m].mean()),3),
                      vol_L=round(float(m.sum()*np.prod(d)*1e3),1)))
json.dump(dict(boxes=boxes,grid=M.tolist(),cell_mm=(d*f*1000).round(3).tolist(),lo_mm=(lo*1000).tolist(),
    open_median_ppm=med,snapshot=snap,stream_offsets=offs,stream_npts=int(len(pts)),
    speed_p95=float(np.percentile(speed,95)),speed_max=float(speed.max())),open(web+'/meta.json','w'))
print(case,'median',round(med,1),'ppm  lines',len(offs)-1,'pts',len(pts),'speed p95',round(float(np.percentile(speed,95)),3))
