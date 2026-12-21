"""Export M1 re-run fields for the web viewer.
Usage: export_web.py <case> <flowTimeDir> <transportOutDir> <webOutDir>
Writes: meta.json, dose.bin (uint8, dose / open-chamber median at that time, 0..2 -> 0..250),
        ppm.bin (uint8, ppm/2), stream.bin + stream.json (streamlines with speed)."""
import sys, os, json, glob, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from foamio import read_field

def gz(path, raw):
    """Write raw bytes as path + '.gz' (the web viewer unpacks them; Pages does not compress .bin)."""
    import gzip
    with open(path + '.gz', 'wb') as fh, gzip.GzipFile(fileobj=fh, mode='wb', mtime=0) as g:
        g.write(raw)
case, tdir, tout, web = sys.argv[1:5]
os.makedirs(web, exist_ok=True)
fl = np.load('/home/user/vhp/out/fluid.npy'); N = np.array(fl.shape)
lo = np.array([-0.469, -0.384, 0.0]); L = np.array([0.938, 0.768, 1.732]); d = L / N
gidx = np.nonzero(fl.transpose(2, 1, 0).ravel())[0]
gi = np.stack([gidx % N[0], (gidx // N[0]) % N[1], gidx // (N[0] * N[1])], 1)
meta = json.load(open('/home/user/vhp/out/geom_meta.json'))
# open-chamber mask: fluid cells not inside any enclosure box
xc = lo + (gi + 0.5) * d
inbox = np.zeros(len(gi), bool)
for b in meta['encl'].values():
    b = np.array(b) * 1e-3
    inbox |= np.all((xc >= b[[0, 2, 4]]) & (xc <= b[[1, 3, 5]]), 1)
openm = ~inbox
# ---------- downsample to 20 mm ----------
f = 2; M = -(-N // f)
def coarse(vals, fill=255):
    s = np.zeros(M.prod()); c = np.zeros(M.prod())
    j = gi // f; k = j[:, 0] + M[0] * (j[:, 1] + M[1] * j[:, 2])
    np.add.at(s, k, vals); np.add.at(c, k, 1)
    out = np.full(M.prod(), np.nan); ok = c >= 2; out[ok] = s[ok] / c[ok]
    return out
frames = sorted(glob.glob(f'{tout}/frame_*.npy'))
times = [int(os.path.basename(p)[6:11]) for p in frames]
dose = np.zeros((len(frames), M.prod()), np.uint8); ppmq = np.zeros_like(dose)
med_hist = []
for i, p in enumerate(frames):
    a = np.load(p)
    ppm, CT = a[0], a[1]
    med = np.median(CT); med_hist.append(float(med))  # same reference as the M1 report (median of all air cells)
    r = coarse(CT / max(med, 1e-9)); q = coarse(ppm)
    dose[i] = np.where(np.isnan(r), 255, np.clip(np.round(r * 125), 0, 250)).astype(np.uint8)
    ppmq[i] = np.where(np.isnan(q), 255, np.clip(np.round(q / 2), 0, 250)).astype(np.uint8)
gz(f'{web}/dose.bin', dose.tobytes()); gz(f'{web}/ppm.bin', ppmq.tobytes())
# ---------- streamlines from U ----------
U, _ = read_field(f'{case}/{tdir}/U', 3)
G = np.zeros((*N, 3), np.float32); G[gi[:, 0], gi[:, 1], gi[:, 2]] = U
FL = fl
def vel(p):
    i = np.floor((p - lo) / d - 0.5).astype(int); t = (p - lo) / d - 0.5 - i
    v = np.zeros((len(p), 3)); w_ok = np.zeros(len(p))
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                ii = np.clip(i + [dx, dy, dz], 0, N - 1)
                w = (t[:, 0] if dx else 1 - t[:, 0]) * (t[:, 1] if dy else 1 - t[:, 1]) * (t[:, 2] if dz else 1 - t[:, 2])
                v += w[:, None] * G[ii[:, 0], ii[:, 1], ii[:, 2]]
    return v
def inside(p):
    i = np.floor((p - lo) / d).astype(int)
    ok = np.all((i >= 0) & (i < N), 1)
    r = np.zeros(len(p), bool); r[ok] = FL[i[ok, 0], i[ok, 1], i[ok, 2]]; return r
rng = np.random.default_rng(1)
speed = np.linalg.norm(U, axis=1)
# seed: bias to faster cells + uniform, and a ring at the Puroxia inlet
cand = rng.choice(len(gi), 900, replace=False, p=(speed + speed.mean()) / (speed + speed.mean()).sum())
seeds = xc[cand]
inlet = np.array([-0.348, -0.375, 0.140]) + rng.normal(0, 0.012, (60, 3)) * [1, 0.2, 1]
seeds = np.vstack([seeds, inlet])
lines = []
for direction in (1, -1):
    p = seeds.copy(); alive = inside(p); pts = [p.copy()]
    for step in range(500):
        v = vel(p); s = np.linalg.norm(v, axis=1) + 1e-9
        h = 0.006 / s[:, None] * direction            # ~6 mm per step
        k2 = vel(p + 0.5 * h * v)
        p = np.where(alive[:, None], p + h * k2, p)
        alive &= inside(p) & (s > 1e-4)
        pts.append(np.where(alive[:, None], p, np.nan))
    P = np.stack(pts, 1)
    if direction == -1: P = P[:, ::-1]
    lines.append(P)
P = np.concatenate([lines[1][:, :-1], lines[0]], 1)  # backward + forward
out_pts = []; out_spd = []; offs = [0]
for k in range(len(P)):
    q = P[k][~np.isnan(P[k][:, 0])]
    if len(q) < 15: continue
    q = q[::2]
    out_pts.append(q); out_spd.append(np.linalg.norm(vel(q), axis=1)); offs.append(offs[-1] + len(q))
pts = (np.concatenate(out_pts) * 1000).astype(np.int16); spd = np.concatenate(out_spd).astype(np.float32)
gz(f'{web}/stream.bin', spd.tobytes() + pts.tobytes())  # float32 speeds first keeps alignment
json.dump(dict(grid=M.tolist(), cell_mm=(d * f * 1000).round(3).tolist(), lo_mm=(lo * 1000).tolist(), times_s=times,
               open_median_ppm_min=med_hist, dose_scale='uint8/125 = dose / open-chamber median (255 = solid)',
               ppm_scale='uint8*2 = ppm (255 = solid)', stream_offsets=offs, stream_npts=int(len(pts)),
               speed_p95=float(np.percentile(speed, 95)), speed_median=float(np.median(speed))),
          open(f'{web}/meta.json', 'w'))
print(case, 'frames', len(frames), 'grid', M, 'lines', len(offs) - 1, 'pts', len(pts), 'final median', med_hist[-1] if med_hist else None)
