"""The empty slot of the Bet Din's book picker: a dashed square with a grey book in it (2026-12-30).

Drawn from the closed book in kehillah_sefer_portraits.dds, so it matches the books that fill the slot.
Run it again only if that picture changes: python scripts/kehillah_din_source_slot_art.py
"""
import struct
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageOps

ICONS = Path(__file__).resolve().parents[1] / "gfx/interface/icons/kehillah_library"
SOURCE, OUT = ICONS / "kehillah_sefer_portraits.dds", ICONS / "kehillah_din_source_empty.dds"
SIZE, FRAME, BOOK, SCALE = 128, 12, 92, 4      # FRAME: the closed brown book, counted from 0
LINE, DASH, GAP = (214, 200, 160, 215), 11, 8  # the dashes


def dashes():
    """Dashes along a square with round corners, drawn large and made small, so that they are smooth."""
    big = Image.new("RGBA", (SIZE * SCALE,) * 2, (0, 0, 0, 0))
    draw, lo, hi, r, w = ImageDraw.Draw(big), 4 * SCALE, (SIZE - 4) * SCALE, 14 * SCALE, 3 * SCALE
    for box, start in (((lo, lo, lo + 2 * r, lo + 2 * r), 180), ((hi - 2 * r, lo, hi, lo + 2 * r), 270),
                       ((hi - 2 * r, hi - 2 * r, hi, hi), 0), ((lo, hi - 2 * r, lo + 2 * r, hi), 90)):
        draw.arc(box, start + 12, start + 78, fill=LINE, width=w)
    length, step = hi - lo - 2 * r, (DASH + GAP) * SCALE
    count = (length - GAP * SCALE) // step
    first = lo + r + (length - (count * step - GAP * SCALE)) // 2
    for i in range(count):
        a = first + i * step
        b = a + DASH * SCALE
        for box in ((a, lo, b, lo + w), (a, hi - w, b, hi), (lo, a, lo + w, b), (hi - w, a, hi, b)):
            draw.rectangle(box, fill=LINE)
    return big.resize((SIZE, SIZE), Image.LANCZOS)


def main():
    book = Image.open(SOURCE).convert("RGBA").crop((FRAME * SIZE, 0, (FRAME + 1) * SIZE, SIZE))
    alpha = book.getchannel("A").point(lambda a: a * 150 // 255)
    grey = ImageEnhance.Brightness(ImageOps.grayscale(book.convert("RGB"))).enhance(1.25).convert("RGBA")
    grey.putalpha(alpha)
    out = dashes()
    out.alpha_composite(grey.resize((BOOK, BOOK), Image.LANCZOS), ((SIZE - BOOK) // 2,) * 2)
    header = bytearray(SOURCE.read_bytes()[:128])  # the same format, one frame, no smaller copies
    struct.pack_into("<IIII", header, 12, SIZE, SIZE, SIZE * 4, 0)
    struct.pack_into("<I", header, 28, 0)
    r, g, b, a = out.split()
    OUT.write_bytes(bytes(header) + Image.merge("RGBA", (b, g, r, a)).tobytes())
    print(OUT)


if __name__ == "__main__":
    main()
