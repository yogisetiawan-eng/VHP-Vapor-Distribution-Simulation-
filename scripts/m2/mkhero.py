"""Hero figure: today (A1) vs recommended (MAX25), every enclosure pass/fail against 300 ppm.
Usage: python mkhero.py <results_dir> <geom_meta.json> <out.png>"""
import sys, json, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
res, metaf, out = sys.argv[1:4]
meta = json.load(open(metaf)); TH = 300
def boxes(case, key):
    d = np.load(f'{res}/{case}/results.npz'); xc = d['xc']; p = d[key]; v = {}
    for k, b in meta['encl'].items():
        b = np.array(b) * 1e-3; m = np.all((xc >= b[[0, 2, 4]]) & (xc <= b[[1, 3, 5]]), 1)
        v[k] = float(p[m].mean())
    return v
A = boxes('A1', 'ppm_900'); B = boxes('MAX25', 'ppm_900')
A_end = boxes('A1', 'ppm_9000')
assert sum(x >= TH for x in A_end.values()) == 0
# schematic tile layout (x0, y0, w, h) in cabinet units, y up; not to scale
W = 1.25; G = .1; R = W + G  # column width, gap, right column origin
q = (W - .06) / 4
L = {'imager_L': (0, 2.0, .76, .9), 'pc_L': (.8, 2.0, .45, .9),
     'pc_R': (R, 2.0, .45, .9), 'imager_R': (R + .49, 2.0, .76, .9),
     'mid_block': (0, 1.05, W, .85), 'RX_supply': (R, 1.05, W, .85),
     'bot_block_238': (0, 0, W / 2 - .02, .95), 'bot_block_239': (W / 2 + .02, 0, W / 2 - .02, .95),
     'RX_waste': (R, .5, W, .45),
     'mediawarmer_1': (R, 0, q, .45), 'mediawarmer_2': (R + q + .02, 0, q, .45),
     'dislodger_1': (R + 2 * (q + .02), 0, q, .45), 'dislodger_2': (R + 3 * (q + .02), 0, q, .45)}
N = {'imager_L': 'Imager\nleft', 'pc_L': 'PC\nleft', 'pc_R': 'PC\nright', 'imager_R': 'Imager\nright',
     'mid_block': 'Mid shelf block', 'RX_supply': 'RX Supply drawer\n(sealed)', 'bot_block_238': 'Bottom\nblock 238',
     'bot_block_239': 'Bottom\nblock 239', 'RX_waste': 'RX Waste drawer (sealed)', 'mediawarmer_1': 'Warmer\n1',
     'mediawarmer_2': 'Warmer\n2', 'dislodger_1': 'Dislodger\n1', 'dislodger_2': 'Dislodger\n2'}
GOOD, BAD = '#15803d', '#c81e1e'
fig, axs = plt.subplots(1, 2, figsize=(13, 7.4), dpi=150)
for ax, v, title in ((axs[0], A, 'The cabinet as it runs today'), (axs[1], B, 'The recommended setup')):
    n = sum(x >= TH for x in v.values())
    ax.add_patch(FancyBboxPatch((-.08, -.08), 2 * W + G + .16, 3.06, boxstyle='round,pad=0,rounding_size=.04',
                                fc='#f1f5f9', ec='#94a3b8', lw=1.5))
    for k, (x, y, w, h) in L.items():
        ok = v[k] >= TH
        ax.add_patch(FancyBboxPatch((x + .01, y + .01), w - .02, h - .02, boxstyle='round,pad=0,rounding_size=.03',
                                    fc=GOOD if ok else BAD, ec='white', lw=2))
        small = h < .5
        ax.text(x + w / 2, y + h * (.66 if not small else .7), N[k],
                ha='center', va='center', color='white', fontsize=(9 if w > .5 else 6.5) if small else 10, linespacing=1.0)
        ax.text(x + w / 2, y + h * (.26 if not small else .2), f'{"✓" if ok else "✗"} {v[k]:.0f}',
                ha='center', va='center', color='white', fontsize=(12 if w > .5 else 10) if small else 16, fontweight='bold')
    ax.set_xlim(-.12, 2 * W + G + .12); ax.set_ylim(-.12, 3.62); ax.set_aspect('equal'); ax.axis('off')
    ax.text(W + G / 2, 3.42, title, ha='center', fontsize=15, fontweight='bold', color='#0f172a')
    ax.text(W + G / 2, 3.13, f'{n} of 13 enclosures reach 300 ppm', ha='center', fontsize=17, fontweight='bold',
            color=GOOD if n > 6 else BAD)
fig.text(.5, .035, 'Each tile is one enclosure inside the cabinet, placed where it sits (front view, not to scale). '
         'Number = mean H\u2082O\u2082 inside, ppm, 15 min into the cycle.\n'
         'Green \u2713 = at or above 300 ppm, red \u2717 = below. Today no enclosure reaches 300 ppm at any point of the '
         '2.5 h cycle. The two RX drawers are sealed and stay red in both.',
         ha='center', fontsize=9.5, color='#334155')
plt.subplots_adjust(left=.01, right=.99, top=.99, bottom=.09, wspace=.04)
fig.savefig(out, facecolor='white')
print('A1', sum(x >= TH for x in A.values()), 'MAX25', sum(x >= TH for x in B.values()))
