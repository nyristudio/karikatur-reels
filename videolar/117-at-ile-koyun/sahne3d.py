"""117 — Hasta at ile koyun fıkrası, 3B sahneler (Blender/Cycles, CPU). Zaman: kaynak sesin saniyesi (T).
   python3 sahne3d.py on 1.0 5.2 ...      → /tmp/k3d/on_*.png ön izleme
   python3 sahne3d.py kare <i> <n>        → /tmp/k3d/0000.jpg ... (n işçiden i.si)"""
import os, sys, json, time
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(B, '..', '..', 'araclar', 'uc_boyut')); sys.path.insert(0, B)
from hayvan import *
from zaman import FPS, N, kaynak_t, SES
import wave
OUT = '/tmp/k3d'; os.makedirs(OUT, exist_ok=True)
w_ = wave.open(SES); A_ = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).astype(float) / 32768
rms = np.array([np.sqrt(np.mean(A_[max(0, int((i / 48 - .025) * 16000)):int((i / 48 + .03) * 16000)] ** 2) + 1e-12) for i in range(int(len(A_) / 16000 * 48))]); rms = gaussian_filter(np.clip(rms / np.percentile(rms, 92), 0, 1.1), .9)
def M(t): return float(np.interp(t, np.arange(len(rms)) / 48, rms)) ** .8
def K(t, *kf):
    if t <= kf[0][0]: return kf[0][1]
    for (a, x), (b, y) in zip(kf, kf[1:]):
        if t <= b: u = (t - a) / (b - a); u = u * u * (3 - 2 * u); return x + (y - x) * u
    return kf[-1][1]
def yay(t, t0, d=.45): x = (t - t0) / d; return 0. if x <= 0 else float(1 - math.exp(-6 * x) * math.cos(11 * x))
def kirp(t, f=0.): return max([0] + [max(0, 1 - abs(((t + f) % 3.1) - b) / .09) for b in (1.2, 2.65)])
def hop(t, t0, d=.36): u = (t - t0) / d; return math.sin(math.pi * u) if 0 < u < 1 else 0.

