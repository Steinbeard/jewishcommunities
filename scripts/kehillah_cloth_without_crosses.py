"""The base game's western cloth "ep2_western_era1_pattern_01" has gold crosses in its frames.
Cloaks, gowns, veils and caps draw it at random, for Jews as well (seen 2026-12-27, a boy in
Byzantium). A variation cannot ask who wears it, so the cloth itself gets flowers there, for all.

    python scripts/kehillah_cloth_without_crosses.py [folder of the game]

Writes the three pictures under the base game's own path. Run again if an update changes them.
"""
import io
import struct
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

GAME = Path(sys.argv[1] if len(sys.argv) > 1 else
            r"E:\Program Files (x86)\Steam\steamapps\common\Crusader Kings III\game")
ROOT = Path(__file__).resolve().parents[1]
REL = "gfx/portraits/accessory_variations/textures/patterns/ep2/ep2_western_pattern_01_"
SIZE = 512
FLOWER = 46        # half the side of the flower's patch, after scaling
SCALE = 1.15


def load(kind):
    return np.asarray(Image.open(GAME / (REL + kind + ".dds")).convert("RGBA")).astype(np.uint8)


def shapes(channel):
    """Centre, size and pixels of every shape in a channel; the cloth repeats at its edges."""
    tiled = np.tile(channel > 90, (3, 3))
    labels, count = ndimage.label(ndimage.binary_dilation(tiled, iterations=2))
    out = []
    for i, box in enumerate(ndimage.find_objects(labels), 1):
        cy, cx = [(s.start + s.stop) / 2 for s in box]
        if SIZE <= cy < 2 * SIZE and SIZE <= cx < 2 * SIZE:
            out.append((cy - SIZE, cx - SIZE, int((labels[box] == i).sum())))
    return out


def level(img):
    buf = io.BytesIO()
    img.save(buf, "DDS", pixel_format="DXT5")
    return buf.getvalue()


def save(path, arr):
    """DXT5 with every smaller size, each channel shrunk by itself (an RGBA shrink blackens masks)."""
    planes = [Image.fromarray(arr[..., c]) for c in range(4)]
    size, first, body, n = SIZE, None, b"", 0
    while size >= 1:
        data = level(Image.merge("RGBA", [p.resize((size, size), Image.BOX) for p in planes]))
        first = first or bytearray(data[:128])
        body += data[128:]
        size, n = size // 2, n + 1
    first[8:12] = struct.pack("<I", struct.unpack("<I", first[8:12])[0] | 0x20000)
    first[28:32] = struct.pack("<I", n)
    first[108:112] = struct.pack("<I", struct.unpack("<I", first[108:112])[0] | 0x400008)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(bytes(first) + body)


def main():
    pics = {k: load(k) for k in ("masks", "normal", "properties")}
    masks = pics["masks"]
    crosses = [s for s in shapes(masks[..., 2]) if s[2] > 700]
    petals = [s for s in shapes(masks[..., 1]) if 700 < s[2] < 4000]
    fy, fx, _ = min(petals, key=lambda s: abs(s[0] - 256) + abs(s[1] - 256))
    print(len(crosses), "crosses,", len(petals), "flowers; copied from", round(fx), round(fy))
    marked = ndimage.binary_dilation(np.tile(masks[..., 2] > 40, (3, 3)), iterations=5)
    drawn = marked | ndimage.binary_dilation(np.tile(masks[..., 1] > 40, (3, 3)), iterations=4)
    marked, drawn = (a[SIZE:2 * SIZE, SIZE:2 * SIZE] for a in (marked, drawn))
    rng = np.random.default_rng(1)

    for kind, pic in pics.items():
        out = pic.copy()
        # Plain cloth over the crosses: from the nearest plain place above or below.
        for y, x in zip(*np.nonzero(marked)):
            for _ in range(400):
                sy, sx = (y + rng.integers(-60, 61)) % SIZE, (x + rng.integers(-45, 46)) % SIZE
                if not drawn[sy, sx]:
                    out[y, x] = pic[sy, sx]
                    break
        # The flower, larger, in every frame.
        r = np.arange(-FLOWER, FLOWER + 1)
        gy, gx = np.meshgrid(r / SCALE + fy, r / SCALE + fx, indexing="ij")
        near = np.hypot(*np.meshgrid(r, r, indexing="ij")) / SCALE < 30
        patch = np.stack([ndimage.map_coordinates(pic[..., c].astype(float), [gy, gx], order=1, mode="wrap")
                          for c in range(4)], -1)
        petal = ndimage.map_coordinates(masks[..., 1].astype(float), [gy, gx], order=1, mode="wrap")
        petal = np.clip(ndimage.grey_dilation(petal, 3) / 255, 0, 1) * near
        for cy, cx, _ in crosses:
            iy, ix = np.ix_((r + round(cy)) % SIZE, (r + round(cx)) % SIZE)
            if kind == "masks":     # in the crosses' own thread
                old = out[iy, ix]
                old[..., 2] = np.maximum(old[..., 2], (patch[..., 1] * near)).astype(np.uint8)
                out[iy, ix] = old
            else:
                a = petal[..., None]
                out[iy, ix] = (out[iy, ix] * (1 - a) + patch * a).astype(np.uint8)
        save(ROOT / (REL + kind + ".dds"), out)


if __name__ == "__main__":
    main()
