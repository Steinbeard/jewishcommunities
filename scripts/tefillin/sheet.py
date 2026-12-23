"""python sheet.py <out.png> <columns> "<key=value ...>" ... : render several views, four at a time, and tile them."""
import os, subprocess, sys; from concurrent.futures import ThreadPoolExecutor; from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); B = 'D:/Documents_D/ck3-3d-tools/blender/blender-5.3.1-windows-x64/blender.exe'; out, n, *jobs = sys.argv[1:]; n = int(n); os.makedirs(H + '/out', exist_ok=True)
def run(a):
    i, j = a; f = f'{H}/out/_{os.path.basename(out)}_{i}.png'
    if os.path.exists(f): os.remove(f)
    p = subprocess.run([B, '-b', '-P', H + '/render_tefillin.py', '--', f, *j.split()], capture_output=True, text=True)
    if not os.path.exists(f): print(j, (p.stdout + p.stderr)[-400:]); return Image.new('RGB', (420, 525))
    return Image.open(f).convert('RGB')
with ThreadPoolExecutor(4) as ex: ims = list(ex.map(run, enumerate(jobs)))
w, h = ims[0].size; s = Image.new('RGB', (n * w, -(-len(ims) // n) * h)); [s.paste(m.resize((w, h)), (i % n * w, i // n * h)) for i, m in enumerate(ims)]; s.save(out)
