import numpy as np, json
from scipy import ndimage
occ=np.load('/home/user/vhp/out/occ_raw.npy')
N=np.array(occ.shape); lo=np.array([-0.469,-0.384,0.0]); d=np.array([0.938,0.768,1.732])/N
def rng(a,b,ax): 
    i0=int(np.floor((a-lo[ax])/d[ax])); i1=int(np.ceil((b-lo[ax])/d[ax])); return slice(max(i0,0),min(i1,N[ax]))
def carve(x,y,z):
    occ[rng(*x,0),rng(*y,1),rng(*z,2)]=False
mm=1e-3
boxes={'imager_L':(-400,-5,-249,325,1253,1620),'imager_R':(7,400,-249,324,1253,1620),
       'pc_R':(44,334,-368,-273,1253,1553),'pc_L':(-335,-45,-368,-273,1253,1553)}
vents=[]
for k,(x0,x1,y0,y1,z0,z1) in boxes.items():
    xc=(x0+x1)/2
    if k.startswith('imager'):
        v=[((xc-50)*mm,(xc+50)*mm,(y0-10)*mm,(y0+12)*mm,(z0+40)*mm,(z0+60)*mm),((xc-50)*mm,(xc+50)*mm,(y1-12)*mm,(y1+10)*mm,(z1-60)*mm,(z1-40)*mm)]
    else:
        v=[((xc-50)*mm,(xc+50)*mm,(y1-12)*mm,(y1+10)*mm,(z0+40)*mm,(z0+60)*mm),((xc-50)*mm,(xc+50)*mm,(y0+30)*mm,(y1-30)*mm,(z1-12)*mm,(z1+10)*mm)]
    for a in v: carve(a[0:2],a[2:4],a[4:6]); vents.append((k,a))
# RX box side-wall outlet slots (real 125 x 25 mm openings in the CAD)
for z0,z1 in ((1155,1180),(599,624)):
    carve((0*mm,60*mm),(-372*mm,-251*mm),(z0*mm,z1*mm)); vents.append(('rx_slot',(0,60,-372,-251,z0,z1)))
fl=~occ
lab,n=ndimage.label(fl)
sizes=np.bincount(lab.ravel()); sizes[0]=0
main=sizes.argmax(); fluid=lab==main
print('regions',n,'main cells',sizes[main],'fluid total',fl.sum())
encl={'RX_supply':(16,408,-384,179,713,1212),'RX_waste':(16,408,-384,-11,66,656),**boxes,
      'mid_block':(-410,-18,-317,222,625,1138),'bot_block_238':(-421,-4,-316,378,66,351),'bot_block_239':(-418,-6,-317,198,94,397),
      'dislodger_1':(216,386,85,320,66,180),'dislodger_2':(27,197,85,320,66,180),'mediawarmer_1':(42,197,31,216,289,346),'mediawarmer_2':(217,372,31,216,289,346)}
rep={}
for k,b in encl.items():
    # interior: shrink by 15 mm
    s=(rng((b[0]+15)*mm,(b[1]-15)*mm,0),rng((b[2]+15)*mm,(b[3]-15)*mm,1),rng((b[4]+15)*mm,(b[5]-15)*mm,2))
    f=fl[s].sum(); c=fluid[s].sum(); rep[k]=(int(f),int(c))
    print(f'{k:14s} interior fluid cells {f:6d} connected {c:6d}')
np.save('/home/user/vhp/out/fluid.npy',fluid)
json.dump(dict(vents=vents,encl=encl),open('/home/user/vhp/out/geom_meta.json','w'))
