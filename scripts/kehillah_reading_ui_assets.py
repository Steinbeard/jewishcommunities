"""Reading-tradition UI strips (docs/spec/2026-12-10-reading-traditions.md, section 7).

kehillah_reading_family_icons.dds: 18 frames of 20x20. Frame = (way - 1) * 3 + state,
  ways 1 plain sense (diamond, blue), 2 derash (triangle, teal), 3 philosophy (hexagon,
  silver), 4 the hidden (star, lilac), 5 law (square, clay), 6 devotion (circle, ochre)
  (six since 2026-12-21; the 2026-12-13 notes below name the old five); state 1 offered (outline),
  2 mastered (filled), 3 foreign (filled, dim grey).
kehillah_reading_ribbons.dds: 18 frames of 6x20, the same frame numbers. Offered frames
  are empty, so a ribbon hangs only for a mastered reading.
The frame values are kehillah_lib_reading_icon_<work>_<n> (kehillah_reading_traditions.py).

2026-12-13 (library redesign, Daniel approved the mock-up "Kehillah library redesign mock-up"):
  - the family hues are muted (no green, red or link-blue, which read as good, bad and
    clickable): analysis slate blue, law clay, preaching ochre, exposition teal, esoteric lilac;
  - kehillah_reading_marks.dds: 24 frames of 16x16, frame = (family - 1) * 4 + state, state
    1 open (outline), 2 mastered (filled, bright rim), 3 learned in another rite (filled, dim),
    4 closed to you (a dim outline under a lock);
  - kehillah_reading_pip.dds (2026-12-13, replacing the 37-frame kehillah_reading_pips.dds): 5
    frames of 14x18, one pip each: 1 reached, 2 reached past your rite's deepest (gold), 3 known
    in your rite (ring), 4 reached only in another rite of your faith (dashed), 5 reached by no
    one of your faith (dotted gold). The GUI picks the frame per pip from depth, the rite's
    deepest and kehillah_lib_reading_faith_<work>_<n>.
  The GUI reads both from kehillah_lib_reading_view_<work>_<n> (kehillah_reading_traditions.py).
"""

import math
from pathlib import Path

from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parents[1] / "gfx/interface/icons/kehillah_library"
# 2026-12-21: six ways, in FAMILY_INDEX order: plain sense, derash, philosophy, the hidden, law, devotion.
COLORS = [(127, 156, 200), (79, 163, 165), (206, 208, 200), (155, 134, 201), (184, 122, 90), (201, 154, 74)]
# The shape drawn for each (shape()): diamond, triangle, hexagon, star, square, circle.
SHAPES = (0, 3, 5, 4, 1, 2)
DIM = (120, 120, 120)
S = 8  # supersampling


def shape(d, family, box, fill, outline, width):
    family = SHAPES[family]
    x0, y0, x1, y1 = box
    cx, cy, r = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2
    if family == 0:
        pts = [(cx, y0), (x1, cy), (cx, y1), (x0, cy)]
    elif family == 1:
        m = r * 0.18
        pts = [(x0 + m, y0 + m), (x1 - m, y0 + m), (x1 - m, y1 - m), (x0 + m, y1 - m)]
    elif family == 2:
        d.ellipse([x0 + r * 0.08, y0 + r * 0.08, x1 - r * 0.08, y1 - r * 0.08], fill=fill, outline=outline, width=width)
        return
    elif family == 3:
        pts = [(cx, y0 + r * 0.05), (x1, y1 - r * 0.15), (x0, y1 - r * 0.15)]
    elif family == 5:
        pts = [(cx + r * math.cos(math.pi / 6 + i * math.pi / 3), cy + r * math.sin(math.pi / 6 + i * math.pi / 3)) for i in range(6)]
    else:
        pts = []
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5
            rr = r if i % 2 == 0 else r * 0.45
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=fill, outline=outline, width=width)


