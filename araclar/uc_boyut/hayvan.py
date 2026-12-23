"""3B karikatür hayvan kiti (pix.py üstüne): at, eşek, inek, öküz, koyun. Yüz -Y yönüne bakar, kök ayak ortasında."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pix import *


def boya_mat(name, rough=.62, sheen=.35, bump=None):
    """Köşe renginden (Col) boyanan tüy malzemesi."""
    m, nt, b = _yeni(name); a = nt.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; nt.links.new(a.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough; b.inputs['Sheen Weight'].default_value = sheen; b.inputs['Sheen Roughness'].default_value = .4
    if bump: _kabarti(nt, b, *bump)
    return m


import pix
_yeni, _kabarti = pix._new, pix._noise_bump


def boyali(name, f, lo, hi, vox, renk, mt, parent):
    """SDF -> ağ + köşe rengi. renk(v) -> (N,3) doğrusal renk."""
    v, fc = sdf_mesh(f, lo, hi, vox); o = mesh_obj(name, v, fc, mt, parent)
    c = o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); C = renk(v); c.data.foreach_set('color', np.concatenate([C, np.ones((len(C), 1))], 1).astype(np.float32).ravel()); return o


def karis(a, b, k): k = np.asarray(k)[:, None]; return a * (1 - k) + b * k


TUR = {
    'at': dict(ana='#a8572a', acik='#f6e3cc', koyu='#3a1d12', burun='#d9a483', iris='#5a3413', bacak=.86, gov=(.36, .66, .38), boyun=(.62, .30), kafa=1.0, burunL=.40, kulak=(.075, .22, .12), yele=True, akitma=True, corap=True),
    'esek': dict(ana='#8d8a92', acik='#efe9e0', koyu='#3b3840', burun='#efe9e0', iris='#4a3a20', bacak=.66, gov=(.33, .55, .35), boyun=(.48, .26), kafa=.98, burunL=.38, kulak=(.085, .40, .18), yele=True),
    'inek': dict(ana='#f7f1e8', acik='#f7f1e8', koyu='#2b2526', burun='#f0a8a0', iris='#3d5a2c', bacak=.62, gov=(.42, .66, .42), boyun=(.36, .20), kafa=1.06, burunL=.30, burunG=1.32, kulak=(.09, .22, 1.15), boynuz=.13, benek=True),
    'okuz': dict(ana='#7a4527', acik='#d9a878', koyu='#2f1a10', burun='#e0b08c', iris='#6b2f16', bacak=.62, gov=(.48, .70, .47), boyun=(.38, .16), kafa=1.18, burunL=.30, burunG=1.34, kulak=(.09, .20, 1.2), boynuz=.26, corap=False, perc=True),
    'koyun': dict(ana='#4a4148', acik='#4a4148', koyu='#241e22', burun='#5d5259', iris='#3f6a8a', bacak=.40, gov=(.42, .52, .40), boyun=(.26, .20), kafa=.92, burunL=.24, kulak=(.08, .20, 1.35), yun=True),
}


class Hayvan:
    def __init__(s, tur):
        s.tur = tur; c = s.c = TUR[tur]; s.root = empty(tur); gx, gy, gz = c['gov']; L = s.L = c['bacak']; s.bz = L + gz * .72
        s.body = empty('govde', s.root, (0, 0, s.bz)); ana, acik, koyu, bur = (lin3(c[k]) for k in ('ana', 'acik', 'koyu', 'burun')); mt = s.mt = boya_mat('tuy_' + tur)
        rn = np.random.default_rng(4); ben = []
        if c.get('benek'): q = rn.normal(size=(17, 3)); q /= np.linalg.norm(q, axis=1, keepdims=True); ben = [(V(*(a * V(gx, gy * 1.05, gz))), rn.uniform(.13, .24)) for a in q]
        beyaz = lin3('#fbf4e6')

        # --- gövde
        if c.get('yun'):
            K = 150; i = np.arange(K) + .5; ph = np.arccos(1 - 2 * i / K); th = np.pi * (1 + 5 ** .5) * i; dd = np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], -1); P = dd * V(gx, gy, gz) * .93; R = .088 + .022 * rn.random(K)
            def fg(p):
                d = ell(p, (0, 0, 0), (gx * .95, gy * .95, gz * .95)).astype(np.float32)
                for a, r in zip(P, R): d = smin(d, np.linalg.norm(p - a, axis=-1) - r, .018)
                return d
            ym = mat('yun', '#fbf4e6', .95, sheen=.7, sss=.08, bump=(26, .35, .02, 5)); s.ym = ym
            v, f = sdf_mesh(fg, (-gx - .14, -gy - .14, -gz - .14), (gx + .14, gy + .14, gz + .14), .02); mesh_obj('yun', v, f, ym, s.body)
        else:
            def fg(p):
                d = ell(p, (0, -gy * .48, .02), (gx, gy * .58, gz)); d = smin(d, ell(p, (0, gy * .50, .0), (gx * 1.0, gy * .55, gz * .98)), .22)
                return smin(d, ell(p, (0, 0, -.06), (gx * .95, gy * .8, gz * .92)), .2)
            def rg(v):
                C = np.tile(ana, (len(v), 1)); C = karis(C, acik, .75 * ss(-gz * .45, -gz * .95, v[:, 2]))
                if c.get('benek'):
                    for q, r in ben: C = karis(C, koyu, ss(r + .02, r - .02, np.linalg.norm((v - q) * V(1, 1, 1.15), axis=1) + .03 * np.sin(v[:, 1] * 21 + v[:, 2] * 17)))
                return C
            boyali('govde', fg, (-gx - .1, -gy * 1.25, -gz - .1), (gx + .1, gy * 1.25, gz + .12), .024, rg, mt, s.body)
        # --- bacaklar
        s.legs = []; toy = mat('toynak', '#2a2020', .35, coat=.3)
        for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            hp = empty('kalca', s.body, (sx * gx * .55, sy * gy * .62, -gz * .35)); ln = s.bz - gz * .35; r = .115 if tur != 'koyun' else .075
            if tur == 'okuz': r = .14
            def fl(p, ln=ln, r=r): return smin(cap(p, (0, 0, .02), (0, .0, -ln * .5), r * 1.35, r * .85), cap(p, (0, 0, -ln * .5), (0, 0, -ln + .06), r * .78, r * .95), .08)
            def rl(v, ln=ln): return karis(np.tile(ana, (len(v), 1)), beyaz if c.get('corap') else (acik if tur == 'esek' else ana), ss(-ln + .30, -ln + .26, v[:, 2]))
            boyali('bacak', fl, (-.25, -.25, -ln - .1), (.25, .25, .22), .02, rl, mt, hp); lathe([(0, 0), (r * 1.18, 0), (r * 1.22, .02), (r * .98, .12), (0, .13)], toy, hp, (0, 0, -ln), 28); s.legs.append(hp)
        # --- kuyruk
        s.kuy = empty('kuyruk', s.body, (0, gy * .98, gz * .45)); km = mat('kil_' + tur, c['koyu'], .55, sheen=.5, bump=(14, .5, .04))
        if tur in ('at',):
            v, f = sdf_mesh(lambda p: smin(cap(p, (0, 0, 0), (0, .20, -.10), .06, .10), cap(p, (0, .20, -.10), (0, .26, -.75), .13, .04), .08), (-.2, -.1, -.85), (.2, .45, .1), .02); mesh_obj('k', v, f, km, s.kuy)
        elif c.get('yun'): sphere((0, .04, 0), (.10, .10, .13), s.ym, s.kuy, seg=20)
        else:
            v, f = sdf_mesh(lambda p: smin(cap(p, (0, 0, 0), (0, .13, -.55), .045, .03), ell(p, (0, .14, -.62), (.07, .07, .13)), .03), (-.15, -.1, -.8), (.15, .3, .1), .016); mesh_obj('k', v, f, mt if 0 else km, s.kuy)
        # --- boyun + kafa
        bl, bf = c['boyun']; k = c['kafa']; s.neck = empty('boyun', s.body, (0, -gy * .72, gz * .35)); mL = c['burunL']; mg = c.get('burunG', 1.0); s.head = empty('kafa', s.neck, (0, -bf, bl)); s.head.scale = (k,) * 3
        if not c.get('yun'):
            v, f = sdf_mesh(lambda p: cap(p, (0, .10, -.12), (0, -bf, bl + .04), .27 if tur != 'esek' else .23, .185 * k), (-.4, -bf - .4, -.45), (.4, .45, bl + .35), .022); o = mesh_obj('b', v, f, mt, s.neck); a = o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
            a.data.foreach_set('color', np.tile([*ana, 1], len(v)).astype(np.float32))
        else: sphere((0, -bf * .3, bl * .4), (.20, .24, .24), s.ym, s.neck, seg=24)
        me = V(0, -.20 - mL, -.17)
        def fk(p):
            d = ell(p, (0, -.02, .06), (.245, .26, .255)); d = smin(d, cap(p, (0, -.12, -.02), tuple(me + V(0, .06, .02)), .19, .155 * mg), .10)
            d = smin(d, ell(p, tuple(me), (.165 * mg, .135, .125)), .06)
            for sg in (-1, 1): d = smax(d, -ell(p, (sg * .075 * mg, me[1] - .125, me[2] + .035), (.026, .05, .034)), .02)
            return d
        def rk(v):
            C = np.tile(ana, (len(v), 1)); C = karis(C, bur, ss(me[1] + .17, me[1] + .07, v[:, 1]) * (1 if tur != 'at' else .9))
            if c.get('akitma'): C = karis(C, beyaz, ss(.075, .05, np.abs(v[:, 0]) + .02 * np.sin(v[:, 2] * 20)) * (v[:, 1] < -.05) * ss(me[2] + .02, me[2] + .08, v[:, 2]))
            if c.get('benek'): C = karis(C, koyu, ss(.20, .17, np.linalg.norm((v - V(.17, -.12, .12)) * V(1, .8, .8), axis=1)))
            if tur == 'okuz': C = karis(C, acik, .0 * v[:, 0])
            for sg in (-1, 1): C = karis(C, koyu * .5, ss(.05, .03, np.linalg.norm((v - V(sg * .075 * mg, me[1] - .115, me[2] + .035)) * V(1.2, .8, 1), axis=1)))
            return C
        boyali('kafa', fk, (-.34, me[1] - .22, -.42), (.34, .34, .40), .0135, rk, mt, s.head)
        # çene, ağız içi, diş, dil
        s.jaw = empty('cene', s.head, (0, -.16, -.17)); jl = me[1] + .16
        boyali('cene', lambda p: smin(cap(p, (0, .02, -.03), (0, jl + .03, -.055), .10, .088 * mg), ell(p, (0, jl, -.055), (.125 * mg, .105, .062)), .04), (-.26, jl - .2, -.22), (.26, .2, .14), .014, lambda v: karis(np.tile(ana, (len(v), 1)), bur, ss(jl + .20, jl + .08, v[:, 1])), mt, s.jaw)
        s.ic = sphere((0, jl + .02, -.02), (.105 * mg, .115, .03), mat('agiz', '#5a1520', .5), s.jaw, seg=24); s.dil = sphere((0, jl - .005, .0), (.06 * mg, .085, .022), mat('dil', '#e0697a', .35, sss=.2), s.jaw, seg=20)
        dm = mat('dis', '#fbf6ea', .2, coat=.5); s.dis = [box((x * .058 * mg, me[1] - .075 + .03 * abs(x), me[2] - .115), (.054 * mg, .035, .075), dm, s.head, .012) for x in (-1, 0, 1)]
        # gözler
        s.eyes, s.lids, s.brows, s.alt = [], [], [], []; er = s.er = .125 if tur != 'koyun' else .135; em = eye_mat(c['iris']); lm = mat('kapak', c['ana'] if not (c.get('benek')) else '#cfc4ba', .6, sheen=.3); bm = mat('kas', c['koyu'], .7)
        nn, mm = 36, 14; hv = []
        for i in range(mm):
            ph = (math.pi / 2) * i / (mm - 1); hv += [(math.cos(2 * math.pi * j / nn) * math.cos(ph), math.sin(2 * math.pi * j / nn) * math.cos(ph), math.sin(ph)) for j in range(nn)]
        hf = [(i * nn + j, i * nn + (j + 1) % nn, (i + 1) * nn + (j + 1) % nn, (i + 1) * nn + j) for i in range(mm - 1) for j in range(nn)]
        for sg in (-1, 1):
            g = empty('goz', s.head, (sg * .128, -.225, .155)); s.eyes.append(sphere((0, 0, 0), er, em, g, seg=48))
            for lst, sc_ in ((s.lids, 1.07), (s.alt, 1.055)): o = mesh_obj('kapak', np.array(hv) * er * sc_, hf, lm, g); o.modifiers.new('s', 'SOLIDIFY').thickness = .012; lst.append(o)
            v, f = sdf_mesh(lambda p: cap(p, (-.052, 0, 0), (.052, 0, 0), .019, .019), (-.12, -.05, -.05), (.12, .05, .05), .01); s.brows.append(mesh_obj('kas', v, f, bm, g))
        # kulak
        kr, kl, yat = c['kulak']; s.ears = []
        for sg in (-1, 1):
            e = empty('kulak', s.head, (sg * .16, .02, .23)); s.ears.append(e)
            v, f = sdf_mesh(lambda p: smax(ell(p, (0, 0, kl * .85), (kr, kr * .62, kl)), -ell(p, (0, -kr * .75, kl * .95), (kr * .66, kr * .75, kl * .78)), .015), (-kr - .04, -kr, -.06), (kr + .04, kr, kl * 2 + .02), .011); o = mesh_obj('kulak', v, f, mt, e); a = o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
            ick = lin3('#e8a99a') if tur != 'koyun' else lin3('#8a6a70'); C = karis(np.tile(ana if not c.get('benek') else koyu, (len(v), 1)), ick, ((np.abs(v[:, 0]) < kr * .60) & (v[:, 1] < 0) & (v[:, 1] > -kr * .52) & (v[:, 2] > kl * .2) & (v[:, 2] < kl * 1.7)) * .85)
            a.data.foreach_set('color', np.concatenate([C, np.ones((len(C), 1))], 1).astype(np.float32).ravel()); s.yat = yat
        if c.get('boynuz'):
            bh = c['boynuz']; hm = mat('boynuz', '#efe0c0', .3, coat=.4)
            for sg in (-1, 1):
                T = Tube(hm, s.head, [(0, .062), (.5, .045), (1, .008)], n=18, K=24, fold=0, name='boynuz'); T.set((sg * .10, .02, .26), (sg * (.16 + bh), .0, .30), (sg * (.17 + bh), -.05, .34 + bh * 1.1))
        # yele / perçem / yün kep
        if c.get('yele'):
            Q = [(V(0, .02 + .05 * t, .30 - .06 * t) if t < 1 else None) for t in ()]
            pts = [V(0, -.10, .315), V(0, .06, .33), V(0, .20, .22), V(0, .27, .05), V(0, .32, -.15), V(0, .37, -.36)]; dik = tur == 'esek'
            def fy(p):
                d = 9.
                for i, q in enumerate(pts): d = np.minimum(d, ell(p, tuple(q + V(0, .0, .03 * dik)), (.05 if dik else .085, .10, .13 if dik else .12))) if i == 0 else smin(d, ell(p, tuple(q), (.045 if dik else .085, .10, .13)), .035)
                if not dik: d = smin(d, cap(p, (.02, -.12, .33), (.05, -.25, .24), .06, .02), .03)
                return d + .010 * np.sin(p[..., 1] * 60 + p[..., 0] * 25)
            v, f = sdf_mesh(fy, (-.17, -.36, -.56), (.17, .54, .50), .015); mesh_obj('yele', v, f, km, s.head)
        if c.get('perc') or c.get('benek'): 
            for i in range(5): sphere((-.06 + .03 * i, -.10 - .02 * (i % 2), .30), (.045, .07, .05), km, s.head, seg=14)
        if c.get('yun'):
            K = 34; i = np.arange(K) + .5; ph = np.arccos(1 - i / K * 1.05); th = np.pi * (1 + 5 ** .5) * i; P2 = np.stack([np.cos(th) * np.sin(ph) * .20, np.sin(th) * np.sin(ph) * .20 + .05, np.cos(ph) * .15 + .24], -1)
            def fw(p):
                d = ell(p, (0, .05, .25), (.19, .19, .13))
                for a in P2: d = smin(d, np.linalg.norm(p - a, axis=-1) - .062, .015)
                return d
            v, f = sdf_mesh(fw, (-.32, -.26, .05), (.32, .36, .50), .015); mesh_obj('kep', v, f, s.ym, s.head)
        s.pose()

    def pose(s, agiz=0., goz=0., bak=(0, 0), kas=0., uzgun=0., faltasi=0., boyun=(0, 0, 0), kafa=(0, 0, 0), kulak=0., yurume=None, tempo=0., bob=0., yat=0., egim=(0, 0, 0), kuyruk=0., dis=0., sq=1.):
        """agiz 0-1, goz=kapanma 0-1, uzgun: kaş/kapak düşük, faltasi: göz büyür, yurume=faz (rad), tempo=adım açısı, yat 0-1 yere çökme."""
        s.body.location = (0, 0, s.bz + bob - yat * s.L * .80); s.body.rotation_euler = egim; s.body.scale = (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq)
        for i, l in enumerate(s.legs):
            fr = i < 2; a = 0. if yurume is None else tempo * math.sin(yurume + (0, math.pi, math.pi, 0)[i]); l.rotation_euler = (a * (1 - yat) + yat * (-1.38 if fr else -1.30), yat * (.10 if i % 2 else -.10) * -1, yat * (.22 if i % 2 else -.22)); l.scale = (1, 1, 1 - .12 * yat)
        s.neck.rotation_euler = boyun; s.head.rotation_euler = kafa; s.jaw.rotation_euler = (.55 * agiz, 0, 0); s.kuy.rotation_euler = (0, 0, kuyruk)
        for o in s.dis: o.hide_render = agiz < .10 and dis < .1
        for i, sg in enumerate((-1, 1)):
            k = 1 + .22 * faltasi; s.eyes[i].parent.scale = (k,) * 3; s.eyes[i].rotation_euler = (bak[1] * -.5, 0, bak[0] * .55)
            ac = .95 - .55 * uzgun + .35 * faltasi; ac = ac + (-.12 - ac) * goz                      # kapak kenarının yüksekliği (rad)
            s.lids[i].rotation_euler = (-ac * 1.0 + .0, sg * .28 * uzgun, 0); s.alt[i].rotation_euler = (math.pi + .95 + .3 * faltasi - .75 * goz - .25 * uzgun, 0, 0)
            s.brows[i].location = (0, -s.er * .62, s.er * (1.02 + .32 * kas)); s.brows[i].rotation_euler = (0, sg * (.42 * uzgun + .10 * kas), 0)
            s.ears[i].rotation_euler = (-.12, sg * (s.yat + kulak), sg * .15)


def gizle(o, h):
    """Kökü ve bütün altını görünmez yap (kadraj dışına taşı)."""
    o.location = (0, 80, 0) if h else o.location
