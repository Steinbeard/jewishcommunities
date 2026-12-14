"""Drag Quarter buildings, then save their slot positions to the mod.

Requires Python with Pillow. The preview approximates, rather than reproduces, CK3.
"""
from pathlib import Path
import re
import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageDraw, ImageTk

ROOT = Path(__file__).resolve().parent.parent
TYPE = ROOT / 'common/domiciles/types/kehillah_domicile_types.txt'
GFX = ROOT / 'gfx/interface/window_domiciles'
W, H = 1206, 556
SLOTS = [('main_slot', 'Synagogue', 'synagogue'),
         ('external_slot_1', 'Beit Midrash / school', 'beit_midrash'),
         ('external_slot_2', 'Kahal House', 'kahal_house'),
         ('external_slot_3', 'Hekdesh', 'hekdesh'),
         ('external_slot_4', 'Gate', 'wall'),
         ('external_slot_5', 'Trade site 1', 'workshops'),
         ('external_slot_6', 'Trade site 2', 'bankers_row'),
         ('external_slot_7', 'Trade site 3', 'market_stalls')]
NUMBER = rb'(-?\d+(?:\.\d+)?)'

def position_match(data, slot):
    # Search only between this slot's opening and its first asset block.
    pattern = (rb'\b' + slot.encode() + rb'\s*=\s*\{(?:(?!\b(?:empty_slot_asset|construction_slot_asset)\s*=)[\s\S])*?\bposition\s*=\s*\{\s*' + NUMBER + rb'%\s+' + NUMBER + rb'%')
    match = re.search(pattern, data)
    if not match:
        raise ValueError(f'Could not find position for {slot}')
    return match

def load_geometry(data):
    result = []
    for slot, _, _ in SLOTS:
        p = position_match(data, slot)
        section = re.search(rb'\b' + slot.encode() + rb'\s*=\s*\{([\s\S]*?)\bempty_slot_asset\s*=', data)
        size = re.search(rb'\bsize\s*=\s*\{\s*' + NUMBER + rb'%\s+' + NUMBER + rb'%', section[1]) if section else None
        if not size:
            raise ValueError(f'Could not find size for {slot}')
        result.append([float(p[1]), float(p[2]), float(size[1]), float(size[2])])
    return result

def update_positions(data, geometry):
    old_geometry = load_geometry(data)
    for (slot, _, _), (x, y, _, _), old in zip(SLOTS, geometry, old_geometry):
        if (x, y) == tuple(old[:2]):
            continue
        match = position_match(data, slot)
        # Replace only numeric values, preserving comments, encoding and line endings.
        for group, value in ((2, y), (1, x)):
            start, end = match.span(group)
            data = data[:start] + (f'{value:.2f}'.rstrip('0').rstrip('.')).encode() + data[end:]
    return data

