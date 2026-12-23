"""blender -b -P look.py -- out.png mesh1 mesh2 ... : clay renders of .mesh files, one colour each (scouting vanilla cloaks)."""
import sys, os, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../pointed_hat')
from pdxio import read, GM
import bpy, numpy as np
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; out, files = a[0], a[1:]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
C = [(.8, .55, .42), (.8, .55, .42), (.25, .3, .5), (.85, .83, .75), (.5, .2, .2)]
for n, f in enumerate(files):
    m = bpy.data.materials.new('m'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*C[n], 1)
    for e in read(f if ':' in f else GM + f).iter('mesh'):
        if not e.get('p') or e.get('tri') is None: continue
        p = (np.array(e.get('p')).reshape(-1, 3) + ((0, 114.8, -5.9) if 'head/' in f else (0, 0, 0)))[:, [0, 2, 1]]; t = np.array(e.get('tri')).reshape(-1, 3)[:, ::-1]
        print(os.path.basename(f), len(p), len(t), p.min(0).round(1), p.max(0).round(1))
        me = bpy.data.meshes.new('m'); me.from_pydata(p.tolist(), [], t.tolist()); me.shade_smooth(); me.materials.append(m); sc.collection.objects.link(bpy.data.objects.new('o', me))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[1].default_value = .5
def light(loc, e):
    l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.size = 60; o = bpy.data.objects.new('l', l); o.location = loc; o.rotation_euler = (Vector((0, 0, 120)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o)
light((-120, -160, 240), 420000); light((150, 90, 220), 250000)
c = bpy.data.cameras.new('c'); c.lens = 60; c.clip_end = 9999; co = bpy.data.objects.new('c', c); sc.collection.objects.link(co); sc.camera = co
sc.render.engine = 'CYCLES'; sc.cycles.samples = 16; sc.cycles.use_denoising = True; sc.render.resolution_x = 420; sc.render.resolution_y = 560
for i, az in enumerate((0, 40, 180)):
    r = math.radians(az); t = Vector((0, 0, 118)); co.location = t + Vector((math.sin(r), -math.cos(r), .12)) * 260; co.rotation_euler = (t - co.location).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = f'{out}_{i}.png'; bpy.ops.render.render(write_still=True)
