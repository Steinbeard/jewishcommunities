"""Hebrew versions of the two documents vanilla puts in a chancellor's hand.

Vanilla's western sheet carries a Shakespeare sonnet and the eastern one an Arabic New Testament
passage. The text here is Jeremiah's letter to the exiles (29:1, 5-7), "seek the peace of the city".
The divine name is written he-geresh. Only the writing on the page is replaced; the models stay vanilla's,
so the files must sit in vanilla's folders. Needs Pillow, numpy, scipy and a Windows Hebrew font.
"""
import io, os, struct
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.ndimage import binary_dilation, gaussian_filter, grey_closing
MOD = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..') + '/'
GAME = 'E:/Program Files (x86)/Steam/steamapps/common/Crusader Kings III/game/'; P = 'gfx/models/artifacts/props/'
FONT = 'C:/Windows/Fonts/david.ttf'
HEAD = 'ואלה דברי הספר'
TEXT = ("אשר שלח ירמיה הנביא מירושלם אל יתר זקני הגולה ואל הכהנים ואל הנביאים ואל כל העם אשר הגלה נבוכדנאצר מירושלם בבלה. "
        "בנו בתים ושבו ונטעו גנות ואכלו את פרין. קחו נשים והולידו בנים ובנות וקחו לבניכם נשים ואת בנותיכם תנו לאנשים ותלדנה בנים ובנות "
        "ורבו שם ואל תמעטו. ודרשו את שלום העיר אשר הגליתי אתכם שמה והתפללו בעדה אל ה׳ כי בשלומה יהיה לכם שלום.").split()

def page(w, h, size, lead, seed):
    """Ink coverage of one page of writing, w x h, drawn at 4x."""
    k = 4; rng = np.random.default_rng(seed); im = Image.new('L', (w * k, h * k)); d = ImageDraw.Draw(im); body = ImageFont.truetype(FONT, int(size * k)); head = ImageFont.truetype(FONT, int(size * 1.75 * k))
    d.text((w * k / 2, size * k * 1.0), HEAD[::-1], font=head, fill=255, anchor='mm'); lines, row = [], []
    for word in TEXT:                                          # Pillow has no right-to-left layout here: wrap first, then reverse
        if d.textlength(' '.join(row + [word]), font=body) > w * k: lines.append(row); row = []
        row.append(word)
    lines.append(row); y = size * 2.9
    for i, r in enumerate(lines):
        x = w * k - rng.uniform(0, 3) * k; gap = d.textlength(' ', font=body)
        if i < len(lines) - 1: gap = min((x - sum(d.textlength(t, font=body) for t in r)) / max(len(r) - 1, 1), gap * 2.6)
        for t in r:                                           # each word sits a little off the line, as a pen would
            d.text((x, (y + rng.uniform(-.5, .5)) * k), t[::-1], font=body, fill=int(rng.uniform(205, 255)), anchor='rs'); x -= d.textlength(t, font=body) + gap
        y += lead
    print('lines', len(lines), 'ends at', round(y), 'of', h); assert y - lead < h, 'text runs off the page'
    a = np.asarray(im.resize((w, h), Image.LANCZOS), float) / 255
    return np.clip(a * (.86 + .1 * gaussian_filter(rng.standard_normal((h, w)), 3) * 6), 0, 1)

