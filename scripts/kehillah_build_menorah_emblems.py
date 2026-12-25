"""Draw the four Kehillah menorahs and write them as CK3 colored emblems.

Each lamp is built from parts: tapering arms, knops, cups, feet. A part is lit
from the upper left and cuts a dark engraved line into whatever it overlaps,
which is what keeps vanilla's lamp from reading as flat bars.

CK3 lays color1 under an overlay of the blue channel (128 is neutral), so blue
carries the engraving; alpha is coverage. The files carry a full mip chain,
because shields draw a 256 px emblem at 30 to 60 px.

    python scripts/kehillah_build_menorah_emblems.py [output folder]

Requires Pillow and numpy.
"""
import math
import struct
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "gfx/coat_of_arms/colored_emblems"
UNIT = 512          # drawing coordinates
SS = 3              # supersampling on top of that
SIZE = 256          # file size
MID = UNIT / 2
SPACING = 66        # between lamps
# Small charges sit above some lamps, down to about y = 80 in these units.
NEUTRAL, ENGRAVED = 126, 80


class Lamp:
    def __init__(self):
        self.n = UNIT * SS
        self.cover = np.zeros((self.n, self.n), bool)
        self.shade = np.full((self.n, self.n), float(NEUTRAL))

    def _mask(self, draw_fn):
        im = Image.new("L", (self.n, self.n))
        draw_fn(ImageDraw.Draw(im))
        return im

    def add(self, draw_fn, outline=3.0, relief=17, soft=5):
        """Lay one part on the lamp: engraved edge, then its own light."""
        im = self._mask(draw_fn)
        # Only the part's own surroundings need blurring.
        pad = round(4 * SS * max(outline, soft))
        x0, y0, x1, y1 = im.getbbox()
        box = (max(0, x0 - pad), max(0, y0 - pad), min(self.n, x1 + pad), min(self.n, y1 + pad))
        im = im.crop(box)
        area = np.s_[box[1]:box[3], box[0]:box[2]]
        cover, shade = self.cover[area], self.shade[area]
        mask = np.asarray(im) > 127
        if outline:
            grown = np.asarray(im.filter(ImageFilter.GaussianBlur(outline * SS * .8))) > 22
            shade[grown & cover & ~mask] = ENGRAVED
        blur = np.asarray(im.filter(ImageFilter.GaussianBlur(soft * SS)), float) / 255
        d = round(soft * SS * .7)
        light = np.roll(blur, (-d, -d), (0, 1)) - np.roll(blur, (d, d), (0, 1))
        shade[mask] = np.clip(NEUTRAL + relief * light * 1.6, 70, 168)[mask]
        cover |= mask

    def engrave(self, points, width=3.0):
        im = self._mask(lambda d: d.line([(x * SS, y * SS) for x, y in points], fill=255, width=round(width * SS), joint="curve"))
        self.shade[(np.asarray(im) > 127) & self.cover] = ENGRAVED

    # Parts -------------------------------------------------------------

    def arm(self, path, w0, w1, **kw):
        """A stroke whose width runs from w0 to w1 along the path."""
        pts = resample(path, 1.0)

        def draw(d):
            for i, (x, y) in enumerate(pts):
                r = (w0 + (w1 - w0) * i / (len(pts) - 1)) / 2
                d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=255)
        self.add(draw, **kw)

    def bead(self, x, y, length, width, angle=90, **kw):
        """An oval knop lying along `angle` (degrees; 90 is upright)."""
        a = math.radians(angle)
        pts = []
        for i in range(48):
            t = i / 48 * math.tau
            u, v = math.cos(t) * length / 2, math.sin(t) * width / 2
            pts.append(((x + u * math.cos(a) - v * math.sin(a)) * SS, (y + u * math.sin(a) + v * math.cos(a)) * SS))
        self.add(lambda d: d.polygon(pts, fill=255), **kw)

    def poly(self, pts, **kw):
        self.add(lambda d: d.polygon([(x * SS, y * SS) for x, y in pts], fill=255), **kw)

    def turned(self, x, y, profile, **kw):
        """A shape turned on a lathe: (dy, half width) pairs, smoothed."""
        prof = smooth(profile)
        self.poly([(x - w, y + dy) for dy, w in prof] + [(x + w, y + dy) for dy, w in reversed(prof)], **kw)

    def cup(self, x, top, half=21, height=46):
        """A goblet with a rolled rim."""
        self.turned(x, top, [(6, half * .92), (height * .45, half * .80), (height * .78, half * .46), (height, half * .40)])
        self.poly([(x - half, top), (x + half, top), (x + half, top + 10), (x - half, top + 10)], relief=14, soft=3)

    def flame(self, x, base, h=30, w=17):
        pts = bezier((x, base - h), (x + w * .20, base - h * .55), (x + w * .75, base - h * .42), (x + w * .42, base)) + \
            bezier((x - w * .42, base), (x - w * .75, base - h * .42), (x - w * .20, base - h * .55), (x, base - h))
        self.poly(pts, outline=0, relief=12, soft=3)

    # Output ------------------------------------------------------------

    def image(self, size=SIZE):
        alpha = Image.fromarray((self.cover * 255).astype("uint8"))
        shade = Image.fromarray(np.where(self.cover, self.shade, NEUTRAL).astype("uint8"))
        zero = Image.new("L", (size, size))
        return Image.merge("RGBA", (zero, zero, shade.resize((size, size), Image.BOX), alpha.resize((size, size), Image.BOX)))


