import numpy as np, json
from scipy import ndimage
occ=np.load('/home/user/vhp/out/occ_5mm.npy')
N=np.array(occ.shape); lo=np.array([-0.469,-0.384,0.0]); d=np.array([0.938,0.768,1.732])/N
meta=json.load(open('/home/user/vhp/out/geom_meta.json'))
def idx(v,ax): return int(round((v*1e-3-lo[ax])/d[ax]))
lab,n=ndimage.label(~occ)
sizes=np.bincount(lab.ravel()); sizes[0]=0; main=sizes.argmax()
print('5mm: regions',n,'main cells',sizes[main],'of fluid',(~occ).sum())
for k,b in meta['encl'].items():
    s=(slice(idx(b[0],0),idx(b[1],0)),slice(idx(b[2],1),idx(b[3],1)),slice(idx(b[4],2),idx(b[5],2)))
    l=lab[s]; ids,cnt=np.unique(l[l>0],return_counts=True)
    fm=cnt[ids==main].sum()/max(cnt.sum(),1)
    print(f'{k:14s} frac connected to main {fm:.3f}   own-largest {cnt.max() if len(cnt) else 0}')
