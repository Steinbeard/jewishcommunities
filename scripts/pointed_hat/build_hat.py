"""Build the northern European pointed hat (.mesh + texture PNGs) for CK3 portraits.

Space is the game's: Y up, face toward -Z, roughly centimetres. The skeleton and skin
weights come from a vanilla cap, so the hat follows the head the way that cap does.
Needs numpy, Pillow and the IO PDX Mesh add-on (see pdxio.py). Usage: build_hat.py knob|plain|soft [--mesh-only]. Writes the game files; previews go to ./out.
"""
import copy, os, sys
import numpy as np
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pdxio import read, write, GM
MOD = os.path.abspath(HERE + '/../..'); VAR = sys.argv[1]            # knob | plain | soft
NAME = 'm_headgear_kehillah_pointed_hat_' + VAR; REL = 'gfx/models/portraits/m_headgear/kehillah/pointed_hat_' + VAR + '/'
OUT = MOD + '/' + REL; WORK = HERE + '/out/' + VAR + '_'; SEG = 48
CAP = GM + 'm_headgear/gdp/western_com_01/m_headgear_sec_gdp_western_com_01.mesh'
RX, RZ, CZ, CY = 11.5, 12.6, -0.6, 49.6      # opening half-axes, centre
TILT = 0.19                                   # front of the rim sits higher than the back

# Profiles: (offset outward from the opening in cm, height). -11.5 is the axis.
# knob: 14th century, rounded crown, even stalk, ball (Codex Manesse).
# plain: the earlier "oil-can" form, a stiff brim curving up to a point.
# soft: brimless Phrygian-style cap with the point fallen forward.
DESIGNS = {
 'knob': dict(
  under=[(-2.0, 3.2), (-1.5, 1.2), (-1.0, 0), (.6, -.4), (2.9, -.8), (4.8, -.95), (6.2, -.6), (7.1, .2)],
  brim=[(7.1, .2), (7.35, .6), (7.0, .8), (6.0, .15), (4.6, -.15), (2.8, .0), (1.5, .35), (.75, .8)],
  crown=[(.75, .8), (1.1, 1.2), (1.1, 1.75), (.65, 2.2), (.25, 2.5), (0, 4), (-.6, 6), (-1.8, 8), (-3.6, 9.8), (-5.9, 11.1), (-8.1, 12), (-9.5, 12.9), (-10.1, 14)],
  tip=[(-10.1, 14), (-10.35, 16), (-10.4, 18.5), (-10.4, 20), (-9.9, 20.5), (-9.5, 21.4), (-9.5, 22.2), (-9.9, 23.1), (-10.6, 23.7), (-11.5, 23.9)],
  ring=2, stitch=6.1, bend=0, lean=1.6, dent=1.0, fit=.97),
 'plain': dict(
  under=[(-2.0, 3.6), (-1.5, 1.4), (-1.0, 0), (.6, -.35), (2.8, -.6), (4.4, -.6), (5.9, -.2), (6.9, .35)],
  brim=[(6.9, .35), (7.1, .7), (6.8, .9), (5.4, .6), (3.8, .75), (2.5, 1.35), (1.6, 2.2), (.9, 3.2)],
  crown=[(.9, 3.2), (1.2, 3.55), (1.15, 4.05), (.6, 4.45), (.2, 4.8), (-.4, 6.3), (-1.4, 8), (-2.9, 9.7), (-4.7, 11.3), (-6.5, 12.7), (-8, 14.1), (-9, 15.5), (-9.6, 16.8)],
  tip=[(-9.6, 16.8), (-10, 18), (-10.3, 19), (-10.7, 19.7), (-11.5, 20)],
  ring=2, stitch=6.0, bend=0, lean=1.2, dent=1.0, fit=.95),
 'soft': dict(
  under=[(-2.0, 3.2), (-1.5, 1.2), (-1.0, 0), (.1, -.3), (.95, -.05)],
  brim=[(.95, -.05), (1.35, .6), (1.4, 1.4), (1.15, 2.1), (.6, 2.6)],
  crown=[(.6, 2.6), (.55, 4.5), (.3, 7), (-.6, 9.3), (-2.0, 11.4), (-3.7, 13.1), (-5.3, 14.6), (-6.7, 16), (-7.9, 17.4), (-8.8, 18.8), (-9.4, 20.2)],
  tip=[(-9.4, 20.2), (-9.8, 21.4), (-10.2, 22.5), (-10.7, 23.4), (-11.5, 23.8)],
  ring=None, stitch=None, bend=2.0, lean=0, dent=2.2, fit=.94)}
