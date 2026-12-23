"""Skin vanilla portrait meshes and the tallis to a frame of a vanilla body animation (numpy only)."""
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../pointed_hat')
import numpy as np; from pdxio import read, GM
TAL = HERE + '/../../gfx/models/portraits/m_cloaks/kehillah/tallis_01/m_cloaks_kehillah_tallis_01'
C = {'western/nob_01': ('m_clothes_secular_western_nob_01', 'muscular'), 'mena/nob_01': ('m_clothes_secular_mena_nob_01', 'muscular'), 'gdp_western/com_01': ('m_clothes_sec_gdp_western_com_01', 'musc'), 'ep3_byzantine/era1_com_01': ('m_clothes_sec_ep3_byzantine_era1_com_01', 'musc')}
def arr(e, k, n, t=float): return np.array(e.get(k), t).reshape(-1, n)
def ms(f): return [e for e in read(f).iter('mesh') if e.get('p') and e.get('tri')]
def rot(q): x, y, z, w = q / np.linalg.norm(q); return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
class Pose:
    def __init__(s, anim, frac):
        sk = next(read(GM + 'male_body/male_body.mesh').iter('skeleton')); s.names = [b.tag for b in sk]; s.inv = []
        for b in sk: m = np.eye(4); m[:3] = np.array(b.get('tx')).reshape(4, 3).T; s.inv.append(m)
        par = [b.get('pa')[0] if b.get('pa') else -1 for b in sk]; s.M = [np.eye(4)] * len(par)
        if anim == 'bind': return
        a = read(GM + f'male_body/male_body_{anim}.anim'); info, sm = a.find('info'), a.find('samples'); n = info.get('sa')[0]; f = int(frac * (n - 1)); o = {'s': 0, 'q': 0, 't': 0}; loc = {}
        sl = len(list(info)[0].get('s')); st = {'s': sl, 'q': 4, 't': 3}; tot = {k: sum(st[k] for b in info if k in b.get('sa')[0]) for k in st}
        for b in info:
            val = {k: np.array(b.get(k), float) for k in 'sqt'}
            for k in 'sqt':
                if k in b.get('sa')[0]: i = f * tot[k] + o[k]; val[k] = np.array(sm.get(k)[i:i + st[k]], float); o[k] += st[k]
            m = np.eye(4); m[:3, :3] = rot(val['q']) * val['s']; m[:3, 3] = val['t']; loc[b.tag.split(':')[-1]] = m
        G = []
        for i, nme in enumerate(s.names): l = loc.get(nme); l = l if l is not None else np.linalg.inv(s.inv[i]) if par[i] < 0 else s.inv[par[i]] @ np.linalg.inv(s.inv[i]); G.append(G[par[i]] @ l if par[i] >= 0 else l)
        s.M = [g @ v for g, v in zip(G, s.inv)]
    def warp(s, e, p):
        k = e.find('skin'); n = len(k.get('ix')) // len(p); ix, w = np.array(k.get('ix')).reshape(-1, n), np.array(k.get('w')).reshape(-1, n); M = np.array(s.M); h = np.c_[p, np.ones(len(p))]
        return sum(np.einsum('nij,nj->ni', M[np.maximum(ix[:, i], 0)], h)[:, :3] * np.where(ix[:, i] >= 0, w[:, i], 0)[:, None] for i in range(n))
    def load(s, f, var=None):
        out = []
        for i, e in enumerate(ms(f)): p = arr(ms(var)[i], 'p', 3) if var else arr(e, 'p', 3); out.append((s.warp(e, p), arr(e, 'tri', 3, int), arr(e, 'u0', 2)))
        return out
    def head(s, f):
        c = np.array(s.M[s.names.index('bn_sp_cervical')]); return [((np.c_[arr(e, 'p', 3) + (0, 114.8, -5.9), np.ones(len(arr(e, 'p', 3)))] @ c.T)[:, :3], arr(e, 'tri', 3, int), arr(e, 'u0', 2)) for e in ms(f)]
    def body(s, f, only_hands=False):
        r = []
        for e in ms(f):
            p = arr(e, 'p', 3); t = arr(e, 'tri', 3, int); t = t[(abs(p[t][..., 0]) > 45).all(1)] if only_hands else t; r.append((s.warp(e, p), t, arr(e, 'u0', 2)))
        return r
    def clothes(s, k, sh=None): n, mu = C[k]; f = GM + 'm_clothes/' + k + '/' + n; return s.load(f + '.mesh', sh and f + '_bs_' + (mu if sh == 'musc' else sh) + '.mesh')
    def tallis(s, sh=None): return s.load(TAL + '.mesh', sh and TAL + f'_bs_{sh}.mesh')
