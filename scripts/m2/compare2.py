"""Compare cases on relative dose, computing enclosure membership geometrically
from each case's own cell centres (works when the mesh differs between cases)."""
import numpy as np, json, sys, os
res='/home/user/vhp/results/'; T=int(os.environ.get('SNAP','900'))
meta=json.load(open('/home/user/vhp/out/geom_meta.json'))
cases=sys.argv[1:]
rows={}
for c in cases:
    f=res+c+'/results.npz'
    if not os.path.exists(f): print('missing',c); continue
    d=np.load(f); key=f'ppm_{T}'
    if key not in d.files: print(c,'no',key,d.files); continue
    p=d[key].astype(np.float64); xc=d['xc']
    inany=np.zeros(len(p),bool); sets={}
    for k,b in meta['encl'].items():
        b=np.array(b)*1e-3
        m=np.all((xc>=b[[0,2,4]])&(xc<=b[[1,3,5]]),1); sets[k]=m; inany|=m
    ref=np.median(p[~inany])
    r={k:float(p[m].mean()/ref) for k,m in sets.items()}
    r['_open_median_ppm']=float(ref)
    r['_open_frac_below_half']=float((p[~inany]<0.5*ref).mean())
    rows[c]=r
ks=list(meta['encl'])
last=list(rows)[-1]
print(f'snapshot t={T}s   relative dose = mean ppm in box / median ppm in open chamber\n')
print(f'{"box":15s}'+''.join(f'{c:>9s}' for c in rows))
for k in sorted(ks,key=lambda k: rows[last][k]):
    print(f'{k:15s}'+''.join(f'{rows[c][k]:9.2f}' for c in rows))
print()
for m in ('_open_median_ppm','_open_frac_below_half'):
    print(f'{m:22s}'+''.join(f'{rows[c][m]:9.2f}' for c in rows))
json.dump(rows,open(f'{res}compare2_{T}.json','w'),indent=1)
