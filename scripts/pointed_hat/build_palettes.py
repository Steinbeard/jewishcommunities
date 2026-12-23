"""Write one colour palette per hat. The game picks a row from a random number fixed for each
character, so the three palettes are the same shades in a different order: one man gets a
different shade in each hat. Columns 0-3 colour the hat, 4-7 the band."""
import os
from PIL import Image
OUT = os.path.dirname(os.path.abspath(__file__)) + '/../../gfx/portraits/accessory_variations/textures/'
SHADES = [(150, 116, 80), (118, 112, 104), (190, 164, 122), (104, 76, 52), (142, 130, 112), (212, 196, 164), (128, 92, 60), (92, 86, 80),
          (170, 142, 104), (84, 62, 46), (160, 148, 130), (136, 104, 74), (200, 180, 144), (112, 84, 58), (132, 126, 118), (178, 150, 112)]
for hat, shift in (('knob', 0), ('plain', 9), ('soft', 3)):
    im = Image.new('RGB', (16, 16))
    for y in range(16):
        c = SHADES[(y + shift) % 16]
        for x in range(16): im.putpixel((x, y), c if x < 4 else tuple(int(k * .75) for k in c))
    f = OUT + 'kehillah_color_palette_pointed_hat_' + hat + '.dds'; im.save(f + '.tmp', 'DDS'); os.replace(f + '.tmp', f)