class Editor:
    def __init__(self, root):
        self.root = root
        root.title('Kehillah Quarter Position Editor')
        self.images = {}
        self.original = TYPE.read_bytes()
        self.geometry = load_geometry(self.original)
        self.region = tk.StringVar(value='western')
        self.level = tk.StringVar(value='1')
        self.selected = tk.IntVar(value=0)
        self.status = tk.StringVar()
        controls = ttk.Frame(root, padding=8)
        controls.pack(fill='x')
        ttk.Label(controls, text='Building:').pack(side='left')
        self.choice = ttk.Combobox(controls, state='readonly', width=25, values=[name for _, name, _ in SLOTS])
        self.choice.current(0)
        self.choice.pack(side='left', padx=5)
        self.choice.bind('<<ComboboxSelected>>', self.select)
        ttk.Label(controls, text='Region:').pack(side='left')
        region = ttk.Combobox(controls, textvariable=self.region, values=['western', 'mena'], state='readonly', width=9)
        region.pack(side='left', padx=5)
        region.bind('<<ComboboxSelected>>', lambda e: self.draw())
        ttk.Label(controls, text='Art tier:').pack(side='left')
        level = ttk.Combobox(controls, textvariable=self.level, values=['1', '2', '3'], state='readonly', width=4)
        level.pack(side='left', padx=5)
        level.bind('<<ComboboxSelected>>', lambda e: self.draw())
        ttk.Button(controls, text='Save positions', command=self.save).pack(side='right')
        ttk.Button(controls, text='Reload file', command=self.reload).pack(side='right', padx=6)
        ttk.Label(root, text='Choose a building, then drag it. Arrow keys nudge one scene pixel; Shift + arrow moves 10. Save applies to both regions.', padding=(8, 0)).pack(anchor='w')
        self.canvas = tk.Canvas(root, width=W, height=H, highlightthickness=0, cursor='fleur')
        self.canvas.pack(padx=8, pady=8)
        self.canvas.bind('<ButtonPress-1>', self.start_drag)
        self.canvas.bind('<B1-Motion>', self.drag)
        root.bind('<KeyPress>', self.key)
        ttk.Label(root, textvariable=self.status, padding=(8, 0, 8, 8)).pack(anchor='w')
        self.drag_start = None
        self.draw()

    def select(self, event=None):
        self.selected.set(self.choice.current())
        self.draw()

    def load_image(self, path):
        if path not in self.images:
            with Image.open(path) as image:
                self.images[path] = image.convert('RGBA')
        return self.images[path]

    def draw(self):
        region = self.region.get()
        background = GFX / f'kehillah_quarter_background_{region}.dds'
        image = self.load_image(background).resize((W, H)).copy()
        for i, (_, _, family) in enumerate(SLOTS):
            x, y, w, h = self.geometry[i]
            rect = (round(x * W / 100), round(y * H / 100), round(w * W / 100), round(h * H / 100))
            stage = 's' + self.level.get()
            # Gate graphics may be custom packed in newer checkouts.
            gate = GFX / f'kehillah_quarter_gate_{region}_{stage}.dds'
            path = gate if family == 'wall' and gate.exists() else GFX / f'kehillah_quarter_v4_{family}_{region}_{stage}.dds'
            sprite = self.load_image(path).resize(rect[2:], Image.Resampling.LANCZOS)
            image.alpha_composite(sprite, rect[:2])
        i = self.selected.get()
        x, y, w, h = self.geometry[i]
        x, y, w, h = round(x*W/100), round(y*H/100), round(w*W/100), round(h*H/100)
        draw = ImageDraw.Draw(image)
        draw.rectangle((x, y, x+w, y+h), outline='yellow', width=2)
        self.photo = ImageTk.PhotoImage(image)
        self.canvas.delete('scene')
        self.canvas.create_image(0, 0, image=self.photo, anchor='nw', tags='scene')
        self.status.set(f'{SLOTS[i][1]} ({SLOTS[i][0]}): {self.geometry[i][0]:.2f}%, {self.geometry[i][1]:.2f}%  |  Preview is approximate; check in CK3.')

    def start_drag(self, event):
        self.drag_start = (event.x, event.y, *self.geometry[self.selected.get()][:2])
        self.canvas.focus_set()

    def drag(self, event):
        if self.drag_start:
            sx, sy, x, y = self.drag_start
            g = self.geometry[self.selected.get()]
            g[0], g[1] = round(x + (event.x-sx)*100/W, 2), round(y + (event.y-sy)*100/H, 2)
            self.draw()

    def key(self, event):
        direction = {'Left': (-1, 0), 'Right': (1, 0), 'Up': (0, -1), 'Down': (0, 1)}.get(event.keysym)
        if direction and self.root.focus_get() == self.canvas:
            factor = 10 if event.state & 1 else 1
            g = self.geometry[self.selected.get()]
            g[0] = round(g[0] + direction[0]*factor*100/W, 2)
            g[1] = round(g[1] + direction[1]*factor*100/H, 2)
            self.draw()

    def save(self):
        if TYPE.read_bytes() != self.original:
            messagebox.showerror('File changed', 'The domicile file changed while the editor was open. Reload it before saving to avoid overwriting those changes.')
            return
        data = update_positions(self.original, self.geometry)
        TYPE.write_bytes(data)
        self.original = data
        messagebox.showinfo('Saved', 'Positions saved. They apply to both regional backgrounds. Restart or reload CK3 as needed to check them in game.')

    def reload(self):
        if not messagebox.askyesno('Reload', 'Discard unsaved position changes and reload the file?'):
            return
        self.original = TYPE.read_bytes()
        self.geometry = load_geometry(self.original)
        self.draw()

if __name__ == '__main__':
    try:
        root = tk.Tk()
        Editor(root)
        root.mainloop()
    except Exception as exc:
        messagebox.showerror('Quarter editor', str(exc))
        raise
