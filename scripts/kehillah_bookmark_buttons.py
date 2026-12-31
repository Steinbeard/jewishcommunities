"""Draws the bookmark's tab and Start button: python scripts/kehillah_bookmark_buttons.py

The base game's tabs are dark leaded glass cut to the tab's outline, and the selected one is lit by the
window itself. Ours were bright, square pieces of the map, so the selected tab was a white block with an
unreadable name (2026-12-31). This draws a gold menorah on blue glass, darkened like the others.
The outline of the tab and the panes of the Start button are read from the installed game.
"""
from __future__ import annotations
import os
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
GAME = Path(os.environ.get("CK3_GAME", "E:/Program Files (x86)/Steam/steamapps/common/Crusader Kings III/game"))
TAB, START = "gfx/interface/icons/bookmark_buttons", "gfx/interface/bookmarks/start_buttons"
KEYS = ("bm_867_kehillah", "bm_1066_kehillah_worms", "bm_1178_kehillah")
S = 4  # drawn this much larger, then shrunk
LEAD = 1.6 * S


def panes(w, h, seed, step=46):
    """Which pane each pixel belongs to, and how far it is from the lead."""
    rng = np.random.default_rng(seed)
    pts = np.array([(x + rng.uniform(-.38, .38) * step, y + rng.uniform(-.38, .38) * step)
                    for y in np.arange(-step, h / S + step, step) for x in np.arange(-step, w / S + step, step)]) * S
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    first, second, who = np.full((h, w), 1e9, np.float32), np.full((h, w), 1e9, np.float32), np.zeros((h, w), int)
    for i, (x, y) in enumerate(pts):
        d = np.hypot(xx - x, yy - y)
        near = d < first
        second = np.where(near, first, np.minimum(second, d))
        first, who = np.where(near, d, first), np.where(near, i, who)
    return who, (second - first) / 2, len(pts), rng


def glass(w, h, base, spread, seed):
    who, edge, n, rng = panes(w, h, seed)
    tint = np.array(base) + rng.uniform(-1, 1, (n, 1)) * np.array(spread) + rng.uniform(-6, 6, (n, 3))
    grain = np.asarray(Image.fromarray((rng.random((h // 14 + 1, w // 14 + 1)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
    im = tint[who] * (.82 + .36 * grain)[..., None]
    lead = np.clip((edge - LEAD * .6) / S, 0, 1)[..., None]
    return im * lead + np.array((12, 13, 16)) * (1 - lead)


def menorah(w, h, cx, foot, size):
    """Seven branches in gold, with the lead around them, and their flames."""
    gold, fire = Image.new("L", (w, h)), Image.new("L", (w, h))
    g, f = ImageDraw.Draw(gold), ImageDraw.Draw(fire)
    t = max(2, round(size * .062))
    top = foot - size
    joint = [top + size * k for k in (.62, .46, .30)]
    cup = top + size * .20
    g.rectangle((cx - t / 2, cup, cx + t / 2, foot), fill=255)
    for r, y in zip((.62, .42, .22), joint):
        r *= size
        g.arc((cx - r, cup - r * .0 - (r - (y - cup)), cx + r, cup + (y - cup) + r * .0), 0, 180, fill=255, width=t)
    g.polygon([(cx - size * .26, foot), (cx + size * .26, foot), (cx + size * .10, foot - size * .11), (cx - size * .10, foot - size * .11)], fill=255)
    for x in (0, .62, -.62, .42, -.42, .22, -.22):
        x = cx + x * size - (t / 2 if x > 0 else -t / 2 if x < 0 else 0)
        g.rectangle((x - t * .95, cup - t * .7, x + t * .95, cup + t * .5), fill=255)
        f.polygon([(x, cup - t * 3.4), (x + t * .8, cup - t * 1.5), (x, cup - t * .7), (x - t * .8, cup - t * 1.5)], fill=255)
    return gold, fire


def lay(im, mask, colour, seed):
    """A leaded shape of coloured glass over the panes."""
    m = np.asarray(mask, np.float32)[..., None] / 255
    wide = np.asarray(mask.filter(ImageFilter.MaxFilter(2 * int(LEAD) + 1)), np.float32)[..., None] / 255
    grain = np.random.default_rng(seed).random((im.shape[0] // 10 + 1, im.shape[1] // 10 + 1))
    grain = np.asarray(Image.fromarray((grain * 255).astype(np.uint8)).resize(mask.size, Image.BICUBIC), np.float32)[..., None] / 255
    im = im * (1 - wide) + np.array((12, 13, 16)) * wide
    return im * (1 - m) + np.array(colour) * (.8 + .4 * grain) * m


def tab(seed):
    shape = Image.open(GAME / TAB / "bm_1178_swords_of_faith.dds").convert("RGBA")
    w, h = shape.width * S, shape.height * S
    im = glass(w, h, (30, 52, 92), (13, 20, 32), seed)
    yy, xx = np.mgrid[0:h, 0:w]
    cx, cy = w * .47, h * .56
    r = np.hypot(xx - cx, yy - cy)
    light = np.clip(1 - r / (h * 1.25), 0, 1)[..., None]  # a paler light behind the lamp
    im = im * (.78 + .75 * light)
    ring = np.abs(r - h * .83)
    im = np.where((ring < h * .055)[..., None], np.array((104, 84, 38)) * (.75 + .25 * light), im)
    im = np.where((np.abs(ring - h * .055) < LEAD * .5)[..., None], np.array((12, 13, 16)), im)
    gold, fire = menorah(w, h, cx, h * .89, h * .74)
    im = lay(lay(im, gold, (158, 126, 52), seed + 1), fire, (206, 150, 70), seed + 2)
    im = im * .74 + im.mean(-1, keepdims=True) * .06  # as dark as its neighbors: the window lights the selected one
    out = Image.fromarray(im.clip(0, 255).astype(np.uint8), "RGB").resize(shape.size, Image.LANCZOS).convert("RGBA")
    out.putalpha(shape.getchannel("A"))
    return out


def start():
    """The game's own Start button in the colours of the tab: blue panes, gold ends."""
    im = Image.open(GAME / START / "bm_1178_swords_of_faith.dds").convert("RGBA")
    a = np.asarray(im, np.float32).copy()
    grey = a[..., :3].mean(-1, keepdims=True)
    yy, xx = np.mgrid[0:im.height, 0:im.width]
    border = (a[..., 0] > a[..., 2] * 1.6) & (a[..., 0] > 90)
    ends = np.minimum(np.hypot(xx - 72, yy - 70), np.hypot(xx - 477, yy - 70)) < 37  # the round pane at each end
    lead = np.clip((grey - 34) / 26, 0, 1)
    glass_ = np.where(ends[..., None], grey * (1.05, .88, .46), grey * (.55, .80, 1.35))
    a[..., :3] = np.where(border[..., None], a[..., :3], glass_ * lead + (14, 15, 18) * (1 - lead))
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")


def main():
    for i, key in enumerate(KEYS):
        for folder, im in ((TAB, tab(1178 + i)), (START, start())):
            path = ROOT / folder / f"{key}.dds"
            im.save(path)
            print("wrote", path.relative_to(ROOT), im.size)


if __name__ == "__main__":
    main()
