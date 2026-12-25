"""Draw the community arms' own emblems that are not lamps: the pointed doorway
of Egypt and the Levant, and the Crown of Torah over an open scroll.

CK3 colored emblems: color1 is the base, green blends to color2, blue is an
overlay (128 neutral), alpha is coverage. Requires Pillow.

    python scripts/kehillah_build_community_emblems.py [output folder]
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

from kehillah_build_menorah_emblems import OUT, SIZE, bezier, write_dds

UNIT, SS = 512, 4


class Pen:
    """Draws coverage and the second colour side by side."""

    def __init__(self):
        self.cover, self.second = (Image.new("L", (UNIT * SS, UNIT * SS)) for _ in range(2))
        self.layers = ImageDraw.Draw(self.cover), ImageDraw.Draw(self.second)

    def _draw(self, method, shape, gold, cut, **kw):
        cover, second = self.layers
        getattr(cover, method)(shape, fill=0 if cut else 255, **kw)
        # A cut keeps the colour beneath it, so edges do not blend to color1.
        if not cut:
            getattr(second, method)(shape, fill=255 if gold else 0, **kw)

    def rect(self, x0, y0, x1, y1, r=0, gold=False, cut=False):
        self._draw("rounded_rectangle", [v * SS for v in (x0, y0, x1, y1)], gold, cut, radius=r * SS)

    def poly(self, pts, gold=False, cut=False):
        self._draw("polygon", [(x * SS, y * SS) for x, y in pts], gold, cut)

    def disc(self, x, y, r, gold=False, cut=False):
        self._draw("ellipse", [v * SS for v in (x - r, y - r, x + r, y + r)], gold, cut)

    def line(self, pts, w, gold=False, cut=False):
        self._draw("line", [(x * SS, y * SS) for x, y in pts], gold, cut, width=round(w * SS), joint="curve")

    def image(self):
        a, g = (im.resize((SIZE, SIZE), Image.BOX) for im in (self.cover, self.second))
        return Image.merge("RGBA", (Image.new("L", a.size), g, Image.new("L", a.size, 126), a))


def doorway():
    """Wall in color1, a trim round the opening in color2."""
    def arch(x0, spring, apex):
        half = bezier((x0, spring), (x0, spring - 118), (x0 + 70, apex + 92), (256, apex))
        return half + [(512 - x, y) for x, y in reversed(half[:-1])]
    p = Pen()
    p.rect(0, 0, 512, 512)
    p.poly([(56, 512)] + arch(56, 238, 10) + [(456, 512)], gold=True)
    p.poly([(82, 512)] + arch(82, 240, 44) + [(430, 512)], cut=True)
    return p.image()


def quad(p0, p1, p2, n=32):
    return [tuple((1 - t) ** 2 * a + 2 * (1 - t) * t * b + t * t * c for a, b, c in zip(p0, p1, p2))
            for t in (i / n for i in range(n + 1))]


def crown(p, cx, base, w, h):
    """Five points with pearls on a banded rim."""
    half, xs, tops = w / 2, (-1, -.5, 0, .5, 1), (.70, .84, 1, .84, .70)
    pts = [(cx - half * .84, base)]
    for i, (x, t) in enumerate(zip(xs, tops)):
        pts.append((cx + x * half, base - h * t))
        if i < 4:
            pts.append((cx + (x + .25) * half * .95, base - h * .40))
    p.poly(pts + [(cx + half * .84, base)], gold=True)
    for x, t in zip(xs, tops):
        p.disc(cx + x * half, base - h * t - h * .06, h * .125, gold=True)
    p.rect(cx - half * .84, base + h * .10, cx + half * .84, base + h * .32, h * .06, gold=True)


def scroll(p, cx, cy, w, h, lines=4):
    """An open scroll: parchment in color1, staves in color2, writing cut out."""
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    roll = w * .15
    p.poly(quad((x0, y0 + h * .10), (cx, y0 + h * .20), (x1, y0 + h * .10))
           + quad((x1, y1 - h * .10), (cx, y1), (x0, y1 - h * .10)))
    margin, gap, top = roll * .5 + w * .085, w * .055, y0 + h * .25
    step = (h * .55) / (lines - 1)

    def sag(x):
        u = (x - x0) / w
        return h * .035 * (4 * u * (1 - u) - .5)
    for a, b in ((x0 + margin, cx - gap), (cx + gap, x1 - margin)):
        for i in range(lines):
            p.line([(x, top + i * step + sag(x)) for x in (a, (a + b) / 2, b)], h * .062, cut=True)
    for x in (x0, x1):
        p.rect(x - roll / 2 - w * .028, y0 - 4, x + roll / 2 + w * .028, y1 + 4, 10, cut=True)
        p.rect(x - roll / 2, y0, x + roll / 2, y1, roll * .22)
        for s, y in ((-1, y0), (1, y1)):
            p.rect(x - roll * .20, min(y, y + s * h * .20), x + roll * .20, max(y, y + s * h * .20), 4, gold=True)
            p.rect(x - roll * .72, min(y, y + s * h * .065), x + roll * .72, max(y, y + s * h * .065), 6, gold=True)
            p.disc(x, y + s * h * .19, roll * .36, gold=True)


def crown_of_torah():
    p = Pen()
    crown(p, 256, 150, 190, 104)
    scroll(p, 256, 318, 276, 184)
    return p.image()


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    for design in (doorway, crown_of_torah):
        write_dds(out / f"ce_kehillah_{design.__name__}.dds", design())
