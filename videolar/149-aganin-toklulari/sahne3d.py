"""149 — Ağanın 100 toklusu. Bu fıkraya özel 3B sahneler (Blender/Cycles, CPU). Zaman: kaynak sesin saniyesi (T).
   python3 sahne3d.py on 1.5 5.2 ...   → /tmp/k149/on_*.png      python3 sahne3d.py kare <i> <n> → /tmp/k149/0000.jpg ..."""
import os, sys, time, wave
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(B, '..', '..', 'araclar', 'uc_boyut')); sys.path.insert(0, B)
from hayvan import *
from zaman import FPS, N, kaynak_t, SES
OUT = '/tmp/k149'; os.makedirs(OUT, exist_ok=True)
w_ = wave.open(SES); A_ = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).astype(float) / 32768
rms = np.array([np.sqrt(np.mean(A_[max(0, int((i / 48 - .025) * 16000)):int((i / 48 + .03) * 16000)] ** 2) + 1e-12) for i in range(int(len(A_) / 16000 * 48))]); rms = gaussian_filter(np.clip(rms / np.percentile(rms, 93) - .12, 0, 1.1), .9)
def M(t): return float(np.interp(t, np.arange(len(rms)) / 48, rms)) ** .8
def K(t, *kf):
    if t <= kf[0][0]: return kf[0][1]
    for (a, x), (b, y) in zip(kf, kf[1:]):
        if t <= b: u = (t - a) / (b - a); u = u * u * (3 - 2 * u); return x + (y - x) * u
    return kf[-1][1]
def yay(t, t0, d=.45): x = (t - t0) / d; return 0. if x <= 0 else float(1 - math.exp(-6 * x) * math.cos(11 * x))
def kirp(t, f=0.): return max([0] + [max(0, 1 - abs(((t + f) % 3.1) - b) / .09) for b in (1.2, 2.65)])
def hop(t, t0, d=.36): u = (t - t0) / d; return math.sin(math.pi * u) if 0 < u < 1 else 0.
def nf(t, f=0.): return 1 + .012 * math.sin(t * 3.1 + f)
AYAK = [(-.17, 0, 0), (.17, 0, 0)]
def yuru(ph, a=.26): return [(-.17, -a * math.sin(ph), max(0, math.cos(ph)) * .14), (.17, a * math.sin(ph), max(0, -math.cos(ph)) * .14)]