SMP = int(os.environ.get('SMP', '12')); sc = scene(720, 1280, int(os.environ.get('PCT', '100')), SMP); sc.cycles.use_adaptive_sampling = False; sc.cycles.max_bounces = 2; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 1
if os.environ.get('TH'): sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ['TH'])
cam = camera((0, -8, 1.6), (0, 0, 1.3), 50, 0)
def kam(loc, hedef, lens=50): cam.location = loc; cam.rotation_euler = (Vector(hedef) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens

def tahta(name, c1, c2, dik=True, s_=1.):
    m, nt, b = pix._new(name); N_ = nt.nodes; L = nt.links; tc = N_.new('ShaderNodeTexCoord'); sx = N_.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sx.inputs[0]); cx = N_.new('ShaderNodeCombineXYZ')
    L.new(sx.outputs['Z' if dik else 'X'], cx.inputs[0]); L.new(sx.outputs['X' if dik else 'Y'], cx.inputs[1]); br = N_.new('ShaderNodeTexBrick'); I = br.inputs; I['Scale'].default_value = s_; I['Color1'].default_value = srgb(c1); I['Color2'].default_value = srgb(c2); I['Mortar'].default_value = srgb('#2a170d'); I['Mortar Size'].default_value = .010; I['Brick Width'].default_value = 5; I['Row Height'].default_value = .34
    L.new(cx.outputs[0], I['Vector']); n = N_.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.2; n.inputs['Detail'].default_value = 5; mp = N_.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.6, 7, 1); L.new(cx.outputs[0], mp.inputs[0]); L.new(mp.outputs[0], n.inputs['Vector'])
    mx = N_.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = .55; rp = N_.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = (.42, .36, .32, 1); rp.color_ramp.elements[0].position = .3; rp.color_ramp.elements[1].position = .68; L.new(n.outputs['Fac'], rp.inputs[0]); L.new(br.outputs['Color'], mx.inputs[6]); L.new(rp.outputs[0], mx.inputs[7]); L.new(mx.outputs[2], b.inputs['Base Color'])
    bp = N_.new('ShaderNodeBump'); bp.invert = True; bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .04; L.new(br.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal']); b.inputs['Roughness'].default_value = .75; return m

# ---------------------------------------------------------------- AHIR
rn = np.random.default_rng(3); ISIK = {'ahir': [], 'avlu': []}; saman = mat('saman', '#e3b84f', .8, sheen=.4)
box((0, 2.7, 4), (12, .12, 9), tahta('duvar', '#a5683c', '#8f5530'), bevel=0); box((0, 0, -.05), (12, 12, .1), mat('zemin', '#c99a55', .95, bump=(9, .5, .06, 5)), bevel=0)
kr = tahta('kiris', '#6b4024', '#5c351d'); 
for x in (-2.3, 2.3): box((x, 2.5, 2.5), (.26, .26, 6), kr, None, .03)
box((0, 2.45, 4.15), (12, .3, .30), kr, None, .03)
box((.95, 2.62, 2.95), (1.15, .06, 1.0), mat('gok', '#a9d4f5', .9, emit=1.5), bevel=0)
for a in ((.95, 2.45), (.95, 3.45)): box((a[0], 2.55, a[1]), (1.4, .14, .13), kr, None, .02)
for a in (.32, .95, 1.58): box((a, 2.55, 2.95), (.10, .14, 1.0), kr, None, .02)
cit = empty('cit'); ck = tahta('citt', '#b98a55', '#a87a48', False)
for z in (.55, 1.0): box((0, 1.62, z), (12, .09, .20), ck, cit, .03)
for x in (-2.6, -1.3, 0, 1.3, 2.6): box((x, 1.70, .62), (.17, .12, 1.30), ck, cit, .03)
def saman_yigin(c, r, h, n, par=None):
    v, f = sdf_mesh(lambda p: ell(p, (0, 0, 0), (r, r * .7, h)) + .03 * np.sin(p[..., 0] * 17 + p[..., 1] * 9) * np.sin(p[..., 1] * 21 - p[..., 2] * 13), (-r - .1, -r * .7 - .1, -.05), (r + .1, r * .7 + .1, h + .1), .04); o = mesh_obj('yigin', v, f, saman, par); o.location = c
    P = []
    for _ in range(n):
        a, q = rn.random() * 6.283, rn.random() ** .5; x, y = q * r * math.cos(a) * 1.05, q * r * .7 * math.sin(a) * 1.05; z = h * math.sqrt(max(0, 1 - q * q)) * .98; d = rn.normal(size=3); d[2] = abs(d[2]) * .5; d = d / np.linalg.norm(d) * .13; P.append([V(x, y, z) - d, V(x, y, z), V(x, y, z) + d])
    s_ = strands('cop', np.array(P), .009, saman, par); s_.location = c; return o, s_
saman_yigin((-2.0, 2.0, 0), 1.0, .8, 700); saman_yigin((2.3, 1.95, 0), .8, .55, 500)
P = [];  # yere saçılmış saman
for _ in range(900): x, y = rn.uniform(-3, 3), rn.uniform(-3.4, 1.5); a = rn.random() * 3.14; d = V(math.cos(a), math.sin(a), .1) * .09; P.append([V(x, y, .012) - d, V(x, y, .02), V(x, y, .012) + d])
strands('yer', np.array(P), .007, saman)
yatak = empty('yatak'); saman_yigin((0, 0, 0), 1.25, .30, 900, yatak)
lamba = mat('lamba', '#ffcf87', .6, emit=6); box((-1.0, 2.2, 3.95), (.02, .02, .5), mat('ip', '#222222', .5), bevel=0); lathe([(0, .3), (.05, .3), (.17, .06), (.16, .05), (.04, .27)], mat('fener', '#3f6a5f', .4), None, (-1.0, 2.2, 3.5)); sphere((-1.0, 2.2, 3.57), .075, lamba)
ISIK['ahir'] = [area((-3.2, -5.2, 4.6), (0, 0, 1.2), 2.4, 620, '#ffe3c0'), area((3.4, -4.2, 2.2), (0, 0, 1.2), 2.0, 170, '#a9c6ff'), area((1.8, 1.9, 4.4), (0, .2, 1.2), 1.1, 260, '#ffdca0')]
# çerçeveli koyun portresi (final)
port = empty('portre', None, (0, 2.5, 2.62)); box((0, 0, 0), (1.35, .10, 1.55), mat('cerceve', '#c79a3a', .3, metal=.7), port, .05); box((0, -.045, 0), (1.12, .05, 1.32), mat('ic', '#8fc4dc', .8), port, 0); siyah = mat('kurdele', '#15131a', .5, sheen=.4); box((.42, -.10, .56), (.80, .03, .15), siyah, port, .01, (0, math.radians(38), 0))

# ---------------------------------------------------------------- AVLU  (x=40 civarı)
AX = 40.
box((AX, 6, -.05), (40, 26, .1), mat('cim', '#86a94f', .95, bump=(7, .7, .08, 6)), bevel=0); box((AX, -.2, -.035), (40, 3.6, .1), mat('toprak', '#d0a56a', .95, bump=(6, .5, .05, 5)), bevel=0)
for x, y, r, h in ((-7, 15, 6, 3.2), (3, 17, 8, 4.2), (11, 15, 6, 3.)): sphere((AX + x, y, -.4), (r, 3, h), mat('tepe', '#7fa65a', .95), seg=40)
tas = mat('tas', '#b9ab98', .9, bump=(8, .4, .04))
for i in range(44):
    for j in range(2): box((AX - 11 + i * .52 + .26 * j, 3.4, .20 + j * .36), (.50, .42, .35), tas, None, .09)
agac = mat('agac', '#4f8a3f', .9, sheen=.4, bump=(6, .8, .1, 4)); govde = mat('agacg', '#6b4426', .9)
for x in (-6.5, -1.2, 5.5, 9.):
    box((AX + x, 5.4, 1.), (.28, .28, 2.2), govde, None, .08)
    for a, b_, z, r in ((0, 0, 2.7, .95), (.55, .1, 2.3, .65), (-.55, 0, 2.35, .7), (.1, 0, 3.4, .65)): sphere((AX + x + a, 5.4 + b_, z), r, agac, seg=24)
kln = empty('klinik', None, (AX + 1.55, 1.75, 0)); box((0, .6, 2.1), (3.0, 1.2, 4.2), mat('sivA', '#f3ead9', .9, bump=(20, .15, .02)), kln, .04); box((0, .55, 4.3), (3.4, 1.7, .22), mat('cati', '#c0533a', .7), kln, .06); box((-.35, -.03, 1.35), (1.25, .08, 2.7), mat('kapi', '#3f7f78', .5), kln, .03); sphere((.12, -.10, 1.3), .055, mat('tok', '#d9b04a', .3, metal=1), kln)
box((-.1, -.08, 3.72), (2.55, .10, .52), mat('tabela', '#ffffff', .5), kln, .05); tx = bpy.data.curves.new('t', 'FONT'); tx.body = 'VETERİNER'; tx.size = .43; tx.align_x = 'CENTER'; tx.align_y = 'CENTER'; tx.extrude = .02; tx.offset = .008; to = link(bpy.data.objects.new('t', tx), kln); to.location = (-.1, -.15, 3.72); to.rotation_euler = (math.pi / 2, 0, 0); tx.materials.append(mat('yazi', '#c9302f', .5))
ISIK['avlu'] = [area((AX - 5, -7, 8), (AX, 0, 1), 3., 2300, '#fff0d2'), area((AX + 6, -5, 3), (AX, 0, 1), 3, 350, '#bcd8ff')]

# ---------------------------------------------------------------- OYUNCULAR
H = {k: Hayvan(k) for k in TUR}; at, koyun, esek, inek, okuz = (H[k] for k in ('at', 'koyun', 'esek', 'inek', 'okuz'))
melek = None
sah = Kisi(dict(skin='#dc9a74', hair='#3a2a22', style='kisa', mustache=True, stubble=.35, belly=1.15, nose=1.25, top=fabric('gomlek', '#f0e4d0', 'stripe', '#b5483a', 7, uv=True), bot=fabric('salvar', '#4d4a52', uv=True), shoe=mat('cizme', '#2a2522', .4, coat=.3)))
vet = Kisi(dict(skin='#efbd9d', hair='#e9e6e0', style='kisa', mustache=True, belly=.8, nose=1.35, H=2.02, top=fabric('onluk', '#fbfbfa', sheen=.2, uv=True), bot=fabric('vpan', '#4f6a86', uv=True), shoe=mat('vay', '#5a3a26', .35, coat=.4)))
def dis_giysi(k, off, mt, ac, z0, z1):
    h = k.h
    def f(p): x = np.abs(p[..., 0]); z = p[..., 2]; d = np.abs(k.tsdf(p) - off) - .010; d = smax(d, np.where(p[..., 1] < 0, (ac + .10 * ss(h - .45, h - .05, z)) - x, -1.), .01); return smax(smax(d, z - (h - z1), .01), (h - z0) - z, .01)
    v, fc = sdf_mesh(f, (-.66, -.60, h - 1.25), (.66, .50, h + .1), .0135); mesh_obj('yelek', v, fc, mt, k.body)
dis_giysi(sah, .022, fabric('yelek', '#5f4630', sheen=.6, weave=.5), .13, 1.05, .10)
v, f = sdf_mesh(lambda p: smin(smax(ell(p, (0, .03, .33), (.455, .475, .24)), -(p[..., 2] - .27), .02), ell(p, (0, -.42, .29), (.27, .20, .035)), .05) , (-.55, -.68, .15), (.55, .58, .65), .014); mesh_obj('kasket', v, f, fabric('kasket', '#55565c', 'stripe', '#6e6f77', 12, sheen=.5), sah.head.root)
h_ = vet.h; et = lathe([(.41, h_ - 1.02), (.45, h_ - 1.25), (.47, h_ - 1.62), (.455, h_ - 1.62), (.43, h_ - 1.25), (.39, h_ - 1.02)], fabric('onluk2', '#fbfbfa', sheen=.2), vet.body)
gz = mat('gozluk', '#26262b', .3, coat=.6)
def halka(par, c, R, r, mt):
    a = np.linspace(0, 2 * np.pi, 41); T = Tube(mt, par, [(0, r), (1, r)], n=10, K=41, fold=0, name='halka'); an = np.linspace(0, 2 * np.pi, 10, endpoint=False); n1 = np.stack([np.cos(a), 0 * a, np.sin(a)], -1)
    set_co(T.o, (V(*c) + R * n1[:, None] + r * (np.cos(an)[None, :, None] * n1[:, None] + np.sin(an)[None, :, None] * V(0, 1, 0))).reshape(-1, 3))
for sg in (-1, 1): halka(vet.head.root, (sg * .155, -.435, .075), .135, .013, gz)
box((0, -.46, .10), (.06, .02, .02), gz, vet.head.root, .005)
stm = mat('stet', '#2f3f55', .35, coat=.5); T = Tube(stm, vet.body, [(0, .018), (1, .018)], n=10, K=30, fold=0); T.set((-.17, -.10, h_ - .05), (-.20, -.40, h_ - .55), (.0, -.40, h_ - .52)); T = Tube(stm, vet.body, [(0, .018), (1, .018)], n=10, K=30, fold=0); T.set((.17, -.10, h_ - .05), (.20, -.40, h_ - .55), (.0, -.40, h_ - .52)); sphere((0, -.42, h_ - .56), (.06, .025, .06), mat('stk', '#c9ccd2', .2, metal=1), vet.body)
# aksesuarlar
drc = empty('derece', at.head, (.10, -.66, -.27)); drc.rotation_euler = (1.95, 0, .45); lathe([(0, 0), (.022, .0), (.024, .30), (0, .32)], mat('cam', '#fafdff', .1, coat=1), drc, n=20); sphere((0, 0, .33), .038, mat('civa', '#e0282e', .2, coat=1), drc, seg=20); box((0, -.022, .16), (.012, .01, .24), mat('cv', '#e0282e', .3), drc, 0)
buz = empty('buz', at.head, (0, -.06, .38)); v, f = sdf_mesh(lambda p: smin(ell(p, (0, 0, 0), (.20, .17, .11)), cap(p, (0, 0, .08), (0, 0, .15), .055, .07), .04), (-.25, -.22, -.15), (.25, .22, .26), .014); mesh_obj('b', v, f, fabric('buzt', '#5fa8d8', 'dot', '#ffffff', 9), buz)
fy = mat('fiyonk', '#d8262f', .45, sheen=.6); fiy = empty('fiyonk', koyun.neck, (0, -.36, .02))
v, f = sdf_mesh(lambda p: np.minimum(np.minimum(ell(p, (-.15, 0, .02), (.14, .05, .10)), ell(p, (.15, 0, .02), (.14, .05, .10))), np.minimum(ell(p, (0, -.02, 0), (.055, .06, .055)), np.minimum(cap(p, (0, 0, 0), (-.11, 0, -.24), .025, .05), cap(p, (0, 0, 0), (.11, 0, -.24), .025, .05)))), (-.33, -.1, -.32), (.33, .1, .15), .012); mesh_obj('f', v, f, fy, fiy); fiy.scale = (1.15,) * 3
kina = sphere((0, -.13, .345), (.075, .06, .045), mat('kina', '#c9541c', .6), koyun.head, seg=20)
ign = empty('igne'); lathe([(0, 0), (.09, 0), (.09, .50), (.0, .50)], mat('ig', '#d9f0f7', .1, coat=1), ign, n=28); lathe([(0, .02), (.078, .02), (.078, .34), (0, .34)], mat('ilac', '#62d06a', .2, emit=.35), ign, (0, 0, .0), 28); lathe([(.035, .50), (.035, .78), (.10, .78), (.10, .82), (0, .82)], mat('pis', '#f2f2f2', .4), ign, n=20); lathe([(.009, 0), (.006, -.34)], mat('ucu', '#c9ccd2', .15, metal=1), ign, n=10)
ip = Tube(mat('urgan', '#c9a468', .9), None, [(0, .025), (1, .025)], n=12, K=44, fold=0, name='ip'); yul = Tube(mat('yular', '#2f5f8a', .6), None, [(0, .02), (1, .02)], n=12, K=44, fold=0, name='yular')
hv = star_mesh('kalp'); hm = mat('kalp', '#ff4460', .25, coat=.8, emit=.25); kalp = [mesh_obj('kalp', *hv, hm) for _ in range(9)]
tz = mat('toz', '#e6cfa4', .95); toz = [sphere((0, 0, 0), .1, tz, seg=16) for _ in range(9)]; ter = mat('ter', '#8fd3ff', .05, coat=1, emit=.2); damla = [sphere((0, 0, 0), .05, ter, seg=16) for _ in range(6)]
SERBEST = [*[h.root for h in H.values()], sah.root, vet.root, ign, *kalp, *toz, *damla]

GRUP = []
for r_ in [*[h.root for h in H.values()], sah.root, vet.root]:     # görünmeyen oyuncuyu render'a hiç gönderme (hız)
    c_ = bpy.data.collections.new(r_.name); sc.collection.children.link(c_)
    for o in [r_, *r_.children_recursive]: sc.collection.objects.unlink(o) if o.name in sc.collection.objects else None; c_.objects.link(o)
    GRUP.append((r_, c_))
def koy(o, x, y, rz=0., z=0.): o.location = (x, y, z); o.rotation_euler = (0, 0, rz)
def nf(t, f=0.): return 1 + .012 * math.sin(t * 3.1 + f)
AYAK = [(-.17, 0, 0), (.17, 0, 0)]
def yuru(ph, a=.26): return [(-.17, -a * math.sin(ph), max(0, math.cos(ph)) * .14), (.17, a * math.sin(ph), max(0, -math.cos(ph)) * .14)]
def kalpler(t, t0, cx, cy, cz):
    for k, o in enumerate(kalp):
        u = (t - t0 - k * .11) / 1.1
        if 0 < u < 1: o.location = (cx + .75 * math.sin(k * 2.4) * (.4 + u), cy - .3, cz + u * 1.1 + .15 * math.cos(k)); q = .11 * min(1, u * 7) * (1 - ss(.7, 1, u)) + .001; o.scale = (q,) * 3; o.rotation_euler = (0, .3 * math.sin(t * 5 + k), 0)
def hasta(t, **k): d = dict(uzgun=1, goz=.38 + .5 * kirp(t), boyun=(.22 + .03 * math.sin(t * 2.2), 0, 0), kulak=.55, sq=nf(t), bak=(0, -.3), kuyruk=.08 * math.sin(t * 2)); d.update(k); at.pose(**d)

def sahne(T):
    for o in SERBEST: o.location = (0, 90, 0)
    for o in (drc, buz): o.scale = (1e-4,) * 3
    fiy.scale = (1e-4,) * 3; kina.scale = (1e-4,) * 3; ip.o.location = yul.o.location = (0, 90, 0); cit.location = (0, 0, 0); port.location = (0, 60, 0); yatak.location = (0, 90, 0)
    t = T; m = M(t); av = 2.62 <= t < 4.4 or 26.3 <= t < 29.85 or 42.0 <= t < 45.2
    for k in ISIK: 
        for l in ISIK[k]: l.hide_render = (k == 'avlu') != av
    world('#6fbaf7' if av else '#7d88a6', 1.15 if av else .42); B1 = lambda: [setattr(o, 'scale', (1, 1, 1)) for o in (drc, buz)]

    if t < 2.62:      # 1) sahibi hasta atına sarılmış, koyun arkadan bakıyor
        B1(); koy(at.root, -.30, .15, .42); oks = .5 + .5 * math.sin(t * 7); hs = hop(t, 2.02, .45)
        hasta(t, boyun=(.20 + .10 * K(t, (1.9, 0), (2.3, 1)), 0, .05 * math.sin(t * 7)), kafa=(0, .12 * math.sin(t * 2.4), 0), agiz=.25 * hs)
        koy(sah.root, .98, -.10, -.62); sah.pose(L=(-.52, -.42 - .06 * oks, .88 + .12 * oks), R=(-.10, -.62, .74), Lh='rahat', Rh='rahat', Lp=(-1, 0, 0), Rp=(-1, 0, 0), lean=(.08, -.12, 0), bob=.01 * math.sin(t * 5), head=(-.02, -.14 + .04 * math.sin(t * 5), -.25), feet=AYAK, face=dict(smile=.75 - 1.0 * K(t, (1.7, 0), (2.1, 1)), brow=.5, blink=max(kirp(t), .75 * K(t, (.35, 0), (.6, 1), (1.4, 1), (1.7, 0))), look=(-.6, .1)))
        koy(koyun.root, -1.12, 1.10, .5, .22 + .12 * yay(t, .25)); koyun.pose(faltasi=.5, bak=(.7, .1), kas=.5, kafa=(0, .12 * math.sin(t * 3), 0), kulak=-.35, goz=kirp(t, 1), sq=nf(t, 2)); kalpler(t, .45, .15, -.4, 1.9); u = K(t, (0, 0), (2.62, 1)); kam((.10, -7.2 + .8 * u, 1.72), (.16, 0, 1.55), 51)
    elif t < 4.4:     # 2) veterinere götürüyor
        u = (t - 2.62) / 1.78; ph = t * 8.5; x = AX - 2.0 + 1.75 * u; B1(); koy(sah.root, x + 1.30, -.45, 1.05); sah.pose(L=(-.36, -.30, .32), R=(.42, -.45 + .15 * math.sin(ph), .42), Lh='yumruk', Rh='rahat', lean=(.16, 0, 0), bob=.035 * abs(math.sin(ph)), head=(-.05, 0, -.55), feet=yuru(ph), face=dict(smile=-.2, brow=.6, look=(.3, .1), open_=.12, blink=kirp(t)))
        koy(at.root, x - .55, .10, 1.12); hasta(t, yurume=ph, tempo=.30, bob=.02 * math.sin(ph * 2), kafa=(0, .10 * math.sin(ph), 0)); bpy.context.view_layer.update(); a = sah.body.matrix_world @ Vector((-.36, -.33, .34)); b = at.head.matrix_world @ Vector((.05, -.42, -.32)); yul.o.location = (0, 0, 0); yul.set(b, (np.array(a) + np.array(b)) / 2 - V(0, 0, .22), a); kam((AX + .05 + .4 * u, -9.0, 1.85), (AX + .05 + .4 * u, 0, 1.85), 43)
    elif t < 8.95:    # 3) her türlü hayvan: at, eşek, inek, öküz, koyun
        S = [(at, 6.24), (esek, 6.62), (inek, 7.18), (okuz, 7.64), (koyun, 8.14)]; D = 1.95
        for i, (h, z) in enumerate(S):
            j = hop(t, z, .34); koy(h.root, (i - 2) * D, .25, .10 * math.sin(i * 2.1), .26 * j); a = 1 if z <= t < z + .5 else 0; son = K(t, (z - .05, 0), (z + .12, 1), (z + .55, 1), (z + .8, .25)); h.pose(sq=1 + .10 * j - .05 * (hop(t, z + .34, .2)) + .012 * math.sin(t * 3 + i), agiz=.85 * hop(t, z, .5), faltasi=.8 * son, kas=.8 * son, bak=(K(t, (5, -.4 + .2 * i), (z - .1, -.4 + .2 * i), (z, 0)), 0), kafa=(-.12 * j, .10 * math.sin(t * 2.2 + i * 2), 0), kulak=-.3 * j, goz=kirp(t, i * .7), uzgun=0, kuyruk=.3 * math.sin(t * 5 + i))
        cit.location = (0, -.9, 0); ex = K(t, (4.4, 3.9), (6.05, -3.75), (6.52, -3.75), (6.70, -1.95), (7.06, -1.95), (7.24, 0), (7.52, 0), (7.72, 1.95), (8.02, 1.95), (8.20, 3.85)); cit.location = (ex * .0, -.9 + .9, 0); kam((ex, -7.2, 1.75), (ex, 0, 1.38), 57)
    elif t < 10.8:    # 4) dev iğne
        koy(at.root, -.35, .2, .62); g = K(t, (8.95, 0), (9.25, .0), (9.52, 1), (9.62, .92), (10.2, 1)); so = K(t, (9.50, 0), (9.58, 1)); B1(); tt = .06 * math.sin(t * 46) * so * (1 - K(t, (10.1, 0), (10.6, 1)))
        at.pose(uzgun=.8 * (1 - so), goz=.3 * (1 - so), faltasi=1.2 * so, boyun=(.18 - .38 * so, 0, tt), kafa=(0, tt, .15 * (1 - so)), agiz=.95 * so, dis=1, kas=so, kulak=-.5 * so + .4 * (1 - so), bak=(.9 * (1 - so), -.1), bob=.16 * hop(t, 9.53, .35), sq=1 + .10 * hop(t, 9.53, .35)); koy(vet.root, 1.02, -.40, -.55); hd = V(.02 - .22 * g, -.70, .60)
        vet.pose(L=(-.30, -.62 - .05 * g, .62), R=(.12 - .24 * g, -.62, .66), Lh='tut', Rh='tut', Lp=(.4, -.3, -1), Rp=(-.4, -.3, -1), lean=(.10 + .06 * g, -.08 * g, 0), head=(.04, 0, -.25), feet=AYAK, face=dict(smile=.7, brow=.4 + .4 * so, look=(-.6, -.2), blink=kirp(t), open_=.15 * so)); bpy.context.view_layer.update(); p = vet.body.matrix_world @ Vector((-.22 - .22 * g, -.76, .66)); ign.location = p; ign.rotation_euler = (0, math.radians(78), .55)
        kam((.32, -7.3 + .5 * g, 1.78), (.34, 0, 1.55), 51)
    elif t < 13.35:   # 5) hepsi aynı yerde: at samanda yatıyor
        B1(); drc.scale = (1e-4,) * 3; yatak.location = (0, -.35, 0); koy(at.root, 0, -.10, .16, .16); hasta(t, yat=1, boyun=(.10 + .03 * math.sin(t * 2), 0, 0)); u = K(t, (10.8, 0), (13.35, 1))
        for h, x, y, r, z, b in ((esek, -1.28, 1.05, .35, 10.95, .6), (inek, 1.22, 1.0, -.30, 11.2, -.6), (okuz, .05, 1.9, 0, 11.45, 0), (koyun, 1.18, -.85, -.80, 11.75, -.8)): q = yay(t, z, .5); koy(h.root, x + (1 - q) * 2.6 * (1 if x > .2 else -1 if x < 0 else 0), y, r, (1 - q) * (.0 if abs(x) > .2 else -1.6)); h.pose(bak=(b, -.4), kas=.4, uzgun=.45, goz=kirp(t, x), kafa=(.10, .08 * math.sin(t * 2 + x), 0), sq=nf(t, x), kulak=.2)
        cit.location = (0, 1.05, 0); kam((0, -8.4 + .8 * u, 2.05), (0, 0, 1.32), 47)
    elif t < 21.95 or 23.7 <= t < 26.3:   # 6-7) sahibi ile veteriner; koyun çitin arkasında kulak misafiri
        yatak.location = (0, .55, 0); B1(); koy(at.root, -.1, .85, .10, .16); hasta(t, yat=1, boyun=(.16, 0, 0)); e = K(t, (13.35, 1), (14.3, 0)); ph = t * 9; ks = 16.75 <= t < 17.95; vk = 19.15 <= t < 26.1; vk2 = t >= 23.7
        koy(sah.root, -.98 - 1.7 * e, -.55, .62 + .5 * e); el = K(t, (16.5, 0), (16.8, 1), (17.7, 1), (18.2, 0)); ag = K(t, (23.7, 0), (24.0, 1)) if vk2 else 0
        sah.pose(L=(-.36, -.42 - .1 * el, .30 + .30 * el), R=(.34 - .1 * ag, -.45 - .1 * el, .30 + .34 * el + .02 * m * el + .62 * ag), Lh='acik' if el > .3 else 'rahat', Rh='acik' if el > .3 else 'yumruk' if ag else 'rahat', Lp=(.3, -.6, .8), Rp=(-.3, -.6, .8) if not ag else (0, 1, 0), lean=(.05 + .03 * m * ks, 0, 0), bob=.03 * abs(math.sin(ph)) * e, head=(.02 + .10 * ag, .06 * math.sin(t * 3), .15), feet=yuru(ph) if e > .02 else AYAK, face=dict(open_=min(1, m * .95) * ks, smile=.15 - .8 * K(t, (20.9, 0), (21.6, 1)), brow=.7, look=(.6, .05), blink=max(kirp(t), .85 * ag), wide=.6 * K(t, (21.0, 0), (21.3, 1)) * (1 - ag)))
        sk = K(t, (20.9, 0), (21.3, 1)); koy(vet.root, .98, -.55, -.62); jl = math.sin(t * 6) * vk
        vet.pose(L=(-.30, -.52, .52 + .10 * vk + .05 * jl), R=(.36, -.48, .30 + (.34 + .06 * jl) * vk), Lh='isaret' if vk and not vk2 else 'acik' if vk else 'rahat', Rh='acik' if vk else 'rahat', Lp=(.3, -.7, .5), Rp=(-.3, -.7, .8), lean=(.03 + .03 * m * vk, .03 * jl, 0), head=(-.02 - .05 * m * vk, .07 * math.sin(t * 2.6) * (1 if vk else .3), -.15), feet=AYAK, face=dict(open_=min(1, m * .95) * vk, smile=.1 - .3 * vk, brow=.35 + .3 * sk, look=(-.6, 0), blink=kirp(t, 1.3), angry=.25 * vk * (not vk2)))
        kp = yay(t, 19.9, .5); koy(koyun.root, .02, 2.05, 0, -.55 + 1.05 * kp); koyun.pose(faltasi=.7 + .5 * sk, kas=.7, bak=(.5 * math.sin(t * 2.4), -.1), kulak=-.75, kafa=(0, .16 * math.sin(t * 2), 0), agiz=.5 * sk, goz=kirp(t, 2)); u = K(t, (13.35, 0), (18, 1)); u2 = K(t, (18, 0), (21.9, 1)); z = 1 if vk2 else 0
        kam((.0 + .05 * u2, -8.2 + .4 * u + .35 * u2, 2.0), (.0 + .05 * u2, 0, 1.62 + .05 * u2), 49 - z)
    elif t < 23.7:    # 7b) koyun: DUYDU!
        so = K(t, (21.95, 0), (22.2, 1)); koy(koyun.root, 0, .35, .06, .35); tt = .03 * math.sin(t * 50) * so; cit.location = (0, -1.55, .0); koyun.pose(faltasi=1.5 * so, kas=1.2 * so, agiz=.95 * K(t, (22.3, 0), (22.55, 1)), kulak=-1.15 * so, kafa=(-.08 * so, tt, 0), bak=(K(t, (22.6, 0), (22.8, .9), (23.1, .9), (23.3, 0)), 0), sq=1 + .06 * yay(t, 21.95) - .06, goz=0); u = K(t, (21.95, 0), (22.35, 1)); v_ = K(t, (22.35, 0), (23.7, 1)); kam((0, -5.2 + 1.2 * u + .35 * v_, 1.62), (0, 0, 1.38), 60)
        for k in range(4): q = ((t * 1.3 + k * .25) % 1); damla[k].location = ((-1) ** k * (.42 + .25 * q), -.2, 1.75 + .28 * math.sin(q * 3.1) + .1 * (k // 2)); damla[k].scale = (.032 * so + 1e-4, .032 * so + 1e-4, .05 * so + 1e-4)
    elif 26.3 <= t < 29.85:   # 8) koştur koştur
        u = (t - 26.3); ph = t * 21; x = AX - 5 + u * 3.1; br = K(t, (29.35, 0), (29.75, 1)); koy(koyun.root, x, -.3, 1.22, .24 * abs(math.sin(ph / 2)) * (1 - br)); koyun.pose(yurume=ph, tempo=.95, faltasi=1, kas=.7, agiz=.4 + .3 * math.sin(ph / 2), dis=1, kulak=.9 + .3 * math.sin(ph / 2), kafa=(0, .08 * math.sin(ph / 2), -.35), boyun=(.12, 0, 0), egim=(.10 * math.sin(ph / 2 + .8), 0, 0), kuyruk=.6 * math.sin(ph), bak=(-.3, 0))
        kln.location = (AX + 40, 1.75, 0)
        for k, o in enumerate(toz): q = ((t * 2.2 + k / 9) % 1); o.location = (x - .55 - 1.5 * q, -.3 + .25 * math.sin(k * 2.4), .10 + .35 * q); r = (.05 + .17 * q) * (1 - q) * 1.7 + 1e-3; o.scale = (r,) * 3
        kam((x + .15 + .05 * math.sin(t * 31), -6.6, 1.35), (x + .10, 0, 1.0 + .015 * math.sin(t * 37)), 58)
    elif t < 34.12:   # 9) fısıltı
        yatak.location = (-.45, .15, 0); B1(); drc.scale = (1e-4,) * 3; so = K(t, (32.55, 0), (32.95, 1)); koy(at.root, -.50, .45, .30, .16); at.pose(yat=1, uzgun=1 - so, goz=(.40 + .5 * kirp(t)) * (1 - so), faltasi=1.5 * so, kas=1.1 * so, boyun=(.12 - .10 * so, 0, .10), kafa=(0, .05 + .03 * math.sin(t * 45) * so, .30), kulak=.5 - 1.0 * so, bak=(.85, -.15), agiz=.45 * so, sq=nf(t))
        ko = t >= 30.0; g = yay(t, 29.9, .5); koy(koyun.root, 2.2 - .98 * g, -.25, -1.10, .06 * abs(math.sin(t * 5))); koyun.pose(agiz=min(1, m * .95) * ko, kas=.6 + .3 * so, uzgun=.35, bak=(-.45 + K(t, (31.7, 0), (31.8, 1.2), (32.2, 1.2), (32.3, 0)), .1), boyun=(-.18, 0, 0), kafa=(-.12, .10 * math.sin(t * 5.5) + .05, 0), kulak=-.4, sq=nf(t), goz=kirp(t, 1), kuyruk=.4 * math.sin(t * 8)); u = K(t, (29.85, 0), (34.1, 1)); kam((.26, -6.7 + .9 * u, 1.55), (.26, 0, 1.25), 51)
    elif t < 38.1:    # 10) at fırlıyor
        yatak.location = (0, .4, 0); j = K(t, (34.12, 0), (34.95, 0), (35.12, -.14), (35.42, 1), (35.75, 0)); y_ = 1 - K(t, (35.0, 0), (35.3, 1)); ph = t * 19; ko = K(t, (35.9, 0), (36.2, 1)); tr = .035 * math.sin(t * 52)
        koy(at.root, -.15, -.15, K(t, (35.7, .28), (36.2, .85)), .16 * y_ + 1.15 * max(j, 0)); at.pose(yat=y_ * (1 + .1 * min(j, 0)), faltasi=1.5, kas=1.2, agiz=.35 + .5 * max(j, 0), dis=1, kulak=-.4, boyun=(-.18 * (1 - y_), 0, tr * .6), kafa=(0, tr, -.30 * ko), yurume=ph, tempo=.95 * ko + .6 * max(j, 0), bob=.12 * abs(math.sin(ph / 2)) * ko, egim=(.10 * math.sin(ph / 2) * ko - .25 * max(j, 0), 0, 0), sq=1 + .13 * max(j, 0) + .1 * min(j, 0), kuyruk=.7 * math.sin(t * 15), bak=(0, 0))
        f_ = max(0, t - 35.2); [setattr(o, 'scale', (1, 1, 1)) for o in (drc, buz) if f_ == 0]
        koy(koyun.root, 1.42, .35, -.80); koyun.pose(faltasi=.6, kas=.7, bak=(-.7, .4), agiz=.5 * K(t, (35.2, 0), (35.5, 1)), kafa=(-.15 * max(j, 0), 0, 0), kulak=-.3)
        for k, o in enumerate(toz): 
            q = ((t * 2 + k / 9) % 1); o.location = (-.35 - 1.0 * q * math.cos(k), .2 - .5 * math.sin(k * 2.4), .10 + .35 * q); r = (.05 + .16 * q) * (1 - q) * 1.7 * ko + 1e-3; o.scale = (r,) * 3
        for k in range(6): q = ((t * 1.6 + k / 6) % 1); damla[k].location = ((-1) ** k * (.40 + .45 * q) + .2 * ko, -.6, 2.2 + 1.15 * max(j, 0) + .35 * math.sin(q * 3.1)); r = (1 - q) * (1 - y_); damla[k].scale = (.04 * r + 1e-4, .04 * r + 1e-4, .06 * r + 1e-4)
        kam((.20, -7.8, 1.85), (.20, 0, 1.6 + .55 * max(j, 0)), 45)
    elif t < 42.0:    # 11) sahibi sevinçten havada
        koy(at.root, -.85, .35, .40); at.pose(agiz=.16, dis=1, kas=.6, faltasi=.45, bak=(.5, 0), kafa=(0, .10 * math.sin(t * 6), .1), sq=nf(t), kuyruk=.5 * math.sin(t * 9), kulak=-.2, goz=kirp(t)); z = K(t, (38.1, 0), (38.7, 1)); zp = abs(math.sin((t - 38.9) * 6.2)) * K(t, (39.1, 0), (39.4, 1)); sv = K(t, (38.8, 0), (39.2, 1))
        koy(sah.root, .78 + 1.6 * (1 - z), -.45, -.35 - .4 * (1 - z), .36 * zp); sah.pose(L=(-.36 - .52 * sv, -.35 + .25 * sv, .35 + 1.15 * sv), R=(.36 + .52 * sv, -.35 + .25 * sv, .35 + 1.15 * sv), Lh='acik', Rh='acik', Lp=(.2, -1, 0), Rp=(-.2, -1, 0), lean=(-.04 * sv, .06 * math.sin(t * 6.2), 0), sq=1 + .07 * zp - .03, head=(-.10 * sv, .08 * math.sin(t * 6.2), -.05), feet=[(-.17 - .10 * zp, 0, .10 * zp), (.17 + .10 * zp, 0, .10 * zp)] if z > .98 else yuru(t * 12), face=dict(open_=.25 + .55 * sv, smile=1.0, brow=.9, look=(-.3 + .3 * sv, 0), squint=.35 * sv, blink=kirp(t) * (1 - sv), wide=.6 * (1 - sv)))
        kalpler(t, 39.3, .1, -.5, 1.9); kalpler(t, 40.6, .1, -.5, 1.9) if t > 40.7 else None
        gr = K(t, (40.8, 0), (41.2, 1)); koy(koyun.root, -.02, -1.35, .10, -2.6 * (1 - yay(t, 40.75, .5))); koyun.pose(agiz=.30, kas=.7, uzgun=.0, goz=.55 * gr, bak=(.3, .5), kafa=(-.12, .14 * math.sin(t * 6), 0), kulak=.1, dis=1); kam((.05, -8.3, 1.9), (.05, 0, 1.6), 45)
    elif t < 45.2:    # 12) kurban: kınalı, fiyonklu koyun
        kln.location = (AX + 40, 1.75, 0); fiy.scale = (1.15,) * 3; kina.scale = (.075, .06, .045); u = K(t, (42.0, 0), (43.6, 1)); an = K(t, (43.0, 0), (43.35, 1)); ph = t * 7; yu = 1 - K(t, (42.9, 0), (43.15, 1)); x = AX - .35 + .35 * K(t, (42, 0), (43.1, 1))
        koy(koyun.root, x, -1.0, .42 - .36 * an); koyun.pose(yurume=ph, tempo=.35 * yu, uzgun=.9 * an + .2, faltasi=1.5 * an, kas=.5 + .8 * an, bak=(.6 * (1 - an), .1), kulak=.75 * an, agiz=.55 * hop(t, 43.45, .5) + .10 * an, boyun=(.06, 0, 0), kafa=(0, .12 * an * math.sin(t * 3), 0), sq=nf(t)); koy(sah.root, x + .95, -.15, .10); sah.pose(L=(-.40, -.50, .34), R=(.40, -.32, .95 + .06 * math.sin(t * 7)), Lh='yumruk', Rh='acik', Rp=(-.2, -1, 0), lean=(.03, 0, .10), bob=.02 * abs(math.sin(ph)), head=(0, .10 * math.sin(t * 5), -.35), feet=yuru(ph, .16) if yu > .05 else AYAK, face=dict(open_=.35, smile=1, brow=.8, look=(-.4, -.3), squint=.3, blink=kirp(t)))
        bpy.context.view_layer.update(); a = sah.body.matrix_world @ Vector((-.40, -.54, .34)); b = koyun.neck.matrix_world @ Vector((.12, -.26, .02)); ip.o.location = (0, 0, 0); ip.set(b, (np.array(a) + np.array(b)) / 2 - V(0, 0, .22), a); kam((AX + .30 - .10 * u, -8.6 + 2.6 * u, 1.72 - .10 * u), (AX + .30 - .10 * u, 0, 1.50 - .24 * u), 46)
    else:             # 13) ders: çerçevede koyun, altta hayvanlar; sonda eşek hastalanır (döngü)
        port.location = (0, 2.50, 3.30); cit.location = (0, 40, 0); koy(koyun.root, 0, 2.95, 0, 2.03); koyun.root.location = (0, 2.36, 2.71); koyun.pose(goz=1 if 47.1 < t < 47.35 else 0, bak=(0, -.1), kas=.4, agiz=.12, kulak=-.1); koyun.root.scale = (.72, .10, .72)
        os_ = K(t, (48.45, 0), (48.6, 1), (48.75, 0)) + K(t, (48.85, 0), (49.0, 1), (49.15, 0)); kc = K(t, (49.15, 0), (49.4, 1)); B1() if t > 48.4 else None
        drc.scale = buz.scale = (1e-4,) * 3
        koy(at.root, -.05, .55, 0); at.pose(bak=(K(t, (48.7, 0), (48.9, -.9), (49.3, -.9), (49.5, .9)), .5 * K(t, (48.3, 1), (48.5, 0)) + .4 * kc), uzgun=.6 * (1 - kc), kas=.4 + .6 * kc, kafa=(K(t, (45.2, -.12), (45.9, .22), (47.9, .22), (48.4, 0)), 0, K(t, (48.7, 0), (49.0, -.35), (49.25, -.35), (49.55, .5))), goz=max(kirp(t), .8 * K(t, (45.6, 0), (45.9, 1), (47.6, 1), (47.9, 0))), kulak=.4 * (1 - kc), sq=nf(t))
        koy(inek.root, 1.12, -.10, -.20); inek.pose(bak=(-.9 * K(t, (48.7, 0), (48.9, 1), (49.3, 1), (49.5, -1)), .1 + .4 * kc), uzgun=.6 * (1 - kc), kas=.4 + .6 * kc, kafa=(K(t, (45.2, -.12), (46.0, .22), (47.9, .22), (48.4, 0)), 0, K(t, (48.75, 0), (49.05, -.4), (49.3, -.4), (49.6, .55))), goz=max(kirp(t, 1), .8 * K(t, (45.7, 0), (46.0, 1), (47.6, 1), (47.9, 0))), sq=nf(t, 1))
        koy(esek.root, -1.12, -.25, .25); esek.pose(bak=(0, .3 * (1 - kc)), uzgun=.6 + .4 * K(t, (48.3, 0), (48.6, 1)), kas=.3, kafa=(K(t, (45.2, -.12), (46.0, .22), (47.9, .22), (48.4, 0)) + .32 * os_, .10 * math.sin(t * 40) * os_, 0), agiz=.8 * os_, goz=max(kirp(t, 2), .8 * K(t, (45.7, 0), (46.0, 1), (47.6, 1), (47.9, 0)), .9 * os_, .35 * kc), kulak=.5 * kc, sq=nf(t, 2) - .05 * os_)
        u = K(t, (45.2, 0), (49.9, 1)); kam((0, -8.2 + .5 * u, 2.0), (0, 0, 1.98), 46)
    for r_, c_ in GRUP: c_.hide_render = r_.location.y > 50
    if not (t >= 45.2): koyun.root.scale = (1, 1, 1)
    if 2.62 <= t < 4.4: kln.location = (AX + 1.55, 1.75, 0)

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
