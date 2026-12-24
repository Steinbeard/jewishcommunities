"""Build the shoulder tallis (.mesh, body shapes, textures, .asset) for CK3 male portraits.

A rectangular shawl: long axis from the left front hem, over the shoulders behind the neck, to the
right front hem. It is laid over the convex front/top/back outline of several vanilla garments, so
it clears all of them. Space is the game's body space: Y up, face toward -Z, about centimetres.
The game tints it through vanilla's cloaks gene (scripts/kehillah_build_barbershop.py). Skin weights and body shapes are borrowed from a vanilla cloak and vanilla clothes.
Needs numpy, scipy, Pillow and the IO PDX Mesh add-on (see ../pointed_hat/pdxio.py).
"""
import os, sys, io, struct, copy
import numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter1d, gaussian_filter, map_coordinates
from scipy.interpolate import PchipInterpolator
from scipy.spatial import ConvexHull, cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../pointed_hat')
from pdxio import read, write, GM
MOD = os.path.abspath(HERE + '/../..'); NAME = 'm_cloaks_kehillah_tallis_01'; REL = 'gfx/models/portraits/m_cloaks/kehillah/tallis_01/'
OUT = MOD + '/' + REL; WORK = HERE + '/out/'
CLOTHES = {k: GM + 'm_clothes/' + k + '/' + v for k, v in {
    'western/nob_01': 'm_clothes_secular_western_nob_01', 'mena/nob_01': 'm_clothes_secular_mena_nob_01',
    'gdp_western/com_01': 'm_clothes_sec_gdp_western_com_01', 'ep3_byzantine/era1_com_01': 'm_clothes_sec_ep3_byzantine_era1_com_01'}.items()}
CLOAK = GM + 'm_cloaks/pam/catholic_hi_01/m_cloaks_rel_pam_catholic_hi_01'
V = lambda e, k='p', n=3: np.array(e.get(k), float).reshape(-1, n)
def meshes(f): return [e for e in read(f).iter('mesh') if e.get('p') and e.get('tri')]
def surface(f, step=1.0):
    """Points spread over a mesh, about one per cm."""
    out = []
    for e in meshes(f):
        p = V(e)[np.array(e.get('tri')).reshape(-1, 3)]; k = int(np.ceil(np.linalg.norm(p - np.roll(p, 1, 1), axis=2).max() / step)); k = min(k, 14)
        a, b = np.meshgrid(np.arange(k + 1) / k, np.arange(k + 1) / k); m = a + b <= 1 + 1e-9; a, b = a[m], b[m]
        out.append((p[:, None, 0] * (1 - a - b)[None, :, None] + p[:, None, 1] * a[None, :, None] + p[:, None, 2] * b[None, :, None]).reshape(-1, 3))
    return np.concatenate(out)

# ---- the outline the cloth lies on: for each x, a curve (z, y) measured in cm from its highest point
XS = np.arange(-44, 44.1, 1.0); MS = np.arange(-75, 90.1, 1.0); GAP = 1.4
def outline():
    pts = np.concatenate([surface(f + '.mesh') for f in CLOTHES.values()] + [surface(GM + 'male_body/male_body.mesh')])
    pts = pts[(pts[:, 1] > 62) & ~((pts[:, 1] > 143.5) & (abs(pts[:, 0]) < 9))]
    S = np.zeros((len(XS), len(MS), 2))
    for i, x in enumerate(XS):
        q = pts[abs(pts[:, 0] - x) < 1.6][:, [2, 1]]; h = q[ConvexHull(q).vertices]
        top = h[h[:, 1].argmax()]; fr = h[h[:, 0] <= top[0]]; bk = h[h[:, 0] >= top[0]]
        fr = fr[np.argsort(-fr[:, 1])]; bk = bk[np.argsort(-bk[:, 1])]
        fr = fr[fr[:, 0] <= np.minimum.accumulate(fr[:, 0]) + 1e-9]; bk = bk[bk[:, 0] >= np.maximum.accumulate(bk[:, 0]) - 1e-9]   # hang straight below the widest point
        fr = np.vstack([fr, [fr[-1, 0], -60]]); bk = np.vstack([bk, [bk[-1, 0], -60]])
        for c, sg in ((fr, 1), (bk, -1)):
            d = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]; k = MS * sg >= 0
            S[i, k] = np.c_[np.interp(MS[k] * sg, d, c[:, 0]), np.interp(MS[k] * sg, d, c[:, 1])]
    S = gaussian_filter1d(gaussian_filter1d(S, 2.2, axis=0), 2.5, axis=1)
    wide = gaussian_filter1d(S, 6, axis=0); k = np.exp(-(XS / 13) ** 4)[:, None] * (MS < 0)                    # the neck must not dent the back
    k = gaussian_filter1d(k, 3, axis=1)[..., None]; return S * (1 - k) + wide * k