sc = scene(720, 1280, int(os.environ.get('PCT', '100')), int(os.environ.get('SMP', '14'))); sc.cycles.use_adaptive_sampling = False; sc.cycles.max_bounces = 2; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 1
if os.environ.get('TH'): sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ['TH'])
cam = camera((0, -8, 1.6), (0, 0, 1.3), 50, 0)
def kam(loc, hedef, lens=50): cam.location = loc; cam.rotation_euler = (Vector(hedef) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens
# gökyüzü: ufuktan tepeye renk geçişi
wn = sc.world.node_tree; tc = wn.nodes.new('ShaderNodeTexCoord'); sx = wn.nodes.new('ShaderNodeSeparateXYZ'); GOK = wn.nodes.new('ShaderNodeValToRGB'); wn.links.new(tc.outputs['Generated'], sx.inputs[0]); wn.links.new(sx.outputs['Z'], GOK.inputs[0]); wn.links.new(GOK.outputs[0], wn.nodes['Background'].inputs[0]); GOK.color_ramp.elements[0].position = .0; GOK.color_ramp.elements[1].position = .42
def gok(alt, ust, k): GOK.color_ramp.elements[0].color = srgb(alt); GOK.color_ramp.elements[1].color = srgb(ust); wn.nodes['Background'].inputs[1].default_value = k
def gunes(yon, g, renk, yum=.06):
    l = bpy.data.lights.new('gunes', 'SUN'); l.energy = g; l.color = srgb(renk)[:3]; l.angle = yum; o = link(bpy.data.objects.new('gunes', l)); o.rotation_euler = Vector(yon).to_track_quat('-Z', 'Y').to_euler(); return o
def sdfo(f, lo, hi, vx, mt, par=None): v, fc = sdf_mesh(f, lo, hi, vx); return mesh_obj('s', v, fc, mt, par)

SET, _once = {}, set(bpy.data.objects)
def topla(ad):
    """O ana kadar yapılan nesneleri bir koleksiyona al (görünmeyen mekân render'a gitmesin)."""
    global _once
    c = bpy.data.collections.new(ad); sc.collection.children.link(c)
    for o in set(bpy.data.objects) - _once:
        for q in list(o.users_collection): q.objects.unlink(o)
        c.objects.link(o)
    _once = set(bpy.data.objects); SET[ad] = c; return c

def tas_mat(name, c1, c2, s_=1.35, har='#a08a6c'):
    m, nt, b = pix._new(name); N_ = nt.nodes; L = nt.links; t = N_.new('ShaderNodeTexCoord'); x = N_.new('ShaderNodeSeparateXYZ'); L.new(t.outputs['Object'], x.inputs[0]); cx = N_.new('ShaderNodeCombineXYZ'); ad = N_.new('ShaderNodeMath'); L.new(x.outputs['X'], ad.inputs[0]); L.new(x.outputs['Y'], ad.inputs[1]); L.new(ad.outputs[0], cx.inputs[0]); L.new(x.outputs['Z'], cx.inputs[1])
    br = N_.new('ShaderNodeTexBrick'); I = br.inputs; I['Scale'].default_value = s_; I['Color1'].default_value = srgb(c1); I['Color2'].default_value = srgb(c2); I['Mortar'].default_value = srgb(har); I['Mortar Size'].default_value = .022; I['Mortar Smooth'].default_value = .4; I['Brick Width'].default_value = .85; I['Row Height'].default_value = .42; L.new(cx.outputs[0], I['Vector'])
    n = N_.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 5; n.inputs['Detail'].default_value = 5; L.new(t.outputs['Object'], n.inputs['Vector']); rp = N_.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = (.62, .58, .54, 1); rp.color_ramp.elements[0].position = .3; rp.color_ramp.elements[1].position = .65; L.new(n.outputs['Fac'], rp.inputs[0])
    mx = N_.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = .7; L.new(br.outputs['Color'], mx.inputs[6]); L.new(rp.outputs[0], mx.inputs[7]); L.new(mx.outputs[2], b.inputs['Base Color'])
    bp = N_.new('ShaderNodeBump'); bp.invert = True; bp.inputs['Strength'].default_value = .7; bp.inputs['Distance'].default_value = .06; L.new(br.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal']); b.inputs['Roughness'].default_value = .9; return m

rn = np.random.default_rng(5)
CIM = mat('cim', '#7fae45', .95, bump=(7, .7, .08, 6)); TOPRAK = mat('toprak', '#d8b27c', .95, bump=(6, .6, .06, 6)); AHSAP = mat('ahsap', '#7a4a28', .7, bump=(9, .5, .04, 5)); TEPE = mat('tepe', '#93b765', .95, bump=(2.2, .5, .2, 5)); TEPE2 = mat('tepe2', '#c9b98a', .95, bump=(1.6, .5, .2, 5)); BUL = mat('bulut', '#ffffff', .95, emit=.35)
OT = [mat('ot1', '#6fa33a', .8, sheen=.3), mat('ot2', '#8fbf4c', .8, sheen=.3)]; CIC = [mat('c1', '#ff5f6d', .6), mat('c2', '#ffd43f', .6), mat('c3', '#ffffff', .6)]; AGC = mat('agac', '#4c8b3c', .9, sheen=.4, bump=(6, .9, .12, 4)); KAYA = mat('kaya', '#c4ab86', .92, bump=(2.4, .9, .16, 7))
def otlar(cx, x0, x1, y0, y1, n, z=0., bos=None):
    for m in OT:
        P = []
        for _ in range(n):
            x, y = rn.uniform(x0, x1), rn.uniform(y0, y1)
            if bos and bos(x, y): continue
            h = rn.uniform(.07, .19); e = rn.normal(size=2) * .05; P.append([V(cx + x, y, z), V(cx + x + e[0] * .4, y + e[1] * .4, z + h * .6), V(cx + x + e[0], y + e[1], z + h)])
        strands('ot', np.array(P), .011, m)
def cicek(cx, x0, x1, y0, y1, n, z=0., bos=None):
    for i in range(n):
        x, y = rn.uniform(x0, x1), rn.uniform(y0, y1)
        if not (bos and bos(x, y)): sphere((cx + x, y, z + .16), (.045, .045, .03), CIC[i % 3], seg=10)
def bulut(x, y, z, s):
    for a, b_, r in ((0, 0, 1), (.9, -.1, .7), (-.9, -.12, .75), (.4, .35, .7), (-.4, .3, .65)): sphere((x + a * s, y, z + b_ * s), (r * s * .8, r * s * .5, r * s * .55), BUL, seg=20)
def agac(x, y, s=1.):
    box((x, y, 1. * s), (.26 * s, .26 * s, 2.2 * s), AHSAP, None, .08)
    for a, b_, z, r in ((0, 0, 2.7, .95), (.55, .1, 2.3, .65), (-.55, 0, 2.35, .7), (.1, 0, 3.4, .65)): sphere((x + a * s, y + b_, z * s), r * s, AGC, seg=24)
def tepeler(cx, y, mt, l):
    for x, r, h in l: sphere((cx + x, y, -.5), (r, 3.5, h), mt, seg=40)

# ---------------------------------------------------------------- YAYLA (x=60)
YX = 60.
box((YX, 8, -.05), (44, 32, .1), CIM, bevel=0); tepeler(YX, 20, TEPE2, ((-9, 9, 6.4), (8, 10, 5.4))); tepeler(YX, 16, TEPE, ((-3, 9, 3.6), (10, 8, 3.4), (-12, 7, 3.2)))
otlar(YX, -4.5, 4.5, -4.2, 6, 2600); cicek(YX, -4, 4, -3.5, 6, 70); agac(YX - 4.6, 8.5, 1.3); agac(YX + 5.2, 10, 1.2)
for x, y, z, s in ((-3.8, 24, 11.5, 1.6), (3.6, 26, 13.5, 1.9)): bulut(YX + x, y, z, s)
for x, y, s in ((-2.7, 2.6, .5), (2.9, 1.5, .38)): sdfo(lambda p: ell(p, (0, 0, 0), (1.1, .8, .7)) + .06 * np.sin(p[..., 0] * 5) * np.sin(p[..., 1] * 6 + p[..., 2] * 4), (-1.3, -1.1, -.9), (1.3, 1.1, .9), .07, KAYA).matrix_world = Matrix.Translation((YX + x, y, .1)) @ Matrix.Scale(s, 4)
topla('yayla')
# ---------------------------------------------------------------- UÇURUM (x=120): sol taraf kaya, sağ boşluk
UX = 120.; UZ = 2.75
def kay(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]; kn = .22 * np.sin(z * 2.1 + 1) + .13 * np.sin(z * 5.3 + y * 2) + .10 * np.sin(y * 3.1 + z * 1.3) + .05 * np.sin(z * 11 + y * 7)
    return np.maximum(np.maximum(x - kn, z - UZ + .03 * np.sin(x * 3) * np.sin(y * 2.4)), np.maximum(-4.4 - x, np.abs(y - 1.2) - 3.6)) * .7
o = sdfo(kay, (-4.6, -2.6, -5.5), (.8, 5., UZ + .3), .075, KAYA); o.location = (UX, 0, 0)
o = sdfo(lambda p: np.maximum(np.maximum(p[..., 0] - (.10 + .22 * np.sin(UZ * 2.1 + 1) + .10 * np.sin(p[..., 1] * 3.1 + UZ * 1.3) + .06 * np.sin(p[..., 1] * 9)), np.abs(p[..., 2] - UZ + .02) - (.11 + .05 * np.sin(p[..., 0] * 8 + p[..., 1] * 7))), np.maximum(-4.4 - p[..., 0], np.abs(p[..., 1] - 1.2) - 3.65)) * .7, (-4.6, -2.7, UZ - .35), (.9, 5., UZ + .3), .05, CIM); o.location = (UX, 0, 0)
otlar(UX, -4., .15, -2.2, 4, 900, UZ + .05); cicek(UX, -4, 0, -2, 3, 22, UZ + .02)
[sphere((UX + x, y, -5.6), (r, 5, h), mt, seg=48) for x, y, r, h, mt in ((-6, 30, 12, 9.4, TEPE2), (9, 32, 13, 10.4, TEPE2), (3, 22, 9, 6.0, TEPE), (12, 20, 8, 6.6, TEPE))]
for x, y, z, s in ((3.2, 16, 7.6, 1.2), (1.2, 24, 2.6, 1.4)): bulut(UX + x, y, z, s)
box((UX, 20, -5.5), (60, 40, .1), TEPE, bevel=0)
topla('ucurum')
# ---------------------------------------------------------------- KÖY (x=0): ağanın taş konağı
box((0, 8, -.05), (44, 32, .1), TOPRAK, bevel=0); T1 = tas_mat('konak', '#e6cfa3', '#d8bb88')
box((0, 3.2, 2.6), (7.6, .5, 5.2), T1, bevel=0); box((0, 3.0, 5.25), (8.0, 1.1, .26), mat('sacak', '#b98f5c', .8), None, .06); box((0, 3.0, 5.05), (7.9, .9, .14), T1, bevel=0)
KAPI = mat('kapi', '#2f7f86', .55, bump=(10, .3, .03, 4)); KOYU = mat('koyu', '#1c5a60', .5); TAS2 = mat('tas2', '#f0dfba', .85, bump=(9, .4, .03, 5))
box((1.62, 2.92, 1.72), (1.30, .10, 2.44), KAPI, None, .02); [box((1.62 + s_ * .32, 2.86, z), (.48, .05, .92), KOYU, None, .03) for s_ in (-1, 1) for z in (1.12, 2.28)]; sphere((1.50, 2.80, 1.7), .055, mat('tok', '#e2b64a', .25, metal=1))
for a in (.86, 2.38): box((a, 2.88, 1.75), (.22, .26, 2.6), TAS2, None, .03)
sdfo(lambda p: np.maximum(np.maximum(np.hypot(p[..., 0], p[..., 2]) - .87, .64 - np.hypot(p[..., 0], p[..., 2])), np.maximum(np.abs(p[..., 1]) - .13, -p[..., 2])), (-.95, -.2, -.05), (.95, .2, .95), .025, TAS2).location = (1.62, 2.88, 3.0)
sdfo(lambda p: np.maximum(np.maximum(np.hypot(p[..., 0], p[..., 2]) - .66, np.abs(p[..., 1]) - .05), -p[..., 2]), (-.72, -.1, -.05), (.72, .1, .72), .025, KOYU).location = (1.62, 2.90, 3.0)
for i, (w2, h2) in enumerate(((2.6, .5), (3.2, .25))): box((1.62, 2.4 - .5 * i, h2 / 2), (w2, 1.0, h2), TAS2, None, .04)
for px in (-1.35,):       # kemerli pencere + sardunya
    box((px, 2.92, 2.75), (1.05, .10, 1.35), mat('cam', '#36566b', .15, coat=.6), bevel=0); box((px, 2.86, 2.75), (.07, .08, 1.35), KAPI, None, .01); box((px, 2.86, 2.75), (1.05, .08, .07), KAPI, None, .01)
    for a in (-.60, .60): box((px + a, 2.86, 2.75), (.16, .22, 1.62), TAS2, None, .03)
    box((px, 2.86, 3.52), (1.36, .24, .18), TAS2, None, .03); box((px, 2.74, 1.98), (1.46, .42, .14), TAS2, None, .03)
    for i in range(3):
        lathe([(0, 0), (.10, 0), (.14, .22), (.12, .22), (0, .2)], mat('saksi', '#c8613a', .8), None, (px - .42 + .42 * i, 2.64, 2.05), 24); [sphere((px - .42 + .42 * i + rn.normal() * .09, 2.62 + rn.normal() * .05, 2.40 + rn.random() * .16), .055 + .03 * rn.random(), (AGC, CIC[0])[j % 2], seg=12) for j in range(12)]
# biber dizisi, testi, çit, asma
bb = mat('biber', '#c9281f', .35, coat=.4)
for i in range(26): sphere((.42 + rn.normal() * .05, 2.82, 3.6 - i * .055), (.035, .035, .085), bb, None, (rn.normal() * .6, rn.normal() * .7, 0), 10)
TESTI = mat('testi', '#c77b46', .75, bump=(12, .3, .02))
for x, y, s in ((-2.35, 2.3, 1.), (-2.9, 1.9, .75)): lathe([(0, 0), (.20 * s, 0), (.36 * s, .32 * s), (.34 * s, .55 * s), (.14 * s, .78 * s), (.13 * s, .92 * s), (.19 * s, 1.0 * s), (.11 * s, 1.0 * s), (.08 * s, .8 * s)], TESTI, None, (x, y, 0), 40)
for x in (-6.2, 6.4): agac(x, 7, 1.7)
tepeler(0, 20, TEPE2, ((-10, 8, 6), (10, 9, 6.5)))
otlar(0, -4, 4, 1.8, 2.9, 260, 0, lambda x, y: x > -.2); bulut(-3.5, 24, 13.5, 1.6)
topla('koy')
# ---------------------------------------------------------------- KASAP (x=180)
PX = 180.
box((PX, 8, -.05), (44, 32, .1), TOPRAK, bevel=0); box((PX, 3.2, 3), (9, .5, 6), tas_mat('ksp', '#eadfc8', '#dccbaa'), bevel=0)
box((PX + .75, 2.35, .55), (3.3, 1.0, 1.1), mat('tezgah', '#f6f3ea', .3, coat=.5), None, .05); box((PX + .75, 2.3, 1.14), (3.5, 1.2, .12), AHSAP, None, .03)
kb, bz = mat('tk', '#d32f2a', .8, sheen=.4), mat('tb', '#fdf8ec', .8, sheen=.4)
for i in range(10): o = box((PX + .75 - 1.98 + .44 * i, 2.1, 3.55), (.44, 1.9, .07), (kb, bz)[i % 2], None, .02, (math.radians(24), 0, 0)); sphere((PX + .75 - 1.98 + .44 * i, 1.24, 3.13), (.22, .05, .17), (kb, bz)[i % 2], seg=18)
box((PX + .75, 2.88, 4.5), (3.0, .12, .72), kb, None, .06); tx = bpy.data.curves.new('t', 'FONT'); tx.body = 'KASAP'; tx.size = .62; tx.align_x = 'CENTER'; tx.align_y = 'CENTER'; tx.extrude = .03; tx.offset = .01; to = link(bpy.data.objects.new('t', tx)); to.location = (PX + .75, 2.78, 4.5); to.rotation_euler = (math.pi / 2, 0, 0); tx.materials.append(mat('yz', '#ffffff', .5))
suc = mat('sucuk', '#9c2a20', .4, coat=.4)
for x in (-.5, .1, 1.5, 2.1):
    for i in range(5): sphere((PX + x, 2.8, 3.0 - .23 * i), (.075, .075, .125), suc, seg=16)
topla('kasap')

# ---------------------------------------------------------------- IŞIK
ISIK = {'gun': [gunes((.55, .75, -.80), 4.6, '#ffefcf'), gunes((-.8, .5, -.5), 1., '#b8d4ff', .5)], 'aksam': [gunes((.7, .55, -.50), 4.2, '#ffd6a0'), gunes((-.8, .5, -.5), .9, '#b4c4ff', .5)], 'firtina': [gunes((.4, .6, -.9), 2.6, '#a8bcf0', .5)], 'cakma': [gunes((-.2, .55, -.8), 7., '#e6eeff', .02)]}
topla('isik')

# ---------------------------------------------------------------- OYUNCULAR
CIZ = mat('cizme', '#2a2522', .4, coat=.3); CAR = mat('carik', '#8a5a34', .7); ALTIN = mat('altin', '#e9bd4a', .22, metal=1)
def giysi(k, off, mt, ac, z0, z1, kol=False):
    h = k.h
    def f(p): x = np.abs(p[..., 0]); z = p[..., 2]; d = np.abs(k.tsdf(p) - off) - .012; d = smax(d, np.where(p[..., 1] < 0, (ac + .10 * ss(h - .45, h - .05, z)) - x, -1.), .01); return smax(smax(d, z - (h - z1), .01), (h - z0) - z, .01)
    return sdfo(f, (-.70, -.66, h - 1.25), (.70, .55, h + .1), .0135, mt, k.body)
def salvar(k, mt):
    for o in k.legs: o.o.hide_render = True
    k.legs = [Tube(mt, k.root, [(0, .06), (.08, .245), (.35, .25), (.62, .225), (.84, .15), (.92, .10), (1, .085)], name='salvar') for _ in (0, 1)]
    k.ag = sphere((0, .02, .66), (.36, .27, .27), mt, k.root, seg=32)
def kusak(k, mt, z=.98, r=.045): h = k.h; return sdfo(lambda p: smax(np.abs(k.tsdf(p) - .02) - .028 - .008 * np.sin(p[..., 2] * 90 + 4 * p[..., 0]), np.abs(p[..., 2] - (h - z)) - .11, .02), (-.75, -.72, h - z - .2), (.75, .6, h - z + .2), .016, mt, k.body)
def pusi(k, mt): h = k.h; return sdfo(lambda p: smin(smax(np.abs(ell(p, (0, .0, h - .03), (.30, .30, .15))) - .035, -(p[..., 2] - h + .17), .03), ell(p, (0, -.24, h - .20), (.21, .09, .19)), .06) + .010 * np.sin(p[..., 0] * 34 + p[..., 2] * 27), (-.5, -.5, h - .5), (.5, .45, h + .2), .015, mt, k.body)
aga = Kisi(dict(skin='#dd9b72', hair='#8f8a86', style='kisa', mustache=True, belly=1.85, w=1.12, nose=1.36, H=2.02, browt=.036, stubble=.2, iris='#4a2f1a', top=fabric('ag', '#fbf6ea', 'stripe', '#d9c9a4', 9, uv=True), bot=fabric('as', '#3b3433', uv=True), shoe=CIZ)); salvar(aga, fabric('as2', '#3b3433', sheen=.4))
giysi(aga, .026, fabric('ay', '#5a1f28', 'stripe', '#74303a', 14, sheen=.7, weave=.5), .12, 1.06, .09); kusak(aga, fabric('ak', '#c9a13a', 'stripe', '#8a2a2a', 9), 1.06)
lathe([(0, .60), (.20, .61), (.345, .55), (.385, .33), (.40, .30), (.66, .27), (.70, .295), (.66, .24), (.40, .255), (0, .28)], fabric('fotr', '#3a2c26', sheen=.8), aga.head.root, n=72); lathe([(.392, .315), (.402, .32), (.396, .40), (.386, .40)], mat('serit', '#c9a13a', .6), aga.head.root, n=72)
zn = Tube(ALTIN, aga.body, [(0, .013), (1, .013)], n=10, K=30, fold=0); h = aga.h; zn.set(aga.surf(-.22, h - .62, .05), aga.surf(0, h - .84, .07), aga.surf(.22, h - .66, .05)); sphere(aga.surf(.23, h - .67, .05), (.055, .025, .055), ALTIN, aga.body)
cob = Kisi(dict(skin='#c98a62', hair='#2a1a12', style='kisa', mustache=True, belly=.55, w=.92, nose=1.36, H=1.86, stubble=.5, sadlid=.5, eye=.118, iris='#5a3a1c', top=fabric('cg', '#a9b58a', 'check', '#8a9a68', 8, uv=True), bot=fabric('cs', '#6b5a48', uv=True), shoe=CAR)); salvar(cob, fabric('cs2', '#6b5a48', sheen=.3, weave=.6))
giysi(cob, .024, fabric('cy', '#7a5636', sheen=.9, weave=.9), .14, .98, .10); kusak(cob, fabric('ck', '#b03a34', 'stripe', '#e0c080', 10), 1.02)
pusi(cob, fabric('cp', '#f4efe6', 'check', '#c22f35', 13, sheen=.5)); h = cob.h
for x, z, c_ in ((-.25, .52, '#4f7a9a'), (.27, .84, '#d98f3a')):
    sdfo(lambda p, x=x, z=z: smax(np.abs(cob.tsdf(p) - .042) - .012, np.maximum(np.maximum(np.abs(p[..., 0] - x + .15 * (p[..., 2] - h + z)) - .085, np.abs(p[..., 2] - (h - z)) - .085), p[..., 1]), .012), (x - .16, -.7, h - z - .14), (x + .16, 0, h - z + .14), .011, fabric('yama%d' % (x > 0), c_, 'check', '#f0e4c8', 14), cob.body)
sdfo(lambda p: smax(ell(p, (0, .05, .19), (.452, .475, .43)) + .008 * np.sin(np.arctan2(p[..., 1], p[..., 0]) * 40), .30 + .06 * np.cos(np.arctan2(p[..., 0], -p[..., 1])) - p[..., 2], .03), (-.55, -.55, .1), (.55, .6, .68), .013, fabric('takke', '#efe6d2', 'stripe', '#a8794a', 5, sheen=.8, weave=.8), cob.head.root)
kas = Kisi(dict(skin='#eaa988', hair='#1d1512', style='kisa', mustache=True, belly=1.7, w=1.12, nose=1.2, H=2.04, blush=.7, stubble=.4, top=fabric('kg', '#e9eef4', 'stripe', '#5f86b8', 8, uv=True), bot=fabric('kp', '#38404e', uv=True), shoe=CIZ)); h = kas.h
giysi(kas, .03, fabric('kon', '#fbfbf7', sheen=.2), -.2, 1.10, .36); lathe([(.50, h - 1.0), (.56, h - 1.3), (.55, h - 1.6), (.535, h - 1.6), (.54, h - 1.3), (.48, h - 1.0)], fabric('kon2', '#fbfbf7', sheen=.2), kas.body); sdfo(lambda p: smax(ell(p, (0, .04, .42), (.44, .45, .27)), .33 - p[..., 2], .03), (-.55, -.55, .25), (.55, .6, .75), .014, fabric('kep', '#d32f2a', sheen=.5), kas.head.root)
kel = Kisi(dict(skin='#e8ab84', hair='#5a3a20', style='kisa', belly=.5, w=.88, nose=1.38, H=1.78, blush=.75, eye=.122, iris='#4a7a3a', top=fabric('lg', '#3f8fb0', 'stripe', '#f2d25a', 5, uv=True), bot=fabric('lp', '#4a4a6a', uv=True), shoe=CAR))
for o in list(kel.head.root.children): 
    if o.name.startswith('sac'): bpy.data.objects.remove(o)
salvar(kel, fabric('ls2', '#4a4a6a', sheen=.3)); kusak(kel, fabric('lk', '#d9a13a'), 1.02)
def sapka_alti(k, lim):
    for o in k.head.root.children:
        if o.name.startswith('sac'):
            n = len(o.data.points); q = np.empty(n * 3, np.float32); o.data.position_data.foreach_get('vector', q); q = q.reshape(-1, 3); u = q[:, 2] > lim(q); c = V(0, .04, .13); q[u] = c + (q[u] - c) * .72; o.data.position_data.foreach_set('vector', q.astype(np.float32).ravel()); o.data.update_tag()
sapka_alti(aga, lambda q: .235 + 0 * q[:, 0]); sapka_alti(kas, lambda q: .32 + 0 * q[:, 0]); sapka_alti(cob, lambda q: .29 + .06 * np.cos(np.arctan2(q[:, 0], -q[:, 1])))
OY = {'aga': aga.root, 'cob': cob.root, 'kas': kas.root, 'kel': kel.root}
# yoğurt: başı ve omzu kaplayan, akan katman (4 aşama)
YOG = mat('yogurt', '#fffdf6', .28, sss=.25, coat=.6); hs = cob.head; yh = []
for j, alt in enumerate((.36, .10, -.16, -.40)):
    def f(p, alt=alt):
        an = np.arctan2(p[..., 0], -p[..., 1]); al = alt + .10 * np.sin(an * 5 + 1) + .07 * np.sin(an * 9 + 2.); X = np.abs(p[..., 0])
        d = smin(hs.sdf(p) - .030, ell(p, (0, .05, .23), (.475, .50, .42)) - .012, .04); d = smax(d, al - p[..., 2], .05); d = smax(d, -ell(p, (0, 0, 0), (.2, .2, .2)), .01)
        d = smax(d, -(ell(np.stack([X, p[..., 1], p[..., 2]], -1), (hs.ex, -.34, .085), (.150, .24, .135))), .03); return smax(d, -ell(p, (0, -.45, hs.zm - .02), (.19, .22, .085)), .03)
    yh.append(sdfo(f, (-.60, -.68, -.62), (.60, .64, .74), .016, YOG, hs.root))
h = cob.h; yg = sdfo(lambda p: smax(cob.tsdf(p) - .062, (h - .42 + .13 * np.sin(np.arctan2(p[..., 0], -p[..., 1]) * 6) + .05 * np.sin(p[..., 0] * 23)) - p[..., 2], .05), (-.7, -.7, h - .8), (.7, .6, h + .1), .017, YOG, cob.body)
akis = Tube(YOG, None, [(0, .10), (.3, .085), (.8, .10), (1, .13)], n=20, K=30, fold=0, name='akis')
# kova
kova = empty('kova'); lathe([(0, 0), (.20, 0), (.265, .42), (.24, .42), (.18, .03), (0, .03)], mat('kovat', '#a8703c', .6, bump=(14, .4, .02)), kova, n=40)
for z, r in ((.08, .215), (.33, .256)): lathe([(r, z), (r + .012, z), (r + .018, z + .05), (r + .004, z + .05)], mat('cember', '#6f7478', .35, metal=.9), kova, n=40)
kyog = sdfo(lambda p: ell(p, (0, 0, 0), (.243, .243, .06)) + .012 * np.sin(p[..., 0] * 17) * np.sin(p[..., 1] * 15), (-.3, -.3, -.1), (.3, .3, .12), .014, YOG, kova); kyog.location = (0, 0, .39)
sap = Tube(mat('sap', '#54585c', .3, metal=.9), kova, [(0, .013), (1, .013)], n=10, K=40, fold=0); a = np.linspace(0, math.pi, 40); an = np.linspace(0, 2 * np.pi, 10, endpoint=False); C_ = np.stack([-.26 * np.cos(a), 0 * a, .40 + .32 * np.sin(a)], -1); n1 = np.stack([-np.cos(a), 0 * a, np.sin(a)], -1); set_co(sap.o, (C_[:, None] + .013 * (np.cos(an)[None, :, None] * n1[:, None] + np.sin(an)[None, :, None] * V(0, 1, 0))).reshape(-1, 3))
# hayvanlar
TUR['kurt'] = dict(ana='#666c7a', acik='#e2e4e8', koyu='#2e3138', burun='#dfe1e6', iris='#e0a81e', bacak=.62, gov=(.40, .50, .46), boyun=(.40, .24), kafa=1.10, burunL=.46, burunG=.86, kulak=(.12, .135, .22))
koyun, koc, kurt = Hayvan('koyun'), Hayvan('koyun'), Hayvan('kurt')
bm_ = mat('boynz', '#e6cf9c', .45, coat=.3, bump=(20, .5, .02))
for sg in (-1, 1):
    a = np.linspace(-.6, 4.9, 60); R = np.linspace(.09, .20, 60); P = np.stack([sg * (.24 + .05 * np.abs(a) / 2 + .02), .07 + R * np.cos(a) - .02, .16 + R * np.sin(a) + .03], -1); rr = np.linspace(.018, .070, 60)
    v, f = sdf_mesh(lambda p: np.min([np.linalg.norm(p - q, axis=-1) - r * (1 + .08 * math.sin(i * 1.3)) for i, (q, r) in enumerate(zip(P, rr))], 0), (min(sg * .10, sg * .56), -.26, -.20), (max(sg * .10, sg * .56), .36, .52), .014); mesh_obj('b', v, f, bm_, koc.head)
koc.root.scale = (1.18,) * 3; can = lathe([(0, .16), (.05, .15), (.07, .05), (.10, 0), (.085, 0), (0, .03)], ALTIN, koc.neck, (0, -.30, -.40), 28)
me = -.20 - .46; sphere((0, me - .13, -.12), (.075, .05, .055), mat('kburun', '#17151a', .2, coat=.8), kurt.head); sdfo(lambda p: smin(cap(p, (0, 0, 0), (0, .30, .06), .06, .15), cap(p, (0, .30, .06), (0, .62, .34), .15, .03), .08), (-.25, -.15, -.2), (.25, .8, .6), .02, kurt.mt, kurt.kuy)
onluk = sdfo(lambda p: smax(np.abs(ell(p, (0, -.05, -.02), (.46, .58, .52))) - .014, np.maximum(p[..., 1] + .30, np.abs(p[..., 0]) - .30 - .1 * p[..., 2]), .02), (-.5, -.75, -.6), (.5, .0, .5), .018, fabric('pec', '#ffffff', 'check', '#d32f2a', 7), kurt.body)
gzl = empty('gozluk', koyun.head); gm = mat('gc', '#141418', .08, coat=1); [sdfo(lambda p, sg=sg: smax(rbox(p, (sg * .145, -.372, .150), (.130, .03, .098), .045), 0 * p[..., 0] - 9, .01), (sg * .145 - .2, -.5, 0), (sg * .145 + .2, -.3, .3), .012, gm, gzl) for sg in (-1, 1)]; box((0, -.38, .20), (.08, .03, .03), gm, gzl, .01)
HV = {'koyun': koyun.root, 'koc': koc.root, 'kurt': kurt.root}
# küçük parçalar
tz = mat('toz', '#ecd6ac', .95, emit=.35); toz = [sphere((0, 0, 0), .1, tz, seg=16) for _ in range(9)]; ter = mat('ter', '#8fd3ff', .05, coat=1, emit=.2); damla = [sphere((0, 0, 0), .05, ter, seg=16) for _ in range(6)]; ydam = [sphere((0, 0, 0), .05, YOG, seg=16) for _ in range(8)]; duman = [sphere((0, 0, 0), .1, BUL, seg=16) for _ in range(8)]
sim = mat('simsek', '#fff6b0', .3, emit=14); zg = [(0, 5.2), (-.5, 3.9), (.05, 3.95), (-.55, 2.6), (.0, 2.65), (-.75, .6), (.35, 3.0), (-.15, 3.0), (.45, 4.25), (.0, 4.25), (.55, 5.2)]
v = [(x, y, z) for y in (-.05, .05) for x, z in zg]; n_ = len(zg); me_ = bpy.data.meshes.new('simsek'); me_.from_pydata(v, [], [tuple(range(n_))[::-1], tuple(range(n_, 2 * n_))] + [(i, (i + 1) % n_, n_ + (i + 1) % n_, n_ + i) for i in range(n_)]); me_.materials.append(sim); simsek = link(bpy.data.objects.new('simsek', me_))
yagm = mat('yagmur', '#b9d2ff', .2, emit=.6); P = rn.uniform((-4, -3, 0), (4, 5, 6), (420, 3)); yagmur = strands('yagmur', np.stack([P, P + V(.02, 0, .16), P + V(.04, 0, .32)], 1), .007, yagm)
para = empty('para'); pm = [mat('para%d' % i, c, .7) for i, c in enumerate(('#6fae6a', '#8fc486'))]; [box((0, .012 * i, 0), (.30, .008, .15), pm[i % 2], para, .004, (0, .25 * (i - 1.5), 0)) for i in range(4)]
TESPIH = mat('tsp', '#c8641e', .15, coat=1, sss=.2); tesp = [sphere((0, 0, 0), .032, TESPIH, seg=12) for _ in range(17)]
poztas = sdfo(lambda p: smax(ell(p, (0, 0, 0), (1.0, .8, .55)) + .05 * np.sin(p[..., 0] * 5 + 1) * np.sin(p[..., 1] * 6 + p[..., 2] * 4), p[..., 2] - .30, .06), (-1.2, -1., -.7), (1.2, 1., .5), .05, KAYA); binek = box((0, 0, 0), (1.0, .9, .72), TAS2, None, .07)
KUCUK = [poztas, binek, kova, *toz, *damla, *ydam, *duman, simsek, yagmur, para, *tesp, akis.o]
GRUP = []
for r_ in [*OY.values(), *HV.values(), kova, para]:
    c_ = bpy.data.collections.new(r_.name); sc.collection.children.link(c_)
    for o in [r_, *r_.children_recursive]: [q.objects.unlink(o) for q in list(o.users_collection)]; c_.objects.link(o)
    GRUP.append((r_, c_))
# sürü: iki usta koyundan kopyalar
USTA = [Hayvan('koyun'), Hayvan('koyun')]; SC = []
for u_ in USTA:
    c_ = bpy.data.collections.new('usta')
    for o in [u_.root, *u_.root.children_recursive]: [q.objects.unlink(o) for q in list(o.users_collection)]; c_.objects.link(o)
    SC.append(c_)
SURU = []
for i in range(34): e = link(bpy.data.objects.new('s%d' % i, None)); e.instance_type = 'COLLECTION'; e.instance_collection = SC[i % 2]; SURU.append(e)
from mathutils import Euler
def suru(i, x, y, z=0., rz=0., yan=0., don=0., s=1.):
    """yan: yana devrilme açısı (π=sırtüstü), don: öne takla; z: gövde yükseltmesi"""
    e = SURU[i]; R = Euler((don, yan, rz)).to_matrix(); c = .69 - .30 * (1 - math.cos(yan)) / 2; v = R @ Vector((0, 0, .69)) * s; e.location = Vector((x, y, z + c * s)) - v; e.rotation_euler = R.to_euler(); e.scale = (s,) * 3
def koy(o, x, y, rz=0., z=0.): o.location = (x, y, z); o.rotation_euler = (0, 0, rz)
def yer(k, p): bpy.context.view_layer.update(); return k.body.matrix_world @ Vector(p)
def tespih(p, t):
    for i, o in enumerate(tesp): a = i / 17 * 6.283; o.location = p + Vector((.10 * math.sin(a) + .05 * math.sin(t * 6) * (1 - math.cos(a)) / 2, -.02, -.17 + .17 * math.cos(a)))

exec(open(os.path.join(B, 'oyun.py')).read())

if __name__ == '__main__':
    if sys.argv[1] == 'on':
        for a in sys.argv[2:]: z = time.time(); sahne(float(a)); sc.render.filepath = f'{OUT}/on_{float(a):05.2f}.png'; bpy.ops.render.render(write_still=True); print('##', a, round(time.time() - z, 1), flush=True)
    else:
        i0, n = int(sys.argv[2]), int(sys.argv[3]); sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 96; z = time.time(); k = 0
        for i in range(i0, N, n):
            fp = f'{OUT}/{i:04d}.jpg'
            if os.path.exists(fp): continue
            sahne(kaynak_t(i / FPS)); sc.cycles.seed = 7; sc.render.filepath = fp[:-4] + '_x.jpg'; bpy.ops.render.render(write_still=True); os.rename(fp[:-4] + '_x.jpg', fp); k += 1
            if k % 20 == 0: print('##', i, round((time.time() - z) / k, 2), 'sn/kare', flush=True)
