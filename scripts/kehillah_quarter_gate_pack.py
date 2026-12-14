"""Pack the Quarter gate textures and masks for its wider shared scene slot."""

import argparse
from pathlib import Path

from PIL import Image, ImageDraw


ASSETS = Path(__file__).resolve().parents[1] / "gfx/interface/window_domiciles"
SIZE = 512
# The original slot was 15% of the 1206px painting. The new slot is 27.5%.
ORIGINAL_WIDTH = round(SIZE * 15 / 27.5)
def save_pair(texture: Image.Image, mask: Image.Image, name: str) -> None:
    texture.save(ASSETS / f"{name}.dds", pixel_format="DXT5")
    mask.save(ASSETS / f"{name}_mask.png")


def pack(source_dir: Path, source: str, name: str, x: int = 0, y: int = 0) -> None:
    layers = []
    for extension, resample in ((".dds", Image.Resampling.LANCZOS), ("_mask.png", Image.Resampling.NEAREST)):
        with Image.open(source_dir / f"{source}{extension}") as image:
            layer = image.convert("RGBA").resize((ORIGINAL_WIDTH, SIZE), resample)
        canvas = Image.new("RGBA", (SIZE, SIZE))
        canvas.paste(layer, (x, y))
        layers.append(canvas)
    save_pair(*layers, name)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("game_directory", type=Path, help="CK3's installed game directory")
    args = parser.parse_args()
    vanilla = args.game_directory / "gfx/interface/window_domiciles"
    for stage in range(4):
        for region, season, x, y in (
            ("western", "", 0, 0),
            ("western", "_winter", 0, 0),
            ("mena", "", 0, 0),
        ):
            suffix = f"{region}_s{stage}{season}"
            pack(ASSETS, f"kehillah_quarter_v4_wall_{suffix}", f"kehillah_quarter_gate_{suffix}", x, y)
    pack(vanilla, "estate_grassland_empty_03", "kehillah_quarter_gate_plot")
    pack(vanilla, "estate_building_construction_western", "kehillah_quarter_gate_construction")
    pack(vanilla, "estate_building_barracks_mena", "kehillah_quarter_gate_asian")

    # The native edit-mode plus marks a vacant trade site without a woodland backdrop.
    texture = Image.new("RGBA", (SIZE, SIZE))
    mask = Image.new("RGBA", (SIZE, SIZE))
    ImageDraw.Draw(mask).rectangle((140, 125, 372, 387), fill="white")
    save_pair(texture, mask, "kehillah_quarter_trade_plot")


if __name__ == "__main__":
    main()
