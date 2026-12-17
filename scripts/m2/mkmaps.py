# -*- coding: utf-8 -*-
"""Cut-plane H2O2 maps of the cabinet, straight from the OpenFOAM/transport runs.
One vertical slice (x-z) at a fixed depth, identical view and colour scale for every case,
with the enclosures outlined, the 300 ppm contour drawn, and the parts that change marked."""
import numpy as np, json, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle, FancyArrow

RES='/home/user/vhp/results/'
OUT='/home/user/vhp-vapor-distribution-simulation-/journal/media/'
META=json.load(open('/home/user/vhp/out/geom_meta.json'))
YSLICE=0.100           # m, depth of the cut plane
VMAX=800.0
DX=0.01

LUT=LinearSegmentedColormap.from_list('dose',[
 (0.000,'#4c0519'),(0.060,'#9f1239'),(0.150,'#dc2626'),(0.250,'#f97316'),
 (0.375,'#facc15'),(0.500,'#a3c940'),(0.700,'#2f9e44'),(1.000,'#14532d')])
LUT.set_bad('#cbd5e1')

LAB={'imager_L':'imager L','imager_R':'imager R','mid_block':'mid shelf block',
     'bot_block_238':'bottom blocks'}

def slice_of(case):
    d=np.load(RES+case+'/results.npz'); p=d['ppm_900'].astype(float); xc=d['xc']
    m=np.abs(xc[:,1]-YSLICE)<DX/2
    x=xc[m,0]; z=xc[m,2]; v=p[m]
    ix=np.round((x+0.469)/DX-0.5).astype(int)
    iz=np.round((z-0.0747)/DX).astype(int)
    nx,nz=ix.max()+1,iz.max()+1
    g=np.full((nz,nx),np.nan); g[iz,ix]=v
    return g,nx,nz

def panel(ax,g,title,sub,swapped,fans,imgfan):
    nz,nx=g.shape
    ext=[-0.469,-0.469+nx*DX,0.0747,0.0747+nz*DX]
    im=ax.imshow(g,origin='lower',extent=ext,cmap=LUT,vmin=0,vmax=VMAX,interpolation='nearest')
    gg=np.where(np.isnan(g),1e9,g)
    ax.contour(np.linspace(ext[0]+DX/2,ext[1]-DX/2,nx),np.linspace(ext[2],ext[3],nz),gg,
               levels=[300],colors='#111827',linewidths=1.1,linestyles='--')
    for k,b in META['encl'].items():
        b=np.array(b)*1e-3
        if not (b[2]<=YSLICE<=b[3]): continue
        ax.add_patch(Rectangle((b[0],b[4]),b[1]-b[0],b[5]-b[4],fill=False,ec='#f8fafc',lw=1.1,alpha=.95))
        if k in LAB and (b[5]-b[4])>0.12 and (b[1]-b[0])>0.14:
            ax.text((b[0]+b[1])/2,(b[4]+b[5])/2,LAB[k],ha='center',va='center',
                    fontsize=7.6,color='#f8fafc',alpha=.95)
    # ports: drawn outside the cabinet at their true height and side, with a leader arrow,
    # because both are on the FRONT face and so do not lie in this cut plane
    x0,x1=ext[0],ext[1]
    pin  = (0.364,1.522) if swapped else (-0.348,0.140)
    pout = (-0.348,0.140) if swapped else (0.364,1.522)
    for (px,pz),col,txt in ((pin,'#0284c7','vapour IN'),(pout,'#a21caf','return OUT')):
        left = px<0
        ox = x0-0.055 if left else x1+0.055
        ax.plot([ox],[pz],'o',ms=10,mfc=col,mec='white',mew=1.5,zorder=7,clip_on=False)
        ax.annotate('',xy=(px,pz),xytext=(ox,pz),zorder=7,annotation_clip=False,
                    arrowprops=dict(arrowstyle='-|>',color=col,lw=1.8,shrinkA=7,shrinkB=0))
        ax.text(ox,pz+0.055,txt,color=col,fontsize=8.2,fontweight='bold',
                ha='center',va='bottom',zorder=8,clip_on=False,
                bbox=dict(fc='white',ec='none',alpha=.92,pad=1.5))
    # the sealed RX compartments, which are dark in every case
    ax.annotate('RX drawers\nsealed, no air path',xy=(0.21,0.95),xytext=(0.30,1.08),
                color='#fecdd3',fontsize=7.6,fontweight='bold',ha='center',va='center',zorder=7,
                arrowprops=dict(arrowstyle='-',color='#fecdd3',lw=.9))
    if fans:
        for fx in (-0.345,0.275):
            ax.add_patch(FancyArrow(fx,0.30,0,0.19,width=0.016,head_width=0.055,head_length=0.075,
                                    fc='#fb923c',ec='white',lw=.6,zorder=6,length_includes_head=True))
        ax.text(-0.035,0.545,'two floor fans',color='#ea580c',fontsize=8.2,fontweight='bold',
                ha='center',zorder=6,bbox=dict(fc='white',ec='none',alpha=.8,pad=1.2))
    if imgfan:
        ax.add_patch(FancyArrow(-0.20,1.505,0.0,-0.085,width=0.012,head_width=0.045,head_length=0.05,
                                fc='#fb923c',ec='white',lw=.6,zorder=6,length_includes_head=True))
        ax.text(-0.20,1.55,'60 mm fan',color='#ea580c',fontsize=8.2,fontweight='bold',ha='center',
                zorder=6,bbox=dict(fc='white',ec='none',alpha=.75,pad=1.2))
    ax.set_title(title,fontsize=11,fontweight='bold',color='#16202b',pad=9)
    ax.text(0.5,-0.055,sub,transform=ax.transAxes,ha='center',va='top',fontsize=8.6,color='#5d6b7a')
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values(): sp.set_color('#b9c4cf')

