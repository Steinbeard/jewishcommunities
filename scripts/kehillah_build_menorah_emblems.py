"""Build single-color CK3 heraldic menorahs from editable vector geometry.

CK3's colored emblems use the blue channel as their first tint mask and alpha
for coverage. Render larger and downsample for clean edges at shield scale.
Requires Pillow. Output is uncompressed 256px RGBA DDS.
"""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'gfx/coat_of_arms/colored_emblems'
S = 4
BLUE = (0, 0, 128, 255)


def coords(points):
    return [(round(x*S), round(y*S)) for x,y in points]


def bezier(a, b, c, d):
    result = []
    for i in range(41):
        t = i / 40
        u = 1-t
        result.append((u**3*a[0]+3*u*u*t*b[0]+3*u*t*t*c[0]+t**3*d[0],
                       u**3*a[1]+3*u*u*t*b[1]+3*u*t*t*c[1]+t**3*d[1]))
    return result


def build(style):
    im = Image.new('RGBA', (256*S,256*S), (0,0,0,0))
    d = ImageDraw.Draw(im)
    def line(points, width): d.line(coords(points), fill=BLUE, width=width*S, joint='curve')
    def poly(points): d.polygon(coords(points), fill=BLUE)
    def rect(x1,y1,x2,y2): d.rectangle((x1*S,y1*S,x2*S,y2*S), fill=BLUE)
    if style == 'curved':
        # Narrow, tall lamp on three separate feet, inspired by ancient lamps.
        xs = (56, 80, 104, 128, 152, 176, 200)
        for x in xs:
            poly([(x-7,42),(x+7,42),(x+5,52),(x-5,52)])
        line([(128,49),(128,196)], 12)
        for rank, x in enumerate((104,80,56,152,176,200)):
            side = -1 if x < 128 else 1
            depth = abs(x-128)//24
            line(bezier((128,155),(128+side*depth*15,155),
                        (x,132),(x,50)), 10)
        # Three feet remain visibly separate even at a small size.
        line([(128,180),(104,212)], 11)
        line([(128,180),(152,212)], 11)
        line([(128,181),(128,213)], 11)
        for x in (101,128,155):
            rect(x-8,210,x+8,216)
    elif style == 'angular':
        # Geometric seven-branched V with a pointed triangular footing.
        xs = (44,72,100,128,156,184,212)
        for x in xs:
            rect(x-6,53,x+6,63)
        line([(128,58),(128,181)], 14)
        for x in (44,72,100,156,184,212):
            side = -1 if x < 128 else 1
            rank = abs(x-128)//28
            line([(128,157),(x,157-rank*27),(x,58)], 12)
        poly([(128,175),(102,211),(154,211)])
        rect(98,212,158,217)
    else:
        # Wide rounded branches and a stepped, architectural pedestal.
        xs = (38,68,98,128,158,188,218)
        for x in xs:
            poly([(x-9,58),(x+9,58),(x+7,69),(x-7,69)])
        line([(128,65),(128,179)], 15)
        for x in (38,68,98,158,188,218):
            side = -1 if x < 128 else 1
            rank = abs(x-128)//30
            line(bezier((128,151),(128+side*rank*23,151),
                        (x,138),(x,66)), 12)
        d.ellipse(((128-12)*S,150*S,(128+12)*S,168*S), fill=BLUE)
        rect(119,169,137,183)
        poly([(110,182),(146,182),(151,192),(105,192)])
        rect(99,193,157,202)
        rect(90,203,166,213)
    im.resize((256,256), Image.Resampling.LANCZOS).save(OUT / f'ce_kehillah_menorah_{style}.dds')

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for name in ('curved','angular','temple'):
        build(name)
