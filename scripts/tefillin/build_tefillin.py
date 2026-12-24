"""Build tefillin (.mesh, body shapes, textures, .asset) for CK3 male portraits.

Head piece, on the head skeleton: box and stitched base above the hairline, strap round the head,
knot at the nape. A second version adds a small cloth cap behind the box.
Body piece, on the body skeleton: the two straps that hang from the knot down the chest, and the
arm piece on the left arm, in four versions (whole arm / from
mid-forearm, for rolled sleeves / hand only, for long sleeves / none, for gloves).

Space is the game's: Y up, face toward -Z, the character's left at +X, about centimetres. It is a
left-handed space, so "right" seen from outside a surface is normal x up.
Needs numpy, scipy, Pillow and the IO PDX Mesh add-on (see ../pointed_hat/pdxio.py).
"""
import glob, io, os, struct, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter, gaussian_filter1d, map_coordinates, maximum_filter1d
from scipy.spatial import ConvexHull, cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../pointed_hat')
from pdxio import read, write, GM
MOD = os.path.abspath(HERE + '/../..'); NAME = 'm_headgear_kehillah_tefillin_01'
OUT = MOD + '/gfx/models/portraits/m_headgear/kehillah/tefillin_01/'; WORK = HERE + '/out/'
HEAD_DONOR = GM + 'm_headgear/gdp/western_com_01/m_headgear_sec_gdp_western_com_01.mesh'
BODY_DONOR = GM + 'm_cloaks/pam/catholic_hi_01/m_cloaks_rel_pam_catholic_hi_01.mesh'
CLOTHES = {k: GM + 'm_clothes/' + k + '/' + v for k, v in {
    'western/nob_01': 'm_clothes_secular_western_nob_01', 'mena/nob_01': 'm_clothes_secular_mena_nob_01',
    'gdp_western/com_01': 'm_clothes_sec_gdp_western_com_01', 'ep3_byzantine/era1_com_01': 'm_clothes_sec_ep3_byzantine_era1_com_01'}.items()}
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)

# ---- sizes, in cm
BOX, BASE, BASE_H, TAIL = 2.9, 4.1, .75, 1.3        # cube, stitched base, its thickness, the strap loop behind it
HEAD_STRAP, ARM_STRAP, THICK = 1.15, .85, .17
unit = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-12)

# ---- texture layout: (u0, v0, u1, v1)
SHIN3, SHIN4, GROOVES, PLAIN = (0, 0, .25, .25), (.25, 0, .5, .25), (.5, 0, .75, .25), (.75, 0, 1, .25)
STITCHED, SIDE, EDGE, KNOT = (0, .25, .25, .5), (.25, .25, .5, .3), (.3, .35, .34, .39), (.5, .25, .75, .5)
STRAP_V, STRAP_CM = (.52, .58), 60.                 # one strip, 60 cm long
CAP_C, CAP_R, HEM = (.2, .8), .185, (.45, .63, .99, .70)

# ---- reading vanilla meshes
V = lambda e, k='p', n=3: np.array(e.get(k), float).reshape(-1, n)
TRI = lambda e: np.array(e.get('tri')).reshape(-1, 3)
def meshes(f): return [e for e in read(f).iter('mesh') if e.get('p') and e.get('tri')]
def bone_names(root): return [b.tag.split(':')[-1] for b in next(root.iter('skeleton'))]
def weights(e, count):
    n = len(V(e)); sk = e.find('skin'); ix = np.array(sk.get('ix')).reshape(n, -1); w = np.array(sk.get('w')).reshape(n, -1); full = np.zeros((n, count))
    for i in range(ix.shape[1]): np.add.at(full, (np.arange(n), np.maximum(ix[:, i], 0)), np.where(ix[:, i] >= 0, w[:, i], 0))
    return full
def joints(root):
    J = {}
    for b in next(root.iter('skeleton')): m = np.eye(4); m[:3] = np.array(b.get('tx')).reshape(4, 3).T; J[b.tag.split(':')[-1]] = np.linalg.inv(m)[:3, 3]
    return J
def cast(o, d, tr):
    """farthest hit of each ray on the triangles: distance (nan for a miss), triangle, barycentric weights"""
    dist, tri, bary = np.full(len(d), np.nan), np.zeros(len(d), int), np.zeros((len(d), 3)); e1, e2 = tr[:, 1] - tr[:, 0], tr[:, 2] - tr[:, 0]
    for i, (p, r) in enumerate(zip(o, d)):
        s = p - tr[:, 0]; h = np.cross(r, e2); a = (e1 * h).sum(1); a = np.where(abs(a) < 1e-9, 1e-9, a); u = (s * h).sum(1) / a; q = np.cross(s, e1); v = (q @ r) / a; t = (e2 * q).sum(1) / a
        t = np.where((u >= -1e-6) & (v >= -1e-6) & (u + v <= 1 + 1e-6) & (t > 0), t, -1); k = t.argmax()
        if t[k] > 0: dist[i], tri[i], bary[i] = t[k], k, (1 - u[k] - v[k], u[k], v[k])
    return dist, tri, bary
def fill_gaps(a, ok):
    x = np.arange(len(a)); return np.stack([np.interp(x, x[ok], c[ok]) for c in a.reshape(len(a), -1).T], -1).reshape(a.shape)
def borrow(P, p, w, k=10, soft=1.5):
    d, i = cKDTree(p).query(P, k=k); g = 1 / (d + soft) ** 2; return (w[i] * g[..., None]).sum(1) / g.sum(1)[:, None]