def figure(name,before,after,tb,ta,sb,sa,fans=(False,True),imgfan=(False,False),swap=(False,False)):
    gb,_,_=slice_of(before); ga,_,_=slice_of(after)
    fig,axes=plt.subplots(1,2,figsize=(10.6,6.3),dpi=110)
    panel(axes[0],gb,tb,sb,swap[0],fans[0],imgfan[0])
    panel(axes[1],ga,ta,sa,swap[1],fans[1],imgfan[1])
    fig.subplots_adjust(left=.02,right=.88,top=.9,bottom=.09,wspace=.06)
    cax=fig.add_axes([0.90,0.12,0.022,0.74])
    cb=fig.colorbar(axes[1].images[0],cax=cax)
    cb.set_label('H\u2082O\u2082 in the air, ppm',fontsize=9,color='#5d6b7a')
    cb.ax.tick_params(labelsize=8,colors='#5d6b7a')
    cb.ax.axhline(300/VMAX,color='#111827',ls='--',lw=1.1)
    cb.ax.text(-0.7,300/VMAX,'300',transform=cb.ax.transAxes,fontsize=8.5,color='#111827',
               va='center',ha='right',fontweight='bold')
    fig.savefig(OUT+name,facecolor='white')
    plt.close(fig); print('wrote',name)

def hslice_of(case,z0):
    d=np.load(RES+case+'/results.npz'); p=d['ppm_900'].astype(float); xc=d['xc']
    m=np.abs(xc[:,2]-z0)<DX/2
    x=xc[m,0]; y=xc[m,1]; v=p[m]
    ix=np.round((x+0.469)/DX-0.5).astype(int)
    iy=np.round((y+0.384)/DX-0.5).astype(int)
    g=np.full((iy.max()+1,ix.max()+1),np.nan); g[iy,ix]=v
    return g

