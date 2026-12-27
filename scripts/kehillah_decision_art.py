"""Convert the approved decision paintings to DDS, in vanilla's format.

Sources: scripts/decision_art_sources/kehillah_decision_<name>.png (1100x440).
Output: gfx/interface/illustrations/decisions/kehillah_decision_<scene>[_europe|_mena].dds,
DXT1 without mipmaps, like vanilla's decision pictures. Which picture was chosen for
which region: docs/implementation/2026-12-23-decision-art-prompts.md, "Built".

Run from the repository root: python scripts/kehillah_decision_art.py
"""
from pathlib import Path

from PIL import Image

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
    "study_hall_europe": "study_hall_europe_hebrew_v2",
    "study_hall_mena": "study_hall_v2_hebrew_v2",
    "scribe_europe": "scribe_europe_hebrew_v2",
    "scribe_mena": "scribe_v2_hebrew_v2",
    "settlers_europe": "settlers_v2",
    "settlers_mena": "settlers_mena",
    "quarter_europe": "quarter_dusk",
    "quarter_mena": "quarter_mena",
    "jerusalem": "jerusalem",
    "book_search_europe": "book_search_europe",
    "book_search_mena": "book_search_mena",
    "yeshiva_visit_europe": "yeshiva_door_europe",
    "yeshiva_visit_mena": "yeshiva_door_mena",
    "seek_seat_europe": "seek_seat_europe",
    "seek_seat_mena": "seek_seat_mena",
}


def picture(name):
    image = Image.open(SRC / f"kehillah_decision_{name}.png").convert("RGB")
    assert image.size == (1100, 440), (name, image.size)
    return image


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for out, source in PICTURES.items():
        picture(source).save(OUT / f"kehillah_decision_{out}.dds", pixel_format="DXT1")
    print(len(PICTURES), "pictures written")


if __name__ == "__main__":
    main()