SURF = outline()
def on_surface(x, m):
    c = [(x - XS[0]), (m - MS[0])]; z, y = (map_coordinates(SURF[..., k], c, order=1, mode='nearest') for k in (0, 1)); return np.stack([x, y, z], -1)

# ---- the sheet. Half-curves in (x, m): inner edge (neck side) and outer edge, front hem to back centre
NS, NQ = 97, 31                     # across the long axis, across the short axis
INNER = [(7.5, 74), (7.8, 50), (8.3, 24), (9.4, 3), (6.4, -5.5), (3, -7.6), (0, -8)]
FW, FU = [float(x) for x in os.environ.get('WIDTH', '22,25').split(',')]
OUTER = [(FW, 66), (FW, 47), (FU, 24), (33.5, 1), (25, -25), (11, -35.5), (0, -37)]
BANDS = 46.0                        # cm from the hem where rows keep an exact distance, so the stripes run straight
half = NS // 2 + 1
rng = np.random.default_rng(3)
def side(sign):
    g = np.zeros((half, NQ, 2)); dist = np.zeros((half, NQ))
    for j, q in enumerate(np.linspace(0, 1, NQ)):
        c = np.array(INNER) * (1 - q) + np.array(OUTER) * q
        c[1:3, 0] += np.sin(q * 5 + sign) * .8; c[0, 1] += 1.2 * np.sin(q * 7 + 2 * sign) + (1.5 if sign > 0 else 0)     # not quite symmetric
        t = np.linspace(0, 1, len(c)); u = np.linspace(0, 1, 600); p = np.stack([PchipInterpolator(t, c[:, k])(u) for k in (0, 1)], -1)
        p = gaussian_filter1d(p, 14, axis=0, mode='nearest'); p[0], p[-1] = c[0], c[-1]
        w = on_surface(p[:, 0] * sign, p[:, 1]); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(w, axis=0), axis=1))]
        n1 = int(half * .6); want = np.r_[np.linspace(0, BANDS, n1, endpoint=False), np.linspace(BANDS, d[-1], half - n1)]
        g[:, j] = np.stack([np.interp(want, d, p[:, k]) for k in (0, 1)], -1); dist[:, j] = want
    g[..., 0] *= sign; return g, dist
(L, dL), (R, dR) = side(1), side(-1)
flat = np.concatenate([L, R[-2::-1]]); hem = np.concatenate([dL, dR[-2::-1]]); mirror = np.r_[np.ones(half), -np.ones(half - 1)]
flat = np.stack([gaussian_filter1d(flat[..., k], 2.2, axis=0, mode='nearest') for k in (0, 1)], -1)
P = on_surface(flat[..., 0], flat[..., 1])
bk = np.exp(-(np.linspace(-1, 1, NS) / .2) ** 4)[:, None, None]; P = P * (1 - bk) + gaussian_filter1d(P, 6, axis=0, mode='nearest') * bk          # one even curve across the back
def normals(P):
    a = np.gradient(P, axis=0); b = np.gradient(P, axis=1); n = np.cross(a, b); return n / (np.linalg.norm(n, axis=2)[..., None] + 1e-9)
