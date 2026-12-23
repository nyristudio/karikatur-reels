"""Bir kez üretilen 3B kütüphane (saydam karakter/eşya kareleri + mekân fonları). Çıktı: $LIB (vars. /tmp/lib)
   python3 kutuphane.py karakter temel dursun ... | hayvan | esya | mekan klinik yayla ...   (ONIZ=1: yalnız birkaç kare)"""
import os, sys, time; B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B); sys.path.insert(0, os.path.join(B, '..', 'uc_boyut'))
from hayvan import *
LIB = os.environ.get('LIB', '/tmp/lib'); os.makedirs(LIB, exist_ok=True); ON = os.environ.get('ONIZ'); IST = os.environ.get('ISTENEN', '').split()   # ISTENEN='temel_dur kadin_kizgin' → yalnız bu duruşlar
W_, H_ = 840, 1260            # karakter karesi: 2.42 x 3.63 birim (z=0 dünyada), ayak alttan 0.22 birim yukarıda
def kur(w, h, smp):
    sc = scene(w, h, 100, smp); sc.cycles.use_adaptive_sampling = False; sc.cycles.max_bounces = 2; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 1; sc.cycles.seed = 7
    if os.environ.get('TH'): sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ['TH'])
    return sc
def cek_yuz(sc, ad, taban, kutu):
    """Yalnız baş bölgesini çiz, kalanını aynı duruşun ilk karesinden al (3-4 kat hızlı)."""
    import cv2
    p = f'{LIB}/{ad}.png'
    if os.path.exists(p): return
    r = sc.render; r.use_border = True; r.use_crop_to_border = False; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = kutu; cek(sc, ad); r.use_border = False
    a = cv2.imread(f'{LIB}/{taban}.png', -1); b = cv2.imread(p, -1); h, w = a.shape[:2]; x0, x1 = int(kutu[0] * w) + 2, int(kutu[1] * w) - 2; y0, y1 = int((1 - kutu[3]) * h) + 2, int((1 - kutu[2]) * h) - 2; a[y0:y1, x0:x1] = b[y0:y1, x0:x1]; cv2.imwrite(p, a)
def cek(sc, ad, saydam=True):
    p = f'{LIB}/{ad}.' + ('png' if saydam else 'jpg'); sc.render.filepath = p
    if os.path.exists(p) and not ON: return
    sc.render.film_transparent = saydam; sc.render.image_settings.file_format = 'PNG' if saydam else 'JPEG'; sc.render.image_settings.color_mode = 'RGBA' if saydam else 'RGB'; sc.render.image_settings.quality = 95; bpy.ops.render.render(write_still=True)
def stüdyo(z=1.6, birim=3.63, oran=W_ / H_, uzak=8.5):
    world('#8f9ab5', .5); area((-3.2, -5.2, 4.6), (0, 0, 1.2), 2.4, 640, '#ffe9d0'); area((3.4, -4.2, 2.2), (0, 0, 1.2), 2.0, 210, '#b4ccff'); area((1.8, 2.4, 4.2), (0, 0, 1.4), 1.2, 330, '#ffe0b0')
    c = camera((0, -uzak, z), (0, 0, z), 36 * uzak / birim, 0); return c
AYAK = [(-.17, 0, 0), (.17, 0, 0)]
def dis_giysi(k, off, mt, ac, z0, z1, ad='yelek'):
    h = k.h
    def f(p): x = np.abs(p[..., 0]); z = p[..., 2]; d = np.abs(k.tsdf(p) - off) - .010; d = smax(d, np.where(p[..., 1] < 0, (ac + .10 * ss(h - .45, h - .05, z)) - x, -1.), .01); return smax(smax(d, z - (h - z1), .01), (h - z0) - z, .01)
    v, fc = sdf_mesh(f, (-.66, -.60, h - 1.25), (.66, .50, h + .1), .0135); mesh_obj(ad, v, fc, mt, k.body)
def halka(par, c, R, r, mt):
    a = np.linspace(0, 2 * np.pi, 41); T = Tube(mt, par, [(0, r), (1, r)], n=10, K=41, fold=0); an = np.linspace(0, 2 * np.pi, 10, endpoint=False); n1 = np.stack([np.cos(a), 0 * a, np.sin(a)], -1); set_co(T.o, (V(*c) + R * n1[:, None] + r * (np.cos(an)[None, :, None] * n1[:, None] + np.sin(an)[None, :, None] * V(0, 1, 0))).reshape(-1, 3))
def sdfo(f, lo, hi, vx, mt, par): v, fc = sdf_mesh(f, lo, hi, vx); return mesh_obj('s', v, fc, mt, par)
def etek(k, prof, mt): h = k.h; return lathe([(r, h - z) for r, z in prof], mt, k.body)

