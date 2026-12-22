import sys, time, json, os; sys.path.insert(0, '/home/claude/demo-3d')
from pix import *
from bpy_extras.object_utils import world_to_camera_view
import wave
FPS = 24; END = 10.95; CUT = [0, 1.98, 5.46, END]
w = wave.open('/home/claude/demo-3d/ses/a.wav'); A_ = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
rms = np.array([np.sqrt(np.mean(A_[max(0, int((i / 48 - .025) * 16000)):int((i / 48 + .03) * 16000)] ** 2)) for i in range(48 * 16)]); rms = np.clip(rms / np.percentile(rms, 92), 0, 1.1)
rms = gaussian_filter(rms, .9)


def M(t): return float(np.interp(t, np.arange(len(rms)) / 48, rms)) ** .8
def K(t, *kf):
    """Yumuşak anahtar kare: (zaman, değer)"""
    ts = [k[0] for k in kf]; vs = [np.asarray(k[1], float) for k in kf]
    if t <= ts[0]: return vs[0]
    for i in range(len(ts) - 1):
        if t <= ts[i + 1]:
            u = (t - ts[i]) / (ts[i + 1] - ts[i]); u = u * u * (3 - 2 * u); return vs[i] + (vs[i + 1] - vs[i]) * u
    return vs[-1]
def pop(t, t0, d=.45):
    """Zıplayarak büyüme 0→1"""
    x = (t - t0) / d
    return 0. if x <= 0 else float(1 - math.exp(-6 * x) * math.cos(11 * x))
def blink(t, *ts): return float(max([0] + [max(0, 1 - abs(t - b) / .085) for b in ts]))


