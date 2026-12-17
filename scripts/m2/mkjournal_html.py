# -*- coding: utf-8 -*-
"""Build the journal page's 'solution, step by step' section from the run outputs."""
import io, json
SV=json.load(io.open('/home/user/vhp/viz/journal_svg.json',encoding='utf-8'))
D=json.load(io.open('/home/user/vhp/viz/journal_numbers.json',encoding='utf-8'))

def esc(t): return t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')
def d(c,k): return D[c][k]
def f0(x): return f'{x:.0f}'
def arrow(a,b,unit=' ppm'): return f'{a:.0f} \u2192 <b>{b:.0f}</b>{unit}'

def fig(key,cap):
    return f'<figure style="margin:14px 0 6px">{SV[key]}</figure>\n<em class="cap">{cap}</em>\n'

def step(num,sid,title,plain,what,key,bullets,note=None,cap='',img=None,imgcap='',img2=None,imgcap2=''):
    h=[f'<h2 id="{sid}">{num} {title}</h2>']
    h.append(f'<div class="tldr"><b class="h">In plain words</b>{plain}</div>')
    h.append(f'<p><b>What changes:</b> {what}</p>')
    if img:
        h.append(f'<img src="media/{img}" alt="{esc(imgcap)}">\n<em class="cap">{imgcap}</em>')
    if img2:
        h.append(f'<img src="media/{img2}" alt="{esc(imgcap2)}">\n<em class="cap">{imgcap2}</em>')
    h.append('<ul>'+''.join(f'<li>{b}</li>' for b in bullets)+'</ul>')
    if note: h.append(f'<div class="note">{note}</div>')
    h.append('<details><summary>The same step box by box, in numbers</summary>\n'
             +fig(key,cap)+'</details>')
    return '\n'.join(h)

A1,FAN2,SWAP,SWAPB,MAXNF,MAX25,MAX30 = (D[c] for c in ('A1','FAN2','SWAP','SWAPB','MAXNF','MAX25','MAX30'))

P=[]
P.append('''<h1 id="m2">9. The solution, step by step <a class="top" href="#summary">\u2191 top</a></h1>
'''+open(__import__('os').path.join(__import__('os').path.dirname(__file__),'hero_journal.html')).read()+'''<div class="tldr"><b class="h">The whole fix in one minute</b>
Five changes, each one tested on its own. <b>Swap the two Puroxia hoses</b> so the cabinet is fed at the top and drained at the bottom; <b>stand two ordinary fans on the floor</b> blowing up; <b>open the Puroxia blower</b> from about 10 to 60 m\u00b3/h; <b>raise the injection</b> from 0.7 / 0.5 to 1.7 / 1.4 mL/min; and add <b>one 60 mm fan behind the left imager</b>. Together they take the cabinet from an open-chamber level of ''' + f'{A1["_open"]:.0f} ppm to {MAX25["_open"]:.0f} ppm' + ''' and the worst enclosure from ''' + f'{A1["_worst"]:.0f} ppm to {MAX25["_worst"]:.0f} ppm' + ''', with <b>11 of the 13 enclosures over 300 ppm</b>. The two that stay below are the sealed RX drawers, and nothing in the cycle can reach them.</div>''')

P.append(fig('schematic','Fig. 5 \u2014 Schematic of the cabinet as it runs today and with every recommended part in place. Not to scale; the measured results are in the charts below.'))

P.append(f'''<h2 id="m2-chain">9.1 One change at a time</h2>
<p>Each panel below compares two full simulations that differ in <b>exactly one thing</b>. Every panel uses
the same thirteen enclosures in the same order and the same 0\u2013800 ppm scale, so the panels can be read
against each other as well as within themselves. The bars are the mean H\u2082O\u2082 concentration in the air
<i>inside</i> each enclosure, 15 minutes into the cycle \u2014 the point by which the pattern is fixed
(section 5.6).</p>''')

P.append(fig('waterfall','Fig. 6 \u2014 The chain of simulations. Each point adds one change to the point before it. The open chamber is the median of the free air; the worst enclosure excludes the two sealed RX drawers.'))

