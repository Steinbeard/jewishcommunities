"""Pack the approved manuscript artwork into a CK3 sprite strip.

Run with --check-mapping to audit the catalog without the source images.
The four unmodified source atlases belong in scripts/sefer_portrait_sources/.
The resulting 128px frames are one-indexed (as in the shelf art).
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "scripts/kehillah_library_catalog.json"
SOURCE_DIR = ROOT / "scripts/sefer_portrait_sources"
TEXTURE = ROOT / "gfx/interface/icons/kehillah_library/kehillah_sefer_portraits.dds"
VALUES = ROOT / "common/script_values/kehillah_sefer_portrait_values.txt"
FRAME_SIZE = 128

# Each atlas is specified in reading order. Keep existing frame indices stable.
SHEETS = (
    ("Twelve medieval manuscript codices.png", 4, 3, (
        "bavli_1", "bavli_2", "bavli_3", "bavli_4",
        "yerushalmi_1", "yerushalmi_2", "yerushalmi_3", "yerushalmi_4",
        "commentary_1", "commentary_2", "commentary_3", "commentary_4",
    )),
    ("Medieval Codex Inventory Atlas.png", 4, 3, (
        "code_1", "code_2", "code_3", "code_4",
        "philosophy_1", "philosophy_2", "philosophy_3", "philosophy_4",
        "mysticism_1", "mysticism_2", "mysticism_3", "mysticism_4",
    )),
    ("Nine Medieval Sacred Manuscripts.png", 3, 3, (
        "scripture_1", "scripture_2", "scripture_3",
        "midrash_1", "midrash_2", "midrash_3",
        "torah", "samaritan_torah", "orit",
    )),
    ("Nine medieval Hebrew manuscript icons.png", 3, 3, (
        None, None, "mishnah",
        "bavli_5", None, None,
        None, None, "responsa",
    )),
)

SPRITES = tuple(s for _, _, _, cells in SHEETS for s in cells if s)
FRAMES = {sprite: i for i, sprite in enumerate(SPRITES, 1)}

# Corpus identity overrides literary form. The Talmud orders retain fixed
# colors; five Bavli portraits cover the six orders, with the first shared.
DISTINCT = {
    "work_tanakh_torah": "torah",
    "work_tanakh_neviim": "scripture_1",
    "work_tanakh_ketuvim": "scripture_2",
    "work_samaritan_pentateuch": "samaritan_torah",
    "work_orit": "orit",
    "work_mishnah": "mishnah",
    "work_tosefta": "mishnah",
    "work_bavli_zeraim": "bavli_1",
    "work_bavli_moed": "bavli_2",
    "work_bavli_nashim": "bavli_3",
    "work_bavli_nezikin": "bavli_4",
    "work_bavli_kodashim": "bavli_5",
    "work_bavli_tahorot": "bavli_1",
    "work_yerushalmi_zeraim": "yerushalmi_1",
    "work_yerushalmi_moed": "yerushalmi_2",
    "work_yerushalmi_nashim": "yerushalmi_3",
    "work_yerushalmi_nezikin": "yerushalmi_4",
    "work_mishneh_torah": "code_1",
    "work_zohar": "mysticism_3",
    "work_moreh_nevukhim": "philosophy_1",
    "work_iggeret_rav_sherira": "responsa",
}

FORM_FAMILY = {
    "scripture": "scripture", "oral_torah": "mishnah",
    "midrash": "midrash", "commentary": "commentary",
    "translation": "commentary", "grammar": "commentary",
    "code": "code", "responsa": "responsa", "history": "scripture",
    "poetry": "midrash", "liturgy": "midrash", "polemic": "philosophy",
    "ethics": "philosophy", "theology": "philosophy",
    "apologetic": "philosophy", "science": "philosophy",
    "philosophy_rationalist": "philosophy",
    "philosophy_allegorical": "philosophy", "mysticism": "mysticism",
}

# Authored works store their form in a global flag. The slot's immutable
# name then determines the variant, without referring to mastery or standing.
AUTHORED_FAMILY = {
    "torah": "commentary", "talmud": "commentary", "yerushalmi": "commentary",
    "translation": "commentary", "grammar": "commentary",
    "midrash": "midrash", "poetry": "midrash", "siddur": "midrash",
    "law": "code", "scriptural_law": "code", "minhag": "code",
    "responsa": "responsa", "chronicle": "scripture", "tradition_history": "scripture",
    "ethics": "philosophy", "devotion": "philosophy", "dialogue": "philosophy",
    "disputation": "philosophy", "systematic_dialogue": "philosophy",
    "mystical": "mysticism",
}


def variant(key: str, family: str) -> str:
    names = [s for s in SPRITES if s == family or s.startswith(family + "_")]
    if not names:
        raise ValueError(f"unknown sprite family {family}")
    digest = hashlib.sha256(key.encode()).digest()
    return names[int.from_bytes(digest[:4], "big") % len(names)]


def portrait(key: str, work: dict) -> str:
    if key in DISTINCT:
        return DISTINCT[key]
    if work.get("authored"):
        return variant(key, "commentary")
    family = FORM_FAMILY.get(work.get("form"))
    if not family:
        raise ValueError(f"{key}: manuscript form not mapped: {work.get('form')!r}")
    return variant(key, family)


def load_catalog() -> dict:
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    works = data["works"]
    if set(data["order"]) != set(works) or len(data["order"]) != len(works):
        raise ValueError("catalog order and works differ")
    for key, work in works.items():
        if portrait(key, work) not in FRAMES:
            raise ValueError(f"{key}: portrait has no frame")
    return data


def script_values(data: dict) -> str:
    lines = ["# Generated by scripts/kehillah_generate_sefer_portraits.py"]
    for key in data["order"]:
        work = data["works"][key]
        frame = FRAMES[portrait(key, work)]
        name = f"kehillah_sefer_portrait_{key}"
        if not work.get("authored"):
            lines.append(f"{name} = {frame}")
            continue
        lines.extend((f"{name} = {{", f"\tvalue = {frame}"))
        for form, family in AUTHORED_FAMILY.items():
            index = FRAMES[variant(key, family)]
            if index != frame:
                lines.extend(("\tif = {", f"\t\tlimit = {{ global_var:kehillah_wk_{key}_form ?= flag:{form} }}", f"\t\tvalue = {index}", "\t}"))
        lines.append("}")
    return "\n".join(lines) + "\n"


def write_portrait_values(order, works):
    """Refresh the GUI lookup along with the catalog, without repacking art."""
    VALUES.write_text(script_values({"order": order, "works": works}), encoding="utf-8-sig")


def largest_alpha_component(core):
    """Keep the book, not stray fragments in neighboring atlas cells."""
    from PIL import Image

    width, height = core.size
    remaining = bytearray(core.tobytes())
    largest = []
    for start in range(len(remaining)):
        if not remaining[start]:
            continue
        remaining[start] = 0
        stack = [start]
        found = []
        while stack:
            p = stack.pop()
            found.append(p)
            x, y = p % width, p // width
            neighbors = (p - 1 if x else -1,
                         p + 1 if x < width - 1 else -1,
                         p - width if y else -1,
                         p + width if y < height - 1 else -1)
            for q in neighbors:
                if q >= 0 and remaining[q]:
                    remaining[q] = 0
                    stack.append(q)
        if len(found) > len(largest):
            largest = found
    result = bytearray(width * height)
    for p in largest:
        result[p] = 255
    return Image.frombytes("L", core.size, bytes(result))


def pack(source: Path):
    from PIL import Image, ImageChops, ImageFilter

    strip = Image.new("RGBA", (FRAME_SIZE * len(SPRITES), FRAME_SIZE))
    for filename, cols, rows, cells in SHEETS:
        with Image.open(source / filename) as img:
            if "A" not in img.getbands():
                raise ValueError(f"{filename}: expected transparent RGBA artwork")
            atlas = img.convert("RGBA")
        if len(cells) != cols * rows:
            raise ValueError(f"{filename}: incomplete grid specification")
        for i, sprite in enumerate(cells):
            if sprite is None:
                continue
            x, y = i % cols, i // cols
            tile = atlas.crop((round(x*atlas.width/cols), round(y*atlas.height/rows),
                               round((x+1)*atlas.width/cols), round((y+1)*atlas.height/rows)))
            # Keep the original alpha on the book and its immediate edge,
            # discarding low-alpha specks in the surrounding gutters.
            alpha = tile.getchannel("A")
            core = largest_alpha_component(alpha.point(lambda a: 255 if a >= 180 else 0))
            bbox = core.getbbox()
            if not bbox:
                raise ValueError(f"{filename}: empty sprite {sprite}")
            mask = core.filter(ImageFilter.MaxFilter(5))
            tile.putalpha(ImageChops.multiply(alpha, mask))
            tile = tile.crop(tile.getchannel("A").getbbox())
            tile.thumbnail((FRAME_SIZE - 8, FRAME_SIZE - 8), Image.Resampling.LANCZOS)
            frame = Image.new("RGBA", (FRAME_SIZE, FRAME_SIZE))
            frame.alpha_composite(tile, ((FRAME_SIZE-tile.width)//2, (FRAME_SIZE-tile.height)//2))
            strip.paste(frame, ((FRAMES[sprite]-1)*FRAME_SIZE, 0))
    return strip


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-mapping", action="store_true")
    parser.add_argument("--source-dir", type=Path, default=SOURCE_DIR)
    args = parser.parse_args()
    data = load_catalog()
    print(f"{len(data['works'])} works, {len(SPRITES)} sprite frames")
    print(Counter(portrait(k, w) for k, w in data['works'].items()))
    if args.check_mapping:
        return
    strip = pack(args.source_dir)
    # Only emit game files after all four source sheets have packed successfully.
    strip.save(TEXTURE, format="DDS")
    write_portrait_values(data["order"], data["works"])
    print(f"Wrote {TEXTURE.relative_to(ROOT)} and {VALUES.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