def kisi(ad):
    F = fabric; ciz = mat('ayk', '#2a2522', .4, coat=.3)
    if ad == 'temel':
        k = Kisi(dict(skin='#e0a07a', hair='#2c1d15', style='kisa', mustache=True, stubble=.3, belly=.95, nose=1.42, nz=.0, iris='#4a7a9a', top=F('g', '#f3efe6', 'stripe', '#2f5f9a', 7, uv=True), bot=F('p', '#3a3f4c', uv=True), shoe=ciz)); dis_giysi(k, .022, F('y', '#23262e', sheen=.6, weave=.5), .13, 1.05, .10)
        sdfo(lambda p: smin(smax(ell(p, (0, .03, .33), (.455, .475, .26)), -(p[..., 2] - .27), .02), ell(p, (0, -.42, .29), (.27, .20, .035)), .05), (-.55, -.68, .15), (.55, .58, .68), .014, F('k', '#1f2a44', sheen=.7), k.head.root)
    elif ad == 'dursun':
        k = Kisi(dict(skin='#e8ab88', hair='#a4501c', style='kisa', mustache=True, stubble=.2, belly=1.75, w=1.08, nose=1.45, H=1.86, iris='#5c7a3a', browt=.032, top=F('g', '#3f8a5a', 'stripe', '#e8d9a8', 5, uv=True, sheen=.7, weave=.6), bot=F('p', '#6a5038', uv=True), shoe=ciz))
    elif ad == 'fadime':
        k = Kisi(dict(fem=True, skin='#f0bfa2', hair='#5a2f1a', style='kisa', jaw=.80, nose=.95, eye=.122, ex=.15, zm=-.215, neck=.7, w=.86, belly=1.0, hand=.95, H=1.84, iris='#4f7a3c', browt=.015, lip='#cc3f55', lipw=.75, blush=.65, top=F('g', '#c8324a', 'dot', '#ffe08a', 8, uv=True), bot=F('p', '#3a2a3a', uv=True), shoe=ciz))
        kes = F('kesan', '#d9322f', 'stripe', '#ffd24a', 6, sheen=.5)
        sdfo(lambda p: smax(smin(ell(p, (0, .07, .10), (.475, .50, .47)), smin(cap(p, (0, .12, -.25), (0, .16, -.62), .33, .36), ell(p, (0, -.08, -.42), (.24, .22, .14)), .1), .14), -ell(p, (0, -.52, .02), (.345, .50, .42)), .03), (-.62, -.55, -1.02), (.62, .75, .64), .016, kes, k.head.root)
        etek(k, [(.38, .80), (.46, 1.05), (.56, 1.45), (.60, 1.66), (.585, 1.66), (.54, 1.45), (.40, 1.0)], F('etek', '#26384f', 'stripe', '#c8324a', 4)); sdfo(lambda p: smax(np.abs(ell(p, (0, .0, k.h - 1.18), (.52, .47, .62))) - .012, np.maximum(p[..., 1] + .16, np.abs(p[..., 0]) - .27), .02), (-.4, -.6, k.h - 1.75), (.4, .0, k.h - .72), .016, F('onl', '#fff3dc', 'stripe', '#d9322f', 5), k.body)
    elif ad == 'doktor':
        k = Kisi(dict(skin='#efbd9d', hair='#d8d5d0', style='kisa', belly=.8, nose=1.2, H=2.02, top=F('o', '#fbfbfa', sheen=.2, uv=True), bot=F('p', '#4f6a86', uv=True), shoe=ciz)); etek(k, [(.41, 1.02), (.45, 1.25), (.47, 1.62), (.455, 1.62), (.43, 1.25), (.39, 1.02)], F('o2', '#fbfbfa', sheen=.2)); gz = mat('gz', '#26262b', .3, coat=.6)
        for sg in (-1, 1): halka(k.head.root, (sg * .155, -.435, .075), .135, .013, gz)
        stm = mat('stet', '#2f3f55', .35, coat=.5); h = k.h
        for sg in (-1, 1): Tube(stm, k.body, [(0, .018), (1, .018)], n=10, K=30, fold=0).set((sg * .17, -.10, h - .05), (sg * .20, -.40, h - .55), (0, -.40, h - .52))
        sphere((0, -.42, h - .56), (.06, .025, .06), mat('stk', '#c9ccd2', .2, metal=1), k.body)
    elif ad == 'patron':
        k = Kisi(dict(skin='#eab594', hair='#1d1714', style='kisa', belly=1.2, nose=1.0, H=2.0, stubble=.25, top=F('g', '#fdfdfb', sheen=.2, uv=True), bot=F('p', '#2c3350', uv=True), shoe=ciz)); dis_giysi(k, .024, F('c', '#2c3350', sheen=.5), .09, 1.12, .06); h = k.h; tie = mat('krv', '#c8302f', .5, sheen=.5); a = k.surf(0, h - .22, .02); b = k.surf(0, h - .80, .03); sphere(a, (.055, .04, .05), tie, k.body); sdfo(lambda p: cap(p, a, b, .03, .07), (-.15, -.62, h - .95), (.15, .0, h - .1), .012, tie, k.body)
    elif ad == 'kadin':
        k = Kisi(dict(fem=True, skin='#f0bfa2', hair='#6b3a20', style='uzun', jaw=.72, nose=.62, nz=.03, eye=.126, ex=.148, zm=-.205, browz=-.012, neck=.68, w=.78, belly=.5, hand=.92, H=1.90, iris='#4a7a4a', browt=.014, lip='#cc3f55', lipw=.75, blush=.5, top=F('g', '#e9b83a', 'dot', '#fff6dc', 9, uv=True), bot=F('p', '#3f5f8a', uv=True), shoe=mat('ayk2', '#c8324a', .35, coat=.5)))
        etek(k, [(.30, .84), (.38, 1.05), (.50, 1.35), (.485, 1.35), (.36, 1.05), (.30, .9)], F('etk', '#e9b83a', 'dot', '#fff6dc', 6))
    elif ad == 'gelin':
        k = Kisi(dict(fem=True, skin='#eebb9c', hair='#3a2012', style='kisa', jaw=.76, nose=.75, eye=.124, ex=.15, zm=-.21, neck=.7, w=.80, belly=.7, hand=.92, H=1.88, iris='#6a4a2a', browt=.015, lip='#d8506a', lipw=.75, blush=.6, top=F('g', '#2f8f9a', 'dot', '#ffe08a', 8, uv=True), bot=F('p', '#26384f', uv=True), shoe=ciz)); kes = F('kesan', '#f0b83a', 'dot', '#c8324a', 7, sheen=.5)
        sdfo(lambda p: smax(smin(ell(p, (0, .07, .10), (.475, .50, .47)), smin(cap(p, (0, .12, -.25), (0, .16, -.62), .33, .36), ell(p, (0, -.08, -.42), (.24, .22, .14)), .1), .14), -ell(p, (0, -.52, .02), (.345, .50, .42)), .03), (-.62, -.55, -1.02), (.62, .75, .64), .016, kes, k.head.root)
        etek(k, [(.34, .82), (.42, 1.05), (.52, 1.45), (.56, 1.68), (.545, 1.68), (.50, 1.45), (.36, 1.0)], F('etek', '#7a3f6a', 'stripe', '#f0b83a', 4))
    elif ad == 'hakim':
        k = Kisi(dict(skin='#e6ae8c', hair='#b9b5ae', style='kisa', mustache=True, belly=1.3, nose=1.3, H=2.0, iris='#4a4a5a', browt=.032, top=F('g', '#1f1f26', sheen=.3, uv=True), bot=F('p', '#1f1f26', uv=True), shoe=ciz)); cu = F('cub', '#1f1f26', sheen=.4); etek(k, [(.44, .95), (.50, 1.25), (.55, 1.70), (.535, 1.70), (.48, 1.25), (.42, .95)], cu); dis_giysi(k, .026, F('yaka', '#c8302f', sheen=.6), .10, .62, .02)
    elif ad == 'zebani':
        k = Kisi(dict(skin='#c8402f', hair='#1a0f0c', style='kisa', mustache=True, belly=1.3, nose=1.5, H=2.06, iris='#f0c020', browt=.036, blush=0, top=F('g', '#2a1a1c', sheen=.3, uv=True), bot=F('p', '#3a1a18', uv=True), shoe=ciz)); by = mat('boynuz', '#f0e0c0', .4, coat=.5)
        for sg in (-1, 1): Tube(by, k.head.root, [(0, .085), (.6, .055), (1, .008)], n=16, K=24, fold=0).set((sg * .26, -.10, .36), (sg * .46, -.12, .62), (sg * .36, -.16, .86))
    elif ad == 'nine':
        k = Kisi(dict(fem=True, skin='#e3b092', hair='#d9d5cf', style='kisa', jaw=.92, nose=1.35, eye=.104, ex=.15, zm=-.225, neck=.75, w=1.05, belly=1.6, hand=.95, H=1.74, iris='#5a4a3c', browt=.024, lip='#b8566a', lipw=.8, blush=.6, top=F('g', '#6a4a8a', 'dot', '#e8d4f0', 9, uv=True), bot=F('p', '#2e2a3a', uv=True), shoe=ciz)); kes = F('kesan', '#f2ece0', 'dot', '#6a4a8a', 7, sheen=.5)
        sdfo(lambda p: smax(smin(ell(p, (0, .07, .10), (.475, .50, .47)), smin(cap(p, (0, .12, -.25), (0, .16, -.62), .33, .36), ell(p, (0, -.08, -.42), (.24, .22, .14)), .1), .14), -ell(p, (0, -.52, .02), (.345, .50, .42)), .03), (-.62, -.55, -1.02), (.62, .75, .64), .016, kes, k.head.root)
        etek(k, [(.50, .80), (.56, 1.05), (.62, 1.35), (.62, 1.56), (.605, 1.56), (.60, 1.35), (.46, 1.0)], F('etek', '#3a3450', 'stripe', '#8a6ab0', 4))
    elif ad == 'dede':
        k = Kisi(dict(skin='#dda484', hair='#eeeae4', style='kisa', mustache=True, stubble=.2, belly=1.0, nose=1.45, H=1.84, iris='#5a6a7a', browt=.034, blush=.4, top=F('g', '#b9835a', 'stripe', '#8a5a3a', 6, uv=True, sheen=.6), bot=F('p', '#55504a', uv=True), shoe=ciz)); dis_giysi(k, .022, F('y', '#5b4636', sheen=.6, weave=.5), .13, 1.08, .10); gz = mat('gz', '#8a6a2a', .3, metal=.8)
        for sg in (-1, 1): halka(k.head.root, (sg * .155, -.435, .075), .125, .010, gz)
    elif ad == 'genc':
        k = Kisi(dict(skin='#e8b08e', hair='#26190f', style='kisa', belly=.6, nose=1.0, H=2.0, w=.92, iris='#5a3a20', top=F('g', '#d9562f', sheen=.6, weave=.5, uv=True), bot=F('p', '#4a6a96', uv=True), shoe=mat('ayk3', '#f3f3f3', .4)))
    elif ad == 'asker':
        k = Kisi(dict(skin='#e0a27c', hair='#1d1510', style='kisa', belly=.6, nose=1.2, H=2.0, stubble=.2, iris='#4a5a2a', top=F('g', '#6b7a45', sheen=.3, uv=True), bot=F('p', '#5b6a3a', uv=True), shoe=ciz)); ky = mat('kmr', '#2c2a22', .5); h = k.h
        sdfo(lambda p: smin(smax(ell(p, (0, .03, .33), (.445, .465, .27)), -(p[..., 2] - .27), .02), ell(p, (0, -.44, .29), (.25, .22, .03)), .05), (-.55, -.70, .15), (.55, .58, .68), .014, F('k', '#5b6a3a', sheen=.4), k.head.root)
    elif ad == 'hoca':
        k = Kisi(dict(skin='#e8b08c', hair='#f0ece4', style='kisa', mustache=True, belly=1.35, nose=1.4, H=1.9, blush=.6, browt=.034, top=F('g', '#e9d9b8', sheen=.4, uv=True), bot=F('p', '#5c4632', uv=True), shoe=ciz)); kf = F('kaftan', '#2f7f6a', sheen=.6, weave=.4); dis_giysi(k, .026, kf, .12, 1.12, .06); etek(k, [(.44, .98), (.50, 1.25), (.55, 1.66), (.535, 1.66), (.48, 1.25), (.42, .98)], kf)
        sak = mat('sakal', '#f6f3ec', .9, sheen=.6, bump=(22, .8, .04, 5)); sdfo(lambda p: smax(smin(ell(p, (0, -.24, -.44), (.27, .20, .20)), ell(p, (0, -.30, -.66), (.15, .12, .20)), .12), -ell(p, (0, -.45, -.235), (.20, .16, .085)), .03) + .010 * np.sin(p[..., 0] * 45) * np.sin(p[..., 2] * 20), (-.4, -.56, -.95), (.4, .0, -.18), .012, sak, k.head.root)
        kv = F('kavuk', '#fbf7ee', sheen=.4, weave=.6); sdfo(lambda p: smin(ell(p, (0, .03, .40), (.56, .57, .22)), ell(p, (0, .03, .58), (.40, .42, .30)), .06) + .018 * np.sin((p[..., 2] * 34 + p[..., 0] * 14)), (-.68, -.66, .12), (.68, .72, .95), .016, kv, k.head.root); sphere((0, .03, .84), (.17, .17, .14), mat('tepe', '#b8322f', .7, sheen=.5), k.head.root)
    return k