P.append(f'''<table>
<tr><th>#</th><th>Case</th><th>What it adds</th><th class="n">Open chamber</th><th class="n">Worst enclosure</th><th class="n">Over 300 ppm</th></tr>
<tr><td>0</td><td><b>A1</b></td><td>the cabinet as it runs today</td><td class="n">{A1['_open']:.0f}</td><td class="n">{A1['_worst']:.0f}</td><td class="n">{A1['_n300']} / 13</td></tr>
<tr><td>1</td><td><b>FAN2</b></td><td>+ two floor fans</td><td class="n">{FAN2['_open']:.0f}</td><td class="n">{FAN2['_worst']:.0f}</td><td class="n">{FAN2['_n300']} / 13</td></tr>
<tr><td>2</td><td><b>SWAP</b></td><td>+ hoses swapped</td><td class="n">{SWAP['_open']:.0f}</td><td class="n">{SWAP['_worst']:.0f}</td><td class="n">{SWAP['_n300']} / 13</td></tr>
<tr><td>3</td><td><b>SWAPB</b></td><td>+ blower 10 \u2192 60 m\u00b3/h</td><td class="n">{SWAPB['_open']:.0f}</td><td class="n">{SWAPB['_worst']:.0f}</td><td class="n">{SWAPB['_n300']} / 13</td></tr>
<tr><td>4</td><td><b>MAXNF</b></td><td>+ injection 1.7 / 1.4 mL/min</td><td class="n">{MAXNF['_open']:.0f}</td><td class="n">{MAXNF['_worst']:.0f}</td><td class="n">{MAXNF['_n300']} / 13</td></tr>
<tr><td>5</td><td><b>MAX25</b></td><td>+ left-imager fan \u2014 <b>recommended</b></td><td class="n">{MAX25['_open']:.0f}</td><td class="n">{MAX25['_worst']:.0f}</td><td class="n">{MAX25['_n300']} / 13</td></tr>
<tr><td>\u2014</td><td><b>MAX30</b></td><td>the same at 30 \u00b0C (optional)</td><td class="n">{MAX30['_open']:.0f}</td><td class="n">{MAX30['_worst']:.0f}</td><td class="n">{MAX30['_n300']} / 13</td></tr>
</table>
<em class="cap">Table 15 \u2014 The seven simulations, in ppm at 15 minutes. Each row differs from the row above it in one thing only.</em>''')

P.append(step('9.2','m2-s1','Step 1 \u2014 two fans on the floor: the bottom of the cabinet comes alive, the top does not',
 'The cabinet\u2019s own fans only stir the top. Two fans standing on the floor, blowing upwards, stir the bottom as well, '
 'so vapour reaches the low shelves instead of sitting in the corners.',
 'Two fans of roughly 150 mm moving about 300 m\u00b3/h each, one in each front corner of the chamber floor, '
 'both blowing straight up. Nothing else changes \u2014 same ports, same cycle, same blower.',
 'step_FAN2',
 [f'The bottom of the cabinet comes alive: bottom block 239 {arrow(A1["bot_block_239"],FAN2["bot_block_239"])}, '
  f'media warmer 2 {arrow(A1["mediawarmer_2"],FAN2["mediawarmer_2"])}, RX Waste {arrow(A1["RX_waste"],FAN2["RX_waste"])}.',
  f'The top does <b>not</b> improve \u2014 imager left {arrow(A1["imager_L"],FAN2["imager_L"])} and imager right '
  f'{arrow(A1["imager_R"],FAN2["imager_R"])}, both <i>lower</i>. The fans pull fresh vapour down and the upper '
  'housings end up breathing the return air.',
  f'The open chamber itself falls, {arrow(A1["_open"],FAN2["_open"])}: more mixing means more contact with the walls, '
  'which consume peroxide.'],
 '<b>Honest reading:</b> on its own this step fixes the floor and costs the ceiling. It is in the recommendation '
 'because once the feed moves to the top (step 2) something has to carry the bottom, and this is what does it.',
 'Fig. 8 \u2014 Step 1, every enclosure: the cabinet as it runs today against the same cabinet with two floor fans added.',
 img='map_step1.png', imgcap='Fig. 7 — Step 1. Vertical cut through the cabinet 100 mm behind the centre line, 15 minutes into the cycle, straight from the run. Same view and same 0–800 ppm scale in every figure; the dashed black line is 300 ppm, so anything inside it is below target. Grey is solid; the two dark RX compartments are sealed.'))

