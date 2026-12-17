import numpy as np, json
from scipy import ndimage
occ=np.load('/home/user/vhp/out/occ_5mm.npy'); fl=~occ
N=np.array(occ.shape); lo=np.array([-0.469,-0.384,0.0]); d=np.array([0.938,0.768,1.732])/N
A=[d[1]*d[2],d[0]*d[2],d[0]*d[1]]           # face area per axis
meta=json.load(open('/home/user/vhp/out/geom_meta.json'))
def ix(v,ax): return int(round((v*1e-3-lo[ax])/d[ax]))
lab,_=ndimage.label(fl); sizes=np.bincount(lab.ravel()); sizes[0]=0; main=sizes.argmax()
names=['RX_supply','RX_waste','imager_L','imager_R','pc_L','pc_R']
out={}
for k in names:
    b=meta['encl'][k]
    s=tuple(slice(ix(b[2*a],a),ix(b[2*a+1],a)) for a in range(3))
    inside=np.zeros(N,bool); inside[s]=True
    # fluid component inside the bbox that occupies the box centre region
    sub=np.zeros(N,bool); sub[s]=fl[s]
    l2,_=ndimage.label(sub)
    c=[ (s[a].start+s[a].stop)//2 for a in range(3)]
    # pick the largest interior component (centre may fall in solid)
    sz=np.bincount(l2.ravel()); sz[0]=0; cid=sz.argmax()
    interior = l2==cid
    outside = fl & ~inside
    tot=0.0; per={}
    for a in range(3):
        for sh in (1,-1):
            nb=np.roll(outside,sh,axis=a)
            m=interior&nb
            if sh==1: m[(slice(None),)*a+(0,)]=False
            else:     m[(slice(None),)*a+(-1,)]=False
            ar=m.sum()*A[a]
            if ar>0: per[f'{"xyz"[a]}{"+" if sh==-1 else "-"}']=round(ar*1e4,1)
            tot+=ar
    out[k]=dict(interior_cells=int(interior.sum()),open_area_cm2=round(tot*1e4,1),faces=per,
                connected=bool((lab[interior]==main).mean()>0.5))
    print(f'{k:11s} interior {interior.sum():8d} cells   open area {tot*1e4:8.1f} cm2   {per}')
json.dump(out,open('/home/user/vhp/out/openings_5mm.json','w'),indent=1)