def bezier(p0, p1, p2, p3, n=40):
    return [tuple((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d
                  for a, b, c, d in zip(p0, p1, p2, p3)) for t in (i / n for i in range(n + 1))]


def resample(path, step):
    path = np.array(path, float)
    seg = np.hypot(*np.diff(path, axis=0).T)
    s = np.concatenate([[0], np.cumsum(seg)])
    q = np.linspace(0, s[-1], max(2, int(s[-1] / step)))
    return list(zip(np.interp(q, s, path[:, 0]), np.interp(q, s, path[:, 1])))


def at(path, frac):
    """Point and direction (degrees) a fraction of the way along a path."""
    pts = resample(path, 1.0)
    i = min(len(pts) - 3, max(2, round(frac * (len(pts) - 1))))
    (x0, y0), (x1, y1) = pts[i - 2], pts[i + 2]
    return pts[i][0], pts[i][1], math.degrees(math.atan2(y1 - y0, x1 - x0))


def smooth(profile, n=60):
    ys = [p[0] for p in profile]
    q = np.linspace(ys[0], ys[-1], n)
    w = np.interp(q, ys, [p[1] for p in profile])
    pad = np.pad(w, 4, mode="edge")
    w2 = np.convolve(pad, np.ones(9) / 9, mode="valid")
    w2[0], w2[-1] = w[0], w[-1]
    return list(zip(q, w2))


def mirror(path):
    return [(2 * MID - x, y) for x, y in path]


def both(path):
    return path, mirror(path)


def tripod(lamp, top, foot, spread, w=22):
    """Three curved legs with pad feet, the oldest foot in Jewish art."""
    for leg in both(bezier((MID, top), (MID - spread * .35, top + 6), (MID - spread * .95, (top + foot) / 2 - 8), (MID - spread, foot - 8))):
        lamp.arm(leg, w * 1.05, w * .8)
    lamp.arm([(MID, top), (MID, foot - 8)], w, w * .85)
    for x in (MID - spread, MID, MID + spread):
        lamp.turned(x, foot - 17, [(0, 9), (8, 15), (17, 20)])


# The four lamps --------------------------------------------------------


def curved():
    """Round arms with knops on three legs, as in medieval Hebrew Bibles."""
    lamp, top, spring = Lamp(), 86, 138
    lamp.arm([(MID, 410), (MID, spring - 10)], 30, 25)
    for k in (3, 2, 1):
        r = k * SPACING
        half = [(MID - r * math.sin(math.radians(a)), spring + r * math.cos(math.radians(a))) for a in range(0, 91, 2)]
        for path in both(half):
            lamp.arm(path + [(path[-1][0], spring - 10)], 21, 25)
        for path in both(half):
            for f in {3: (.36, .68), 2: (.52,), 1: ()}[k]:
                x, y, a = at(path, f)
                lamp.bead(x, y, 22, 37, a)
    for k in (1, 2, 3):
        lamp.bead(MID, spring + k * SPACING, 26, 46)
    lamp.turned(MID, 350, [(0, 13), (12, 24), (24, 13)])
    tripod(lamp, 394, 470, 84, 24)
    lamp.bead(MID, 396, 28, 50)
    for i in range(-3, 4):
        lamp.cup(MID + i * SPACING, top)
    return lamp


def angular():
    """Straight arms rising to one height, after Maimonides' own sketch."""
    lamp, top, spring = Lamp(), 86, 136
    lamp.arm([(MID, 414), (MID, spring - 8)], 30, 25)
    slope = 1.02
    for k in (3, 2, 1):
        dx = k * SPACING
        for path in both([(MID, spring + dx * slope), (MID - dx, spring)]):
            lamp.arm(path, 22, 25)
            if k > 1:
                x, y, a = at(path, .52)
                lamp.bead(x, y, 22, 38, a)
    for k in (1, 2, 3):
        lamp.bead(MID, spring + k * SPACING * slope, 26, 46)
    lamp.turned(MID, 354, [(0, 13), (13, 26), (26, 13)])
    # A domed foot on a plain rim.
    lamp.turned(MID, 402, [(0, 15), (14, 24), (34, 50), (50, 82)], soft=8)
    lamp.poly([(MID - 88, 450), (MID + 88, 450), (MID + 88, 467), (MID - 88, 467)])
    for i in range(-3, 4):
        x = MID + i * SPACING
        # Goblets drawn as he drew them, wide-mouthed and pointed below.
        lamp.poly([(x - 20, top + 4), (x + 20, top + 4), (x + 8, top + 56), (x - 8, top + 56)])
        lamp.poly([(x - 22, top), (x + 22, top), (x + 21, top + 11), (x - 21, top + 11)], relief=14, soft=3)
    return lamp


def angular_tiered():
    """Low, wide, ringed arms on a stepped pedestal, after the Arch of Titus."""
    lamp, top, spring = Lamp(), 92, 140
    lamp.arm([(MID, 372), (MID, spring - 10)], 32, 27)
    for k in (3, 2, 1):
        rx, ry = k * SPACING, k * 52 + 6
        half = [(MID - rx * math.sin(math.radians(a)), spring + ry * math.cos(math.radians(a))) for a in range(0, 91, 2)]
        for path in both(half):
            lamp.arm(path + [(path[-1][0], spring - 6)], 24, 27)
            n = {3: 4, 2: 3, 1: 1}[k]
            for i in range(n):
                x, y, a = at(path, (i + 1.0) / (n + .9))
                lamp.bead(x, y, 13, 36, a, outline=2.6)
    for k in (1, 2, 3):
        lamp.bead(MID, spring + k * 52 + 6, 30, 46)
    lamp.turned(MID, 334, [(0, 15), (12, 27), (24, 17), (40, 34)])
    # Two-storey pedestal.
    for y, half, h in ((372, 62, 32), (404, 94, 36)):
        lamp.poly([(MID - half + 7, y), (MID + half - 7, y), (MID + half, y + h), (MID - half, y + h)], soft=6)
        lamp.engrave([(MID - half + 14, y + h - 9), (MID + half - 14, y + h - 9)])
        for s in (-1, 1):
            lamp.engrave([(MID + s * half * .40, y + 2), (MID + s * half * .44, y + h - 9)])
    for i in range(-3, 4):
        lamp.cup(MID + i * SPACING, top, 22, 44)
    return lamp


def temple():
    """Squared arms gathered under a lamp bar with seven flames, on a tall
    stem and three legs, as on the floors of the old synagogues."""
    lamp, bar = Lamp(), 148
    lamp.arm([(MID, 408), (MID, bar)], 32, 26)
    for k, low in ((3, 304), (2, 256), (1, 208)):
        x, r = MID - k * SPACING, 46
        path = [(MID, low)] + bezier((x + r, low), (x + r * .40, low), (x, low - r * .40), (x, low - r)) + [(x, bar)]
        for p in both(path):
            lamp.arm(p, 21, 24)
        lamp.bead(MID, low, 26, 46)
    lamp.turned(MID, 340, [(0, 16), (14, 28), (28, 16)])
    tripod(lamp, 384, 470, 96, 27)
    lamp.bead(MID, 388, 28, 56)
    lamp.poly([(MID - 3 * SPACING - 25, bar - 10), (MID + 3 * SPACING + 25, bar - 10),
               (MID + 3 * SPACING + 18, bar + 10), (MID - 3 * SPACING - 18, bar + 10)], soft=4)
    for i in range(-3, 4):
        x = MID + i * SPACING
        lamp.flame(x, bar - 22, 36, 25)
        lamp.turned(x, bar - 27, [(0, 22), (9, 18), (17, 10)], soft=3)
    return lamp


DESIGNS = (curved, angular, angular_tiered, temple)


def write_dds(path, image):
    """Uncompressed BGRA with every mip level, each channel shrunk alone."""
    side = image.width
    levels = side.bit_length()
    data = b"DDS " + struct.pack("<7I", 124, 0x2100F, side, side, side * 4, 0, levels)
    data += bytes(44) + struct.pack("<8I", 32, 0x41, 0, 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000)
    data += struct.pack("<5I", 0x401008, 0, 0, 0, 0)
    for level in range(levels):
        n = max(1, side >> level)
        r, g, b, a = (c.resize((n, n), Image.BOX) for c in image.split())
        data += Image.merge("RGBA", (b, g, r, a)).tobytes()
    path.write_bytes(data)


def draw(design):
    return design().image()


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    out.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(len(DESIGNS)) as pool:
        for design, image in zip(DESIGNS, pool.map(draw, DESIGNS)):
            write_dds(out / f"ce_kehillah_menorah_{design.__name__}.dds", image)