P.append(step('9.3','m2-s2','Step 2 \u2014 swap the hoses: vapour now enters at the top, so the imagers and PCs meet it first',
 'Peroxide is used up as it travels, so the cabinet is always richest where the vapour comes in. Today it comes in '
 'at the floor. Feed it at the top instead and the rich end of the cabinet moves to where the instrument housings are.',
 'The supply hose goes onto the upper port (top right, 1522 mm above the floor) and the return hose onto the lower '
 'one (bottom left, 140 mm). <b>No new part at all</b> \u2014 the cabinet already has both ports. Floor fans stay, '
 'cycle unchanged.',
 'step_SWAP',
 [f'Every upper housing gains: imager left {arrow(FAN2["imager_L"],SWAP["imager_L"])}, imager right '
  f'{arrow(FAN2["imager_R"],SWAP["imager_R"])}, PC left {arrow(FAN2["pc_L"],SWAP["pc_L"])}, PC right '
  f'{arrow(FAN2["pc_R"],SWAP["pc_R"])}.',
  f'The worst enclosure outside the RX drawers goes {arrow(FAN2["_worst"],SWAP["_worst"])}.',
  f'The open chamber goes <i>up</i>, {arrow(FAN2["_open"],SWAP["_open"])} \u2014 the only change tested that improves '
  'evenness without trading away concentration.',
  'It also makes the cabinet flat: feeding high and extracting low gives one draught down through the whole volume, '
  'rather than a short circuit between two ports at the same height.'],
 '<b>Why not a guide pipe instead?</b> A pipe from the existing low nozzle to the top of the cabinet does the same '
 'job (section 9.9 and <a href="https://github.com/yogisetiawan-eng/VHP-Vapor-Distribution-Simulation-/blob/main/docs/06-inlet-pipe.md">chapter 6</a>), '
 'but it feeds high <i>and</i> extracts high, so the cabinet goes top-heavy, and 1.8 m of unheated tube would condense '
 'vapour inside itself \u2014 which the simulation, treating the pipe as lossless, does not even penalise. The swap keeps '
 'the vapour inside the Puroxia\u2019s own heated hose.',
 'Fig. 10 \u2014 Step 2, every enclosure: with the floor fans in both cases, hoses as today against hoses swapped.',
 img='map_step2.png', imgcap='Fig. 9 — Step 2. Vertical cut through the cabinet 100 mm behind the centre line, 15 minutes into the cycle, straight from the run. Same view and same 0–800 ppm scale in every figure; the dashed black line is 300 ppm, so anything inside it is below target. Grey is solid; the two dark RX compartments are sealed.'))

P.append(step('9.4','m2-s3','Step 3 \u2014 open the blower: the peroxide stops condensing at the nozzle, so more of it arrives',
 'The generator pushes all of its peroxide through a small stream of air. That stream is already as wet as it can be, '
 'so a good part of the peroxide condenses at the nozzle instead of reaching the cabinet. Give it more air to come in '
 'on and the same peroxide arrives as vapour.',
 'The Puroxia blower goes from speed 1 (about 10 m\u00b3/h) to about 60 m\u00b3/h. The injection rate is <b>unchanged</b> '
 'in this step, so what you see is the effect of the carrier air alone.',
 'step_SWAPB',
 [f'Open chamber {arrow(SWAP["_open"],SWAPB["_open"])} and chamber mean {arrow(SWAP["_mean"],SWAPB["_mean"])}, '
  'with not one drop more peroxide injected. Enclosures over 300 ppm go from '
  f'{SWAP["_n300"]} to {SWAPB["_n300"]} of 13.',
  f'<b>The condensate collapses, {SWAPB["_cond_g"]:.1f} g against {SWAP["_cond_g"]:.1f} g</b> at 15 minutes. That is the '
  'mechanism made visible: peroxide that used to land as liquid at the inlet now stays in the air.',
  f'It does <b>not</b> help the left imager, {arrow(SWAP["imager_L"],SWAPB["imager_L"])}. That housing barely exchanges '
  'air with the cabinet whatever the chamber is doing, which is what step 5 is for.'],
 '<b>This step is what makes step 4 possible.</b> At 10 m\u00b3/h the air leaving the nozzle at 1.2 mL/min is already '
 'about 1.3\u00d7 saturated, so the extra peroxide lands as liquid within centimetres of the inlet \u2014 which is why '
 'raising the rate on its own had failed. At 60 m\u00b3/h the same feed enters diluted and below saturation.',
 'Fig. 12 \u2014 Step 3, every enclosure: hoses swapped and floor fans in both cases, blower 10 m\u00b3/h against 60 m\u00b3/h, same injection rate.',
 img='map_step3.png', imgcap='Fig. 11 — Step 3. Vertical cut through the cabinet 100 mm behind the centre line, 15 minutes into the cycle, straight from the run. Same view and same 0–800 ppm scale in every figure; the dashed black line is 300 ppm, so anything inside it is below target. Grey is solid; the two dark RX compartments are sealed.'))

