# Oyunculuk: her cümlenin sahnesi. sahne3d.py içinden çalıştırılır.
AS = dict(skin='#dd9b72')
def isik(ad):
    for k in ISIK:
        for l in ISIK[k]: l.hide_render = k != ad
def mekan(ad):
    for k, c in SET.items():
        if k != 'isik': c.hide_render = k != ad
def usta(t, **k):
    for i, u in enumerate(USTA):
        d = dict(kafa=(0, .12 * math.sin(t * 2.3 + i * 2), 0), kulak=.05 * math.sin(t * 4 + i), goz=kirp(t, i * .8), sq=nf(t, i), kuyruk=.4 * math.sin(t * 8 + i), kas=.3); d.update({a: (b[i] if isinstance(b, list) else b) for a, b in k.items()}); u.pose(**d)
def kovaya(p, egim=(0, 0, 0), alt=-.70):
    kova.location = p + Vector((0, 0, alt)); kova.rotation_euler = egim
SAAT = [(-.9, 2.1, .3), (.95, 2.3, -.4), (-2.0, 3.0, .6), (2.1, 3.2, -.5), (-.1, 3.4, .1), (-1.35, 4.5, .4), (1.2, 4.7, -.2), (2.8, 5.0, -.6), (-2.8, 5.2, .7), (0, 5.8, 0), (-1.7, 6.8, .3), (1.8, 6.9, -.3), (3.4, 7.2, -.5), (-3.5, 7.4, .5), (.3, 8.0, .2), (-.9, 9.2, .1), (2.6, 9.4, -.4), (-2.6, 9.6, .4), (1.1, 10.2, 0), (4.4, 9.6, -.3), (-4.4, 9.9, .3), (.1, 11.6, 0), (3.2, 11.8, -.2), (-3.2, 12, .2)]

