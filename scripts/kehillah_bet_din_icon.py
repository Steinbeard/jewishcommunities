"""Build the Bet Din activity's icons: the three judges' chairs.

They were scales until 2026-12-30, but the activity button sits next to
vanilla's powersharing button, which is also scales. Painted with Codex; the
cut-out painting is scripts/icon_sources/kehillah_bet_din_chairs.png.
80px for lists and the map, 164px for the activity window header.

    python scripts/kehillah_bet_din_icon.py
"""
from pathlib import Path

from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "gfx/interface/icons/activities"
SOURCE = ROOT / "scripts/icon_sources/kehillah_bet_din_chairs.png"
KEY = "activity_kehillah_bet_din_conference"
# file -> size the art is fitted to inside the canvas, as vanilla's icons are
FITTED = {f"{KEY}.dds": 74, f"{KEY}_header.dds": 146}


def bgra(image):
    r, g, b, a = image.split()
    return Image.merge("RGBA", (b, g, r, a)).tobytes()


def resize(image, size):
    # premultiplied, so transparent pixels don't darken the edges
    return image.convert("RGBa").resize(size, Image.Resampling.LANCZOS).convert("RGBA")


def with_shadow(image):
    """The soft drop shadow vanilla's activity icons have."""
    blur = image.width / 50
    alpha = image.getchannel("A").filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * 0.55))
    black = Image.new("L", image.size)
    shadow = Image.new("RGBA", image.size)
    shadow.paste(Image.merge("RGBA", (black, black, black, alpha)), (0, round(blur)))
    return Image.alpha_composite(shadow, image)


def build():
    art = Image.open(SOURCE).convert("RGBA")
    for name, fit in FITTED.items():
        path = OUT / name
        old = path.read_bytes()
        header = old[:128]  # keep the uncompressed ARGB header
        side = int.from_bytes(header[12:16], "little")
        mips = max(1, int.from_bytes(header[28:32], "little"))
        scale = fit / max(art.size)
        fitted = resize(art, (round(art.width * scale), round(art.height * scale)))
        canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
        canvas.paste(fitted, ((side - fitted.width) // 2, (side - fitted.height) // 2))
        canvas = with_shadow(canvas)
        data = header
        for level in range(mips):
            size = max(1, side >> level)
            data += bgra(canvas if level == 0 else resize(canvas, (size, size)))
        if len(data) != len(old):
            raise SystemExit(f"{name}: unexpected DDS layout")
        path.write_bytes(data)
        print("wrote", name)


if __name__ == "__main__":
    build()