class Mesh:
    """Parts gathered into one mesh. Each vertex carries bone weights and its move under every body shape."""
    def __init__(s, bones, shapes=()): s.bones, s.shapes = bones, list(shapes); s.P, s.UV, s.T, s.G, s.W, s.D, s.n, s.g = [], [], [], [], [], [], 0, 0
    def add(s, P, UV, T, W, D=None, group=None):
        n = len(P); s.P.append(P); s.UV.append(UV); s.T.append(np.asarray(T) + s.n); s.n += n
        s.W.append(np.broadcast_to(W, (n, len(s.bones)))); s.D.append(np.zeros((n, len(s.shapes), 3)) if D is None else np.broadcast_to(D, (n, len(s.shapes), 3)))
        group = np.zeros(n, int) if group is None else np.asarray(group); s.G.append(group + s.g); s.g += group.max() + 1
    def join(s, o):
        for x in ('P', 'UV', 'W', 'D'): getattr(s, x).extend(getattr(o, x))
        s.T += [t + s.n for t in o.T]; s.G += [g + s.g for g in o.G]; s.n += o.n; s.g += o.g; return s

    def ribbon(s, C, N, width, W, D=None, taper=(0, 0)):
        """A strap: centre line C, outward normals N, a rounded top and thin sides."""
        N = unit(N); tan = unit(np.gradient(C, axis=0)); S = unit(np.cross(tan, N)); N = unit(np.cross(S, tan)); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]
        half = np.full(len(C), width / 2)
        for end, x in zip(taper, (d, d[-1] - d)): half *= np.clip(x / end, .12, 1) if end else 1
        prof = [(-1, -.35), (-.93, .8), (-.4, 1), (.4, 1), (.93, .8), (1, -.35), (-1, -.35)]   # the last side is the underside, seen where a strap hangs free
        k = len(prof)
        P = np.stack([C + S * (half * a)[:, None] + N * THICK * b for a, b in prof], 1)
        start = 0                                                        # restart the strip when it reaches the end of the texture
        while start < len(C) - 1:
            stop = max(start + 1, min(len(C) - 1, np.searchsorted(d, d[start] + STRAP_CM * .96) - 1)); r = np.arange(start, stop + 1); m = len(r)
            u = .01 + (d[r] - d[start]) / STRAP_CM; v = np.interp([a for a, _ in prof], [-1, 1], STRAP_V)
            T = [t for i in range(m - 1) for j in range(k - 1) for a in [i * k + j] for t in ((a, a + 1, a + k), (a + 1, a + k + 1, a + k))]
            T = np.array(T); p = P[r].reshape(-1, 3); c = np.cross(p[T[:, 1]] - p[T[:, 0]], p[T[:, 2]] - p[T[:, 0]]); top = np.arange(len(T)) // 2 % (k - 1) == 2
            if (c[top] * N[r].repeat(k, 0)[T[top, 0]]).sum() < 0: T = T[:, ::-1]
            s.add(p, np.stack(np.broadcast_arrays(u[:, None], v[None]), -1).reshape(-1, 2), T, np.repeat(W[r], k, 0), None if D is None else np.repeat(D[r], k, 0)); s.G[-1][:] = s.g - 1 if start == 0 else s.G[-2][0]
            start = stop

    def block(s, c, axes, size, uv, W, D=None, bevel=.12):
        """A box with cut edges. axes: right, up, out (unit vectors); uv: texture rectangle for each of +-right, +-up, +-out."""
        axes = np.array(axes); h = np.array(size) / 2; pts = np.array([[sx * (h[0] - bevel * (f != 0)), sy * (h[1] - bevel * (f != 1)), sz * (h[2] - bevel * (f != 2))] for f in range(3) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)])
        q = ConvexHull(pts); P, UV, T, G = [], [], [], []
        for simplex, eq in zip(q.simplices, q.equations):
            n = eq[:3]; t = pts[simplex]; f = abs(n).argmax(); flat = abs(n[f]) > .99
            if (np.cross(t[1] - t[0], t[2] - t[0]) @ n) * np.linalg.det(axes) < 0: t = t[[0, 2, 1]]
            if flat:                                                     # up the face is "out", or "up" on the top and bottom
                nw, up = n @ axes, axes[2] if f != 2 else axes[1]; right = np.cross(nw, up); w = t @ axes; r = uv[2 * f + (n[f] < 0)]
                hx, hy = [(abs(axes @ a) * h).sum() for a in (right, up)]; x, y = (w @ right / hx + 1) / 2, (1 - w @ up / hy) / 2; UV.append(np.c_[r[0] + x * (r[2] - r[0]), r[1] + y * (r[3] - r[1])])
            else: UV.append(np.array([(EDGE[0], EDGE[1]), (EDGE[2], EDGE[1]), (EDGE[0], EDGE[3])]))
            G += [int(f * 2 + (n[f] < 0)) if flat else 6 + int(np.dot(np.round(n * 3) + 3, (1, 7, 49)))] * 3; T.append(np.arange(3) + 3 * len(T)); P.append(t @ axes + c)
        s.add(np.concatenate(P), np.concatenate(UV), T, W, D, np.unique(G, return_inverse=True)[1])

    def done(s):
        s.P, s.UV, s.T, s.G, s.W, s.D = map(np.concatenate, (s.P, s.UV, s.T, s.G, s.W, s.D)); a = np.cross(s.P[s.T[:, 1]] - s.P[s.T[:, 0]], s.P[s.T[:, 2]] - s.P[s.T[:, 0]]); s.T = s.T[np.linalg.norm(a, axis=1) > 1e-6]
        top = np.argsort(-s.W, 1)[:, :4]; w = np.take_along_axis(s.W, top, 1); w[w < 1e-3] = 0; s.w = w / w.sum(1)[:, None]; s.ix = np.where(w > 0, top, -1); return s
    def frame(s, P):
        T, UV = s.T, s.UV; key = np.unique(np.c_[s.P.round(3), s.G], axis=0, return_inverse=True)[1].ravel(); c = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); acc = np.zeros((key.max() + 1, 3))
        for i in range(3): np.add.at(acc, key[T[:, i]], c)
        N = unit(acc[key]); e1, e2 = P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]; d1, d2 = UV[T[:, 1]] - UV[T[:, 0]], UV[T[:, 2]] - UV[T[:, 0]]
        r = d1[:, 0] * d2[:, 1] - d2[:, 0] * d1[:, 1]; r = np.where(abs(r) < 1e-12, 1e-12, r)[:, None]; ta, tb = np.zeros_like(P), np.zeros_like(P)
        for i in range(3): np.add.at(ta, T[:, i], (e1 * d2[:, 1:] - e2 * d1[:, 1:]) / r); np.add.at(tb, T[:, i], (e2 * d1[:, :1] - e1 * d2[:, :1]) / r)
        ta = unit(ta - N * (ta * N).sum(1)[:, None]); W = np.sign((np.cross(N, ta) * tb).sum(1)); W[W == 0] = 1; return N, np.c_[ta, W]
    def save(s, donor, tag, move=0):
        F = lambda a: [float(v) for v in np.asarray(a).ravel()]; I = lambda a: [int(v) for v in np.asarray(a).ravel()]
        P = s.P + move; n, t = s.frame(P); lo, hi = P.min(0), P.max(0); c = (lo + hi) / 2; root = read(donor); root.find('object')[0].tag = tag + 'Shape'; e = next(root.iter('mesh')); e.attrib.pop('sfs', None)
        for k, v in dict(p=F(P), n=F(n), ta=F(t), u0=F(s.UV), u1=F(s.UV), tri=I(s.T), boundingsphere=F([*c, np.linalg.norm(P - c, axis=1).max()])).items(): e.set(k, v)
        bb = e.find('aabb'); bb.set('min', F(lo)); bb.set('max', F(hi)); sk = e.find('skin'); sk.set('bones', [4]); sk.set('ix', I(s.ix)); sk.set('w', F(s.w)); write(WORK + 'tmp.mesh', root); os.replace(WORK + 'tmp.mesh', OUT + tag + '.mesh')   # swap in one step: a debug game may be watching

