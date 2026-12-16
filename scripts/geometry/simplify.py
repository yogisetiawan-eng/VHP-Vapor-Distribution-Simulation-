import json, re, sys
sys.path.insert(0,'/home/user/vhp/scripts')
from occ import *
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.gp import gp_Trsf, gp_Vec
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
import trimesh
t=json.load(open('tree.json'))
drop=re.compile(r'(BHCS|SHCS|Washer|Foam tape|Seal|Slide|Spacer|sensor|Interlock|Striker|Board|Lamp|Flexure|Barcode|CirPattern|Dowel|R4-EM|Cable Clamp|Magnet|Part \d)',re.I)
keepA={142,219,225,229,234,236,237,238,239}
shift={229:494.0,234:291.0}
meshes=[]; kept=[]
for x in t:
    p=x['path']
    if len(p)<2 or p[1] not in keepA or not x['bb']: continue
    want = (x['d']==1 and p[1] in (142,219,238,239)) or (x['d']==2 and p[1] in (225,229,234,236,237))
    if not want or drop.search(x['name']): continue
    b=x['bb']; dims=[b[3]-b[0],b[4]-b[1],b[5]-b[2]]
    if max(dims)<40: continue
    s=load('brep/%s.brep'%'_'.join(map(str,p)))
    dy=0.0
    if p[1] in shift and b[1]<-430: dy=shift[p[1]]
    if dy:
        tr=gp_Trsf(); tr.SetTranslation(gp_Vec(0,dy,0)); s=BRepBuilderAPI_Transform(s,tr,True).Shape()
    BRepMesh_IncrementalMesh(s,1.0,False,0.5,True)
    fn='/tmp/part.stl'; w=StlAPI_Writer(); w.Write(s,fn)
    m=trimesh.load(fn)
    if len(m.faces)==0: continue
    meshes.append(m); kept.append((p,x['name'][:60],[round(v) for v in dims],dy))
allm=trimesh.util.concatenate(meshes)
allm.apply_scale(0.001)
allm.export('obstacles_mm2m.stl')
json.dump(kept,open('kept.json','w'))
print(len(kept),len(allm.faces),allm.bounds)
