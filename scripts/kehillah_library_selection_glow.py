"""Draw the shelf's selection glow: gfx/interface/icons/kehillah_library/kehillah_lib_selected_glow.dds.

2026-12-12 (library UI review, item 2): the green "mastered halo" on the Torah ark read as a
selection marker that did not follow the selection, and its bright inner edge made it a hard
frame. Mastery is now shown by the ribbons alone; this soft warm glow marks the book that is
open in the panel below the shelf (kehillah_lib_picked_work).

Same geometry as the old halo (kehillah_generate_library_ui_assets.py, mastered_halo), so the
GUI keeps its sizes: a 48 px square, the glow in the outer 10 px, the middle transparent, drawn
Corneredstretched with spriteborder 12 at 10 px out from the art on every side. Unlike the halo
it has no bright stroke at the book's edge: it is brightest there and fades smoothly outward.

Run from the repository root: python scripts/kehillah_library_selection_glow.py
"""

from pathlib import Path
import math

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "gfx/interface/icons/kehillah_library"


def selection_glow(size=48, out=10, color=(255, 220, 150), peak=0.72):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    px = im.load()
    lo, hi = out, size - 1 - out
    for y in range(size):
        for x in range(size):
            dx = max(lo - x, 0, x - hi)
            dy = max(lo - y, 0, y - hi)
            d = math.hypot(dx, dy)
            if d <= 0:
                continue
            a = peak * max(0.0, 1 - d / (out + 0.5)) ** 2.0
            if a > 0:
                px[x, y] = color + (round(255 * a),)
    return im


if __name__ == "__main__":
    selection_glow().save(OUT / "kehillah_lib_selected_glow.dds")
