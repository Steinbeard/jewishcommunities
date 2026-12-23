"""How far does each head shape poke through the hat? Vanilla cap printed for comparison."""
import os, sys, glob, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pdxio import read, GM
V = lambda f: np.array(next(read(f).iter('mesh')).get('p')).reshape(-1, 3)
def tris(f): m = next(read(f).iter('mesh')); return V(f)[np.array(m.get('tri')).reshape(-1, 3)]
O = np.array([0, 50, -.6])
def reach(tr, d):                       # farthest hat surface along each ray from inside the skull
    best = np.full(len(d), -1.); e1, e2 = tr[:, 1] - tr[:, 0], tr[:, 2] - tr[:, 0]; s = O - tr[:, 0]
    for i, r in enumerate(d):
        h = np.cross(r, e2); a = (e1 * h).sum(1); a = np.where(abs(a) < 1e-9, 1e-9, a); u = (s * h).sum(1) / a; q = np.cross(s, e1); v = (q @ r) / a; t = (e2 * q).sum(1) / a
        k = (u >= -1e-6) & (v >= -1e-6) & (u + v <= 1 + 1e-6) & (t > 0); best[i] = t[k].max() if k.any() else -1
    return best
H = HERE + '/../../gfx/models/portraits/m_headgear/kehillah/pointed_hat_'
hats = {**{v: tris(H + v + '/m_headgear_kehillah_pointed_hat_' + v + '.mesh') for v in ('knob', 'plain', 'soft')}, 'vanilla cap': tris(GM + 'm_headgear/gdp/western_com_01/m_headgear_sec_gdp_western_com_01.mesh')}
base = V(GM + 'male_head/male_head.mesh'); idx = np.where(base[:, 1] > 53.5)[0]; res = {k: [] for k in hats}
files = [GM + 'male_head/male_head.mesh'] + sorted(glob.glob(GM + 'male_head/blendshapes/*.mesh'))
for f in files:
    p = V(f)
    if len(p) != len(base) or 'no_portrait' in f: continue
    d = p[idx] - O; L = np.linalg.norm(d, axis=1)
    for k, t in hats.items():
        c = reach(t, d / L[:, None]); c = np.where(c < 0, np.nan, c) - L; res[k].append((np.nanmin(c), os.path.basename(f), int((c < 0).sum())))
for k, r in res.items(): print(k, len(r), 'head shapes; tightest clearances (cm):', [(round(float(a), 2), b, n) for a, b, n in sorted(r)[:5]])
