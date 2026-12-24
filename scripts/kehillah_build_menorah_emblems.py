"""Build the 256px RGBA DDS masks for the three Kehillah menorahs.

CK3's colored emblems use the blue channel for the first tint and alpha
for coverage. Supersample coverage independently to keep the tint uniform
at antialiased edges. Requires Pillow.
"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "gfx/coat_of_arms/colored_emblems"
SIZE = 256
SUPERSAMPLE = 4
CENTER = SIZE // 2


def pixels(points):
    return [(round(x * SUPERSAMPLE), round(y * SUPERSAMPLE)) for x, y in points]


def stroke(draw, points, width):
    draw.line(pixels(points), fill=255, width=width * SUPERSAMPLE, joint="curve")


def fill(draw, points):
    draw.polygon(pixels(points), fill=255)


def bezier(start, control1, control2, end):
    samples = []
    for step in range(33):
        t = step / 32
        u = 1 - t
        point = tuple(
            u**3 * a + 3 * u**2 * t * b + 3 * u * t**2 * c + t**3 * d
            for a, b, c, d in zip(start, control1, control2, end)
        )
        samples.append(point)
    return samples


def paired_branch(draw, left, width):
    right = [(2 * CENTER - x, y) for x, y in reversed(left[:-1])]
    stroke(draw, left + right, width)


def cups(draw, spacing, heights, half_width, depth):
    for offset, y in zip(range(-3, 4), heights):
        x = CENTER + offset * spacing
        fill(draw, [(x - half_width, y), (x + half_width, y),
                    (x + 5, y + depth), (x - 5, y + depth)])


def curved(draw):
    """A tapered lamp with deep, nested bowls and a splayed tripod."""
    heights = (49, 44, 39, 34, 39, 44, 49)
    stroke(draw, [(128, 40), (128, 215)], 14)
    for x, top, bend, join in ((50, 54, 120, 172),
                               (76, 49, 104, 149),
                               (102, 44, 90, 126)):
        curve = bezier((x, bend), (x, join - 12), (x + 30, join), (128, join))
        paired_branch(draw, [(x, top), *curve], 12)
    cups(draw, 26, heights, 9, 12)

    stroke(draw, [(128, 181), (98, 213)], 12)
    stroke(draw, [(128, 181), (158, 213)], 12)
    for x in (98, 128, 158):
        fill(draw, [(x - 9, 210), (x + 9, 210), (x + 11, 218), (x - 11, 218)])


def angular(draw):
    """A strong outer V with two lighter pairs of arms inside it."""
    heights = (49, 49, 48, 42, 48, 49, 49)
    stroke(draw, [(128, 47), (128, 199)], 14)
    paired_branch(draw, [(41, 54), (41, 88), (128, 170)], 16)
    paired_branch(draw, [(70, 54), (70, 91), (128, 144)], 11)
    paired_branch(draw, [(99, 53), (99, 94), (128, 120)], 11)
    cups(draw, 29, heights, 9, 12)

    fill(draw, [(128, 174), (155, 207), (155, 216), (101, 216), (101, 207)])
    fill(draw, [(96, 209), (160, 209), (160, 216), (96, 216)])


def angular_tiered(draw):
    """A faceted lamp with three separate sets of diagonal arms."""
    heights = (57, 54, 50, 42, 50, 54, 57)
    stroke(draw, [(128, 47), (128, 199)], 15)
    for x, top, join in ((41, 62, 166), (70, 59, 138), (99, 55, 110)):
        elbow = join - (128 - x) * 0.55
        paired_branch(draw, [(x, top), (x, elbow), (128, join)], 13)
    cups(draw, 29, heights, 9, 12)

    fill(draw, [(128, 175), (154, 207), (154, 216), (102, 216), (102, 207)])
    fill(draw, [(98, 209), (158, 209), (158, 216), (98, 216)])


def temple(draw):
    """A low, square lamp with clipped corners and a broad stone plinth."""
    stroke(draw, [(128, 74), (128, 197)], 18)
    for x, join in ((32, 165), (64, 140), (96, 115)):
        paired_branch(draw, [(x, 76), (x, join - 12), (x + 12, join), (128, join)], 14)
    cups(draw, 32, (68,) * 7, 10, 15)

    fill(draw, [(110, 177), (146, 177), (146, 191), (110, 191)])
    fill(draw, [(96, 189), (160, 189), (160, 202), (96, 202)])
    fill(draw, [(80, 200), (176, 200), (176, 214), (80, 214)])


def build(design):
    mask = Image.new("L", (SIZE * SUPERSAMPLE, SIZE * SUPERSAMPLE))
    design(ImageDraw.Draw(mask))
    alpha = mask.resize((SIZE, SIZE), Image.Resampling.LANCZOS)
    emblem = Image.new("RGBA", (SIZE, SIZE), (0, 0, 128, 0))
    emblem.putalpha(alpha)
    emblem.save(OUT / f"ce_kehillah_menorah_{design.__name__}.dds")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for design in (curved, angular, angular_tiered, temple):
        build(design)
