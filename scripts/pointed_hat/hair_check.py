"""Share of hair above the rim that pokes out, using the shape hair takes under a "hat" tag.
Usage: hair_check.py knob|plain|soft|cap (cap = the vanilla cap, for comparison)."""
import glob, os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pdxio import read, GM
v = sys.argv[1]; O = np.array([0, 50, -.6]); rng = np.random.default_rng(1)
f = GM + 'm_headgear/gdp/western_com_01/m_headgear_sec_gdp_western_com_01.mesh' if v == 'cap' else HERE + f'/../../gfx/models/portraits/m_headgear/kehillah/pointed_hat_{v}/m_headgear_kehillah_pointed_hat_{v}.mesh'
m = next(read(f).iter('mesh')); tr = np.array(m.get('p')).reshape(-1, 3)[np.array(m.get('tri')).reshape(-1, 3)]
e1, e2 = tr[:, 1] - tr[:, 0], tr[:, 2] - tr[:, 0]; s = O - tr[:, 0]; q = np.cross(s, e1); eq = (e2 * q).sum(1); rows = []
def reach(r):
    h = np.cross(r, e2); a = (e1 * h).sum(1); a = np.where(abs(a) < 1e-9, 1e-9, a); u = (s * h).sum(1) / a; w = (q @ r) / a; t = eq / a
    k = (u >= 0) & (w >= 0) & (u + w <= 1) & (t > 0); return t[k].max() if k.any() else np.inf
for g in glob.glob(GM + 'm_hair/**/*_bs_hat.mesh', recursive=True):
    p = np.concatenate([np.array(x.get('p')).reshape(-1, 3) for x in read(g).iter('mesh') if x.get('p')])
    p = p[(p[:, 1] > 51.8 - .19 * (p[:, 2] + .6)) & (p[:, 1] < 62)]
    if len(p) < 20: continue
    p = p[rng.choice(len(p), min(250, len(p)), replace=False)] - O; L = np.linalg.norm(p, axis=1)
    over = np.array([l - reach(d) for d, l in zip(p / L[:, None], L)]); rows.append((round(100 * (over > 0).mean(), 1), round(max(over.max(), 0), 2), os.path.basename(g)[:-12]))
a = np.array([r[0] for r in rows]); print(v, len(a), 'hairs, mean', a.mean().round(2), '%; over 5%:', (a > 5).sum(), '; worst (percent, cm):', sorted(rows)[::-1][:5])