def poz_tablo(h):
    r = lambda sg, x, y, z: (sg * x, y, h - 1.2 + z)
    P = {}
    P['dur'] = dict(L=r(-1, .44, -.16, .28), R=r(1, .44, -.16, .28), face=dict(smile=.45, brow=.2))
    P['anlat'] = dict(L=r(-1, .42, -.18, .28), R=r(1, .46, -.46, .72), Rh='acik', Rp=(-.3, -.6, .8), lean=(.03, 0, 0), head=(-.03, .05, .05), face=dict(smile=.45, brow=.45))
    P['anlat2'] = dict(L=r(-1, .56, -.42, .72), R=r(1, .56, -.42, .74), Lh='acik', Rh='acik', Lp=(.3, -.7, .7), Rp=(-.3, -.7, .7), lean=(.05, 0, 0), head=(-.05, -.05, 0), face=dict(smile=.35, brow=.75, wide=.2))
    P['isaret'] = dict(L=r(-1, .42, -.18, .28), R=r(1, .44, -.40, 1.12), Rh='isaret', Rp=(-.3, -1, 0), head=(-.04, .05, 0), face=dict(smile=.5, brow=.6))
    P['sasir'] = dict(L=r(-1, .66, -.22, 1.10), R=r(1, .66, -.22, 1.10), Lh='acik', Rh='acik', Lp=(.2, -1, 0), Rp=(-.2, -1, 0), lean=(-.08, 0, 0), sq=1.03, head=(-.08, 0, 0), face=dict(smile=-.35, brow=1.15, wide=1.0), taban=.45)
    P['dusun'] = dict(L=r(-1, .10, -.44, .55), R=r(1, .16, -.56, 1.06), Rh='isaret', Rp=(-.5, .8, 0), head=(.02, .13, .1), face=dict(smile=-.1, brow=.45, look=(.45, .65)))
    P['kizgin'] = dict(L=r(-1, .52, -.36, .60), R=r(1, .52, -.40, .95), Lh='yumruk', Rh='yumruk', lean=(.10, 0, 0), head=(.05, 0, 0), face=dict(smile=-.65, brow=-.1, angry=1.0, squint=.15), taban=.2)
    P['uzgun'] = dict(L=r(-1, .36, -.30, .26), R=r(1, .36, -.30, .26), lean=(.10, 0, 0), bob=-.03, head=(.20, .06, 0), face=dict(smile=-.75, brow=.75, look=(0, -.4), squint=.15))
    P['sevinc'] = dict(L=r(-1, .74, -.10, 1.36), R=r(1, .74, -.10, 1.36), Lh='acik', Rh='acik', Lp=(.2, -1, 0), Rp=(-.2, -1, 0), lean=(-.04, 0, 0), sq=1.03, head=(-.10, 0, 0), face=dict(smile=1.0, brow=.9), taban=.4)
    P['telefon'] = dict(L=r(-1, .42, -.18, .28), R=r(1, .53, -.12, 1.36), Rh='tut', Rp=(-1, 0, 0), head=(0, .08, 0), face=dict(smile=.3, brow=.5))
    P['otur'] = dict(L=r(-1, .30, -.56, .26), R=r(1, .30, -.56, .26), Lp=(0, 0, -1), Rp=(0, 0, -1), bob=-.24, sit=True, feet=[(-.19, -.80, 0), (.19, -.80, 0)], face=dict(smile=.35, brow=.2))
    return P

def karakter(ad):
    sc = kur(W_, H_, 4); stüdyo(1.595); k = kisi(ad); P = poz_tablo(k.h); tel = box((0, 0, 0), (.10, .05, .36), mat('tel', '#1b1c22', .25, coat=.6), k.body, .02); tab = empty('tabure', None); wd = mat('ah', '#9a6236', .6); lathe([(0, .50), (.36, .50), (.38, .53), (.36, .57), (0, .57)], wd, tab, (0, .02, 0)); [box((x, y + .02, .25), (.06, .06, .5), wd, tab, .015) for x in (-.24, .24) for y in (-.2, .2)]
    k.root.rotation_euler = (0, 0, .38); tab.rotation_euler = (0, 0, .38)
    for ad_p, p in P.items():
        if ON and ad_p not in ON.split(','): continue
        if IST and not any(f'{ad}_{ad_p}' == q.rstrip('*') for q in IST): continue
        konus = not IST or f'{ad}_{ad_p}*' in IST
        p = dict(p); fc = p.pop('face'); tb = p.pop('taban', 0.); p.setdefault('feet', AYAK); tel.location = (.50, -.08, k.h + .42) if ad_p == 'telefon' else (0, 0, 500); tab.location = (0, 0, 0) if ad_p == 'otur' else (0, 0, 500)
        for m, (o, b) in enumerate(((0, 0), (.35, 0), (.85, 0), (0, 1))):
            if (ON and m not in (0, 2)) or (m in (1, 2) and not konus): continue
            k.pose(**p, face=dict(fc, open_=max(o, tb * (m != 3)) if m != 3 else tb, blink=b)); q = f'{ad}_{ad_p}_{m}'
            cek(sc, q) if m == 0 else cek_yuz(sc, q, f'{ad}_{ad_p}_0', (.12, .88, .26, .84) if ad_p == 'otur' else (.12, .88, .38, .97))
    if not ON and (not IST or f'{ad}_yuru' in IST):
        for i in range(8):
            ph = i / 8 * 2 * math.pi; a = .30; k.root.rotation_euler = (0, 0, 1.0); tel.location = tab.location = (0, 0, 500); h = k.h - 1.2
            k.pose(L=(-.46, -.10 + .30 * math.sin(ph), h + .34), R=(.46, -.10 - .30 * math.sin(ph), h + .34), lean=(.10, 0, 0), bob=.03 * abs(math.sin(ph)), feet=[(-.17, -a * math.sin(ph), max(0, math.cos(ph)) * .14), (.17, a * math.sin(ph), max(0, -math.cos(ph)) * .14)], face=dict(smile=.3, brow=.3), head=(0, 0, -.45)); cek(sc, f'{ad}_yuru_{i}')

def hayvanlar():
    sc = kur(W_, H_, 6); stüdyo(1.595)
    TUR['beyazat'] = dict(TUR['at'], ana='#efeae2', burun='#d9b8a8', koyu='#8d8478', corap=False, akitma=False); TUR['karaesek'] = dict(TUR['esek'], ana='#26242b', koyu='#0c0b0e')
    for t in ('at', 'beyazat', 'esek', 'karaesek', 'inek', 'okuz'):
        if all(os.path.exists(f'{LIB}/{t}_dur_{m}.png') for m in range(4)): continue
        h = Hayvan(t); h.root.rotation_euler = (0, 0, .5)
        for m, p in enumerate((dict(), dict(agiz=.4), dict(agiz=1, dis=1, boyun=(-.15, 0, 0), kas=.5), dict(goz=1))): h.pose(**p); cek(sc, f'{t}_dur_{m}')
        h.root.location = (0, 0, 500)
    # tavuk
    r = empty('tvk'); by = mat('ty', '#fbf5e8', .9, sheen=.6, bump=(24, .5, .03)); kr = mat('ibk', '#d8262f', .5); sr = mat('gaga', '#f2a53a', .4)
    sdfo(lambda p: smin(smin(ell(p, (0, .05, .62), (.32, .42, .32)), cap(p, (0, -.22, .75), (0, -.30, 1.12), .17, .14), .12), ell(p, (0, .45, .88), (.10, .16, .22)), .1), (-.45, -.6, .2), (.45, .75, 1.4), .02, by, r)
    for sg in (-1, 1): sphere((sg * .085, -.41, 1.17), .062, eye_mat('#5a3413'), r); box((sg * .13, .0, .18), (.04, .04, .36), sr, r, .01); box((sg * .13, -.08, .02), (.16, .22, .04), sr, r, .015); sphere((sg * .30, .08, .64), (.07, .26, .19), by, r)
    sdfo(lambda p: cap(p, (0, -.42, 1.08), (0, -.58, 1.05), .055, .012), (-.1, -.65, .95), (.1, -.3, 1.2), .01, sr, r); [sphere((0, -.36 + .09 * i, 1.27 + .02 * (i == 1)), (.035, .06, .08), kr, r, seg=20) for i in range(3)]; sphere((0, -.45, .97), (.035, .03, .06), kr, r, seg=16); r.rotation_euler = (0, 0, .6); r.scale = (1.15,) * 3
    [cek(sc, f'tavuk_dur_{m}') for m in range(1)]