def tefillin_box(m, foot, right, up, out, W, D=None, arm=False):
    """One box on its base. foot: middle of the base's lower edge, on the skin. up: along the skin, toward the strap."""
    A = (right, up, out); at = lambda a, o: foot + up * a + out * o; sink = .5
    m.block(at(BASE / 2, (BASE_H - sink) / 2), A, (BASE, BASE, BASE_H + sink), [SIDE] * 4 + [STITCHED] * 2, W, D)
    m.block(at(BASE + TAIL / 2 - .1, (BASE_H - .1 - sink) / 2), A, (BASE * .7, TAIL, BASE_H - .1 + sink), [SIDE] * 4 + [PLAIN] * 2, W, D)
    # seen from outside, the letter on the wearer's right has three arms and the one on the left four; the arm box is plain
    m.block(at(BASE / 2, BASE_H + BOX / 2 - .05), A, (BOX, BOX, BOX), [PLAIN] * 6 if arm else [SHIN4, SHIN3, GROOVES, GROOVES, GROOVES, GROOVES], W, D, .1)

# ==== HEAD ====
hr = read(HEAD_DONOR); HB = bone_names(hr); hd = next(hr.iter('mesh')); HP, HW = V(hd), weights(hd, len(HB))
head = next(read(GM + 'male_head/male_head.mesh').iter('mesh')); H = V(head); HT = H[TRI(head)]; Hw = weights(head, len(bone_names(read(GM + 'male_head/male_head.mesh'))))[:, :len(HB)]
UP, OUTW, RIGHT = unit(np.array([0, .68, .73])), unit(np.array([0, .73, -.68])), np.array([1., 0, 0])     # the forehead just above the hairline
# the strap's plane: through the loop behind the box and the base of the skull
FRONT, BACK = np.array([0, 58., -5.6]), np.array([0, 45.2, 10.]); MID = (FRONT + BACK) / 2; ALONG = unit(FRONT - BACK); POLE = np.cross(RIGHT, ALONG); POLE *= np.sign(POLE[1])
hairs = []
for f in glob.glob(GM + 'm_hair/**/*_bs_cap.mesh', recursive=True): hairs.append(np.concatenate([V(e) for e in meshes(f)]) - MID)
def hair_reach(dirs, share, cone=.985):
    """how far hair squashed under a cap stands out along each direction, for the given share of hairstyles"""
    R = np.full((len(hairs), len(dirs)), np.nan)
    for i, h in enumerate(hairs):
        L = np.linalg.norm(h, axis=1); near = (h / L[:, None]) @ dirs.T > cone
        for j in range(len(dirs)):
            if near[:, j].sum() > 3: R[i, j] = np.percentile(L[near[:, j]], 90)
    return np.nanpercentile(np.where(np.isnan(R), np.nanmin(R), R), share, axis=0)
