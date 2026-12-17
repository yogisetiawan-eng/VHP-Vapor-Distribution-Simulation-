# -*- coding: utf-8 -*-
"""Charts for the journal page: one apples-to-apples panel per improvement.
Every panel uses the same enclosure order and the same 0-800 ppm scale, so the
panels can be read against each other as well as within themselves."""
import io, json, numpy as np, os

RES='/home/user/vhp/results/'
META=json.load(open('/home/user/vhp/out/geom_meta.json'))
C_BEF='#f47230'; C_AFT='#257de0'; C_BAD='#b91c1c'; C_OK='#15803d'
INK,INK2,GRID='#16202b','#5d6b7a','#e3e8ee'
XMAX=820.0
NAMES={'pc_R':'PC right','imager_R':'Imager right','pc_L':'PC left',
 'mediawarmer_1':'Media warmer 1','mediawarmer_2':'Media warmer 2','dislodger_2':'Dislodger 2',
 'imager_L':'Imager left','bot_block_238':'Bottom block 238','bot_block_239':'Bottom block 239',
 'mid_block':'Mid shelf block','dislodger_1':'Dislodger 1','RX_waste':'RX Waste drawer',
 'RX_supply':'RX Supply drawer'}
ORDER=['pc_R','imager_R','pc_L','mediawarmer_1','mediawarmer_2','dislodger_2','imager_L',
 'bot_block_238','bot_block_239','mid_block','dislodger_1','RX_waste','RX_supply']

def load(case):
    d=np.load(RES+case+'/results.npz'); p=d['ppm_900'].astype(float); xc=d['xc']
    inany=np.zeros(len(p),bool); r={}
    for k,b in META['encl'].items():
        b=np.array(b)*1e-3
        m=np.all((xc>=b[[0,2,4]])&(xc<=b[[1,3,5]]),1); r[k]=float(p[m].mean()); inany|=m
    op=p[~inany]
    r['_open']=float(np.median(op)); r['_mean']=float(p.mean())
    r['_below300']=float((op<300).mean())
    r['_worst']=min(v for k,v in r.items() if not k.startswith('_') and 'RX' not in k)
    r['_n300']=sum(1 for k,v in r.items() if not k.startswith('_') and v>=300)
    h=json.load(open(RES+case+'/history.json'))
    row=[x for x in h['hist'] if x[0]<=900][-1]
    r['_cond_g']=row[h['cols'].index('condensed_kg')]*1000.0
    r['_sensor']=row[h['cols'].index('sensor_ppm')]
    return r

def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