def icons():
    size = 20
    strip = Image.new("RGBA", (size * 3 * len(COLORS), size), (0, 0, 0, 0))
    for family, color in enumerate(COLORS):
        for state in (1, 2, 3):
            im = Image.new("RGBA", (size * S, size * S), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            box = (2 * S, 2 * S, (size - 2) * S, (size - 2) * S)
            dark = tuple(int(c * 0.45) for c in color)
            if state == 1:
                shape(d, family, box, None, color + (255,), int(1.6 * S))
            elif state == 2:
                shape(d, family, box, color + (255,), dark + (255,), S)
            else:
                shape(d, family, box, DIM + (200,), (70, 70, 70, 200), S)
            frame = (family * 3) + state - 1
            strip.paste(im.resize((size, size), Image.Resampling.LANCZOS), (frame * size, 0))
    return strip


def ribbons():
    w, h = 6, 20
    strip = Image.new("RGBA", (w * 3 * len(COLORS), h), (0, 0, 0, 0))
    for family, color in enumerate(COLORS):
        for state in (2, 3):
            c = color if state == 2 else DIM
            im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            W, H = w * S, h * S
            dark = tuple(int(v * 0.5) for v in c)
            d.polygon([(0, 0), (W - 1, 0), (W - 1, H - 1), (W // 2, H - 4 * S), (0, H - 1)], fill=c + (255,), outline=dark + (255,))
            frame = (family * 3) + state - 1
            strip.paste(im.resize((w, h), Image.Resampling.LANCZOS), (frame * w, 0))
    return strip


def lock(d, cx, cy, s, color):
    """A small padlock centred on (cx, cy), s pixels high (supersampled)."""
    w = s * 0.62
    body = [cx - w / 2, cy - s * 0.05, cx + w / 2, cy + s * 0.5]
    d.rounded_rectangle(body, radius=s * 0.08, fill=color)
    r = w * 0.32
    d.arc([cx - r, cy - s * 0.42, cx + r, cy + s * 0.12], 180, 360, fill=color, width=int(s * 0.12))
    d.line([cx - r, cy - s * 0.16, cx - r, cy], fill=color, width=int(s * 0.12))
    d.line([cx + r, cy - s * 0.16, cx + r, cy], fill=color, width=int(s * 0.12))


def marks():
    size = 16
    strip = Image.new("RGBA", (size * 4 * len(COLORS), size), (0, 0, 0, 0))
    for family, color in enumerate(COLORS):
        for state in (1, 2, 3, 4):
            im = Image.new("RGBA", (size * S, size * S), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            box = (1.5 * S, 1.5 * S, (size - 1.5) * S, (size - 1.5) * S)
            if state == 1:
                shape(d, family, box, None, color + (255,), int(1.5 * S))
            elif state == 2:
                bright = tuple(min(255, int(c * 1.25 + 30)) for c in color)
                shape(d, family, box, color + (255,), bright + (255,), int(1.2 * S))
            elif state == 3:
                shape(d, family, box, color + (120,), color + (150,), S)
            else:
                shape(d, family, box, None, DIM + (150,), S)
                lock(d, size * S * 0.5, size * S * 0.52, size * S * 0.62, (190, 184, 170, 235))
            frame = family * 4 + state - 1
            strip.paste(im.resize((size, size), Image.Resampling.LANCZOS), (frame * size, 0))
    return strip


CREAM, GOLD, GOLD_RING, EMPTY = (233, 220, 176), (255, 217, 107), (255, 176, 32), (109, 106, 100)


def pips():
    """2026-12-13 (Daniel: show "what's normal learning and what's frontier"): one pip per
    frame, 14 x 18, so each pip is its own icon with its own hover. Frame 1 reached (cream);
    2 reached past your rite's deepest (gold); 3 known in your rite (a plain ring); 4 reached
    only in another rite of your faith (a dashed blue-grey ring); 5 reached by no one in your
    faith (a faint dotted gold ring). The GUI dims a closed reading's pips. Replaces the
    37-frame track with the rite's mark under it."""
    w, h = 14, 18
    strip = Image.new("RGBA", (w * 5, h), (0, 0, 0, 0))
    for state in range(1, 6):
        im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        cx, cy, r = 7 * S, 9 * S, 4.5 * S
        box = [cx - r, cy - r, cx + r, cy + r]
        if state == 1:
            d.ellipse(box, fill=CREAM + (255,), outline=CREAM + (255,), width=int(1.2 * S))
        elif state == 2:
            d.ellipse(box, fill=GOLD + (255,), outline=GOLD_RING + (255,), width=int(1.2 * S))
        elif state == 3:
            d.ellipse(box, outline=(176, 166, 136, 255), width=int(1.3 * S))
        elif state == 4:
            for a in range(0, 360, 45):
                d.arc(box, a, a + 26, fill=(128, 150, 186, 255), width=int(1.3 * S))
        else:
            for a in range(0, 360, 30):
                x = cx + r * math.cos(math.radians(a))
                y = cy + r * math.sin(math.radians(a))
                q = 0.7 * S
                d.ellipse([x - q, y - q, x + q, y + q], fill=(214, 176, 84, 190))
        strip.paste(im.resize((w, h), Image.Resampling.LANCZOS), ((state - 1) * w, 0))
    return strip


def condition():
    """2026-12-13 (Daniel: "replace the Condition line with an indicator somewhere higher
    up"): a closed book seen from the front, 18 x 18, beside the card's title. Frame 1 sound
    (green), 2 worn (amber, a frayed corner), 3 fragile (red, a loose leaf)."""
    w = h = 18
    strip = Image.new("RGBA", (w * 3, h), (0, 0, 0, 0))
    tones = [(118, 170, 108), (214, 164, 72), (206, 84, 70)]
    for i, col in enumerate(tones):
        im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        c = col + (255,)
        dark = tuple(int(v * 0.55) for v in col) + (255,)
        d.rounded_rectangle([4 * S, 2 * S, 14.5 * S, 16 * S], radius=1.2 * S, fill=c, outline=dark, width=int(1 * S))
        d.rectangle([4 * S, 2 * S, 6 * S, 16 * S], fill=dark)
        d.line([(8 * S, 6 * S), (12.5 * S, 6 * S)], fill=dark, width=int(0.9 * S))
        if i == 1:
            d.polygon([(14.5 * S, 12 * S), (14.5 * S, 16 * S), (10.5 * S, 16 * S)], fill=(0, 0, 0, 0))
            d.line([(10.5 * S, 16 * S), (14.5 * S, 12 * S)], fill=dark, width=int(0.9 * S))
        if i == 2:
            d.polygon([(10 * S, 9 * S), (17 * S, 11 * S), (15 * S, 17.5 * S), (9 * S, 15 * S)], fill=(236, 226, 200, 255), outline=dark)
        strip.paste(im.resize((w, h), Image.Resampling.LANCZOS), (i * w, 0))
    return strip


if __name__ == "__main__":
    icons().save(OUT / "kehillah_reading_family_icons.dds")
    ribbons().save(OUT / "kehillah_reading_ribbons.dds")
    marks().save(OUT / "kehillah_reading_marks.dds")
    pips().save(OUT / "kehillah_reading_pip.dds")
    condition().save(OUT / "kehillah_book_condition.dds")
    print("reading icons, ribbons, marks and pips written")
