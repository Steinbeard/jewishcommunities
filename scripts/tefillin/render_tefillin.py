"""blender -b -P render_tefillin.py -- <out.png> <key=value ...> : the exported tefillin on a posed vanilla man.
clothes=western/nob_01|none  anim=idle_1|bind|...  frame=0..1  shape=fat|...  cap=linen|brown|dark|none  arm=bare|rolled|sleeved|gloved
hair=<mesh under m_hair, without .mesh>  beard=<mesh under m_beards>  tallis=1  yaw=0  look=head|chest|arm|hand|full  size=420"""
import math, os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, HERE + '/../pointed_hat', HERE + '/../tallis']
import bpy, numpy as np; from mathutils import Vector; from posing import *; HERE = os.path.dirname(os.path.abspath(__file__))
out, *kv = sys.argv[sys.argv.index('--') + 1:]; o = dict(clothes='western/nob_01', anim='idle_1', frame='.3', shape='', cap='linen', arm='', hair='', beard='', tallis='', yaw='30', look='head', size='420', pitch='5'); o.update(x.split('=', 1) for x in kv)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; T = HERE + '/../../gfx/models/portraits/m_headgear/kehillah/tefillin_01/m_headgear_kehillah_tefillin_01'
def mat(name, tex=None, col=(1, 1, 1), nrm=None, rough=.9, alpha=False):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Base Color'].default_value = (*col, 1)
    def img(p, raw=False): i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(p); i.image.colorspace_settings.name = 'Non-Color' if raw else 'sRGB'; return i
    if tex:
        i = img(tex); x = t.nodes.new('ShaderNodeVectorMath'); x.operation = 'MULTIPLY'; t.links.new(i.outputs[0], x.inputs[0]); x.inputs[1].default_value = col; t.links.new(x.outputs[0], b.inputs['Base Color'])
        if alpha: t.links.new(i.outputs[1], b.inputs['Alpha'])
    if nrm: n = t.nodes.new('ShaderNodeNormalMap'); t.links.new(img(nrm, True).outputs[0], n.inputs['Color']); t.links.new(n.outputs[0], b.inputs['Normal'])
    return m
def add(parts, m, normals=None):
    for i, (p, tr, uv) in enumerate(parts):
        me = bpy.data.meshes.new('m'); me.from_pydata(p[:, [0, 2, 1]].tolist(), [], tr[:, ::-1].tolist()); l = me.uv_layers.new(); l.data.foreach_set('uv', np.c_[uv[:, 0], 1 - uv[:, 1]][tr[:, ::-1].ravel()].ravel().astype('f')); me.shade_smooth()
        if normals is not None: me.normals_split_custom_set_from_vertices(normals[i][:, [0, 2, 1]].tolist())
        me.materials.append(m); sc.collection.objects.link(bpy.data.objects.new('o', me))
pose = Pose(o['anim'], float(o['frame'])); sh = o['shape'] or None; H = GM + 'male_head/'; CV = np.array(pose.M[pose.names.index('bn_sp_cervical')])[:3, :3]
add(pose.head(H + 'male_head.mesh'), mat('skin', H + 'male_head_02_diffuse.dds', rough=.55)); add(pose.head(H + 'male_eyes.mesh'), mat('eyes', H + 'male_eyes_diffuse.dds', rough=.2))
bare = o['clothes'] == 'none'; body = GM + 'male_body/male_body.mesh'; bb = {'musc': 'muscular_1', 'infant': 'infant'}.get(sh, f'{sh}_1')
v = o["arm"] or ("bare" if bare else "rolled" if "gdp_western/com" in o["clothes"] else "sleeved")
skin = pose.load(body, sh and GM + f'male_body/blendshapes/male_bs_body_{bb}.mesh')
if not bare: rest = arr(ms(body)[0], 'p', 3); skin = [(p, t[(abs(rest[t][..., 0]) > (39 if v == "rolled" else 47)).all(1)], u) for p, t, u in skin]
add(skin, mat('body', col=(.62, .42, .33), rough=.6))
if not bare: add(pose.clothes(o['clothes'], sh), mat('cloth', col={'western/nob_01': (.20, .10, .09), 'mena/nob_01': (.12, .17, .24)}.get(o['clothes'], (.27, .21, .15))))
leather = lambda c: mat('lea' + c, HERE + f'/out/diffuse_{c}.png', nrm=HERE + '/out/normal_gl.png', rough=.5); cap = o['cap']
f = T + ('' if cap == 'none' else '_cap') + '.mesh'; add(pose.head(f), leather('linen' if cap == 'none' else cap), [arr(e, 'n', 3) @ CV.T for e in ms(f)])
add(pose.load(f'{T}_body_{v}.mesh', sh and f'{T}_body_{v}_bs_{sh}.mesh'), leather('linen'))
if o['tallis']: add(pose.tallis(sh), mat('wool', HERE + '/../tallis/out/diffuse_black.png', nrm=HERE + '/../tallis/out/normal_gl.png', rough=.87))
if o['hair']: add(pose.head(GM + 'm_hair/' + o['hair'] + ('_bs_crown' if cap == 'none' else '_bs_cap') + '.mesh'), mat('hair', col=(.12, .07, .04), rough=.6))
if o['beard']: add(pose.head(GM + 'm_beards/' + o['beard'] + '.mesh'), mat('beard', col=(.14, .08, .05), rough=.6))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.32, .36, .42, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .7
def light(loc, e, size, col):
    l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.size = size; l.color = col; q = bpy.data.objects.new('l', l); q.location = loc; q.rotation_euler = (Vector((0, 0, 130)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(q)
light((-110, -150, 230), 420000, 60, (1, .93, .84)); light((140, -90, 170), 170000, 90, (.85, .9, 1)); light((50, 140, 220), 200000, 50, (1, .95, .9))
at = lambda n, d=(0, 0, 0): Vector((np.array(pose.M[pose.names.index(n)]) @ np.linalg.inv(pose.inv[pose.names.index(n)]))[:3, 3][[0, 2, 1]] + np.array(d))
look, dist = {'box': (at('bn_sp_cervical', (0, -9, 30)), 42), 'palm': (at('bn_l_fi_mid1', (0, 0, 2)), 46), 'biceps': (at('bn_l_elbow', (-5, 0, 6)), 75), 'head': (at('bn_sp_cervical', (0, -3, 23)), 125), 'chest': (at('bn_sp_cervical', (0, 0, -2)), 235), 'full': (Vector((0, 0, 116)), 330), 'arm': (at('bn_l_elbow'), 190), 'hand': (at('bn_l_fi_mid1'), 90)}[o['look']]
c = bpy.data.cameras.new('c'); c.lens = 85 if o['look'] in ('head', 'box') else 60; c.clip_end = 9999; co = bpy.data.objects.new('c', c); sc.collection.objects.link(co); sc.camera = co; r, e = math.radians(float(o['yaw'])), math.radians(float(o['pitch']))
co.location = look + Vector((math.sin(r) * math.cos(e), -math.cos(r) * math.cos(e), math.sin(e))) * dist; co.rotation_euler = (look - co.location).to_track_quat('-Z', 'Y').to_euler()
s = int(o['size']); sc.render.engine = 'CYCLES'; sc.cycles.samples = 16; sc.cycles.use_denoising = True; sc.render.resolution_x = s; sc.render.resolution_y = int(s * 1.25); sc.render.threads_mode = 'FIXED'; sc.render.threads = 4; sc.render.filepath = os.path.abspath(out); bpy.ops.render.render(write_still=True)
