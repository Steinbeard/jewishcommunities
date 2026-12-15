"""Learning window art (2026-12-14), standalone: run it by hand.

kehillah_learning_frontier_mark.dds: 10x6, a small gold triangle pointing up,
drawn under the pip where the rite's deepest stands (the mock-up's ▲; the
game font may lack the glyph, so it is an icon).
"""

from pathlib import Path

from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parents[1] / "gfx/interface/icons/kehillah_library"
GOLD = (227, 185, 85, 255)
S = 8  # supersampling


def frontier_mark():
    w, h = 10, 6
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(w * S / 2, 0.4 * S), (w * S - 1.2 * S, h * S - 0.4 * S), (1.2 * S, h * S - 0.4 * S)], fill=GOLD)
    return im.resize((w, h), Image.Resampling.LANCZOS)


if __name__ == "__main__":
    frontier_mark().save(OUT / "kehillah_learning_frontier_mark.dds")
    print("learning frontier mark written")