# Size, set after seeing the hats in the game. The crowns have little room left: see hair_check.py.
BRIM = .6                                     # brim width kept, beyond 1.5 cm from the opening
STALK = .8                                    # height kept above 12 cm (brimmed hats)
G = DESIGNS[VAR]; short = lambda o: 1.5 + (o - 1.5) * BRIM if o > 1.5 else o
if G['stitch']:
    for part in ('under', 'brim', 'crown', 'tip'): G[part] = [(short(o), min(h, 12) + max(h - 12, 0) * STALK) for o, h in G[part]]
    G['stitch'] = short(G['stitch'])
under, brim, crown, stalk = G['under'], G['brim'], G['crown'], G['tip']
th = np.linspace(0, 2 * np.pi, SEG + 1); HB, HT = 10.5, stalk[-1][1]
_h = np.linspace(HB, HT, 400); _q = (_h - HB) / (HT - HB); _phi = G['bend'] * _q * _q * (3 - 2 * _q); _d = _h[1] - _h[0]
_cz = np.r_[0, np.cumsum(-np.sin(_phi[:-1]) * _d)]; _cy = HB + np.r_[0, np.cumsum(np.cos(_phi[:-1]) * _d)]

def point(off, h, t):
    r = (RX + off) / RX                                       # 0 at the tip
    k = np.clip((off + 6) / 6, 0, 1)                          # oval at the head, round at the tip
    rx = RX + off; rz = k * (RZ + off) + (1 - k) * rx
    w = np.clip(off / 7, 0, 1); dy = w * (.5 * np.sin(2 * t + .6) + .28 * np.sin(3 * t + 2))  # hand-worked brim
    m = G['dent'] * np.clip(h / 12, 0, 1) * np.clip(r, 0, 1)
    d = 1 + .022 * m * np.sin(3 * t + 1 + h * .25) + .014 * m * np.sin(5 * t - h * .3)
    d *= np.interp(h, [3, 9], [.94, .98]) * G['fit']                     # snug at the band, room for hair above
    x, z = rx * np.sin(t) * d, -rz * np.cos(t) * d; tilt = TILT * z * np.clip(1 - h / 30, .2, 1)
    if G['bend'] and h > HB:
        p, cz, cy = (np.interp(h, _h, a) for a in (_phi, _cz, _cy)); return np.stack([x, CY + cy + z * np.sin(p) - tilt * np.cos(p), CZ + cz + z * np.cos(p)], -1)
    b = np.clip((h - 8) / 20, 0, 1) ** 1.6                    # the point leans back a little
    return np.stack([x + .3 * G['lean'] * b, CY + h + dy - tilt, CZ + z + G['lean'] * b], -1)

def arclen(prof):
    a = np.array(prof, float); return np.r_[0, np.cumsum(np.hypot(*np.diff(a, axis=0).T))]

P, U0, U1, T, chart, prof_all = [], [], [], [], [], []
def add(prof, uvf, dens):
    base = sum(len(p) for p in P); s = arclen(prof); g = np.array([[point(o, h, t) for t in th] for o, h in prof])
    n = len(prof); P.append(g.reshape(-1, 3)); uv = np.array([[uvf(s[i], prof[i], t) for t in th] for i in range(n)]).reshape(-1, 2)
    U0.append(uv); U1.append(uv * (.0194 / dens)); chart.append(np.full(len(uv), len(P)))
    for i in range(n - 1):
        for j in range(SEG):
            a = base + i * (SEG + 1) + j; b, c, d = a + 1, a + SEG + 1, a + SEG + 2; T.extend([(a, b, c), (b, d, c)])
polar = lambda cx, cy, f: lambda s, o, t: (cx + f(s, o) * np.sin(t), cy - f(s, o) * np.cos(t))
K = .0112; cl = arclen(crown)[-1]; re = RX + crown[-1][0]; CK = .243 / (cl + re)
add(under, polar(.75, .75, lambda s, o: (RX + o[0]) * K), K)
add(brim, polar(.75, .25, lambda s, o: (RX + o[0]) * K), K)
add(crown, polar(.255, .255, lambda s, o: (cl - s + re) * CK), CK)
add(stalk, lambda s, o, t: (.03 + .42 * t / (2 * np.pi), .97 - s * .031), .031)
P = np.concatenate(P); U0 = np.concatenate(U0); U1 = np.concatenate(U1); T = np.array(T); chart = np.concatenate(chart)

