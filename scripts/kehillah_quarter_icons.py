"""Draw the Kehillah Quarter's building icons (2026-11-20).

Vanilla's domicile building icons are flat dark glyphs, 124x125 RGBA DDS
(gfx/interface/icons/domicile_building/). These are drawn to match, at four
times the size and scaled down, so they stay crisp. Deterministic: rerun to
rebuild every icon; edit a glyph function to redraw one.

    python scripts/kehillah_quarter_icons.py            # write the DDS icons
    python scripts/kehillah_quarter_icons.py --preview  # also a preview sheet
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "gfx" / "interface" / "icons" / "domicile_building"
W, H = 124, 125
S = 4
INK = (24, 22, 20, 255)
CUT = (0, 0, 0, 0)


def P(*pts):
    return [(round(x * S), round(y * S)) for x, y in pts]


def R(x0, y0, x1, y1):
    return (round(x0 * S), round(y0 * S), round(x1 * S), round(y1 * S))


def canvas():
    im = Image.new("RGBA", (W * S, H * S), CUT)
    return im, ImageDraw.Draw(im)


def arch(d, x0, y0, x1, y1, fill):
    """An arched opening or panel: a rectangle with a round top."""
    r = (x1 - x0) / 2
    d.rectangle(R(x0, y0 + r, x1, y1), fill=fill)
    d.pieslice(R(x0, y0, x1, y0 + 2 * r), 180, 360, fill=fill)


def ring(d, cx, cy, r, w, fill=INK):
    d.ellipse(R(cx - r, cy - r, cx + r, cy + r), outline=fill, width=round(w * S))


# --- the glyphs -----------------------------------------------------------------

def synagogue():
    im, d = canvas()
    d.rectangle(R(14, 58, 110, 108), fill=INK)                     # body
    d.polygon(P((8, 60), (62, 30), (116, 60)), fill=INK)            # roof
    d.rectangle(R(8, 106, 116, 114), fill=INK)                     # step
    # the tablets on the gable
    arch(d, 50, 10, 61, 30, INK)
    arch(d, 63, 10, 74, 30, INK)
    for x in (52, 65):
        d.line(R(x, 21, x + 7, 21), fill=CUT, width=S)
        d.line(R(x, 25, x + 7, 25), fill=CUT, width=S)
    arch(d, 52, 66, 72, 106, CUT)                                   # door
    for x in (22, 90):
        arch(d, x, 68, x + 12, 90, CUT)                             # windows
    ring(d, 62, 50, 5, 2.2, CUT)                                    # rose window
    return im


def beit_midrash():
    im, d = canvas()
    # an open book on a lectern
    d.polygon(P((10, 36), (60, 46), (60, 78), (10, 68)), fill=INK)
    d.polygon(P((114, 36), (64, 46), (64, 78), (114, 68)), fill=INK)
    for i in range(4):
        y = 50 + i * 6
        d.line(P((18, y - 4), (54, y + 3)), fill=CUT, width=round(1.6 * S))
        d.line(P((106, y - 4), (70, y + 3)), fill=CUT, width=round(1.6 * S))
    d.polygon(P((24, 82), (100, 82), (90, 90), (34, 90)), fill=INK)  # rest
    d.rectangle(R(57, 90, 67, 112), fill=INK)                      # stem
    d.rectangle(R(38, 110, 86, 116), fill=INK)                     # foot
    # an oil lamp's flame above
    d.ellipse(R(56, 14, 68, 30), fill=INK)
    d.polygon(P((56, 22), (62, 4), (68, 22)), fill=INK)
    return im


def kahal_house():
    im, d = canvas()
    d.polygon(P((8, 44), (62, 14), (116, 44)), fill=INK)            # pediment
    d.rectangle(R(12, 44, 112, 52), fill=INK)                      # entablature
    for x in (18, 40, 74, 96):
        d.rectangle(R(x, 54, x + 10, 100), fill=INK)               # columns
    d.rectangle(R(50, 60, 74, 100), fill=INK)                      # door wall
    arch(d, 55, 66, 69, 100, CUT)
    d.rectangle(R(8, 100, 116, 108), fill=INK)
    d.rectangle(R(4, 108, 120, 114), fill=INK)
    ring(d, 62, 33, 6, 2.4, CUT)                                    # the seal
    return im


def hekdesh():
    im, d = canvas()
    # a charity box (pushke) and a coin
    d.rounded_rectangle(R(24, 52, 100, 112), radius=6 * S, fill=INK)
    d.rectangle(R(18, 46, 106, 56), fill=INK)
    d.rounded_rectangle(R(46, 49, 78, 53), radius=S, fill=CUT)      # slot
    d.ellipse(R(48, 8, 76, 36), fill=INK)                          # coin
    ring(d, 62, 22, 9, 1.6, CUT)
    d.rectangle(R(40, 70, 84, 74), fill=CUT)                        # band
    d.rectangle(R(40, 88, 84, 92), fill=CUT)
    return im


def kosher_market():
    im, d = canvas()
    d.rectangle(R(12, 20, 112, 30), fill=INK)                      # awning top
    for i in range(6):                                              # scallops
        x = 12 + i * 100 / 6
        d.pieslice(R(x, 22, x + 100 / 6, 44), 0, 180, fill=INK)
    d.rectangle(R(16, 30, 22, 112), fill=INK)                      # posts
    d.rectangle(R(102, 30, 108, 112), fill=INK)
    d.rectangle(R(10, 86, 114, 96), fill=INK)                      # counter
    d.rectangle(R(16, 96, 108, 112), fill=INK)
    # a jug and a loaf on the counter
    d.ellipse(R(30, 58, 52, 86), fill=INK)
    d.rectangle(R(37, 50, 45, 62), fill=INK)
    ring(d, 54, 70, 6, 2.5)
    d.ellipse(R(66, 66, 98, 86), fill=INK)
    for x in (74, 82, 90):
        d.line(R(x, 70, x - 3, 80), fill=CUT, width=round(1.5 * S))
    return im


def craft_row():
    im, d = canvas()
    # an anvil and a hammer
    d.polygon(P((14, 70), (98, 70), (110, 62), (110, 76), (88, 82), (32, 82)), fill=INK)
    d.rectangle(R(44, 82, 74, 100), fill=INK)
    d.polygon(P((30, 100), (88, 100), (94, 112), (24, 112)), fill=INK)
    d.polygon(P((70, 18), (84, 10), (104, 44), (90, 52)), fill=INK)  # head
    d.polygon(P((42, 56), (50, 64), (92, 34), (86, 28)), fill=INK)    # haft
    return im


def bankers_row():
    im, d = canvas()
    # a balance and a stack of coins
    d.rectangle(R(59, 14, 65, 98), fill=INK)
    d.rectangle(R(40, 98, 84, 106), fill=INK)
    d.rectangle(R(30, 106, 94, 112), fill=INK)
    d.rectangle(R(16, 22, 108, 27), fill=INK)
    d.ellipse(R(56, 8, 68, 20), fill=INK)
    for cx in (24, 100):
        d.line(R(cx, 27, cx - 12, 56), fill=INK, width=round(1.8 * S))
        d.line(R(cx, 27, cx + 12, 56), fill=INK, width=round(1.8 * S))
        d.chord(R(cx - 18, 46, cx + 18, 66), 0, 180, fill=INK)
    for i in range(3):                                              # coins
        y = 40 - i * 7
        d.ellipse(R(88, y, 112, y + 10), fill=INK)
        d.ellipse(R(91, y + 2, 109, y + 7), fill=CUT)
        d.ellipse(R(91, y + 3, 109, y + 8), fill=INK)
    return im


def funduq():
    im, d = canvas()
    # a lateen-rigged ship
    d.polygon(P((8, 82), (116, 82), (100, 104), (24, 104)), fill=INK)
    d.rectangle(R(58, 18, 63, 84), fill=INK)
    d.polygon(P((30, 76), (98, 10), (66, 78)), fill=INK)
    d.line(P((24, 80), (104, 8)), fill=INK, width=round(2.2 * S))
    for x in (36, 54, 72, 90):
        d.ellipse(R(x, 88, x + 6, 94), fill=CUT)
    d.arc(R(4, 106, 40, 120), 200, 340, fill=INK, width=round(2.5 * S))
    d.arc(R(44, 106, 80, 120), 200, 340, fill=INK, width=round(2.5 * S))
    d.arc(R(84, 106, 120, 120), 200, 340, fill=INK, width=round(2.5 * S))
    return im


def wall_and_gates():
    im, d = canvas()
    for x in (8, 84):                                               # towers
        d.rectangle(R(x, 26, x + 32, 114), fill=INK)
        for k in range(3):
            d.rectangle(R(x + k * 12, 16, x + k * 12 + 8, 26), fill=INK)
        arch(d, x + 11, 40, x + 21, 58, CUT)
    d.rectangle(R(38, 44, 86, 114), fill=INK)                      # gatehouse
    for k in range(4):
        d.rectangle(R(38 + k * 13, 34, 38 + k * 13 + 8, 44), fill=INK)
    arch(d, 46, 64, 78, 114, CUT)                                   # gate
    for x in (52, 59, 66, 73):
        d.rectangle(R(x, 70, x + 2, 114), fill=INK)                # portcullis
    return im


def kosher_butchers():
    im, d = canvas()
    # the shochet's knife (chalaf): a long straight blade, square-ended
    d.polygon(P((10, 58), (92, 58), (92, 70), (10, 70)), fill=INK)
    d.rounded_rectangle(R(90, 54, 118, 74), radius=4 * S, fill=INK)
    d.ellipse(R(100, 60, 106, 66), fill=CUT)
    d.line(P((14, 64), (86, 64)), fill=CUT, width=round(1.2 * S))
    # a whetstone below
    d.rounded_rectangle(R(30, 84, 94, 100), radius=4 * S, fill=INK)
    return im


def kosher_winery():
    im, d = canvas()
    # a cluster of grapes with a leaf
    pts = [(62, 46), (50, 52), (74, 52), (40, 62), (62, 60), (84, 62),
           (50, 72), (74, 72), (62, 82), (56, 92), (68, 92), (62, 102)]
    for cx, cy in pts:
        d.ellipse(R(cx - 9, cy - 9, cx + 9, cy + 9), fill=INK)
    for cx, cy in pts:
        d.arc(R(cx - 6, cy - 6, cx + 2, cy + 2), 200, 270, fill=CUT, width=S)
    d.rectangle(R(60, 18, 64, 40), fill=INK)                       # stem
    d.polygon(P((64, 30), (96, 14), (110, 30), (92, 42), (70, 40)), fill=INK)
    d.line(P((70, 36), (100, 24)), fill=CUT, width=round(1.2 * S))
    return im


def trade_dyers():
    im, d = canvas()
    d.polygon(P((22, 64), (102, 64), (92, 112), (32, 112)), fill=INK)  # vat
    d.rectangle(R(16, 58, 108, 66), fill=INK)
    d.rectangle(R(30, 80, 94, 84), fill=CUT)
    d.rectangle(R(8, 16, 116, 22), fill=INK)                        # pole
    d.polygon(P((30, 22), (58, 22), (54, 50), (34, 46)), fill=INK)   # cloth
    d.polygon(P((66, 22), (94, 22), (92, 44), (70, 48)), fill=INK)
    for x, y in ((40, 52), (78, 52)):                                # drops
        d.ellipse(R(x, y, x + 6, y + 8), fill=INK)
    return im


def trade_silk_weavers():
    im, d = canvas()
    # a spool and a running thread
    d.rectangle(R(30, 22, 74, 30), fill=INK)
    d.rectangle(R(30, 96, 74, 104), fill=INK)
    d.rectangle(R(38, 30, 66, 96), fill=INK)
    for y in range(36, 92, 7):
        d.line(R(38, y, 66, y + 3), fill=CUT, width=round(1.2 * S))
    d.line(P((66, 60), (84, 52), (96, 64), (88, 80), (104, 92), (116, 84)),
           fill=INK, width=round(2.4 * S), joint="curve")
    return im


def trade_goldsmiths():
    im, d = canvas()
    ring(d, 62, 78, 30, 9)                                          # the ring
    d.polygon(P((44, 40), (80, 40), (90, 30), (62, 8), (34, 30)), fill=INK)  # gem
    d.line(P((34, 30), (90, 30)), fill=CUT, width=round(1.4 * S))
    d.line(P((52, 30), (62, 8), (72, 30)), fill=CUT, width=round(1.4 * S))
    return im


def trade_tanners():
    im, d = canvas()
    d.rectangle(R(10, 10, 114, 16), fill=INK)                      # frame
    d.rectangle(R(10, 108, 114, 114), fill=INK)
    d.rectangle(R(10, 10, 16, 114), fill=INK)
    d.rectangle(R(108, 10, 114, 114), fill=INK)
    d.polygon(P((30, 30), (48, 24), (62, 32), (76, 24), (94, 30), (90, 56), (98, 80),
                (84, 98), (62, 92), (40, 98), (26, 80), (34, 56)), fill=INK)  # hide
    for x, y in ((30, 30), (94, 30), (26, 80), (98, 80), (62, 32), (62, 92)):
        tx = 16 if x < 62 else (108 if x > 62 else x)
        ty = y if x != 62 else (16 if y < 62 else 108)
        d.line(P((x, y), (tx, ty)), fill=INK, width=round(1.4 * S))
    return im


def trade_glassmakers():
    im, d = canvas()
    d.ellipse(R(28, 52, 96, 114), fill=INK)                        # flask body
    d.rectangle(R(54, 18, 70, 60), fill=INK)                       # neck
    d.rectangle(R(48, 12, 76, 20), fill=INK)                       # lip
    d.arc(R(38, 62, 70, 100), 120, 200, fill=CUT, width=round(2.5 * S))  # shine
    return im


def trade_clothiers():
    im, d = canvas()
    # folded cloth and shears
    for k in range(3):
        y = 80 + k * 11
        d.rounded_rectangle(R(14, y, 110, y + 9), radius=3 * S, fill=INK)
    ring(d, 36, 30, 11, 4)
    ring(d, 36, 58, 11, 4)
    d.polygon(P((45, 34), (110, 66), (106, 72), (44, 42)), fill=INK)
    d.polygon(P((45, 54), (110, 62), (108, 56), (44, 46)), fill=INK)
    return im


def trade_apothecaries():
    im, d = canvas()
    d.chord(R(16, 40, 108, 108), 0, 180, fill=INK)                  # mortar bowl
    d.rectangle(R(16, 70, 108, 76), fill=INK)
    d.polygon(P((44, 106), (80, 106), (88, 114), (36, 114)), fill=INK)
    d.polygon(P((70, 70), (100, 10), (110, 16), (82, 74)), fill=INK)  # pestle
    d.ellipse(R(96, 4, 114, 20), fill=INK)
    return im


# The annexes of scripts/kehillah_trades_catalog.json (2026-12-29). The window
# tints a dark glyph; the posts' own gold ones showed white beside the others.

def trade_orchard():
    im, d = canvas()
    d.ellipse(R(18, 40, 70, 112), fill=INK)                        # an apple, two lobes
    d.ellipse(R(54, 40, 106, 112), fill=INK)
    d.polygon(P((58, 46), (64, 16), (72, 18), (67, 46)), fill=INK)  # stalk
    d.polygon(P((70, 32), (84, 14), (108, 12), (98, 30), (82, 36)), fill=INK)  # leaf
    d.arc(R(28, 52, 64, 100), 150, 230, fill=CUT, width=round(4 * S))
    return im


def trade_olive_press():
    im, d = canvas()
    d.rectangle(R(10, 92, 114, 112), fill=INK)                     # basin
    d.rectangle(R(4, 84, 120, 91), fill=INK)
    d.ellipse(R(34, 16, 98, 80), fill=INK)                         # millstone on edge
    ring(d, 66, 48, 21, 3, CUT)
    d.ellipse(R(59, 41, 73, 55), fill=CUT)
    d.rectangle(R(6, 44, 70, 52), fill=INK)                        # its bar
    return im


def trade_beekeepers():
    im, d = canvas()
    for x0, y0, x1, y1 in ((44, 10, 80, 28), (31, 31, 93, 49), (21, 52, 103, 70), (15, 73, 109, 91), (15, 94, 109, 112)):
        d.rounded_rectangle(R(x0, y0, x1, y1), radius=8 * S, fill=INK)  # coils of a straw skep
    d.pieslice(R(48, 90, 76, 134), 180, 360, fill=CUT)              # its door
    return im


def trade_fishers():
    im, d = canvas()
    d.chord(R(4, 14, 96, 106), 25, 155, fill=INK)                   # two arcs make the body
    d.chord(R(4, 36, 96, 128), 205, 335, fill=INK)
    d.rectangle(R(24, 58, 80, 84), fill=INK)
    d.polygon(P((78, 70), (118, 40), (108, 71), (118, 102)), fill=INK)  # tail
    d.ellipse(R(20, 62, 28, 70), fill=CUT)
    d.arc(R(14, 48, 44, 94), 290, 70, fill=CUT, width=round(3 * S))  # gill
    return im


def trade_dairy():
    im, d = canvas()
    d.polygon(P((8, 60), (92, 24), (116, 44), (116, 56)), fill=INK)  # a wedge of cheese
    d.rectangle(R(8, 62, 116, 104), fill=INK)
    for x, y, s in ((36, 82, 9), (68, 74, 6), (92, 88, 8)):
        d.ellipse(R(x - s, y - s, x + s, y + s), fill=CUT)
    return im


def trade_spice_sellers():
    im, d = canvas()
    d.polygon(P((24, 58), (62, 16), (100, 58)), fill=INK)           # a heap of spice
    d.rounded_rectangle(R(12, 60, 112, 72), radius=5 * S, fill=INK)  # the sack's rolled mouth
    d.polygon(P((20, 75), (104, 75), (112, 100), (100, 114), (24, 114), (12, 100)), fill=INK)
    for x, y in ((62, 32), (50, 46), (74, 46)):
        d.ellipse(R(x - 3, y - 3, x + 3, y + 3), fill=CUT)
    return im


def trade_curtain_makers():
    im, d = canvas()
    d.rectangle(R(6, 14, 118, 21), fill=INK)                       # the rod
    d.ellipse(R(0, 10, 14, 25), fill=INK)
    d.ellipse(R(110, 10, 124, 25), fill=INK)
    d.polygon(P((14, 25), (60, 25), (54, 58), (30, 78), (34, 112), (14, 112)), fill=INK)  # drawn aside
    d.polygon(P((110, 25), (64, 25), (70, 58), (94, 78), (90, 112), (110, 112)), fill=INK)
    d.line(R(14, 82, 34, 76), fill=CUT, width=4 * S)                # ties
    d.line(R(110, 82, 90, 76), fill=CUT, width=4 * S)
    for x in (30, 44, 80, 94):
        d.line(R(x, 27, x, 52), fill=CUT, width=2 * S)              # folds
    return im


def trade_tailors():
    im, d = canvas()
    d.polygon(P((38, 12), (52, 12), (62, 22), (72, 12), (86, 12), (120, 44), (102, 62), (92, 52),
                (92, 112), (32, 112), (32, 52), (22, 62), (4, 44)), fill=INK)  # a tunic
    d.line(R(62, 24, 62, 58), fill=CUT, width=3 * S)
    for y in (32, 42, 52):
        d.line(R(56, y, 68, y), fill=CUT, width=2 * S)              # its lacing
    d.line(R(34, 78, 90, 78), fill=CUT, width=4 * S)                # belt
    return im


def trade_shoemakers():
    im, d = canvas()
    d.polygon(P((26, 14), (66, 14), (66, 62), (98, 72), (114, 86), (114, 98), (22, 98)), fill=INK)  # a boot
    d.rectangle(R(20, 102, 116, 110), fill=INK)                    # sole
    d.rectangle(R(20, 102, 46, 116), fill=INK)                     # heel
    d.line(R(26, 28, 66, 28), fill=CUT, width=3 * S)                # cuff
    for y in (42, 52):
        d.line(R(52, y, 66, y), fill=CUT, width=3 * S)
    return im


def trade_chandlers():
    im, d = canvas()
    d.rectangle(R(8, 12, 116, 20), fill=INK)                       # candles dipped on a rod
    for x in (24, 49, 75, 100):
        d.line(R(x, 18, x, 40), fill=INK, width=3 * S)
        d.polygon(P((x - 5, 38), (x + 5, 38), (x + 9, 104), (x, 114), (x - 9, 104)), fill=INK)
    return im


def trade_parchment_makers():
    im, d = canvas()
    ring(d, 62, 62, 56, 8)                                         # a skin laced in a hoop
    d.polygon(P((62, 26), (76, 32), (92, 32), (90, 52), (98, 64), (88, 78), (88, 94), (72, 92),
                (62, 100), (52, 92), (36, 94), (36, 78), (26, 64), (34, 52), (32, 32), (48, 32)), fill=INK)
    for a in range(0, 360, 45):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        d.line(R(62 + 30 * c, 62 + 30 * s, 62 + 52 * c, 62 + 52 * s), fill=INK, width=2 * S)
    return im


def trade_bookbinders():
    im, d = canvas()
    d.rounded_rectangle(R(22, 10, 102, 114), radius=6 * S, fill=INK)  # a bound book
    d.line(R(38, 10, 38, 114), fill=CUT, width=3 * S)
    for y in (30, 62, 94):
        d.rectangle(R(16, y - 4, 36, y + 4), fill=INK)              # cords on the spine
    d.polygon(P((70, 40), (86, 62), (70, 84), (54, 62)), fill=CUT)   # stamped cover
    d.polygon(P((70, 50), (79, 62), (70, 74), (61, 62)), fill=INK)
    for y in (32, 82):
        d.rectangle(R(100, y, 112, y + 10), fill=INK)               # clasps
    return im


def trade_soap_makers():
    im, d = canvas()
    for x0, y0 in ((8, 84), (64, 84), (36, 54)):                     # stacked cakes
        d.rounded_rectangle(R(x0, y0, x0 + 52, y0 + 27), radius=5 * S, fill=INK)
        d.rounded_rectangle(R(x0 + 12, y0 + 9, x0 + 40, y0 + 18), radius=3 * S, outline=CUT, width=2 * S)
    ring(d, 50, 32, 12, 4)                                         # bubbles
    ring(d, 78, 24, 16, 4)
    ring(d, 98, 46, 7, 3)
    return im


def trade_metalsmiths():
    im, d = canvas()
    d.polygon(P((4, 46), (38, 46), (38, 40), (116, 40), (116, 52), (88, 68), (78, 88), (90, 100), (90, 112),
                (34, 112), (34, 100), (46, 88), (44, 70), (24, 64)), fill=INK)  # an anvil
    d.polygon(P((48, 30), (96, 12), (99, 19), (51, 37)), fill=INK)   # hammer over it
    d.polygon(P((38, 18), (54, 12), (64, 36), (48, 40)), fill=INK)
    return im


def trade_carpenters():
    im, d = canvas()
    d.polygon(P((6, 62), (14, 50), (112, 20), (120, 46), (22, 96)), fill=INK)  # a saw
    for i in range(9):
        x, y = 24 + i * 10.6, 95 - i * 5.4
        d.polygon(P((x, y - 2), (x + 10.6, y - 7.4), (x + 8, y + 6)), fill=INK)  # teeth
    d.polygon(P((16, 68), (22, 60), (36, 56), (36, 74), (24, 82)), fill=CUT)  # grip
    return im


def trade_stonemasons():
    im, d = canvas()
    for x0, y0, x1, y1 in ((8, 90, 58, 112), (62, 90, 116, 112), (8, 64, 34, 86), (38, 64, 88, 86), (92, 64, 116, 86)):
        d.rectangle(R(x0, y0, x1, y1), fill=INK)                    # courses of dressed stone
    d.polygon(P((50, 60), (22, 34), (54, 22)), fill=INK)             # trowel
    d.line(R(42, 32, 70, 22), fill=INK, width=5 * S)
    d.polygon(P((68, 16), (108, 8), (110, 18), (71, 28)), fill=INK)
    return im


GLYPHS = {
    "synagogue": synagogue, "beit_midrash": beit_midrash, "kahal_house": kahal_house,
    "hekdesh": hekdesh, "kosher_market": kosher_market, "craft_row": craft_row,
    "bankers_row": bankers_row, "funduq": funduq, "wall_and_gates": wall_and_gates,
    "kosher_butchers": kosher_butchers, "kosher_winery": kosher_winery,
    "trade_dyers": trade_dyers, "trade_silk_weavers": trade_silk_weavers,
    "trade_goldsmiths": trade_goldsmiths, "trade_tanners": trade_tanners,
    "trade_glassmakers": trade_glassmakers, "trade_clothiers": trade_clothiers,
    "trade_apothecaries": trade_apothecaries,
    "trade_orchard": trade_orchard, "trade_olive_press": trade_olive_press,
    "trade_beekeepers": trade_beekeepers, "trade_fishers": trade_fishers,
    "trade_dairy": trade_dairy, "trade_spice_sellers": trade_spice_sellers,
    "trade_curtain_makers": trade_curtain_makers, "trade_tailors": trade_tailors,
    "trade_shoemakers": trade_shoemakers, "trade_chandlers": trade_chandlers,
    "trade_parchment_makers": trade_parchment_makers, "trade_bookbinders": trade_bookbinders,
    "trade_soap_makers": trade_soap_makers, "trade_metalsmiths": trade_metalsmiths,
    "trade_carpenters": trade_carpenters, "trade_stonemasons": trade_stonemasons,
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    icons = {}
    for name, fn in GLYPHS.items():
        icon = fn().resize((W, H), Image.LANCZOS)
        icon.save(OUT / f"kehillah_{name}.dds")
        icons[name] = icon
        print("wrote", OUT / f"kehillah_{name}.dds")
    if "--preview" in sys.argv:
        cols = 6
        rows = math.ceil(len(icons) / cols)
        sheet = Image.new("RGBA", (cols * (W + 16), rows * (H + 16)), (200, 190, 170, 255))
        for i, icon in enumerate(icons.values()):
            sheet.alpha_composite(icon, ((i % cols) * (W + 16) + 8, (i // cols) * (H + 16) + 8))
        path = ROOT / "docs" / "implementation" / "assets" / "kehillah-quarter-icons-preview.png"
        sheet.save(path)
        print("wrote", path)


if __name__ == "__main__":
    main()
