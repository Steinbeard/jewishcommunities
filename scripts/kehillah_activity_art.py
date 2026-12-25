"""Export the activity paintings in CK3's header and event scene formats.

Run python scripts/kehillah_activity_art.py with Pillow 12.3 or later.
"""

from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "scripts/activity_art_sources"
OUT = ROOT / "gfx/interface/illustrations"
FORMATS = {
    "activity_header_backgrounds": ((1100, 440), "RGBA", "DXT5"),
    "event_scenes": ((1592, 848), "RGB", "DXT1"),
}


def main():
    for folder, (size, mode, fmt) in FORMATS.items():
        destination = OUT / folder
        destination.mkdir(parents=True, exist_ok=True)
        for path in sorted((SOURCE / folder).glob("activity_kehillah_*.png")):
            with Image.open(path) as source:
                picture = ImageOps.fit(source.convert(mode), size, Image.Resampling.LANCZOS)
                picture.save(destination / path.with_suffix(".dds").name, pixel_format=fmt)


if __name__ == "__main__":
    main()