def figure_h(name,before,after,tb,ta,z0=1.40):
    gb=hslice_of(before,z0); ga=hslice_of(after,z0)
    fig,axes=plt.subplots(1,2,figsize=(10.6,4.4),dpi=110)
    for ax,g,t,fan in ((axes[0],gb,tb,False),(axes[1],ga,ta,True)):
        ny,nx=g.shape
        ext=[-0.469,-0.469+nx*DX,-0.384,-0.384+ny*DX]
        ax.imshow(g,origin='lower',extent=ext,cmap=LUT,vmin=0,vmax=VMAX,interpolation='nearest')
        gg=np.where(np.isnan(g),1e9,g)
        ax.contour(np.linspace(ext[0]+DX/2,ext[1]-DX/2,nx),np.linspace(ext[2]+DX/2,ext[3]-DX/2,ny),gg,
                   levels=[300],colors='#111827',linewidths=1.1,linestyles='--')
        for k,lab in (('imager_L','imager L'),('imager_R','imager R')):
            b=np.array(META['encl'][k])*1e-3
            ax.add_patch(Rectangle((b[0],b[2]),b[1]-b[0],b[3]-b[2],fill=False,ec='#f8fafc',lw=1.2))
            ax.text((b[0]+b[1])/2,(b[2]+b[3])/2,lab,ha='center',va='center',fontsize=8,color='#f8fafc')
        if fan:
            ax.add_patch(FancyArrow(-0.20,0.33,0,-0.10,width=0.012,head_width=0.045,head_length=0.05,
                                    fc='#fb923c',ec='white',lw=.6,zorder=6,length_includes_head=True))
            ax.text(-0.20,0.355,'60 mm fan',color='#ea580c',fontsize=8.2,fontweight='bold',ha='center')
        ax.text(0.5,-0.08,'front of the cabinet',transform=ax.transAxes,ha='center',va='top',
                fontsize=8,color='#5d6b7a')
        ax.set_title(t,fontsize=11,fontweight='bold',color='#16202b',pad=8)
        ax.set_xticks([]); ax.set_yticks([])
        for sp in ax.spines.values(): sp.set_color('#b9c4cf')
    fig.subplots_adjust(left=.02,right=.88,top=.88,bottom=.1,wspace=.06)
    cax=fig.add_axes([0.90,0.14,0.022,0.70])
    cb=fig.colorbar(axes[1].images[0],cax=cax)
    cb.set_label('H\u2082O\u2082 in the air, ppm',fontsize=9,color='#5d6b7a')
    cb.ax.tick_params(labelsize=8,colors='#5d6b7a')
    fig.savefig(OUT+name,facecolor='white'); plt.close(fig); print('wrote',name)

if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    SUB='vertical cut 100 mm behind the cabinet centre line \u00b7 15 min into the cycle'
    figure('map_step1.png','A1','FAN2','Today','With two floor fans added',SUB,SUB,
           fans=(False,True))
    figure('map_step2.png','FAN2','SWAP','Floor fans, hoses as today','Floor fans + hoses swapped',SUB,SUB,
           fans=(True,True),swap=(False,True))
    figure('map_step3.png','SWAP','SWAPB','Blower 10 m\u00b3/h','Blower 60 m\u00b3/h',SUB,SUB,
           fans=(True,True),swap=(True,True))
    figure('map_step4.png','SWAPB','MAXNF','Injection 0.7 / 0.5 mL/min','Injection 1.7 / 1.4 mL/min',SUB,SUB,
           fans=(True,True),swap=(True,True))
    figure('map_step5.png','MAXNF','MAX25','Without the left-imager fan','With the left-imager fan',SUB,SUB,
           fans=(True,True),swap=(True,True),imgfan=(False,True))
    figure('map_step6.png','MAX25','MAX30','Chamber at 25 \u00b0C','Chamber at 30 \u00b0C',SUB,SUB,
           fans=(True,True),swap=(True,True),imgfan=(True,True))
    figure_h('map_imagers.png','MAXNF','MAX25','Without the left-imager fan','With the left-imager fan')
    figure('map_total.png','A1','MAX25','The cabinet as it runs today','The recommended configuration',SUB,SUB,
           fans=(False,True),swap=(False,True),imgfan=(False,True))