P.append(step('9.5','m2-s4','Step 4 \u2014 raise the injection: the whole cabinet lifts at once, the left imager included',
 'This is the only change that raises <i>how much</i> peroxide there is. It cannot change who gets it \u2014 that is '
 'settled by the airflow \u2014 but with the blower open it lifts the whole cabinet at once.',
 'Conditioning and dwell go from 0.7 / 0.5 mL/min to <b>1.7 / 1.4 mL/min</b>. Everything else is as step 3.',
 'step_MAXNF',
 [f'Open chamber {arrow(SWAPB["_open"],MAXNF["_open"])}, and {MAXNF["_n300"]} of the 13 enclosures now clear 300 ppm.',
  'Two numbers set the level and neither is saturation: the cabinet has 27.5 m\u00b2 of reactive surface, which at the '
  'decomposition rate used here consumes about 50 m\u00b3/h of vapour, and injection balances that sink. At 0.7 mL/min '
  'the balance sits near 240 ppm, which is where every standard-profile run ends up.',
  'Saturation is not the limit either: at 25 \u00b0C and 40 % RH the air can hold about 711 ppm before condensing '
  '(1002 ppm at 30 \u00b0C).',
  f'The one enclosure this does not rescue is the left imager, {arrow(SWAPB["imager_L"],MAXNF["imager_L"])} \u2014 '
  'which is what step 5 is for.'],
 '<b>Proof that rate and distribution are independent.</b> Earlier, raising injection on its own (case INJHI, at the '
 'original blower setting) multiplied <i>every single</i> enclosure by the same \u00d71.10 and made 2.3 times the '
 'condensate. A uniform factor is exactly what a change of amount looks like; it cannot close a gap between boxes.',
 'Fig. 14 \u2014 Step 4, every enclosure: everything else as step 3, injection 0.7 / 0.5 against 1.7 / 1.4 mL/min.',
 img='map_step4.png', imgcap='Fig. 13 — Step 4. Vertical cut through the cabinet 100 mm behind the centre line, 15 minutes into the cycle, straight from the run. Same view and same 0–800 ppm scale in every figure; the dashed black line is 300 ppm, so anything inside it is below target. Grey is solid; the two dark RX compartments are sealed.'))