# ------------------------------------------------ ortak malzemeler
def planks(name, c1, c2, sc_=1.1, rough=.38):
    m, nt, b = _new_(name); N = nt.nodes; L = nt.links; tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, math.pi / 2)
    br = N.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = sc_; br.inputs['Color1'].default_value = srgb(c1); br.inputs['Color2'].default_value = srgb(c2); br.inputs['Mortar'].default_value = srgb('#2a170d')
    br.inputs['Mortar Size'].default_value = .004; br.inputs['Brick Width'].default_value = 1.6; br.inputs['Row Height'].default_value = .24
    L.new(tc.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], br.inputs['Vector']); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 3; n.inputs['Detail'].default_value = 6
    m2 = N.new('ShaderNodeMapping'); m2.inputs['Scale'].default_value = (9, .8, 1); L.new(tc.outputs['Object'], m2.inputs[0]); L.new(m2.outputs[0], n.inputs['Vector'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = .5; rp = N.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = (.45, .4, .36, 1); rp.color_ramp.elements[0].position = .3; rp.color_ramp.elements[1].position = .65
    L.new(n.outputs['Fac'], rp.inputs[0]); L.new(br.outputs['Color'], mx.inputs[6]); L.new(rp.outputs[0], mx.inputs[7]); L.new(mx.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough; return m
import pix; _new_ = pix._new


def tiles(name, c, mortar, sc_=3.2):
    m, nt, b = _new_(name); N = nt.nodes; L = nt.links; tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); cx = N.new('ShaderNodeCombineXYZ')
    L.new(tc.outputs['Object'], sx.inputs[0]); L.new(sx.outputs['X'], cx.inputs[0]); L.new(sx.outputs['Z'], cx.inputs[1]); br = N.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = sc_
    br.inputs['Color1'].default_value = srgb(c); br.inputs['Color2'].default_value = srgb(c); br.inputs['Mortar'].default_value = srgb(mortar); br.inputs['Mortar Size'].default_value = .012; br.inputs['Brick Width'].default_value = 1.0; br.inputs['Row Height'].default_value = .42; br.inputs['Mortar Smooth'].default_value = .4
    L.new(cx.outputs[0], br.inputs['Vector']); L.new(br.outputs['Color'], b.inputs['Base Color']); bp = N.new('ShaderNodeBump'); bp.invert = True; bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .03
    L.new(br.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal']); b.inputs['Roughness'].default_value = .18; return m


def glass():
    m = bpy.data.materials.new('cam'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes; lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .22
    a = N.new('ShaderNodeBsdfTransparent'); a.inputs[0].default_value = (.95, .97, .98, 1); g = N.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .04; mx = N.new('ShaderNodeMixShader'); o = N.new('ShaderNodeOutputMaterial')
    nt.links.new(lw.outputs['Fresnel'], mx.inputs[0]); nt.links.new(a.outputs[0], mx.inputs[1]); nt.links.new(g.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0]); return m


def plant(loc, s=1.):
    r = empty('bitki', None, loc); r.scale = (s,) * 3; lathe([(0, 0), (.17, 0), (.23, .34), (.25, .36), (.22, .38), (.19, .33), (0, .33)], mat('saksi', '#d9d0c0', .6), r); g = mat('yaprak', '#3f7a45', .45, sss=.1); rn = np.random.default_rng(3)
    for k in range(15):
        a = k * 2.4; L = .55 + .35 * rn.random(); u = np.linspace(0, 1, 12)[:, None]; w = np.linspace(-1, 1, 5)[None]; wd = .085 * np.sin(np.pi * u ** .8) + .004; x = u * L * .75; z = .33 + L * (u * 1.25 - .75 * u ** 2.2); y = w * wd
        v = np.stack([(x * np.cos(a) - y * np.sin(a)) * np.ones_like(w), x * np.sin(a) + y * np.cos(a), z + .25 * np.abs(y)], -1).reshape(-1, 3); mesh_obj('y', v, [(i * 5 + j, i * 5 + j + 1, (i + 1) * 5 + j + 1, (i + 1) * 5 + j) for i in range(11) for j in range(4)], g, r)


def frame_pic(loc, w_, h_, c1, c2, fr='#e9dfcf'):
    box(loc, (w_, .05, h_), mat('cer', fr, .4), bevel=.012); box((loc[0], loc[1] - .025, loc[2]), (w_ - .1, .02, h_ - .1), mat('r1', c1, .7), bevel=0); sphere((loc[0], loc[1] - .034, loc[2] - .05), (w_ * .24, .006, w_ * .24), mat('r2', c2, .7))


def person_wife(top): return Kisi(dict(fem=True, skin='#f0bfa2', hair='#6b3a20', style='uzun', jaw=.72, nose=.52, nz=.045, eye=.126, ex=.148, zm=-.205, browz=-.012, neck=.68, w=.78, belly=.5, hand=.92, H=1.90, iris='#5a7a3c', browt=.013, lip='#cc3f55', lipw=.75, nosered=.12, blush=.5, top=top, bot=fabric('kot', '#3c4a6b', uv=True), shoe=mat('s', '#f2e6da', .8, sheen=.5)))
def person_man(top, bot, shoe): return Kisi(dict(skin='#e3a27e', hair='#2a1a12', style='kisa', mustache=True, stubble=.32, top=top, bot=bot, shoe=shoe))


# ------------------------------------------------ SAHNE A: salon
def salon():
    world('#3a4a70', .30); box((0, 1.6, 2), (9, .1, 7), mat('duvar', '#2f6a6c', .85, bump=(30, .05, .01)), bevel=0); box((0, 1.52, .16), (9, .06, .32), mat('sup', '#eae0d0', .5)); box((0, -2, -.05), (10, 8, .1), planks('par', '#8a5630', '#744524'), bevel=0)
    box((0, -.75, .012), (3.4, 2.2, .03), fabric('hali', '#e8dcc6', sheen=.8, weave=.7), bevel=.012)
    sf = fabric('kanepe', '#d98a3d', sheen=.55, weave=.35); r = empty('kan')
    box((0, .28, .30), (2.75, 1.15, .36), sf, r, .09); cushion((-.60, .10, .50), (1.22, 1.10, .26), sf, r); cushion((.60, .10, .50), (1.22, 1.10, .26), sf, r)
    for x in (-.62, .62): cushion((x, .60, 1.02), (1.24, .95, .36), sf, r, rot=(math.radians(78), 0, 0))
    for x in (-1.42, 1.42): box((x, .22, .55), (.32, 1.25, .72), sf, r, .14)
    cushion((-1.12, .36, .95), (.55, .55, .22), fabric('kir', '#f3ead8', 'stripe', '#c9403f', 5), None, rot=(math.radians(72), 0, .25)); cushion((1.14, .36, .93), (.52, .52, .22), fabric('kir2', '#27545a'), None, rot=(math.radians(72), 0, -.3))
    frame_pic((-.30, 1.53, 2.95), .62, .80, '#f0c27a', '#c9503f'); frame_pic((.45, 1.53, 3.08), .50, .50, '#e9e2d2', '#2f6a6c'); frame_pic((.46, 1.53, 2.50), .50, .42, '#c9503f', '#f3dcae')
    lathe([(.0, 0), (.20, 0), (.20, .03), (.022, .05), (.018, 2.25), (0, 2.25)], mat('pr', '#b98a45', .25, metal=1), None, (1.28, 1.15, 0)); lathe([(.20, 2.62), (.32, 2.15)], mat('ab', '#ffcf87', .8, emit=3.2), None, (1.28, 1.15, 0)); point((1.28, 1.05, 2.40), 55, '#ffb765', .12)
    plant((-1.32, 1.05, 0), 1.75)
    tb = planks('sehpa', '#6b4226', '#5c371f', 1.6, .3); box((0, -2.35, .36), (2.0, .62, .07), tb, None, .03)
    pc = mat('misir', '#fbe7a8', .7, sss=.3); lathe([(0, .0), (.13, .0), (.24, .20), (.25, .21), (.23, .20), (.12, .02)], mat('kase', '#c9403f', .2, coat=.6), None, (-.45, -2.35, .40)); rn = np.random.default_rng(5)
    for _ in range(60): a = rn.random() * 6.28; q = rn.random() ** .5 * .20; sphere((-.45 + q * math.cos(a), -2.35 + q * math.sin(a), .60 + .07 * rn.random() + .07 * (1 - q / .2)), .034 + .012 * rn.random(), pc, seg=12)
    area((-1.8, -3.6, 3.2), (0, 0, 1.4), 1.8, 210, '#ffe2bd'); area((.4, -3.4, .9), (0, 0, 1.4), 1.6, 60, '#8fb8ff'); area((2.6, .9, 3.2), (.2, 0, 1.6), .9, 130, '#ffb56b'); area((-2.6, .9, 2.8), (-.2, 0, 1.6), .9, 90, '#7fa8ff')
    camera((0, -6.9, 1.95), (0, 0, 1.52), 59, 2.6, (0, -.3, 1.9))
    B = person_wife(fabric('kaz', '#ea6f5f', sheen=.7, weave=.6, uv=True)); A = person_man(fabric('tis', '#33507a', uv=True), fabric('pan', '#4a4540', uv=True), mat('cor', '#c9c4bb', .9)); B.root.location = (-.62, .05, 0); A.root.location = (.60, .05, 0)
    km = empty('kumanda', B.body); box((0, 0, .06), (.075, .035, .26), mat('ku', '#1b1c20', .35), km, .015); sphere((0, -.02, .14), (.016, .008, .016), mat('kb', '#e23b3b', .3), km)

    def anim(t):
        m = M(t); wife = float(K(t, (.40, 0), (.50, 1), (1.50, 1), (1.62, 0))); j = .012 * math.sin(t * 9)
        up = float(K(t, (.25, 0), (.60, 1), (1.45, 1), (1.85, .6)))
        rh = V(.30, -.50, .45) + up * V(.16, -.20, .42); km.location = rh + V(0, -.03, .04); km.rotation_euler = (math.radians(35), 0, .2)
        feet = lambda: [(-.19, -.80, 0), (.19, -.80, 0)]
        B.pose(L=(-.30, -.52, .32), R=rh, Rh='tut', Rp=(-.9, -.4, 0), lean=(.04, 0, .20 * up), bob=-.24 + .008 * math.sin(t * 5), head=(-.04 - .05 * wife * m, .07 * up + j, float(K(t, (0, .25), (.45, .48), (1.5, .48), (1.9, .1)))), feet=feet(), sit=True,
               face=dict(open_=wife * min(1, m * .95), smile=.75, look=(float(K(t, (0, .2), (.4, .75), (1.5, .75), (1.8, 0))), 0), brow=.15 + .45 * up, blink=blink(t, .30, 1.75), squint=.10))
        ex = float(K(t, (1.45, 0), (1.70, 1)))
        A.pose(L=(-.28 - .26 * ex, -.52 + .1 * ex, .30 + .42 * ex), R=(.30 + .26 * ex, -.52 + .1 * ex, .30 + .42 * ex), Lh='rahat' if ex < .5 else 'acik', Rh='rahat' if ex < .5 else 'acik', Lp=(.6, -.6, 0), Rp=(-.6, -.6, 0), lean=(.03, 0, -.06), bob=-.22 + .03 * ex, sq=1 + .03 * ex, head=(-.03 - .06 * m * (1 - wife) - .05 * ex, -.05 - j, float(K(t, (0, -.02), (.42, -.05), (.62, -.48), (1.42, -.48), (1.66, 0)))), feet=feet(), sit=True,
               face=dict(open_=(1 - wife) * min(1, m * .9) + .0, smile=.55 + .45 * ex + .2 * wife, look=(float(K(t, (0, 0), (.42, 0), (.55, -.8), (1.42, -.8), (1.6, 0))), .08), brow=.25 + .9 * float(K(t, (.6, 0), (.8, 1), (1.4, .7), (1.7, 1.1))), blink=blink(t, .50, 1.52), wide=.5 * ex + .25 * wife))
    return anim, [A.root, B.root]


# ------------------------------------------------ SAHNE B: yatak odası
def yatak():
    world('#5a5f86', .35); box((0, 1.8, 2), (9, .1, 7), mat('duvar', '#7fa79a', .85, bump=(30, .05, .01)), bevel=0); box((0, 1.72, .14), (9, .06, .28), mat('sup', '#f1e8da', .5)); box((0, -2, -.05), (10, 8, .1), planks('par', '#a06a3e', '#8a5630'), bevel=0)
    lathe([(0, 0), (1.35, 0), (1.35, .035), (0, .035)], fabric('hali', '#f3e4d3', sheen=.8, weave=.7), None, (0, -.15, .0), 96)
    wh = mat('dolap', '#f3ecdf', .45); br = mat('kulp', '#c79a4b', .25, metal=1)
    box((-1.25, 1.35, 1.45), (1.35, .75, 2.9), wh, None, .03)
    for x in (-1.57, -.93): box((x, .965, 1.48), (.60, .04, 2.66), wh, None, .025); box((x, .945, 2.05), (.42, .02, 1.2), mat('dp', '#e6dccb', .5), None, .02); box((x, .945, .78), (.42, .02, .95), mat('dp', '#e6dccb', .5), None, .02); sphere((x + (.24 if x < -1.2 else -.24), .92, 1.42), .032, br)
    bd = empty('yatak'); wd = planks('ahs', '#8a5630', '#7a4a28', 1.5); box((1.45, 1.62, .85), (1.9, .10, 1.4), wd, bd, .05); box((1.45, .62, .28), (1.8, 1.9, .34), wd, bd, .04); cushion((1.45, .62, .58), (1.82, 1.95, .34), fabric('car', '#fdf6ec', weave=.4), bd, .1); cushion((1.45, .30, .70), (1.92, 1.35, .28), fabric('yor', '#e0764f', 'dot', '#f6c9a8', 3.2), bd, .14)
    cushion((1.15, 1.30, .92), (.78, .55, .26), fabric('yas', '#ffffff'), bd, rot=(.7, 0, .1)); frame_pic((1.05, 1.73, 2.55), .8, .62, '#f6c9a8', '#e0764f')
    lathe([(.0, 3.22), (.05, 3.22), (.34, 2.98), (.33, 2.97), (.04, 3.19)], mat('avize', '#fff0d0', .5, emit=1.3), None, (.35, .6, .35)); point((.35, .6, 3.2), 45, '#ffd49a', .15)
    box((.35, .6, 3.9), (.014, .014, 1.4), mat('ip', '#5a4a3a', .5), bevel=0)
    area((-2.2, -3.6, 3.4), (0, 0, 1.4), 1.8, 250, '#fff0dc'); area((2.6, -2.2, 1.8), (0, 0, 1.3), 1.4, 55, '#ffc7dc'); area((-1.6, 1.0, 3.7), (0, 0, 1.6), 1., 120, '#fff1d8'); area((2.4, 1.1, 3.2), (0, 0, 1.6), .9, 120, '#a8c4ff')
    camera((0, -7.0, 1.65), (0, 0, 1.45), 56, 2.8, (0, -.3, 1.9))
    A = person_man(fabric('tis', '#33507a', uv=True), fabric('pan', '#4a4540', uv=True), mat('cor', '#c9c4bb', .9)); pj = fabric('pj', '#f190b7', 'dot', '#fff5f8', 9.5, uv=True); P = person_man(pj, pj, mat('ter', '#ffffff', .9, sheen=.8)); wt = fabric('by', '#fff6f8', sheen=.4); pajama_trim(P, wt, pj)
    for f in P.feet:
        for sg in (-1, 1): e = sphere((sg * .35, -.45, .95), (.22, .14, .55), mat('kulak', '#f7b9cf', .9, sheen=.8), f); sphere((sg * .35, -1.0, .30), (.10, .06, .12), mat('gz', '#1a1210', .2), f)
        sphere((0, -1.02, .1), (.13, .08, .12), mat('br', '#f190b7', .5), f)
    hm = [mat('kalp', '#ff4f7b', .25, coat=.8, emit=.25), mat('yil', '#ffd24a', .25, coat=.8, emit=.5)]; hv = [star_mesh('kalp'), star_mesh('yil')]; rn = np.random.default_rng(11)
    parts = [(mesh_obj('pr', *hv[k % 2], hm[k % 2]), k * 2.399 + rn.random() * .5, .75 + .75 * rn.random(), .055 + .05 * rn.random(), rn.random() * 6) for k in range(26)]; TS = 4.46

    def anim(t):
        m = M(t); X = P if t >= TS else A; (A if X is P else P).root.location = (0, 40, 0)
        x = float(K(t, (1.98, -1.12), (2.90, 0))); hop = abs(math.sin((t - 1.98) / .97 * math.pi * 3)) * float(K(t, (2.75, 1), (2.98, 0))); ph = math.sin((t - 1.98) / .97 * math.pi * 3)
        crouch = float(K(t, (3.95, 0), (4.22, 1), (4.36, 0))); sp = K(t, (4.20, 0), (4.72, 1)); jump = math.sin(np.clip((t - 4.28) / .44, 0, 1) * math.pi); land = pop(t, 4.70, .5) if t > 4.70 else 1.
        X.root.location = (x, 0, .10 * hop + .42 * jump); rz = float(K(t, (1.98, .75), (2.7, .55), (3.05, 0))) + float(sp) * 4 * math.pi - .35 * crouch; X.root.rotation_euler = (0, 0, rz)
        pr = pop(t, 4.66, .55); wig = math.sin((t - 4.8) * 13) * float(K(t, (4.85, 0), (4.98, 1), (5.4, 1)))
        tk = float(K(t, (3.10, 0), (3.30, 1), (3.90, 1), (4.05, 0)))   # "bir güzel": parmak öpücüğü
        L0 = V(-.50, -.15 - .3 * ph * (t < 2.98), .30 + .12 * hop); R0 = V(.50, -.15 + .3 * ph * (t < 2.98), .30 + .12 * hop); up = float(K(t, (4.18, 0), (4.40, 1), (4.62, 1), (4.72, 0)))
        L_ = L0 + up * V(.12, -.25, .55) + pr * V(-.32, -.10, .62 + .05 * wig); R_ = R0 + up * V(-.12, -.25, .55) + pr * V(.32, -.10, .62 - .05 * wig) + tk * V(-.28, -.42, .68 + .05 * math.sin(t * 16))
        sq = 1 - .16 * crouch + .10 * jump + (.0 if t < 4.70 else .10 * (land - 1)); fx = .17 + .03 * pr
        X.pose(L=L_, R=R_, Lh='acik' if pr > .2 else 'rahat', Rh='acik' if pr > .2 else ('isaret' if tk > .4 else 'rahat'), Lp=(.2, -1, .2), Rp=(-.2 if tk < .4 else -1, -1 if tk < .4 else 0, .2), lean=(.10 * (1 - float(K(t, (2.6, 0), (3.0, 1)))) + .20 * crouch - .06 * pr, .05 * wig, 0), bob=-.20 * crouch + .012 * math.sin(t * 6), sq=sq,
               head=(-.05 * m - .10 * pr + .12 * crouch, .10 * wig + .05 * math.sin(t * 7), -.3 * float(K(t, (1.98, 1), (2.9, 0)))), feet=[(-fx, -.28 * ph * hop, max(0, ph) * .22 * hop - .0), (fx, .28 * ph * hop, max(0, -ph) * .22 * hop)],
               face=dict(open_=min(1, m * .95) * (1 - .5 * crouch), smile=.8 + .25 * pr, brow=.4 + .5 * tk + .5 * pr - .5 * crouch, blink=max(blink(t, 2.5, 3.6, 5.25), .9 * float(K(t, (4.05, 0), (4.2, 1), (4.5, 1), (4.62, 0)))), look=(0, .05), squint=.45 * pr * (t > 4.95), wide=.2))
        for o, a, r, s_, r0 in parts:
            u = (t - 4.44) / (.9 + .3 * (r - .75)); vis = 0 < u < 1; o.hide_render = not vis
            if vis: e = 1 - (1 - u) ** 3; o.location = (math.cos(a) * r * e * 1.05, -.35 + .5 * math.sin(a * 3) * e, 1.55 + math.sin(a) * r * 1.35 * e - .35 * u * u); k = s_ * min(1, u * 9) * (1 - ss(.7, 1, u)) * 1.15; o.scale = (k,) * 3; o.rotation_euler = (.3 * math.sin(r0 + t * 5), r0 * .2 + math.sin(r0 + t * 4) * .4, math.sin(r0 + t * 3))
    return anim, [A.root, P.root, *[p[0] for p in parts]]


# ------------------------------------------------ SAHNE C: mutfak
def swirl():
    v, f = [], []; n = 72; prof = []
    H_ = np.linspace(0, 1, 46); a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    for h in H_:
        lob = 1 + .10 * np.cos(6 * (a + h * 3.4)); st = .5 + .5 * np.cos((h * 3.2 * 2 * np.pi) - a); r = .150 * (1 - h) ** .75 * (.86 + .22 * st) * lob + .001; v.append(np.stack([r * np.cos(a), r * np.sin(a), np.full(n, h * .26)], -1))
    f = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(45) for j in range(n)]; return np.concatenate(v), f


def mutfak():
    world('#6a7894', .40); box((0, 1.6, 2), (9, .1, 7), tiles('fayans', '#eef1e6', '#b9c4b4'), bevel=0); box((0, -1, -.05), (10, 8, .1), mat('z', '#8a7a68', .5), bevel=0)
    gr = mat('dolap', '#3f7f78', .4, coat=.2); br = mat('kulp', '#c79a4b', .25, metal=1); wd = planks('tez', '#b57a45', '#a06a3a', 1.2, .3)
    box((0, 1.25, .5), (5, .7, 1.0), gr, None, .02); box((0, 1.22, 1.03), (5, .8, .07), wd, None, .02)
    box((0, 1.40, 2.62), (3.6, .34, .06), wd, None, .02)
    cs = ('#d9653f', '#f0c27a', '#3f7f78', '#f7efe0', '#c9403f'); rn = np.random.default_rng(2)
    for i, x in enumerate((-1.0, -.72, -.44, .42, .70, 1.0)):
        h_ = .26 + .10 * rn.random(); lathe([(0, 0), (.10, 0), (.115, .03), (.115, h_), (.10, h_ + .02), (0, h_ + .02)], mat('kav', cs[i % 5], .3, coat=.5), None, (x, 1.36, 2.65)); lathe([(0, h_ + .02), (.09, h_ + .02), (.09, h_ + .06), (0, h_ + .065)], br if i % 2 else mat('kp', '#e8d6b8', .6), None, (x, 1.36, 2.65))
    plant((0, 1.36, 2.65), .55); lathe([(0, 0), (.2, 0), (.24, .18), (.21, .40), (.10, .46), (.10, .5), (0, .5)], mat('kett', '#c9403f', .15, coat=.8), None, (-.95, 1.15, 1.07)); box((.98, 1.15, 1.30), (.42, .36, .46), mat('mak', '#2a2c31', .3, coat=.4), None, .05); sphere((.98, .97, 1.40), (.045, .02, .045), mat('isk', '#ff9a3d', .3, emit=4))
    for x in (-.85, .85): lathe([(.0, .20), (.04, .20), (.06, .14), (.20, -.02), (.19, -.02), (.05, .12)], mat('sark', '#e0a040', .3, metal=1), None, (x, -.1, 3.12)); sphere((x, -.1, 3.12), .055, mat('amp', '#ffe2ae', .5, emit=14)); point((x, -.1, 3.02), 26, '#ffc987', .06); box((x, -.1, 4.02), (.012, .012, 1.4), mat('ip', '#222222', .5), bevel=0)
    box((0, -.98, .45), (5, .72, .92), gr, None, .02); box((0, -.98, .95), (5.1, .86, .075), wd, None, .025); top = .988
    area((-2.0, -3.9, 3.3), (0, -.2, 1.6), 1.8, 240, '#fff0dc'); area((2.4, -3.0, 2.0), (0, 0, 1.5), 1.4, 60, '#bcd6ff'); area((-2.3, .9, 3.4), (0, 0, 1.8), .9, 110, '#ffe0b0'); area((2.3, .9, 3.2), (0, 0, 1.8), .9, 130, '#ffd0a0')
    camera((0, -6.2, 2.02), (0, 0, 1.78), 65, 2.8, (0, -.6, 1.9))
    pj = fabric('pj', '#f190b7', 'dot', '#fff5f8', 9.5, uv=True); P = person_man(pj, pj, mat('ter', '#ffffff', .9)); pajama_trim(P, fabric('by', '#fff6f8', sheen=.4), pj)
    gl = glass(); cof = mat('kahve', '#8a5230', .25, sss=.15, coat=.6); mil = mat('sut', '#e2bf97', .3, sss=.2, coat=.4); cr = mat('krema', '#fff6e6', .45, sss=.3); car = mat('karamel', '#b5610f', .12, sss=.2, coat=1); ice = mat('buz', '#e6f4fb', .08, coat=1, sss=.2); sv, sf_ = swirl(); G = []
    for sg in (-1, 1):
        r = empty('bardak', None, (sg * .40, -1.08, top)); gg = lathe([(.0, .0), (.115, .0), (.125, .015), (.165, .50), (.170, .505), (.165, .510)], gl, r); gg.visible_shadow = False; gg.visible_diffuse = False; gg.visible_glossy = False; lq = empty('sivi', r, (0, 0, .032))
        lathe([(0, 0), (.113, 0), (.124, .14), (.128, .20), (.0, .20)], cof, lq); lathe([(0, .195), (.1275, .195), (.140, .37), (0, .375)], mil, lq)
        ic = [box((.055 * math.cos(k * 2.1 + sg), .055 * math.sin(k * 2.1 + sg) - .02, .40 + .02 * k), (.085, .085, .085), ice, r, .014, (k, k * .7, k * 1.3)) for k in range(4)]
        sw = empty('kr', r, (0, 0, .43)); mesh_obj('krema', sv, sf_, cr, sw); u = np.linspace(0, 1, 70); an = u * 2 * np.pi * 3.3; h = .02 + u * .20; rr = .150 * (1 - h / .26) ** .75 * 1.05 + .008
        pth = np.stack([rr * np.cos(an), rr * np.sin(an), h + .006], -1); T = Tube(car, sw, [(0, .011), (1, .008)], n=10, K=70, fold=0, name='sos'); tn = np.gradient(pth, axis=0); tn /= np.linalg.norm(tn, axis=1, keepdims=True); n1 = np.cross(tn, V(0, 0, 1)); n1 /= np.linalg.norm(n1, axis=1, keepdims=True); n2 = np.cross(tn, n1); q = np.linspace(0, 2 * np.pi, 10, endpoint=False)
        rad = .012 * (1 + .35 * np.sin(u * 40))[:, None, None]; set_co(T.o, (pth[:, None] + rad * (np.cos(q)[None, :, None] * n1[:, None] + np.sin(q)[None, :, None] * n2[:, None])).reshape(-1, 3))
        ck = sphere((0, 0, .275), .038, mat('kiraz', '#c4122f', .1, coat=1), sw, seg=24)
        st = empty('pipet', r, (.05 * sg, .03, .36)); st.rotation_euler = (-.10, .22 * sg, 0); pm = fabric('pipet', '#ffffff', 'stripe', '#e8436f', 8, sheen=0, weave=0, rough=.3)
        lathe([(.017, 0), (.017, .52)], pm, st, n=16); G.append((r, lq, ic, sw, T.o, ck, st))
    bt = empty('sise', P.body); lathe([(0, 0), (.075, 0), (.08, .02), (.08, .20), (.06, .25), (.03, .27), (.012, .37), (0, .37)], car, bt); lathe([(.081, .06), (.081, .16)], mat('etk', '#fff3dc', .6), bt); stream = lathe([(.009, 0), (.009, 1)], car, None, n=12)
    hv = star_mesh('yil'); hm = mat('yil', '#ffd24a', .25, coat=.8, emit=.8); stars = [(mesh_obj('pr', *hv, hm), k) for k in range(12)]

    def anim(t):
        m = M(t); x = float(K(t, (5.40, 1.50), (6.22, -.10), (6.60, .02), (6.8, 0))); run = float(K(t, (6.2, 1), (6.5, 0))); st = math.sin((t - 5.46) * 17)
        P.root.location = (x, -.12, .13 + .07 * abs(st) * run); P.root.rotation_euler = (0, 0, -.55 * float(K(t, (5.9, 1), (6.45, 0))))
        two = float(K(t, (7.05, 0), (7.22, 1), (7.60, 1), (7.80, 0))); pour = float(K(t, (7.70, 0), (7.95, 1), (9.15, 1), (9.35, 0))); side = float(K(t, (7.9, -1), (8.35, -1), (8.62, 1), (9.2, 1))); fin = pop(t, 10.32, .5); pt = float(K(t, (9.3, 0), (9.5, 1), (10.15, 1), (10.35, 0)))
        rest = lambda sg: V(sg * .34, -.60, .16); wv = .03 * math.sin(t * 20) * pt
        R_ = rest(1) + two * V(.24, .20, 1.10) + pour * (V(.40 * side, -.62, .80) - rest(1)) + pt * V(.03, -.02, .32 + wv) + fin * V(.30, .20, 1.10); L_ = rest(-1) + pt * V(-.03, -.02, .32 - wv) + fin * V(-.30, .20, 1.10) + run * V(0, .2, .3 * st); R_ = R_ + run * V(0, .2, -.3 * st)
        lean = .10 + .06 * pour - .10 * fin - .08 * two
        P.pose(Ra=.9 * two, L=L_, R=R_, Lh='acik' if (fin > .2 or pt > .3) else 'rahat', Rh='iki' if two > .4 else ('tut' if pour > .15 else ('acik' if (fin > .2 or pt > .3) else 'rahat')), Lp=(.3, -1, .1) if fin > .2 else (.2, -.2, -1), Rp=(0, -1, 0) if two > .4 else ((-1, -.3, 0) if pour > .15 else ((-.3, -1, .1) if fin > .2 else (-.2, -.2, -1))), lean=(lean, .06 * side * pour + .05 * st * run, .10 * side * pour), bob=.012 * math.sin(t * 7) + .03 * fin, sq=1 + .04 * (fin - .5) * (t > 10.3) + .02 * two,
               head=(-.02 - .06 * m + .16 * pour + .05 * pt - .08 * fin - .06 * two, .07 * math.sin(t * 5.5) + .10 * two, .30 * side * pour - .25 * run), feet=[(-.17, 0, 0), (.17, 0, 0)],
               face=dict(open_=min(1, m * .95), smile=.75 + .25 * max(two, fin), brow=.35 + .8 * two + .7 * fin + .4 * pt, blink=blink(t, 6.9, 8.45, 9.40, 10.75), look=(.55 * side * pour - .5 * run, -.75 * pour - .45 * pt), wide=.25 * two + .3 * pt, squint=.25 * pour))
        bt.hide_render = pour < .15
        for o in bt.children: o.hide_render = pour < .15
        sq = float(K(t, (7.95, 0), (8.05, 1), (9.05, 1), (9.15, 0))); bt.location = R_ + V(-.03, -.05, .10); bt.rotation_euler = (math.pi - .30, .0, 0); bpy.context.view_layer.update(); tip = bt.matrix_world @ Vector((0, 0, .37))
        gz = top + .04; on = sq > .3 and abs(abs(side) - 1) < .35; stream.hide_render = not on
        if on: stream.location = (tip.x, tip.y, gz + .1); stream.scale = (1, 1, max(tip.z - gz - .1, .01))
        for i, (r, lq, ic, sw, sos, ck, sp) in enumerate(G):
            t0 = 7.95 if i == 0 else 8.62; lv = float(K(t, (t0, .02), (t0 + .5, 1))); lq.scale = (1 - .02 * (1 - lv),) * 2 + (lv,); [setattr(o, 'hide_render', lv < .06) for o in lq.children]; sh = .05 * math.sin(t * 30) * max(0, 1 - abs(t - (9.45 + .1 * i)) / .2); r.rotation_euler = (0, sh, 0)
            for k, o in enumerate(ic):
                a = 9.26 + .05 * k + .06 * i; u = np.clip((t - a) / .22, 0, 1); o.hide_render = t < a; o.location.z = .40 + .02 * k + (1 - u * u) * 1.5
            a = 9.72 + .14 * i; s_ = pop(t, a); sw.scale = (max(s_, .001) ** .5,) * 2 + (max(s_, .001),); hd = t < a
            for o in sw.children: o.hide_render = hd
            sos.hide_render = t < a + .16; ck.hide_render = t < a + .30
            if t > a + .16: sos.scale = (1.0, 1.0, 1)
            a = 10.12 + .08 * i; u = np.clip((t - a) / .16, 0, 1); sp.location.z = .36 + (1 - u) * 1.3
            for o in sp.children: o.hide_render = t < a
        for o, k in stars:
            u = (t - 10.22 - .02 * k) / .62; vis = 0 < u < 1; o.hide_render = not vis
            if vis: e = 1 - (1 - u) ** 3; a = math.pi * (k % 6) / 5; c = -1 if k < 6 else 1; o.location = (c * .40 + math.cos(a) * .42 * e, -1.12, top + .62 + math.sin(a) * .40 * e); q_ = .045 * min(1, u * 8) * (1 - ss(.65, 1, u)); o.scale = (max(q_, .001),) * 3; o.rotation_euler = (0, u * 3 + k, 0)
    return anim, [P.root, *[g[0] for g in G], *[s_[0] for s_ in stars], stream]


SC = {'A': (salon, 0, CUT[1]), 'B': (yatak, CUT[1], CUT[2]), 'C': (mutfak, CUT[2], END)}


FLOOR = False
def crop(roots, cam, sc):
    """Hareketli nesnelerin kadrajdaki kutusu."""
    pts = []; bpy.context.view_layer.update()
    for r in roots:
        for o in [r, *r.children_recursive]:
            if o.hide_render: continue
            if o.type == 'MESH': n = len(o.data.vertices); a = np.empty(n * 3, np.float32); o.data.vertices.foreach_get('co', a)
            elif o.type == 'CURVES': n = len(o.data.points); a = np.empty(n * 3, np.float32); o.data.position_data.foreach_get('vector', a)
            else: continue
            a = a.reshape(-1, 3)[::max(1, n // 400)]; mw = np.array(o.matrix_world); p = a @ mw[:3, :3].T + mw[:3, 3]; mi = np.array(cam.matrix_world.inverted()); q = p @ mi[:3, :3].T + mi[:3, 3]; z = -q[:, 2]; ok = (z > .1) & (p[:, 1] < 20)
            if ok.any(): h = 36 / cam.data.lens; pts.append(np.stack([.5 + q[ok, 0] / z[ok] / (h * 9 / 16), .5 + q[ok, 1] / z[ok] / h], -1))
    p = np.concatenate(pts); m = .035; lo = .175 if FLOOR else 0; return max(0, p[:, 0].min() - m * 1.6), min(1, p[:, 0].max() + m * 1.6), max(lo, p[:, 1].min() - m * 1.3), min(1, p[:, 1].max() + m)


if __name__ == '__main__':
    name = sys.argv[1]; mode = sys.argv[2]; sc = scene(720, 1280, 100, 9); sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ.get('TH', '2')); fn, t0, t1 = SC[name]; FLOOR = name == 'C'; anim, roots = fn(); cam = sc.camera; out = '/home/claude/demo-3d/kare'; os.makedirs(out, exist_ok=True); sc.cycles.use_adaptive_sampling = False
    if mode == 'prev':
        sc.render.resolution_percentage = int(sys.argv[3]); sc.cycles.samples = int(sys.argv[4])
        for tt in sys.argv[5:]: a = time.time(); anim(float(tt)); sc.render.filepath = f'/tmp/v_{name}_{tt}.png'; bpy.ops.render.render(write_still=True); print('##', name, tt, round(time.time() - a, 1), flush=True)
    elif mode == 'anim':
        sc.render.resolution_percentage = 26; sc.cycles.samples = 5; os.makedirs('/tmp/anm', exist_ok=True)
        for i in range(int(math.ceil(t0 * 8)), int(math.ceil(t1 * 8))): anim(i / 8 + .01); sc.render.filepath = f'/tmp/anm/{name}_{i:03d}.png'; bpy.ops.render.render(write_still=True)
    elif mode == 'taban':
        anim((t0 + t1) / 2); [setattr(o, 'location', Vector((0, 60, 0))) for o in roots]; sc.cycles.samples = 110; sc.render.filepath = f'{out}/taban_{name}.png'; bpy.ops.render.render(write_still=True); print('## taban', name)
    else:
        k, n = int(sys.argv[3]), int(sys.argv[4]); fr = [i for i in range(int(math.ceil(t0 * FPS)), int(math.ceil(t1 * FPS)))]
        for i in (fr[k::n] if len(sys.argv) < 6 else [int(x) for x in sys.argv[5:]]):
            fp = f'{out}/{name}_{i:04d}.png'
            if os.path.exists(fp): continue
            a = time.time(); anim(i / FPS); b = crop(roots, cam, sc); r = sc.render; r.use_border = True; r.use_crop_to_border = False; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = b
            sc.cycles.seed = i; r.film_transparent = False; r.filepath = fp[:-4] + '_x.png'; bpy.ops.render.render(write_still=True); json.dump(b, open(fp[:-4] + '.json', 'w')); os.rename(fp[:-4] + '_x.png', fp); print('##', name, i, [round(float(q), 2) for q in b], round(time.time() - a, 1), flush=True)
