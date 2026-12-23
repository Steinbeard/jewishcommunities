"""Build the Bet Din activity's icons from vanilla's scales-over-a-scroll art.

It shared the quill-and-book icon with the Yeshiva and University visits
(Daniel, 2026-12-22). Same sizes, format and mip chain as the icons it replaces:
80px for lists and the map, 164px for the activity window header.

    python scripts/kehillah_bet_din_icon.py "<CK3 install>/game"
"""
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "gfx/interface/icons/activities"
KEY = "activity_kehillah_bet_din_conference"
SOURCE = "gfx/interface/icons/character_interactions/scroll_scales.dds"
# file -> size the art is fitted to inside the canvas, as vanilla's icons are
FITTED = {f"{KEY}.dds": 74, f"{KEY}_header.dds": 138}


def bgra(image):
    r, g, b, a = image.split()
    return Image.merge("RGBA", (b, g, r, a)).tobytes()


def build(game):
    art = Image.open(Path(game) / SOURCE).convert("RGBA")
    art = art.crop(art.getchannel("A").getbbox())
    for name, fit in FITTED.items():
        path = OUT / name
        header = path.read_bytes()[:128]  # keep the uncompressed ARGB header
        side = int.from_bytes(header[12:16], "little")
        mips = max(1, int.from_bytes(header[28:32], "little"))
        scale = fit / max(art.size)
        fitted = art.resize((round(art.width * scale), round(art.height * scale)), Image.Resampling.LANCZOS)
        canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
        canvas.paste(fitted, ((side - fitted.width) // 2, (side - fitted.height) // 2))
        data = header
        for level in range(mips):
            size = max(1, side >> level)
            data += bgra(canvas if level == 0 else canvas.resize((size, size), Image.Resampling.LANCZOS))
        if len(data) != path.stat().st_size:
            raise SystemExit(f"{name}: unexpected DDS layout")
        path.write_bytes(data)
        print("wrote", name)


if __name__ == "__main__":
    build(sys.argv[1])