P.append(step('9.6','m2-s5','Step 5 \u2014 one 60 mm fan behind the left imager: the last cold box goes 192 \u2192 460 ppm',
 'The supply port is on the right, and the ceiling flow runs down on the right and back up on the left. The left '
 'imager sits in that return and barely exchanges air with the room around it. One small fan pushing into the slot '
 'it already has fixes that one box.',
 'A 60 mm fan in the rear gap behind the <b>left</b> imager, blowing forward into the slot in its back face. '
 'Nothing else changes.',
 'step_MAX25',
 [f'Left imager {arrow(MAXNF["imager_L"],MAX25["imager_L"])} \u2014 the whole point of the step.',
  f'The worst enclosure outside the RX drawers therefore goes {arrow(MAXNF["_worst"],MAX25["_worst"])}, and the count '
  f'over 300 ppm goes from {MAXNF["_n300"]} to {MAX25["_n300"]} of 13.',
  'The number that matters is the housing\u2019s <b>exchange ratio</b>: what it holds inside divided by the air just '
  'outside it. Without the fan that ratio is 0.32, and it stays near a third however the rest of the cabinet is run '
  '\u2014 0.36 today, 0.40 with the hoses swapped, 0.31 with the blower open, 0.32 with the injection raised. With the '
  'fan it is <b>0.79</b>. Nothing else in the study moves it.',
  'The cause is the flow outside the housing, not its opening. Measured at the ceiling: +0.30 m/s upward over the '
  'left half and \u22120.30 m/s downward over the right, because the HEPA discharge covers the right half and the fan '
  'return the left. At 5 mm the CAD gives the <i>left</i> imager a 225 cm\u00b2 rear opening and the right one only '
  '2.5 cm\u00b2 \u2014 so opening size is not what separates them.',
  'Moving the feed to the top-left wall instead was tested (case SWAPL) and does not work: the air outside the left '
  'imager rose from 266 to 338 ppm and the air inside only from 106 to 147 \u2014 the ratio between them barely moved, '
  '0.40 to 0.44.'],
 '<b>This is the one part that needs power inside the chamber</b> \u2014 a low-voltage lead through an existing cable '
 'entry, or a battery pack rated for the cycle. It is also the only part that is not simply set down on a shelf, '
 'which is why it was tested last and kept only after the no-fan case (MAXNF) proved it necessary.',
 'Fig. 17 \u2014 Step 5, every enclosure: everything else identical, without and with the small fan behind the left imager.',
 img='map_step5.png', imgcap='Fig. 15 — Step 5. Vertical cut through the cabinet 100 mm behind the centre line, 15 minutes into the cycle, straight from the run. Same view and same 0–800 ppm scale in every figure; the dashed black line is 300 ppm, so anything inside it is below target. Grey is solid; the two dark RX compartments are sealed.',
 img2='map_imagers.png', imgcap2='Fig. 16 — The same step seen from above, a horizontal cut at 1.40 m through both imager housings. The right one is already green; the left one is the only cold box left, and the fan is what fills it.'))

P.append(step('9.7','m2-s6','Optional \u2014 warm to 30 \u00b0C: more vapour in the air and less liquid on the walls',
 'Warmer air holds more of both vapours before anything condenses. The same cycle then gets further on less liquid.',
 'Chamber air and walls at 30 \u00b0C instead of 25 \u00b0C. No other change.',
 'step_MAX30',
 [f'Open chamber {arrow(MAX25["_open"],MAX30["_open"])}, and the share of the open chamber still under 300 ppm falls '
  f'from {MAX25["_below300"]*100:.1f} % to {MAX30["_below300"]*100:.1f} %.',
  f'Condensate falls at the same time, {MAX25["_cond_g"]:.1f} g \u2192 {MAX30["_cond_g"]:.1f} g in the first 15 minutes \u2014 '
  'the only change in the study that improves both at once.',
  'It is optional because the 300 ppm target is already met at 25 \u00b0C. Take it if the instruments tolerate 30 \u00b0C.'],
 '<b>Caveat:</b> the wall decomposition rate may itself rise with temperature, which the model does not capture. '
 'Treat the 30 \u00b0C gain as the direction of the effect rather than its exact size.',
 'Fig. 19 \u2014 Optional step, every enclosure: the recommended configuration at 25 \u00b0C against the same at 30 \u00b0C.',
 img='map_step6.png', imgcap='Fig. 18 — Optional step. Vertical cut through the cabinet 100 mm behind the centre line, 15 minutes into the cycle, straight from the run. Same view and same 0–800 ppm scale in every figure; the dashed black line is 300 ppm, so anything inside it is below target. Grey is solid; the two dark RX compartments are sealed.'))

