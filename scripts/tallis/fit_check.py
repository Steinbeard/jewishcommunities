"""How much of the tallis ends up under the clothes? Every pose x garment, then every body shape. About a minute."""
import sys; from concurrent.futures import ProcessPoolExecutor
from posing import *; from scipy.spatial import cKDTree
POSES = ['idle_1', 'idle_2', 'idle_3', 'praying_standing', 'praying', 'reading', 'holding_scrolls', 'preaching_no_book']; NS, NQ = 97, 31
CLOAK = GM + 'm_cloaks/pam/catholic_hi_01/m_cloaks_rel_pam_catholic_hi_01'
def under(tal, parts, tol=.3):
    """depth (cm) of each tallis vertex behind the nearest garment surface; 0 = outside"""
    dep = np.zeros(len(tal)); best = np.full(len(tal), 1e9)
    for p, t, _ in parts:
        q = p[t]; n = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9; c = np.concatenate([q.mean(1)] + [q[:, i] * .6 + q.mean(1) * .4 for i in range(3)]); nn = np.tile(n, (4, 1))
        d, i = cKDTree(c).query(tal); s = ((tal - c[i]) * nn[i]).sum(1); k = d < best; best[k] = d[k]; dep[k] = np.where((s[k] < -tol) & (d[k] < 9), -s[k], 0)
    return dep
def job(a):
    pose, fr, cl, sh, what = a; P = Pose(pose, fr); g = P.clothes(cl, sh)
    if what == 'cloak': t = np.concatenate([x[0] for x in P.load(CLOAK + '.mesh', sh and CLOAK + f'_bs_{sh}.mesh')])
    else: t = P.tallis(sh)[0][0][:NS * NQ]
    d = under(t, g); return a, (d > 0).mean() * 100, d.max(), d
if __name__ == '__main__':
    jobs = [(p, f, c, None, w) for p in POSES for f in (.0, .5) for c in C for w in ('tallis', 'cloak')] + [('idle_1', .3, c, s, w) for c in C for s in ('fat', 'gaunt', 'musc', 'old', 'dwarf') for w in ('tallis', 'cloak')]
    with ProcessPoolExecutor(8) as ex: res = list(ex.map(job, jobs))
    def show(title, key, sel):
        print(title)
        for k in dict.fromkeys(key(r[0]) for r in res if sel(r[0])): row = lambda w: [r for r in res if sel(r[0]) and key(r[0]) == k and r[0][4] == w]; t, v = row('tallis'), row('cloak'); print(f'  {k:28s} tallis {np.mean([r[1] for r in t]):5.1f}% under, deepest {max(r[2] for r in t):4.1f} cm | vanilla cloak {np.mean([r[1] for r in v]):5.1f}%, {max(r[2] for r in v):4.1f} cm')
    show('poses', lambda a: a[0], lambda a: not a[3]); show('garments', lambda a: a[2], lambda a: not a[3]); show('body shapes', lambda a: a[3], lambda a: a[3])
    m = np.mean([r[3] > 0 for r in res if r[0][4] == 'tallis' and not r[0][3]], 0).reshape(NS, NQ); print('where (rows: hem..back..hem, cols: neck..outer edge), % of poses'); print((m[::6, ::3] * 100).round().astype(int))