NA = 72; ang = np.arange(NA) / NA * 2 * np.pi; ring = np.cos(ang)[:, None] * ALONG + np.sin(ang)[:, None] * RIGHT
skull = cast(np.tile(MID, (NA, 1)), ring, HT)[0]; r = np.maximum(skull + .28, np.minimum(np.where(np.cos(ang) > .2, hair_reach(ring, 88), hair_reach(ring, 75)) + .05, skull + 1.5))
r = np.maximum(gaussian_filter1d(r, 2.2, mode='wrap'), skull + .25)
pull = np.exp(-(np.minimum(ang, 2 * np.pi - ang) / .32) ** 4); r = r * (1 - pull) + (np.linalg.norm(FRONT - MID) + .28) / np.maximum(np.cos(ang), .5) * pull                      # flat across the box's loop
r = gaussian_filter1d(r, 1, mode='wrap'); loop = MID + ring * r[:, None]
hw = lambda P: borrow(P, HP, HW)
def head_piece(cap):
    m = Mesh(HB); C = np.r_[loop, loop[:2]]; C = C[:NA + 1]; N = np.r_[ring, ring[:1]]; N = unit(N + POLE * .22)              # leans in, as the skull narrows upward
    m.ribbon(C, N, HEAD_STRAP, hw(C))
    foot = np.array([0, 58., -5.6]) - UP * (BASE + TAIL * .5) - OUTW * .05; tefillin_box(m, foot, RIGHT, UP, OUTW, hw((foot + UP * 2)[None])[0])
    k = loop[NA // 2]; n = unit(-ALONG + .0 * POLE); up = unit(POLE - n * (POLE @ n)); m.block(k + n * .12, (np.cross(n, up), up, n), (1.9, 1.9, .5), [SIDE] * 4 + [KNOT] * 2, hw(k[None])[0], bevel=.15)
    for sg in (-1, 1):                                                  # the two ends, down the back of the neck
        y = np.linspace(k[1] - .5, 28.5, 16); o = np.c_[sg * (.75 + 3.9 * np.linspace(0, 1, 16) ** 2.2), y, np.interp(y, [28, 45], [3.5, 1.5])]; d = np.tile([0, 0, 1.], (16, 1)); t = cast(o, d, HT)[0]
        t = fill_gaps(t, ~np.isnan(t)); c = o + d * (gaussian_filter1d(t, 1.2) + .45)[:, None]; near = np.clip((y - 41) / 4, 0, 1)[:, None]; m.ribbon(c, d, HEAD_STRAP, hw(c) * near + borrow(c, H, Hw, 6, .5) * (1 - near))
    if cap:
        NR = 15; tilt = np.linspace(.17, np.pi / 2, NR); D = np.array([[np.cos(t) * ring[j] + np.sin(t) * POLE for j in range(NA)] for t in tilt]).reshape(-1, 3)
        skin = cast(np.tile(MID, (len(D), 1)), D, HT)[0]; R = np.maximum(skin + .45, np.minimum(hair_reach(D, 90, .99) + .12, skin + 1.9)).reshape(NR, NA)
        R[-1] = R[-1].mean(); R = np.maximum(gaussian_filter(R, (1.3, 2.2), mode=('nearest', 'wrap')), skin.reshape(NR, NA) + .4); R[-1] = R[-1].mean()
        fold = np.sin(ang * 7 + 1) * .5 + np.sin(ang * 11 + 2.2) * .35; R += np.outer(np.sin(np.linspace(0, np.pi, NR)) ** .8 * .09, fold)
        P = MID + D.reshape(NR, NA, 3) * R[..., None]; P = np.concatenate([P, P[:, :1]], 1); q = NA + 1; a = np.r_[ang, 2 * np.pi]
        hem = unit(P[0] - MID)                                          # a rolled hem: under, out and back in
        rows = [P[0] - hem * .5 + POLE * .15, P[0] - hem * .1 - POLE * .22, P[0] + hem * .14 - POLE * .16, P[0] + hem * .2 + POLE * .1, P[0] + hem * .1 + POLE * .42, P[0] * .5 + P[1] * .5]
        hemP = np.array(rows); hv = np.linspace(HEM[1], HEM[3], len(rows)); hemUV = np.stack(np.broadcast_arrays(HEM[0] + a[None] / (2 * np.pi) * (HEM[2] - HEM[0]), hv[:, None]), -1)
        rad = np.linspace(1, 0, NR - 1)[:, None] * CAP_R; body = np.concatenate([(P[:1] + P[1:2]) / 2, P[2:]]); bodyUV = np.stack([CAP_C[0] + rad * np.sin(a), CAP_C[1] - rad * np.cos(a)], -1)
        for G, U in ((hemP, hemUV), (body, bodyUV)):
            n = len(G); T = np.array([t for i in range(n - 1) for j in range(NA) for x in [i * q + j] for t in ((x, x + 1, x + q), (x + 1, x + q + 1, x + q))]); p = G.reshape(-1, 3)
            c = np.cross(p[T[:, 1]] - p[T[:, 0]], p[T[:, 2]] - p[T[:, 0]]); far = T[:, 0] >= (0 if n > 8 else 2 * q)
            if (c[far] * (p[T[far, 0]] - MID)).sum() < 0: T = T[:, ::-1]
            m.add(p, U.reshape(-1, 2), T, hw(p)); m.G[-1][:] = m.g - 1
    return m.done()
HEADS = {'': head_piece(False), '_cap': head_piece(True)}

# ==== BODY ====
br = read(BODY_DONOR); BB = bone_names(br); body_root = read(GM + 'male_body/male_body.mesh'); body = next(body_root.iter('mesh')); names = bone_names(body_root); B, BT, J = V(body), TRI(body), joints(body_root)
Bw = weights(body, len(names)); order = [names.index(b) for b in BB]; assert Bw[:, [i for i in range(len(names)) if names[i] not in BB]].sum() < 1e-6; Bw = Bw[:, order]
SHAPES = {'fat': ('fat_1', 'fat', 'fat'), 'dwarf': ('dwarf_1', 'dwarf', 'dwarf'), 'infant': ('infant', 'infant', 'infant'), 'gaunt': ('gaunt_1', 'gaunt', 'gaunt'), 'musc': ('muscular_1', 'musc', 'muscular'), 'old': ('old_1', 'old', 'old')}
Bd = np.stack([V(next(read(GM + f'male_body/blendshapes/male_bs_body_{b}.mesh').iter('mesh'))) - B for b, _, _ in SHAPES.values()], 1)

# the left arm. A strap is a path in (distance down the arm, turns round it), laid on the skin by rays from the arm's axis
AX = np.array([J['bn_l_' + k] for k in ('shoulder', 'elbow', 'forearm', 'wrist', 'fi_mid1', 'fi_mid2', 'fi_mid3')]); AX = np.r_[AX, [AX[-1] + unit(AX[-1] - AX[-2]) * 2]]
AS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(AX, axis=0), axis=1))]; WRIST, KNUCKLE, MIDDLE = AS[3], AS[4], AS[5]; print('arm marks', AS.round(1))
fine = np.linspace(0, AS[-1], 700); line = np.stack([np.interp(fine, AS, AX[:, k]) for k in range(3)], -1); line = gaussian_filter1d(line, 9, axis=0, mode='nearest'); way = unit(np.gradient(line, axis=0))
own = lambda bones: Bw[:, [i for i, b in enumerate(BB) if any(b.startswith('bn_l_' + x) for x in bones)]].sum(1)[BT].mean(1)
arm_, hand_, thumb_, mid_ = own(['shoulder', 'elbow', 'forearm', 'wrist', 'deltoid', 'fi_', 'sleeve']) > .4, own(['wrist', 'fi_index1', 'fi_mid1', 'fi_ring1', 'fi_pinky1', 'forearm']) > .5, own(['fi_thumb']) > .15, own(['fi_mid']) > .55
def on_arm(s, turns, lift=.05, wide=True):
    """points, normals, weights and shape moves on the skin of the arm"""
    c = np.stack([np.interp(s, fine, line[:, k]) for k in range(3)], -1); t = unit(np.stack([np.interp(s, fine, way[:, k]) for k in range(3)], -1)); u = unit(np.array([0, 0, -1.]) - t * -t[:, 2:]); v = np.cross(t, u); v *= np.sign(v[:, :1] + 1e-9)
    a = turns * 2 * np.pi; d = np.cos(a)[:, None] * u + np.sin(a)[:, None] * v; dist, bary, w, dl = np.full(len(s), np.nan), np.zeros((len(s), 3)), np.zeros((len(s), len(BB))), np.zeros((len(s), len(SHAPES), 3))
    for zone, k in ((arm_ & ~thumb_, s < WRIST + 2), (hand_ & ~thumb_, (s >= WRIST + 2) & (s < KNUCKLE + 2)), (mid_, s >= KNUCKLE + 2)):
        if not k.any(): continue
        T = BT[zone]; r_, i, b = cast(c[k], d[k], B[T]); dist[k] = r_; w[k] = (Bw[T[i]] * b[..., None]).sum(1); dl[k] = (Bd[T[i]] * b[..., None, None]).sum(1)
    ok = ~np.isnan(dist) & (dist < 9); dist, w, dl = fill_gaps(dist, ok), fill_gaps(w, ok), fill_gaps(dl, ok)
    if wide:                                        # clear the skin under both edges of the strap too, or it cuts into the knuckles
        for e in (-.38, .38): q = on_arm(np.clip(s + e, 0, AS[-1]), turns, 0, False); dist = np.maximum(dist, ((q[0] - c) * d).sum(1))
        dist = maximum_filter1d(dist, 3)
    if len(s) > 8: dist = np.maximum(gaussian_filter1d(dist, 1.5, mode='nearest'), dist); w = gaussian_filter1d(w, 1.5, axis=0, mode='nearest'); dl = gaussian_filter1d(dl, 1.5, axis=0, mode='nearest')
    return c + d * (dist + lift)[:, None], d, w / w.sum(1)[:, None], dl, t, ok.mean()