def esyalar(ist=()):
    sc = kur(720, 720, 10); c = stüdyo(0, 2.4, 1); FF = fabric; gizli = []
    def yeni(): r = empty('e'); gizli.append(r); return r
    def bitir(r, ad, rot=(0, 0, .35)):
        r.rotation_euler = rot; (not ist or ad in ist) and cek(sc, ad); r.location = (0, 0, 500)
    met = mat('m', '#c5c9d0', .25, metal=1); wd = mat('ah', '#9a6236', .6); kir = mat('kr', '#d8392f', .35, coat=.6)
    r = yeni(); box((-.30, 0, 0), (.62, .34, .42), kir, r, .09); box((-.30, 0, .27), (.44, .08, .07), mat('sy', '#22242a', .5), r, .03); box((.50, 0, -.02), (1.05, .05, .20), met, r, .08); [box((.05 + .1 * i, 0, .10 * s), (.05, .06, .05), mat('zn', '#4a4d55', .4, metal=1), r, .01) for i in range(10) for s in (-1, 1)]; box((-.62, 0, .0), (.10, .09, .40), mat('sy', '#22242a', .5), r, .04); bitir(r, 'testere', (0, -.2, .15))
    r = yeni(); g = mat('hm', '#5f86a8', .22, metal=.55, coat=.8); gg = mat('hk', '#dfe9f0', .25, metal=.4, coat=.8)
    sdfo(lambda p: smin(ell(p, (0, 0, 0), (.78, .13, .20)), np.maximum(cap(p, (.72, 0, 0), (1.0, 0, .20), .05, .03), -9), .06), (-.9, -.2, -.3), (1.15, .2, .32), .014, g, r); sdfo(lambda p: smin(cap(p, (.72, 0, 0), (1.0, 0, -.22), .05, .03), cap(p, (.72, 0, 0), (1.0, 0, .22), .05, .03), .05), (.6, -.1, -.35), (1.1, .1, .35), .012, g, r); sphere((-.05, -.02, -.07), (.62, .125, .13), gg, r); sphere((-.54, -.105, .04), .062, eye_mat('#c9a13a'), r); bitir(r, 'hamsi', (0, .15, .15))
    r = yeni(); box((0, 0, 0), (1.3, .42, .82), mat('rd', '#a5562a', .45, coat=.4), r, .08); halka(r, (-.30, -.22, .0), .27, .03, met); sphere((-.30, -.20, 0), (.25, .03, .25), FF('hp', '#3a2c22', 'stripe', '#6b513c', 16), r); box((.33, -.21, .16), (.48, .03, .24), mat('kd', '#fff0c8', .4, emit=.5), r, .02); [sphere((.20 + .26 * i, -.23, -.17), (.075, .05, .075), mat('dg', '#f1e2c4', .3, coat=.5), r) for i in range(2)]; Tube(met, r, [(0, .014), (1, .010)], n=8, K=12, fold=0).set((.5, .05, .4), (.6, .05, .65), (.72, .05, .95)); bitir(r, 'radyo', (0, 0, .25))
    r = yeni(); lathe([(0, -.42), (.27, -.42), (.30, -.38), (.30, .20), (.18, .30), (.0, .30)], mat('ilc', '#e8792f', .2, coat=1), r); lathe([(0, .30), (.21, .30), (.21, .50), (0, .50)], mat('kpk', '#ffffff', .4), r); lathe([(.306, -.25), (.306, .12)], mat('et', '#fffaf0', .6), r); sphere((.42, -.2, -.38), (.10, .06, .06), mat('hp1', '#4fa3e0', .2, coat=1), r); sphere((.56, -.1, -.38), (.10, .06, .06), mat('hp2', '#ffffff', .2, coat=1), r); bitir(r, 'ilac')
    r = yeni(); [box((0, 0, -.12 + .075 * i), (1.25 - .01 * i, .82, .07), mat(f'k{i}', '#fbf6ea' if i % 2 else '#e9e0cc', .8), r, .01) for i in range(1)]; box((0, 0, .02), (1.1, .08, 1.35), mat('gz1', '#f7f1e0', .8), r, .01); box((0, -.05, .52), (.95, .02, .20), mat('gz2', '#2a2a2e', .7), r, 0); [box((-.26, -.05, .28 - .11 * i), (.44, .02, .035), mat('gz3', '#8b8780', .8), r, 0) for i in range(8)]; box((.26, -.05, .08), (.44, .02, .46), mat('gz4', '#b0aca2', .8), r, 0); [box((.26, -.05, -.24 - .11 * i), (.44, .02, .035), mat('gz3', '#8b8780', .8), r, 0) for i in range(3)]; r.children[0].hide_render = True; bitir(r, 'gazete', (0, .06, .2))
    r = yeni(); gm = mat('gg', '#23232a', .3, coat=.8); cm = mat('cc', '#bfe3f5', .05, coat=1); [halka(r, (sg * .36, 0, 0), .28, .045, gm) for sg in (-1, 1)]; [sphere((sg * .36, 0, 0), (.27, .03, .27), cm, r) for sg in (-1, 1)]; box((0, 0, .04), (.18, .05, .05), gm, r, .02); [box((sg * .66, .3, .05), (.045, .65, .05), gm, r, .015) for sg in (-1, 1)]; bitir(r, 'gozluk', (.1, 0, .2))
    r = yeni(); yl = mat('pr', '#5fae6a', .7); [(box((.04 * i, .02 * i, -.1 + .10 * i), (1.1, .5, .05), yl, r, .01, (0, .06 * i - .1, .12 * i))) for i in range(3)]; al = mat('al', '#ffc93a', .2, metal=1); [lathe([(0, 0), (.17, 0), (.17, .05), (0, .05)], al, r, (.35 - .08 * i, -.35, -.35 + .06 * i)) for i in range(4)]; box((.08, -.22, .125), (.35, .02, .02), yl, r, 0); bitir(r, 'para', (.5, 0, .2))
    r = yeni(); ab = mat('ank', '#f0b83a', .2, metal=1); halka(r, (-.40, 0, 0), .24, .06, ab); box((.22, 0, 0), (.85, .09, .10), ab, r, .03); [box((x, 0, -.13), (.09, .08, .20), ab, r, .02) for x in (.42, .58)]; bitir(r, 'anahtar', (0, .5, .2))
    r = yeni(); du = mat('dd', '#e0a24a', .4, coat=.6); Tube(du, r, [(0, .08), (.8, .08), (1, .15)], n=24, K=30, fold=0).set((-.75, 0, 0), (0, 0, 0), (.75, 0, 0)); [sphere((-.25 + .17 * i, -.075, .02), (.035, .02, .035), mat('dl', '#2a1a10', .6), r) for i in range(5)]; box((-.80, 0, 0), (.14, .10, .10), kir, r, .03); bitir(r, 'duduk', (0, -.4, .2))
    r = yeni(); lathe([(0, -.15), (.78, -.15), (.88, .10), (.85, .10), (.76, -.10), (0, -.10)], met, r); br = mat('br', '#dd9a3f', .55, bump=(14, .7, .05, 4)); [box((-.45 + .30 * i, -.45 + .30 * j, .0), (.27, .27, .22), br, r, .05) for i in range(4) for j in range(4) if abs(-.45 + .3 * i) + abs(-.45 + .3 * j) < .85]; bitir(r, 'borek', (.55, 0, .3))
    r = yeni(); cy = mat('cayr', '#c23a14', .10, coat=1, emit=.10); lathe([(0, -.45), (.24, -.45), (.27, -.38), (.24, -.22), (.20, -.05), (.235, .16), (.27, .27), (0, .27)], cy, r); lathe([(.27, .27), (.30, .42), (.285, .42), (.255, .27)], mat('camc', '#e9f4f8', .05, coat=1), r); lathe([(0, -.55), (.50, -.52), (.56, -.44), (.54, -.44), (.30, -.50), (0, -.50)], mat('tbk', '#fbfbf8', .2, coat=1), r); lathe([(.44, -.475), (.50, -.455)], mat('tbkr', '#d9322f', .3), r); bitir(r, 'cay', (.18, 0, 0))
    r = yeni(); lathe([(0, -.75), (.27, -.75), (.29, -.70), (.29, .10), (.12, .38), (.10, .72), (.125, .74), (.125, .80), (0, .80)], mat('sis', '#2f7a45', .08, coat=1), r); lathe([(.296, -.50), (.296, -.05)], mat('sise', '#f5ecd0', .6), r); bitir(r, 'sise', (0, .25, .2))
    r = yeni(); box((0, 0, -.55), (1.5, 1.2, .22), mat('bsk', '#e9edf2', .25, coat=.8), r, .09); box((0, 0, -.42), (1.25, .95, .05), mat('bsk2', '#3a4252', .5), r, .03); lathe([(0, .0), (.30, .0), (.30, .03), (0, .03)], mat('bsk3', '#ffffff', .3), r, (0, -.25, -.40)); box((0, -.30, -.35), (.02, .22, .02), kir, r, 0); bitir(r, 'baskul', (.30, 0, .15))
    r = yeni(); sdfo(lambda p: smin(rbox(p, (0, 0, 0), (.42, .12, .58), .10), rbox(p, (0, 0, .62), (.44, .03, .06), .02), .06), (-.6, -.3, -.8), (.6, .3, .8), .016, mat('pkt', '#e8b52e', .3, coat=.6), r); box((0, -.13, .0), (.62, .05, .50), mat('pkt2', '#1f1c1a', .5), r, .05); [sphere((.55 + .13 * i, -.1, -.55 + .06 * (i % 2)), (.05, .03, .085), mat('ckd', '#1c1916', .4, coat=.4), r, rot=(0, .6 * i, 0), seg=16) for i in range(3)]; [sphere((-.12 + .12 * i, -.17, .02), (.045, .025, .10), mat('ckd2', '#f5ecd8', .5), r, rot=(0, .4 * (i - 1), 0), seg=16) for i in range(3)]; bitir(r, 'cekirdek', (0, .08, .2))
    r = yeni(); tş = mat('mzr', '#cfcfc8', .7, bump=(12, .5, .04)); box((-.62, 0, .02), (.16, .80, 1.35), tş, r, .10); box((.75, 0, -.28), (.13, .60, .65), tş, r, .08); sphere((.10, 0, -.62), (.95, .50, .32), mat('tpr', '#5a3a22', .95, bump=(9, .9, .08, 5)), r); [sphere((-.35 + .3 * i, -.36 - .03 * (i % 2), -.38), (.07, .05, .07), mat(f'cck{i % 2}', ('#e8435a', '#ffd23a')[i % 2], .6), r, seg=14) for i in range(4)]; bitir(r, 'mezar', (.10, 0, -.45))
    r = yeni(); box((0, 0, 0), (1.15, .05, 1.45), mat('kgt', '#fffdf6', .8), r, .01); sg_ = mat('sgr', '#2a2a30', .7); box((-.05, -.04, 0), (.62, .03, .14), sg_, r, .02); box((-.05, -.055, 0), (.56, .03, .09), mat('sgr2', '#ffffff', .7), r, .01); box((.32, -.06, 0), (.14, .03, .12), mat('sgr3', '#e8792f', .6), r, .01); Tube(sg_, r, [(0, .02), (1, .012)], n=8, K=24, fold=0).set((-.38, -.05, .08), (-.55, -.05, .28), (-.30, -.05, .50)); bitir(r, 'kagit', (0, .08, .15))
    r = yeni(); box((0, 0, -.25), (1.1, .9, .85), mat('ev1', '#f5e3bd', .7), r, .03); [box((sg * .33, 0, .38), (.86, 1.15, .09), mat('ev2', '#d9432f', .6), r, .03, (0, sg * .72, 0)) for sg in (-1, 1)]; box((0, -.02, .28), (.62, .80, .40), mat('ev1', '#f5e3bd', .7), r, .02, (0, .785, 0)); box((-.22, -.46, -.36), (.26, .04, .60), mat('ev3', '#6b3f22', .5), r, .02); box((.24, -.46, -.18), (.32, .04, .32), mat('ev4', '#8fd0f7', .2, emit=.5), r, .02); bitir(r, 'ev_', (.08, 0, .4))
    r = yeni(); gd = mat('gdr', '#8a5630', .5, coat=.2); box((0, 0, 0), (1.35, .7, 1.95), gd, r, .05); [box((sg * .32, -.36, .02), (.60, .05, 1.75), mat('gdr2', '#a06a3c', .45, coat=.3), r, .04) for sg in (-1, 1)]; [sphere((sg * .07, -.41, .02), .04, mat('klp', '#d9b04a', .25, metal=1), r, seg=20) for sg in (-1, 1)]; bitir(r, 'dolap', (0, -.25, .35))
    r = yeni(); gv = mat('atmg', '#2f5fa8', .35, coat=.5); box((0, .1, 0), (1.05, .7, 2.0), gv, r, .07); box((0, -.27, .38), (.74, .05, .52), mat('atme', '#bfeaff', .3, emit=.9), r, .03); box((0, -.36, -.08), (.74, .26, .10), mat('atmk', '#cfd4dc', .3, metal=.6), r, .02); [box((-.2 + .13 * i, -.40 + .07 * j, -.02), (.09, .05, .03), mat('tus', '#ffffff', .5), r, .01) for i in range(3) for j in range(3)]; box((0, -.27, -.42), (.60, .06, .12), mat('yarik', '#14161c', .5), r, .02); box((0, -.36, -.42), (.44, .22, .03), mat('pr', '#5fae6a', .7), r, .005); box((0, -.27, .83), (.86, .06, .22), mat('atmy', '#ffd23a', .4, emit=.5), r, .03); bitir(r, 'atm', (0, 0, .25))
    r = yeni(); cv = mat('aycv', '#c98a2f', .3, metal=.7); box((0, 0, 0), (1.0, .10, 1.7), cv, r, .08); box((0, -.055, 0), (.82, .03, 1.52), mat('aycm', '#cfe9f7', .08, metal=.3, coat=1, emit=.25), r, .05); [box((-.12 + .22 * i, -.075, .25 - .1 * i), (.07 - .02 * i, .01, .9), mat('ayis', '#ffffff', .3, emit=.8), r, 0, (0, .5, 0)) for i in range(2)]; bitir(r, 'ayna', (0, 0, -.45))
    # zeminde duran büyük eşyalar: alt kenar = -1.0
    bk = mat('bkr', '#c9753c', .25, metal=.9); r = yeni(); lathe([(0, -1.0), (.35, -1.0), (.68, -.75), (.72, -.35), (.60, -.08), (.70, .0), (.66, .02), (.55, -.08), (.0, -.12)], bk, r); [halka(r, (sg * .74, 0, -.35), .13, .03, bk) for sg in (-1, 1)]; bitir(r, 'kazan', (0, 0, .2))
    # araba (yan, geniş kare ayrı ölçek)
    sc.render.resolution_x, sc.render.resolution_y = 1200, 720; c.data.sensor_fit = 'VERTICAL'; r = yeni(); r.scale = (.84,) * 3; bo = mat('oto', '#e8b52e', .2, coat=1); cam_ = mat('cm', '#a9cfe6', .08, coat=1); sy = mat('lst', '#1c1c20', .6)
    yt = yeni(); yt.scale = (.9,) * 3; aw = mat('yth', '#7a4a2a', .45, coat=.3); bz_ = fabric('yrg', '#3f6fae', 'dot', '#f5ecd8', 4, sheen=.6); box((0, 0, -.12), (3.5, 1.4, .16), aw, yt, .04); [box((x, 0, .0 if x < 0 else -.15), (.14, 1.5, 1.55 if x < 0 else 1.1), aw, yt, .06) for x in (-1.78, 1.78)]; cushion((0, 0, .08), (3.4, 1.35, .34), mat('dsk', '#fbf7ee', .8), yt); cushion((.45, -.02, .24), (2.5, 1.45, .30), bz_, yt); cushion((-1.25, 0, .36), (.75, 1.0, .34), mat('ystk', '#ffffff', .8, sheen=.4), yt); bitir(yt, 'yatak', (.06, 0, 0))
    sdfo(lambda p: smin(rbox(p, (0, 0, -.45), (1.95, .72, .36), .22), rbox(p, (-.10, 0, .12), (1.10, .62, .42), .26), .10), (-2.05, -.85, -.95), (2.05, .85, .65), .03, bo, r)
    for x0, x1 in ((-1.02, -.18), (-.06, .82)): box(((x0 + x1) / 2, -.63, .17), (x1 - x0, .04, .46), cam_, r, .06)
    for x in (-1.2, 1.2): t = empty('t', r, (x, -.62, -.76)); t.rotation_euler = (math.pi / 2, 0, 0); lathe([(0, .16), (.36, .16), (.40, .12), (.40, -.12), (0, -.12)], sy, t); lathe([(0, .19), (.20, .19), (.22, .15)], met, t)
    sphere((1.93, -.45, -.35), (.06, .16, .13), mat('far', '#fff6c8', .2, emit=2), r); box((-1.95, -.45, -.33), (.06, .26, .14), mat('stop', '#ff3a2a', .3, emit=1.5), r, .02); box((0, -.74, -.62), (3.2, .02, .05), met, r, .01); box((.30, -.73, -.25), (.18, .02, .04), met, r, .01); bitir(r, 'araba', (0, 0, -.12))

