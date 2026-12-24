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
    xs = (44,72,100,128,156,184,212)
    # The seven lamps and their flames share a strong, readable top edge.
    for x in xs:
        poly([(x-8,62),(x+8,62),(x+6,70),(x-6,70)])
        poly([(x,43),(x-4,52),(x-3,57),(x+3,57),(x+4,52)])
    line([(128,70),(128,191)], 9)
    for x in (44,72,100,156,184,212):
        side = -1 if x<128 else 1
        rank = abs(x-128)//28
        if style == 'curved':
            path = bezier((128,161), (128+side*rank*20,161), (x,155-rank*4), (x,70))
        elif style == 'angular':
            path = [(128,162),(x,162-rank*19),(x,70)]
        else:
            path = bezier((128,158), (128+side*rank*23,158), (x,138), (x,70))
        line(path, 8)
    if style == 'temple':
        for y in (112,137,161):
            d.ellipse(((128-8)*S,(y-5)*S,(128+8)*S,(y+5)*S),fill=BLUE)
        poly([(114,188),(142,188),(149,199),(107,199)])
        poly([(105,201),(151,201),(158,211),(98,211)])
    elif style == 'angular':
        poly([(121,185),(135,185),(143,200),(113,200)])
        poly([(106,202),(150,202),(158,211),(98,211)])
    else:
        poly([(122,185),(134,185),(141,197),(115,197)])
        rect(105,199,151,205)
        poly([(105,206),(151,206),(157,212),(99,212)])
    im.resize((256,256), Image.Resampling.LANCZOS).save(OUT / f'ce_kehillah_menorah_{style}.dds')

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for name in ('curved','angular','temple'):
        build(name)