# (turns, cm down the arm): loop through the box, past the elbow, seven coils, the palm, then the middle finger
BOX_AT, FACING = 11.6, .06                          # strap loop on the upper arm; the box faces forward and in, toward the heart
# whole turns (plus FACING) are the thumb side, a quarter later the back of the hand, a half the little finger's side
F_ = KNUCKLE + 2.8; PALM = WRIST + 7.4; PATH = [(0, BOX_AT), (1, BOX_AT + .15), (1.4, BOX_AT + 2.2), (1.9, 19.5), (2.4, 24), (2.9, 28), (9.9, 46.6), (10.1, 49.0), (10.5, PALM), (11.0, PALM + .3), (13.1, PALM + 1.9), (13.27, KNUCKLE + 1), (13.4, F_), (14.4, F_ + .75), (15.1, MIDDLE + 1.6), (16.2, MIDDLE + 2.0)]
turn, down = map(np.array, zip(*PATH))
def arm_piece(start):
    m = Mesh(BB, SHAPES); tt = np.arange(turn[0], turn[-1], 1 / 24); s = PchipInterpolator(turn, down)(tt); k = s >= start; P, N, W, D, t, hit = on_arm(s, tt - FACING, .06)
    P, N, W, D = (x[k] for x in (P, N, W, D)); print(f'arm from {start}: rays that hit {hit:.2f}'); m.ribbon(P, N, ARM_STRAP, W, D, (0 if start < 20 else .5, .8))
    if start < 20:
        p, n, w, d, t, _ = on_arm(np.array([BOX_AT + TAIL * .5 + BASE * .5]), np.array([-FACING]), 0, False); up = -t[0]; out = unit(n[0] - up * (n[0] @ up)); foot = p[0] - up * (BASE / 2); right = np.cross(out, up)
        tefillin_box(m, foot, right, up, out, w[0], d[0], arm=True)
    return m

# the two hanging straps, laid over the outline of several garments (as the tallis is)
XS, MS = np.arange(-16, 16.1, 1.0), np.arange(-20, 60.1, 1.0)
def surface(f, step=1.0):
    out = []
    for e in meshes(f):
        p = V(e)[TRI(e)]; k = min(int(np.ceil(np.linalg.norm(p - np.roll(p, 1, 1), axis=2).max() / step)), 14); a, b = np.meshgrid(np.arange(k + 1) / k, np.arange(k + 1) / k); q = a + b <= 1 + 1e-9; a, b = a[q], b[q]
        out.append((p[:, None, 0] * (1 - a - b)[None, :, None] + p[:, None, 1] * a[None, :, None] + p[:, None, 2] * b[None, :, None]).reshape(-1, 3))
    return np.concatenate(out)
def outline():
    pts = np.concatenate([surface(f + '.mesh') for f in CLOTHES.values()] + [B[BT].mean(1), B]); pts = pts[(pts[:, 1] > 70) & ~((pts[:, 1] > 146) & (abs(pts[:, 0]) < 7))]; S = np.zeros((len(XS), len(MS), 2))
    for i, x in enumerate(XS):
        q = pts[abs(pts[:, 0] - x) < 1.6][:, [2, 1]]; h = q[ConvexHull(q).vertices]; top = h[h[:, 1].argmax()]
        for sg, c in ((1, h[h[:, 0] <= top[0]]), (-1, h[h[:, 0] >= top[0]])):
            c = c[np.argsort(-c[:, 1])]; d = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]; k = MS * sg >= 0; S[i, k] = np.c_[np.interp(MS[k] * sg, d, c[:, 0]), np.interp(MS[k] * sg, d, c[:, 1])]
    return gaussian_filter1d(gaussian_filter1d(S, 1.2, axis=0), 1.5, axis=1)