# smooth normals across seams, winding as vanilla (cross product agrees with the normal)
key = np.unique(P.round(3), axis=0, return_inverse=True)[1].ravel()
c = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]])
if (c[chart[T[:, 0]] == 3] * (P[T].mean(1) - [0, CY + 6, CZ])[chart[T[:, 0]] == 3]).sum() < 0: T = T[:, ::-1]; c = -c
ok = np.linalg.norm(c, axis=1) > 1e-5; T, c = T[ok], c[ok]
acc = np.zeros((key.max() + 1, 3)); [np.add.at(acc, key[T[:, i]], c) for i in range(3)]
N = acc[key]; N /= np.linalg.norm(N, axis=1)[:, None] + 1e-12
e1, e2 = P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]; d1, d2 = U0[T[:, 1]] - U0[T[:, 0]], U0[T[:, 2]] - U0[T[:, 0]]
r = d1[:, 0] * d2[:, 1] - d2[:, 0] * d1[:, 1]; r = np.where(abs(r) < 1e-12, 1e-12, r)[:, None]
ta, tb = np.zeros_like(P), np.zeros_like(P)
for i in range(3): np.add.at(ta, T[:, i], (e1 * d2[:, 1:] - e2 * d1[:, 1:]) / r); np.add.at(tb, T[:, i], (e2 * d1[:, :1] - e1 * d2[:, :1]) / r)
ta -= N * (ta * N).sum(1)[:, None]; ta /= np.linalg.norm(ta, axis=1)[:, None] + 1e-12
W = np.sign((np.cross(N, ta) * tb).sum(1)); W[W == 0] = 1

# skin weights: blend the nearest vanilla-cap vertices
root = read(CAP); mesh = next(root.iter('mesh')); sk = mesh.find('skin'); nb = sk.get('bones')[0]
cp = np.array(mesh.get('p')).reshape(-1, 3); ix = np.array(sk.get('ix')).reshape(-1, 4); w = np.array(sk.get('w')).reshape(-1, 4)
full = np.zeros((len(cp), ix.max() + 1)); [np.add.at(full, (np.arange(len(cp)), np.maximum(ix[:, i], 0)), np.where(ix[:, i] >= 0, w[:, i], 0)) for i in range(4)]
D = np.linalg.norm(P[:, None] - cp[None], axis=2); near = np.argsort(D, 1)[:, :10]; iw = 1 / (np.take_along_axis(D, near, 1) + 1.5) ** 2
mix = (full[near] * iw[..., None]).sum(1); top = np.argsort(-mix, 1)[:, :4]; tw = np.take_along_axis(mix, top, 1); tw /= tw.sum(1)[:, None]
top = np.where(tw > 1e-4, top, -1 if (ix < 0).any() else 0); tw = np.where(tw > 1e-4, tw, 0); tw /= tw.sum(1)[:, None]

F = lambda a: [float(v) for v in np.asarray(a).ravel()]; I = lambda a: [int(v) for v in np.asarray(a).ravel()]
shape = root.find('object')[0]; shape.tag = NAME + 'Shape'; mesh.attrib.pop('sfs', None)
for k_, v in dict(p=F(P), n=F(N), ta=F(np.c_[ta, W]), u0=F(U0), u1=F(U1), tri=I(T)).items(): mesh.set(k_, v)
lo, hi = P.min(0), P.max(0); mid = (lo + hi) / 2; mesh.set('boundingsphere', F([*mid, np.linalg.norm(P - mid, axis=1).max()]))
bb = mesh.find('aabb'); bb.set('min', F(lo)); bb.set('max', F(hi)); sk.set('ix', I(top)); sk.set('w', F(tw))
os.makedirs(OUT, exist_ok=True); os.makedirs(HERE + '/out', exist_ok=True); write(WORK + 'tmp.mesh', root); os.replace(WORK + 'tmp.mesh', OUT + NAME + '.mesh')  # swap in one step: a debug game may be watching
print('verts', len(P), 'tris', len(T), 'bounds', lo.round(1), hi.round(1), 'weight sums', tw.sum(1).min().round(4), tw.sum(1).max().round(4), 'u0', U0.min().round(3), U0.max().round(3))

if '--mesh-only' in sys.argv: sys.exit()