# ------------------------------------------------------------------ MEKÂNLAR (kamera ortak; ayak çizgisi y=0)
def mekan(ad):
    sc = kur(1296, 2304, 8); camera((0, -8.5, 1.9), (0, 0, 1.75), 36 * 8.5 / 8.0, 0); rn = np.random.default_rng(5)
    dis = ad in ('yayla', 'yol', 'sokak', 'deniz', 'gokyuzu', 'kisla', 'buz', 'gece'); 
    world({'cehennem': '#5a1a10', 'gece': '#1b2a5a', 'denizalti': '#1f7fb0', 'buz': '#bfe2f7'}.get(ad, '#6fbaf7' if dis else '#8d95ae'), {'gece': .55, 'denizalti': .8}.get(ad, 1.1 if dis else .45))
    if ad == 'gece': area((-4, -5, 6), (0, 0, 1), 3, 160, '#8fa8ff'); point((0, -.6, 4.0), 420, '#ffcf7a', .15)
    elif ad == 'denizalti': area((0, -4, 7), (0, 0, 0), 3, 700, '#bff0ff')
    elif dis: area((-5, -7, 8), (0, 0, 1), 3., 2300, '#fff0d2'); area((6, -5, 3), (0, 0, 1), 3, 350, '#bcd8ff')
    else: area((-3.2, -5.2, 4.8), (0, 0, 1.4), 2.4, 640, '#ffe6c8'); area((3.4, -4.2, 2.6), (0, 0, 1.4), 2.0, 220, '#b4ccff'); area((0, 1.0, 5.2), (0, 1.2, 1.), 1.6, 200, '#ffe6bf')
    cim = lambda: box((0, 8, -.05), (60, 40, .1), mat('cim', '#7fae4a', .95, bump=(7, .7, .08, 6)), bevel=0)
    def duvar(c, z=8., yerc='#a87447', sup='#f1e8da'):
        box((0, 2.4, z / 2), (14, .1, z), mat('dv', c, .9, bump=(30, .05, .01)), bevel=0); box((0, 2.33, .14), (14, .06, .28), mat('sp', sup, .5), bevel=.01); m = mat('yr', yerc, .5); box((0, -2, -.05), (14, 9, .1), m, bevel=0); ln = mat('ln', '#5a3a22', .8); [box((-5 + .55 * i, -2, .002), (.018, 9, .006), ln, bevel=0) for i in range(20)]
    def tepeler(c='#6fa052'):
        for x, y, r, h in ((-9, 17, 8, 6.5), (4, 21, 10, 8.5), (13, 17, 8, 5.5), (-2, 14, 7, 3.4)): sphere((x, y, -.4), (r, 4, h), mat('tp', c, .95, bump=(1.5, .5, .2, 5)), seg=48)
    def agac(x, y, s=1.):
        box((x, y, 1. * s), (.28 * s, .28 * s, 2.2 * s), mat('ag', '#6b4426', .9), None, .08); [sphere((x + a * s, y, z * s), r * s, mat('yp', '#3f8a45', .9, sheen=.4, bump=(6, .8, .1, 4)), seg=24) for a, z, r in ((0, 2.7, .95), (.55, 2.3, .65), (-.55, 2.35, .7), (.1, 3.4, .65))]
    def cam(p, q): sphere((p[0], p[1], q * .5), (q * .28, q * .28, q * .5), mat('cam', '#2f6b45', .9, sheen=.3, bump=(8, .8, .1, 4)), seg=20)
    def ev(x, y, s, c='#8a5630', cc='#b8442f'):
        r = empty('ev', None, (x, y, 0)); r.scale = (s,) * 3; box((0, 0, 1.3), (3, 2, 1.9), mat('ev', c, .8, bump=(4, .3, .05)), r, .03); box((0, 0, .2), (3.1, 2.1, .5), mat('ts', '#b9ab98', .9, bump=(8, .5, .05)), r, .05); [box((sg * .86, 0, 2.72), (2.05, 2.5, .12), mat('ct', cc, .8, bump=(10, .5, .05)), r, .03, (0, sg * .55, 0)) for sg in (-1, 1)]; [(box((a, -1.02, 1.45), (.62, .05, .72), mat('pn', '#f5ecd8', .5), r, .02), box((a, -1.05, 1.45), (.48, .04, .58), mat('cmm', '#ffdf90', .3, emit=.8), r, .01)) for a in (-.85, .85)]; box((0, -1.02, 1.0), (.62, .06, 1.35), mat('kp', '#4a2c18', .6), r, .02)
    def pencere(x, z, w=1.2, h=1.3): box((x, 2.36, z), (w + .16, .08, h + .16), mat('pc', '#f7efdf', .5), None, .03); box((x, 2.31, z), (w, .05, h), mat('gk', '#9fd4f7', .5, emit=1.2), None, 0); box((x, 2.27, z), (.06, .05, h), mat('pc', '#f7efdf', .5), None, .01); box((x, 2.27, z), (w, .05, .06), mat('pc', '#f7efdf', .5), None, .01)
    if ad == 'yayla':
        cim(); tepeler(); ev(-1.9, 7, 1.0); [cam((x, y), h) for x, y, h in ((3.2, 7, 4.2), (4.2, 8, 5.), (2.4, 9, 4.4), (-5.2, 9, 4.8), (5.3, 9, 4.5))]; cy = mat('cay', '#4d9440', .9, sheen=.4, bump=(9, .9, .1, 4)); [sphere((-3 + .75 * i + .3 * (j % 2), 2.6 + j * .8, .18), (.42, .34, .36), cy, seg=20) for i in range(10) for j in range(2) if not (j == 1 and i in (3, 4))]
    elif ad == 'yol':
        cim(); tepeler(); box((0, -.2, -.03), (60, 4.4, .1), mat('asf', '#5a5d66', .9, bump=(20, .3, .02)), bevel=0); [box((-9 + 2.2 * i, -1.15, .022), (1.1, .12, .01), mat('sr', '#ffffff', .7), bevel=0) for i in range(9)]; [box((-8 + 1.6 * i, 2.5, .38), (.12, .1, .75), mat('br', '#dcdfe4', .5), None, .02) for i in range(11)]; box((0, 2.44, .62), (30, .05, .24), mat('br', '#dcdfe4', .4, metal=.4), None, .02); agac(-3.6, 5.5); agac(3.4, 6.2, 1.2); box((1.45, 2.9, 1.4), (.09, .09, 2.8), mat('dr', '#8b8f98', .5, metal=.6)); box((1.45, 2.84, 3.05), (2.0, .06, .75), mat('tb', '#1f6fbf', .5), None, .05); o = bpy.data.curves.new('t', 'FONT'); o.body = 'TRABZON'; o.size = .36; o.align_x = o.align_y = 'CENTER'; o.extrude = .01; to = link(bpy.data.objects.new('t', o)); to.location = (1.45, 2.79, 3.05); to.rotation_euler = (math.pi / 2, 0, 0); o.materials.append(mat('bz', '#ffffff', .5))
    elif ad in ('sokak', 'gece'):
        g = ad == 'gece'; box((0, 0, -.05), (30, 14, .1), mat('kld', '#b7a78e' if not g else '#7d7a88', .9, bump=(5, .7, .06, 3)), bevel=0); renk = ('#e8b87a', '#d98a6a', '#a8c4b0', '#f0dcb0')
        for i, x in enumerate((-3.6, -.9, 1.8, 4.5)):
            box((x, 4.2, 3.2), (2.66, 1.6, 6.4 + .5 * (i % 2)), mat('bn', renk[i], .9, bump=(20, .15, .02)), None, .03)
            for z in (2.7, 4.6): [(box((x + a, 3.36, z), (.66, .08, 1.0), mat('pn', '#fbf3e2', .5), None, .02), box((x + a, 3.32, z), (.50, .06, .84), mat('cmg' if g else 'cmn', '#ffd27a' if (g and (i + int(z)) % 2) else '#6f93b0' if not g else '#2a3558', .2, emit=1.2 if g and (i + int(z)) % 2 else 0), None, .01)) for a in (-.6, .6)]
            box((x - .5, 3.36, .95), (.85, .10, 1.9), mat('kpp', ('#3f7f78', '#7a3f2a')[i % 2], .5), None, .03); box((x + .55, 3.0, 2.0), (1.3, .9, .08), F1 if (F1 := fabric(f'tn{i}', '#ffffff', 'stripe', ('#d9322f', '#2f6fbf')[i % 2], 5)) else None, None, .02, (.35, 0, 0))
        box((-1.75, 2.2, 1.9), (.12, .12, 3.8), mat('dr', '#2a2f3a', .4, metal=.5)) ; sphere((-1.75, 2.2, 3.95), .24, mat('lmb', '#ffe2a0', .3, emit=9 if g else .6)); 
        if g: sphere((1.9, 14, 9.6), .8, mat('ay', '#fff3cf', .9, emit=2.2))
    elif ad == 'deniz':
        su = mat('su', '#2f8fc0', .12, coat=.6, bump=(2.2, .6, .25, 4)); box((0, 10, -.25), (80, 60, .1), su, bevel=0); [sphere((x, 38, -.6), (r, 3, h), mat('tp', '#4f8a52', .95), seg=48) for x, r, h in ((-14, 14, 9), (6, 16, 11.5), (22, 13, 8))]; kb = mat('kyk', '#d8432f', .4, coat=.4); ic = mat('kic', '#a9713f', .7)
        sdfo(lambda p: smax(smax(ell(p, (0, 0, .75), (2.55, 1.05, 1.05)), p[..., 2] - .55, .03), -ell(p, (0, 0, .86), (2.35, .90, .86)), .03), (-2.6, -1.1, -.35), (2.6, 1.1, .62), .04, ic, None); sdfo(lambda p: smax(np.abs(ell(p, (0, 0, .75), (2.58, 1.08, 1.05))) - .03, np.maximum(p[..., 2] - .60, .05 - p[..., 2]), .02), (-2.7, -1.2, -.05), (2.7, 1.2, .68), .035, kb, None); box((0, -1.0, .30), (3.0, .05, .08), mat('bz', '#ffffff', .5), None, .02); [sphere((x, y, z), (r, r * .5, r * .42), mat('blt', '#ffffff', 1, emit=.35), seg=24) for x, y, z, r in ((-6, 30, 17, 2.4), (-4, 30, 17.4, 2.), (8, 30, 20, 2.6), (10, 30, 19.6, 2.))]
    elif ad == 'denizalti':
        box((0, 3, -.05), (40, 24, .1), mat('km', '#d9c48a', .95, bump=(2, .8, .1, 4)), bevel=0); box((0, 12, 6), (50, .1, 24), mat('mv', '#1f86b8', 1), bevel=0); ys = mat('ys', '#2f9a5a', .6, sheen=.3)
        for i in range(16): x = rn.uniform(-4, 4); y = rn.uniform(1.4, 4); h = rn.uniform(1.2, 3.8); Tube(ys, None, [(0, .09), (.6, .10), (1, .01)], n=10, K=30, fold=.0).set((x, y, 0), (x + rn.uniform(-.5, .5), y, h * .5), (x + rn.uniform(-.3, .3), y, h))
        [sphere((rn.uniform(-3.5, 3.5), rn.uniform(1.5, 3), .1), (rn.uniform(.3, .7), .4, rn.uniform(.25, .6)), mat('ky', '#7d8a94', .9, bump=(5, .6, .08)), seg=24) for _ in range(9)]; mr = mat('mr', '#ff7a5a', .6); [Tube(mr, None, [(0, .10), (1, .05)], n=12, K=16, fold=0).set((x, 1.6, 0), (x + a * .4, 1.6, .5), (x + a, 1.6, 1.0)) for x in (-1.5, 2.0) for a in (-.45, -.1, .35)]; kb = mat('kb', '#dff6ff', .05, coat=1, emit=.15); [sphere((rn.uniform(-2, 2), 1.0, rn.uniform(1.5, 6.5)), rn.uniform(.04, .13), kb, seg=16) for _ in range(26)]
    elif ad == 'gokyuzu':
        bl = mat('blt', '#ffffff', 1, sss=0, emit=.30); [sphere((x + a * r, y, z + b * r), (r * k, r * k * .7, r * k * .75), bl, seg=28) for x, y, z, r in ((-2.4, 4, 5.4, .7), (2.3, 5, 3.8, .9), (-2.5, 4, .6, .9), (1.6, 6, -.9, 1.1), (.4, 9, 6.9, .8)) for a, b, k in ((0, 0, 1), (.9, -.1, .75), (-.9, -.12, .7), (.4, .45, .7), (-.4, .4, .65))]
    elif ad == 'kisla':
        box((0, 0, -.05), (40, 24, .1), mat('tpk', '#c9a871', .95, bump=(6, .5, .05, 5)), bevel=0); tepeler('#7f9a5a'); box((0, 6, 1.7), (12, 2, 3.4), mat('kbn', '#c8c39a', .9, bump=(20, .15, .02)), None, .03); box((0, 5.9, 3.6), (12.6, 2.7, .3), mat('kct', '#7a4a35', .8), None, .05); [(box((x, 4.98, 2.0), (.9, .06, 1.0), mat('pn', '#f7f1e2', .5), None, .02), box((x, 4.95, 2.0), (.72, .05, .82), mat('cmn', '#5f7f98', .2), None, .01)) for x in (-4.2, -2.6, 2.6, 4.2)]; box((0, 4.98, 1.15), (1.3, .08, 2.3), mat('kpp', '#4f5a38', .5), None, .03); box((-1.55, 3.2, 2.9), (.09, .09, 5.8), mat('dr', '#e6e8ec', .3, metal=.5)); box((-.75, 3.2, 5.2), (1.5, .03, 1.0), mat('bay', '#d9262f', .7, sheen=.4), None, .01); km = mat('kum', '#b89a63', .95, bump=(16, .5, .03)); [cushion((1.3 + .62 * i + .3 * (j % 2), 2.4, .16 + .26 * j), (.66, .42, .30), km) for j in range(4) for i in range(4 - j // 2)]
    elif ad == 'buz':
        box((0, 4, -.05), (40, 30, .1), mat('bz', '#d4eefb', .10, coat=1, bump=(1.2, .12, .03, 3)), bevel=0); box((0, 6, .55), (40, .3, 1.1), mat('kn', '#ffffff', .5), None, .05); box((0, 5.83, .55), (40, .05, .22), mat('kn2', '#d9322f', .5), bevel=0); [cam((x, 9 + (i % 2)), 4.2 + (i % 3)) for i, x in enumerate(np.linspace(-6, 6, 8))]; kr_ = mat('kar', '#ffffff', .95, bump=(5, .5, .05)); [sphere((x, 5.4, 0), (1.2, .6, .4), kr_, seg=24) for x in (-3.5, 3.2)]; lathe([(0, .01), (.34, .01), (.38, .06), (.42, .01)], mat('dlk', '#1f5f8a', .1, coat=1), None, (.95, -.9, .0))
    elif ad == 'klinik':
        duvar('#bfe0d8', yerc='#dfe6e6'); pencere(-1.35, 3.1); box((1.0, 2.33, 3.0), (1.1, .04, 1.5), mat('kgt', '#ffffff', .6), None, .02)
        for j, (s_, z) in enumerate((('E', .50), ('F P', .30), ('T O Z', .20))): o = bpy.data.curves.new('t', 'FONT'); o.body = s_; o.size = z; o.align_x = o.align_y = 'CENTER'; to = link(bpy.data.objects.new('t', o)); to.location = (1.0, 2.29, 3.42 - .42 * j); to.rotation_euler = (math.pi / 2, 0, 0); o.materials.append(mat('sy', '#1c1c20', .6))
        box((-2.0, 1.6, .55), (1.5, .9, .16), mat('sd', '#f7f7f5', .6), None, .06); [box((x, 1.6, .25), (.06, .06, .5), mat('mt', '#c5c9d0', .3, metal=1)) for x in (-2.6, -1.4)]; box((2.0, 1.95, .9), (1.0, .6, 1.8), mat('dlp', '#ffffff', .5), None, .03); box((2.0, 1.62, 1.1), (.10, .03, .36), mat('hc', '#d9262f', .5), None, .01); box((2.0, 1.62, 1.1), (.36, .03, .10), mat('hc', '#d9262f', .5), None, .01)
    elif ad == 'oda':
        duvar('#b9c4dc', yerc='#b07c4c'); pencere(-1.2, 3.2, 1.0, 1.4); pd = fabric('prd2', '#5a6aa8', sheen=.5); [box((x, 2.2, 3.1), (.35, .10, 2.0), pd, None, .05) for x in (-1.95, -.45)]; box((0, .1, .012), (3.8, 2.2, .03), fabric('hl2', '#6a5aa0', 'dot', '#e8dcf5', 2.5, sheen=.8, weave=.7), bevel=.012); gd = mat('gdr', '#8a5630', .5, coat=.2); box((1.45, 2.0, 1.55), (1.7, .6, 3.1), gd, None, .04); [box((1.45 + sg * .41, 1.68, 1.6), (.76, .05, 2.8), mat('gdr2', '#a06a3c', .45, coat=.3), None, .04) for sg in (-1, 1)]; [sphere((1.45 + sg * .08, 1.63, 1.6), .045, mat('klp', '#d9b04a', .25, metal=1), seg=20) for sg in (-1, 1)]
    elif ad == 'cehennem':
        box((0, 0, -.05), (40, 24, .1), mat('kya', '#5a2a22', .95, bump=(3, .9, .15, 5)), bevel=0); lv = mat('lav', '#ff7a1a', .5, emit=3.2, bump=(2, .4, .1)); [sphere((x, y, .0), (r, r * .5, .05), lv, seg=40) for x, y, r in ((-2.6, 3.2, 1.3), (2.4, 4.2, 1.7), (.2, 6.5, 2.4))]; box((0, 11, 5), (50, .2, 24), mat('dvc', '#4a1712', 1, emit=.25), bevel=0); ky_ = mat('kya2', '#3a1a16', .95, bump=(3, .9, .15, 5)); [lathe([(r, 0), (r * .7, h * .4), (r * .35, h * .75), (.02, h)], ky_, None, (x, y, 0)) for x, y, r, h in ((-3.0, 6, 1.2, 5.6), (3.1, 6.5, 1.4, 6.6), (-1.3, 8, 1.0, 3.6), (1.4, 8.5, 1.1, 4.4))]
        for i in range(16): x = rn.uniform(-3.4, 3.4); y = rn.uniform(3.2, 6.5); h = rn.uniform(.7, 2.0); sdf_a = lathe([(.02, 0), (.20 * h, .12 * h), (.22 * h, .30 * h), (.10 * h, .68 * h), (.005, h)], mat('alv' + str(i % 2), ('#ffb02a', '#ff5a1a')[i % 2], .6, emit=3.0), None, (x, y, 0))
    elif ad == 'ev':
        duvar('#d9a878'); pencere(0, 3.1, 1.3, 1.4); pd = fabric('prd', '#b8402f', 'stripe', '#e8c27a', 3); [box((sg * 1.0, 2.2, 3.05), (.5, .10, 1.9), pd, None, .05) for sg in (-1, 1)]; box((0, .2, .012), (3.6, 2.4, .03), fabric('hl', '#a8322f', 'dot', '#f0d9a0', 2.5, sheen=.8, weave=.7), bevel=.012); sf = fabric('knp', '#4f7a6a', sheen=.55, weave=.35); box((0, 1.75, .30), (2.9, .9, .40), sf, None, .09); [cushion((x, 1.65, .56), (.95, .85, .24), sf) for x in (-.95, 0, .95)]; box((0, 2.12, .85), (2.9, .28, .75), sf, None, .12); [box((x, 1.72, .52), (.26, .95, .72), sf, None, .1) for x in (-1.5, 1.5)]; lathe([(0, 0), (.24, 0), (.26, .45), (.22, .75), (.10, .85), (.09, 2.2), (.09, 6)], mat('sb', '#33353b', .4, metal=.6), None, (2.35, 1.7, .3)); sphere((-1.75, 2.33, 3.5), (.26, .04, .26), mat('sat', '#fff6dc', .5)); halka(empty('q'), (-1.75, 2.30, 3.5), .27, .035, mat('st2', '#8a5630', .4))
    elif ad == 'dukkan':
        duvar('#e8cf9a'); wd = mat('rf', '#8a5630', .6); 
        for z in (1.3, 2.3, 3.3): box((0, 2.05, z), (4.6, .55, .07), wd, None, .02); [box((x, 2.0, z + .035 + h / 2), (rn.uniform(.22, .36), .3, h), mat(f'kt{rn.integers(9)}', ('#d9322f', '#2f6fbf', '#f0b83a', '#3f8a5a', '#fff3dc', '#7a4a8a')[rn.integers(6)], .5), None, .03) for x in np.arange(-2.1, 2.2, .42) for h in [rn.uniform(.3, .65)]]
        [box((x, 2.1, 2.0), (.09, .55, 4.), wd, None, .02) for x in (-2.3, 2.3)]
    elif ad == 'ucak':
        box((0, 2.2, 3), (16, .1, 8), mat('gv', '#eef0f3', .5), bevel=0); box((0, -2, -.05), (16, 9, .1), fabric('hli', '#35507f'), bevel=0); box((0, 2.12, .9), (16, .05, 1.4), mat('gva', '#c9d2e0', .5), bevel=0)
        for x in (-2.1, -.7, .7, 2.1): sphere((x, 2.15, 2.55), (.30, .05, .40), mat('cv', '#c5ccd8', .4), seg=32); sphere((x, 2.11, 2.55), (.23, .04, .33), mat('gk', '#8fcdf7', .5, emit=1.3), seg=32)
        box((0, 1.75, 4.6), (16, .9, .8), mat('dlp', '#dfe3ea', .4), None, .15); kl = fabric('ktk', '#2f5fa8', sheen=.6); [(box((x, 1.35, .45), (.95, .85, .35), kl, None, .1), box((x, 1.68, 1.15), (.95, .28, 1.5), kl, None, .13), box((x, 1.52, 1.78), (.60, .10, .32), mat('bsl', '#ffffff', .7), None, .05)) for x in (-1.85, -.62, .62, 1.85)]
    elif ad == 'tren':
        box((0, 2.2, 3), (16, .1, 8), mat('gv', '#a8683a', .6, bump=(3, .3, .03)), bevel=0); box((0, -2, -.05), (16, 9, .1), mat('yr', '#6b4a32', .7), bevel=0); box((0, 2.13, 3.0), (3.4, .08, 1.9), mat('pc', '#e8d2a8', .5), None, .05); box((0, 2.09, 3.0), (3.1, .06, 1.6), mat('gk', '#8fd0f7', .5, emit=1.1), bevel=0); [sphere((x, 2.09, 2.25), (r, .03, h), mat('tp2', '#5f9a4a', .9, emit=.25), seg=32) for x, r, h in ((-.9, .75, .5), (.35, 1.0, .75), (1.1, .5, .4))]; box((0, 2.05, 3.0), (.09, .06, 1.7), mat('pc', '#e8d2a8', .5)); kl = fabric('ktk', '#8a2f3a', sheen=.6); box((0, 1.55, .45), (4.8, .85, .40), kl, None, .1); box((0, 1.95, 1.15), (4.8, .25, 1.2), kl, None, .1); box((0, 1.8, 4.6), (16, .6, .08), mat('rf', '#d0a86a', .3, metal=.7)); [box((x, 1.75, 4.95), (.8, .5, .6), mat(f'v{x}', c, .6), None, .08) for x, c in ((-1.3, '#4a6a4a'), (.2, '#a8742f'), (1.4, '#3f4f7a'))]
    elif ad == 'merdiven':
        duvar('#cfc6b4', yerc='#a8a196'); st = mat('bsm', '#ddd6c8', .7); 
        for i in range(12): box((-2.6 + .5 * i, 1.75, .14 + .28 * i), (.52, 1.1, .28 + .56 * i * 0 + .28), st, None, .02); box((-2.6 + .5 * i, 1.2, .9 + .28 * i), (.05, .05, 1.2), mat('krk', '#3a3f4a', .4, metal=.6))
        o = box((.15, 1.2, 3.05), (6.4, .09, .09), mat('kpt', '#7a4a2a', .5), None, .03, (0, -.5105, 0)); box((-1.7, 2.32, 4.6), (.9, .05, .55), mat('tbl', '#2f6fbf', .5), None, .05); o = bpy.data.curves.new('t', 'FONT'); o.body = 'KAT'; o.size = .32; o.align_x = o.align_y = 'CENTER'; to = link(bpy.data.objects.new('t', o)); to.location = (-1.7, 2.27, 4.6); to.rotation_euler = (math.pi / 2, 0, 0); o.materials.append(mat('bz', '#ffffff', .5))
    elif ad == 'mahkeme':
        duvar('#d8c8a4'); wd = mat('ks', '#6b3f22', .45, coat=.3); box((0, 2.2, 1.2), (14, .2, 2.4), wd, None, .03); [box((x, 2.08, 1.2), (.9, .06, 1.8), mat('ks2', '#7f4d2a', .45, coat=.3), None, .04) for x in np.arange(-3.3, 3.4, 1.1)]; box((.9, 1.5, .85), (2.4, .7, 1.7), wd, None, .04); box((.9, 1.45, 1.74), (2.6, .85, .09), mat('ks2', '#7f4d2a', .4, coat=.4), None, .03); al = mat('trz', '#d9a93a', .25, metal=1); box((0, 2.3, 4.2), (.07, .05, 1.3), al, None, .02); box((0, 2.28, 4.75), (1.5, .05, .06), al, None, .02); [(lathe([(0, 0), (.16, .02), (.28, .12), (.27, .13), (.15, .04), (0, .03)], al, None, (sg * .7, 2.15, 4.15)), [Tube(al, None, [(0, .008), (1, .008)], n=6, K=8, fold=0).set((sg * .7, 2.24, 4.74), (sg * .7 + a * .5, 2.2, 4.5), (sg * .7 + a, 2.15, 4.28)) for a in (-.26, .26)]) for sg in (-1, 1)]
    elif ad == 'ahir':
        duvar('#9a5f38', yerc='#c99a55', sup='#5c351d'); ln = mat('dl', '#4a2a16', .9); [box((-4 + .5 * i, 2.34, 4), (.025, .03, 8), ln, bevel=0) for i in range(17)]; pencere(1.0, 3.1); kr = mat('krs', '#5c351d', .7); [box((x, 2.2, 4), (.26, .26, 8), kr, None, .03) for x in (-2.0, 2.4)]; box((0, 2.2, 4.4), (12, .3, .3), kr, None, .03); ck = mat('ct', '#b98a55', .7); [box((0, 1.6, z), (12, .09, .18), ck, None, .03) for z in (.55, 1.0)]; sm = mat('smn', '#e3b84f', .8, sheen=.4); P = []
        for _ in range(1100): x, y = rn.uniform(-3, 3), rn.uniform(-3.4, 1.5); a = rn.random() * 3.14; d = V(math.cos(a), math.sin(a), .1) * .09; P.append([V(x, y, .012) - d, V(x, y, .02), V(x, y, .012) + d])
        strands('yer', np.array(P), .007, sm); [(sphere((x, 1.9, 0), (r, r * .6, r * .7), mat('smy', '#dcae48', .9, bump=(16, 1., .08, 5)), seg=32)) for x, r in ((-2.0, .95), (2.3, .7))]
    cek(sc, 'm_' + ad, False)

if __name__ == '__main__':
    z = time.time(); ne = sys.argv[1]
    if ne == 'karakter': [(karakter(a), print('##', a, round(time.time() - z), flush=True)) for a in sys.argv[2:]]
    elif ne == 'hayvan': hayvanlar()
    elif ne == 'esya': esyalar(sys.argv[2:])
    elif ne == 'mekan': [(mekan(a), print('##', a, round(time.time() - z), flush=True)) for a in sys.argv[2:]]
    print('## bitti', ne, round(time.time() - z))
