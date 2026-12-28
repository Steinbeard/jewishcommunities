"""Convert the approved decision paintings to DDS, in vanilla's format.

Sources: scripts/decision_art_sources/kehillah_decision_<name>.png (1100x440).
Output: gfx/interface/illustrations/decisions/kehillah_decision_<scene>[_europe|_mena].dds,
DXT1 without mipmaps, like vanilla's decision pictures. Which picture was chosen for
which region: docs/implementation/2026-12-23-decision-art-prompts.md, "Built".
The later ones, and the ones cut from event scenes:
docs/implementation/2026-12-28-decision-art.md. A source that is only on Daniel's
machine and is missing here is skipped, and its .dds is left as it is.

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
    "on_the_road_europe": "yeshiva_visit_europe_close",
    "on_the_road_mena": "yeshiva_visit_mena_close",
    # Sources not in Git (2026-12-28).
    "book_cart": "book_cart",
    "morning_after": "morning_after",
    "charter": "charter",
    "loaded_quay": "loaded_quay",
    "welcome_europe": "welcome_europe",
    "welcome_mena": "welcome_mena",
}

# Output name: event scene (gfx/interface/illustrations/event_scenes), and the 5:2 box to cut.
# The synagogues are for groups that show the middle of a picture, the court room for one
# that shows the top.
SCENES = Path("gfx/interface/illustrations/event_scenes")
CROPS = {
    "synagogue_europe": ("synagogue_europe", (150, 130, 1450, 650)),
    "synagogue_mena": ("synagogue_mena", (392, 160, 1592, 640)),
    "bet_din_room": ("bet_din_room", (240, 224, 1340, 664)),
}


def picture(name):
    image = Image.open(SRC / f"kehillah_decision_{name}.png").convert("RGB")
    assert image.size == (1100, 440), (name, image.size)
    return image


def crop(scene, box):
    image = Image.open(SCENES / f"kehillah_{scene}.dds").convert("RGB").crop(box)
    assert image.width * 2 == image.height * 5, (scene, image.size)
    return image.resize((1100, 440), Image.Resampling.LANCZOS)


def save(image, out):
    image.save(OUT / f"kehillah_decision_{out}.dds", pixel_format="DXT1")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    written = 0
    for out, source in PICTURES.items():
        if not (SRC / f"kehillah_decision_{source}.png").exists():
            print("no source here, skipped:", source)
            continue
        save(picture(source), out)
        written += 1
    for out, (scene, box) in CROPS.items():
        save(crop(scene, box), out)
        written += 1
    print(written, "pictures written")


if __name__ == "__main__":
    main()
