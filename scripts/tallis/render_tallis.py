"""blender -b -P render_tallis.py -- <tag> <clothes key> <anim|bind> <frame 0..1> <shape|none> <views e.g. 0,40,180> : render the exported tallis on a dressed, posed vanilla man."""
import sys, os, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../pointed_hat')
import numpy as np, bpy; from mathutils import Vector; from posing import *
tag, cl, an, fr, sh, vs = sys.argv[sys.argv.index('--') + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; O = HERE + '/out/'
def mat(name, tex=None, col=(1, 1, 1), nrm=None, rough=.9, cols=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Base Color'].default_value = (*col, 1)
    def img(p, raw=False):
        i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(p); i.image.colorspace_settings.name = 'Non-Color' if raw else 'sRGB'; return i.outputs[0]
    if tex:
        x = t.nodes.new('ShaderNodeVectorMath'); x.operation = 'MULTIPLY'; t.links.new(img(tex), x.inputs[0]); x.inputs[1].default_value = col; t.links.new(x.outputs[0], b.inputs['Base Color'])
        if cols:
            sep = t.nodes.new('ShaderNodeSeparateColor'); t.links.new(img(O + 'masks.png', True), sep.inputs[0]); prev = None
            for c, o in zip(cols, sep.outputs):
                mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; t.links.new(o, mx.inputs[0]); mx.inputs[7].default_value = (*[(v / 255) ** 2.2 for v in c], 1); mx.inputs[6].default_value = (1, 1, 1, 1)
                if prev: t.links.new(prev, mx.inputs[6])
                prev = mx.outputs[2]
            t.links.new(prev, x.inputs[1])
    if nrm: n = t.nodes.new('ShaderNodeNormalMap'); t.links.new(img(nrm, True), n.inputs['Color']); t.links.new(n.outputs[0], b.inputs['Normal'])
    return m
def add(parts, m):
    for p, tr, uv in parts:
        me = bpy.data.meshes.new('m'); me.from_pydata(p[:, [0, 2, 1]].tolist(), [], tr[:, ::-1].tolist()); l = me.uv_layers.new(); l.data.foreach_set('uv', np.c_[uv[:, 0], 1 - uv[:, 1]][tr[:, ::-1].ravel()].ravel().astype('f')); me.shade_smooth(); me.materials.append(m); sc.collection.objects.link(bpy.data.objects.new('o', me))
pose = Pose(an, float(fr)); sh = None if sh == 'none' else sh
H = GM + 'male_head/'; add(pose.head(H + 'male_head.mesh'), mat('skin', H + 'male_head_02_diffuse.dds', rough=.55)); add(pose.head(H + 'male_eyes.mesh'), mat('eyes', H + 'male_eyes_diffuse.dds', rough=.2))
add(pose.body(GM + 'male_body/male_body.mesh', only_hands=True), mat('hands', col=(.62, .40, .30), rough=.6))
add(pose.clothes(cl, sh), mat('cloth', col={'western/nob_01': (.10, .13, .22), 'mena/nob_01': (.22, .09, .07)}.get(cl, (.17, .12, .08))))
add(pose.tallis(sh), mat('wool', O + 'diffuse.png', nrm=O + 'normal_gl.png', cols=[(236, 229, 212), (24, 24, 30), (226, 217, 196)]))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.32, .36, .42, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .55
def light(loc, e, size, col):
    l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.size = size; l.color = col; o = bpy.data.objects.new('l', l); o.location = loc; o.rotation_euler = (Vector((0, 0, 125)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o)
light((-110, -150, 230), 330000, 60, (1, .93, .84)); light((140, -90, 150), 90000, 90, (.8, .88, 1)); light((50, 140, 220), 200000, 50, (1, .95, .9))
c = bpy.data.cameras.new('c'); c.lens = 60; c.clip_end = 9999; co = bpy.data.objects.new('c', c); sc.collection.objects.link(co); sc.camera = co
sc.render.engine = 'CYCLES'; sc.cycles.samples = 20; sc.cycles.use_denoising = True; sc.render.resolution_x = 460; sc.render.resolution_y = 600; sc.render.threads_mode = 'FIXED'; sc.render.threads = 6
for v in vs.split(','):
    r = math.radians(float(v)); t = Vector((0, 0, 116)); co.location = t + Vector((math.sin(r), -math.cos(r), .1)) * 235; co.rotation_euler = (t - co.location).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = O + f'r_{tag}_{v}.png'; bpy.ops.render.render(write_still=True)
