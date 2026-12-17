"""Carve one feed duct per imager: intake low in the side gap (rich vapour),
up the side channel, across the top gap, down the rear gap, into the box."""
import numpy as np
fl=np.load('/home/user/vhp/out/fluid.npy').copy(); N=np.array(fl.shape)
lo=np.array([-0.469,-0.384,0.0]); d=np.array([0.938,0.768,1.732])/N
def sl(b):
    b=np.array(b,float); i0=np.maximum(0,np.round((b[[0,2,4]]-lo)/d).astype(int))
    i1=np.minimum(N,np.round((b[[1,3,5]]-lo)/d).astype(int))
    return tuple(slice(a,c) for a,c in zip(i0,i1))
def solid(b): fl[sl(b)]=0
def air(b):   fl[sl(b)]=1
ZINS={-1:0.78, 1:0.55}   # intake height in each side channel
ZTOP0,ZTOP1=1.625,1.656   # top-gap run
ZJ0,ZJ1=1.50,1.56         # run into the box
YEND=0.05                 # how deep the duct reaches inside the imager
for s in (-1,1):
    ZIN=ZINS[s]
    xr0,xr1=sorted((s*0.415,s*0.465))     # riser (in the side gap)
    xl0,xl1=sorted((s*0.20,s*0.26))       # leg down the rear gap / into the box
    xin=s*0.405                            # inner face of the riser
    # --- riser walls
    solid((min(xin,xin+s*0.01),max(xin,xin+s*0.01),-0.04,0.04,ZIN,ZTOP0))
    for ya,yb in ((-0.04,-0.03),(0.03,0.04)):
        solid((xr0,xr1,ya,yb,ZIN,ZTOP0))
    # --- top-gap run walls (from the riser inward to the leg)
    ta,tb=sorted((s*0.19,s*0.465))
    solid((ta,tb,-0.04,0.04,ZTOP0-0.01,ZTOP0))
    solid((ta,tb,-0.04,0.04,ZTOP1,ZTOP1+0.01))
    for ya,yb in ((-0.04,-0.03),(0.03,0.04)):
        solid((ta,tb,ya,yb,ZTOP0-0.01,ZTOP1+0.01))
    # --- rearward run in the top gap, over the leg
    for xa,xb in ((xl0-0.01,xl0),(xl1,xl1+0.01)):
        solid((xa,xb,-0.04,0.34,ZTOP0-0.01,ZTOP1+0.01))
    solid((xl0-0.01,xl1+0.01,0.03,0.34,ZTOP0-0.01,ZTOP0))
    solid((xl0-0.01,xl1+0.01,0.03,0.39,ZTOP1,ZTOP1+0.01))
    # --- leg down the rear gap
    for xa,xb in ((xl0-0.01,xl0),(xl1,xl1+0.01)):
        solid((xa,xb,0.325,0.384,ZJ0,ZTOP1))
        solid((xa,xb,YEND,0.325,ZJ0-0.01,ZJ1+0.01))
    solid((xl0,xl1,0.315,0.325,ZJ1,ZTOP1))        # no short circuit into the rear slot
    solid((xl0-0.01,xl1+0.01,0.325,0.384,ZJ0-0.01,ZJ0))   # floor of the leg
    solid((xl0-0.01,xl1+0.01,YEND,0.325,ZJ0-0.01,ZJ0))    # floor of the run into the box
    solid((xl0-0.01,xl1+0.01,YEND,0.325,ZJ1,ZJ1+0.01))    # roof of it
    # --- lumen
    air((xr0,xr1,-0.03,0.03,ZIN,ZTOP1))
    la,lb=sorted((s*0.20,s*0.465))
    air((la,lb,-0.03,0.03,ZTOP0,ZTOP1))
    air((xl0,xl1,-0.03,0.384,ZTOP0,ZTOP1))
    air((xl0,xl1,0.325,0.384,ZJ0,ZTOP1))
    air((xl0,xl1,YEND,0.384,ZJ0,ZJ1))
np.save('/home/user/vhp/out/fluid_duct.npy',fl)
a=np.load('/home/user/vhp/out/fluid.npy')
print('fluid before',a.sum(),'after',fl.sum(),'delta',fl.sum()-a.sum())
from scipy import ndimage
lab,n=ndimage.label(fl); sizes=np.bincount(lab.ravel())[1:]
print('components',n,'sizes',sorted(sizes)[-4:])
