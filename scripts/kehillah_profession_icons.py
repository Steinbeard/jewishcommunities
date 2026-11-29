"""Build deterministic DDS/PNG assets from the small repo-native SVG glyph set.

Only our primitive/path subset is supported. No existing bitmap is edited.
"""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "gfx/interface/icons/kehillah_professions"


def path_points(path):
    tokens = re.findall(r"[MLQZ]|-?\d+(?:\.\d+)?", path)
    groups=[]; current=[]; i=0; pos=(0,0)
    while i<len(tokens):
        cmd=tokens[i]; i+=1
        if cmd in ("M","L"):
            pos=(float(tokens[i]),float(tokens[i+1])); i+=2
            if cmd=="M" and current:groups.append(current);current=[]
            current.append(pos)
        elif cmd=="Q":
            control=(float(tokens[i]),float(tokens[i+1]));end=(float(tokens[i+2]),float(tokens[i+3]));i+=4
            start=pos
            for n in range(1,17):
                t=n/16;current.append(((1-t)**2*start[0]+2*(1-t)*t*control[0]+t*t*end[0],(1-t)**2*start[1]+2*(1-t)*t*control[1]+t*t*end[1]))
            pos=end
        elif cmd=="Z":current.append(current[0])
        else:raise ValueError(cmd)
    if current:groups.append(current)
    return groups


def render(source, size=70):
    scale=size*4/64
    im=Image.new("RGBA",(size*4,size*4));d=ImageDraw.Draw(im)
    # Dark outer rim gives a clean silhouette; ivory/gold foreground stays legible.
    for color,width in [((77,53,22,255),5.4),((239,220,161,255),3.4)]:
        stroke=round(width*scale)
        for e in ET.parse(source).getroot().iter():
            tag=e.tag.rsplit("}",1)[-1];a=e.attrib
            if tag in ("svg","g"):continue
            if tag=="path":
                for pts in path_points(a["d"]):
                    xy=[(round(x*scale),round(y*scale))for x,y in pts]
                    d.line(xy,fill=color,width=stroke,joint="curve")
                    for x,y in [xy[0],xy[-1]]:d.ellipse((x-stroke/2,y-stroke/2,x+stroke/2,y+stroke/2),fill=color)
            elif tag=="rect":
                x,y,w,h=(float(a[k]) for k in ("x","y","width","height"))
                d.rectangle((x*scale,y*scale,(x+w)*scale,(y+h)*scale),outline=color,width=stroke)
            elif tag in ("circle","ellipse"):
                x,y=float(a["cx"]),float(a["cy"]);rx=float(a.get("rx",a.get("r")));ry=float(a.get("ry",a.get("r")))
                d.ellipse(((x-rx)*scale,(y-ry)*scale,(x+rx)*scale,(y+ry)*scale),outline=color,width=stroke)
            else:raise ValueError(tag)
    return im.resize((size,size),Image.Resampling.LANCZOS)


def build_icons():
    for source in sorted(FOLDER.glob("*.svg")):
        im=render(source)
        im.save(source.with_suffix(".dds"))
        im.save(source.with_suffix(".png"))

if __name__=="__main__":build_icons()
