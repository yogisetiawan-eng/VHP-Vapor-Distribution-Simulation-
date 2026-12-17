"""Frozen-flow VHP + water vapour transport for the IS FLO cycle (Milestone 1).
Usage: vhp_transport.py <caseDir> <timeDir> <outDir> [k_w m/s] [dt s]"""
import sys, os, json, time, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl, pyamg
sys.path.insert(0,'/home/user/vhp/scripts')
from foamio import *
case,tdir,outdir=sys.argv[1:4]; kw=float(sys.argv[4]) if len(sys.argv)>4 else 5e-4; dt=float(sys.argv[5]) if len(sys.argv)>5 else 2.0
E=os.environ.get
TEND=float(E('TEND',9000)); RHMAX=float(E('RHMAX',0.65)); RHON=float(E('RHON',0.63))
PPMMAX=float(E('PPMMAX',1000)); PPMON=float(E('PPMON',950))
QCOND=float(E('QCOND',0.7)); QDWELL=float(E('QDWELL',0.5)); TCOND=float(E('TCOND',3000))
FLUID=E('FLUID','/home/user/vhp/out/fluid.npy')
SNAPS=[int(v) for v in E('SNAPS','900,3000,6000,9000').split(',')]
print('params',dict(TEND=TEND,RHMAX=RHMAX,PPMMAX=PPMMAX,QCOND=QCOND,QDWELL=QDWELL,TCOND=TCOND,FLUID=FLUID),flush=True)
os.makedirs(outdir,exist_ok=True)
P=case+'/constant/polyMesh/'
own=read_labels(P+'owner'); nei=read_labels(P+'neighbour'); bnd=read_boundary(P+'boundary')
nI=len(nei); nC=own.max()+1
phi,phib=read_field(f'{case}/{tdir}/phi'); nut,_=read_field(f'{case}/{tdir}/nut')
fl=np.load(FLUID); N=fl.shape; gidx=np.nonzero(fl.transpose(2,1,0).ravel())[0]
gi=np.stack([gidx%N[0],(gidx//N[0])%N[1],gidx//(N[0]*N[1])],1)
lo=np.array([-0.469,-0.384,0.0]); dxyz=np.array([0.938,0.768,1.732])/np.array(N)
xc=lo+(gi+0.5)*dxyz
h=dxyz.mean(); A=h*h; V=np.prod(dxyz)
# ---------- physical constants (reference 25 C) ----------
TC=float(E('TC',25.0))        # chamber air temperature, degC
WFRAC=float(E('WFRAC',0.35))  # mass fraction H2O2 in the injected solution
PPM=1.39e-6           # kg/m3 per ppm H2O2
_T=TC+273.15; _T0=298.15; _R=8.314
# saturated water vapour density, Clausius-Clapeyron from the 25 C value (dHvap 44 kJ/mol),
# times T0/T for the ideal-gas density conversion
RHOW=0.02304*np.exp(-44000/_R*(1/_T-1/_T0))*(_T0/_T)
# effective H2O2 saturation partial pressure, same form with dHvap 51.6 kJ/mol
PEFF=120.0*np.exp(-51600/_R*(1/_T-1/_T0))
if TC!=25.0 or WFRAC!=0.35: print(f'T={TC} C  RHOW={RHOW:.5f} kg/m3  PEFF={PEFF:.1f} Pa  wfrac={WFRAC}',flush=True)
Dm={'h':1.5e-5,'w':2.5e-5}; Sct=0.7
rho_liq=1.13e3; wfrac=WFRAC   # kg/L basis below
def inj_rate(t):
    if t<TCOND: q=QCOND
    elif t<9000: q=QDWELL
    else: q=0.0
    m=q/60*1e-6*rho_liq  # q mL/min -> m3/s x kg/m3 = kg/s of solution
    return m*wfrac, m*(1-wfrac)
# ---------- boundary flux bookkeeping ----------
pf={}
for name,(sf,nf) in bnd.items():
    v=phib.get(name); fc=own[sf:sf+nf]
    if v is None: v=np.zeros(nf)
    elif np.ndim(v)==0 or len(v)==1: v=np.full(nf,float(np.ravel(v)[0]))
    pf[name]=(fc,v)
Qp=-pf['puroxiaIn'][1].sum()
# the recirculation loop may run either way: whichever of hepa/fanReturn has net inflow is the supply
_Qh=-pf['hepa'][1].sum(); _Qr=-pf['fanReturn'][1].sum()
SUP,RET=('hepa','fanReturn') if _Qh>=_Qr else ('fanReturn','hepa')
Qf=max(_Qh,_Qr)
print('recirculation supply patch',SUP,'return patch',RET,flush=True)
print('Q puroxia in',Qp,'out',pf['puroxiaOut'][1].sum(),'hepa in',Qf,'fanReturn out',pf['fanReturn'][1].sum(),flush=True)
def build(sp_):
    nutf=0.5*(nut[own[:nI]]+nut[nei])
    Dc=(Dm[sp_]+nutf/Sct)*A/h
    F=phi
    rows=[];cols=[];vals=[]
    o=own[:nI]; n=nei
    diag=np.full(nC,V/dt)
    np.add.at(diag,o,np.maximum(F,0)+Dc); np.add.at(diag,n,np.maximum(-F,0)+Dc)
    rows+= [o,n]; cols+=[n,o]; vals+=[-np.maximum(-F,0)-Dc, -np.maximum(F,0)-Dc]
    for name,(fc,v) in pf.items():
        np.add.at(diag,fc,np.maximum(v,0))           # outflow
        if name in ('walls','obstacles') and sp_=='h':
            np.add.at(diag,fc,kw*A)                    # wall decomposition sink
    rows.append(np.arange(nC)); cols.append(np.arange(nC)); vals.append(diag)
    M=sp.csr_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(nC,nC))
    return M
t0=time.time()
Ms={s:build(s) for s in 'hw'}
pre={s:pyamg.smoothed_aggregation_solver(Ms[s].tocsr(),symmetry='nonsymmetric').aspreconditioner(cycle='V') for s in 'hw'}
print('assembled',time.time()-t0,flush=True)
# ---------- probes ----------
meta=json.load(open('/home/user/vhp/out/geom_meta.json'))
probes={}
for i,x in enumerate((-0.30,0.0,0.30)):
  for j,y in enumerate((-0.25,0.0,0.25)):
    for k,z in enumerate((0.30,0.90,1.50)):
        probes[f'grid_x{i}y{j}z{k}']=np.array([x,y,z])
encl_cells={}
for nm,b in meta['encl'].items():
    b=np.array(b)*1e-3; inset=0.02
    m=np.all((xc>=b[[0,2,4]]+inset)&(xc<=b[[1,3,5]]-inset),axis=1); encl_cells[nm]=np.nonzero(m)[0]
    c=np.array([(b[0]+b[1])/2,(b[2]+b[3])/2,(b[4]+b[5])/2]); probes[f'{nm}_centre']=c
    for q,(sx,sy) in enumerate(((-1,-1),(1,-1),(-1,1),(1,1))):
        probes[f'{nm}_c{q}']=c+np.array([sx*((b[1]-b[0])/2-0.04),sy*((b[3]-b[2])/2-0.04),0])
probes['puroxia_sensor']=np.array([0.364,-0.37,1.522])
pc={}
for k,p in probes.items():
    d2=((xc-p)**2).sum(1); pc[k]=int(d2.argmin())
# ---------- state ----------
Ch=np.zeros(nC); Cw=np.full(nC,0.40*RHOW)
CT=np.zeros(nC); maxRS=np.zeros(nC); t250=np.full(nC,np.nan); cond=np.zeros(nC); condt=np.zeros(nC)
fin,_=pf['puroxiaIn'][0],None; fo,vo=pf['puroxiaOut']; fr,vr=pf[RET]; fh,vh=pf[SUP]; fi,vi=pf['puroxiaIn']
inj_on=True; hist=[]; snaps={}
HCOLS=None
nsteps=int(round(TEND/dt))
for it in range(1,nsteps+1):
    t=it*dt
    so=lambda C: (C[fo]*vo).sum()/vo.sum() if vo.sum()>0 else C[fo].mean()
    Chs,Cws=so(Ch),so(Cw)
    ppm_s=Chs/PPM; rh_s=Cws/RHOW
    if inj_on and (rh_s>RHMAX or ppm_s>PPMMAX): inj_on=False
    elif (not inj_on) and rh_s<RHON and ppm_s<PPMON: inj_on=True
    mh,mw=inj_rate(t) if inj_on else (0.0,0.0)
    out=[]
    for s,C,m in (('h',Ch,mh),('w',Cw,mw)):
        b=V/dt*C
        cin=so(C)+m/Qp
        np.add.at(b,fi,-vi*cin)
        if Qf>0:
            cr=(C[fr]*vr).sum()/vr.sum(); np.add.at(b,fh,-vh*cr)
        x,info=spl.bicgstab(Ms[s],b,x0=C,rtol=1e-6,atol=1e-16,M=pre[s],maxiter=200)
        assert info==0, (s,info)
        out.append(np.maximum(x,0))
    Ch,Cw=out
    RS=Cw/RHOW+Ch/PPM*101325e-6/PEFF
    over=RS>1
    if over.any():
        s=1/RS[over]; dh=Ch[over]*(1-s); dw=Cw[over]*(1-s)
        Ch[over]-=dh; Cw[over]-=dw; cond[over]+=(dh+dw)*V; condt[over]+=dt; RS[over]=1
    ppm=Ch/PPM
    CT+=ppm*dt/60; maxRS=np.maximum(maxRS,RS)
    new=np.isnan(t250)&(ppm>=250); t250[new]=t
    if it%max(1,int(30/dt))==0:
        if HCOLS is None: HCOLS=['t','sensor_ppm','sensor_RH','inj_on','H2O2_gas_kg','water_gas_kg','condensed_kg']+[f'ppm:{k}' for k in pc]+[f'RS:{k}' for k in pc]
        hist.append([t,float(ppm_s),float(rh_s),float(inj_on),float(Ch.sum()*V),float(Cw.sum()*V),float(cond.sum())]+[float(ppm[c]) for c in pc.values()]+[float(RS[c]) for c in pc.values()])
    if it%int(600/dt)==0:
        print(f't={t:.0f}s sensor {ppm_s:.0f} ppm RH {rh_s*100:.1f}% inj {inj_on} mean {ppm.mean():.0f} ppm min {ppm.min():.0f} condensed {cond.sum()*1e3:.1f} g wall {time.time()-t0:.0f}s',flush=True)
    if abs(t-round(t/300)*300)<dt/2 and int(round(t)) in SNAPS: snaps[int(round(t))]=ppm.astype(np.float32)
    if it%int(1800/dt)==0 or it==nsteps:
        np.savez_compressed(outdir+'/results.npz',CT=CT,maxRS=maxRS,t250=t250,cond=cond,condt=condt,xc=xc,gi=gi,tdone=t,**{f'ppm_{k}':v for k,v in snaps.items()})
        json.dump(dict(cols=HCOLS,hist=hist,probes={k:list(map(float,probes[k])) for k in probes},probe_cell=pc,encl_cells={k:v.tolist() for k,v in encl_cells.items()},kw=kw,dt=dt,tdone=t),open(outdir+'/history.json','w'))
        print('  checkpoint saved',flush=True)
np.savez_compressed(outdir+'/results.npz',CT=CT,maxRS=maxRS,t250=t250,cond=cond,condt=condt,xc=xc,gi=gi,**{f'ppm_{k}':v for k,v in snaps.items()})
json.dump(dict(cols=['t','sensor_ppm','sensor_RH','inj_on','H2O2_gas_kg','water_gas_kg','condensed_kg']+[f'ppm:{k}' for k in pc]+[f'RS:{k}' for k in pc],hist=hist,probes={k:list(map(float,probes[k])) for k in probes},probe_cell=pc,encl_cells={k:v.tolist() for k,v in encl_cells.items()},kw=kw,dt=dt),open(outdir+'/history.json','w'))
print('done',time.time()-t0)
