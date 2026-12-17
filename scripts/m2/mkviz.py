# -*- coding: utf-8 -*-
import io, json

C_NOW   = '#f47230'   # A1 - the cabinet as it runs today
C_FANS  = '#15803d'   # FAN2 - two floor fans only
C_PIPE0 = '#b45309'   # PIPE0 - pipe only, no floor fans
C_FIX   = '#257de0'   # PIPE - the recommendation
INK, INK2, GRID = '#16202b', '#5d6b7a', '#e3e8ee'

def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

# ---------------------------------------------------------------- chart 1
# open-chamber median H2O2 by height, measured in the runs (t = 900 s)
BANDS = [(0,200),(200,400),(400,600),(600,800),(800,1000),
         (1000,1200),(1200,1400),(1400,1600),(1600,1800)]
PROF = {'A1':[193,174,365,171,186,183,218,225,232],
        'SWAP':[299,286,203,214,264,216,284,303,305],
        'MAX25':[623,608,527,521,477,388,698,700,687]}

def chart_profile():
    W,H = 780,420
    L,R,T,B = 58,250,34,46
    pw,ph = W-L-R, H-T-B
    xmax = 760.0; zmax = 1800.0
    X = lambda v: L + v/xmax*pw
    Y = lambda z: T + ph - z/zmax*ph
    o=[f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Open-chamber hydrogen peroxide concentration against height above the cabinet floor, for three cases">']
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#fff"/>')
    # x grid
    for v in range(0,761,200):
        o.append(f'<line x1="{X(v):.1f}" y1="{T}" x2="{X(v):.1f}" y2="{T+ph}" stroke="{GRID}" stroke-width="1"/>')
        o.append(f'<text x="{X(v):.1f}" y="{T+ph+20}" fill="{INK2}" font-size="12.5" text-anchor="middle">{v}</text>')
    o.append(f'<text x="{L+pw/2:.0f}" y="{T+ph+40}" fill="{INK2}" font-size="12.5" text-anchor="middle">H\u2082O\u2082 in the open chamber air, ppm (median of the band, 15 min into the cycle)</text>')
    # y ticks
    for z in range(0,1801,300):
        o.append(f'<text x="{L-10}" y="{Y(z)+4:.1f}" fill="{INK2}" font-size="12.5" text-anchor="end">{z}</text>')
    o.append(f'<text x="16" y="{T+ph/2:.0f}" fill="{INK2}" font-size="12.5" text-anchor="middle" transform="rotate(-90 16 {T+ph/2:.0f})">height above the floor, mm</text>')
    o.append(f'<line x1="{L}" y1="{T}" x2="{L}" y2="{T+ph}" stroke="#aab6c2" stroke-width="1"/>')
    # where things live
    for z0,z1,lab in [(1259,1657,'imagers and PCs')]:
        o.append(f'<rect x="{L}" y="{Y(z1):.1f}" width="{pw}" height="{Y(z0)-Y(z1):.1f}" fill="#f0f4f8"/>')
        o.append(f'<text x="{L+8}" y="{Y(z1)+16:.1f}" fill="#8a97a4" font-size="12">{lab}</text>')
    for v in range(0,761,200):
        o.append(f'<line x1="{X(v):.1f}" y1="{T}" x2="{X(v):.1f}" y2="{T+ph}" stroke="{GRID}" stroke-width="1"/>')
    o.append(f'<line x1="{X(300):.1f}" y1="{T}" x2="{X(300):.1f}" y2="{T+ph}" stroke="#b91c1c" stroke-width="1.4" stroke-dasharray="5 4"/>')
    o.append(f'<text x="{X(300)+6:.1f}" y="{T+ph-6:.1f}" fill="#b91c1c" font-size="12" font-weight="600">300 ppm target</text>')
    series=[('A1',C_NOW,'Today',0),('SWAP',C_FANS,'Hoses swapped, cycle as specified',1),('MAX25',C_FIX,'Hoses swapped, faster blower, more peroxide',2)]
    for key,col,lab,si in series:
        pts=' '.join(f'{X(v):.1f},{Y((a+b)/2):.1f}' for v,(a,b) in zip(PROF[key],BANDS))
        o.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.4" stroke-linejoin="round"/>')
        for v,(a,b) in zip(PROF[key],BANDS):
            o.append(f'<circle cx="{X(v):.1f}" cy="{Y((a+b)/2):.1f}" r="4.2" fill="#fff" stroke="{col}" stroke-width="2.2"/>')
        # direct label at the top end of each line
        vt=PROF[key][-1]
        o.append(f'<rect x="{L+pw+20}" y="{T+10+si*22:.1f}" width="11" height="11" rx="2.5" fill="{col}"/>')
        o.append(f'<text x="{L+pw+37}" y="{T+20+si*22:.1f}" fill="{col}" font-size="13.5" font-weight="600">{lab}</text>')
    # annotation
    o.append(f'<text x="{L+pw+20}" y="{T+112}" fill="{INK2}" font-size="12.5">Swapping the hoses flattens the</text>')
    o.append(f'<text x="{L+pw+20}" y="{T+129}" fill="{INK2}" font-size="12.5">cabinet but cannot raise its level:</text>')
    o.append(f'<text x="{L+pw+20}" y="{T+146}" fill="{INK2}" font-size="12.5">that is set by how much peroxide</text>')
    o.append(f'<text x="{L+pw+20}" y="{T+163}" fill="{INK2}" font-size="12.5">goes in against what the walls</text>')
    o.append(f'<text x="{L+pw+20}" y="{T+180}" fill="{INK2}" font-size="12.5">take out. The blue line is both</text>')
    o.append(f'<text x="{L+pw+20}" y="{T+197}" fill="{INK2}" font-size="12.5">changes together.</text>')
    o.append(f'<text x="{L+pw+20}" y="{T+206}" fill="{INK2}" font-size="12.5">Measured values from the three</text>')
    o.append(f'<text x="{L+pw+20}" y="{T+223}" fill="{INK2}" font-size="12.5">OpenFOAM runs \u2014 not a sketch.</text>')
    o.append('</svg>')
    return '\n'.join(o)

# ---------------------------------------------------------------- chart 2
FANS=[('Imager left',179,198),('Imager right',254,259),('PC right',391,416),
      ('Dislodger 2',131,120),('Bottom block 238',150,75),('Bottom block 239',121,12),
      ('RX Waste drawer',39,0)]
def chart_fans():
    rows=len(FANS); rh=46; W=780; L=168; R=56; T=72; H=T+rows*rh+30
    pw=W-L-R; xmax=440.0
    X=lambda v: L+v/xmax*pw
    o=[f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="H2O2 inside each box with the pipe and fans together, against the pipe alone">']
    o.append(f'<rect width="{W}" height="{H}" fill="#fff"/>')
    o.append(f'<text x="{L}" y="20" fill="{C_FIX}" font-size="13.5" font-weight="600">\u25a0 High feed point + two floor fans</text>')
    o.append(f'<text x="{L+250}" y="20" fill="{C_PIPE0}" font-size="13.5" font-weight="600">\u25a0 High feed point, no floor fans</text>')
    o.append(f'<text x="{L}" y="38" fill="{INK2}" font-size="12.5">ppm inside the box, 15 min into the cycle</text>')
    for i,(nm,a,b) in enumerate(FANS):
        y=T+i*rh
        if i==3: o.append(f'<line x1="18" y1="{y-7}" x2="{W-18}" y2="{y-7}" stroke="#cfd8e1" stroke-dasharray="3 3"/>')
        o.append(f'<text x="{L-12}" y="{y+18}" fill="{INK}" font-size="14.5" text-anchor="end">{esc(nm)}</text>')
        o.append(f'<rect x="{L}" y="{y+2}" width="{max(1.5,X(a)-L):.1f}" height="13" rx="3" fill="{C_FIX}"/>')
        o.append(f'<text x="{X(a)+7:.1f}" y="{y+13}" fill="{INK2}" font-size="12.5">{a}</text>')
        o.append(f'<rect x="{L}" y="{y+19}" width="{max(1.5,X(b)-L):.1f}" height="13" rx="3" fill="{C_PIPE0}"/>')
        o.append(f'<text x="{X(b)+7:.1f}" y="{y+30}" fill="{INK2}" font-size="12.5">{b}</text>')
    o.append(f'<text x="20" y="{T-8}" fill="#8a97a4" font-size="12">upper half of the cabinet \u2014 the feed point does this on its own</text>')
    o.append(f'<text x="20" y="{T+rows*rh+18}" fill="#8a97a4" font-size="12">lower half \u2014 only the fans bring the vapour back down</text>')
    o.append('</svg>')
    return '\n'.join(o)

# ---------------------------------------------------------------- chart 3
INJ=[('Imager left',60.7,67.3),('Imager right',128.7,142.7),('PC left',104.1,115.6),
     ('Mid shelf block',123.0,135.6),('Dislodger 1',13.0,14.3)]
def chart_inj():
    rows=len(INJ); rh=44; W=780; L=168; R=150; T=52; H=T+rows*rh+56
    pw=W-L-R; xmax=170.0
    X=lambda v: L+v/xmax*pw
    o=[f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Effect of injecting 1.7 times more peroxide on each box and on condensate">']
    o.append(f'<rect width="{W}" height="{H}" fill="#fff"/>')
    o.append(f'<text x="{L}" y="20" fill="{C_NOW}" font-size="13.5" font-weight="600">\u25a0 0.7 / 0.5 mL/min (as specified)</text>')
    o.append(f'<text x="{L+250}" y="20" fill="#7a2e0e" font-size="13.5" font-weight="600">\u25a0 1.2 / 1.0 mL/min</text>')
    o.append(f'<text x="{L}" y="38" fill="{INK2}" font-size="12.5">ppm inside the box at 30 min, cabinet as built</text>')
    for i,(nm,a,b) in enumerate(INJ):
        y=T+i*rh
        o.append(f'<text x="{L-12}" y="{y+17}" fill="{INK}" font-size="14.5" text-anchor="end">{esc(nm)}</text>')
        o.append(f'<rect x="{L}" y="{y+2}" width="{max(1.5,X(a)-L):.1f}" height="12" rx="3" fill="{C_NOW}"/>')
        o.append(f'<text x="{X(a)+7:.1f}" y="{y+12}" fill="{INK2}" font-size="12.5">{a:.0f}</text>')
        o.append(f'<rect x="{L}" y="{y+17}" width="{max(1.5,X(b)-L):.1f}" height="12" rx="3" fill="#7a2e0e"/>')
        o.append(f'<text x="{X(b)+7:.1f}" y="{y+27}" fill="{INK2}" font-size="12.5">{b:.0f}</text>')
        o.append(f'<text x="{W-R+22}" y="{y+20}" fill="{INK2}" font-size="13">\u00d7{b/a:.2f}</text>')
    o.append(f'<text x="{W-R+14}" y="{T-14}" fill="{INK2}" font-size="12.5">change</text>')
    yb=T+rows*rh+22
    o.append(f'<line x1="18" y1="{yb-14}" x2="{W-18}" y2="{yb-14}" stroke="#cfd8e1" stroke-dasharray="3 3"/>')
    o.append(f'<text x="{L-12}" y="{yb+17}" fill="{INK}" font-size="14.5" text-anchor="end" font-weight="600">Liquid on the walls</text>')
    sx=lambda g: L+g/44.0*pw
    o.append(f'<rect x="{L}" y="{yb+2}" width="{sx(16.7)-L:.1f}" height="12" rx="3" fill="{C_NOW}"/>')
    o.append(f'<text x="{sx(16.7)+7:.1f}" y="{yb+12}" fill="{INK2}" font-size="12.5">16.7 g</text>')
    o.append(f'<rect x="{L}" y="{yb+17}" width="{sx(37.8)-L:.1f}" height="12" rx="3" fill="#7a2e0e"/>')
    o.append(f'<text x="{sx(37.8)+7:.1f}" y="{yb+27}" fill="{INK2}" font-size="12.5">37.8 g</text>')
    o.append(f'<text x="{W-R+22}" y="{yb+20}" fill="#b91c1c" font-size="13" font-weight="600">\u00d72.26</text>')
    o.append('</svg>')
    return '\n'.join(o)

# ---------------------------------------------------------------- schematic
def schematic():
    W,H=780,330
    o=[f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Schematic: where the vapour enters the cabinet, before and after">']
    o.append(f'<rect width="{W}" height="{H}" fill="#fff"/>')
    def cab(ox,title,top):
        g=[]
        g.append(f'<text x="{ox+110}" y="22" fill="{INK}" font-size="14.5" font-weight="600" text-anchor="middle">{title}</text>')
        g.append(f'<rect x="{ox+30}" y="40" width="160" height="250" rx="6" fill="#f7fafc" stroke="#9fb0c0" stroke-width="1.6"/>')
        # shelves
        for yy in (110,180,240):
            g.append(f'<line x1="{ox+30}" y1="{yy}" x2="{ox+190}" y2="{yy}" stroke="#c3cfdb"/>')
        # imagers
        for xx in (44,118):
            g.append(f'<rect x="{ox+xx}" y="{62}" width="58" height="42" rx="3" fill="#fff" stroke="#8d9dac"/>')
        g.append(f'<text x="{ox+110}" y="{88}" fill="#7b8a99" font-size="11" text-anchor="middle">imagers</text>')
        # lower kit
        g.append(f'<rect x="{ox+44}" y="{192}" width="132" height="42" rx="3" fill="#fff" stroke="#8d9dac"/>')
        g.append(f'<rect x="{ox+44}" y="{248}" width="132" height="36" rx="3" fill="#fff" stroke="#8d9dac"/>')
        col = C_FIX if top else C_NOW
        if top:
            g.append(f'<circle cx="{ox+190}" cy="98" r="5" fill="{col}"/>')
            g.append(f'<circle cx="{ox+30}" cy="276" r="5" fill="#9333ea"/>')
            g.append(f'<path d="M {ox+196} 104 q 40 70 -60 90 q -90 18 -92 74" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="5 4" opacity=".65"/>')
            g.append(f'<text x="{ox+200}" y="86" fill="{col}" font-size="12.5" font-weight="600">vapour in here</text>')
            g.append(f'<text x="{ox+200}" y="102" fill="{INK2}" font-size="12">1522 mm up</text>')
            g.append(f'<text x="{ox+200}" y="262" fill="#7e22ce" font-size="12.5" font-weight="600">return down here</text>')
            g.append(f'<text x="{ox+200}" y="278" fill="{INK2}" font-size="12">140 mm up \u2014 same two ports,</text>')
            g.append(f'<text x="{ox+200}" y="294" fill="{INK2}" font-size="12">hoses the other way round</text>')
            for xx,yy in ((70,284),(150,284)):
                g.append(f'<path d="M {ox+xx} {yy} l 0 -26" stroke="#d97706" stroke-width="3.4" marker-end="url(#ar)"/>')

        else:
            g.append(f'<circle cx="{ox+30}" cy="276" r="5" fill="{col}"/>')
            g.append(f'<circle cx="{ox+190}" cy="98" r="5" fill="#9333ea"/>')
            g.append(f'<text x="{ox+200}" y="278" fill="{col}" font-size="12.5" font-weight="600">vapour in here</text>')
            g.append(f'<text x="{ox+200}" y="294" fill="{INK2}" font-size="12">140 mm up</text>')
            g.append(f'<text x="{ox+200}" y="94" fill="#7e22ce" font-size="12.5" font-weight="600">return up here</text>')
            g.append(f'<text x="{ox+200}" y="110" fill="#9aa7b4" font-size="12.5">top stays lean</text>')
        return '\n'.join(g)
    o.append('<defs><marker id="ar" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#d97706"/></marker></defs>')
    o.append(cab(10,'Today',False))
    o.append(cab(390,'With the hoses swapped',True))
    o.append(f'<text x="{W/2:.0f}" y="{H-6}" fill="#8a97a4" font-size="11.5" text-anchor="middle">Schematic \u2014 simplified and not to scale. The measured result is the chart above.</text>')
    o.append('</svg>')
    return '\n'.join(o)


# ---------------------------------------------------------------- chart: against 300 ppm
TGT=[('PC right',199,708,True),('Imager right',131,601,True),('PC left',100,600,True),
     ('Media warmer 1',93,552,True),('Media warmer 2',53,513,True),('Dislodger 2',93,466,True),
     ('Imager left',72,460,True),('Bottom block 238',229,438,True),('Bottom block 239',69,394,True),
     ('Mid shelf block',185,364,True),('Dislodger 1',26,350,True),
     ('RX Waste drawer',1,109,False),('RX Supply drawer',0,31,False)]
def chart_target():
    rows=len(TGT); rh=44; W=780; L=176; R=70; T=66; H=T+rows*rh+34
    pw=W-L-R; xmax=760.0
    X=lambda v: L+v/xmax*pw
    o=[f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="H2O2 in each enclosure against the 300 ppm target, today and with the recommended configuration">']
    o.append(f'<rect width="{W}" height="{H}" fill="#fff"/>')
    o.append(f'<text x="{L}" y="20" fill="{C_NOW}" font-size="13.5" font-weight="600">\u25a0 Today</text>')
    o.append(f'<text x="{L+90}" y="20" fill="{C_FIX}" font-size="13.5" font-weight="600">\u25a0 Hoses swapped + two floor fans + left-imager fan + 60 m\u00b3/h blower + 1.7 mL/min</text>')
    o.append(f'<text x="{L}" y="38" fill="{INK2}" font-size="12.5">ppm inside the enclosure, 15 min into the cycle, 25 \u00b0C</text>')
    yb=T-8; ye=T+rows*rh+4
    o.append(f'<rect x="{L}" y="{yb}" width="{X(300)-L:.1f}" height="{ye-yb}" fill="#fdf2f2"/>')
    o.append(f'<line x1="{X(300):.1f}" y1="{yb}" x2="{X(300):.1f}" y2="{ye}" stroke="#b91c1c" stroke-width="1.6" stroke-dasharray="5 4"/>')
    o.append(f'<text x="{X(300)+6:.1f}" y="{T-14}" fill="#b91c1c" font-size="12.5" font-weight="600">300 ppm target</text>')
    for v in (0,200,400,600):
        o.append(f'<text x="{X(v):.1f}" y="{ye+22}" fill="{INK2}" font-size="12" text-anchor="middle">{v}</text>')
    for i,(nm,a,b,ok) in enumerate(TGT):
        y=T+i*rh
        if not ok and (i==0 or TGT[i-1][3]):
            o.append(f'<line x1="18" y1="{y-7}" x2="{W-18}" y2="{y-7}" stroke="#cfd8e1" stroke-dasharray="3 3"/>')
        o.append(f'<text x="{L-12}" y="{y+17}" fill="{INK}" font-size="14.5" text-anchor="end">{esc(nm)}</text>')
        o.append(f'<rect x="{L}" y="{y+2}" width="{max(1.5,X(a)-L):.1f}" height="12" rx="3" fill="{C_NOW}"/>')
        o.append(f'<text x="{X(a)+7:.1f}" y="{y+12}" fill="{INK2}" font-size="12.5">{a}</text>')
        col=C_FIX if ok else '#b91c1c'
        o.append(f'<rect x="{L}" y="{y+17}" width="{max(1.5,X(b)-L):.1f}" height="12" rx="3" fill="{col}"/>')
        o.append(f'<text x="{X(b)+7:.1f}" y="{y+27}" fill="{INK2}" font-size="12.5">{b}</text>')
        o.append(f'<text x="{W-R+16}" y="{y+22}" fill="{"#15803d" if ok else "#b91c1c"}" font-size="15" font-weight="700">{"\u2713" if ok else "\u2717"}</text>')
    ysl=T+(rows-2)*rh+30
    o.append(f'<text x="{X(360):.1f}" y="{ysl}" fill="#b91c1c" font-size="12.5">sealed \u2014 no cycle setting reaches these</text>')
    o.append('</svg>')
    return '\n'.join(o)

out={'target':chart_target(),'profile':chart_profile(),'fans':chart_fans(),'inj':chart_inj(),'schematic':schematic()}
json.dump(out,io.open('/home/user/vhp/viz/svg.json','w',encoding='utf-8'))
print('ok', {k:len(v) for k,v in out.items()})