# textures: felt height field -> normal; occlusion under the band -> diffuse; masks
Z = 1024; rng = np.random.default_rng(7)
def noise(rad, seed_shift=0):
    a = Image.fromarray((rng.random((Z, Z)) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(rad)); a = np.asarray(a, float); return (a - a.mean()) / a.std()
v, u = np.mgrid[0:Z, 0:Z] / Z
H = .45 * noise(1.2) + .9 * noise(3.5) + 2.2 * noise(11) + 3.5 * noise(28)
rb = np.hypot(u - .75, v - .25) / K - RX                      # cm outside the opening, brim top
ru = np.hypot(u - .75, v - .75) / K - RX
for rr, zone in ((rb, v < .5), (ru, v >= .5)) if G['stitch'] else ():                # a stitched line inside the brim edge
    a = np.arctan2(u - .75, .75 - v); st = np.exp(-((rr - G['stitch']) / .16) ** 2) * (np.sin(a * 120) > -.3); H = H - 7 * st * zone * (u > .5)
gx, gy = np.gradient(H, axis=1), np.gradient(H, axis=0); s = .11
nx, ny = -gx * s, -gy * s; l = np.sqrt(nx**2 + ny**2 + 1); im = lambda a: Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
nX, nY = (nx / l + 1) * 127.5, (ny / l + 1) * 127.5
sc = cl + re - np.hypot(u - .255, v - .255) / CK              # arc length up the crown
inC, inB, inU = (u < .51) & (v < .51), (u > .5) & (v < .5), (u > .5) & (v >= .5); ring = G['ring']; sr = arclen(crown)[4]
ao = np.ones((Z, Z)); ao -= .35 * np.exp(-np.clip(ru, 0, 9) / 3) * inU
if ring: ao -= .32 * np.exp(-((sc - sr) / .55) ** 2) * inC; ao -= .3 * np.exp(-np.clip(rb - .6, 0, 9) / .8) * inB
else: ao -= .3 * np.exp(-np.clip(sc, 0, 9) / .7) * inC
ao *= 1 + .022 * noise(9) + .02 * noise(40)
band = (sc < sr - .25) & inC if ring else inB
# Colour comes from the game: a palette row, or the barbershop's colour picker. The mask says where:
# red = hat (primary colours), green = band (secondary colours). The diffuse only adds shading.
full255, zero = np.full((Z, Z), 255.), np.zeros((Z, Z))
diffuse = np.dstack([ao * 247, ao * 239, ao * 233]); masks = np.dstack([full255, band * 255., zero, zero])
im(diffuse * np.where(band, .75, 1)[..., None] * [.66, .55, .41]).save(WORK + 'diffuse.png')   # preview only
im(np.dstack([nX, 255 - nY, 255 / l])).save(WORK + 'normal_gl.png')   # previews only: Blender's green is flipped

def shrink(img, n):
    """Box-shrink each channel on its own. An RGBA resize weights colour by alpha, and a mask's alpha is 0: every smaller level came out black."""
    return Image.merge(img.mode, [c.resize((n, n), Image.BOX) for c in img.split()])
def dds(name, arr, fmt, mips, Z=Z):
    """Block-compressed DDS with a full mip chain, header laid out as vanilla's."""
    import io, struct
    img = im(arr); body = b''; hdr = None; n = Z
    for i in range(mips):
        f = io.BytesIO(); shrink(img, n).save(f, 'DDS', pixel_format=fmt); f = f.getvalue(); assert f[84:88] == fmt.encode(), f[84:88]
        hdr = hdr or bytearray(f[:128]); size = (n // 4) ** 2 * (8 if fmt == 'DXT1' else 16); body += f[128:128 + size]; assert len(f) == 128 + size; n //= 2
    struct.pack_into('<I', hdr, 8, 0xA1007); struct.pack_into('<I', hdr, 20, (Z // 4) ** 2 * (8 if fmt == 'DXT1' else 16)); struct.pack_into('<I', hdr, 28, mips); struct.pack_into('<I', hdr, 108, 0x401008)
    open(OUT + NAME + '_' + name + '.dds', 'wb').write(bytes(hdr) + body)
dds('diffuse', diffuse, 'DXT1', 9); dds('normal', np.dstack([nX, nX, zero, nY]), 'DXT5', 9)
dds('properties', np.dstack([zero, zero, zero, zero + 222]), 'DXT5', 9); dds('masks', masks, 'DXT5', 3)   # 222: roughness of vanilla's plain wool
open(OUT + NAME + '.asset', 'w', encoding='utf-8-sig', newline='\n').write(f'''# Generated by scripts/pointed_hat/build_hat.py
pdxmesh = {{
	name = "{NAME}_mesh"
	file = "{NAME}.mesh"

	meshsettings = {{
		name = "{NAME}Shape"
		index = 0
		texture_diffuse = "{NAME}_diffuse.dds"
		texture_normal = "{NAME}_normal.dds"
		texture_specular = "{NAME}_properties.dds"
		shader = "portrait_attachment_pattern"
		shader_file = "gfx/FX/jomini/portrait.shader"
	}}
}}

entity = {{
	name = "{NAME}_entity"
	pdxmesh = "{NAME}_mesh"

	game_data = {{
		portrait_entity_user_data = {{
			portrait_accessory = {{
				pattern_mask = "{REL}{NAME}_masks.dds"
				variation = "kehillah_pointed_hat_{VAR}"
			}}
		}}
	}}
}}
''')
