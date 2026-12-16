import sys, json, time
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TDF import TDF_Label
from OCP.collections import Sequence_TDF_Label as TDF_LabelSequence
from OCP.TDataStd import TDataStd_Name
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.TopLoc import TopLoc_Location
from OCP.BRepTools import BRepTools
t=time.time()
doc=TDocStd_Document(TCollection_ExtendedString("doc"))
r=STEPCAFControl_Reader(); r.SetNameMode(True)
st=r.ReadFile(sys.argv[1]); print("read",st,time.time()-t,flush=True)
r.Transfer(doc); print("transfer",time.time()-t,flush=True)
st_=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
def name(l):
    a=TDataStd_Name()
    if l.FindAttribute(TDataStd_Name.GetID_s(),a): return a.Get().ToExtString()
    return "?"
out=[]
def walk(l, loc, depth, path):
    ref=TDF_Label()
    nm=name(l)
    if st_.IsReference_s(l):
        st_.GetReferredShape_s(l,ref); loc=loc.Multiplied(st_.GetLocation_s(l)); tgt=ref
        nm=name(l)+" | "+name(ref)
    else: tgt=l
    shp=st_.GetShape_s(tgt).Moved(loc)
    b=Bnd_Box(); BRepBndLib.Add_s(shp,b,False)
    bb=None if b.IsVoid() else [b.CornerMin().X(),b.CornerMin().Y(),b.CornerMin().Z(),b.CornerMax().X(),b.CornerMax().Y(),b.CornerMax().Z()]
    if depth<=int(sys.argv[4]):
        fn='%s/%s.brep'%(sys.argv[5],'_'.join(map(str,path))); BRepTools.Write_s(shp,fn)
    out.append(dict(d=depth,name=nm,bb=bb,asm=st_.IsAssembly_s(tgt),path=path))
    if st_.IsAssembly_s(tgt) and depth<int(sys.argv[3]):
        ch=TDF_LabelSequence(); st_.GetComponents_s(tgt,ch)
        for i in range(1,ch.Length()+1): walk(ch.Value(i),loc,depth+1,path+[i])
roots=TDF_LabelSequence(); st_.GetFreeShapes(roots)
for i in range(1,roots.Length()+1): walk(roots.Value(i),TopLoc_Location(),0,[i])
json.dump(out,open(sys.argv[2],"w")); print("done",len(out),time.time()-t)
