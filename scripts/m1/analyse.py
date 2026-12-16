import json,sys,numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
R={}
for c in ('A0','A1'):
    R[c]=(np.load(f'/home/user/vhp/results/{c}/results.npz'),json.load(open(f'/home/user/vhp/results/{c}/history.json')))
summ={}
for c,(r,h) in R.items():
    CT=r['CT']; med=float(np.median(CT))
    summ[c]=dict(tdone=float(h.get('tdone',9000)),median=med,p5=float(np.percentile(CT,5)),p1=float(np.percentile(CT,1)),mn=float(CT.min()),
                 frac_lt50=float((CT<0.5*med).mean()),frac_lt20=float((CT<0.2*med).mean()),
                 cond_g=float(r['cond'].sum()*1e3),maxRS_med=float(np.median(r['maxRS'])))
    print(c,summ[c])
# spot table
rows=[]
for c,(r,h) in R.items():
    CT=r['CT']; med=np.median(CT)
    for k,ci in h['probe_cell'].items():
        rows.append(dict(case=c,spot=k,CT=float(CT[ci]),rel=float(CT[ci]/med),t250=float(r['t250'][ci]) if np.isfinite(r['t250'][ci]) else None,maxRS=float(r['maxRS'][ci])))
# enclosure medians
enc={}
for c,(r,h) in R.items():
    CT=r['CT']; med=np.median(CT)
    for nm,cells in h['encl_cells'].items():
        cells=np.array(cells)
        if len(cells)==0: continue
        enc.setdefault(nm,{})[c]=dict(med=float(np.median(CT[cells])/med),p5=float(np.percentile(CT[cells],5)/med),mn=float(CT[cells].min()/med),
                                      rs=float(np.median(r['maxRS'][cells])),nofilm=float((r['condt'][cells]==0).mean()))
json.dump(dict(summary=summ,spots=rows,enclosures=enc),open('/home/user/vhp/results/analysis.json','w'),indent=1)
# ---- figure 1: sensor curves
fig,ax=plt.subplots(1,3,figsize=(15,4))
for c,(r,h) in R.items():
    H=np.array(h['hist']); lab={'A0':'fans off','A1':'fans recirculating'}[c]
    ax[0].plot(H[:,0]/60,H[:,1],label=lab); ax[1].plot(H[:,0]/60,H[:,2]*100,label=lab); ax[2].plot(H[:,0]/60,H[:,6]*1e3,label=lab)
for a,t,y in zip(ax,['H2O2 at the Puroxia return','Relative humidity','Liquid deposited on surfaces'],['ppm','% RH','g']):
    a.set_title(t); a.set_xlabel('minutes'); a.set_ylabel(y); a.grid(alpha=.3); a.legend()
plt.tight_layout(); plt.savefig('/home/user/vhp/results/curves.png',dpi=110)
# ---- figure 2: CT maps (vertical slices) 
fl=np.load('/home/user/vhp/out/fluid.npy'); N=fl.shape
fig,axs=plt.subplots(2,3,figsize=(15,9))
for i,(c,(r,h)) in enumerate(R.items()):
    CT=r['CT']; gi=r['gi']; med=np.median(CT)
    g=np.full(N,np.nan); g[gi[:,0],gi[:,1],gi[:,2]]=CT/med
    for j,(ax_,sl,ttl) in enumerate([(axs[i,0],(slice(None),N[1]//2,slice(None)),'vertical slice, mid depth'),
                                     (axs[i,1],(slice(None),slice(None),int(0.33*N[2])),'horizontal slice, z=0.57 m'),
                                     (axs[i,2],(slice(None),slice(None),int(0.80*N[2])),'horizontal slice, z=1.39 m')]):
        im=ax_.imshow(np.rot90(g[sl]) if j==0 else g[sl].T,vmin=0,vmax=1.4,cmap='viridis',origin='lower' if j else 'upper',aspect='equal')
        ax_.set_title(f"{'fans off' if c=='A0' else 'fans on'}: {ttl}"); ax_.axis('off')
fig.colorbar(im,ax=axs,shrink=.6,label='exposure dose / chamber median')
plt.savefig('/home/user/vhp/results/maps.png',dpi=110)
print('figures written')