def sahne(T):
    t = T; m = min(1., M(t))
    for o in KUCUK: o.location = (0, 90, 0)
    for r in [*OY.values(), *HV.values()]: r.location = (0, 90, 0)
    for e in SURU: e.location = (0, 90, 0)
    for o in [*yh, yg]: o.hide_render = True
    kyog.hide_render = False; onluk.hide_render = False; gzl.scale = (1e-4,) * 3; kova.rotation_euler = (0, 0, 0); aga.head.cfg['skin'] = AS['skin']; HV['koyun'].scale = (1,) * 3
    GUN = ('#cfeaff', '#2f8fe6', 1.0)

    if t < 7.8:        # 1) ağa sürüyü teslim ediyor
        mekan('yayla'); isik('gun'); gok(*GUN); usta(t, agiz=[.5 * hop(t, 5.0, .5), .5 * hop(t, 5.5, .5)], bak=(0, 0), faltasi=.2)
        if t < 4.2 or t >= 5.95:
            y2 = t >= 5.95
            for i, (x, y, r) in enumerate(SAAT): suru(i, YX + x, y, .05 * abs(math.sin(t * 5 + i * 1.7)) * (i % 3 == 0), r + .1 * math.sin(t + i))
            kol = K(t, (1.0, 0), (1.5, 1), (2.6, 1), (3.0, .35)); say = K(t, (2.9, 0), (3.3, 1))
            koy(aga.root, YX - .82, -.35, .55 if not y2 else .85)
            if not y2:
                aga.pose(L=(-.62 - .10 * kol, -.40, .42 + .50 * kol + .04 * m), R=(.36 + .10 * say, -.62, .38 + .25 * say + .05 * m), Lh='acik', Rh='isaret' if say > .5 else 'acik', Lp=(.2, -.6, .8), Rp=(-.2, -.6, .8), lean=(-.03, .05 * math.sin(t * 2), .06 * math.sin(t * 1.7)), sq=nf(t), head=(-.05 + .05 * m, .06 * math.sin(t * 3), .12), feet=AYAK, face=dict(open_=m * .75, smile=.85, brow=.6 + .3 * m, look=(.5, 0), blink=kirp(t), squint=.15))
            else:
                v_ = K(t, (5.95, 0), (6.2, 1)); vur = hop(t, 6.35, .3) + hop(t, 6.85, .3); aga.pose(R=(.52, -.66 + .06 * vur, .92 - .13 * vur), L=(-.5, -.25, .30), Rh='acik', Lh='yumruk', Rp=(0, 0, -1), lean=(.05, 0, 0), head=(0, .05 * math.sin(t * 5), .05), feet=AYAK, face=dict(open_=m * .7, smile=1., brow=.7, look=(.5, -.1), squint=.3, blink=kirp(t)), sq=nf(t))
            es = hop(t, 6.37, .3) + hop(t, 6.87, .3) if y2 else 0
            koy(cob.root, YX + .86, -.30, -.60); cob.pose(L=(-.14, -.50, .62), R=(.12, -.50, .56), Lh='rahat', Rh='rahat', Lp=(1, .3, .2), Rp=(-1, .3, .2), lean=(.10 + .05 * math.sin(t * 5) * (t < 4.2) + .06 * es, 0, 0), sq=nf(t, 1) - .07 * es, head=(.08 + .10 * max(0, math.sin(t * 5)), 0, -.12), feet=AYAK, face=dict(smile=.55, brow=.8, look=(-.5, .25), blink=max(kirp(t, 1), min(1, es)), wide=.2))
            koy(koyun.root, YX + .10, .75, .1, .10 * hop(t, 3.3, .4)); koyun.pose(bak=(.6 * math.sin(t * 2.2), .2), faltasi=.4, kas=.5, kafa=(-.1, .15 * math.sin(t * 2.6), .3 * math.sin(t * 2.2)), agiz=.3 * hop(t, 3.3, .5), goz=kirp(t, 2), sq=nf(t), kuyruk=.5 * math.sin(t * 9))
            u = K(t, (1, 0), (4.2, 1)) if not y2 else K(t, (5.95, 0), (7.8, 1)); kam((YX, -7.6 + .7 * u, 2.9), (YX, 0, 1.62 if not y2 else 1.66), 47 if not y2 else 53)
        else:          # sürü: yüz tane
            u = K(t, (4.2, 0), (5.95, 1))
            for i, (x, y, r) in enumerate(SAAT): z = 4.2 + .05 * i; suru(i, YX + x * .95, y - 1.7, .55 * hop(t, 4.25 + (i * .37) % 1.0, .38), .25 * math.sin(i * 2.1) + .1 * math.sin(t * 3 + i))
            koy(koc.root, YX + 0, -1.0, .05 * math.sin(t * 3), .12 * hop(t, 5.1, .35)); koc.pose(agiz=.75 * hop(t, 5.1, .6), faltasi=.4, kas=.8, kafa=(-.08, .1 * math.sin(t * 3), 0), bak=(0, 0), dis=1, goz=kirp(t, .6), sq=nf(t)); kam((YX, -7.4 + .5 * u, 2.7 + .7 * u), (YX, 1.2, 1.25 + .1 * u), 47)
    elif t < 13.55:    # 2) köylü bir kova yoğurtla yolda
        mekan('koy'); isik('gun'); gok(*GUN); u = (t - 9.72) / 3.83; ph = t * 8.; x = -1.75 + 1.9 * u; koy(cob.root, x, -.35, 1.05); w = math.sin(ph); cob.pose(R=(.44, -.34 + .05 * w, .28 + .03 * abs(w)), L=(-.40, -.20 - .26 * w, .30), Rh='yumruk', Lh='rahat', Rp=(-1, .2, 0), lean=(.07, .06 * w, .05 * w), bob=.05 * abs(math.sin(ph)), head=(-.04, .08 * w, -.55), feet=yuru(ph, .27), face=dict(smile=.9, brow=.7, open_=.12 + .12 * abs(w), look=(.1 + .5 * K(t, (11.6, 0), (12.0, 1), (13, 1), (13.3, 0)), -.5 * K(t, (12.0, 0), (12.3, 1), (13, 1), (13.3, 0))), blink=kirp(t), squint=.15))
        p = yer(cob, (.44, -.40 + .05 * w, .24 + .03 * abs(w))); kovaya(p, (.12 * w, .10 * math.sin(ph + .6), 1.05))
        for k in range(3): q = (t * 2.2 + k / 3) % 1; ydam[k].location = kova.location + Vector((.22 * math.cos(k * 2 + t), -.15 * q, .50 + .22 * math.sin(q * 3.1))); ydam[k].scale = (.03 * (1 - q) + 1e-3,) * 3
        koy(koyun.root, x - 1.45, .65, 1.25, .05 * abs(w)); koyun.pose(yurume=ph * 1.2, tempo=.5, bak=(.3, .1), kas=.6, agiz=.2, kafa=(-.1, .1 * w, -.2), kulak=.2 * w, dis=1); kam((x * .55 + .10, -7.6 + .5 * u, 1.75), (x * .55 + .02, 0, 1.62), 50)
    elif t < 21.2:     # 3) ağanın kapısı: "bizim toklular nasıl?"
        mekan('koy'); isik('gun'); gok(*GUN); g = K(t, (13.55, 1), (15.2, 0)); ph = t * 8; w = math.sin(ph) * g; soru = t >= 17.7
        koy(aga.root, 1.08, 1.75, -.45, .25) if not soru else koy(aga.root, .85, .40, -.55, 0)
        ay = max(0, math.sin(t * 9)) * (t < 16.2)
        if not soru: aga.pose(L=(-.46, -.22, .20), R=(.40, -.46, .42), Lh='yumruk', Rh='rahat', lean=(-.04, 0, 0), sq=nf(t), head=(.02, .05 * math.sin(t * 2), -.10), feet=[(-.2, -.02, .0), (.2, -.05, .05 * ay)], face=dict(smile=-.35, brow=.1, angry=.45, look=(-.6, 0), blink=kirp(t))); tespih(yer(aga, (.40, -.58, .42)), t)
        else:
            s_ = K(t, (18.2, 0), (18.5, 1)); d_ = K(t, (19.95, 0), (20.2, 1)); aga.pose(L=(-.46 - .06 * d_, -.60 - .10 * d_, .50 + .42 * d_ + .06 * m * d_), R=(.42, -.30, .22), Lh='isaret' if d_ > .3 else 'rahat', Rh='yumruk', Lp=(.6, -.5, 0), lean=(.10 * s_ + .08 * d_, -.03 * d_, 0), sq=nf(t), head=(.02 - .07 * m * d_, .05 * math.sin(t * 6) * d_, -.08), feet=AYAK, face=dict(open_=m * .9 * d_, smile=-.15, brow=.5 * d_, angry=.55, look=(-.6, 0), wide=.3 * d_, blink=kirp(t)))
        cx = -.95 - 1.5 * g if not soru else -.92; koy(cob.root, cx, .10 if not soru else -.25, .62 + .4 * g); sel = K(t, (15.1, 0), (15.4, 1)); don_ = K(t, (19.95, 0), (20.15, 1))
        cob.pose(R=(.44, -.34, .28), L=(-.40 + .04 * sel, -.30 - .12 * w, .32 + (.62 * sel + .07 * math.sin(t * 13) * sel) * (1 - .45 * don_)), Rh='yumruk', Lh='acik' if sel > .3 else 'rahat', Lp=(0, -1, .1) if sel > .3 else (1, .3, 0), Rp=(-1, .2, 0), lean=(.05 - .06 * don_, 0, 0), bob=.05 * abs(w), head=(.02 - .06 * don_, .07 * math.sin(t * 4) * (1 - don_), .05), feet=yuru(ph, .27) if g > .03 else AYAK, face=dict(smile=.95 - 1.2 * don_, open_=.28 * sel * (1 - don_) + .10 * don_, brow=.7, wide=.8 * don_, look=(.55, .15), blink=kirp(t, 1) * (1 - don_)))
        kovaya(yer(cob, (.44, -.40, .24)), (.10 * w, .05 * w, .8)); u = K(t, (17.7, 0), (21.1, 1))
        if not soru: kam((.05, -8.0, 1.85), (.05, 0, 1.72), 47)
        else: kam((-.02 + .12 * u, -8.0 + 1.0 * u, 1.95), (-.06 + .12 * u, 0, 1.72), 50)
    elif t < 25.15:    # 4) "sorma…" / "hayırdır?"
        mekan('koy'); isik('gun'); gok(*GUN); h = t >= 24.15; y_ = K(t, (22.2, 0), (22.7, 1)); sl = math.sin(t * 7) * K(t, (22.9, 0), (23.1, 1))
        koy(cob.root, -.72, -.45, .28); cob.pose(L=(-.20, -.50, .55 + .02 * math.sin(t * 9)), R=(.44, -.34, .26), Lh='acik', Rh='yumruk', Lp=(1, .4, .2), Rp=(-1, .2, 0), lean=(.10 * y_, .03 * sl, 0), head=(.16 * y_, 0, .10 + .22 * sl * (not h)), feet=AYAK, sq=nf(t) - .03 * y_, face=dict(smile=-.85, brow=1., open_=m * .6 * (not h) + .05, look=(-.1 + .6 * h, -.45 + .4 * h), blink=kirp(t), squint=.15, puff=.3)); kovaya(yer(cob, (.44, -.40, .22)), (0, 0, .3))
        q = K(t, (24.15, 0), (24.45, 1)); koy(aga.root, .98, .35, -.55); aga.pose(L=(-.50, -.55, .45 + .35 * q), R=(.42 + .12 * q, -.50, .30 + .45 * q), Lh='acik', Rh='acik', Lp=(.2, -.5, .9), Rp=(-.2, -.5, .9), lean=(.03 + .10 * q, 0, 0), head=(0, .16 * q, -.05), feet=AYAK, face=dict(open_=m * .8 * h + .04, smile=-.1, brow=.2 + .8 * q, wide=.6 * q, look=(-.6, .05), blink=kirp(t, 2), angry=.3 * (1 - q)), sq=nf(t))
        for k in range(3): z = (t * .9 + k / 3) % 1; damla[k].location = Vector((-.72 + (.30, -.42, .36)[k], -.98, 2.35 - .45 * z + .2 * (k == 1))); damla[k].scale = (.036, .03, .055)
        u = K(t, (22.2, 0), (24.1, 1)); kam((-.42 + .2 * u, -5.6 + .35 * u, 1.95), (-.42 + .2 * u, 0, 1.92), 47) if not h else kam((.30, -6.3, 2.0), (.34, 0, 1.92), 50)
    elif t < 30.1:     # 5) kayadan uçtu baş toklu, peşinden beş toklu
        mekan('ucurum'); isik('gun'); gok(*GUN); fl = math.sin(t * 30); usta(t, yurume=[t * 24, t * 24 + 1.5], tempo=1.0, faltasi=1.3, kas=1.1, agiz=[.6 + .3 * fl, .8 - .2 * fl], dis=1, kulak=[-.8 + .5 * fl, -.6 - .5 * fl], kafa=[(-.2, .1 * fl, .35), (-.15, -.1 * fl, .35)], bak=(.3, -.3))
        def ucus(t0, x0, v=2.7, kalk=.18, vy=3.3, g=9.2):
            """koşu → kenardan zıplama → havada asılı kalma şakası → düşüş; (x, z, takla)"""
            a = t - t0; tk = (kalk - x0) / v
            if a < tk: return x0 + v * a, UZ + .20 * abs(math.sin(a * 15)), 0.
            b = a - tk; b = b if b < .36 else .36 if b < .66 else b - .30; return kalk + 1.25 * b, UZ + vy * b - g / 2 * b * b, -1.1 * max(0, b - .30)
        x, z, d = ucus(24.6, -3.4); asi = 26.35 < t < 26.95
        koy(koc.root, UX + x, -.4, 1.15 if not asi else .55, z - UZ + UZ); koc.root.rotation_euler = (0, -d * .8, koc.root.rotation_euler.z); koc.pose(yurume=t * (22 if not asi else 34), tempo=1.0, faltasi=1.5, kas=1.3, agiz=.75 if t > 26 else .3, dis=1, kulak=-.9 if t > 26.9 else .4, kafa=(-.15, .06 * fl, -.35 if not asi else -.1), bak=(0, -.9 if asi else 0), kuyruk=fl)
        for i in range(6 - 1):
            x, z, d = ucus(27.0 + .42 * i, -3.7, 3.4, .1 + .12 * (i % 2), 3.4 + .3 * (i % 3)); e = SURU[i]; suru(i, UX + x, -.7 + .45 * (i % 3), z, 1.2, 0, 0); e.location.z = z; e.rotation_euler = (0, -d, 1.15)
        ko = K(t, (28.6, 0), (29.5, 1)); koy(cob.root, UX - 3.4 + 2.35 * ko, .9, 1.05, UZ); ph = t * 13; bit = t > 29.5; cob.pose(L=(-.62, -.10, 1.55 + .08 * fl), R=(.62, -.10, 1.55 - .08 * fl), Lh='acik', Rh='acik', Lp=(0, -1, 0), Rp=(0, -1, 0), lean=(.10, 0, 0), bob=.05 * abs(math.sin(ph)), head=(.10, 0, -.6), feet=yuru(ph, .35) if not bit else AYAK, face=dict(open_=.95, smile=-.3, brow=1, wide=1, look=(.3, -.6)))
        for k in range(9): q = (t * 2.1 + k / 9) % 1; toz[k].location = (UX - .9 - 1.4 * q + .5 * math.sin(k), -.5 + .3 * math.sin(k * 2.4), UZ + .10 + .3 * q); toz[k].scale = ((.04 + .15 * q) * (1 - q) * 1.6 + 1e-3,) * 3
        kam((UX + .22, -9.6, 3.3), (UX + .22, 0, 2.95 - .35 * K(t, (28.0, 0), (30, 1))), 42)
    elif t < 36.8:     # 6) şimşek patladı, 90 tanenin ödü çatladı
        mekan('yayla'); par = max([max(0, 1 - (t - a) / .28) if t >= a else 0 for a in (33.25, 33.75, 34.55)]); isik('cakma' if par > .35 else 'firtina'); gok('#8a97c0', '#36427a', .95) if par <= .35 else gok('#c4d0f2', '#8894c8', .9)
        kor = K(t, (33.25, 0), (33.45, 1)); tit = .05 * math.sin(t * 55) * kor
        usta(t, faltasi=.3 + 1.4 * kor, kas=.4 + kor, agiz=[.9 * kor * (t < 35.9) + .25 * (t >= 35.9), .7 * kor * (t < 35.9) + .3 * (t >= 35.9)], dis=1, kulak=-1.1 * kor, kafa=[(-.1 * kor, tit, 0), (-.1 * kor, -tit, 0)], bak=(0, .7 * (1 - kor) + 0), goz=(1. if 0 else kirp(t) * (1 - kor)), kuyruk=0)
        for i, (x, y, r) in enumerate(SAAT):
            td = 34.85 + (i * .413) % .95; q = min(1, max(0, (t - td) / .26)); yon = 1 if i % 2 else -1; ge = yay(t, td + .24, .35); suru(i, YX + x + tit * .4, y - 1.6, .75 * hop(t, 33.27 + .02 * (i % 5), .42) + .55 * math.sin(math.pi * q) + .06 * hop(t, td + .26, .2), r, yon * math.pi * q)
        if par > .35: simsek.location = (YX + 1.5 * (1 if t < 33.7 else -1.1), 11, 3.4); simsek.scale = (1.5, 1, 1.35)
        yagmur.location = (YX, 0, -((t * 9) % 1.2)); u = K(t, (31.9, 0), (36.75, 1)); sar = .06 * par * math.sin(t * 90); kam((YX + sar, -7.8 + .5 * u, 3.1 + .5 * u), (YX, 1.0, 1.65 - .30 * u), 45)
    elif t < 42.8:     # 7) birini sattık kasaba, onu katma hesaba
        mekan('kasap'); isik('gun'); gok(*GUN); fis = K(t, (41.45, 0), (41.7, 1)); al = K(t, (40.35, 0), (40.75, 1)); ver = K(t, (40.75, 0), (41.1, 1))
        koy(kas.root, PX + 1.15, .55, -.55); kas.pose(L=(-.44 + .10 * ver, -.72 + .22 * ver, .66 + .05 * math.sin(t * 8)), R=(.42, -.40, .36), Lh='tut', Rh='rahat', Lp=(.3, -.6, .8), lean=(.10, 0, 0), sq=nf(t), head=(0, .06 * math.sin(t * 4), -.10), feet=AYAK, face=dict(smile=1., open_=.25, brow=.6, look=(-.6, -.1), blink=kirp(t), squint=.3))
        koy(cob.root, PX - .88, -.35, .62 - .45 * fis); cob.pose(R=(.44 - .30 * fis, -.60 + .05 * fis, .58 + .02 * math.sin(t * 8) + .52 * fis), L=(-.40, -.32, .30), Rh='tut' if not fis > .4 else 'isaret', Lh='rahat', Rp=(-.3, -.6, .8) if fis < .4 else (-1, 0, 0), lean=(.05 + .08 * fis, 0, 0), sq=nf(t, 1), head=(.02, -.10 * fis, .10 - .12 * fis), feet=AYAK, face=dict(smile=.55, open_=m * .55, brow=.7, look=(.55 * (1 - fis), 0), blink=kirp(t, 1) if t < 42.2 else max(0, 1 - abs(t - 42.42) / .13), squint=.25 * fis))
        p1 = yer(kas, (-.44, -.80, .70)); p2 = yer(cob, (.44, -.68, .60)); para.location = p1.lerp(p2, al) if t < 41.4 else (0, 90, 0); para.rotation_euler = (.3, 0, .3)
        koy(koyun.root, PX + .28, -.95, .15, .0); koyun.pose(bak=(.75 * (1 if t > 40.6 else -1), .35), faltasi=.5 + .8 * al, kas=.6 + .6 * al, kafa=(-.12, .1 * math.sin(t * 3), .3 * K(t, (40.5, -1), (40.8, 1))), agiz=.55 * hop(t, 40.95, .6), kulak=-.3 - .5 * al, goz=kirp(t), sq=nf(t), kuyruk=.3 * math.sin(t * 8)); u = K(t, (39.2, 0), (42.7, 1)); kam((PX - .10 * u, -8.2 + .8 * u, 2.0), (PX + .08 - .12 * u, 0, 1.72), 50)
    elif t < 46.9:     # 8) birini aldı kel oğlan
        mekan('koy'); isik('gun'); gok(*GUN); u = t - 43.85; ph = t * 15; w = math.sin(ph); x = -1.5 + .95 * u; koy(kel.root, x + .2, -.7, 1.0); kel.pose(L=(-.46, -.30 - .26 * w, .36 + .08 * w), R=(.46, .02, 1.30), Lh='yumruk', Rh='yumruk', Lp=(1, 0, 0), Rp=(0, -1, 0), lean=(.14, .05 * w, 0), bob=.08 * abs(w), head=(-.08, .06 * w, -.55), feet=yuru(ph, .38), face=dict(open_=.45 + .3 * m, smile=1., brow=.9, look=(-.1, 0), squint=.2, blink=kirp(t)))
        b = yer(kel, (0, .34, 1.02)); koyun.root.location = b + Vector((0, 0, -.30)); koyun.root.scale = (.82,) * 3; koyun.root.rotation_euler = (0, .05 * w, 1.0 - math.pi / 2); koyun.pose(yurume=ph, tempo=.5, bak=(0, -.2), faltasi=1.2, kas=1, agiz=.6 + .3 * w, dis=1, kulak=-.5 + .4 * w, kafa=(-.1, .1 * w, .5))
        cx = x - 2.05 + .25 * math.sin(t * 2); koy(cob.root, cx, .95, 1.0); w2 = math.sin(t * 13); cob.pose(L=(-.40, -.55, 1.0 + .1 * w2), R=(.40, -.60, 1.0 - .1 * w2), Lh='acik', Rh='acik', Lp=(0, -.5, -1), Rp=(0, -.5, -1), lean=(.20, 0, 0), bob=.06 * abs(w2), head=(-.12, 0, -.45), feet=yuru(t * 13, .36), face=dict(open_=.8, smile=-.3, brow=.9, wide=.7, look=(.3, 0)))
        for k in range(9): q = (t * 2.2 + k / 9) % 1; toz[k].location = (x - .3 - 1.5 * q, -.7 + .25 * math.sin(k * 2.4), .10 + .35 * q); toz[k].scale = ((.10 + .30 * q) * (1 - q) * 1.5 + 1e-3,) * 3
        kam((x - .40, -8.3, 2.05), (x - .42, 0, 1.92), 47)
    elif t < 52.9:     # 9) kurt yedi / kendini gösteriyor / kurt yedi
        mekan('yayla'); isik('aksam'); gok('#ffd3a0', '#4f9ae0', 1.0); usta(t)
        if t < 49.76:  # tok kurt: önlüklü, göbekli, yalanıyor
            g = hop(t, 49.05, .5); ck = abs(math.sin(t * 9)); koy(kurt.root, YX, -.3, .50, .0); kurt.pose(agiz=.35 * ck + .7 * g, dis=1, kas=.3, goz=.45 + .5 * g, bak=(.2, .1), kafa=(-.10 - .2 * g, .06 * math.sin(t * 5), -.2), kulak=.1 * math.sin(t * 9), sq=1 + .03 * math.sin(t * 9) - .05 * g, kuyruk=.7 * math.sin(t * 7)); kurt.body.scale = (1.18, 1.05, 1.08)
            for k in range(8): q = (t * 1.1 + k / 8) % 1; duman[k].location = (YX - .25 + .6 * math.sin(k * 2.4) * (1 + q), -1.2 - .2 * math.cos(k), .25 + .9 * math.sin(q * 3.1) * (.5 + .1 * k)); duman[k].scale = (.05, .035, .04)
            kam((YX - .10, -6.0, 1.45), (YX - .06, 0, 1.18), 50)
        else:          # kayanın üstünde poz veren toklu, arkada beliren kurt
            gzl.scale = (1.0,) * 3; poztas.location = (YX + .15, -.8, .02); yu = K(t, (51.6, 0), (51.95, 1)); kap = t >= 52.35; poz = math.sin((t - 49.8) * 5)
            if not kap: koy(koyun.root, YX + .15, -.8, -.55 + .45 * poz, .32); koyun.pose(kafa=(-.22, .20 * poz, .2 * poz), boyun=(-.10, 0, 0), agiz=.35, dis=1, kas=1., kulak=-.2, sq=1.03 + .04 * poz, egim=(-.12, .05 * poz, 0), kuyruk=math.sin(t * 14), yurume=1.57 if poz > 0 else -1.57, tempo=.18)
            koy(kurt.root, YX + .1, 1.0 - .9 * K(t, (52.2, 0), (52.4, 1)), 0, -3.2 + 3.45 * yay(t, 51.6, .45)); kurt.root.location.y = 90 if t < 51.6 else kurt.root.location.y; onluk.hide_render = False; kurt.pose(agiz=1. if t < 52.42 else .15 + .15 * abs(math.sin(t * 14)), dis=1, faltasi=.7 if not kap else 0, kas=.6, bak=(0, -.7 if not kap else 0), goz=.0 if not kap else .5, kafa=(.15 * yu if not kap else -.05, 0, 0), kulak=-.2, kuyruk=math.sin(t * 9)); kurt.root.scale = (1.35,) * 3
            kam((YX, -6.6 + .5 * K(t, (49.8, 0), (51.6, 1)), 1.55), (YX, 0, 1.50), 48)
        if t < 49.76: kurt.root.scale = (1.15,) * 3
        for i, (x, y, r) in enumerate(SAAT[4:10]): suru(i, YX + x * 1.3, y + 3, 0, r)
    elif t < 56.55:    # 10) ağa küfür müfür ediyor
        mekan('koy'); isik('gun'); gok(*GUN); of = K(t, (54.15, 0), (54.8, 1)); tr = .025 * math.sin(t * 60) * of; c = np.array(lin3('#dd9b72')) * (1 - .85 * of) + np.array(lin3('#d8321e')) * .85 * of; aga.head.cfg['skin'] = '#%02x%02x%02x' % tuple(int(round(255 * (12.92 * a if a <= .0031308 else 1.055 * a ** (1 / 2.4) - .055))) for a in c)
        w = math.sin(t * 11); koy(aga.root, .62, .10, -.38); aga.pose(L=(-.58, -.45, 1.10 + .16 * w * of), R=(.58, -.45, 1.10 - .16 * w * of), Lh='yumruk', Rh='yumruk', Lp=(1, 0, 0), Rp=(-1, 0, 0), lean=(.10 + .05 * w * of, 0, tr), bob=.05 * abs(w) * of, sq=1 + .03 * w * of, head=(-.02 + .06 * w, tr * 2, -.05), feet=AYAK, face=dict(open_=.25 + .75 * m, smile=-.7, brow=-.1, angry=1.2, wide=.7, look=(-.55, 0), puff=.4 * (1 - m)))
        koy(cob.root, -1.02, -.15, .75); cob.pose(L=(-.30, -.52, .95), R=(.44, -.34, .26), Lh='acik', Rh='yumruk', Lp=(.6, -1, 0), Rp=(-1, .2, 0), lean=(-.14 * of, -.10 * of, 0), head=(-.10, .10, -.05), feet=AYAK, sq=nf(t) - .06 * of, face=dict(smile=-.6, brow=1, wide=.7, open_=.15, look=(.6, .2), blink=.7 * abs(w) * of)); kovaya(yer(cob, (.44, -.40, .22)), (0, 0, .7))
        for k in range(8): q = (t * 1.7 + k / 8) % 1; sg = 1 if k % 2 else -1; duman[k].location = (.62 + sg * (.50 + .75 * q), .05, 2.42 + .30 * q); duman[k].scale = ((.06 + .34 * q) * (1 - q) * 1.7 * of + 1e-3,) * 3
        kam((.22, -6.7, 2.05), (.16, 0, 1.95), 51)
    elif t < 60.0:     # 11) kova baştan aşağı
        mekan('koy'); isik('gun'); gok(*GUN); kap = K(t, (56.6, 0), (57.0, 1)); kal = K(t, (57.0, 0), (57.75, 1)); dev = K(t, (57.9, 0), (58.35, 1)); aga.head.cfg['skin'] = '#dc5c40'
        hp = K(t, (56.95, 0), (57.35, 1)); binek.location = (.66, 1.0, .36); koy(aga.root, .66, .10 + .85 * hp, -.55, .72 * hp + .35 * hop(t, 56.95, .42)); koy(cob.root, -.35, .35, .22)
        L = (-.44 - .50 * kal, -.62 + .10 * kal, .55 + .80 * kal); R = (.08 - .56 * kal, -.72, .55 + .50 * kal); aga.pose(L=L, R=R, Lh='tut', Rh='tut', Lp=(.6, -.3, .6), Rp=(-.6, -.3, .6), lean=(.05 + .12 * dev, -.06 * dev, 0), head=(.10 * dev, 0, -.05), feet=AYAK, face=dict(open_=.25 + .6 * m, smile=-.5 + .7 * dev, angry=1.1, brow=0, look=(-.4, .5 * kal - 1.1 * dev), wide=.4))
        a = yer(aga, tuple((np.array(L) + np.array(R)) / 2 + V(0, -.08, 0))); hed = Vector((-.04, .36, 3.22)); kova.location = a.lerp(hed, kal) + Vector((0, 0, -.25 * (1 - kal))); kova.rotation_euler = (0, -2.35 * dev, .2); kyog.hide_render = t > 58.7
        ip_ = K(t, (58.15, 0), (58.45, 1)); so = K(t, (59.3, 0), (59.75, 1))
        if ip_ > .02 and so < .98: a = kova.location + Vector((-.30, 0, -.26)); bas = Vector((-.36, .33, 2.55)); akis.o.location = (0, 0, 0); q = a.lerp(bas, ip_); a2 = a.lerp(bas, so); akis.set(np.array(a2), (np.array(a2) + np.array(q)) / 2 + V(-.05, 0, .06), np.array(q) - V(0, 0, .02))
        st = -1 + (t > 58.40) + (t > 58.62) + (t > 58.90) + (t > 59.25); 
        if st >= 0: yh[min(st, 3)].hide_render = False
        yg.hide_render = t < 59.1; ez = hop(t, 58.42, .5); cob.pose(L=(-.52, -.35, .30 + .25 * dev), R=(.52, -.35, .30 + .25 * dev), Lh='acik', Rh='acik', Lp=(0, -1, 0), Rp=(0, -1, 0), lean=(0, 0, 0), sq=1 - .10 * ez - .03 * dev, head=(.05 * dev - .10 * kal * (1 - dev), 0, 0), feet=AYAK, face=dict(smile=-.3, brow=1, wide=.8 * (1 - dev), open_=.35 * kal * (1 - dev), look=(.2 * (1 - kal), .9 * kal * (1 - dev)), blink=K(t, (58.2, 0), (58.4, 1))))
        for k in range(8): q = (t * 1.6 + k / 8) % 1; f_ = K(t, (58.5, 0), (58.6, 1)); a = k * .785; ydam[k].location = (-.35 + math.cos(a) * (.35 + .6 * q), -.05 + math.sin(a) * (.3 + .4 * q), 2.45 + .7 * q - 2.3 * q * q); ydam[k].scale = (.055 * (1 - q * .5) * f_ + 1e-3,) * 3
        u = K(t, (56.6, 0), (59.9, 1)); kam((.05, -7.9 + .5 * u, 2.3), (.05, 0, 2.12), 46)
    else:              # 12) "yüzümüzün akıyla bu hesabı da verdik"
        mekan('koy'); isik('gun'); gok(*GUN); yh[3].hide_render = False; yg.hide_render = False; ko = t < 64.9; el = K(t, (61.2, 0), (61.8, 1)); s2 = K(t, (62.3, 0), (62.7, 1)); goz_ = K(t, (60.35, 1), (60.9, 1), (61.1, 0)); hv = K(t, (61.3, 0), (61.7, 1), (62.3, 1), (62.7, 0)); gst = 0.
        koy(cob.root, -.25, -.55, .12); cob.pose(L=(-.52 - .20 * el, -.42, .34 + (.52 + .05 * m) * el), R=(.52 + .20 * el - .36 * gst, -.42 - .12 * gst, .34 + (.52 + .05 * m) * el + .22 * gst), Lh='acik', Rh='acik' if gst < .5 else 'isaret', Lp=(.2, -.5, .9), Rp=(-.2, -.5, .9) if gst < .5 else (-1, 0, 0), lean=(-.05 * hv, .04 * math.sin(t * 2.4), 0), sq=nf(t), head=(-.22 * hv + .03, .08 * math.sin(t * 2.4), .04), feet=AYAK, face=dict(open_=m * .75 * ko, smile=.35 + .75 * K(t, (61.0, 0), (61.6, 1)), brow=.8, look=(.0, .7 * hv), blink=max(goz_, kirp(t) if t < 65.2 else max(0, 1 - abs(t - 65.45) / .2)), squint=.2))
        sas = K(t, (61.8, 0), (62.4, 1)); koy(aga.root, 1.05, .95, -.40, 0); aga.pose(L=(-.46, -.50, .30 + .1 * sas), R=(.46, -.30, .25), Lh='rahat', Rh='rahat', lean=(.04, 0, 0), sq=nf(t, 2), head=(.03, .12 * sas, -.05), feet=AYAK, face=dict(open_=.10 + .85 * sas, smile=-.4, angry=.7 * (1 - sas), brow=1. * sas, wide=.9 * sas, look=(-.5, -.1), blink=kirp(t, 1)))
        kova.location = (.62, -.75, .24); kova.rotation_euler = (0, 1.42, .5); kyog.hide_render = True
        g = yay(t, 64.35, .5); koy(koyun.root, -2.1 + .92 * g, -.72, 1.05, 0); ya = K(t, (64.6, 0), (64.9, 1)); koyun.pose(boyun=(-.35 * ya, 0, 0), kafa=(-.25 * ya, .12 * math.sin(t * 14) * ya, 0), agiz=.3 + .3 * abs(math.sin(t * 10)) * ya, bak=(.3, .5), kas=.6, faltasi=.4, kuyruk=math.sin(t * 13), kulak=.2 * math.sin(t * 9)); 
        for k in range(4): q = (t * .8 + k / 4) % 1; ydam[k].location = (-.25 + (-.42, .38, .15, -.2)[k], -1.0 + .1 * (k % 2), 1.55 - 1.4 * q * q); ydam[k].scale = (.035, .035, .055)
        u = K(t, (60.35, 0), (64.3, 1)); kam((.02 - .05 * u, -7.2 + 1.2 * u - .8 * K(t, (64.3, 0), (64.8, 1)), 2.0), (.05 - .10 * u, 0, 1.78 + .08 * u), 50)
    if not 48.3 <= t < 52.9: kurt.root.scale = (1.15,) * 3
    for r_, c_ in GRUP: c_.hide_render = r_.location.y > 50
