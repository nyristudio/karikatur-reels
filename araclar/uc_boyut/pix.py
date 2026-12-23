"""Pixar-vari 3B karakter kiti (Blender/Cycles, CPU). Yüz -Y yönüne bakar, birim ~ kafa yüksekliği 1."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix, Euler
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter

RNG = np.random.default_rng(7)
V = lambda *a: np.array(a, float)


def srgb(h, a=1):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple([x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [a])


def lin3(h): return np.array(srgb(h)[:3])
def ss(a, b, x):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


# ------------------------------------------------------------- SDF
def ell(p, c, r):
    q = p - V(*c); r = V(*r); k0 = np.linalg.norm(q / r, axis=-1); k1 = np.linalg.norm(q / (r * r), axis=-1)
    return k0 * (k0 - 1) / np.maximum(k1, 1e-9)


def cap(p, a, b, ra, rb=None):
    rb = ra if rb is None else rb; a, b = V(*a), V(*b); ba = b - a
    h = np.clip(((p - a) @ ba) / (ba @ ba), 0, 1)
    return np.linalg.norm(p - a - h[..., None] * ba, axis=-1) - (ra + (rb - ra) * h)


def rbox(p, c, b, r):
    q = np.abs(p - V(*c)) - V(*b) + r
    return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - r


def smin(a, b, k):
    h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)


def smax(a, b, k): return -smin(-a, -b, k)


def sdf_mesh(f, lo, hi, vox):
    lo, hi = V(*lo), V(*hi); n = np.ceil((hi - lo) / vox).astype(int) + 1
    ax = [lo[i] + np.arange(n[i]) * vox for i in range(3)]
    vol = np.empty(n, np.float32)
    for s in range(0, n[0], 16):
        P = np.stack(np.meshgrid(ax[0][s:s + 16], ax[1], ax[2], indexing='ij'), -1)
        vol[s:s + 16] = f(P)
    v, fc, _, _ = marching_cubes(vol, 0.0, spacing=(vox,) * 3)
    return v + lo, fc[:, ::-1]


# ------------------------------------------------------------- bpy yardımcıları
def link(o, parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent is not None: o.parent = parent
    return o


def empty(name, parent=None, loc=(0, 0, 0)):
    o = link(bpy.data.objects.new(name, None), parent); o.location = loc; return o


def mesh_obj(name, v, f, mat, parent=None, smooth=True, uv=None):
    me = bpy.data.meshes.new(name); v = np.asarray(v, float); f = np.asarray(f)
    me.vertices.add(len(v)); me.vertices.foreach_set('co', v.ravel())
    me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.ravel().astype(np.int32))
    me.polygons.add(len(f)); k = f.shape[1]
    me.polygons.foreach_set('loop_start', np.arange(0, f.size, k, dtype=np.int32))
    if uv is not None:
        l = me.uv_layers.new(name='UV'); l.data.foreach_set('uv', np.asarray(uv)[f.ravel()].ravel())
    me.update(calc_edges=True); me.validate()
    me.polygons.foreach_set('use_smooth', np.full(len(me.polygons), smooth))
    o = link(bpy.data.objects.new(name, me), parent)
    if mat: me.materials.append(mat)
    return o


def set_co(o, v):
    o.data.vertices.foreach_set('co', np.asarray(v, float).ravel()); o.data.update()


def sphere(loc, sc, mat, parent=None, rot=(0, 0, 0), seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1)
    o = bpy.context.object; o.location = loc; o.scale = (sc,) * 3 if np.isscalar(sc) else sc; o.rotation_euler = rot
    o.data.materials.append(mat); o.data.polygons.foreach_set('use_smooth', np.ones(len(o.data.polygons), bool))
    if parent is not None: o.parent = parent
    return o


def box(loc, size, mat, parent=None, bevel=.02, rot=(0, 0, 0), seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.location = loc; o.rotation_euler = rot
    o.data.transform(Matrix.Diagonal((*size, 1))); o.data.materials.append(mat)
    if bevel:
        m = o.modifiers.new('b', 'BEVEL'); m.width = bevel; m.segments = seg; m.limit_method = 'NONE'
        o.data.polygons.foreach_set('use_smooth', np.ones(6, bool))
        w = o.modifiers.new('w', 'WEIGHTED_NORMAL')
    if parent is not None: o.parent = parent
    return o


def cushion(loc, size, mat, parent=None, puff=.18, rot=(0, 0, 0)):
    """Şişkin yastık/minder: kenarı yumuşak, ortası dolgun."""
    n = 40; g = np.linspace(-1, 1, n); vs, fs = [], []
    X, Y = np.meshgrid(g, g, indexing='ij'); e = (1 - np.abs(X) ** 4) * (1 - np.abs(Y) ** 4)
    k = 1 - .07 * (np.abs(X * Y) ** 2)
    for sg in (1, -1):
        z = sg * (.5 * e ** .32 * (1 - puff) + puff * .5 * (1 - X ** 2) * (1 - Y ** 2) * 2 * .6)
        vs.append(np.stack([X * .5 * k, Y * .5 * k, z], -1).reshape(-1, 3))
        q = [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)]
        q = np.array(q) if sg > 0 else np.array(q)[:, ::-1]
        fs.append(q + (0 if sg > 0 else n * n))
    v = np.concatenate(vs) * V(*size); f = np.concatenate(fs)
    o = mesh_obj('minder', v, f, mat, parent, uv=np.concatenate([np.stack([X, Y], -1).reshape(-1, 2)] * 2) * .5)
    o.location = loc; o.rotation_euler = rot; m = o.modifiers.new('w', 'WELD'); m.merge_threshold = .002
    return o


def lathe(prof, mat, parent=None, loc=(0, 0, 0), n=64, name='torna'):
    """prof: [(r,z)...] pürüzsüz döndürme."""
    p = np.asarray(prof, float); a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    v = np.stack([np.outer(p[:, 0], np.cos(a)), np.outer(p[:, 0], np.sin(a)), np.repeat(p[:, 1:2], n, 1)], -1).reshape(-1, 3)
    f = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(p) - 1) for j in range(n)]
    o = mesh_obj(name, v, f, mat, parent); o.location = loc; return o


# ------------------------------------------------------------- malzemeler
def _new(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; return m, m.node_tree, m.node_tree.nodes['Principled BSDF']


def _noise_bump(nt, b, scale, strength, dist=.01, detail=3, coord='Object'):
    tc = nt.nodes.new('ShaderNodeTexCoord'); n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale
    n.inputs['Detail'].default_value = detail; bp = nt.nodes.new('ShaderNodeBump')
    bp.inputs['Strength'].default_value = strength; bp.inputs['Distance'].default_value = dist
    nt.links.new(tc.outputs[coord], n.inputs['Vector']); nt.links.new(n.outputs['Fac'], bp.inputs['Height'])
    nt.links.new(bp.outputs['Normal'], b.inputs['Normal']); return n


def mat(name, col, rough=.5, metal=0, sss=0, coat=0, sheen=0, bump=None, trans=0, emit=0, ior=1.5):
    m, nt, b = _new(name); I = b.inputs
    I['Base Color'].default_value = srgb(col); I['Roughness'].default_value = rough; I['Metallic'].default_value = metal
    I['Subsurface Weight'].default_value = sss; I['Subsurface Radius'].default_value = (1, .35, .2); I['Subsurface Scale'].default_value = .04
    I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .08; I['Sheen Weight'].default_value = sheen
    I['Transmission Weight'].default_value = trans; I['IOR'].default_value = ior
    if emit: I['Emission Color'].default_value = srgb(col); I['Emission Strength'].default_value = emit
    if bump: _noise_bump(nt, b, *bump)
    return m


def skin_mat():
    m, nt, b = _new('ten'); a = nt.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'Col'
    nt.links.new(a.outputs['Color'], b.inputs['Base Color'])
    I = b.inputs; I['Subsurface Weight'].default_value = .22; I['Subsurface Radius'].default_value = (1, .35, .18)
    I['Subsurface Scale'].default_value = .05; I['Roughness'].default_value = .46; I['Specular IOR Level'].default_value = .42
    I['Coat Weight'].default_value = .06; I['Coat Roughness'].default_value = .3
    _noise_bump(nt, b, 55, .10, .006, 4); return m


def fabric(name, col, pat=None, pcol='#ffffff', scale=9, sheen=.5, weave=.25, rough=.85, uv=False):
    """Kumaş: ince örgü + isteğe bağlı puantiye/çizgi deseni."""
    m, nt, b = _new(name); I = b.inputs; N = nt.nodes; L = nt.links
    I['Roughness'].default_value = rough; I['Sheen Weight'].default_value = sheen; I['Sheen Roughness'].default_value = .4
    I['Base Color'].default_value = srgb(col); tc = N.new('ShaderNodeTexCoord'); src = tc.outputs['UV' if uv else 'Object']
    if pat == 'dot':
        vo = N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = scale; vo.inputs['Randomness'].default_value = .12
        if uv: vo.voronoi_dimensions = '2D'
        r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .23; r.color_ramp.elements[1].position = .26
        r.color_ramp.elements[0].color = srgb(pcol); r.color_ramp.elements[1].color = srgb(col)
        L.new(src, vo.inputs['Vector']); L.new(vo.outputs['Distance'], r.inputs['Fac']); L.new(r.outputs['Color'], I['Base Color'])
    if pat == 'check':      # kareli (poşu, gömlek)
        ch = N.new('ShaderNodeTexChecker'); ch.inputs['Scale'].default_value = scale; ch.inputs['Color1'].default_value = srgb(col); ch.inputs['Color2'].default_value = srgb(pcol)
        L.new(src, ch.inputs['Vector']); L.new(ch.outputs['Color'], I['Base Color'])
    if pat == 'stripe':
        w = N.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value = scale; w.bands_direction = 'X'
        r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .78; r.color_ramp.elements[1].position = .84
        r.color_ramp.elements[0].color = srgb(col); r.color_ramp.elements[1].color = srgb(pcol)
        L.new(src, w.inputs['Vector']); L.new(w.outputs['Fac'], r.inputs['Fac']); L.new(r.outputs['Color'], I['Base Color'])
    n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 5; n1.inputs['Detail'].default_value = 2
    n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 90; n2.inputs['Detail'].default_value = 1
    ad = N.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = .12
    L.new(src, n1.inputs['Vector']); L.new(src, n2.inputs['Vector'])
    L.new(n2.outputs['Fac'], ad.inputs[0]); L.new(n1.outputs['Fac'], ad.inputs[2])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = weave; bp.inputs['Distance'].default_value = .05
    L.new(ad.outputs[0], bp.inputs['Height']); L.new(bp.outputs['Normal'], I['Normal']); return m


def eye_mat(iris='#6b3d1e'):
    m, nt, b = _new('goz'); N = nt.nodes; L = nt.links; tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ')
    L.new(tc.outputs['Object'], sx.inputs[0]); cm = N.new('ShaderNodeCombineXYZ'); L.new(sx.outputs['X'], cm.inputs[0]); L.new(sx.outputs['Z'], cm.inputs[2])
    ln = N.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; L.new(cm.outputs[0], ln.inputs[0])
    r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = 0; e[0].color = (.004, .003, .003, 1); e[1].position = .27; e[1].color = (.004, .003, .003, 1)
    ic = lin3(iris)
    for p, c in ((.30, ic * .75), (.46, ic * 1.9), (.57, ic * .8), (.61, ic * .12), (.645, lin3('#f3ece6')), (1, lin3('#efe0d8'))):
        x = e.new(p); x.color = (*np.clip(c, 0, 1), 1)
    L.new(ln.outputs['Value'], r.inputs['Fac']); L.new(r.outputs['Color'], b.inputs['Base Color'])
    I = b.inputs; I['Roughness'].default_value = .25; I['Coat Weight'].default_value = 1; I['Coat Roughness'].default_value = .02; I['Coat IOR'].default_value = 1.6
    return m


def hair_mat(col, name='sac', rough=.32):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    h = nt.nodes.new('ShaderNodeBsdfHairPrincipled'); h.parametrization = 'COLOR'; h.inputs['Color'].default_value = srgb(col)
    h.inputs['Roughness'].default_value = rough; h.inputs['Radial Roughness'].default_value = .4; h.inputs['Random Roughness'].default_value = .3
    o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(h.outputs[0], o.inputs['Surface']); return m


# ------------------------------------------------------------- saç telleri
def strands(name, P, rad, mat_, parent=None):
    """P: (N,K,3). rad: kök yarıçapı."""
    N, K, _ = P.shape; c = bpy.data.hair_curves.new(name); c.add_curves([K] * N)
    c.position_data.foreach_set('vector', P.astype(np.float32).ravel())
    a = c.attributes.new('radius', 'FLOAT', 'POINT') if 'radius' not in c.attributes else c.attributes['radius']
    t = np.linspace(0, 1, K); a.data.foreach_set('value', np.tile(rad * (1 - .8 * t ** 2.5), N).astype(np.float32))
    c.materials.append(mat_); return link(bpy.data.objects.new(name, c), parent)


def set_strands(o, P):
    o.data.position_data.foreach_set('vector', P.astype(np.float32).ravel()); o.data.update_tag()


# ------------------------------------------------------------- süpürme tüp (kol/bacak)
class Tube:
    def __init__(s, mat_, parent, prof, n=36, K=44, fold=.012, name='tup'):
        s.n, s.K, s.prof, s.fold = n, K, prof, fold
        f = [(i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n) for i in range(K - 1) for j in range(n)]
        s.o = mesh_obj(name, np.random.rand(n * K, 3), f, mat_, parent)
        L = [(j + dj, i + di) for i in range(K - 1) for j in range(n) for di, dj in ((0, 0), (1, 0), (1, 1), (0, 1))]
        s.o.data.uv_layers.new(name='UV').data.foreach_set('uv', (np.array(L, float) * V(.72 / n, .9 / K) + V(.13, .21)).ravel())

    def set(s, a, m, b):
        a, m, b = V(*a), V(*m), V(*b); t = np.linspace(0, 1, s.K)[:, None]
        # köşesi yuvarlatılmış iki parça: bezier ile kırık çizgi karışımı
        bz = (1 - t) ** 2 * a + 2 * t * (1 - t) * (2 * m - (a + b) / 2) + t ** 2 * b
        ln = np.where(t < .5, a + (m - a) * 2 * t, m + (b - m) * (2 * t - 1)); c = .55 * bz + .45 * ln
        c = gaussian_filter(c, (2.2, 0), mode='nearest'); c[0], c[-1] = a, b
        T = np.gradient(c, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True)
        up = np.cross(m - a, b - m); up = up / np.linalg.norm(up) if np.linalg.norm(up) > 1e-3 else V(0, 1, 0)
        N1 = np.cross(T, up); N1 /= np.linalg.norm(N1, axis=1, keepdims=True); N2 = np.cross(T, N1)
        an = np.linspace(0, 2 * np.pi, s.n, endpoint=False); u = np.linspace(0, 1, s.K); r = np.interp(u, *zip(*s.prof))
        bend = 1 - np.clip(((m - a) @ (b - m)) / (np.linalg.norm(m - a) * np.linalg.norm(b - m) + 1e-6), -1, 1)
        w = np.exp(-((u - .5) / .16) ** 2)[:, None]; w2 = np.exp(-((u - .93) / .06) ** 2)[:, None]
        rr = r[:, None] + s.fold * (w * min(bend, 1.2) * np.sin(u[:, None] * 62 + 1.2 * np.cos(an)) * (.6 - .6 * np.cos(an)) + .5 * w2 * np.sin(u[:, None] * 95 + np.sin(an)))
        v = c[:, None] + rr[..., None] * (np.cos(an)[None, :, None] * N1[:, None] + np.sin(an)[None, :, None] * N2[:, None])
        set_co(s.o, v.reshape(-1, 3)); return T[-1]


# ------------------------------------------------------------- eller
def _hand_sdf(p, curl, spread, thumb):
    d = ell(p, (0, 0, .10), (.088, .050, .105))
    for i, (x, L, r) in enumerate(((-.062, .125, .029), (-.021, .142, .031), (.021, .135, .030), (.060, .105, .027))):
        a = V(x, 0, .175 - abs(x) * .25); sp = x * spread * 6
        cu = curl[i] if isinstance(curl, tuple) else curl; c1, c2 = cu * 1.1, cu * 2.3
        b = a + L * .5 * V(math.sin(sp), -math.sin(c1), math.cos(c1)); c = b + L * .5 * V(math.sin(sp), -math.sin(c2), math.cos(c2))
        d = smin(d, smin(cap(p, a, b, r * 1.05, r), cap(p, b, c, r, r * .9), .008), .022)
    a = V(-.062, -.01, .06); b = a + V(-.075 * (1 - thumb), -.045 * thumb - .01, .055 + .02 * thumb); c = b + V(-.02 * (1 - 2.4 * thumb), -.035 * thumb, .06)
    d = smin(d, smin(cap(p, a, b, .038, .034), cap(p, b, c, .034, .028), .01), .03)
    return smin(d, cap(p, (0, 0, -.06), (0, 0, .05), .052), .04)


POSES = {'acik': (.12, 1.0, 0.0), 'rahat': (.45, .35, .35), 'tut': (.78, .1, .85), 'yumruk': (1.25, 0, 1.0), 'iki': ((.05, .05, 1.25, 1.25), 1.4, 1.0), 'isaret': ((.05, 1.2, 1.25, 1.25), 0, 1.0)}
_HM = {}


def hand_mesh(pose, side):
    if (pose, side) not in _HM:
        v, f = sdf_mesh(lambda P: _hand_sdf(P, *POSES[pose]), (-.24, -.22, -.09), (.17, .12, .36), .0075)
        if side < 0: v = v * V(-1, 1, 1); f = f[:, ::-1]
        _HM[pose, side] = v, f
    return _HM[pose, side]


# ------------------------------------------------------------- KAFA
class Head:
    def __init__(s, parent, cfg):
        s.cfg = c = cfg; s.root = empty('kafa', parent); fem = c.get('fem', False); s.fem = fem
        j = c.get('jaw', 1.0); ns = c.get('nose', 1.0); s.zm = c.get('zm', -.235); s.ey = c.get('eye', .108); s.ex = c.get('ex', .15); s.eyec = V(s.ex, -.292, .085)

        def f(p):
            q = p.copy(); q[..., 0] = np.abs(q[..., 0])
            d = ell(q, (0, .04, .13), (.405, .425, .40)); d = smin(d, ell(q, (0, -.03, -.17), (.35 * j, .35, .29)), .17)
            d = smin(d, ell(q, (.19 * j, -.215, -.115), (.155, .15, .135)), .12)
            d = smin(d, ell(q, (0, -.29, -.375), (.13 * j, .10, .08)), .10)
            d = smin(d, ell(q, (0, -.33, .225), (.24, .09, .05)), .10)                                    # kaş kemeri
            d = smax(d, -ell(q, s.eyec + V(0, -.05, .005), (s.ey * 1.03, s.ey * .80, s.ey * 1.00)), .06)      # göz çukuru
            zo = c.get('nz', 0.); nz = smin(ell(q, (0, -.455 + .5 * zo, -.045 + zo), (.092 * ns, .105 * ns, .080 * ns)), cap(q, (0, -.36, .10), (0, -.45 + .5 * zo, -.03 + zo), .035 * ns, .055 * ns), .06)
            nz = smin(nz, ell(q, (.062 * ns, -.415 + .5 * zo, -.062 + zo), (.045 * ns, .05 * ns, .042 * ns)), .025); d = smin(d, nz, .045)
            e = ell(q, (.415, .05, -.01), (.05, .095, .125)); e = smax(e, -ell(q, (.455, .015, .005), (.032, .06, .085)), .02)
            d = smin(d, e, .035); return smin(d, cap(q, (0, .07, -.35), (0, .05, -.70), .165 * c.get('neck', 1), .150 * c.get('neck', 1)), .09)
        s.sdf = f
        s.v, s.f = sdf_mesh(f, (-.54, -.62, -.74), (.54, .52, .58), .0085)
        import bmesh
        me = bpy.data.meshes.new('x'); me.from_pydata(s.v.tolist(), [], s.f.tolist()); bm = bmesh.new(); bm.from_mesh(me)
        for _ in range(2):
            z0 = s.zm; ok = lambda c: abs(c.x) < .23 and c.y < -.2 and z0 - .19 < c.z < z0 + .07
            bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if ok(e.verts[0].co) and ok(e.verts[1].co)], cuts=1, use_grid_fill=True)
            bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 3])
        s.v = np.array([v.co[:] for v in bm.verts]); s.f = np.array([[v.index for v in f.verts] for f in bm.faces]); bm.free()
        s.mat = skin_mat(); s.o = mesh_obj('yuz', s.v, s.f, s.mat, s.root); s.n0 = s.normals(s.v)
        s.col_attr = s.o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
        s.front = s.v[:, 1] < -.02; s.em = eye_mat(c.get('iris', '#6b3d1e'))
        s.eyes, s.lids, s.lash = [], [], []; ink = mat('kirpik', '#17100d', .5)
        for sg in (-1, 1):
            r = empty('goz', s.root, (sg * s.ex, s.eyec[1], s.eyec[2])); e = sphere((0, 0, 0), s.ey, s.em, r, seg=64); s.eyes.append(e)
            L = [s._lid(r) for _ in range(2)]; s.lids.append(L)
            s.lash.append(Tube(ink, r, [(0, .003), (.12, .0085 if fem else .005), (.6, .011 if fem else .006), (1, .003)], n=10, K=40, fold=0, name='kirpik'))
        dis = mat('dis', '#fbf6ea', .18, sss=.1, coat=.5); dil = mat('dil', '#d9566a', .35, sss=.3)
        a = np.linspace(-1, 1, 41); sec = [(0, 0), (.004, -.5), (0, -1), (-.03, -1), (-.03, 0)]
        vv = [(x, y, z) for x in a for (y, z) in sec]; k = len(sec); s.tv = V(*vv).reshape(-1, 3) if False else np.array(vv, float)
        ff = [(i * k + m, i * k + (m + 1) % k, (i + 1) * k + (m + 1) % k, (i + 1) * k + m) for i in range(40) for m in range(k)]
        s.teeth = mesh_obj('dis', s.tv, ff, dis, s.root); s.tongue = sphere((0, 0, 0), .05, dil, s.root)
        s._hair(); s.pose()

    def normals(s, v):
        e = .004; g = [s.sdf(v + V(*d) * e) - s.sdf(v - V(*d) * e) for d in np.eye(3)]
        g = np.stack(g, -1); return g / np.linalg.norm(g, axis=-1, keepdims=True)

    def _lid(s, r, n=40, m=14):
        f = [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(m - 1) for j in range(n - 1)]
        o = mesh_obj('kapak', np.random.rand(n * m, 3), f, s.mat, r); c = o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
        k = lin3(s.cfg['skin']) * (V(.98, .95, .93) if not s.fem else V(.97, .84, .82))
        c.data.foreach_set('color', np.tile([*k, 1], n * m).astype(np.float32)); return o

    def _lidpts(s, edge, back, n=40, m=14, tilt=0.):
        th = np.linspace(.10, math.pi - .10, n)[None]; w = np.linspace(0, 1, m)[:, None]
        ed = edge * np.sin(th) ** .55 + tilt * np.cos(th); ph = ed + (back - ed) * w
        R = s.ey * (1.075 + .05 * np.exp(-(w / .10) ** 2) - .03 * w); R = np.broadcast_to(R, ph.shape)
        return np.stack([R * np.cos(th) * np.ones_like(ph), -R * np.sin(th) * np.cos(ph), R * np.sin(th) * np.sin(ph)], -1)

    # ---- mimik: köklere ve yüze aynı alan uygulanır
    def warp(s, p, open_, smile, brow=0., puff=0.):
        x, y, z = p[:, 0], p[:, 1], p[:, 2]; ax = np.abs(x); fr = ss(.05, -.15, y); q = p.copy(); W = (.112 if s.fem else .135) + .040 * smile - .03 * open_; s.W = W
        g = lambda cx, cz, sx, sz: np.exp(-((ax - cx) / sx) ** 2 - ((z - cz) / sz) ** 2) * fr
        c = g(W + .02, s.zm + .01, .075, .075); q[:, 0] += np.sign(x) * c * .028 * smile; q[:, 2] += c * .045 * smile
        ck = g(.225, -.09, .095, .085); q[:, 2] += ck * .030 * smile; q[:, 1] -= ck * (.038 * smile + .05 * puff); q[:, 0] += np.sign(x) * ck * .015 * smile
        jw = ss(s.zm + .01, s.zm - .10, z) * ss(.12, -.12, y) * ss(-.62, -.46, z); q[:, 2] -= jw * open_ * .085; q[:, 1] += jw * open_ * .02
        br = g(.15, .235, .16, .07); q[:, 2] += br * .035 * brow; return q

    def pose(s, open_=0., smile=.4, blink=0., look=(0, 0), brow=0., angry=0., wide=0., squint=0., puff=0.):
        c = s.cfg; v = s.v; q = s.warp(v, open_, smile, brow, puff); W = s.W; x, z = q[:, 0], q[:, 2]; u = np.clip(np.abs(x) / W, 0, 1.4)
        curve = .055 * smile * u ** 2; zu = s.zm + curve - .008 * smile; hgt = open_ * (.125 if s.fem else .155) * np.sqrt(np.clip(1 - u ** 2.4, 0, 1)); zl = zu - hgt
        d_in = np.minimum(np.minimum(zu - z, z - zl), (W - np.abs(x)) * .8); fr = s.front & (v[:, 1] < -.12) & (np.abs(x) < W * 1.5)
        inside = np.where(fr, ss(-.002, .013, d_in), 0) * (open_ > .03); q[:, 1] += inside * .19
        zc = np.where(z > (zu + zl) / 2, zu, zl); dl = np.where(np.abs(x) < W * 1.12, np.abs(z - zc), 1)
        lip = np.where(fr, np.exp(-(dl / .028) ** 2) * ss(1.12, .8, u), 0) * (1 - inside)
        q[:, 1] -= lip * (.016 if s.fem else .012)
        cr = np.where(fr, np.exp(-((z - zu) / .0075) ** 2) * ss(1.1, .95, u), 0) * (1 - ss(.03, .1, open_)); q[:, 1] += cr * .022
        dim = np.where(fr, np.exp(-((np.abs(x) - W * 1.08) / .018) ** 2 - ((z - zu) / .03) ** 2), 0) * smile; q[:, 1] += dim * .016
        set_co(s.o, q)
        sk = lin3(c['skin']); red = lin3(c.get('red', '#d9654f')); C = np.tile(sk, (len(v), 1)); X = np.abs(v[:, 0])
        k = np.exp(-((X - .23) / .10) ** 2 - ((v[:, 2] + .09) / .085) ** 2) * (v[:, 1] < 0) * c.get('blush', .4); C += (red - C) * k[:, None]
        k = np.exp(-(v[:, 0] / .10) ** 2 - ((v[:, 2] + .05) / .08) ** 2) * ss(-.36, -.46, v[:, 1]) * c.get('nosered', .4); C += (red - C) * k[:, None]
        k = ss(.38, .44, X) * ss(.1, .0, np.abs(v[:, 2]) - .1) * .35; C += (red - C) * k[:, None]
        if c.get('stubble'):
            k = ss(-.10, -.22, v[:, 2] - .10 * (X / .3) ** 2) * ss(.12, .02, v[:, 1]) * ss(-.60, -.48, v[:, 2]) * c['stubble']; C += (lin3('#8c6a5c') - C) * k[:, None]
        C += (lin3(c.get('lip', '#b8604f')) - C) * (lip * c.get('lipw', .55))[:, None]
        C += (lin3('#3a0d12') - C) * (np.maximum(ss(.15, .7, inside), cr * .75))[:, None]
        s.col_attr.data.foreach_set('color', np.concatenate([C, np.ones((len(C), 1))], 1).astype(np.float32).ravel())
        # diş, dil
        t = s.tv; hx = t[:, 0] * W * .80; ys = -.375 + .9 * hx ** 2; h = min(.052, .155 * open_ * .5 + .012)
        set_co(s.teeth, np.stack([hx, ys + .045 + t[:, 1] * -1, s.zm - .002 + .055 * smile * (hx / W) ** 2 + t[:, 2] * h], -1)); s.teeth.hide_render = open_ < .10
        s.tongue.location = (0, -.285, s.zm - .135 * open_ - .012); s.tongue.scale = (W * .62, .085, .038); s.tongue.hide_render = open_ < .18
        # göz + kapak
        for i, sg in enumerate((-1, 1)):
            s.eyes[i].rotation_euler = (look[1] * -.55, 0, look[0] * .55); s.eyes[i].scale = (s.ey,) * 3
            up = .62 + .28 * wide - .55 * squint - .12 * angry; up = up + (-.42 - up) * blink; lo = -.72 - .15 * wide + .30 * squint + .16 * smile; lo = lo + (-.46 - lo) * blink
            tl = sg * (-.16 * angry + .10 * c.get('sadlid', 0)); up += look[1] * .18 * (1 - blink)
            U = s._lidpts(up, 1.75, tilt=tl); D = s._lidpts(lo, -1.6); set_co(s.lids[i][0], U.reshape(-1, 3)); set_co(s.lids[i][1], D[:, ::-1].reshape(-1, 3))
            T = s.lash[i]; path = U[0] * 1.012; path = path[np.linspace(0, 39, T.K).astype(int)]; an = np.linspace(0, 2 * np.pi, T.n, endpoint=False)
            tn = np.gradient(path, axis=0); tn /= np.linalg.norm(tn, axis=1, keepdims=True); n1 = path / np.linalg.norm(path, axis=1, keepdims=True); n2 = np.cross(tn, n1)
            if s.fem: path = path + n1 * (np.linspace(0, 1, T.K) if sg > 0 else np.linspace(1, 0, T.K))[:, None][::-1] ** 5 * .02
            rr = np.interp(np.linspace(0, 1, T.K), *zip(*T.prof))[:, None, None] * (1.25 if s.fem else 1)
            set_co(T.o, (path[:, None] + rr * (np.cos(an)[None, :, None] * n1[:, None] + np.sin(an)[None, :, None] * n2[:, None])).reshape(-1, 3))
        # kaş, bıyık
        B = s.brow0.copy(); X = np.abs(B[..., 0]); B[..., 2] += .055 * brow + angry * (-.075 * ss(.22, .04, X) + .02 * ss(.12, .24, X)); B[..., 1] += .012 * brow; set_strands(s.brow, B)
        if s.mus is not None:
            N, K, _ = s.mus0.shape; R = s.mus0[:, 0]; Rw = s.warp(R, open_, smile, 0, puff) - R; m = s.mus0 + Rw[:, None]
            m[..., 2] += .05 * smile * (np.abs(m[..., 0]) / .2) ** 2; set_strands(s.mus, m)

    def _project(s, p, off):
        for _ in range(3):
            d = s.sdf(p); n = s.normals(p); p = p + n * np.maximum(off - d, 0)[:, None]
        return p

    def _hair(s):
        c = s.cfg; hm = hair_mat(c['hair']); r = RNG; v, n = s.v, s.n0
        # kaş
        M = 520; t = r.random(M * 2); sg = np.repeat([-1, 1], M); th = c.get('browt', .026)
        x = .055 + .20 * t; z = .232 + c.get('browz', 0) + .045 * np.sin(t * 2.4) - .02 * t + (r.random(M * 2) - .5) * th * 2 * (1 - .65 * t); p = np.stack([sg * x, np.full(M * 2, -.6), z], -1)
        for _ in range(12): p[:, 1] += s.sdf(p) * .9
        dr = np.stack([sg * 1.0, np.full(M * 2, -.22), .30 - .75 * t + (r.random(M * 2) - .5) * .4], -1); K = 5
        P = np.stack([p + dr * L * .075 + V(0, .10, 0) * L ** 2 * .3 * 0 for L in np.linspace(0, 1, K)], 1)
        P = np.stack([s._project(P[:, k], .004 + .007 * (k > 0)) for k in range(K)], 1); s.brow0 = P; s.brow = strands('kas', P, .0042, hm, s.root)
        # bıyık
        s.mus = None
        if c.get('mustache'):
            M = 2600; sg = np.where(r.random(M) < .5, -1, 1); t = r.random(M) ** .8; x = .004 + .150 * t; z = -.125 - .038 * t ** 2 + (r.random(M) - .5) * .058 * (1 - .45 * t)
            p = np.stack([sg * x, np.full(M, -.62), z], -1)
            for _ in range(12): p[:, 1] += s.sdf(p) * .9
            K = 7; dr = np.stack([sg * (.55 + .7 * t), -.55 + .25 * t, -.75 + .35 * t], -1) + (r.random((M, 3)) - .5) * .28; Ln = .085 + .045 * t + .02 * r.random(M); pts = [p]
            for k in range(1, K):
                dr = dr + V(0, .16, -.05) + np.stack([sg * .12, 0 * t, .13 * t], -1); dr /= np.linalg.norm(dr, axis=1, keepdims=True); pts.append(s._project(pts[-1] + dr * (Ln / (K - 1))[:, None], .010 + .012 * r.random(M)))
            s.mus0 = np.stack(pts, 1); s.mus = strands('biyik', s.mus0, .0040, hm, s.root)
        # saç
        X = np.abs(v[:, 0])
        if c['style'] == 'kisa':
            line = .335 - .10 * ss(.16, .30, X) + .05 * ss(.10, .0, X); sc = (v[:, 2] > line - ss(-.20, .06, v[:, 1]) * .42 - ss(.05, .3, v[:, 1]) * .16) & (n[:, 1] > -.96) & ~((X > .365) & (np.abs(v[:, 2] - 0) < .16) & (np.abs(v[:, 1] - .05) < .13))
            idx = r.choice(np.flatnonzero(sc), 15000); p = v[idx] + (r.random((15000, 3)) - .5) * .006; nn = n[idx]; top = ss(.22, .46, p[:, 2])
            comb = np.stack([.75 + 0 * top, -.15 + .3 * (1 - top), .15 * top - .7 * (1 - top)], -1); comb[:, 0] = np.where(top > .3, .85, np.sign(p[:, 0]) * .1); comb += (r.random((15000, 3)) - .5) * .35
            clump = np.sin(p[:, 0] * 38 + 3 * np.sin(p[:, 1] * 21)) * np.sin(p[:, 1] * 33 + 2 * np.sin(p[:, 0] * 17)); L = .045 + .135 * top * (1 + .25 * clump) + .02 * r.random(15000); K = 7; pts = [p]; d = nn * (.9 + .6 * top[:, None]) + comb * .55
            for k in range(1, K):
                d = d + comb * .45 + V(0, 0, -.10) - nn * .10; d /= np.linalg.norm(d, axis=1, keepdims=True); pts.append(s._project(pts[-1] + d * (L / (K - 1))[:, None], .012 + .01 * k / K))
            strands('sac', np.stack(pts, 1), .0036, hm, s.root)
            s.v0dark = sc
        else:
            line = .33 - .07 * ss(.12, .30, X); sc = (v[:, 2] > line - ss(-.24, .02, v[:, 1]) * .55 - ss(.05, .3, v[:, 1]) * .16)
            N = 15000; idx = r.choice(np.flatnonzero(sc), N); p = v[idx] + (r.random((N, 3)) - .5) * .006; part = -.10; side = np.where(p[:, 0] > part, 1, -1); K = 26; L = (1.02 + .10 * r.random(N)) * c.get('len', 1); step = L / (K - 1)
            vol = .020 + .075 * r.random(N) ** .8; ph = np.floor((np.arctan2(p[:, 1], p[:, 0]) + 4) * 9 + p[:, 2] * 4); w0 = r.random(400)[ph.astype(int) % 400] * 6.28; pts = [p]; d = n[idx] * .7 + np.stack([side * .7, 0 * step, .25 + 0 * step], -1)
            for k in range(1, K):
                q = pts[-1]; low = ss(.05, -.45, q[:, 2]); wv = np.stack([np.cos(w0 + k * .62), np.sin(w0 + k * .62), 0 * w0], -1) * (.10 + .42 * low)[:, None]
                hold = np.stack([side * .06 - q[:, 0] * .35 * low, ss(-.15, -.35, q[:, 1]) * 1.1 + .12, 0 * w0], -1)
                d = d * .62 + (V(0, 0, -.62) + hold + np.stack([side * .30 * ss(.25, .45, q[:, 2]), .10 * ss(.2, .45, q[:, 2]), 0 * w0], -1) + wv * .55); d /= np.linalg.norm(d, axis=1, keepdims=True)
                q = q + d * step[:, None]; q = s._project(q, vol * ss(0, 6, k) + .008); pts.append(q)
            strands('sac', np.stack(pts, 1), .0042, hm, s.root)


# ------------------------------------------------------------- KARAKTER
class Kisi:
    """Kök: ayak ortası. Gövde boyun kökü z=H."""
    def __init__(s, cfg):
        s.cfg = cfg; s.root = empty('kisi'); s.H = cfg.get('H', 1.98); s.body = empty('govde', s.root, (0, 0, .78)); fem = cfg.get('fem')
        s.clothes = {}; h = s.H - .78; s.h = h; w = cfg.get('w', 1.0); b = cfg.get('belly', 1.0)

        def tors(p):
            q = p.copy(); q[..., 0] = np.abs(q[..., 0]); z = q[..., 2]; d = ell(q, (0, .01, h - .33), (.325 * w, .245, .33))
            d = smin(d, ell(q, (0, -.02 - .05 * b, h - .74), (.37 * w * (.6 + .4 * b), .30 * (.66 + .34 * b), .42)), .16)
            d = smin(d, cap(q, (0, .02, h - .11), (.30 * w, .02, h - .21), .10, .125), .10)
            if fem: d = smin(d, ell(q, (0, -.13, h - .42), (.24, .14, .13)), .12)
            d = smin(d, ell(q, (0, -.02, h - 1.10), (.42 * w * (1.08 if fem else 1), .335, .42)), .14); d = smax(d, -(z - (h - 1.19)), .025)
            an = np.arctan2(q[..., 1], q[..., 0]); fold = .010 * np.sin(an * 11 + 2 * np.sin(z * 5)) * ss(h - .75, h - 1.15, z) + .006 * np.sin((q[..., 0] * 1.2 - z) * 30) * ss(.18, .34, q[..., 0]) * ss(h - .55, h - .3, z)
            return d + fold
        s.tsdf = tors; tv, tf = sdf_mesh(tors, (-.62, -.52, h - 1.25), (.62, .45, h + .1), .014)
        s.tm = mesh_obj('govde', tv, tf, None, s.body, uv=np.stack([(np.arctan2(tv[:, 0], -tv[:, 1])) * .34, tv[:, 2]], -1)); s.tm.data.materials.append(cfg['top'])
        s.sh = V(.335 * w, .02, h - .20); s.arms = [Tube(cfg['top'], s.body, [(0, .02), (.03, .10), (.09, .128), (.3, .112), (.55, .102), (.88, .100), (.955, .112), (.985, .108), (1, .06)], name='kol') for _ in (0, 1)]
        s.legs = [Tube(cfg['bot'], s.root, [(0, .02), (.05, .185), (.4, .155), (.9, .140), (.96, .155), (.985, .15), (1, .09)], name='bacak') for _ in (0, 1)]
        s.head = Head(s.body, cfg); s.sk = s.head.mat; s.hands = []
        for sg in (-1, 1):
            D = {}
            for p in POSES:
                v, f = hand_mesh(p, sg); o = mesh_obj('el', v, f, s.sk, s.body); a = o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
                C = np.tile(lin3(cfg['skin']), (len(v), 1)); k = ss(.2, .3, v[:, 2]) * .3; C += (lin3(cfg.get('red', '#d9654f')) - C) * k[:, None]
                a.data.foreach_set('color', np.concatenate([C, np.ones((len(C), 1))], 1).astype(np.float32).ravel()); hs = cfg.get('hand', 1.12); o.scale = (hs,) * 3; D[p] = o
            s.hands.append(D)
        s.feet = [sphere((0, 0, 0), (.115, .20, .085), cfg['shoe'], s.root) for _ in (0, 1)]

    def surf(s, x, z, off=0.):
        p = V(x, -.7, z)[None]
        for _ in range(30): p[:, 1] = np.minimum(p[:, 1] + s.tsdf(p) * .8, -.03)
        return V(x, p[0, 1] - off, z)

    def pose(s, L=None, R=None, lean=(0, 0, 0), bob=0., head=(0, 0, 0), sq=1., Lh='rahat', Rh='rahat', Lp=(1, .3, 0), Rp=(-1, .3, 0), face=None, feet=None, elbow=(0, 0), sit=False, Ra=None):
        """L/R: el hedefi (gövde uzayı, L=-x). Lp/Rp: avuç yönü."""
        s.body.location = (0, 0, .78 + bob); s.body.rotation_euler = lean; s.body.scale = (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq)
        for i, (sg, T, hp, pl) in enumerate(((-1, L, Lh, Lp), (1, R, Rh, Rp))):
            a = s.sh * V(sg, 1, 1); T = V(sg * .47, -.08, s.h - .98) if T is None else V(*T); d = T - a; D = np.linalg.norm(d); l = .43
            if D > 2 * l * .985: T = a + d / D * 2 * l * .985; d = T - a; D = np.linalg.norm(d)
            hgt = math.sqrt(max(l * l - (D / 2) ** 2, 0)); pole = V(sg * .8, .45 + elbow[i], -.55); u = d / D; pole = pole - u * (pole @ u); pole /= np.linalg.norm(pole)
            m = a + d / 2 + pole * hgt; ax = s.arms[i].set(a - V(sg * .10, 0, -.03), m, T); ax = ax if (i == 0 or Ra is None) else (ax * (1 - Ra) + V(.05, -.08, 1) * Ra) / np.linalg.norm(ax * (1 - Ra) + V(.05, -.08, 1) * Ra); n = V(*pl); n = n - ax * (n @ ax); n /= max(np.linalg.norm(n), 1e-6); yv = -n; xv = np.cross(yv, ax)
            for p, o in s.hands[i].items():
                o.hide_render = p != hp
            o = s.hands[i][hp]; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Matrix(np.stack([xv, yv, ax], 1)).to_quaternion(); o.location = T - ax * .015
        s.head.root.location = (0, .0, s.h + .52); s.head.root.rotation_euler = head
        for i, sg in enumerate((-1, 1)):
            ft = V(sg * .17, 0, 0) if feet is None else V(*feet[i]); hip = V(sg * .16, 0, .92 + bob)
            kn = (hip + ft) / 2 + V(sg * .03, -.08, .05) if not sit else V(sg * .23, -.66, .60); s.legs[i].set(hip, kn, ft + V(0, .02, .12)); s.feet[i].location = ft + V(0, -.07, .075)
        s.head.pose(**(face or {}))


# ------------------------------------------------------------- sahne/ışık
def scene(w=1080, h=1920, pct=100, samples=32):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = samples
    c.use_adaptive_sampling = True; c.adaptive_threshold = .06; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 5; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 5; c.transparent_max_bounces = 10
    c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.use_light_tree = False; c.denoising_prefilter = 'FAST'; c.denoising_quality = 'BALANCED'; sc.render.use_persistent_data = True
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, pct
    r.image_settings.file_format = 'PNG'; r.image_settings.compression = 15; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; return sc


def world(col, k): n = bpy.context.scene.world.node_tree.nodes['Background']; n.inputs[0].default_value = srgb(col); n.inputs[1].default_value = k


def area(loc, target, size, power, col='#ffffff', spread=math.pi):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = power; l.size = size; l.color = srgb(col)[:3]; l.spread = spread; o = link(bpy.data.objects.new('a', l)); o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o


def point(loc, power, col='#ffd9a0', r=.08):
    l = bpy.data.lights.new('p', 'POINT'); l.energy = power; l.shadow_soft_size = r; l.color = srgb(col)[:3]; o = link(bpy.data.objects.new('p', l)); o.location = loc; return o


def camera(loc, target, lens=60, fstop=2.2, focus=None):
    c = bpy.data.cameras.new('k'); o = link(bpy.data.objects.new('k', c)); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    c.lens = lens; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.dof.use_dof = bool(fstop); c.dof.aperture_fstop = fstop or 8; c.dof.focus_distance = (Vector(focus or target) - Vector(loc)).length; bpy.context.scene.camera = o; return o


def pajama_trim(K, white, pink):
    """Yaka, düğme, cep, biye."""
    h = K.h; L = []
    ring = []; 
    for t in np.linspace(0, 1, 40):
        an = -math.pi / 2 + .16 + t * (2 * math.pi - .32); ring.append(V(.205 * math.cos(an), .02 + .185 * math.sin(an), h - .035 + .05 * math.sin(an)))
    ring = np.array(ring); n = 14; an = np.linspace(0, 2 * np.pi, n, endpoint=False); Tn = np.gradient(ring, axis=0); Tn /= np.linalg.norm(Tn, axis=1, keepdims=True); up = V(0, 0, 1); N1 = np.cross(Tn, up); N1 /= np.linalg.norm(N1, axis=1, keepdims=True); N2 = np.cross(N1, Tn)
    e = np.sin(np.linspace(0, np.pi, 40)) ** .25
    vv = ring[:, None] + e[:, None, None] * (.030 * np.cos(an)[None, :, None] * N1[:, None] + .062 * np.sin(an)[None, :, None] * N2[:, None]); ff = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(39) for j in range(n)]
    L.append(mesh_obj('yaka', vv.reshape(-1, 3), ff, pink, K.body))
    for sg in (-1, 1):   # devrik yaka uçları
        g = np.linspace(0, 1, 14); vs = []
        for u in g:
            for w in g:
                x = sg * (.02 + .17 * w * (1 - u) + .10 * u * w + .01); z = h - .06 - .20 * u + .05 * w * (1 - u); vs.append(K.surf(x, z, .018 + .012 * math.sin(math.pi * w)))
        f = [(i * 14 + j, (i + 1) * 14 + j, (i + 1) * 14 + j + 1, i * 14 + j + 1) for i in range(13) for j in range(13)]
        o = mesh_obj('devrik', vs, f if sg > 0 else [q[::-1] for q in f], white, K.body); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .016; m.offset = 0; L.append(o)
    pl = np.array([K.surf(0, z, .004) for z in np.linspace(h - .25, h - 1.17, 30)]); T = Tube(white, K.body, [(0, .011), (1, .011)], n=8, K=30, fold=0, name='biye'); an = np.linspace(0, 2 * np.pi, 8, endpoint=False)
    set_co(T.o, (pl[:, None] + .011 * (np.cos(an)[None, :, None] * V(1, 0, 0) + np.sin(an)[None, :, None] * V(0, 1, 0))).reshape(-1, 3)); L.append(T.o)
    for z in (.36, .56, .76, .96): p = K.surf(.05, h - z, .008); L.append(sphere(p, (.030, .014, .030), white, K.body))
    return L


def star_mesh(kind='kalp', depth=.3):
    t = np.linspace(0, 2 * np.pi, 48, endpoint=False)
    if kind == 'kalp': x = 16 * np.sin(t) ** 3 / 17; y = (13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)) / 17
    else: u = np.abs(((t * 5 / (2 * np.pi)) % 1) * 2 - 1); r = .46 + .54 * u ** 1.25; x = r * np.sin(t + np.pi / 5); y = r * np.cos(t + np.pi / 5)
    rings = [(1 * math.cos(a), depth * math.sin(a)) for a in np.linspace(-math.pi / 2, math.pi / 2, 12)]; v = np.concatenate([np.stack([x * max(c, .01), np.full(48, d), y * max(c, .01)], -1) for c, d in rings])
    return v, [(i * 48 + j, (i + 1) * 48 + j, (i + 1) * 48 + (j + 1) % 48, i * 48 + (j + 1) % 48) for i in range(11) for j in range(48)]
