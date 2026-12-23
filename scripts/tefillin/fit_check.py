"""Does the head strap, box or cap sink into any vanilla skull shape? Vanilla's blindfold is printed for comparison. A few seconds."""
import glob, os, sys, numpy as np; from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../pointed_hat'); from pdxio import read, GM
arr = lambda e, k, t=float: np.array(e.get(k), t).reshape(-1, 3); T = HERE + '/../../gfx/models/portraits/m_headgear/kehillah/tefillin_01/m_headgear_kehillah_tefillin_01'
ITEMS = {'tefillin': T + '.mesh', 'cap': T + '_cap.mesh', 'vanilla blindfold': GM + 'm_headgear/blindfold_01/m_headgear_special_blindfold_01.mesh'}
def outer(f): e = next(read(f).iter('mesh')); p, n = arr(e, 'p'), arr(e, 'n'); q = p - [0, 50, -.6]; k = ((n * q).sum(1) / np.linalg.norm(q, axis=1) > .5) & (p[:, 1] > 41); return p[k][::3]
P = {k: outer(f) for k, f in ITEMS.items()}
def job(f):
    e = next(read(f).iter('mesh')); p = arr(e, 'p'); t = p[arr(e, 'tri', int)] if e.get('tri') else None
    if t is None or len(p) != 2770: return None
    t = t[t[..., 1].max(1) > 40]; e1, e2 = t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]; o = np.array([0, 50, -.6]); s = o - t[:, 0]; q = np.cross(s, e1); w = (e2 * q).sum(1); r = {}
    for k, x in P.items():
        d = x - o; L = np.linalg.norm(d, axis=1); d = d / L[:, None]; h = np.cross(d[:, None], e2[None]); a = (e1[None] * h).sum(2); a = np.where(abs(a) < 1e-9, 1e-9, a); u = (s[None] * h).sum(2) / a; v = d @ q.T / a; z = w[None] / a
        z = np.where((u >= 0) & (v >= 0) & (u + v <= 1) & (z > 0), z, -1).max(1); g = L - z; r[k] = (g.min(), 100 * (g < 0).mean())
    return os.path.basename(f), r
if __name__ == '__main__':
    fs = [GM + 'male_head/male_head.mesh'] + [f for f in sorted(glob.glob(GM + 'male_head/blendshapes/*.mesh')) if 'no_portrait' not in f]
    with ProcessPoolExecutor(8) as ex: R = [x for x in ex.map(job, fs) if x]
    for k in P: q = sorted((round(r[k][0], 2), round(r[k][1], 1), n) for n, r in R); print(f'{k}: {len(R)} heads, sinks into {sum(a < 0 for a, _, _ in q)}; tightest (cm, % of points under):', q[:5])