N = normals(P); N = gaussian_filter(N, (3, 1.5, 0), mode='nearest'); N /= np.linalg.norm(N, axis=2)[..., None]; out = P - np.array([0, 105, -3.5]); N *= np.sign((N * out).sum(2).mean())
def clear(P, gap, rounds=14):
    """push the sheet out until it is at least `gap` cm outside every garment, keeping it smooth"""
    sets = []
    for f in CLOTHES.values():
        for e in meshes(f + '.mesh'):
            q_ = V(e)[np.array(e.get('tri')).reshape(-1, 3)]; n = np.cross(q_[:, 1] - q_[:, 0], q_[:, 2] - q_[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9
            c = np.concatenate([q_.mean(1)] + [q_[:, i] * .6 + q_.mean(1) * .4 for i in range(3)]); sets.append((cKDTree(c), c, np.tile(n, (4, 1))))
    for r in range(rounds):
        push = np.zeros(P.shape[:2]); X = P.reshape(-1, 3)
        for t, c, n in sets: d, i = t.query(X); g = gap - ((X - c[i]) * n[i]).sum(1); push = np.maximum(push, np.where((d < 9) & ((n[i] * N.reshape(-1, 3)).sum(1) > .2), g, 0).reshape(push.shape))
        if push.max() < .05: break
        P = P + N * np.maximum(gaussian_filter(push, (1.5, 1.2), mode='nearest'), push * .5)[..., None]
    print('clearing: rounds', r + 1, 'left', push.max().round(2)); return P
P = clear(P, .3)                                                                        # before the folds are added on top
# folds run along the length of the cloth; deeper at the hem and where it gathers at the neck
s = np.linspace(-1, 1, NS)[:, None]; q = np.linspace(0, 1, NQ)[None]
near_hem = np.clip(1 - hem / 60, 0, 1)
ph = 2 * np.pi * (4.6 * q ** .9 + .35 * np.sin(2.3 * s + 1) + .12 * np.sin(9 * s) + .10 * np.sign(s) * near_hem)
f = .5 + .5 * np.sin(ph); f = f ** 1.5 * (.75 + .5 * np.sin(3.1 * s + 5 * q))
f2 = (.5 + .5 * np.sin(ph * 1.9 + 2 * s)) ** 2
back = np.exp(-(s / .22) ** 2)
amp = 1.0 + 1.3 * near_hem + .5 * back; edge = np.clip(np.minimum(q, 1 - q) * 9, .35, 1)
sag = back * 1.0 * (np.cos(np.pi * (q * 3.2 - 1.2 * np.sqrt(s * s + .003) / .3)) * .5 + .5)          # shallow swags across the back
lift = GAP + (amp * f + .45 * f2) * edge + sag
lift += 1.1 * np.exp(-(q / .10) ** 2)                                                    # the neck edge stands up a little, folded over
lift = gaussian_filter(lift, (.8, .45), mode='nearest')
P = P + N * lift[..., None]
P[..., 0] += .7 * np.cos(ph) * near_hem * edge                                          # folds lean over
P[..., 1] += .35 * np.cos(ph) * near_hem ** 3

# ---- mesh arrays; texture space follows the cloth: across = distance from the hem, down = the short axis
TH = .86                                       # the sheet takes the top 86% of the texture, tassels the rest
mid = hem[half - 1].mean(); uu = np.where(mirror[:, None] > 0, np.minimum(hem, BANDS) / BANDS * .33 + np.clip((hem - BANDS) / np.maximum(hem[half - 1][None] - BANDS, 1), 0, 1) * .17, 0)
uu = np.where(mirror[:, None] > 0, uu, 1 - (np.minimum(hem, BANDS) / BANDS * .33 + np.clip((hem - BANDS) / np.maximum(hem[half - 1][None] - BANDS, 1), 0, 1) * .17))
vv = np.broadcast_to(np.linspace(.01, TH - .01, NQ)[None], uu.shape)
PV = [P.reshape(-1, 3)]; UV = [np.stack([uu * .98 + .01, vv], -1).reshape(-1, 2)]
idx = np.arange(NS * NQ).reshape(NS, NQ); a, b, c, d = idx[:-1, :-1].ravel(), idx[1:, :-1].ravel(), idx[:-1, 1:].ravel(), idx[1:, 1:].ravel()
T = [np.r_[np.c_[a, b, c], np.c_[b, d, c]]]; owner = [np.arange(NS * NQ)]
def tassel(k, seed):
    """Tzitzis at one corner: a knotted cord, then eight loose threads. Every point keeps its corner's weights."""
    r = np.random.default_rng(seed); i, j = k; base = P[i, j]; n = N[i, j]; ins = P[i + (3 if i == 0 else -3), j + (2 if j == 0 else -2)]
    top = base * .55 + ins * .45 + n * .5; hang = np.array([0, base[1] - 1.0, 0]); knots = 5; prof = []
    lines = [([top, base * .75 + ins * .25 + n * .9, base + [0, -1.2, 0] + n * .5, base + [0, -4, 0] + n * .5, base + [0, -7.5, 0] + n * .45], [.2, .28, .42, .36, .42])]
    e = base + [0, -7.5, 0] + n * .45
    for t in range(8):
        an = t / 8 * 2 * np.pi + r.uniform(-.3, .3); o = np.array([np.cos(an), 0, np.sin(an) * .7]); l = r.uniform(9.5, 12.5)
        lines.append(([e + o * .12, e + o * .75 + [0, -l * .35, 0], e + o * r.uniform(.8, 1.3) + [0, -l * .7, 0], e + o * r.uniform(.8, 1.6) + [0, -l, 0]], [.15, .13, .13, .10]))
    for pts, rad in lines:
        pts = np.array(pts, float); m = len(pts); st = sum(len(x) for x in PV); sides = 5 if len(pts) == 5 else 3; ang = np.arange(sides + 1) / sides * 2 * np.pi
        ring = np.stack([np.cos(ang), 0 * ang, np.sin(ang)], -1); PV.append((pts[:, None] + ring[None] * np.array(rad)[:, None, None]).reshape(-1, 3))
        vt = np.linspace(TH + .03, .985, m); u0 = .02 if m == 5 else .52; UV.append(np.stack(np.broadcast_arrays(u0 + .45 * np.arange(sides + 1)[None] / sides, vt[:, None]), -1).reshape(-1, 2))
        for x in range(m - 1):
            for y in range(sides): A = st + x * (sides + 1) + y; B, C, D = A + 1, A + sides + 1, A + sides + 2; T.append(np.array([(A, B, C), (B, D, C)]))
        owner.append(np.full(m * (sides + 1), idx[i, j]))
for n_, k in enumerate([(0, 0), (0, NQ - 1), (NS - 1, 0), (NS - 1, NQ - 1)]): tassel(k, n_)
PV, UV, T, owner = map(np.concatenate, (PV, UV, T, owner)); ns = NS * NQ
UV1 = np.c_[UV[:, 0] * 190 / 48, UV[:, 1] * 62 / 48]        # the wool weave repeats at vanilla's density
def frame(P, T, UV):
    c = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); key = np.unique(P.round(3), axis=0, return_inverse=True)[1].ravel()
    acc = np.zeros((key.max() + 1, 3)); [np.add.at(acc, key[T[:, i]], c) for i in range(3)]; N = acc[key]; N /= np.linalg.norm(N, axis=1)[:, None] + 1e-12
    e1, e2 = P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]; d1, d2 = UV[T[:, 1]] - UV[T[:, 0]], UV[T[:, 2]] - UV[T[:, 0]]
    r = d1[:, 0] * d2[:, 1] - d2[:, 0] * d1[:, 1]; r = np.where(abs(r) < 1e-12, 1e-12, r)[:, None]; ta, tb = np.zeros_like(P), np.zeros_like(P)
    for i in range(3): np.add.at(ta, T[:, i], (e1 * d2[:, 1:] - e2 * d1[:, 1:]) / r); np.add.at(tb, T[:, i], (e2 * d1[:, :1] - e1 * d2[:, :1]) / r)
    ta -= N * (ta * N).sum(1)[:, None]; ta /= np.linalg.norm(ta, axis=1)[:, None] + 1e-12; W = np.sign((np.cross(N, ta) * tb).sum(1)); W[W == 0] = 1
    return N, np.c_[ta, W]
