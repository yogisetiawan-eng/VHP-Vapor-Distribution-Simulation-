import numpy as np, json
from scipy import ndimage
occ=np.load('/home/user/vhp/out/occ_5mm.npy'); fl=~occ
N=np.array(occ.shape); lo=np.array([-0.469,-0.384,0.0]); d=np.array([0.938,0.768,1.732])/N
V=np.prod(d)
lab,n=ndimage.label(fl)
sz=np.bincount(lab.ravel()); sz[0]=0; main=sz.argmax()
order=np.argsort(sz)[::-1]
print(f'main region {sz[main]} cells = {sz[main]*V*1e3:.0f} L')
print('\nsealed pockets larger than 1 litre (5 mm grid, CAD as built):')
objs=ndimage.find_objects(lab)
rows=[]
for r in order[1:]:
    if sz[r]*V<1e-3: break
    s=objs[r-1]
    b=[round((s[a].start*d[a]+lo[a])*1e3) for a in range(3)]+[round((s[a].stop*d[a]+lo[a])*1e3) for a in range(3)]
    rows.append(dict(cells=int(sz[r]),litres=round(sz[r]*V*1e3,1),
        x=[b[0],b[3]],y=[b[1],b[4]],z=[b[2],b[5]]))
    print(f'  {sz[r]*V*1e3:7.1f} L   x {b[0]:5d}..{b[3]:5d}   y {b[1]:5d}..{b[4]:5d}   z {b[2]:5d}..{b[5]:5d} mm')
json.dump(rows,open('/home/user/vhp/out/pockets_5mm.json','w'),indent=1)
print('\ntotal sealed volume >1 L:',round(sum(r["litres"] for r in rows),1),'L')