def panel(before,after,lab_b,lab_a,title,aria):
    """13 enclosures, two bars each, fixed 0-820 ppm scale, dashed 300 ppm line."""
    rh=34; W=860; L=168; R=132; T=80; H=T+len(ORDER)*rh+30
    pw=W-L-R
    X=lambda v: L+min(v,XMAX)/XMAX*pw
    o=[f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="{esc(aria)}">']
    o.append(f'<rect width="{W}" height="{H}" fill="#fff"/>')
    o.append(f'<text x="{L}" y="18" fill="{INK}" font-size="14" font-weight="700">{esc(title)}</text>')
    o.append(f'<rect x="{L}" y="28" width="11" height="11" fill="{C_BEF}"/>'
             f'<text x="{L+17}" y="38" fill="{INK2}" font-size="12.5">{esc(lab_b)}</text>')
    o.append(f'<rect x="{L+330}" y="28" width="11" height="11" fill="{C_AFT}"/>'
             f'<text x="{L+347}" y="38" fill="{INK2}" font-size="12.5">{esc(lab_a)}</text>')
    o.append(f'<text x="{L}" y="54" fill="{INK2}" font-size="11.5">mean ppm of H\u2082O\u2082 in the air inside each enclosure, 15 min into the cycle</text>')
    yb=T-6; ye=T+len(ORDER)*rh
    o.append(f'<rect x="{L}" y="{yb}" width="{X(300)-L:.1f}" height="{ye-yb}" fill="#fdf3f2"/>')
    for v in (200,400,600,800):
        o.append(f'<line x1="{X(v):.1f}" y1="{yb}" x2="{X(v):.1f}" y2="{ye}" stroke="{GRID}"/>')
        o.append(f'<text x="{X(v):.1f}" y="{ye+20}" fill="{INK2}" font-size="11.5" text-anchor="middle">{v}</text>')
    o.append(f'<text x="{L}" y="{ye+20}" fill="{INK2}" font-size="11.5" text-anchor="middle">0</text>')
    o.append(f'<line x1="{X(300):.1f}" y1="{yb}" x2="{X(300):.1f}" y2="{ye}" stroke="{C_BAD}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    o.append(f'<text x="{X(300)+5:.1f}" y="{T-10}" fill="{C_BAD}" font-size="11" font-weight="600">300 ppm target</text>')
    for i,k in enumerate(ORDER):
        y=T+i*rh; a=before[k]; b=after[k]
        if k=='RX_waste':
            o.append(f'<line x1="16" y1="{y-5}" x2="{W-16}" y2="{y-5}" stroke="#cfd8e1" stroke-dasharray="3 3"/>')
        o.append(f'<text x="{L-10}" y="{y+16}" fill="{INK}" font-size="12.5" text-anchor="end">{esc(NAMES[k])}</text>')
        o.append(f'<rect x="{L}" y="{y+2}" width="{max(1.2,X(a)-L):.1f}" height="9" rx="2" fill="{C_BEF}"/>')
        o.append(f'<text x="{X(a)+6:.1f}" y="{y+10}" fill="{INK2}" font-size="11" paint-order="stroke" stroke="#fff" stroke-width="3">{a:.0f}</text>')
        col=C_BAD if k.startswith('RX') else C_AFT
        o.append(f'<rect x="{L}" y="{y+14}" width="{max(1.2,X(b)-L):.1f}" height="9" rx="2" fill="{col}"/>')
        o.append(f'<text x="{X(b)+6:.1f}" y="{y+22}" fill="{INK2}" font-size="11" paint-order="stroke" stroke="#fff" stroke-width="3">{b:.0f}</text>')
        d=b-a
        c=C_OK if d>12 else (C_BAD if d<-12 else INK2)
        txt=('+' if d>0 else '')+f'{d:.0f}'
        ok = b>=300
        o.append(f'<text x="{W-R+22}" y="{y+19}" fill="{C_OK if ok else "#c3ccd5"}" font-size="14" font-weight="700" text-anchor="middle">{"\u2713" if ok else "\u2013"}</text>')
        o.append(f'<text x="{W-14}" y="{y+19}" fill="{c}" font-size="12" font-weight="600" text-anchor="end">{txt}</text>')
    o.append(f'<text x="{W-R+22}" y="{T-10}" fill="{INK2}" font-size="10.5" text-anchor="middle">\u2265300?</text>')
    o.append(f'<text x="{W-14}" y="{T-10}" fill="{INK2}" font-size="10.5" text-anchor="end">change</text>')
    o.append('</svg>')
    return '\n'.join(o)

def waterfall(steps):
    """open-chamber median and worst enclosure across the six steps."""
    W,H=860,370; L=70; R=168; T=56; B=78
    pw,ph=W-L-R,H-T-B; ymax=700.0
    n=len(steps)
    X=lambda i: L+(i+0.5)/n*pw
    Y=lambda v: T+ph-min(v,ymax)/ymax*ph
    o=[f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Open-chamber median and worst enclosure concentration after each improvement is added in turn">']
    o.append(f'<rect width="{W}" height="{H}" fill="#fff"/>')
    o.append(f'<text x="{L}" y="18" fill="{INK}" font-size="14" font-weight="700">Each improvement added in turn \u2014 one change at a time</text>')
    o.append(f'<text x="{L}" y="36" fill="{INK2}" font-size="12">ppm at 15 min. Every point is a separate simulation; each differs from the one before it in exactly one thing.</text>')
    for v in range(0,701,100):
        o.append(f'<line x1="{L}" y1="{Y(v):.1f}" x2="{L+pw}" y2="{Y(v):.1f}" stroke="{GRID}"/>')
        o.append(f'<text x="{L-8}" y="{Y(v)+4:.1f}" fill="{INK2}" font-size="11" text-anchor="end">{v}</text>')
    o.append(f'<line x1="{L}" y1="{Y(300):.1f}" x2="{L+pw}" y2="{Y(300):.1f}" stroke="{C_BAD}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    o.append(f'<text x="{L+6}" y="{Y(300)-7:.1f}" fill="{C_BAD}" font-size="11" font-weight="600">300 ppm target</text>')
    for ser,col,key,lab in ((0,C_AFT,'_open','Open chamber (median)'),(1,C_BEF,'_worst','Worst enclosure outside the RX drawers')):
        pts=' '.join(f'{X(i):.1f},{Y(s[key]):.1f}' for i,s in enumerate(steps))
        o.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.5"/>')
        for i,s in enumerate(steps):
            o.append(f'<circle cx="{X(i):.1f}" cy="{Y(s[key]):.1f}" r="4.5" fill="{col}" stroke="#fff" stroke-width="1.6"/>')
            dy = -10 if ser==0 else 18
            o.append(f'<text x="{X(i):.1f}" y="{Y(s[key])+dy:.1f}" fill="{col}" font-size="11.5" font-weight="600" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="3.5">{s[key]:.0f}</text>')
        ly=Y(steps[-1][key])
        short='Open chamber' if ser==0 else 'Worst enclosure'
        o.append(f'<text x="{L+pw+8}" y="{ly+4:.1f}" fill="{col}" font-size="11.5" font-weight="600">{short}</text>')
    for i,s in enumerate(steps):
        for j,ln in enumerate(s['label'].split('|')):
            o.append(f'<text x="{X(i):.1f}" y="{T+ph+20+j*13:.1f}" fill="{INK if j==0 else INK2}" font-size="{11.5 if j==0 else 10.5}" text-anchor="middle" font-weight="{600 if j==0 else 400}">{esc(ln)}</text>')
        o.append(f'<text x="{X(i):.1f}" y="{T+ph+58:.1f}" fill="{C_OK if s["_n300"]>=11 else INK2}" font-size="11" text-anchor="middle">{s["_n300"]}/13 over 300</text>')
    o.append('</svg>')
    return '\n'.join(o)

def schematic():
    """Labelled schematic of the cabinet with every recommended part in place."""
    W,H=860,470
    o=[f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Schematic of the cabinet with all recommended parts in place, not to scale">']
    o.append(f'<rect width="{W}" height="{H}" fill="#fff"/>')
    o.append('<defs><marker id="jar" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#d97706"/></marker>'
             '<marker id="jab" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#257de0"/></marker></defs>')
    def cab(ox,title,fixed):
        g=[]; x0,y0,w,h=ox,58,300,370
        g.append(f'<text x="{x0+w/2}" y="44" fill="{INK}" font-size="13.5" font-weight="700" text-anchor="middle">{esc(title)}</text>')
        g.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#f7f9fb" stroke="{INK2}" stroke-width="1.6" rx="4"/>')
        g.append(f'<rect x="{x0+8}" y="{y0+8}" width="{w-16}" height="34" fill="#eef3f8" stroke="#c7d3de"/>')
        g.append(f'<text x="{x0+w/2}" y="{y0+30}" fill="{INK2}" font-size="11" text-anchor="middle">HEPA + 4 built-in fans (100%)</text>')
        boxes=[(0.07,0.17,0.40,0.12,'imager L'),(0.53,0.17,0.40,0.12,'imager R'),
               (0.07,0.33,0.40,0.10,'PC L'),(0.53,0.33,0.40,0.10,'PC R'),
               (0.07,0.49,0.86,0.10,'shelf blocks'),
               (0.07,0.62,0.40,0.12,'RX Supply'),(0.53,0.62,0.40,0.12,'RX Waste')]
        for bx,by,bw,bh,nm in boxes:
            sealed = nm.startswith('RX')
            g.append(f'<rect x="{x0+bx*w:.0f}" y="{y0+42+by*(h-54):.0f}" width="{bw*w:.0f}" height="{bh*(h-54):.0f}" '
                     f'fill="{"#fdeeee" if sealed else "#fff"}" stroke="{C_BAD if sealed else "#9fb0c0"}" '
                     f'{"stroke-dasharray=\'4 3\'" if sealed else ""} rx="3"/>')
            g.append(f'<text x="{x0+(bx+bw/2)*w:.0f}" y="{y0+42+(by+bh/2)*(h-54)+4:.0f}" fill="{C_BAD if sealed else INK2}" font-size="10.5" text-anchor="middle">{esc(nm)}</text>')
        if not fixed:
            g.append(f'<circle cx="{x0+22}" cy="{y0+h-18}" r="7" fill="{C_BEF}"/>')
            g.append(f'<text x="{x0+34}" y="{y0+h-14}" fill="{C_BEF}" font-size="11" font-weight="600">IN \u2014 vapour, 140 mm</text>')
            g.append(f'<circle cx="{x0+w-22}" cy="{y0+16}" r="7" fill="#9333ea"/>')
            g.append(f'<text x="{x0+w-34}" y="{y0+20}" fill="#7e22ce" font-size="11" font-weight="600" text-anchor="end">OUT \u2014 return, 1522 mm</text>')
        else:
            g.append(f'<circle cx="{x0+w-22}" cy="{y0+16}" r="7" fill="{C_AFT}"/>')
            g.append(f'<text x="{x0+w-34}" y="{y0+20}" fill="{C_AFT}" font-size="11" font-weight="600" text-anchor="end">IN \u2014 vapour, 1522 mm</text>')
            g.append(f'<circle cx="{x0+22}" cy="{y0+h-18}" r="7" fill="#9333ea"/>')
            g.append(f'<text x="{x0+34}" y="{y0+h-14}" fill="#7e22ce" font-size="11" font-weight="600">OUT \u2014 return, 140 mm</text>')
            for fx in (0.22,0.70):
                cx=x0+fx*w; cy=y0+h-28
                g.append(f'<line x1="{cx:.0f}" y1="{cy:.0f}" x2="{cx:.0f}" y2="{cy-30:.0f}" stroke="#d97706" stroke-width="3" marker-end="url(#jar)"/>')
            g.append(f'<text x="{x0+w/2}" y="{y0+h-32}" fill="#b45309" font-size="10.5" text-anchor="middle">two floor fans, blowing up</text>')
            ix=x0+0.07*w; iy=y0+42+0.23*(h-54)
            g.append(f'<line x1="{ix-30:.0f}" y1="{iy:.0f}" x2="{ix-4:.0f}" y2="{iy:.0f}" stroke="#d97706" stroke-width="3" marker-end="url(#jar)"/>')
            g.append(f'<text x="{ix-32:.0f}" y="{iy-8:.0f}" fill="#b45309" font-size="10" text-anchor="end">60 mm fan into</text>')
            g.append(f'<text x="{ix-32:.0f}" y="{iy+12:.0f}" fill="#b45309" font-size="10" text-anchor="end">imager L</text>')
        return '\n'.join(g)
    o.append(cab(70,'Today',False))
    o.append(cab(490,'Recommended',True))
    o.append(f'<text x="{W/2}" y="{H-8}" fill="{INK2}" font-size="11" text-anchor="middle">Schematic \u2014 simplified and not to scale. Red dashed boxes are the two sealed RX compartments. The measured results are in the charts.</text>')
    o.append('</svg>')
    return '\n'.join(o)

if __name__=='__main__':
    cases=['A1','FAN2','SWAP','SWAPB','MAXNF','MAX25','MAX30']
    D={c:load(c) for c in cases if os.path.exists(RES+c+'/results.npz')}
    steps=[]
    LAB=[('A1','Today|as built'),('FAN2','+ two floor fans|same ports, same cycle'),
         ('SWAP','+ swap the hoses|feed at the top'),('SWAPB','+ open the blower|10 \u2192 60 m\u00b3/h'),
         ('MAXNF','+ raise injection|1.7 / 1.4 mL/min'),('MAX25','+ left-imager fan|the recommendation'),
         ('MAX30','+ warm to 30 \u00b0C|optional')]
    for c,lab in LAB:
        if c in D: s=dict(D[c]); s['label']=lab; s['case']=c; steps.append(s)
    out={'waterfall':waterfall(steps),'schematic':schematic()}
    P=[('FAN2','A1','FAN2','Step 1 \u00b7 two fans on the floor','Today (built-in fans only)','With two floor fans added'),
       ('SWAP','FAN2','SWAP','Step 2 \u00b7 swap the two Puroxia hoses','Floor fans, hoses as today','Floor fans + hoses swapped'),
       ('SWAPB','SWAP','SWAPB','Step 3 \u00b7 open the Puroxia blower','Blower 10 m\u00b3/h','Blower 60 m\u00b3/h'),
       ('MAXNF','SWAPB','MAXNF','Step 4 \u00b7 raise the injection rate','0.7 / 0.5 mL/min','1.7 / 1.4 mL/min'),
       ('MAX25','MAXNF','MAX25','Step 5 \u00b7 one 60 mm fan behind the left imager','Without that fan','With that fan'),
       ('MAX30','MAX25','MAX30','Optional \u00b7 warm the chamber to 30 \u00b0C','At 25 \u00b0C','At 30 \u00b0C'),
       ('TOTAL','A1','MAX25','Everything together','The cabinet as it runs today','The recommended configuration')]
    for key,b,a,title,lb,la in P:
        if b in D and a in D:
            out['step_'+key]=panel(D[b],D[a],lb,la,title,title+': '+lb+' against '+la)
    json.dump(out,io.open('/home/user/vhp/viz/journal_svg.json','w',encoding='utf-8'))
    json.dump({c:{k:(round(v,4) if isinstance(v,float) else v) for k,v in D[c].items()} for c in D},
              io.open('/home/user/vhp/viz/journal_numbers.json','w',encoding='utf-8'),indent=1)
    print('ok',{k:len(v) for k,v in out.items()})
    for s in steps: print(f"{s['case']:7s} open {s['_open']:6.0f}  worst {s['_worst']:6.0f}  n300 {s['_n300']:2d}  cond {s['_cond_g']:5.1f} g  sensor {s['_sensor']:6.0f}")