fc = np.cross(PV[T[:, 1]] - PV[T[:, 0]], PV[T[:, 2]] - PV[T[:, 0]]); sh = (T < ns).all(1)
if (fc[sh] * N.reshape(-1, 3)[T[sh][:, 0]]).sum() < 0: T[sh] = T[sh][:, ::-1]
tr = T[~sh]; mid_ = PV[tr].mean(1)                              # tassel tubes face away from their own centre
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
lab = connected_components(coo_matrix((np.ones(len(tr) * 2), (np.r_[tr[:, 0], tr[:, 1]], np.r_[tr[:, 1], tr[:, 2]])), shape=(len(PV),) * 2))[1]
cn = np.zeros((lab.max() + 1, 3)); np.add.at(cn, lab, PV); cn /= np.bincount(lab)[:, None]
o = mid_ - cn[lab[tr[:, 0]]]; o[:, 1] = 0; fl = np.zeros(lab.max() + 1); np.add.at(fl, lab[tr[:, 0]], (fc[~sh] * o).sum(1)); tr[fl[lab[tr[:, 0]]] < 0] = tr[fl[lab[tr[:, 0]]] < 0][:, ::-1]; T[~sh] = tr
Nn, Ta = frame(PV, T, UV)

# ---- skin weights
def skin(e):
    sk = e.find('skin'); nb = sk.get('bones')[0]; ix = np.array(sk.get('ix')).reshape(-1, nb if len(sk.get('ix')) // len(V(e)) != 4 else 4); w = np.array(sk.get('w')).reshape(ix.shape)
    full = np.zeros((len(ix), 134)); [np.add.at(full, (np.arange(len(ix)), np.maximum(ix[:, i], 0)), np.where(ix[:, i] >= 0, w[:, i], 0)) for i in range(ix.shape[1])]; return full
root = read(CLOAK + '.mesh'); shape = root.find('object')[0]; mesh = next(root.iter('mesh')); bones = [b.tag.split(':')[-1] for b in next(root.iter('skeleton'))]
B = {n: i for i, n in enumerate(bones)}
def donors(f, ban):
    ps, ws = [], []
    for e in meshes(f): ps.append(V(e)); ws.append(skin(e))
    p, w = np.concatenate(ps), np.concatenate(ws)[:, :len(bones)]; k = w[:, [i for i, n in enumerate(bones) if any(x in n for x in ban)]].sum(1) < .02; return p[k], w[k]
def borrow(P, p, w, k=12, soft=2.0):
    d, i = cKDTree(p).query(P, k=k); g = 1 / (d + soft) ** 2; return (w[i] * g[..., None]).sum(1) / g.sum(1)[:, None]
S = PV[:ns]; ARM = ('elbow', 'forearm', 'wrist', 'fi_', 'sleeve', 'prop')
wc = borrow(S, *donors(CLOAK + '.mesh', ARM)); wa = borrow(S, *donors(CLOTHES['western/nob_01'] + '.mesh', ARM)); wt = borrow(S, *donors(CLOTHES['gdp_western/com_01'] + '.mesh', ARM + ('shoulder', 'deltoid')))
m = flat[..., 1].ravel(); qf = np.tile(np.linspace(0, 1, NQ), NS); A0, A1, SL = [float(x) for x in os.environ.get('TALLIS', '18,44,0.6').split(',')]
ride = np.clip(qf * 1.6 - .3, 0, 1) * np.clip((m + 4) / 10, 0, 1); wc = wc * (1 - SL * ride[:, None]) + wa * SL * ride[:, None]      # outer front edge rides on the upper arm
blend = np.clip((m - A0) / (A1 - A0), 0, 1)[:, None]; blend = blend * blend * (3 - 2 * blend)          # lower down, the front panels follow the chest
W = wc * (1 - blend) + wt * blend
W = gaussian_filter(W.reshape(NS, NQ, -1), (2.2, 1.6, 0), mode='nearest').reshape(ns, -1)[owner]
top = np.argsort(-W, 1)[:, :4]; tw = np.take_along_axis(W, top, 1); tw[tw < 1e-3] = 0; tw /= tw.sum(1)[:, None]; top = np.where(tw > 0, top, -1)

# ---- body shapes: move with the garments and body underneath
SHAPES = {'fat': ('fat', 'fat_1', 'fat'), 'dwarf': ('dwarf', 'dwarf_1', 'dwarf'), 'infant': ('infant', 'infant', 'infant'), 'gaunt': ('gaunt', 'gaunt_1', 'gaunt'), 'musc': ('musc', 'muscular_1', 'muscular'), 'old': ('old', 'old_1', 'old')}
def shape_delta(k):
    cw, bd, nb = SHAPES[k]; p, d = [], []
    for base, var in ((CLOTHES['gdp_western/com_01'] + '.mesh', CLOTHES['gdp_western/com_01'] + f'_bs_{cw}.mesh'), (CLOTHES['western/nob_01'] + '.mesh', CLOTHES['western/nob_01'] + f'_bs_{nb}.mesh')):
        for e, g in zip(meshes(base), meshes(var)):
            if len(V(e)) == len(V(g)): p.append(V(e)); d.append(V(g) - V(e))
    p, d = np.concatenate(p), np.concatenate(d); dl = borrow(S, p, d, 24, 1.5).reshape(NS, NQ, 3); dl = gaussian_filter(dl, (2.5, 2, 0), mode='nearest').reshape(-1, 3); return dl[owner]

F = lambda a: [float(v) for v in np.asarray(a).ravel()]; I = lambda a: [int(v) for v in np.asarray(a).ravel()]
def fill(e, P):
    n, t = frame(P, T, UV); lo, hi = P.min(0), P.max(0); c = (lo + hi) / 2
    for k_, v in dict(p=F(P), n=F(n), ta=F(t), u0=F(UV), u1=F(UV1), tri=I(T), boundingsphere=F([*c, np.linalg.norm(P - c, axis=1).max()])).items(): e.set(k_, v)
    bb = e.find('aabb'); bb.set('min', F(lo)); bb.set('max', F(hi)); e.attrib.pop('sfs', None)
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
shape.tag = NAME + 'Shape'; fill(mesh, PV); sk = mesh.find('skin'); sk.set('bones', [4]); sk.set('ix', I(top)); sk.set('w', F(tw)); write(OUT + NAME + '.mesh', root)
for k in SHAPES:
    r = read(CLOAK + '_bs_' + k + '.mesh'); r.find('object')[0].tag = NAME + '_bs_' + k + 'Shape'; dl = shape_delta(k); fill(next(r.iter('mesh')), PV + dl); write(OUT + f'{NAME}_bs_{k}.mesh', r); print(k, 'moves up to', np.linalg.norm(dl, axis=1).max().round(1))
print('verts', len(PV), 'tris', len(T), 'bounds', PV.min(0).round(1), PV.max(0).round(1), 'weights', tw.sum(1).min().round(3)); print('bones used', sorted({bones[i] for i in top.ravel() if i >= 0}))

# ---- textures
Z = 1024
def noise(rad): a = np.asarray(Image.fromarray((rng.random((Z, Z)) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(rad)), float); return (a - a.mean()) / a.std()
v, u = np.mgrid[0:Z, 0:Z] / Z; ue = np.minimum(u, 1 - u); cm = np.clip((ue - .01) / .98, 0, 1) / .33 * BANDS; sheet = v < TH + .008; qv = np.clip((v - .01) / (TH - .02), 0, 1)
# stripes in cm from the hem: one broad band between narrow ones, twice
STR = [(7, 8), (9.2, 9.8), (11, 17), (18.2, 18.8), (20, 21), (27, 27.8), (29, 33), (34.2, 35)]
cov = sum(np.clip((cm - a) / .1 + .5, 0, 1) * np.clip((b - cm) / .1 + .5, 0, 1) for a, b in STR) * sheet
at = sheet & (qv < .085) & (cm > 40); at = np.asarray(Image.fromarray((at * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)), float) / 255
thr = np.sin(u * Z * np.pi / 2.2) * .5 + np.sin(v * Z * np.pi / 2.2) * .5
H = 2.0 * thr + .9 * noise(1.2) + 1.0 * noise(6) + 1.6 * cov + 3 * at + 1.2 * at * (np.sin(u * 420) * np.sin(qv * 200) > 0)
H += 3 * np.exp(-((cm - 1.0) / .22) ** 2) * sheet                                         # hem
tw_ = np.sin((u * 1.0 + v * 9) * 60) * 5; H = np.where(sheet, H, tw_)
gx, gy = np.gradient(gaussian_filter(H, .6), axis=1), np.gradient(gaussian_filter(H, .6), axis=0); k = .14; l = np.sqrt((gx * k) ** 2 + (gy * k) ** 2 + 1); nX, nY = (-gx * k / l + 1) * 127.5, (-gy * k / l + 1) * 127.5
occ = np.zeros((Z, Z)); lg = gaussian_filter(lift, 1.0) - gaussian_filter(lift, (6, 3.5))       # fold hollows a little darker
gu = np.interp(np.arange(Z) / Z, (uu.mean(1) * .98 + .01), np.arange(NS)); gv = np.interp(np.arange(Z) / Z, vv[0], np.arange(NQ)); occ = map_coordinates(lg, np.meshgrid(gu, gv), order=1)
ao = np.where(sheet, np.clip(.95 + .16 * occ, .72, 1.0), .93) * (1 + .012 * noise(9)); ao *= 1 - .10 * np.exp(-((cm - 1.6) / .3) ** 2) * sheet
im = lambda a: Image.fromarray(np.clip(a, 0, 255).astype('uint8')); zero = np.zeros((Z, Z))
ao *= 1 + .035 * gaussian_filter(thr, .5) + .012 * noise(2.5)                                 # the weave, faintly
# cloth, stripes, neckband
COLOURS = {'black': ((218, 208, 186), (30, 29, 33), (206, 195, 170)), 'blue': ((214, 202, 178), (38, 48, 86), (198, 185, 156)),
           'dark_band': ((222, 214, 196), (34, 31, 32), (46, 45, 52)), 'pale_blue': ((208, 195, 168), (58, 76, 116), (216, 206, 184))}
def painted(c): w, st, nb = (np.array(x, float) for x in c); k = cov[..., None]; a_ = at[..., None]; return ((w * (1 - k) + st * k) * (1 - a_) + nb * a_) * ao[..., None]
for k, c in COLOURS.items(): im(painted(c)).save(WORK + f'diffuse_{k}.png')
im(np.dstack([nX, 255 - nY, 255 / l])).save(WORK + 'normal_gl.png')
def shrink(img, n):
    """Box-shrink each channel on its own. An RGBA resize weights colour by alpha, and a mask's alpha is 0: every smaller level came out black."""
    return Image.merge(img.mode, [c.resize((n, n), Image.BOX) for c in img.split()])
def dds(name, arr, fmt, mips=9):
    img = im(arr); body = b''; hdr = None; n = Z
    for i in range(mips):
        f = io.BytesIO(); shrink(img, n).save(f, 'DDS', pixel_format=fmt); f = f.getvalue(); assert f[84:88] == fmt.encode()
        hdr = hdr or bytearray(f[:128]); body += f[128:]; n //= 2
    struct.pack_into('<I', hdr, 8, 0xA1007); struct.pack_into('<I', hdr, 20, (Z // 4) ** 2 * (8 if fmt == 'DXT1' else 16)); struct.pack_into('<I', hdr, 28, mips); struct.pack_into('<I', hdr, 108, 0x401008)
    open(OUT + NAME + '_' + name + '.dds', 'wb').write(bytes(hdr) + body)
# The cloth is painted and is not in the mask, so nothing recolours it (Daniel, 2026-12-24). The stripes and the
# neckband take their colour from a palette row or the barbershop's picker: red = stripes (primary colours),
# green = neckband (secondary). Under them the diffuse is near white, so the game's colour shows true.
CLOTH = np.array((218, 208, 186), float); tinted = np.maximum(cov, at)[..., None]
dds('diffuse', (CLOTH * (1 - tinted) + np.array((250, 247, 241.)) * tinted) * ao[..., None], 'DXT1'); dds('masks', np.dstack([cov * 255, at * 255, zero, zero]), 'DXT5', 3)   # 3 levels: since 1.20 the game wants masks to stop at 256 px
def palette(name, rows):
    """Palette the game picks a row from: one 16-colour row each, four columns per mask channel."""
    f = MOD + '/gfx/portraits/accessory_variations/textures/kehillah_color_palette_' + name + '.dds'; p = Image.new('RGB', (16, 16))
    for y, r in enumerate(rows):
        for x in range(16): p.putpixel((x, y), tuple(r[min(x // 4, len(r) - 1)]))
    p.save(f + '.tmp', 'DDS'); os.replace(f + '.tmp', f)
# Stripes, neckband. Plain dark stripes by default: black, navy or grey.
STRIPES = [((30, 29, 33), (206, 195, 170))] * 6 + [((38, 48, 86), (206, 195, 170))] * 5 + [((92, 94, 100), (206, 195, 170))] * 5
palette('tallis', STRIPES)
dds('normal', np.dstack([nX, nX, zero, nY]), 'DXT5'); dds('properties', np.dstack([zero, zero, zero, zero + 222]), 'DXT5')     # 222: roughness of vanilla's plain wool
bs = ''.join(f'	blend_shape = {{ id = "{NAME}_bs_{k}"	type = "{NAME}_bs_{k}.mesh" }}\n' for k in SHAPES)
at_ = ''.join(f'	attribute = {{ name = "bs_body_{a}"	blend_shape = "{NAME}_bs_{k}" }}\n' for k, a in dict(infant='infant_1', fat='fat_1', dwarf='dwarf_1', musc='muscular_1', gaunt='gaunt_1', old='old_1').items())
A = '# Generated by scripts/tallis/build_tallis.py\n'
A += f'''
pdxmesh = {{
	name = "{NAME}_mesh"
	file = "{NAME}.mesh"

{bs}
	meshsettings = {{
		name = "{NAME}Shape"
		index = 0
		texture_diffuse = "{NAME}_diffuse.dds"
		texture_normal = "{NAME}_normal.dds"
		texture_specular = "{NAME}_properties.dds"
		shader = "portrait_attachment_pattern"
		shader_file = "gfx/FX/jomini/portrait.shader"
		rasterizerstate = "rasterizer_no_culling"
		additional_shader_defines = {{
			"DOUBLE_SIDED_ENABLED"
		}}
	}}
}}

entity = {{
	name = "{NAME}_entity"
	pdxmesh = "{NAME}_mesh"

{at_}
	game_data = {{
		portrait_entity_user_data = {{
			portrait_accessory = {{
				pattern_mask = "{REL}{NAME}_masks.dds"
				variation = "kehillah_tallis"
			}}
		}}
	}}
}}
'''
open(OUT + NAME + '.asset', 'w', encoding='utf-8-sig', newline='\n').write(A)