P.append(f'''<h2 id="m2-total">9.8 Everything together</h2>
<p>The same comparison, today against the full recommendation, on the same view and the same scale as every
   figure above.</p>
<img src="media/map_total.png" alt="The cabinet today against the recommended configuration, same cut and scale">
<em class="cap">Fig. 20 \u2014 Today against the recommendation. Vertical cut through the cabinet 100 mm behind the centre line, 15 minutes into the cycle, straight from the run; dashed black line is 300 ppm. The two dark RX compartments are sealed in both.</em>
{fig('step_TOTAL','Fig. 21 \u2014 Today against the recommendation, every enclosure. Same scale as Figs. 8, 10, 12, 14, 17 and 19.')}
<table>
<tr><th>Measure</th><th class="n">Today</th><th class="n">Recommended</th></tr>
<tr><td>Open chamber, median ppm</td><td class="n">{A1['_open']:.0f}</td><td class="n">{MAX25['_open']:.0f}</td></tr>
<tr><td>Chamber mean, ppm</td><td class="n">{A1['_mean']:.0f}</td><td class="n">{MAX25['_mean']:.0f}</td></tr>
<tr><td>Worst enclosure outside the RX drawers, ppm</td><td class="n">{A1['_worst']:.0f}</td><td class="n">{MAX25['_worst']:.0f}</td></tr>
<tr><td>Enclosures at or above 300 ppm</td><td class="n">{A1['_n300']} / 13</td><td class="n">{MAX25['_n300']} / 13</td></tr>
<tr><td>Share of the open chamber under 300 ppm</td><td class="n">{A1['_below300']*100:.1f} %</td><td class="n">{MAX25['_below300']*100:.1f} %</td></tr>
<tr><td>Condensate at 15 min, g</td><td class="n">{A1['_cond_g']:.1f}</td><td class="n">{MAX25['_cond_g']:.1f}</td></tr>
<tr><td>Puroxia probe reading, ppm</td><td class="n">{A1['_sensor']:.0f}</td><td class="n">{MAX25['_sensor']:.0f}</td></tr>
</table>
<em class="cap">Table 16 \u2014 Today against the recommendation, at 15 minutes into the cycle.</em>''')

P.append(f'''<h2 id="m2-not">9.9 What is <i>not</i> solved, and what was ruled out</h2>
<div class="dead"><b>The two RX drawer compartments cannot reach 300 ppm, and not by any cycle setting.</b>
Re-checking the production CAD at 5 mm, RX Supply (99 litres) and RX Waste (78 litres) are closed volumes \u2014 together
about a fifth of the cabinet\u2019s air \u2014 with no opening at all. In the recommended configuration they sit at
{MAX25['RX_supply']:.0f} and {MAX25['RX_waste']:.0f} ppm, which is 0.06 and 0.20 of the air immediately around them.
To put 300 ppm inside them through those ratios the open chamber would have to reach about <b>4700</b> and
<b>1500 ppm</b> \u2014 past what the air can hold at any workable temperature, and past the 1000 ppm cut-out. Every RX
figure in every case already assumes a 125 \u00d7 25 mm slot that the CAD does not contain; measured as drawn they
receive nothing.</div>
<p>There are three honest options, and all three are changes to the cabinet rather than to the cycle:</p>
<ol>
<li><b>Empty the drawers</b> and treat their contents in the open chamber.</li>
<li><b>Run a feed duct in</b> through a new port.</li>
<li><b>Cut a permanent vent.</b></li>
</ol>
<div class="read"><b>One cycle settles which is needed.</b> Put an H\u2082O\u2082 chemical indicator strip inside each RX
drawer, close the cabinet and run a normal IS FLO cycle. If the strips change colour, the compartments breathe
through gaps the CAD leaves out \u2014 drawer slides, cable entries, panel seams \u2014 and they can be modelled and treated
properly.</div>
<table>
<tr><th style="width:28%">Ruled out</th><th>Why</th></tr>
<tr><td><b>A longer cycle</b></td><td>The distribution is fixed within the first 15 minutes and does not shift over the remaining 135 (section 5.6).</td></tr>
<tr><td><b>Setpoints on their own</b></td><td>Raising injection at the original blower multiplied every enclosure by the same \u00d71.10 and made 2.3\u00d7 the condensate.</td></tr>
<tr><td><b>Slower or reversed built-in fans</b></td><td>At 50 % the right imager fell from 0.64 to 0.39 of chamber dose with no gain anywhere; reversing them left the imagers at 0.41 and 0.26 \u2014 worse than doing nothing.</td></tr>
<tr><td><b>Fans at the imager openings</b></td><td>Three placements simulated; all stalled near 0.6 of chamber dose. A free fan at an opening mostly recirculates the housing\u2019s own air \u2014 of the 51 m\u00b3/h one fan moved, only 5.5 m\u00b3/h was fresh.</td></tr>
<tr><td><b>Feed hoses into the imagers</b></td><td>They work (imagers to 190 and 140 ppm) but need two inline fans, two taped joints inside the instrument housings and a refit every cycle. Yose: not practical.</td></tr>
<tr><td><b>An inlet guide pipe</b></td><td>Works, but leaves the cabinet top-heavy (165\u2013458 ppm), puts the Puroxia probe in the zone it enriches where it reads 2.2\u00d7 the chamber mean, and adds 1.8 m of unheated tube to the vapour path.</td></tr>
</table>
<em class="cap">Table 17 \u2014 What was tested and rejected, with the measured reason.</em>''')

