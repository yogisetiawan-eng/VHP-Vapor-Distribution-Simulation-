import trimesh, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
m=trimesh.load('/home/user/vhp/out/obstacles_mm2m.stl')
def view(ax,az,el,title):
    a,e=np.radians(az),np.radians(el)
    R1=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
    R2=np.array([[1,0,0],[0,np.cos(e),-np.sin(e)],[0,np.sin(e),np.cos(e)]])
    # camera looks along +y after rotation; x right, z up
    R=R2@R1
    v=m.vertices@R.T; tri=v[m.faces]; n=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]); nn=np.linalg.norm(n,axis=1)+1e-12
    L=np.array([0.45,-0.75,0.5]);L=L/np.linalg.norm(L);shade=np.abs(n@L)/nn*0.65+0.25
    depth=tri[:,:,1].mean(1); o=np.argsort(-depth)
    pc=PolyCollection(tri[o][:,:,[0,2]],facecolors=plt.cm.gray(shade[o]),edgecolors='none',antialiased=False)
    ax.add_collection(pc); ax.autoscale(); ax.set_aspect('equal'); ax.set_title(title); ax.axis('off')
    return R
fig,axs=plt.subplots(1,2,figsize=(14,12))
for ax,(az,el,t) in zip(axs,[(0,0,'Front (front panel removed)'),(35,-15,'3/4 view from front-left')]):
    R=view(ax,az,el,t)
    # ports and HEPA outlet
    for p,c,l in [((-0.348,-0.384,0.140),'tab:blue','IN'),((0.364,-0.384,1.522),'tab:red','OUT')]:
        q=R@np.array(p); ax.plot(q[0],q[2],'o',ms=14,mfc='none',mec=c,mew=3); ax.text(q[0]+0.03,q[2],l,color=c,fontsize=14,weight='bold')
    hx=[-0.022,0.395,0.395,-0.022,-0.022]; hy=[-0.360,-0.360,0.218,0.218,-0.360]
    q=np.array([R@np.array([x,y,1.732]) for x,y in zip(hx,hy)]); ax.plot(q[:,0],q[:,2],'g-',lw=3); 
    ax.text(q[0,0],q[:,2].max()+0.02,'HEPA outlet',color='g',fontsize=12,weight='bold')
plt.tight_layout(); plt.savefig('/home/user/vhp/out/simplified_views.png',dpi=90)