SURF = outline()
def lay(x, m): z, y = (map_coordinates(SURF[..., k], [x - XS[0], m - MS[0]], order=1, mode='nearest') for k in (0, 1)); return np.stack([x, y, z], -1)
WARDROBE = {k: [] for k in ('plain', 'fat', 'gaunt', 'musc', 'old')}                                       # everyday clothes of the regions where this mod's communities live
for f in sorted(glob.glob(GM + 'm_clothes/**/*.mesh', recursive=True)):
    n = os.path.basename(f)
    if '_bs_' not in n and any(k in n for k in ('western', 'mena', 'byzantine', 'iberian', 'iranian', 'gdp')) and any(k in n for k in ('_nob_', '_com_')) and not any(k in n for k in ('war', 'child', 'hood', 'stealth', 'hi_nob', 'chinese')):
        for k, tails in dict(plain=['.mesh'], fat=['_bs_fat.mesh', '_bs_fat_1.mesh'], gaunt=['_bs_gaunt.mesh', '_bs_gaunt_1.mesh'], musc=['_bs_musc.mesh', '_bs_muscular.mesh', '_bs_muscular_1.mesh'], old=['_bs_old.mesh', '_bs_old_1.mesh']).items():
            g = next((f[:-5] + x for x in tails if os.path.exists(f[:-5] + x)), None)
            if not g: continue
            t = np.concatenate([np.zeros((0, 3, 3))] + [V(e)[TRI(e)] for e in meshes(g)]); t = t[(abs(t[..., 0]).min(1) < 12) & (t[..., 1].max(1) > 85)]
            if len(t): WARDROBE[k].append(t)
print('wardrobe', {k: len(v) for k, v in WARDROBE.items()})
gp, gw, gd = [], [], []                             # weights and shape moves of the clothes on the chest, without the arms
for key, col in (('gdp_western/com_01', 1), ('western/nob_01', 2)):
    base = meshes(CLOTHES[key] + '.mesh'); var = [meshes(CLOTHES[key] + '_bs_' + v[col] + '.mesh') for v in SHAPES.values()]; nb = bone_names(read(CLOTHES[key] + '.mesh'))
    for i, e in enumerate(base): w = weights(e, len(nb)); full = np.zeros((len(w), len(BB))); [np.add.at(full.T, BB.index(b), w[:, j]) for j, b in enumerate(nb) if b in BB]; gp.append(V(e)); gw.append(full); gd.append(np.stack([V(x[i]) - V(e) for x in var], 1))
gp, gw, gd = map(np.concatenate, (gp, gw, gd)); torso = gw[:, [i for i, b in enumerate(BB) if any(x in b for x in ('elbow', 'forearm', 'wrist', 'fi_', 'sleeve', 'shoulder', 'deltoid'))]].sum(1) < .05; gp, gw, gd = gp[torso], gw[torso], gd[torso]
def clearance(C, N, q, y, kind):
    """how far to lift a strap along N to lie on most garments of the wardrobe: closer at the neck, clear of nearly all on the chest"""
    high = np.array([cast(C - N * 12, N, t)[0] - 12 for t in WARDROBE[kind]]); high[high > 9] = np.nan; seen = ~np.isnan(high).all(0); part = np.clip((y[seen] - 4) / 8, 0, 1)
    lift = np.interp(q, q[seen], np.nanpercentile(high[:, seen], 60, axis=0) * (1 - part) + np.nanpercentile(high[:, seen], 85, axis=0) * part); lift = gaussian_filter1d(lift, 3, mode='nearest') + .3
    print(f'  {kind}: strap clear of {100 * (high + .1 < lift)[~np.isnan(high)].mean():.0f}% of garment points, lift {lift.min():.1f} to {lift.max():.1f}'); return lift
CHEST = []
for sg, length in ((-1, 43.), (1, 35.)):                                # the right end hangs lower
    keys = np.array([(2.4, -6.5), (5.2, -4), (7.0, 0), (6.9, 9), (6.0, 20), (5.3, 29), (5.5, length)]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(keys, axis=0).T))]; q = np.linspace(0, d[-1], 72)
    x, y = (PchipInterpolator(d, keys[:, k])(q) for k in (0, 1)); x = x + .22 * np.sin(q * .21 + sg) * np.clip(y / 15, 0, 1); C = lay(x * sg, y); tan = unit(np.gradient(C, axis=0)); S = unit(lay(x * sg + .5, y) - lay(x * sg - .5, y))
    N = unit(np.cross(tan, S)); N *= np.sign((N * (C - [0, 118, -1])).sum(1))[:, None]; N = unit(gaussian_filter1d(N, 2, axis=0, mode='nearest')); P = C + N * clearance(C, N, q, y, 'plain')[:, None]; print('chest strap ends at height', P[-1, 1].round(1), 'depth', P[-1, 2].round(1))
    W, D = borrow(P, gp, gw, 14, 1.5), borrow(P, gp, gd.reshape(len(gd), -1), 24, 1.5).reshape(len(P), -1, 3); W, D = gaussian_filter1d(W, 3, axis=0, mode='nearest'), gaussian_filter1d(D, 3, axis=0, mode='nearest')
    for i, k in enumerate(SHAPES):
        if WARDROBE.get(k): D[:, i] += N * clearance(P + D[:, i], N, q, y, k)[:, None]
    CHEST.append((P, N, HEAD_STRAP, W / W.sum(1)[:, None], D, (0, 1.0)))
def chest(m):
    for a in CHEST: m.ribbon(*a)
    return m
