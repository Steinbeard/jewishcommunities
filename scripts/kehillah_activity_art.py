"""Convert the activity paintings and icons to DDS, in vanilla's formats.

Sources: scripts/activity_art_sources/kehillah_<kind>_<name>.png, already
cropped to the size the game shows. What each picture shows and how it was
made: docs/implementation/2026-12-25-activity-art.md.

  header, decision  1100x440  DXT1, no mipmaps
  scene             1592x848  DXT1, no mipmaps (characters stand on it)
  icon              328x328   80x80 with mipmaps, and 164x164 with mipmaps
  phase             280x280   140x140 black silhouette, no mipmaps

Run from the repository root: python scripts/kehillah_activity_art.py
"""
import struct
from pathlib import Path

from PIL import Image

SRC = Path("scripts/activity_art_sources")
GFX = Path("gfx/interface")
HEADERS = GFX / "illustrations/activity_header_backgrounds"
SCENES = GFX / "illustrations/event_scenes"
DECISIONS = GFX / "illustrations/decisions"
ICONS = GFX / "icons/activities"
PHASES = GFX / "icons/activity_phases"

HEADER = {
    "synod": "synod", "sanhedrin": "sanhedrin", "kallah": "kallah",
    "mount_of_olives": "olives", "bet_din_conference": "bet_din",
    "learn_torah_journey": "learn_torah",
}
SCENE = {"synod_hall": "synod", "sanhedrin_seats": "sanhedrin",
         "kallah_courtyard": "kallah", "mount_of_olives": "olives",
         "temple_court": "temple_court", "temple_altar": "temple_altar", "temple_hall": "temple_hall",
         "bet_din_room": "bet_din_room", "bet_din_exterior": "bet_din_exterior",
         "bet_din_room_europe": "bet_din_room_europe",
         "synagogue_europe": "synagogue_europe",
         "synagogue_mena": "synagogue_mena"}
DECISION = {"restore_sanhedrin": "restore_sanhedrin", "petition_for_land": "petition_for_land",
            "temple_altar": "temple_altar", "temple_hall": "temple_hall", "gaon_academy": "gaon_academy"}
PHASE = {
    "kallah_gathering": "gathering", "kallah_tractate": "tractate",
    "kallah_questions": "questions", "olives_procession": "procession",
    "olives_proclamation": "proclamation", "olives_titles": "titles",
    "sitting_opening": "opening",
}


def load(kind, name, size, mode):
    image = Image.open(SRC / f"kehillah_{kind}_{name}.png").convert(mode)
    assert image.size == size, (kind, name, image.size)
    return image


def shrink(image, size):
    """Shrink with color weighted by alpha, so clear pixels don't darken the edge."""
    if image.size == (size, size):
        return image
    alpha = image.getchannel("A")
    small = image.convert("RGBa").resize((size, size), Image.Resampling.LANCZOS).convert("RGBA")
    small.putalpha(alpha.resize((size, size), Image.Resampling.LANCZOS))
    return small


def write_bgra(path, image, side, mips):
    levels = side.bit_length() if mips else 1
    flags = 0x100F | (0x20000 if mips else 0)
    caps = 0x1000 | (0x400008 if mips else 0)
    data = b"DDS " + struct.pack("<7I", 124, flags, side, side, side * 4, 0, levels if mips else 0)
    data += bytes(44) + struct.pack("<8I", 32, 0x41, 0, 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000)
    data += struct.pack("<5I", caps, 0, 0, 0, 0)
    assert len(data) == 128
    for level in range(levels):
        small = shrink(image, max(1, side >> level))
        r, g, b, a = small.split()
        data += Image.merge("RGBA", (b, g, r, a)).tobytes()
    path.write_bytes(data)


def main():
    SCENES.mkdir(parents=True, exist_ok=True)
    for out, name in HEADER.items():
        load("header", name, (1100, 440), "RGB").save(
            HEADERS / f"activity_kehillah_{out}.dds", pixel_format="DXT1")
        icon = load("icon", name, (328, 328), "RGBA")
        write_bgra(ICONS / f"activity_kehillah_{out}.dds", icon, 80, True)
        write_bgra(ICONS / f"activity_kehillah_{out}_header.dds", icon, 164, True)
    for out, name in SCENE.items():
        load("scene", name, (1592, 848), "RGB").save(
            SCENES / f"kehillah_{out}.dds", pixel_format="DXT1")
    for out, name in DECISION.items():
        load("decision", name, (1100, 440), "RGB").save(
            DECISIONS / f"kehillah_decision_{out}.dds", pixel_format="DXT1")
    for out, name in PHASE.items():
        write_bgra(PHASES / f"phase_kehillah_{out}.dds", load("phase", name, (280, 280), "RGBA"), 140, False)
    print("written:", 3 * len(HEADER) + len(SCENE) + len(DECISION) + len(PHASE), "files")


if __name__ == "__main__":
    main()
