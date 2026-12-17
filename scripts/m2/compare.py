"""Compare M2 cases with the M1 baselines on a common metric.
Metric: mean ppm inside each enclosure interior / median ppm over open-chamber cells,
evaluated on the same snapshot time for every case."""
import numpy as np, json, sys, os
res='/home/user/vhp/results/'
cases=sys.argv[1:] or ['A0','A1']
T=int(os.environ.get('SNAP','900'))
hist=json.load(open(res+'A1/history.json'))
enc={k:np.array(v) for k,v in hist['encl_cells'].items()}
allenc=np.unique(np.concatenate(list(enc.values())))
rows={}
for c in cases:
    f=res+c+'/results.npz'
    if not os.path.exists(f): print('missing',c); continue
    d=np.load(f); key=f'ppm_{T}'
    if key not in d.files: print(c,'no',key,'has',[k for k in d.files if k.startswith("ppm")]); continue
    p=d[key].astype(np.float64)
    openmask=np.ones(len(p),bool); openmask[allenc]=False
    ref=np.median(p[openmask])
    r={k:float(p[v].mean()/ref) for k,v in enc.items()}
    r['_open_median_ppm']=float(ref)
    r['_open_frac_below_half']=float((p[openmask]<0.5*ref).mean())
    r['_chamber_mean_ppm']=float(p.mean())
    rows[c]=r
keys=[k for k in enc]
print(f'snapshot t={T}s   relative dose = mean ppm in box / median ppm in open chamber\n')
print(f'{"box":15s}'+''.join(f'{c:>9s}' for c in rows))
for k in sorted(keys,key=lambda k: rows[list(rows)[-1]][k]):
    print(f'{k:15s}'+''.join(f'{rows[c][k]:9.2f}' for c in rows))
print()
for m in ('_open_median_ppm','_chamber_mean_ppm','_open_frac_below_half'):
    print(f'{m:22s}'+''.join(f'{rows[c][m]:9.2f}' for c in rows))
json.dump(rows,open(f'/home/user/vhp/results/compare_{T}.json','w'),indent=1)