ROLLED = 37.                                       # sleeves rolled to the middle of the forearm
SLEEVE = WRIST - .6                                 # vanilla flattens the arm above this point when sleeves cover it
BODIES = {'_body_bare': chest(arm_piece(0)).done(), '_body_sleeved': chest(arm_piece(SLEEVE)).done(), '_body_rolled': chest(arm_piece(ROLLED)).done(), '_body_gloved': chest(Mesh(BB, SHAPES)).done()}

for k, m in HEADS.items(): m.save(HEAD_DONOR, NAME + k); print(k or 'bare head', len(m.P), 'verts', len(m.T), 'tris', m.P.min(0).round(1), m.P.max(0).round(1))
for k, m in BODIES.items():
    m.save(BODY_DONOR, NAME + k); print(k, len(m.P), 'verts', len(m.T), 'tris', m.P.min(0).round(1), m.P.max(0).round(1))
    for i, sh in enumerate(SHAPES): m.save(BODY_DONOR, f'{NAME}{k}_bs_{sh}', m.D[:, i])
if '--mesh-only' in sys.argv: sys.exit()

# ==== TEXTURES ====
Z = 1024; rng = np.random.default_rng(5); vv, uu = np.mgrid[0:Z, 0:Z] / Z
def noise(rad): a = np.asarray(Image.fromarray((rng.random((Z, Z)) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(rad)), float); return (a - a.mean()) / a.std()
inside = lambda r: (uu >= r[0]) & (uu < r[2]) & (vv >= r[1]) & (vv < r[3])
def drawing(rect, lines, width, blur):
    """strokes in 0..1 of a rectangle, as a soft height"""
    big = Image.new('L', (Z * 2, Z * 2)); d = ImageDraw.Draw(big); f = lambda p: ((rect[0] + p[0] * (rect[2] - rect[0])) * Z * 2, (rect[1] + p[1] * (rect[3] - rect[1])) * Z * 2); w = width * (rect[2] - rect[0]) * Z * 2
    for ln in lines:
        pts = [f(p) for p in ln[0]]; w0, w1 = (w * x for x in ln[1])
        for a, b in zip(pts[:-1], pts[1:]):
            n = max(2, int(np.hypot(b[0] - a[0], b[1] - a[1]) / 2))
            for t in np.linspace(0, 1, n): x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; q = (w0 + (w1 - w0) * t) / 2; d.ellipse((x - q, y - q, x + q, y + q), fill=255)
    return np.asarray(big.resize((Z, Z), Image.BOX).filter(ImageFilter.GaussianBlur(blur)), float) / 255
def curve(*k): k = np.array(k, float); t = np.linspace(0, 1, len(k)); u = np.linspace(0, 1, 24); return [tuple(p) for p in np.stack([PchipInterpolator(t, k[:, i])(u) for i in (0, 1)], -1)]
def shin(tops):
    base = curve((tops[0], .20), (tops[0] + .02, .50), (.30, .78), (.52, .83), (.76, .74), (tops[-1] - .01, .50), (tops[-1], .20)); L = [(base, (1, 1))]
    for x in tops[1:-1]: L.append((curve((x, .20), (x - .02, .48), (.48 + (x - .5) * .5, .80)), (1, .7)))
    return L + [([(x - .045, .19), (x + .035, .16)], (1.5, 1.1)) for x in tops]                                      # the small heads on the arms
relief = drawing(SHIN3, shin([.17, .5, .83]), .085, 1.6) + drawing(SHIN4, shin([.14, .38, .62, .86]), .075, 1.6)
groove = sum(drawing(GROOVES, [([(x, 0), (x, 1)], (1, 1))], .022, 1.2) for x in (.25, .5, .75))                      # the four compartments
cross = drawing(KNOT, [([(.05, .3), (.95, .3)], (1, 1)), ([(.05, .7), (.95, .7)], (1, 1)), ([(.3, .05), (.3, .95)], (1, 1)), ([(.7, .05), (.7, .95)], (1, 1))], .3, 4)
q = .06; st = [((a, q), (a + .035, q)) for a in np.arange(.07, .92, .075)]; stitch = drawing(STITCHED, [(list(p), (1, 1)) for a in st for p in (a, [(x, 1 - y) for x, y in a], [(y, x) for x, y in a], [(1 - y, x) for x, y in a])], .02, .8)
sv = np.clip((vv - STRAP_V[0]) / (STRAP_V[1] - STRAP_V[0]), 0, 1); strap = (vv > STRAP_V[0] - .01) & (vv < STRAP_V[1] + .01); rim = np.exp(-((np.minimum(sv, 1 - sv) - .13) / .05) ** 2) * strap
cap_r = np.hypot(uu - CAP_C[0], vv - CAP_C[1]) / CAP_R; cap_a = np.arctan2(uu - CAP_C[0], CAP_C[1] - vv); disc = (vv > .6) & (uu < .42); hem = (vv > .6) & (uu >= .42); cloth = disc | hem
seam = np.exp(-((np.abs((cap_a / (2 * np.pi) * 6) % 1 - .5) * cap_r * CAP_R * 2 * np.pi / 6 / .0022) ** 2)) * disc * (cap_r < 1.05); sew = np.exp(-((vv - .675) / .0016) ** 2) * (np.sin(uu * 900) > -.2) * hem
weave = np.sin(uu * Z * np.pi / 2) * .5 + np.sin(vv * Z * np.pi / 2) * .5
leather = .55 * noise(1.5) + .8 * noise(4) + .8 * noise(14)
height = np.where(cloth, 1.4 * weave + .8 * noise(1.5) + 1.2 * noise(7) - 7 * seam - 4 * sew, leather + 34 * relief - 14 * groove + 26 * cross + 9 * stitch - 6 * rim)
g = gaussian_filter(height, .7); gx, gy = np.gradient(g, axis=1), np.gradient(g, axis=0); k = .13; l = np.sqrt((gx * k) ** 2 + (gy * k) ** 2 + 1); nX, nY = (-gx * k / l + 1) * 127.5, (-gy * k / l + 1) * 127.5
BLACK, WORN, THREAD = (np.array(x, float) for x in ((31, 29, 29), (78, 69, 61), (120, 108, 88)))
edge = np.zeros((Z, Z))                                                  # rubbed edges
for r_ in (SHIN3, SHIN4, GROOVES, PLAIN, STITCHED): d = np.minimum(np.minimum(uu - r_[0], r_[2] - uu), np.minimum(vv - r_[1], r_[3] - vv)); edge += np.exp(-(d / .006) ** 2) * inside(r_) * .5
edge += .55 * np.exp(-(np.minimum(sv, 1 - sv) / .07) ** 2) * strap + .8 * relief + .75 * inside(EDGE); edge = np.clip(edge * (1 + .25 * noise(5)), 0, 1)[..., None]
hide = (BLACK * (1 - edge) + WORN * edge) * (1 + .05 * noise(3) - .35 * groove)[..., None]; hide = hide * (1 - .8 * stitch[..., None]) + THREAD * .8 * stitch[..., None]
shade = (1 + .03 * gaussian_filter(weave, .5) + .025 * noise(8) - .22 * seam - .2 * sew - .16 * np.clip((cap_r - .8) / .2, 0, 1) * disc)[..., None]
CAPS = {'linen': (206, 194, 168), 'brown': (112, 82, 56), 'dark': (62, 56, 54)}
painted = lambda c: np.where(cloth[..., None], np.array(c, float) * shade, hide)
im = lambda a: Image.fromarray(np.clip(a, 0, 255).astype('uint8')); zero = np.zeros((Z, Z))
for c, rgb in CAPS.items(): im(painted(rgb)).save(WORK + f'diffuse_{c}.png')
im(np.dstack([nX, 255 - nY, 255 / l])).save(WORK + 'normal_gl.png')      # previews only: Blender's green is flipped
def shrink(img, n):
    """Box-shrink each channel on its own. An RGBA resize weights colour by alpha, and a mask's alpha is 0: every smaller level came out black."""
    return Image.merge(img.mode, [c.resize((n, n), Image.BOX) for c in img.split()])
def dds(name, arr, fmt, mips=9):
    img = im(arr); body_ = b''; hdr = None; n = Z
    for i in range(mips):
        f = io.BytesIO(); shrink(img, n).save(f, 'DDS', pixel_format=fmt); f = f.getvalue(); assert f[84:88] == fmt.encode(); hdr = hdr or bytearray(f[:128]); body_ += f[128:]; n //= 2
    struct.pack_into('<I', hdr, 8, 0xA1007); struct.pack_into('<I', hdr, 20, (Z // 4) ** 2 * (8 if fmt == 'DXT1' else 16)); struct.pack_into('<I', hdr, 28, mips); struct.pack_into('<I', hdr, 108, 0x401008)
    open(OUT + NAME + '_' + name + '.dds', 'wb').write(bytes(hdr) + body_)
# The cap is tinted in the game, by a palette row or the barbershop's colour picker; the leather is painted.
dds('diffuse', np.where(cloth[..., None], 245 * shade, hide), 'DXT1'); dds('masks', np.dstack([cloth * 255., zero, zero, zero]), 'DXT5', 3)
def palette(name, rows):
    """Palette the game picks a row from: one 16-colour row each, four columns per mask channel."""
    f = MOD + '/gfx/portraits/accessory_variations/textures/kehillah_color_palette_' + name + '.dds'; p = Image.new('RGB', (16, 16))
    for y, r in enumerate(rows):
        for x in range(16): p.putpixel((x, y), tuple(r[min(x // 4, len(r) - 1)]))
    p.save(f + '.tmp', 'DDS'); os.replace(f + '.tmp', f)
palette('tefillin_cap', [[CAPS[c]] for c, n in (('linen', 7), ('brown', 5), ('dark', 4)) for _ in range(n)])
# green: how strongly it reflects, 82 on vanilla's leather eye patch, 0 on wool. alpha: roughness, 155 and 222.
dds('normal', np.dstack([nX, nX, zero, nY]), 'DXT5'); dds('properties', np.dstack([zero, np.where(cloth, 0, 82), zero, np.where(cloth, 222, 150 + 6 * noise(6))]), 'DXT5')

# ==== ASSET ====
A = '# Generated by scripts/tefillin/build_tefillin.py\n'
def asset(entity, mesh, shapes=(), tint=False):
    bs = ''.join(f'	blend_shape = {{ id = "{entity}_bs_{k}"	type = "{mesh}_bs_{k}.mesh" }}\n' for k in shapes); at = ''.join(f'	attribute = {{ name = "bs_body_{a}"	blend_shape = "{entity}_bs_{k}" }}\n' for k, a in shapes.items()) if shapes else ''
    user = f'''
	game_data = {{
		portrait_entity_user_data = {{
			portrait_accessory = {{
				pattern_mask = "gfx/models/portraits/m_headgear/kehillah/tefillin_01/{NAME}_masks.dds"
				variation = "kehillah_tefillin_cap"
			}}
		}}
	}}
''' if tint else ''
    return f'''
pdxmesh = {{
	name = "{entity}_mesh"
	file = "{mesh}.mesh"

{bs}	meshsettings = {{
		name = "{mesh}Shape"
		index = 0
		texture_diffuse = "{NAME}_diffuse.dds"
		texture_normal = "{NAME}_normal.dds"
		texture_specular = "{NAME}_properties.dds"
		shader = "portrait_attachment{'_pattern' if tint else ''}"
		shader_file = "gfx/FX/jomini/portrait.shader"
	}}
}}

entity = {{
	name = "{entity}_entity"
	pdxmesh = "{entity}_mesh"
{at}{user}}}
'''
A += asset(NAME + '_bare', NAME) + asset(NAME + '_cap', NAME + '_cap', tint=True)
for k in BODIES: A += asset(NAME + k, NAME + k, dict(infant='infant_1', fat='fat_1', dwarf='dwarf_1', musc='muscular_1', gaunt='gaunt_1', old='old_1'))
open(OUT + NAME + '.asset', 'w', encoding='utf-8-sig', newline='\n').write(A)
