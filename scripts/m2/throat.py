"""Flux through the throat of each RX compartment: faces crossing the full bbox surface."""
import numpy as np, json, sys
sys.path.insert(0,'/home/user/vhp/scripts')
from foamio import *
case,tdir=sys.argv[1],sys.argv[2]
P=case+'/constant/polyMesh/'
own=read_labels(P+'owner'); nei=read_labels(P+'neighbour')
phi,_=read_field(f'{case}/{tdir}/phi'); U,_=read_field(f'{case}/{tdir}/U',3)
nI=len(nei); o=own[:nI]; n=nei; f=phi[:nI]
fl=np.load('/home/user/vhp/out/fluid.npy'); N=fl.shape
g=np.nonzero(fl.transpose(2,1,0).ravel())[0]
gi=np.stack([g%N[0],(g//N[0])%N[1],g//(N[0]*N[1])],1)
lo=np.array([-0.469,-0.384,0.0]); d=np.array([0.938,0.768,1.732])/np.array(N)
xc=lo+(gi+0.5)*d
meta=json.load(open('/home/user/vhp/out/geom_meta.json'))
for k in ('RX_supply','RX_waste'):
    b=np.array(meta['encl'][k])*1e-3
    m=np.all((xc>=b[[0,2,4]])&(xc<=b[[1,3,5]]),axis=1)
    cross=m[o]^m[n]
    sgn=np.where(m[n],1.0,-1.0)[cross]; q=f[cross]*sgn
    vol=m.sum()*np.prod(d)
    print(f'{k:11s} vol {vol*1e3:5.0f} L  throat faces {cross.sum():4d}  net {q.sum()*3600:8.3f}  '
          f'gross-in {q[q>0].sum()*3600:8.3f} m3/h  -> {q[q>0].sum()*3600/vol:6.2f} ACH   '
          f'max |U| inside {np.abs(U[m]).max():.3f} m/s')
