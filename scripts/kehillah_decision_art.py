"""Convert the approved decision paintings to DDS, in vanilla's format.

Sources: scripts/decision_art_sources/kehillah_decision_<name>.png (1100x440).
Output: gfx/interface/illustrations/decisions/kehillah_decision_<scene>[_europe|_mena].dds,
DXT1 without mipmaps, like vanilla's decision pictures. Which picture was chosen for
which region: docs/implementation/2026-12-23-decision-art-prompts.md, "Built".

Run from the repository root: python scripts/kehillah_decision_art.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

SRC = Path("scripts/decision_art_sources")
OUT = Path("gfx/interface/illustrations/decisions")

# Output name: source name.
PICTURES = {
    "sermon_europe": "sermon",
    "sermon_mena": "sermon_mena_v2",
    "bet_din_europe": "bet_din",
    "bet_din_mena": "bet_din_v2",
    "tzedakah_europe": "tzedakah_europe",
    "tzedakah_mena": "tzedakah",
    "study_hall_europe": "study_hall_europe",
    "study_hall_mena": "study_hall_v2",
    "scribe_europe": "scribe_europe",
    "scribe_mena": "scribe_v2",
    "settlers_europe": "settlers_v2",
    "settlers_mena": "settlers_mena",
    "quarter_europe": "quarter_dusk",
    "quarter_mena": "quarter_mena",
    "jerusalem": "jerusalem",
}

# Pages whose painted writing looked like Latin letters: soften it.
SOFTEN = {
    "scribe_europe": [[(312, 250), (428, 247), (430, 272), (505, 276), (490, 284), (302, 294)]],
    "study_hall_europe": [
        [(368, 201), (420, 199), (452, 222), (494, 257), (426, 268)],
        [(476, 226), (512, 224), (558, 222), (582, 250), (513, 256)],
    ],
}


def picture(name):
    image = Image.open(SRC / f"kehillah_decision_{name}.png").convert("RGB")
    assert image.size == (1100, 440), (name, image.size)
    for polygon in SOFTEN.get(name, []):
        mask = Image.new("L", image.size)
        ImageDraw.Draw(mask).polygon(polygon, fill=255)
        mask = mask.filter(ImageFilter.GaussianBlur(1.5))
        image = Image.composite(image.filter(ImageFilter.GaussianBlur(1.3)), image, mask)
    return image


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for out, source in PICTURES.items():
        picture(source).save(OUT / f"kehillah_decision_{out}.dds", pixel_format="DXT1")
    print(len(PICTURES), "pictures written")


if __name__ == "__main__":
    main()
