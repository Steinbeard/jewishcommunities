"""blender -b -P render_hat.py -- knob|plain|soft : render the exported .mesh on the vanilla head."""
import sys, os, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pdxio import read, GM
import bpy, numpy as np
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def mat(name, tex=None, col=(1, 1, 1), nrm=None, rough=.9):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Base Color'].default_value = (*col, 1)
    if tex:
        i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(tex); x = t.nodes.new('ShaderNodeVectorMath'); x.operation = 'MULTIPLY'; x.inputs[1].default_value = col
        t.links.new(i.outputs[0], x.inputs[0]); t.links.new(x.outputs[0], b.inputs['Base Color'])
    if nrm:
        i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(nrm); i.image.colorspace_settings.name = 'Non-Color'; n = t.nodes.new('ShaderNodeNormalMap'); t.links.new(i.outputs[0], n.inputs['Color']); t.links.new(n.outputs[0], b.inputs['Normal'])
    return m
def add(f, m):
    e = next(read(f).iter('mesh')); p = np.array(e.get('p')).reshape(-1, 3)[:, [0, 2, 1]]; tr = np.array(e.get('tri')).reshape(-1, 3)[:, ::-1]; uv = np.array(e.get('u0')).reshape(-1, 2); n = np.array(e.get('n')).reshape(-1, 3)[:, [0, 2, 1]]
    me = bpy.data.meshes.new('m'); me.from_pydata(p.tolist(), [], tr.tolist()); l = me.uv_layers.new(); l.data.foreach_set('uv', np.c_[uv[:, 0], 1 - uv[:, 1]][tr.ravel()].ravel()); me.shade_smooth(); me.normals_split_custom_set_from_vertices(n.tolist())
    me.materials.append(m); o = bpy.data.objects.new('o', me); sc.collection.objects.link(o)
H = GM + 'male_head/'; add(H + 'male_head.mesh', mat('skin', H + 'male_head_02_diffuse.dds', rough=.55)); add(H + 'male_eyes.mesh', mat('eyes', H + 'male_eyes_diffuse.dds', rough=.2))
V = sys.argv[sys.argv.index('--') + 1]; O = HERE + '/out/' + V + '_'; N = 'pointed_hat_' + V
add(HERE + f'/../../gfx/models/portraits/m_headgear/kehillah/{N}/m_headgear_kehillah_{N}.mesh', mat('felt', O + 'diffuse.png', {'knob': (.46, .33, .19), 'plain': (.62, .56, .45), 'soft': (.2, .14, .09)}[V], O + 'normal_gl.png'))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.32, .36, .42, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .55
def light(loc, e, size, col):
    l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.size = size; l.color = col; o = bpy.data.objects.new('l', l); o.location = loc; o.rotation_euler = (Vector((0, 0, 52)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o)
light((-90, -120, 120), 260000, 50, (1, .93, .84)); light((120, -60, 60), 70000, 80, (.8, .88, 1)); light((40, 120, 110), 160000, 40, (1, .95, .9))
c = bpy.data.cameras.new('c'); c.lens = 85; c.clip_end = 5000; co = bpy.data.objects.new('c', c); sc.collection.objects.link(co); sc.camera = co
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 32; sc.cycles.use_denoising = True; sc.render.resolution_x = 620; sc.render.resolution_y = 760
views = {'front': (0, 3), 'three_quarter': (38, 8), 'side': (90, 3), 'back': (205, 14)}; want = ['front', 'three_quarter', 'side']
for v in want:
    a, el = map(math.radians, views[v]); t = Vector((0, -1, 53)); d = 185; co.location = t + Vector((math.sin(a) * math.cos(el), -math.cos(a) * math.cos(el), math.sin(el))) * d
    co.rotation_euler = (t - co.location).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = HERE + f'/renders/{V}_{v}.png'; bpy.ops.render.render(write_still=True)