P.append(f'''<h2 id="m2-params">9.10 The settings to run it with</h2>
<table>
<tr><th style="width:26%">Parameter</th><th style="width:22%">Value</th><th>Note</th></tr>
<tr><td>Chamber air temperature</td><td>\u2265 25 \u00b0C</td><td>Simulated isothermal at 25 \u00b0C. 30 \u00b0C is better on both level and condensate.</td></tr>
<tr><td>Starting relative humidity</td><td>40 % RH</td><td>The IS FLO conditioning target, unchanged.</td></tr>
<tr><td>H\u2082O\u2082 solution / vaporiser</td><td>35 % / 125 \u00b0C</td><td>Unchanged.</td></tr>
<tr><td><b>Conditioning</b></td><td><b>1.7 mL/min</b> \u00d7 3000 s</td><td>Raised from 0.7. Only possible with the blower open.</td></tr>
<tr><td><b>Dwell</b></td><td><b>1.4 mL/min</b> \u00d7 6000 s</td><td>Raised from 0.5.</td></tr>
<tr><td><b>Blower</b></td><td><b>\u2248 60 m\u00b3/h</b></td><td>Raised from speed 1 (\u2248 10 m\u00b3/h). Carries the higher rate without supersaturating the nozzle.</td></tr>
<tr><td>Target RH / max RH</td><td>40 % / 65 %</td><td>Unchanged, but watch them \u2014 see the caveats below.</td></tr>
<tr><td>Max / safe concentration</td><td>1000 / 1 ppm</td><td>Unchanged.</td></tr>
<tr><td><b>Vapour supply hose</b></td><td><b>upper port</b>, z 1522 mm</td><td>The return port today (top right of the front panel).</td></tr>
<tr><td><b>Return hose</b></td><td><b>lower port</b>, z 140 mm</td><td>The supply port today (bottom left).</td></tr>
<tr><td><b>Floor fan 1</b></td><td>\u2248 150 mm, \u2248 300 m\u00b3/h, up</td><td>Centre 124 mm from the left wall, 159 mm from the front panel, hub \u2248 300 mm above the floor.</td></tr>
<tr><td><b>Floor fan 2</b></td><td>\u2248 150 mm, \u2248 300 m\u00b3/h, up</td><td>Centre 744 mm from the left wall, same depth and height.</td></tr>
<tr><td><b>Left-imager fan</b></td><td>\u2248 60 mm, into the rear slot</td><td>In the rear gap behind the left imager; simulated as 3 m/s over a 60 \u00d7 60 mm face.</td></tr>
<tr><td>Built-in top fans</td><td><b>100 %</b></td><td>4 \u00d7 150 mm, \u2248 458 m\u00b3/h. Never 50 %, never reversed.</td></tr>
</table>
<em class="cap">Table 18 \u2014 The parameters the recommended case was simulated with.</em>
<div class="read"><b>Three things to check before a validation run.</b>
<b>(1)</b> The Puroxia probe now reads {MAX25['_sensor']:.0f} ppm against a {MAX25['_mean']:.0f} ppm chamber mean \u2014 honest,
but halfway to the 1000 ppm cut-out. If a real unit trips early, back the conditioning rate off a step; the
distribution will not change.
<b>(2)</b> Condensate rises from {A1['_cond_g']:.1f} g to {MAX25['_cond_g']:.1f} g in the first 15 minutes; 30 \u00b0C brings it
back to {MAX30['_cond_g']:.1f} g.
<b>(3)</b> IS FLO is specified with the inlet <i>low</i>, so the swap is a deviation for Puroxia to sign off, and the
supply hose must stay heated over its longer run.</div>
<div class="note"><b>And the standing caveat.</b> The wall decomposition rate k_w = 5 \u00d7 10\u207b\u2074 m/s is assumed and has
never been calibrated against a real cycle (section 7). Comparisons <i>between</i> these cases are solid, because
every case shares the same assumption; the absolute ppm figures are not, and a measured cycle is what would turn
them into predictions.</div>''')

io.open('/home/user/vhp/viz/journal_section.html','w',encoding='utf-8').write('\n\n'.join(P))
print('ok', sum(len(x) for x in P))
