#!/bin/bash
# sheet.sh <out.png> <"tag|clothes|anim|frame|shape|views[|colour]"> ... : render jobs four at a time and tile them
B=/d/Documents_D/ck3-3d-tools/blender/blender-5.3.1-windows-x64/blender.exe
H=$(cd "$(dirname "$0")" && pwd -W); out=$1; shift
for j in "$@"; do IFS='|' read -r t c a f s v k <<<"$j"; "$B" -b -P "$H/render_tallis.py" -- "$t" "$c" "$a" "$f" "$s" "$v" "$k" 2>&1 | grep -E 'Error|error|line ' & while [ $(jobs -r | wc -l) -ge 4 ]; do sleep .3; done; done; wait
python - "$H" "$out" "$@" <<'P'
import sys; from PIL import Image
h, out, *js = sys.argv[1:]; cells = [f"{h}/out/r_{j.split('|')[0]}_{v}.png" for j in js for v in j.split('|')[5].split(',')]; n = min(6, len(cells)); w, k = 300, 391
s = Image.new('RGB', (n * w, -(-len(cells) // n) * k)); [s.paste(Image.open(c).convert('RGB').resize((w, k)), (i % n * w, i // n * k)) for i, c in enumerate(cells)]; s.save(f'{h}/out/{out}')
P
