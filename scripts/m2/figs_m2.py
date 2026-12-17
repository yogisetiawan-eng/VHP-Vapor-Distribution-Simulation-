import numpy as np, json, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
R='/home/user/vhp/results/'
CASES=[('A0','Fans off'),('A1','Fans on, 100% (baseline)'),('FANM','+ 1 fan, mid height'),
       ('FANLO','+ 1 fan, low'),('FAN2','+ 2 fans, low corners')]
SER=['#257de0','#f47230','#00b894','#f2a600','#ee7fac']
TXT='#191919'; TXT2='#666666'; GRID='#e4e4e4'
plt.rcParams.update({'font.size':9,'text.color':TXT,'axes.labelcolor':TXT,
    'xtick.color':TXT2,'ytick.color':TXT2,'axes.edgecolor':GRID,'figure.facecolor':'white'})
cmp=json.load(open(R+'compare_900.json'))
LBL={'RX_supply':'RX Supply drawer','RX_waste':'RX Waste drawer','imager_L':'Imager, left',
 'imager_R':'Imager, right','pc_L':'PC, left','pc_R':'PC, right','mid_block':'Mid shelf block',
 'bot_block_238':'Bottom block 238','bot_block_239':'Bottom block 239','dislodger_1':'Dislodger 1',
 'dislodger_2':'Dislodger 2','mediawarmer_1':'Media warmer 1','mediawarmer_2':'Media warmer 2'}
boxes=[k for k in LBL if k in cmp['A1']]
boxes.sort(key=lambda k: cmp['FAN2'][k])
# ---------- figure 1: grouped bars ----------
fig,ax=plt.subplots(figsize=(9.0,7.6))
nb=len(boxes); nc=len(CASES); h=0.8/nc
for ci,(c,lab) in enumerate(CASES):
    y=np.arange(nb)+(ci-(nc-1)/2)*h
    v=[cmp[c][k] for k in boxes]
    ax.barh(y,v,height=h*0.9,color=SER[ci],label=lab,linewidth=0)
    for yy,vv in zip(y,v):
        ax.text(vv+0.012,yy,f'{vv:.2f}',va='center',ha='left',fontsize=6.1,color=TXT2)
ax.axvline(1.0,color=TXT2,lw=1,ls=(0,(4,3)))
ax.text(1.0,nb-0.3,'same as open chamber',fontsize=7.5,color=TXT2,ha='center',va='bottom')
ax.set_yticks(range(nb)); ax.set_yticklabels([LBL[k] for k in boxes])
ax.set_xlabel('H₂O₂ concentration inside the box, relative to the open chamber (at 15 min)')
ax.set_xlim(0,2.2); ax.set_ylim(-0.6,nb-0.3)
ax.xaxis.grid(True,color=GRID,lw=0.8); ax.set_axisbelow(True)
for s in ('top','right','left'): ax.spines[s].set_visible(False)
ax.legend(frameon=False,loc='lower left',bbox_to_anchor=(0,1.02,1,0.1),ncol=3,mode='expand',fontsize=8.2,handlelength=1.1,columnspacing=1.4)
ax.set_title('Dose reaching each sub-instrument box',loc='left',fontsize=11.5,pad=52)
fig.tight_layout(); fig.savefig('/home/user/vhp/results/m2_boxes.png',dpi=160); plt.close(fig)
print('wrote m2_boxes.png')
# ---------- figure 2: slice maps ----------
BLUE=LinearSegmentedColormap.from_list('b',['#f7fbff','#cce3fd','#9dc8f7','#519ced','#257de0','#1757ac','#0e3d7e'])
fl=np.load('/home/user/vhp/out/fluid.npy'); N=fl.shape
show=[('A1','Fans on, 100% (baseline)'),('FANLO','+ 1 fan, low'),('FAN2','+ 2 fans, low corners')]
show=[s for s in show if __import__('os').path.exists(R+s[0]+'/results.npz')]
d0=np.load(R+'A1/results.npz'); gi=d0['gi']
jy=[int(0.25*N[1]),int(0.55*N[1])]
fig,axes=plt.subplots(len(jy),len(show),figsize=(3.3*len(show),3.1*len(jy)),squeeze=False)
vmax=300
for ci,(c,lab) in enumerate(show):
    p=np.load(R+c+'/results.npz')['ppm_900']
    img=np.full(N,np.nan); img[gi[:,0],gi[:,1],gi[:,2]]=p
    for ri,j in enumerate(jy):
        a=axes[ri][ci]
        sl=img[:,j,:].T
        im=a.imshow(sl,origin='lower',cmap=BLUE,vmin=0,vmax=vmax,aspect='auto',
                    extent=[-469,469,0,1732],interpolation='nearest')
        a.set_facecolor('#d8d8d8')
        if ri==0: a.set_title(lab,fontsize=9,color=TXT,pad=6)
        if ci==0: a.set_ylabel(f'height z (mm)\ny = {round(-384+j*9.97)} mm',fontsize=8)
        else: a.set_yticklabels([])
        a.set_xlabel('x (mm)' if ri==len(jy)-1 else '')
        if ri!=len(jy)-1: a.set_xticklabels([])
        for s in a.spines.values(): s.set_color(GRID)
        a.tick_params(labelsize=7)
cb=fig.colorbar(im,ax=axes,fraction=0.03,pad=0.02)
cb.set_label('H₂O₂ (ppm) at 15 min',fontsize=8); cb.ax.tick_params(labelsize=7)
cb.outline.set_edgecolor(GRID)
fig.suptitle('Vapour distribution on two vertical slices  (grey = solid)',fontsize=11.5,x=0.015,ha='left')
fig.savefig('/home/user/vhp/results/m2_maps.png',dpi=160,bbox_inches='tight'); plt.close(fig)
print('wrote m2_maps.png')
