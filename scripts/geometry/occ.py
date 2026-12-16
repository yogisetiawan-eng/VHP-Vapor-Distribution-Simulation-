from OCP.BRepTools import BRepTools
from OCP.BRep import BRep_Builder
from OCP.TopoDS import TopoDS_Shape, TopoDS
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE, TopAbs_SOLID
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepAdaptor import BRepAdaptor_Surface
from OCP.GeomAbs import GeomAbs_Plane
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
def load(f):
    s=TopoDS_Shape(); BRepTools.Read_s(s,f,BRep_Builder()); return s
def bbox(s):
    b=Bnd_Box(); BRepBndLib.Add_s(s,b,False); return [b.CornerMin().X(),b.CornerMin().Y(),b.CornerMin().Z(),b.CornerMax().X(),b.CornerMax().Y(),b.CornerMax().Z()]
def hfaces(s,minarea=2000,axis=2):
    e=TopExp_Explorer(s,TopAbs_FACE); out=[]
    while e.More():
        f=TopoDS.Face(e.Current()); a=BRepAdaptor_Surface(f)
        if a.GetType()==GeomAbs_Plane:
            n=a.Plane().Axis().Direction(); c=[n.X(),n.Y(),n.Z()][axis]
            if abs(c)>0.99:
                p=GProp_GProps(); BRepGProp.SurfaceProperties_s(f,p)
                if p.Mass()>minarea: out.append((bbox(f),p.Mass()))
        e.Next()
    return out