def write(a, box, ink, coverage):
    """Lift the old writing out of box (x0, y0, x1, y1), then lay ours over it."""
    x0, y0, x1, y1 = box; r = a[y0:y1, x0:x1, :3]
    grey = r.mean(2); dark = binary_dilation(grey_closing(grey, (21, 21)) - grey > 9, iterations=3)   # pen strokes, not paper
    inner = np.zeros(dark.shape, bool); inner[6:-6, 6:-6] = True; dark &= inner; keep = (~dark).astype(float); clean = r.copy()
    grain = grey - gaussian_filter(grey, 3); spread = min(grain[~dark].std(), 3); noise = gaussian_filter(np.random.default_rng(3).standard_normal(grey.shape), .8); noise *= spread / noise.std()
    for c in range(3): fill = sum(gaussian_filter(r[..., c] * keep, s) * w for s, w in ((9, 1), (40, .02))) / sum(gaussian_filter(keep, s) * w for s, w in ((9, 1), (40, .02))) + noise; clean[..., c] = np.where(dark, fill, r[..., c])
    cy, cx = [(s - c) // 2 for s, c in zip(clean.shape, coverage.shape)]; k = np.zeros(clean.shape[:2]); k[cy:cy + coverage.shape[0], cx:cx + coverage.shape[1]] = coverage
    a[y0:y1, x0:x1, :3] = clean * (1 - k[..., None]) + np.array(ink) * k[..., None]

def dds(path, arr):
    img = Image.fromarray(np.clip(arr, 0, 255).astype('uint8'), 'RGBA'); body = b''; hdr = None; n = img.size[0]
    for i in range(9):
        f = io.BytesIO(); img.resize((n, n), Image.BOX).save(f, 'DDS', pixel_format='DXT5'); f = f.getvalue(); hdr = hdr or bytearray(f[:128]); body += f[128:]; n //= 2
    struct.pack_into('<I', hdr, 8, 0xA1007); struct.pack_into('<I', hdr, 20, (img.size[0] // 4) ** 2 * 16); struct.pack_into('<I', hdr, 28, 9); struct.pack_into('<I', hdr, 108, 0x401008)
    open(path, 'wb').write(bytes(hdr) + body)

def letter(name, folder, model, diffuse, other, paint):
    a = np.asarray(Image.open(GAME + P + folder + diffuse).convert('RGBA'), float).copy(); paint(a)
    os.makedirs(MOD + P + folder, exist_ok=True); dds(MOD + P + folder + name + '_diffuse.dds', a)
    s = open(GAME + P + folder + model + '.asset', encoding='utf-8-sig').read()
    entity = next(l for l in s.splitlines() if l.strip().startswith('name') and '_entity"' in l).split('"')[1]
    s = s.replace(entity, name + '_entity').replace(f'"{model}_mesh"', f'"{name}_mesh"').replace(diffuse, name + '_diffuse.dds'); assert name + '_diffuse.dds' in s
    open(MOD + P + folder + name + '.asset', 'w', encoding='utf-8-sig', newline='\n').write('# Generated by scripts/hebrew_letter/build_letters.py from vanilla\'s ' + model + '.asset\n' + s)
    return Image.fromarray(np.clip(a[..., :3], 0, 255).astype('uint8'))

def west(a):
    for x0, x1, s in ((62, 492, 1), (550, 985, 2)): write(a, (x0, 325, x1, 925), (58, 46, 38), page(376, 560, 28, 40, s))
def east(a):
    r = np.rot90(a, -1).copy()                                # that sheet lies on its side in the texture, top to the left
    H = r.shape[0]; write(r, (H - 968, 296, H - 350, 984), (44, 32, 26), page(520, 610, 32, 46, 5)); a[:] = np.rot90(r)
    write(a, (788, 76, 896, 124), (44, 32, 26), np.zeros((4, 4)))   # the small rolled sheet: left blank
if __name__ == '__main__':
    os.makedirs(os.path.dirname(os.path.abspath(__file__)) + '/out', exist_ok=True); w = Image.new('RGB', (2048, 1024))
    w.paste(letter('kehillah_hebrew_letter', '', 'portrait_prop_western_scroll_01', 'western_scroll_01_diffuse.dds', None, west), (0, 0))
    w.paste(letter('kehillah_hebrew_letter_east', 'fp2/', 'fp2_iberian_muslim_scroll_01_a_portrait', 'fp2_iberian_muslim_scroll_01_a_portrait_diffuse.dds', None, east), (1024, 0))
    w.save(os.path.dirname(os.path.abspath(__file__)) + '/out/letters.png')
