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
    """A broad lamp with level cups and a stepped pedestal."""
    stroke(draw, [(128, 63), (128, 192)], 16)
    for x, bend, join in ((35, 101, 163), (66, 88, 141), (97, 79, 119)):
        curve = bezier((x, bend), (x, join - 1), (x + 32, join), (128, join))
        paired_branch(draw, [(x, 64), *curve], 13)
    cups(draw, 31, (56,) * 7, 10, 14)

    fill(draw, [(116, 177), (140, 177), (148, 191), (108, 191)])
    fill(draw, [(99, 189), (157, 189), (157, 202), (99, 202)])
    fill(draw, [(87, 200), (169, 200), (169, 214), (87, 214)])


def build(design):
    mask = Image.new("L", (SIZE * SUPERSAMPLE, SIZE * SUPERSAMPLE))
    design(ImageDraw.Draw(mask))
    alpha = mask.resize((SIZE, SIZE), Image.Resampling.LANCZOS)
    emblem = Image.new("RGBA", (SIZE, SIZE), (0, 0, 128, 0))
    emblem.putalpha(alpha)
    emblem.save(OUT / f"ce_kehillah_menorah_{design.__name__}.dds")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for design in (curved, angular, temple):
        build(design)
