"""Yeni kit (2026-12-23): eski usulün sıcak mürekkep çizgisi + vektör tarzının gölgesi, pozları ve ifadeleri.
Bölüm = veri: kişiler (KIS) + sahneler (S). Arka plan sahne başına bir kez çizilip önbelleklenir (hızlı render).

Sahne satırı:  S(t, "mekân", "ad@x[,y[,ölçek]]:poz/ifade+bayrak; ...", sp="ad", yazi=..., balon=("ad","söz"), prop=..., fx=..., zoom=...)
Bayraklar: < > (bakış), t (titreme), y (yürüme), l (yatay düşmüş), s (sırtı eğik), 0 (konuşsa da el oynatma)
Stil: STIL['ink'] = 6 (çizgi roman) ya da 0 (düz vektör).
"""
import math, random, re, os, sys, subprocess
import cairo
import numpy as np
from motor import Episode, FPS

W, H = 1080, 1920
STIL = {'ink': 6.0, 'font': 'Inter Display'}
INKC = '#2b1a1c'


def hx(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)


def mix(a, b, t):
    A, B = hx(a), hx(b); return '#%02x%02x%02x' % tuple(int(255 * (A[i] * (1 - t) + B[i] * t)) for i in range(3))


def src(c, col, a=1.0):
    r, g, b, _ = hx(col); c.set_source_rgba(r, g, b, a)


def lin(x0, y0, x1, y1, *stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, col in stops: g.add_color_stop_rgba(o, *(hx(col) if isinstance(col, str) else col))
    return g


def ease(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def back(x): x = min(max(x, 0.0), 1.0); s = 1.7; x -= 1; return x * x * ((s + 1) * x + s) + 1


def blob(c, pts):
    n = len(pts); c.new_path(); c.move_to(*pts[0])
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1])
    c.close_path()


def poly(c, pts):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path()


def ell(c, x, y, rx, ry, rot=0.0):
    c.new_path(); c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(rx, .1), max(ry, .1)); c.arc(0, 0, 1, 0, math.tau); c.restore(); c.close_path()


def rr(c, x, y, w, h, r):
    r = max(0.1, min(r, w / 2, h / 2)); c.new_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def ink(c, w=None):
    """Geçerli yolu mürekkeple çizer (stil düz vektörse temizler)."""
    w = STIL['ink'] if w is None else (w if STIL['ink'] else 0)
    if w:
        c.set_line_width(w); c.set_line_join(cairo.LINE_JOIN_ROUND); src(c, INKC); c.stroke()
    else: c.new_path()


def sh(c, path, base, dark=None, off=(18, 12), iw=None):
    """Gölgeli dolgu + mürekkep."""
    dark = dark or mix(base, '#2a1f3d', 0.26)
    path(); src(c, dark); c.fill()
    c.save(); path(); c.clip(); c.translate(-off[0], -off[1]); path(); src(c, base); c.fill(); c.restore()
    path(); ink(c, iw)


def fl(c, path, col, a=1.0, iw=0):
    path(); src(c, col, a); c.fill()
    if iw: path(); ink(c, iw)


def kutu(c, x, y, w, h, col, r=10, off=(10, 8), iw=None): sh(c, lambda: rr(c, x, y, w, h, r), col, off=off, iw=iw)


def cizgi(c, pts, w, col, cap=True):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND if cap else cairo.LINE_CAP_BUTT); c.set_line_join(cairo.LINE_JOIN_ROUND); src(c, col); c.stroke()


def isik(c, x, y, r, col='#ffd9a0', a=0.45):
    g = cairo.RadialGradient(x, y, 2, x, y, r); g.add_color_stop_rgba(0, *hx(col, a)); g.add_color_stop_rgba(1, *hx(col, 0))
    c.rectangle(x - r, y - r, 2 * r, 2 * r); c.set_source(g); c.fill()


def yaz(c, s, x, y, size, col='#ffffff', out=INKC, ow=None, font=None, kalin=True, sol=False):
    c.select_font_face(font or STIL['font'], 0, 1 if kalin else 0); c.set_font_size(size)
    e = c.text_extents(s); x0 = x if sol else x - e.x_advance / 2
    c.new_path(); c.move_to(x0, y); c.text_path(s)
    if out:
        src(c, out); c.set_line_width(ow or max(8, size * 0.2)); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    src(c, col); c.fill()
    return e.x_advance


def tw(c, s, size): c.select_font_face(STIL['font'], 0, 1); c.set_font_size(size); return c.text_extents(s).x_advance


# ================================================================ karakter
TEN = {'acik': '#f7d0b0', 'bugday': '#eeb98f', 'esmer': '#cf9468', 'koyu': '#a86f4c', 'kizarik': '#f2937a', 'soluk': '#dfe0cf'}


def _ik(s, h, l1, l2, bend):
    dx, dy = h[0] - s[0], h[1] - s[1]; d = math.hypot(dx, dy); d2 = min(max(d, abs(l1 - l2) + 1), l1 + l2 - 1)
    if d > 0: h = (s[0] + dx * d2 / d, s[1] + dy * d2 / d)
    a = math.atan2(dy, dx); q = math.acos(max(-1, min(1, (l1 * l1 + d2 * d2 - l2 * l2) / (2 * l1 * d2))))
    return (s[0] + l1 * math.cos(a + bend * q), s[1] + l1 * math.sin(a + bend * q)), h


def _tup(c, pts, w, col, off=5):
    """Tek parça kol/bacak: mürekkep + renk + gölge."""
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    def p(dx=0, dy=0):
        c.new_path(); c.move_to(pts[0][0] + dx, pts[0][1] + dy)
        for q in pts[1:]: c.line_to(q[0] + dx, q[1] + dy)
    if STIL['ink']: p(); c.set_line_width(w + 2 * STIL['ink'] * .95); src(c, INKC); c.stroke()
    p(); c.set_line_width(w); src(c, mix(col, '#2a1f3d', .26)); c.stroke()
    p(-off, -off * .5); c.set_line_width(w - 2.2 * off); src(c, col); c.stroke()


def _el(c, x, y, ang, SK, kind='yum'):
    c.save(); c.translate(x, y); c.rotate(ang)
    D = mix(SK, '#8a4a3a', .3)
    if kind == 'isaret':
        _tup(c, [(6, -4), (58, -6)], 17, SK, 2)
        sh(c, lambda: ell(c, 6, 3, 29, 26), SK, D, off=(6, 4))
        for k in range(2): cizgi(c, [(14, 6 + k * 9), (28, 7 + k * 9)], 3, D)
    elif kind == 'acik':
        for k, a in enumerate((-.55, -.18, .18, .52)):
            _tup(c, [(10, 0), (10 + 42 * math.cos(a), 42 * math.sin(a))], 14, SK, 1.5)
        _tup(c, [(0, -8), (6, -38)], 14, SK, 1.5)
        fl(c, lambda: ell(c, 6, 0, 24, 24), SK)
    else:
        _tup(c, [(2, -10), (18, -26)], 13, SK, 1.5)
        sh(c, lambda: ell(c, 8, 0, 29, 27), SK, D, off=(6, 4))
        for k in range(3): cizgi(c, [(24, -11 + k * 10), (33, -10 + k * 10)], 3, D)
    c.restore()


POZ = {  # (sol el), (sağ el), (sol tür), (sağ tür)   — gövde koordinatı, ayak = 0
    'dur': ((-152, -345), (152, -345), 'yum', 'yum'), 'anlat': ((-150, -372), (208, -560), 'yum', 'acik'),
    'iki_el': ((-212, -540), (212, -540), 'acik', 'acik'), 'bel': ((-100, -395), (100, -395), 'yum', 'yum'),
    'isaret': ((-150, -360), (345, -585), 'yum', 'isaret'), 'isaret_sol': ((-345, -585), (150, -360), 'isaret', 'yum'),
    'yukari': ((-190, -900), (190, -900), 'acik', 'acik'), 'yuz': ((-112, -728), (112, -728), 'acik', 'acik'),
    'telefon': ((-150, -372), (128, -752), 'yum', 'yum'), 'dusun': ((-60, -470), (48, -668), 'yum', 'yum'),
    'bagli': ((62, -482), (-62, -500), 'yum', 'yum'), 'tut': ((-78, -455), (78, -455), 'yum', 'yum'),
    'dua': ((-20, -540), (24, -540), 'acik', 'acik'), 'selam': ((-152, -345), (118, -806), 'yum', 'acik'),
    'direksiyon': ((-120, -520), (120, -520), 'yum', 'yum'), 'dur_sag': ((-150, -345), (215, -690), 'yum', 'acik'),
    'yumruk': ((-150, -372), (205, -720), 'yum', 'yum'), 'it': ((250, -560), (300, -520), 'acik', 'acik'),
    'ic': ((-150, -360), (72, -690), 'yum', 'yum'), 'sus': ((-150, -360), (28, -700), 'yum', 'isaret'),
}
IFADE = ('normal', 'soku', 'gulme', 'kizgin', 'uzgun', 'sinsi', 'mutlu', 'yorgun', 'agla', 'tiksin', 'kapali')


def kisi(c, x, y, s, t, m=0.0, *, ten='bugday', sac='#33231c', stil='kisa', sakal=None, gozluk=False, ust='#3d6fb6', alt='#36435c',
         ayak='#2c2630', kiyafet='tisort', beden='normal', kadin=False, ifade='normal', poz=None, bak=0.0, bas=None, baskol='#c0392b',
         faz=0.0, konusuyor=False, titre=False, yuru=False, yat=0.0, egik=0.0, sabit=False, yasli=False, kravat='#b03030', terle=False, elde=None, golge=True, sort=None):
    SK = TEN.get(ten, ten); SKD = mix(SK, '#8a3f33', .34); I = STIL['ink']
    w = {'normal': 1.0, 'sisman': 1.36, 'zayif': .86, 'iri': 1.18}[beden]
    if yasli and sac == '#33231c': sac = '#c9c5bf'
    br = 3 * math.sin(t * 2.1 + faz)
    if titre: x += 5 * math.sin(t * 47 + faz)
    if golge:
        g = cairo.RadialGradient(0, 0, 1, 0, 0, 1); g.add_color_stop_rgba(0, .12, .06, .12, .42); g.add_color_stop_rgba(1, .12, .06, .12, 0)
        c.save(); c.translate(x, y - 4); c.scale((190 if not yat else 420) * w * s, 34 * s); c.set_source(g); c.arc(0, 0, 1, 0, math.tau); c.fill(); c.restore()
    c.save(); c.translate(x, y); c.scale(s, s)
    if yat: c.translate(0, -120 * w * abs(yat)); c.rotate(yat * math.pi / 2); c.translate(0, 440)
    if egik: c.rotate(egik)
    if yuru: c.translate(0, -8 * abs(math.sin(t * 8)))
    if konusuyor: c.translate(0, -3 * m)
    # --- bacaklar
    hipx = 46 * w
    for sg in (-1, 1):
        ph = math.sin(t * 8) * sg if yuru else 0
        fx, fy = sg * 50 * w ** .6 + 46 * ph, -26 - max(0, 30 * math.cos(t * 8) * sg if yuru else 0)
        kx = (sg * hipx + fx) / 2 + 8 * sg
        if kiyafet == 'elbise':
            _tup(c, [(sg * hipx * .8, -300), (kx * .9, -170), (fx, fy)], 34, SK, 4)
        else:
            if sort: _tup(c, [(sg * hipx, -330), (kx, -180), (fx, fy)], 44 * min(w, 1.15), SK, 5); _tup(c, [(sg * hipx, -330), ((sg * hipx + kx) / 2 + 3 * sg, -215)], 74 * min(w, 1.15), sort, 7)
            else: _tup(c, [(sg * hipx, -330), (kx, -180), (fx, fy)], 66 * min(w, 1.15), alt, 7)
        sh(c, lambda: blob(c, [(fx - 34, fy - 6), (fx - 30, fy - 26), (fx + 14, fy - 28), (fx + 46, fy - 4), (fx + 50, fy + 20), (fx - 36, fy + 20)]), ayak, off=(6, 6))
    # --- saç arkası
    hy = -772 - br; f = 26 * bak
    tilt = .035 * math.sin(t * 1.7 + faz) + (.05 * m * math.sin(t * 6.3 + faz) if konusuyor else 0)
    def hb():  # baş dönüşümü
        c.translate(0, -655 - br); c.rotate(tilt); c.translate(0, 655 + br)
    if stil in ('uzun', 'atkuyrugu', 'bob') and not bas == 'basortu':
        c.save(); hb()
        L = {'uzun': 250, 'bob': 120, 'atkuyrugu': 60}[stil]
        sh(c, lambda: blob(c, [(-128, hy - 50), (-146, hy + 60), (-132, hy + L), (-60, hy + L + 22), (60, hy + L + 22), (132, hy + L), (146, hy + 60), (128, hy - 50), (0, hy - 130)]), sac, off=(14, 8))
        if stil == 'atkuyrugu':
            sw = 14 * math.sin(t * 3 + faz)
            sh(c, lambda: blob(c, [(90, hy - 90), (170 + sw, hy - 70), (200 + sw, hy + 60), (165 + sw, hy + 170), (140 + sw, hy + 60), (120, hy - 30)]), sac, off=(8, 6))
        c.restore()
    if bas == 'basortu':
        c.save(); hb()
        sh(c, lambda: blob(c, [(-122, hy - 60), (-138, hy + 40), (-150, hy + 190), (0, hy + 235), (150, hy + 190), (138, hy + 40), (122, hy - 60), (0, hy - 145)]), baskol, off=(14, 10)); c.restore()
    # --- kollar hesap
    poz = poz or ('anlat' if konusuyor and not sabit else 'dur')
    Lh, Rh, Lk, Rk = POZ[poz]
    a = (0 if sabit else 1)
    osc = lambda f1, f2, amp: (amp * math.sin(t * f1 + faz), amp * math.sin(t * f2 + faz * 2 + 1))
    if poz in ('anlat', 'iki_el', 'isaret', 'isaret_sol', 'dur_sag', 'yumruk', 'it'):
        A = (10 + 34 * m) * a if konusuyor else 6
        o = osc(4.3, 5.1, A); Rh = (Rh[0] + o[0] * .6, Rh[1] + o[1]); o = osc(3.7, 4.6, A * (.9 if poz == 'iki_el' else .4)); Lh = (Lh[0] + o[0] * .6, Lh[1] + o[1])
    elif poz == 'yukari':
        o = osc(9, 8, 22); Rh = (Rh[0] + o[0], Rh[1] + o[1]); Lh = (Lh[0] - o[0], Lh[1] - o[1])
    elif konusuyor and not sabit and poz in ('telefon', 'dur', 'ic', 'sus'):
        o = osc(3.7, 4.6, 8 + 30 * m); Lh = (Lh[0] - 30 + o[0], Lh[1] - 60 + o[1]); Lk = 'acik'
    if yuru and poz == 'dur':
        q = 60 * math.sin(t * 8); Lh = (Lh[0] + q, Lh[1]); Rh = (Rh[0] - q, Rh[1])
    kw = w if w < 1 else 1 + (w - 1) * .75
    Ls, Rs = (-104 * kw, -598 - br), (104 * kw, -598 - br)
    if w > 1 and poz in ('dur', 'bel', 'anlat', 'isaret', 'telefon', 'selam'): Lh = (Lh[0] * (1 + (w - 1) * .8), Lh[1]); Rh = (Rh[0] * (1 + (w - 1) * .8) if Rh[0] < 200 and Rh[1] > -500 else Rh[0], Rh[1])
    def cz(S_, H_, sg, l1=138, l2=136):
        q = [_ik(S_, H_, l1, l2, b) for b in (-1, 1)]
        return max(q, key=lambda r: (sg * r[0][0] * (1 if poz != 'bagli' else .5) + .75 * r[0][1]))
    Le, Lh = cz(Ls, Lh, -1, *((200, 180) if poz == 'it' else (138, 136))); Re, Rh = cz(Rs, Rh, 1)
    uzun_kol = kiyafet in ('gomlek', 'takim', 'kapusonlu', 'asker', 'hirka', 'onluk', 'polis', 'mont', 'cizgili', 'cubbe', 'doktor') or (kiyafet == 'elbise')
    kolr = {'onluk': '#f4f1ea', 'yelek': '#f0ece0', 'doktor': '#f7f9fa', 'forma': ust}.get(kiyafet, ust)
    if kiyafet == 'yelek': uzun_kol = True
    def kol(S_, E_, H_, kind, ters):
        if uzun_kol:
            _tup(c, [S_, E_, H_], 50 if w <= 1 else 58, kolr, 6)
        else:
            _tup(c, [E_, H_], 34, SK, 4); mid = (S_[0] + (E_[0] - S_[0]) * .92, S_[1] + (E_[1] - S_[1]) * .92)
            _tup(c, [E_, (E_[0] + (H_[0] - E_[0]) * .1, E_[1] + (H_[1] - E_[1]) * .1)], 34, SK, 4)
            _tup(c, [S_, mid], 52, kolr, 6)
        ang = math.atan2(H_[1] - E_[1], H_[0] - E_[0])
        if poz == 'selam' and ters: ang = -2.7
        _el(c, H_[0], H_[1], ang, SK, kind)
        if uzun_kol:   # manşet
            q = (H_[0] - 24 * math.cos(ang), H_[1] - 24 * math.sin(ang)); n = (-math.sin(ang), math.cos(ang))
            cizgi(c, [(q[0] + n[0] * 23, q[1] + n[1] * 23), (q[0] - n[0] * 23, q[1] - n[1] * 23)], 7, mix(kolr, '#ffffff', .35), False)
    arkada = poz in ('bel',)
    if arkada: kol(Ls, Le, Lh, Lk, 0); kol(Rs, Re, Rh, Rk, 1)
    # --- boyun + gövde
    sh(c, lambda: rr(c, -36, -690 - br, 72, 90, 24), mix(SK, '#8a3f33', .16), SKD, off=(10, 4))
    T, Wst = 124 * kw, {'sisman': 172, 'iri': 132, 'normal': 100, 'zayif': 84}[beden]
    if kadin: Wst *= .86
    hip = 118 * w if kadin else 104 * w
    if kiyafet == 'elbise':
        torso = lambda: blob(c, [(-T * .78, -612 - br), (0, -628 - br), (T * .78, -612 - br), (T * .92, -560), (Wst * .9, -450), (hip * 1.5, -215), (0, -200), (-hip * 1.5, -215), (-Wst * .9, -450), (-T * .92, -560)])
    else:
        torso = lambda: blob(c, [(-T * .78, -614 - br), (0, -630 - br), (T * .78, -614 - br), (T, -560), (Wst + 4, -440), (hip + 4, -312), (0, -300), (-hip - 4, -312), (-Wst - 4, -440), (-T, -560)])
    sh(c, torso, ust, off=(22, 12))
    c.save(); torso(); c.clip(); _giysi(c, kiyafet, ust, T, Wst, br, kravat, SK, faz); c.restore(); torso(); ink(c)
    if kiyafet in ('tisort', 'cizgili', 'forma'):
        sh(c, lambda: ell(c, 0, -628 - br, 44, 17), SK, SKD, off=(4, 3), iw=4)
    onde = {'yuz': 'LR', 'telefon': 'R', 'dusun': 'R', 'selam': 'R', 'ic': 'R', 'sus': 'R'}.get(poz, '')
    if not arkada:
        if 'L' not in onde: kol(Ls, Le, Lh, Lk, 0)
        if 'R' not in onde: kol(Rs, Re, Rh, Rk, 1)
    # --- baş
    c.save(); hb()
    if not (kadin and stil in ('uzun', 'bob')) and bas != 'basortu':
        for sg in (-1, 1):
            ex = sg * (112 if sg * bak <= 0 else 102)
            sh(c, lambda: ell(c, ex, hy + 14, 22, 32), SK, SKD, off=(5, 4)); cizgi(c, [(ex - 4 * sg, hy + 4), (ex + 5 * sg, hy + 14), (ex - 2 * sg, hy + 24)], 3.5, SKD)
    jaw = 74 if kadin else 86
    if beden == 'sisman': jaw = 104
    if beden == 'zayif': jaw = 70
    head = lambda: blob(c, [(-110, hy - 20), (-100, hy - 88), (-46, hy - 124), (46, hy - 124), (100, hy - 88), (110, hy - 20), (102, hy + 46), (jaw * .72, hy + 104), (0, hy + (124 if not kadin else 118)), (-jaw * .72, hy + 104), (-102, hy + 46)])
    sh(c, head, SK, SKD, off=(20, 8))
    c.save(); head(); c.clip()
    for sg in (-1, 1): isik(c, sg * 66 + f, hy + 44, 40, '#ff6a55', .34 if kadin or ten == 'kizarik' else .2)
    if ifade == 'kizgin': c.rectangle(-150, hy - 150, 300, 300); src(c, '#e0301e', .12); c.fill()
    c.restore()
    # sakal
    if sakal in ('sakal', 'kirli', 'uzunsakal', 'top'):
        bc = sac if stil != 'kel' or sac != '#33231c' else '#4a3a33'
        def bp():
            alt_ = hy + (128 if sakal != 'uzunsakal' else 250)
            blob(c, [(-111, hy + 2), (-104, hy + 62), (-70, hy + 112), (0, alt_), (70, hy + 112), (104, hy + 62), (111, hy + 2), (92, hy + 30), (58 + f * .4, hy + 44), (f, hy + 40), (-58 + f * .4, hy + 44), (-92, hy + 30)])
        if sakal == 'kirli': c.save(); head(); c.clip(); fl(c, bp, bc, .3); c.restore()
        elif sakal == 'top': sh(c, lambda: blob(c, [(-40 + f, hy + 48), (-46 + f, hy + 100), (f, hy + 136), (46 + f, hy + 100), (40 + f, hy + 48), (f, hy + 40)]), bc, off=(6, 5), iw=4)
        else: sh(c, bp, bc, off=(12, 8), iw=5)
    _sac(c, stil if bas != 'basortu' else None, sac, hy, f, t, faz)
    _yuz(c, hy, f, t, m, ifade, SK, SKD, sac if stil != 'kel' or yasli else '#4a372e', kadin, sakal, gozluk, yasli, faz, bak)
    _baslik(c, bas, baskol, hy, f, SK)
    if terle:
        for k in range(3):
            ph = (t * .9 + k / 3) % 1; xx = 100 * (-1 if k % 2 else 1) + 10 * k
            c.save(); c.translate(xx, hy - 70 + 130 * ph); c.new_path(); c.move_to(0, -20); c.curve_to(14, 0, 12, 14, 0, 14); c.curve_to(-12, 14, -14, 0, 0, -20); src(c, '#7cc8f2', 1 - ph); c.fill(); c.restore()
    c.restore()
    if poz == 'telefon': c.save(); hb(); c.translate(120, hy + 14); c.rotate(.12); kutu(c, -20, -62, 38, 112, '#23232b', 9, (5, 4)); c.restore()
    if 'L' in onde: kol(Ls, Le, Lh, Lk, 0)
    if 'R' in onde: kol(Rs, Re, Rh, Rk, 1)
    if elde: elde(c, Lh, Rh, t)
    c.restore()


def _giysi(c, k, ust, T, Wst, br, kravat, SK, faz):
    D = mix(ust, '#1d1626', .45); Lg = mix(ust, '#ffffff', .35); y0 = -628 - br
    if k == 'cizgili':
        for j in range(7): c.rectangle(-220, -590 + j * 46, 440, 20); src(c, '#ffffff', .75); c.fill()
    elif k == 'gomlek':
        cizgi(c, [(0, y0), (0, -300)], 5, D)
        for j in range(5): fl(c, lambda j=j: ell(c, 10, -575 + j * 58, 6, 6), '#ffffff')
        for sg in (-1, 1): poly(c, [(0, y0 + 30), (sg * 62, y0 - 6), (sg * 50, y0 + 52)]); src(c, Lg); c.fill_preserve(); ink(c, 4)
    elif k in ('takim', 'mont'):
        poly(c, [(-46, y0 - 10), (46, y0 - 10), (0, -440)]); src(c, '#f4f1ea' if k == 'takim' else '#d8d2c4'); c.fill()
        if k == 'takim': poly(c, [(-13, y0 + 12), (13, y0 + 12), (20, -480), (0, -452), (-20, -480)]); src(c, kravat); c.fill_preserve(); ink(c, 3)
        for sg in (-1, 1): poly(c, [(sg * 44, y0 - 8), (sg * 84, y0 + 26), (sg * 50, y0 + 90), (0, -432)]); src(c, Lg if k == 'mont' else mix(ust, '#ffffff', .14)); c.fill_preserve(); ink(c, 4)
        cizgi(c, [(0, -432), (0, -300)], 4, D)
        for j in range(2): fl(c, lambda j=j: ell(c, 14, -410 + j * 56, 7, 7), D)
    elif k == 'yelek' or k == 'hirka':
        poly(c, [(-50, y0 - 10), (50, y0 - 10), (8, -420), (8, -290), (-8, -290), (-8, -420)]); src(c, '#f0ece0'); c.fill()
        for sg in (-1, 1): cizgi(c, [(sg * 50, y0 - 6), (sg * 8, -420), (sg * 8, -300)], 5, D)
        for j in range(3): fl(c, lambda j=j: ell(c, -20, -400 + j * 36, 6, 6), D)
    elif k == 'kapusonlu':
        sh(c, lambda: blob(c, [(-84, y0 + 10), (-60, y0 - 18), (60, y0 - 18), (84, y0 + 10), (30, y0 + 46), (-30, y0 + 46)]), mix(ust, '#1d1626', .18), off=(6, 4), iw=4)
        for sg in (-1, 1): cizgi(c, [(sg * 20, y0 + 40), (sg * 24, y0 + 110)], 5, '#f4f1ea')
        c.new_path(); rr(c, -70, -410, 140, 78, 22); src(c, D, .35); c.fill()
    elif k == 'asker':
        R = random.Random(4)
        for _ in range(20): fl(c, lambda: ell(c, R.uniform(-150, 150), R.uniform(-620, -310), R.uniform(16, 36), R.uniform(10, 20), R.uniform(0, 3)), R.choice(['#3f4a2a', '#7a7a4a', '#5b4a30']), .75)
        for sg in (-1, 1): rr(c, sg * 54 - 30, -560, 60, 52, 6); src(c, '#4d5a34'); c.fill_preserve(); ink(c, 4)
        c.rectangle(-200, -345, 400, 26); src(c, '#3a3222'); c.fill(); kutu(c, -20, -350, 40, 36, '#c9a94a', 4, (3, 3), 3)
    elif k == 'polis':
        for sg in (-1, 1): rr(c, sg * 54 - 28, -560, 56, 48, 6); src(c, mix(ust, '#000000', .2)); c.fill_preserve(); ink(c, 3)
        c.rectangle(-200, -345, 400, 26); src(c, '#1c1c22'); c.fill()
    elif k == 'onluk':
        c.rectangle(-300, -800, 600, 700); src(c, '#f4f1ea'); c.fill()
        rr(c, -82, -560, 164, 300, 14); src(c, ust); c.fill_preserve(); ink(c, 4)
        for sg in (-1, 1): cizgi(c, [(sg * 74, -555), (sg * 52, y0)], 10, ust)
        rr(c, -44, -420, 88, 60, 8); src(c, D, .4); c.fill()
    elif k == 'doktor':
        poly(c, [(-46, y0 - 10), (46, y0 - 10), (0, -470)]); src(c, '#7fb8d8'); c.fill()
        for sg in (-1, 1): poly(c, [(sg * 44, y0 - 8), (sg * 80, y0 + 24), (sg * 48, y0 + 80), (0, -462)]); src(c, '#ffffff'); c.fill_preserve(); ink(c, 4)
        cizgi(c, [(0, -462), (0, -300)], 4, '#a8b4bc'); cizgi(c, [(-40, y0 + 20), (-46, -510), (-20, -480)], 6, '#33363d'); cizgi(c, [(40, y0 + 20), (44, -520)], 6, '#33363d')
    elif k == 'forma':
        for j in (-1, 1): c.rectangle(j * 66 - 24, -660, 48, 400); src(c, Lg); c.fill()
        yaz(c, '10', 0, -420, 90, '#ffffff', D, 8)
    elif k == 'atlet':
        pass
    elif k == 'cubbe':
        poly(c, [(-34, y0 - 10), (34, y0 - 10), (14, -300), (-14, -300)]); src(c, '#f4f1ea'); c.fill()
        for sg in (-1, 1): cizgi(c, [(sg * 34, y0 - 6), (sg * 14, -300)], 5, D)
    elif k == 'elbise':
        R = random.Random(2)
        for _ in range(26):
            fl(c, lambda: ell(c, R.uniform(-170, 170), R.uniform(-600, -220), 8, 8), Lg)
        c.rectangle(-200, -462, 400, 16); src(c, D); c.fill()


def _sac(c, stil, sac, hy, f, t, faz):
    if not stil: return
    Lg = mix(sac, '#ffffff', .22)
    if stil == 'kisa':
        sh(c, lambda: blob(c, [(-114, hy - 8), (-122, hy - 82), (-70, hy - 142), (10, hy - 154), (82, hy - 138), (122, hy - 80), (114, hy - 8), (98, hy - 50), (60 + f, hy - 82), (-10 + f, hy - 78), (-70 + f * .6, hy - 84), (-98, hy - 46)]), sac, off=(10, 7))
        for k in range(3): cizgi(c, [(-50 + k * 38, hy - 132 + k * 2), (-34 + k * 38, hy - 104)], 4, Lg)
    elif stil == 'yan':
        sh(c, lambda: blob(c, [(-114, hy - 4), (-124, hy - 84), (-84, hy - 140), (-10, hy - 166), (84, hy - 152), (128, hy - 92), (114, hy - 6), (100, hy - 58), (74 + f, hy - 92), (10 + f, hy - 72), (-58 + f, hy - 90), (-98, hy - 48)]), sac, off=(10, 7))
        cizgi(c, [(-58, hy - 128), (0, hy - 138), (64, hy - 122)], 5, Lg)
    elif stil == 'dik':
        sh(c, lambda: poly(c, [(-114, hy - 6), (-122, hy - 90), (-104, hy - 140), (-74, hy - 128), (-52, hy - 176), (-20, hy - 142), (12, hy - 186), (36, hy - 142), (74, hy - 170), (84, hy - 128), (116, hy - 128), (120, hy - 80), (114, hy - 6), (96, hy - 60), (50 + f, hy - 84), (0 + f, hy - 76), (-60 + f, hy - 86), (-98, hy - 50)]), sac, off=(8, 6))
    elif stil == 'kivircik':
        for k in range(12):
            a = math.pi * .96 + k / 11 * math.pi * 1.08
            sh(c, lambda a=a: ell(c, 108 * math.cos(a), hy - 62 + 92 * math.sin(a), 42, 40), sac, off=(8, 6))
        fl(c, lambda: ell(c, 0, hy - 108, 86, 36), sac)
    elif stil == 'asker':
        c.save(); blob(c, [(-112, hy - 10), (-112, hy - 86), (-46, hy - 128), (46, hy - 128), (112, hy - 86), (112, hy - 10), (84, hy - 78), (0, hy - 94), (-84, hy - 78)]); src(c, sac, .55); c.fill(); c.restore()
    elif stil == 'tepekel':
        for sg in (-1, 1): sh(c, lambda sg=sg: blob(c, [(sg * 104, hy - 62), (sg * 128, hy - 30), (sg * 126, hy + 26), (sg * 104, hy + 20), (sg * 98, hy - 20)]), sac, off=(5, 4))
        fl(c, lambda: ell(c, -34, hy - 96, 34, 13, -.35), '#ffffff', .35)
    elif stil == 'kel': fl(c, lambda: ell(c, -34, hy - 96, 34, 13, -.35), '#ffffff', .35)
    elif stil in ('uzun', 'topuz', 'atkuyrugu', 'bob'):
        if stil == 'topuz': sh(c, lambda: ell(c, 0, hy - 176, 56, 48), sac, off=(10, 7))
        sh(c, lambda: blob(c, [(-118, hy + 34), (-130, hy - 60), (-84, hy - 140), (0, hy - 160), (84, hy - 140), (130, hy - 60), (118, hy + 34), (102, hy - 34), (52 + f, hy - 88), (-30 + f, hy - 102), (-84 + f * .5, hy - 60), (-104, hy - 14)]), sac, off=(10, 7))
        cizgi(c, [(-64, hy - 122), (0, hy - 136), (66, hy - 120)], 5, Lg)


def _yuz(c, hy, f, t, m, ifade, SK, SKD, kas, kadin, sakal, gozluk, yasli, faz, bak):
    ey = hy - 8; blink = (t + faz * 1.31) % 3.6 < .12
    R = {'soku': (30, 36, 9), 'normal': (25, 29, 13), 'kizgin': (25, 25, 12), 'uzgun': (25, 28, 13), 'sinsi': (26, 26, 12), 'mutlu': (26, 31, 14), 'yorgun': (25, 26, 12), 'agla': (25, 28, 13), 'tiksin': (24, 22, 11)}.get(ifade, (25, 29, 13))
    if yasli:
        for sg in (-1, 1): cizgi(c, [(sg * 34 + f, ey + 42), (sg * 58 + f, ey + 46), (sg * 74 + f, ey + 36)], 3.5, SKD)
        for k in range(2): cizgi(c, [(-40 + f, hy - 74 - k * 15), (0 + f, hy - 78 - k * 15), (40 + f, hy - 74 - k * 15)], 3.5, mix(SK, SKD, .7))
    for sg in (-1, 1):
        x = sg * 45 + f
        if ifade in ('gulme', 'kapali') or blink:
            up = ifade == 'gulme'
            c.new_path(); c.move_to(x - 23, ey + (8 if up else 0)); c.curve_to(x - 10, ey - (16 if up else -14), x + 10, ey - (16 if up else -14), x + 23, ey + (8 if up else 0)); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); src(c, INKC); c.stroke()
        else:
            E = lambda: ell(c, x, ey, R[0], R[1])
            fl(c, E, '#fffdf8'); c.save(); E(); c.clip()
            gx, gy = 9 * bak + 2 * math.sin(t * .9 + faz), 3
            fl(c, lambda: ell(c, x + gx, ey + gy, R[2] + 4, R[2] + 5), '#6b4226'); fl(c, lambda: ell(c, x + gx, ey + gy, R[2] * .72, R[2] * .8), '#1c1012'); fl(c, lambda: ell(c, x + gx - 5, ey + gy - 6, 5, 5), '#ffffff')
            if ifade in ('sinsi', 'yorgun', 'tiksin'): c.rectangle(x - 40, ey - 50, 80, 50 - (3 if ifade == 'sinsi' else 0)); src(c, mix(SK, SKD, .35)); c.fill()
            if ifade == 'kizgin': c.save(); c.translate(x, ey - 14); c.rotate(sg * -.38); c.rectangle(-50, -40, 100, 38); src(c, mix(SK, SKD, .3)); c.fill(); c.restore()
            if ifade in ('uzgun', 'agla'): c.save(); c.translate(x, ey - 18); c.rotate(sg * .32); c.rectangle(-50, -40, 100, 36); src(c, mix(SK, SKD, .3)); c.fill(); c.restore()
            c.restore(); E(); c.set_line_width(4.5); src(c, INKC); c.stroke()
            c.new_path(); c.arc(x, ey, R[0] + 1, math.pi * 1.1, math.pi * 1.9); c.save(); c.set_line_width(8 if kadin else 6); c.stroke(); c.restore()
            if kadin: cizgi(c, [(x + sg * 23, ey - 12), (x + sg * 36, ey - 22)], 5.5, INKC)
        rot, dy = {'soku': (.12, -20), 'kizgin': (-.38, 12), 'uzgun': (.36, -4), 'agla': (.4, -4), 'sinsi': (-.22 if sg > 0 else .1, 2 if sg > 0 else -14), 'gulme': (.1, -10), 'mutlu': (.1, -12), 'yorgun': (.2, 4), 'tiksin': (-.25, 8)}.get(ifade, (.05, 0))
        c.save(); c.translate(x, ey - 48 + dy - 5 * m); c.rotate(rot * sg)
        th = 9 if kadin else 15
        blob(c, [(-30, 3), (-12, -th * .8), (14, -th * .7), (31, 2), (14, th * .45), (-12, th * .4)]); src(c, kas); c.fill(); c.restore()
    if gozluk:
        for sg in (-1, 1): rr(c, sg * 45 + f - 36, ey - 30, 72, 62, 22); src(c, '#cfe6f2', .18); c.fill_preserve(); c.set_line_width(7); src(c, '#1d1d24'); c.stroke()
        cizgi(c, [(-9 + f, ey - 2), (9 + f, ey - 2)], 7, '#1d1d24')
    # burun
    nx = f * 1.35; ny = hy + 30
    if kadin: cizgi(c, [(nx - 3, ny - 10), (nx + 9, ny + 4), (nx - 4, ny + 9)], 5, SKD)
    else:
        sh(c, lambda: blob(c, [(nx - 9, ny - 30), (nx + 9, ny - 28), (nx + 25, ny + 4), (nx + 12, ny + 17), (nx - 12, ny + 17), (nx - 24, ny + 4)]), mix(SK, '#e06a50', .16), SKD, off=(6, 4), iw=4)
    # ağız
    mx, my = f * 1.05, hy + 74
    base = {'soku': .62, 'gulme': .5, 'agla': .4}.get(ifade, 0.0); o = max(m, base * (.75 + .25 * math.sin(t * 7 + faz)) if base else 0)
    neg = ifade in ('uzgun', 'agla', 'kizgin', 'tiksin')
    if o > .09:
        ww = (30 + 12 * o) if ifade not in ('soku',) else 24 + 6 * o; hh = 8 + 36 * o
        def mp():
            if ifade in ('gulme', 'mutlu', 'sinsi'): c.new_path(); c.move_to(mx - ww - 6, my - 10); c.curve_to(mx - ww * .4, my - 4, mx + ww * .4, my - 4, mx + ww + 6, my - 10); c.curve_to(mx + ww * .8, my + hh * 1.15, mx - ww * .8, my + hh * 1.15, mx - ww - 6, my - 10); c.close_path()
            elif neg: c.new_path(); c.move_to(mx - ww, my + hh * .55); c.curve_to(mx - ww * .7, my - hh * .75, mx + ww * .7, my - hh * .75, mx + ww, my + hh * .55); c.curve_to(mx + ww * .4, my + hh * .75, mx - ww * .4, my + hh * .75, mx - ww, my + hh * .55); c.close_path()
            else: ell(c, mx, my + 2, ww, hh * .62)
        fl(c, mp, '#5a1520'); c.save(); mp(); c.clip()
        fl(c, lambda: ell(c, mx, my + hh * .62, ww * .7, hh * .4), '#e0616a')
        if o > .25: rr(c, mx - ww * .72, my - hh * .75 - (0 if not ifade in ('gulme', 'mutlu', 'sinsi') else -hh * .35), ww * 1.44, hh * .42, 6); src(c, '#ffffff'); c.fill()
        c.restore(); mp(); c.set_line_width(5); src(c, INKC if not kadin else '#8e2436'); c.stroke()
    else:
        c.new_path()
        if neg: c.move_to(mx - 26, my + 10); c.curve_to(mx - 10, my - 8, mx + 10, my - 8, mx + 26, my + 10)
        elif ifade == 'sinsi': c.move_to(mx - 24, my + 4); c.curve_to(mx, my + 10, mx + 18, my + 2, mx + 32, my - 12)
        elif ifade == 'yorgun': c.move_to(mx - 20, my + 2); c.line_to(mx + 20, my + 4)
        else: q = 16 if ifade == 'mutlu' else 9; c.move_to(mx - 27, my - 4); c.curve_to(mx - 12, my + q, mx + 12, my + q, mx + 27, my - 4)
        c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); src(c, INKC if not kadin else '#b13247'); c.stroke()
    if sakal in ('biyik', 'sakal', 'uzunsakal', 'top', 'pala'):
        k = 1.5 if sakal == 'pala' else 1.0
        sh(c, lambda: blob(c, [(mx, my - 27), (mx + 26, my - 28), (mx + 48 * k, my - 8 + (10 if k > 1 else 0)), (mx + 24, my - 10), (mx, my - 14), (mx - 24, my - 10), (mx - 48 * k, my - 8 + (10 if k > 1 else 0)), (mx - 26, my - 28)]), kas, off=(4, 4), iw=4)
    if ifade == 'agla':
        for sg in (-1, 1):
            for k in range(2):
                ph = (t * 1.2 + k * .5 + sg * .2) % 1; fl(c, lambda: ell(c, sg * 58 + f, ey + 26 + ph * 90, 9, 14), '#6fc3f0', 1 - ph * .7)


def _baslik(c, b, col, hy, f, SK):
    if not b: return
    if b == 'basortu':
        def p():
            blob(c, [(-128, hy + 60), (-134, hy - 50), (-82, hy - 142), (0, hy - 162), (82, hy - 142), (134, hy - 50), (128, hy + 60), (84, hy + 128), (0, hy + 150), (-84, hy + 128)])
            c.new_sub_path(); q = [(-84 + f * .5, hy + 20), (-70 + f * .5, hy + 84), (0 + f * .4, hy + 114), (70 + f * .5, hy + 84), (84 + f * .5, hy + 20), (78 + f * .5, hy - 52), (0 + f * .4, hy - 92), (-78 + f * .5, hy - 52)]
            n = len(q); c.move_to(*q[0])
            for i in range(n):
                p0, p1, p2, p3 = q[i - 1], q[i], q[(i + 1) % n], q[(i + 2) % n]
                c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2)
            c.close_path()
        c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); p(); src(c, col); c.fill(); p(); ink(c); c.restore()
        R = random.Random(5)
        for _ in range(9):
            a = R.uniform(math.pi, math.tau); fl(c, lambda: ell(c, 108 * math.cos(a), hy - 30 + 112 * math.sin(a), 7, 7), mix(col, '#ffffff', .55))
    elif b in ('sapka', 'kep', 'sef'):
        if b == 'sef':
            sh(c, lambda: blob(c, [(-98, hy - 84), (-126, hy - 178), (-60, hy - 226), (0, hy - 210), (60, hy - 226), (126, hy - 178), (98, hy - 84)]), '#ffffff', '#cfd3da', off=(12, 6)); kutu(c, -104, hy - 118, 208, 46, '#ffffff', 10, (8, 5)); return
        sh(c, lambda: blob(c, [(-118, hy - 66), (-112, hy - 134), (-50, hy - 170), (50, hy - 170), (112, hy - 134), (118, hy - 66), (0, hy - 82)]), col, off=(12, 8))
        sh(c, lambda: blob(c, [(-104 + f, hy - 78), (0 + f * 2, hy - 92), (120 + f, hy - 78), (150 + f, hy - 52), (40 + f, hy - 60), (-90 + f, hy - 60)]), mix(col, '#1d1626', .25), off=(6, 4))
    elif b == 'kasket':
        sh(c, lambda: blob(c, [(-134, hy - 84), (-120, hy - 140), (0, hy - 168), (120, hy - 140), (138, hy - 84), (0, hy - 96)]), col, off=(12, 8))
        sh(c, lambda: blob(c, [(-90 + f, hy - 86), (30 + f, hy - 96), (120 + f, hy - 74), (84 + f, hy - 60), (-40 + f, hy - 66)]), mix(col, '#1d1626', .3), off=(5, 4))
    elif b == 'takke':
        sh(c, lambda: blob(c, [(-104, hy - 76), (-92, hy - 134), (0, hy - 160), (92, hy - 134), (104, hy - 76), (0, hy - 92)]), '#fbf8ef', '#cfc8b4', off=(12, 7))
    elif b == 'sarik':
        sh(c, lambda: blob(c, [(-90, hy - 120), (-60, hy - 196), (0, hy - 210), (60, hy - 196), (90, hy - 120)]), '#2f6b4a', off=(10, 6))
        sh(c, lambda: blob(c, [(-134, hy - 90), (-124, hy - 146), (0, hy - 168), (124, hy - 146), (134, hy - 90), (0, hy - 62)]), '#fbf8ef', '#cfc8b4', off=(12, 8))
        for k in range(4): cizgi(c, [(-110 + k * 50, hy - 84), (-70 + k * 50, hy - 146)], 4, '#c9c0a8')
    elif b == 'kulaklik':
        c.new_path(); c.arc(0, hy - 14, 128, math.pi * 1.06, math.pi * 1.94); c.set_line_width(18); src(c, '#23232b'); c.stroke()
        for sg in (-1, 1): kutu(c, sg * 122 - 22, hy - 30, 44, 84, col, 16, (6, 5))
    elif b == 'bere':
        sh(c, lambda: blob(c, [(-118, hy - 50), (-116, hy - 130), (0, hy - 178), (116, hy - 130), (118, hy - 50), (0, hy - 66)]), col, off=(12, 8)); kutu(c, -120, hy - 90, 240, 38, mix(col, '#ffffff', .25), 14, (8, 5))
    elif b == 'polis':
        sh(c, lambda: blob(c, [(-130, hy - 108), (-116, hy - 160), (0, hy - 186), (116, hy - 160), (130, hy - 108), (0, hy - 96)]), col, off=(12, 8)); kutu(c, -106, hy - 112, 212, 34, mix(col, '#000000', .35), 8, (6, 4))
        sh(c, lambda: blob(c, [(-84 + f, hy - 80), (0 + f, hy - 88), (84 + f, hy - 80), (60 + f, hy - 56), (-60 + f, hy - 56)]), '#1c1c22', off=(4, 3)); fl(c, lambda: ell(c, f, hy - 128, 15, 17), '#e0b83a', iw=3)
    elif b == 'peruk':
        pass


# ================================================================ mekânlar (statik, önbelleğe çizilir)
FY = 1440     # ayak hizası (varsayılan)


def _duvar(c, y1, a, b): c.rectangle(0, 0, W, y1); c.set_source(lin(0, 0, 0, y1, (0, a), (1, b))); c.fill()
def _zemin(c, y0, a, b, cz=True): c.rectangle(0, y0, W, H - y0); c.set_source(lin(0, y0, 0, H, (0, a), (1, b))); c.fill(); cz and STIL['ink'] and cizgi(c, [(0, y0), (W, y0)], 6, INKC)
def _gok(c, a, m, b, h=1200): c.rectangle(0, 0, W, h); c.set_source(lin(0, 0, 0, h, (0, a), (.6, m), (1, b))); c.fill()


def _pencere(c, x, y, w, h, gece=False, perde='#c8553d'):
    kutu(c, x - 14, y - 14, w + 28, h + 28, '#f4ead8', 8); rr(c, x, y, w, h, 4); c.set_source(lin(0, y, 0, y + h, (0, '#0f1738' if gece else '#7cc0ea'), (1, '#33407a' if gece else '#fbe6c2'))); c.fill()
    if gece: fl(c, lambda: ell(c, x + w * .72, y + h * .26, 24, 24), '#fff3c4')
    else: fl(c, lambda: ell(c, x + w * .35, y + h * .3, 40, 15), '#ffffff', .9); fl(c, lambda: ell(c, x + w * .5, y + h * .27, 30, 13), '#ffffff', .9)
    c.rectangle(x + w / 2 - 5, y, 10, h); src(c, '#f4ead8'); c.fill(); rr(c, x, y, w, h, 4); ink(c, 5)
    if perde:
        for sg in (0, 1):
            X = x - 44 if sg == 0 else x + w - 26
            sh(c, lambda: blob(c, [(X, y - 26), (X + 70, y - 26), (X + 60, y + h * .5), (X + 74, y + h + 56), (X - 6, y + h + 56), (X + 6, y + h * .5)]), perde, off=(10, 0))
        kutu(c, x - 60, y - 44, w + 120, 18, '#7a4a2a', 8, (0, 5), 5)


def _tablo(c, x, y, w, h, k=0):
    kutu(c, x, y, w, h, '#a8743f', 6); rr(c, x + 14, y + 14, w - 28, h - 28, 2); c.set_source(lin(0, y, 0, y + h, (0, '#f3c98b' if k else '#9ccbe0'), (1, '#e58a5a' if k else '#dbe8c0'))); c.fill()
    c.save(); rr(c, x + 14, y + 14, w - 28, h - 28, 2); c.clip(); fl(c, lambda: poly(c, [(x, y + h), (x + w * .35, y + h * .4), (x + w * .6, y + h * .75), (x + w * .8, y + h * .5), (x + w, y + h)]), '#5c8a5a' if not k else '#7a3f52'); c.restore()


def _saat(c, x, y, r=54):
    sh(c, lambda: ell(c, x, y, r, r), '#fbf4e2', off=(6, 5)); cizgi(c, [(x, y), (x, y - r * .6)], 6, INKC); cizgi(c, [(x, y), (x + r * .4, y + r * .2)], 6, INKC)


def _bitki(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, a in enumerate((-1.1, -.6, -.15, .3, .75, 1.15)):
        c.save(); c.translate(0, -80); c.rotate(a); sh(c, lambda: blob(c, [(0, 0), (-26, -80), (0, -190), (26, -80)]), '#4f8a4f' if k % 2 else '#69a35a', off=(8, 0), iw=5); c.restore()
    sh(c, lambda: poly(c, [(-56, -90), (56, -90), (42, 0), (-42, 0)]), '#c8693f', off=(12, 0)); c.restore()


def _kilim(c, y, col='#a8362e'):
    p = lambda: poly(c, [(130, y), (950, y), (1060, y + 330), (20, y + 330)]); fl(c, p, col); c.save(); p(); c.clip()
    for k in range(5): c.rectangle(0, y + 26 + k * 66, W, 12); src(c, ('#f2d9a0', '#2f4a5e')[k % 2]); c.fill()
    for k in range(9): fl(c, lambda k=k: poly(c, [(60 + k * 120, y + 165), (110 + k * 120, y + 125), (160 + k * 120, y + 165), (110 + k * 120, y + 205)]), '#f2d9a0', .9)
    c.restore(); p(); ink(c, 5)


def _avize(c, x):
    cizgi(c, [(x, 0), (x, 130)], 6, INKC); sh(c, lambda: poly(c, [(x - 40, 130), (x + 40, 130), (x + 90, 210), (x - 90, 210)]), '#f0b84a', off=(12, 0)); isik(c, x, 230, 420, '#ffd98a', .4)


def _koltuk(c, x, y, w=560, col='#5b7f8f'):
    kutu(c, x, y - 250, w, 220, col, 44, (16, 10));
    for k in range(2): kutu(c, x + 40 + k * (w - 80) / 2, y - 130, (w - 90) / 2, 90, mix(col, '#ffffff', .12), 26, (10, 8), 5)
    for q in (x - 30, x + w - 50): kutu(c, q, y - 180, 80, 180, mix(col, '#1d1626', .1), 34, (12, 8))


def m_salon(c, gece=False):
    _duvar(c, 1230, '#efd2a4' if not gece else '#4a4468', '#e0b47c' if not gece else '#3a3355')
    for x in range(30, W, 90):
        for y in range(60, 1200, 120): fl(c, lambda: ell(c, x + (y // 120 % 2) * 45, y, 6, 9), '#b9814a' if not gece else '#2c2745', .5)
    _pencere(c, 690, 330, 270, 340, gece); _tablo(c, 90, 340, 270, 200); _saat(c, 520, 380)
    c.rectangle(0, 1190, W, 40); src(c, '#8a5a34' if not gece else '#2f2740'); c.fill()
    _zemin(c, 1230, '#a9683c' if not gece else '#4a3450', '#7d4727' if not gece else '#2c2036')
    _koltuk(c, 250, 1260, 580, '#5b7f8f' if not gece else '#3d4a6a'); _bitki(c, 990, 1270, .9); _kilim(c, 1330, '#a8362e' if not gece else '#5a2a40')
    if gece: isik(c, 190, 860, 420, '#ffc36a', .5); cizgi(c, [(150, 900), (150, 1250)], 10, '#2a2036'); sh(c, lambda: poly(c, [(110, 780), (190, 780), (230, 900), (70, 900)]), '#ffd98a', off=(8, 0))
    else: _avize(c, 540)


def m_mutfak(c):
    _duvar(c, 1230, '#f4e6c8', '#e7cf9f')
    for y in range(520, 900, 76):
        for x in range(0, W, 76): rr(c, x + 3, y + 3, 70, 70, 6); src(c, '#8fc1b8' if (x // 76 + y // 76) % 2 else '#cfe5da'); c.fill()
    for k in range(3): kutu(c, 40 + k * 230, 190, 215, 300, '#c98b4e', 8); fl(c, lambda k=k: ell(c, 230 + k * 230 - 10, 350, 9, 9), '#f2e2b0', iw=4)
    kutu(c, 770, 250, 270, 980, '#e9eef0', 22, (18, 0)); cizgi(c, [(770, 560), (1040, 560)], 6, INKC); kutu(c, 795, 440, 16, 90, '#9aa4aa', 6, (3, 3), 4); kutu(c, 795, 600, 16, 120, '#9aa4aa', 6, (3, 3), 4)
    _zemin(c, 1230, '#c9a06c', '#9a7244'); kutu(c, -20, 880, 770, 44, '#8a5a34', 6, (0, 10)); kutu(c, -10, 924, 750, 310, '#d59a5a', 4, (0, 0))
    for k in range(3): kutu(c, 14 + k * 246, 950, 220, 262, '#e0ad70', 8, (8, 8), 5)
    kutu(c, 300, 850, 180, 32, '#3a3f46', 6, (6, 4));
    for y in range(1290, H, 130): cizgi(c, [(0, y), (W, y)], 3, '#8a6238')
    _avize(c, 400)


def m_yatak(c, gece=True):
    _duvar(c, 1230, '#3d3c66' if gece else '#efc9b0', '#2f2c50' if gece else '#e2ab8a'); _pencere(c, 120, 300, 260, 360, gece, '#7a5aa0' if gece else '#c8553d'); _tablo(c, 640, 320, 300, 200, 1)
    _zemin(c, 1230, '#5a4668' if gece else '#a9683c', '#33283f' if gece else '#7d4727')
    kutu(c, 330, 800, 720, 420, '#7a4a2e' if not gece else '#4a3348', 40); kutu(c, 300, 1080, 780, 220, '#e8e2ee' if gece else '#f7f2e8', 40, (0, 12)); kutu(c, 380, 1000, 250, 130, '#ffffff', 46); kutu(c, 720, 1000, 250, 130, '#ffffff', 46)
    if gece: isik(c, 200, 1000, 380, '#ffc36a', .45)


def m_sokak(c, gece=False):
    _gok(c, '#0b1030' if gece else '#5fb2e8', '#26245a' if gece else '#a8d9f2', '#6a4478' if gece else '#ffe3b5', 1200)
    if gece:
        R = random.Random(3)
        for _ in range(40): fl(c, lambda: ell(c, R.uniform(0, W), R.uniform(0, 500), 3, 3), '#ffffff', .8)
        fl(c, lambda: ell(c, 860, 190, 56, 56), '#fff3c4'); isik(c, 860, 190, 240, '#fff3c4', .35)
    else:
        for (x, y, r) in ((200, 200, 60), (260, 185, 76), (330, 205, 56), (760, 300, 50), (820, 285, 66), (880, 305, 48)): fl(c, lambda: ell(c, x, y, r, r * .6), '#ffffff', .92)
    cols = ['#e07a5f', '#f0c987', '#7fae9a', '#d98f6a', '#a0b8d0']
    for i in range(5):
        x, h = -30 + i * 228, 560 + 150 * ((i * 53) % 4) / 3; col = cols[i] if not gece else mix(cols[i], '#1a1838', .6)
        kutu(c, x, 1200 - h, 222, h + 20, col, 4, (16, 0)); kutu(c, x - 8, 1200 - h - 24, 238, 30, mix(col, '#5a2a1a', .4), 4, (0, 8), 5)
        for r_, wy in enumerate(range(int(1200 - h + 50), 1010, 150)):
            for wx in (x + 30, x + 126):
                lit = gece and (wx * 7 + wy) % 3 < 1.2
                kutu(c, wx, wy, 66, 90, '#ffd27a' if lit else ('#bfe3f2' if not gece else '#2a2a4a'), 4, (6, 4), 5)
                if r_ % 2: kutu(c, wx - 8, wy + 74, 82, 26, mix(col, '#ffffff', .3), 4, (0, 5), 4)
        kutu(c, x + 66, 1070, 90, 140, mix(col, '#3a1a10', .55), 6, (8, 0), 5)
    _zemin(c, 1200, '#cbbfae' if not gece else '#4f4a66', '#cbbfae' if not gece else '#4f4a66'); c.rectangle(0, 1300, W, H); c.set_source(lin(0, 1300, 0, H, (0, '#7c7b84' if not gece else '#35334c'), (1, '#5c5a66' if not gece else '#201f33'))); c.fill(); cizgi(c, [(0, 1300), (W, 1300)], 6, INKC)
    for k in range(5): c.rectangle(40 + k * 240, 1700, 130, 18); src(c, '#f4efe2', .85); c.fill()
    if gece:
        for lx in (110, 980): cizgi(c, [(lx, 700), (lx, 1230)], 14, '#25233a'); isik(c, lx, 700, 330, '#ffd27a', .55); fl(c, lambda: ell(c, lx, 700, 32, 18), '#fff1c4', iw=4)


def m_koy(c, gece=False):
    _gok(c, '#0b1030' if gece else '#6fbde9', '#26305a' if gece else '#b9e1f1', '#4a4a78' if gece else '#ffeec4', 1100)
    if gece: fl(c, lambda: ell(c, 850, 210, 60, 60), '#fff3c4'); isik(c, 850, 210, 260, '#fff3c4', .35)
    else: fl(c, lambda: ell(c, 860, 220, 74, 74), '#ffe07a'); isik(c, 860, 220, 300, '#ffe07a', .5)
    g = lambda q: q if not gece else mix(q, '#141a30', .6)
    fl(c, lambda: blob(c, [(-100, 1120), (120, 760), (380, 900), (640, 700), (900, 880), (1200, 740), (1250, 1150)]), g('#7fa56a'), iw=5); fl(c, lambda: blob(c, [(-100, 1160), (200, 930), (560, 1010), (900, 930), (1200, 1000), (1200, 1200)]), g('#9dbb66'), iw=5)
    _zemin(c, 1130, g('#c8b66a'), g('#8f8a48'))
    for (x, w) in ((60, 330), (700, 300)):
        kutu(c, x, 870, w, 280, g('#e6cfa2'), 4, (18, 0)); sh(c, lambda: poly(c, [(x - 34, 880), (x + w / 2, 730), (x + w + 34, 880)]), g('#b8502f'), off=(10, 0)); kutu(c, x + w / 2 - 38, 1000, 76, 150, g('#7a4a2a'), 6, (8, 0), 5); kutu(c, x + 34, 940, 66, 66, '#ffd27a' if gece else '#bfe3f2', 4, (5, 4), 5)
    for x in (480, 1010, 0):
        cizgi(c, [(x + 30, 1150), (x + 30, 960)], 24, g('#6a4a2e')); sh(c, lambda: blob(c, [(x - 66, 960), (x - 50, 830), (x + 30, 770), (x + 110, 830), (x + 126, 960), (x + 30, 1010)]), g('#5f9150'), off=(16, 10))


def m_kahve(c):
    _duvar(c, 1210, '#7f9a86', '#5f7a68'); c.rectangle(0, 800, W, 410); src(c, '#7a5232'); c.fill()
    for k in range(12): cizgi(c, [(k * 98, 800), (k * 98, 1210)], 4, '#5a3a22')
    cizgi(c, [(0, 800), (W, 800)], 10, '#5a3a22'); kutu(c, 80, 170, 460, 110, '#a8362e', 12); yaz(c, "KIRAATHANE", 310, 245, 58, '#ffe6b0'); _saat(c, 960, 250); _pencere(c, 660, 380, 260, 300, False, None)
    kutu(c, 60, 420, 420, 260, '#5a3a22', 6)
    for r in range(2):
        for k in range(6): kutu(c, 84 + k * 64, 450 + r * 116, 44, 70, ('#e9e2cf', '#d9893f', '#c0392b')[(k + r) % 3], 6, (5, 4), 4)
    _zemin(c, 1210, '#b89a72', '#86693f')
    for y in range(1210, H, 110):
        for x in range(-110, W, 220): c.rectangle(x + (y // 110 % 2) * 110, y, 110, 110); src(c, '#6f5334', .3); c.fill()


def m_lokanta(c):
    _duvar(c, 1210, '#f0d9ae', '#dfb57a'); c.rectangle(0, 760, W, 450); src(c, '#b5533c'); c.fill(); cizgi(c, [(0, 760), (W, 760)], 10, '#7a3324')
    kutu(c, 140, 150, 800, 130, '#c0392b', 14); yaz(c, "LOKANTA", 540, 244, 84, '#ffe6b0'); _tablo(c, 90, 400, 250, 190); _tablo(c, 740, 400, 250, 190, 1); isik(c, 540, 320, 460, '#ffd98a', .35)
    _zemin(c, 1210, '#c9a06c', '#8f6c40')
    for y in range(1290, H, 130): cizgi(c, [(0, y), (W, y)], 3, '#7a5a34')


def m_dukkan(c, tabela="MARKET"):
    _duvar(c, 1210, '#f6e2b8', '#ecc78a'); kutu(c, 160, 120, 760, 120, '#2f7a6a', 14); yaz(c, tabela, 540, 205, 74 if len(tabela) < 12 else 56, '#ffffff')
    for r in range(3):
        for k in range(8): kutu(c, 66 + k * 122, 318 + r * 220 + (12 if (k + r) % 3 == 0 else 0), 92, 122 - (12 if (k + r) % 3 == 0 else 0), ('#d94f3d', '#3f9b8c', '#e8b94a', '#e98a4a', '#4f7fb0', '#8a5a9a')[(k * 2 + r) % 6], 8, (8, 5), 5)
        kutu(c, 30, 440 + r * 220, 1020, 26, '#8a5a34', 6, (0, 7), 5)
    _zemin(c, 1210, '#d9c39a', '#a88c5c')


def m_ofis(c, tabela=None):
    _duvar(c, 1210, '#d9dfd6', '#bccabf'); _pencere(c, 700, 300, 270, 330, False, None); kutu(c, 80, 320, 430, 470, '#a8743f', 6)
    for r in range(3):
        for k in range(8): kutu(c, 100 + k * 49, 344 + r * 150, 42, 116, ('#b5443c', '#3f6f8f', '#d9a441', '#4f7a5a')[(k + r) % 4], 4, (5, 0), 4)
    if tabela: kutu(c, 200, 140, 680, 116, '#23406e', 12); yaz(c, tabela, 540, 220, 58, '#ffffff')
    _zemin(c, 1210, '#a08a72', '#6f5c48')


def masa(c, y=1330, col='#8a5a34', w=1120):
    kutu(c, 540 - w / 2, y, w, 48, mix(col, '#ffffff', .12), 10, (0, 12)); kutu(c, 540 - w / 2 + 30, y + 48, w - 60, 420, col, 6, (0, 0))


def m_havaalani(c):
    _duvar(c, 1210, '#cfe0ea', '#aec6d6'); kutu(c, 40, 260, 1000, 520, '#e9f1f5', 10); rr(c, 60, 280, 960, 480, 6); c.set_source(lin(0, 280, 0, 760, (0, '#6db6e6'), (1, '#f7e8c6'))); c.fill()
    sh(c, lambda: blob(c, [(240, 640), (300, 570), (700, 560), (830, 600), (820, 650), (600, 670), (300, 672)]), '#ffffff', '#c5ced6', off=(0, 14)); sh(c, lambda: poly(c, [(280, 580), (210, 470), (280, 470), (370, 572)]), '#d94f3d', off=(8, 0)); sh(c, lambda: poly(c, [(480, 640), (560, 640), (470, 735), (420, 735)]), '#e3e8ec', off=(8, 0))
    for k in range(9): fl(c, lambda k=k: ell(c, 380 + k * 42, 604, 9, 11), '#3a5a78')
    for k in range(3): cizgi(c, [(60 + (k + 1) * 240, 280), (60 + (k + 1) * 240, 760)], 10, '#e9f1f5')
    kutu(c, 250, 110, 580, 110, '#1f3a5a', 12); yaz(c, "GÜVENLİK", 540, 186, 58, '#ffd23f'); _zemin(c, 1210, '#dfe6ea', '#a9b6be')


def m_ucak(c):
    _duvar(c, 1300, '#f1eee6', '#d8d2c4'); kutu(c, -20, 110, W + 40, 150, '#e2dccd', 30, (0, 16))
    for k in range(3):
        x = 110 + k * 320; kutu(c, x, 360, 190, 270, '#cfc8b8', 90); rr(c, x + 22, 384, 146, 222, 70); c.set_source(lin(0, 384, 0, 606, (0, '#4f9fe0'), (.7, '#cfe8f7'), (1, '#ffffff'))); c.fill(); rr(c, x + 22, 384, 146, 222, 70); ink(c, 5); fl(c, lambda: ell(c, x + 90, 540, 44, 16), '#ffffff', .95)
    _zemin(c, 1300, '#41557a', '#2a3854')
    for k in range(3): kutu(c, 30 + k * 350, 900, 320, 560, '#3a5f9f', 60, (18, 8)); kutu(c, 70 + k * 350, 880, 240, 110, '#efe9da', 36, (8, 6), 5)


def m_kisla(c, gece=False):
    g = lambda q: q if not gece else mix(q, '#141a30', .58)
    _gok(c, g('#79bce8'), g('#bfe2f3'), g('#f7ebc6'), 1150); kutu(c, 40, 560, 1000, 580, g('#d2ba86'), 6, (22, 0)); sh(c, lambda: poly(c, [(0, 570), (540, 420), (1080, 570)]), g('#9a4a30'), off=(10, 0))
    for k in range(5):
        kutu(c, 90 + k * 190, 660, 130, 160, '#ffd27a' if gece and k % 2 else g('#a9cfe0'), 6, (8, 6));
    kutu(c, 450, 890, 180, 250, g('#5a6b3a'), 8, (10, 0)); kutu(c, 330, 600, 420, 0.1, '#ffffff', 1, (0, 0), 0)
    cizgi(c, [(920, 160), (920, 1140)], 14, '#6a6a6a'); p = lambda: blob(c, [(928, 170), (1000, 160), (1066, 182), (1066, 296), (1000, 276), (928, 290)]); fl(c, p, '#e30a17', iw=5); fl(c, lambda: ell(c, 984, 228, 27, 27), '#ffffff'); fl(c, lambda: ell(c, 992, 228, 22, 22), '#e30a17')
    _zemin(c, 1140, g('#c3b590'), g('#938663'));
    for k in range(5): cizgi(c, [(k * 260 - 100, H), (k * 200 + 140, 1140)], 4, g('#a3966f'))


def m_kogus(c):
    _duvar(c, 1210, '#d6d0ae', '#bcb488'); _pencere(c, 420, 300, 240, 260, True, None)
    for x in (20, 740):
        for yy in (560, 900): kutu(c, x, yy, 320, 70, '#5d6b3a', 14); kutu(c, x + 14, yy - 40, 100, 50, '#f5f1e4', 20, (6, 5), 5)
        for q in (x - 4, x + 304): cizgi(c, [(q + 10, 440), (q + 10, 1230)], 18, '#5f646a')
    _zemin(c, 1210, '#a3957a', '#746a52')


def m_hastane(c, tabela="POLİKLİNİK"):
    _duvar(c, 1210, '#dff0ec', '#bfe0d8'); c.rectangle(0, 820, W, 390); src(c, '#8fc4b8'); c.fill(); cizgi(c, [(0, 820), (W, 820)], 8, '#6aa598'); kutu(c, 230, 150, 620, 120, '#2f7fa0', 14); yaz(c, tabela, 540, 232, 62, '#ffffff'); kutu(c, 90, 360, 270, 460, '#f3f6f6', 8, (12, 0)); kutu(c, 720, 360, 270, 460, '#f3f6f6', 8, (12, 0)); fl(c, lambda: ell(c, 335, 600, 11, 11), '#8a9298', iw=4); fl(c, lambda: ell(c, 745, 600, 11, 11), '#8a9298', iw=4)
    kutu(c, 500, 400, 80, 24, '#d9342b', 4, (3, 2), 0); kutu(c, 528, 372, 24, 80, '#d9342b', 4, (3, 2), 0); _zemin(c, 1210, '#e9eeec', '#bccac6')


def m_sinif(c, yazi=()):
    _duvar(c, 1210, '#f0e3bd', '#dcc48a'); kutu(c, 120, 220, 840, 470, '#8a5a34', 10); rr(c, 146, 246, 788, 418, 4); src(c, '#2f5d48'); c.fill()
    for k, s in enumerate(yazi): yaz(c, s, 540, 400 + k * 130, 78, '#eef5ea', None)
    if not yazi: [cizgi(c, [(200, 330 + k * 80), (420 + (k * 170) % 400, 334 + k * 80)], 7, '#5f8f7a') for k in range(4)]
    _saat(c, 540, 120, 48); _zemin(c, 1210, '#c08c56', '#8a5f36')


def m_araba(c, gece=False):
    g = lambda q: q if not gece else mix(q, '#0e1430', .65)
    _gok(c, g('#6fbde9'), g('#b9e1f1'), g('#ffeec4'), 940)
    for i in range(6): kutu(c, i * 200 - 60, 620 + (i * 71 % 3) * 60, 170, 340, g(('#e07a5f', '#f0c987', '#7fae9a')[i % 3]), 4, (12, 0), 5)
    c.rectangle(0, 900, W, 260); src(c, g('#6c6b76')); c.fill(); fl(c, lambda: poly(c, [(520, 900), (560, 900), (640, 1160), (440, 1160)]), '#f4efe2', .8)
    D = '#33323c'
    c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.new_path(); c.rectangle(-20, -20, W + 40, H + 40); c.new_sub_path(); c.move_to(150, 320); c.curve_to(400, 270, 680, 270, 930, 320); c.line_to(1010, 1060); c.line_to(70, 1060); c.close_path(); src(c, D); c.fill_preserve(); src(c, INKC); c.set_line_width(7); c.stroke(); c.restore()
    kutu(c, 420, 330, 240, 80, '#4a4954', 26); kutu(c, -20, 1040, W + 40, 130, '#4a4954', 40, (0, 14)); kutu(c, 590, 1080, 220, 60, '#1d1d24', 10, (4, 4), 4)


def m_studyo(c):
    """Sohbet programı stüdyosu."""
    _duvar(c, 1210, '#2b2f5c', '#4a3a7a')
    for i in range(9): kutu(c, 30 + i * 118, 420 + 60 * (i * 37 % 5), 92, 800, mix('#4a4a8a', '#c0567a', i / 9), 4, (10, 0), 4)
    for k in range(34):
        R = random.Random(k); fl(c, lambda: ell(c, R.uniform(0, W), R.uniform(40, 700), 5, 5), '#ffe6a0', .8)
    _zemin(c, 1210, '#6a3f5a', '#3d2338'); isik(c, 540, 1250, 620, '#ffcf8a', .35); _koltuk(c, 190, 1290, 700, '#c8553d')


def m_konser(c):
    _duvar(c, 1250, '#1b1440', '#4a1f5e')
    for k, col in enumerate(('#ff5a7a', '#ffd23f', '#5ac8ff', '#b06aff')):
        x = 140 + k * 270; g = cairo.LinearGradient(x, 100, x + (k - 1.5) * -120, 1250); g.add_color_stop_rgba(0, *hx(col, .55)); g.add_color_stop_rgba(1, *hx(col, 0)); poly(c, [(x - 20, 100), (x + 20, 100), (x + 200 - (k - 1.5) * 200, 1250), (x - 200 - (k - 1.5) * 200, 1250)]); c.set_source(g); c.fill(); kutu(c, x - 34, 60, 68, 60, '#23232b', 10, (6, 5), 5)
    for x in (20, 860): kutu(c, x, 780, 200, 470, '#23232b', 10); [sh(c, lambda q=q: ell(c, x + 100, q, 66, 66), '#4a4954', off=(10, 8)) for q in (890, 1080)]
    _zemin(c, 1250, '#5a3a6a', '#22142e')


def m_otel(c):
    _duvar(c, 1210, '#f3dcb0', '#dfb674');
    for k in range(4): kutu(c, 60 + k * 270, 300, 150, 910, '#e8c88f', 8, (14, 0), 4)
    kutu(c, 250, 130, 580, 130, '#7a2f3a', 14); yaz(c, "RESEPSİYON", 540, 218, 70, '#ffe6b0')
    for r in range(3):
        for k in range(7): fl(c, lambda: ell(c, 300 + k * 80, 420 + r * 90, 13, 13), '#d9a441', iw=4); cizgi(c, [(300 + k * 80, 434 + r * 90), (300 + k * 80, 462 + r * 90)], 6, '#d9a441')
    _zemin(c, 1210, '#b5533c', '#7a3324')


def m_mezar(c):
    m_koy(c, True)
    for (x, s) in ((110, 1), (330, .8), (760, .9), (960, 1.05)):
        sh(c, lambda: blob(c, [(x - 60 * s, 1210), (x - 60 * s, 1040), (x, 970), (x + 60 * s, 1040), (x + 60 * s, 1210)]), '#9aa3b0', off=(14, 6))


def m_internetcafe(c):
    _duvar(c, 1210, '#3a4a6a', '#2a3450'); kutu(c, 200, 130, 680, 120, '#e8b94a', 14); yaz(c, "İNTERNET CAFE", 540, 214, 64, '#ffffff')
    for k in range(3):
        x = 50 + k * 340; kutu(c, x, 560, 300, 220, '#1d1d24', 14); rr(c, x + 18, 578, 264, 184, 6); c.set_source(lin(0, 578, 0, 762, (0, ('#4fb0e0', '#e06a8a', '#6ac08a')[k]), (1, '#1a2a4a'))); c.fill(); kutu(c, x + 120, 780, 60, 50, '#1d1d24', 4)
    kutu(c, -20, 830, W + 40, 44, '#8a5a34', 6, (0, 10)); c.rectangle(0, 874, W, 336); src(c, '#5a3a24'); c.fill(); _zemin(c, 1210, '#6a6a7a', '#40404e')


def m_avm(c):
    _duvar(c, 1210, '#f2e8f0', '#d8c6dc')
    for k, (s, col) in enumerate((("GİYİM", '#c0567a'), ("KAHVE", '#7a4a2a'))): x = 60 + k * 500; kutu(c, x, 330, 460, 880, mix(col, '#ffffff', .55), 8, (16, 0)); kutu(c, x, 330, 460, 110, col, 8); yaz(c, s, x + 230, 406, 62, '#ffffff'); kutu(c, x + 40, 500, 380, 480, '#cfe6f2', 8, (10, 8), 5)
    kutu(c, 300, 120, 480, 120, '#4a3a7a', 14); yaz(c, "AVM", 540, 212, 84, '#ffffff'); _zemin(c, 1210, '#efe6e0', '#c0b0ac')


def m_set(c):
    m_koy(c); cizgi(c, [(90, 1230), (150, 640), (210, 1230)], 14, '#23232b'); kutu(c, 80, 540, 150, 120, '#23232b', 14); fl(c, lambda: poly(c, [(230, 600), (700, 420), (700, 1150)]), '#fff6c8', .22)


def m_banyo(c):
    _duvar(c, 1210, '#cfe6ea', '#a9cfd6')
    for y in range(0, 1210, 90):
        for x in range(0, W, 90): rr(c, x + 3, y + 3, 84, 84, 6); src(c, '#e6f3f5' if (x // 90 + y // 90) % 2 else '#b9dbe0'); c.fill()
    kutu(c, 640, 330, 300, 380, '#f4ead8', 20); rr(c, 662, 352, 256, 336, 12); src(c, '#d9ecf5'); c.fill(); kutu(c, 600, 880, 380, 110, '#ffffff', 40); kutu(c, 740, 990, 100, 230, '#eef2f3', 16); _zemin(c, 1210, '#8fa9b0', '#66808a')


def m_fabrika(c):
    _duvar(c, 1210, '#8f9aa3', '#6c7780'); [kutu(c, 40 + k * 260, 260, 210, 160, '#cfe6f2', 6, (8, 6)) for k in range(4)]; kutu(c, 60, 620, 380, 600, '#e0a13a', 10, (18, 0)); kutu(c, 640, 700, 380, 520, '#4f7a8f', 10, (18, 0)); [fl(c, lambda k=k: ell(c, 150 + k * 90, 720, 28, 28), ('#d9342b', '#3bb06a', '#f4d03f')[k], iw=5) for k in range(3)]; _zemin(c, 1210, '#7a7468', '#55504a')


def duz(a, b):
    def f(c):
        g = cairo.RadialGradient(540, 860, 60, 540, 900, 1250); g.add_color_stop_rgba(0, *hx(a)); g.add_color_stop_rgba(1, *hx(b)); c.set_source(g); c.paint()
        for k in range(18):
            q = k * math.tau / 18; c.new_path(); c.move_to(540, 860); c.arc(540, 860, 1700, q, q + math.tau / 36); c.close_path(); src(c, '#ffffff', .08); c.fill()
    return f


BG = {'salon': m_salon, 'salon_gece': lambda c: m_salon(c, True), 'mutfak': m_mutfak, 'yatak': m_yatak, 'yatak_gun': lambda c: m_yatak(c, False), 'sokak': m_sokak, 'sokak_gece': lambda c: m_sokak(c, True), 'koy': m_koy,
      'koy_gece': lambda c: m_koy(c, True), 'kahve': m_kahve, 'lokanta': m_lokanta, 'dukkan': m_dukkan, 'ofis': m_ofis, 'havaalani': m_havaalani, 'ucak': m_ucak, 'kisla': m_kisla, 'kisla_gece': lambda c: m_kisla(c, True), 'kogus': m_kogus,
      'hastane': m_hastane, 'sinif': m_sinif, 'araba': m_araba, 'araba_gece': lambda c: m_araba(c, True), 'studyo': m_studyo, 'konser': m_konser, 'otel': m_otel, 'mezar': m_mezar, 'cafe': m_internetcafe, 'avm': m_avm, 'set': m_set, 'banyo': m_banyo,
      'fabrika': m_fabrika, 'sari': duz('#ffd46a', '#e08a2c'), 'kirmizi': duz('#f2715a', '#a82a2a'), 'mavi': duz('#5a8fd0', '#22305c'), 'mor': duz('#a06ac0', '#3f2560'), 'yesil': duz('#7cc08a', '#2a5f48')}


# ================================================================ nesneler  (x, y taban ortası)
def p_masa(c, t): kutu(c, -230, -190, 460, 34, '#a8743f', 8, (0, 8)); [cizgi(c, [(q, -156), (q * 1.05, 0)], 20, '#7a5232') for q in (-190, 190)]
def p_cay(c, t):
    sh(c, lambda: ell(c, 0, -6, 58, 14), '#f7f2e8', off=(4, 3), iw=5); sh(c, lambda: blob(c, [(-30, -96), (30, -96), (20, -52), (32, -14), (-32, -14), (-20, -52)]), '#c04a1e', off=(8, 0), iw=5)
    for k in (-1, 1): c.new_path(); q = 6 * math.sin(t * 3 + k); c.move_to(k * 12, -106); c.curve_to(k * 12 + q, -130, k * 12 - q, -150, k * 12 + q, -176); c.set_line_width(5); src(c, '#ffffff', .7); c.stroke()
def p_tv(c, t): kutu(c, -190, -130, 380, 130, '#7a5232', 8); kutu(c, -200, -400, 400, 260, '#23232b', 16); rr(c, -178, -378, 356, 216, 8); c.set_source(lin(-178, 0, 178, 0, (0, '#4fb0e0'), (1, mix('#4fb0e0', '#e06a4a', .5 + .5 * math.sin(t * 5))))); c.fill()
def p_kopek(c, t):
    b = 8 * abs(math.sin(t * 9)); c.translate(0, -b); col = '#c98a4a'
    for q in (-90, -50, 50, 88): _tup(c, [(q, -110), (q + 6, -14)], 30, col, 4)
    c.save(); c.translate(-120, -170); c.rotate(-.9 + .5 * math.sin(t * 16)); _tup(c, [(0, 0), (-70, 0)], 22, col, 3); c.restore()
    sh(c, lambda: blob(c, [(-130, -180), (-60, -215), (70, -215), (125, -170), (110, -100), (-110, -96)]), col); sh(c, lambda: ell(c, 130, -240, 72, 64), col); sh(c, lambda: blob(c, [(160, -250), (222, -236), (224, -206), (160, -196)]), '#f0d2a4', off=(6, 4)); fl(c, lambda: ell(c, 222, -232, 15, 11), '#23232b'); fl(c, lambda: ell(c, 148, -258, 9, 11), '#23232b')
    sh(c, lambda: blob(c, [(90, -290), (66, -240), (80, -190), (108, -236)]), '#8a5a2c', off=(5, 4))
def p_at(c, t):
    col = '#7a4526'; g = 12 * math.sin(t * 7)
    for k, q in enumerate((-150, -110, 110, 150)): _tup(c, [(q, -240), (q + g * (1 if k % 2 else -1), -120), (q + g * 1.6 * (1 if k % 2 else -1), -16)], 40, col, 5)
    _tup(c, [(-190, -320), (-250, -250 + g), (-240, -140 + g)], 26, '#2c1a12', 3); sh(c, lambda: blob(c, [(-200, -340), (-80, -385), (90, -380), (190, -340), (190, -240), (60, -205), (-160, -215)]), col, off=(20, 14)); sh(c, lambda: blob(c, [(130, -330), (200, -510), (280, -560), (330, -520), (250, -430), (220, -270)]), col); sh(c, lambda: blob(c, [(240, -590), (330, -570), (410, -480), (385, -440), (290, -480), (230, -530)]), col); fl(c, lambda: ell(c, 300, -540, 9, 12), '#120a08'); sh(c, lambda: blob(c, [(120, -350), (170, -500), (250, -620), (262, -570), (200, -470), (160, -340)]), '#2c1a12', off=(6, 4))
def p_otomobil(c, t, col='#d94f3d', ters=False):
    if ters: c.scale(-1, 1)
    sh(c, lambda: blob(c, [(-190, -190), (-120, -300), (90, -305), (190, -200)]), mix(col, '#1d1626', .1), off=(12, 8)); fl(c, lambda: poly(c, [(-150, -200), (-102, -280), (-20, -280), (-20, -200)]), '#cfe8f4', iw=5); fl(c, lambda: poly(c, [(0, -200), (0, -280), (80, -280), (142, -200)]), '#cfe8f4', iw=5)
    sh(c, lambda: blob(c, [(-310, -170), (-260, -208), (230, -208), (318, -168), (322, -70), (-316, -70)]), col, off=(14, 12)); fl(c, lambda: ell(c, 300, -146, 16, 20), '#ffe89a', iw=4); cizgi(c, [(-8, -196), (-8, -84)], 4, INKC)
    for q in (-190, 190):
        sh(c, lambda: ell(c, q, -58, 60, 60), '#2a2a32', off=(6, 5)); fl(c, lambda: ell(c, q, -58, 28, 28), '#c9ced4', iw=4); a = t * 9; cizgi(c, [(q - 22 * math.cos(a), -58 - 22 * math.sin(a)), (q + 22 * math.cos(a), -58 + 22 * math.sin(a))], 5, '#7a8088')
def p_kagit(c, t, s=None): c.rotate(-.06); kutu(c, -90, -240, 180, 240, '#fffaf0', 6, (6, 5)); [cizgi(c, [(-64, -200 + k * 34), (60 - (k * 31 % 50), -200 + k * 34)], 7, '#8a93a8') for k in range(6)]
def p_direksiyon(c, t): c.rotate(.12 * math.sin(t * 2)); c.new_path(); c.arc(0, 0, 150, 0, math.tau); c.set_line_width(44); src(c, INKC); c.stroke(); c.new_path(); c.arc(0, 0, 150, 0, math.tau); c.set_line_width(32); src(c, '#4a4954'); c.stroke(); [cizgi(c, [(0, 0), (140 * math.cos(a), 140 * math.sin(a))], 26, '#4a4954') for a in (0, math.pi, math.pi / 2)]; sh(c, lambda: ell(c, 0, 0, 46, 46), '#33323c')
def p_mikrofon(c, t): cizgi(c, [(0, 0), (0, -560)], 14, '#3a3a44'); sh(c, lambda: ell(c, 0, 0, 90, 18), '#3a3a44', off=(4, 4)); sh(c, lambda: ell(c, 0, -590, 34, 44), '#9aa0aa', off=(8, 6))
def p_bavul(c, t): kutu(c, -90, -250, 180, 250, '#4f7fb0', 24); rr(c, -34, -300, 68, 60, 14); c.set_line_width(12); src(c, INKC); c.stroke(); [cizgi(c, [(-40 + k * 40, -230), (-40 + k * 40, -20)], 5, '#33567a') for k in range(3)]
def p_sampuan(c, t): kutu(c, -60, -230, 120, 230, '#e06aa0', 30); kutu(c, -26, -280, 52, 56, '#ffffff', 8); kutu(c, -44, -160, 88, 90, '#ffe6f2', 10, (4, 4), 4); yaz(c, "ŞAMPUAN", 0, -106, 17, '#8a2a5a', None)
def p_yemek(c, t): sh(c, lambda: ell(c, 0, -14, 120, 26), '#ffffff', '#cdd2d6', off=(0, 6)); [sh(c, lambda k=k: ell(c, -56 + k * 38, -36 - (k % 2) * 12, 32, 22), ('#a8562e', '#5f9a4a', '#d9642f', '#e8c04a')[k], off=(6, 5), iw=4) for k in range(4)]
def p_tekerlek(c, t): sh(c, lambda: ell(c, 0, -90, 90, 90), '#2a2a32')
def p_kutu(c, t): kutu(c, -110, -170, 220, 170, '#c98b4e', 6, (16, 0)); c.rectangle(-18, -170, 36, 170); src(c, '#e8cf9a'); c.fill()
def p_hediye(c, t): kutu(c, -110, -170, 220, 170, '#d94f6a', 8, (16, 0)); c.rectangle(-18, -170, 36, 170); src(c, '#ffd23f'); c.fill(); [sh(c, lambda q=q: ell(c, q * 34, -196, 36, 22, q * .5), '#ffd23f', off=(4, 4), iw=5) for q in (-1, 1)]
def p_para(c, t): [kutu(c, -110 + k * 14, -40 - k * 18, 200, 90, '#8fc07a', 8, (6, 5), 5) for k in range(3)]; yaz(c, "₺", 18, -8, 54, '#2f5a34', None)
def p_ayakkabi(c, t): sh(c, lambda: blob(c, [(-110, -100), (-60, -104), (-30, -70), (70, -50), (116, -26), (112, 0), (-112, 0)]), '#d94f3d'); kutu(c, -116, -14, 236, 20, '#ffffff', 8, (0, 4), 5); [cizgi(c, [(-40 + k * 24, -74 + k * 8), (-22 + k * 24, -58 + k * 8)], 6, '#ffffff') for k in range(3)]
def p_tabut(c, t): pass
def p_cuval(c, t): sh(c, lambda: blob(c, [(-90, 0), (-104, -110), (-46, -190), (46, -190), (104, -110), (90, 0)]), '#c9a870'); cizgi(c, [(-44, -176), (44, -176)], 12, '#7a5232')
def p_kilic(c, t): c.rotate(.5 + .2 * math.sin(t * 8)); kutu(c, -11, -330, 22, 270, '#dfe5ea', 8, (6, 0), 5); kutu(c, -46, -72, 92, 20, '#d9a441', 6, (3, 4), 5); kutu(c, -11, -56, 22, 66, '#7a3a24', 6, (4, 3), 5)
def p_oklar(c, t): [(c.save(), c.translate(-460 + ((t * 700 + k * 230) % 1000), -400 + k * 70 % 260), cizgi(c, [(-60, 0), (50, 0)], 8, '#7a5232'), fl(c, lambda: poly(c, [(50, -13), (84, 0), (50, 13)]), '#c9ced4', iw=4), c.restore()) for k in range(5)]
def p_biber(c, t): sh(c, lambda: blob(c, [(-70, -40), (-30, -66), (50, -48), (112, 4), (40, -10), (-40, -8)]), '#3f9a3f', off=(6, 5)); cizgi(c, [(-70, -44), (-96, -62)], 12, '#2c5f2a')
def p_telefon(c, t): kutu(c, -80, -300, 160, 300, '#23232b', 24); rr(c, -66, -280, 132, 256, 12); c.set_source(lin(0, -280, 0, -20, (0, '#6fc0f0'), (1, '#e8f6ff'))); c.fill()
def p_kitap(c, t): [kutu(c, -100 + k * 6, -40 - k * 40, 200, 38, ('#b5443c', '#3f6f8f', '#d9a441')[k], 5, (5, 5), 5) for k in range(3)]
def p_limon(c, t): sh(c, lambda: blob(c, [(-84, -52), (-50, -96), (30, -100), (84, -56), (40, -8), (-40, -6)]), '#f6d93a', off=(12, 8)); fl(c, lambda: ell(c, -24, -74, 20, 9, -.4), '#ffffff', .6)
def p_tepsi(c, t): sh(c, lambda: ell(c, 0, -10, 150, 26), '#c9ced4', off=(0, 6)); [(c.save(), c.translate(-70 + k * 70, -14), c.scale(.75, .75), p_cay(c, t + k), c.restore()) for k in range(3)]
def p_yastik(c, t): kutu(c, -120, -110, 240, 110, '#ffffff', 44)
def p_ates(c, t): [sh(c, lambda k=k, col=col: blob(c, [(-90 + k * 26, 0), (-70 + k * 20 + 10 * math.sin(t * 9 + k), -120 + k * 30), (6 * math.sin(t * 11 + k), -240 + k * 66), (70 - k * 20 + 10 * math.sin(t * 8 + k), -120 + k * 30), (90 - k * 26, 0)]), col, col, iw=0 if k else None) for k, col in enumerate(('#e8502a', '#f79a2e', '#ffe07a'))]


def p_koltuklar(c, t):
    for k in range(-1, 3): kutu(c, -600 + k * 400, 0, 370, 900, '#2f5190', 60, (18, 8)); kutu(c, -560 + k * 400, -24, 290, 100, '#efe9da', 36, (8, 6), 5)
def p_masa_uzun(c, t): c.translate(-540, 0); masa(c, 0)
def p_torpido(c, t):
    kutu(c, -700, 0, 1400, 150, '#4a4954', 50, (0, 16)); kutu(c, -700, 120, 1400, 900, '#33323c', 6, (0, 0)); kutu(c, 90, 40, 250, 66, '#1d1d24', 12, (4, 4), 5); [fl(c, lambda k=k: ell(c, 130 + k * 56, 190, 20, 20), '#8a8894', iw=5) for k in range(4)]
    c.save(); c.translate(-270, 170); p_direksiyon(c, t); c.restore()


P = {k[2:]: v for k, v in globals().items() if k.startswith('p_') and callable(v)}
P['otomobil_ters'] = lambda c, t: p_otomobil(c, t, ters=True); P['otomobil_mavi'] = lambda c, t: p_otomobil(c, t, '#4f7fb0'); P['otomobil_beyaz'] = lambda c, t: p_otomobil(c, t, '#f0ece2'); P['otomobil_siyah'] = lambda c, t: p_otomobil(c, t, '#3a3a46')


# ================================================================ efektler
def _nota(c, x, y, cift):
    for w_, col in ((22, INKC), (10, '#ffd23f')):
        for q in ((0, 46) if cift else (0,)):
            cizgi(c, [(x + q + 12, y), (x + q + 12, y - 70)], w_, col); ell(c, x + q, y, 15, 11, -.3); src(c, col); c.fill_preserve(); c.set_line_width(w_ - 8); c.stroke()
        cizgi(c, [(x + 12, y - 70), (x + (58 if cift else 34), y - (70 if cift else 48))], w_, col)


def efekt(c, ad, x, y, t, d):
    if ad == 'unlem': c.save(); c.translate(x + 150, y - 40); k = back(d / .25); c.scale(max(.01, k), max(.01, k)); c.rotate(.12); yaz(c, "!", 0, 0, 190, '#ff4b38', '#ffffff', 26); c.restore()
    elif ad == 'soru': [yaz(c, "?", x + q * 150, y - 30 + 14 * math.sin(t * 4 + q), 120, '#ffd23f', INKC, 16) for q in (-1, 1)]
    elif ad == 'yildiz': [(c.save(), c.translate(x + 130 * math.cos(t * 4 + k * 1.256), y + 26 * math.sin(t * 4 + k * 1.256)), poly(c, [((26 if j % 2 == 0 else 11) * math.sin(j * math.pi / 5), -(26 if j % 2 == 0 else 11) * math.cos(j * math.pi / 5)) for j in range(10)]), src(c, '#ffd23f'), c.fill_preserve(), src(c, INKC), c.set_line_width(4), c.stroke(), c.restore()) for k in range(5)]
    elif ad == 'kalp':
        for k in range(6):
            ph = (d * .45 + k / 6) % 1; X, Y, r = x - 170 + k * 68 + 14 * math.sin(t * 3 + k), y + 60 - ph * 330, 1.3 * (1 - ph * .3)
            c.save(); c.translate(X, Y); c.scale(r, r); c.new_path(); c.move_to(0, 18); c.curve_to(-34, -4, -20, -32, 0, -12); c.curve_to(20, -32, 34, -4, 0, 18); src(c, '#f0486a', 1 - ph ** 3); c.fill(); c.restore()
    elif ad == 'ofke':
        for q in (-1, 1):
            for k in range(3): ph = (t * 1.4 + k / 3) % 1; fl(c, lambda: ell(c, x + q * (125 + 60 * ph), y + 60 - 60 * ph, 14 + 20 * ph, 12 + 16 * ph), '#ffffff', .8 * (1 - ph))
        c.save(); c.translate(x + 96, y + 34); c.scale(1.1, 1.1); [cizgi(c, p, 8, '#d9241c') for p in (((-20, -6), (-6, -6), (-6, -20)), ((6, -20), (6, -6), (20, -6)), ((-20, 6), (-6, 6), (-6, 20)), ((6, 20), (6, 6), (20, 6)))]; c.restore()
    elif ad == 'zz': [yaz(c, "Z", x + 110 + k * 46, y - k * 60 - 14 * math.sin(t * 2 + k), 60 + k * 22, '#ffffff', INKC, 12) for k in range(3)]
    elif ad == 'nota': [_nota(c, x - 190 + k * 125, y + 40 - ((d * 130 + k * 80) % 300), k % 2) for k in range(4)]
    elif ad == 'para': [(c.save(), c.translate(60 + k * 145, (d * 420 + k * 271) % 1500), c.rotate(math.sin(t * 3 + k)), kutu(c, -60, -30, 120, 60, '#8fc07a', 6, (5, 4), 4), yaz(c, "₺", 0, 18, 46, '#2f5a34', None), c.restore()) for k in range(8)]
    elif ad == 'hiz': [cizgi(c, [((k * 211 - t * 2600) % 1500 - 200, 300 + k * 73 % 1100), ((k * 211 - t * 2600) % 1500 + 60, 300 + k * 73 % 1100)], 7, '#ffffff') for k in range(12)]
    elif ad == 'kopuk':
        for k in range(22): R = random.Random(k); a, q = R.uniform(-1, 1), R.uniform(0, 1); ph = (t * .5 + q) % 1; fl(c, lambda: ell(c, x + a * 150, y + 30 - ph * 110 + 40 * q, 24 + 18 * q, 24 + 18 * q), '#ffffff', .95, 3)
    elif ad == 'su': [fl(c, lambda k=k: ell(c, x - 60 + (k * 47 % 130), y - 60 + ((d * 700 + k * 97) % 420), 10, 20), '#6fc3f0', .9) for k in range(16)]
    elif ad == 'flas': d < .25 and (c.rectangle(0, 0, W, H), src(c, '#ffffff', 1 - d / .25), c.fill())
    elif ad == 'toz': [fl(c, lambda k=k: ell(c, x + (k - 3) * 60 * (1 + d), y + 860 - 30 * math.sin(k), 40 + 60 * min(1, d), 28 + 40 * min(1, d)), '#e8d9b8', max(0, .8 - d)) for k in range(7)]
    elif ad == 'alkis': [fl(c, lambda k=k: ell(c, 60 + k * 160, 1810 - 26 * abs(math.sin(t * 8 + k)), 78, 100), ('#3a2a30', '#2a2f42', '#4a3028')[k % 3], 1, 5) for k in range(7)]


# ================================================================ sahne dili + kare
class S:
    def __init__(self, t, bg, kim="", sp=None, yazi=None, renk='#ffd23f', balon=None, prop="", arka="", fx=None, zoom=1.0, cx=540, cy=900, shake=0, yazi_y=None, on=None, ek=None):
        self.__dict__.update(locals()); del self.__dict__['self']


def _parcala(s):
    out = []
    for q in [z.strip() for z in s.split(';') if z.strip()]:
        ad, r = q.split('@', 1) if '@' in q else (q, '540'); yer, _, poz = r.partition(':'); xy = [float(v) for v in yer.split(',')]; poz, _, bay = poz.partition('+'); p, _, i = poz.partition('/')
        out.append((ad.strip(), xy, p.strip() or None, i.strip() or None, bay))
    return out


def _sar(c, s, size, mx):
    L, cur = [], ""
    for w in s.split():
        if tw(c, (cur + " " + w).strip(), size) > mx and cur: L.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return L + [cur]


TABELALI = {'kahve', 'lokanta', 'dukkan', 'havaalani', 'hastane', 'otel', 'cafe', 'avm'}
KUFUR = ('amına', 'amina', 'amk', 'koyayım', 'koyim', 'sik', 'orospu', 'piç', 'yarra', 'göt', 'ananı', 'amcık', 'sıç', 'bok', 'pezevenk', 'şerefsiz', 'ibne', 'yavşak', 'gavat')


def sansur(w):
    lw = w.lower(); core = w.rstrip('.,?!…'); tail = w[len(core):]
    if any(lw.startswith(k) for k in KUFUR) and not lw.startswith(('sikke', 'boks', 'götür')): return core[0] + '*' * max(1, len(core) - 2) + core[-1] + tail if len(core) > 2 else core[0] + '*' + tail
    return w


def TRU(s): return s.replace('i', 'İ').replace('ı', 'I').upper()


def bolum(ep, KIS, SAH, hook, soru=None, stil='cizgi'):
    STIL['ink'] = 6.0 if stil == 'cizgi' else 0.0
    SAH = sorted(SAH, key=lambda s: s.t); bas = [s.t for s in SAH]; onb = {}
    faz = {k: i * 1.7 + .4 for i, k in enumerate(KIS)}
    vig = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); vc = cairo.Context(vig); g = cairo.RadialGradient(540, 900, 520, 540, 940, 1350); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, .1, .03, .05, .5); vc.set_source(g); vc.paint()
    rng = np.random.default_rng(3); n = rng.integers(0, 255, (H // 2, W // 2), np.uint8); arr = np.zeros((H // 2, W // 2, 4), np.uint8); al = 11 if stil == 'cizgi' else 6; arr[..., :3] = (n[..., None].astype(int) * al // 255); arr[..., 3] = al
    doku = cairo.ImageSurface.create_for_data(arr, cairo.FORMAT_ARGB32, W // 2, H // 2)
    dc = cairo.Context(vig); dc.scale(2, 2); dc.set_source_surface(doku, 0, 0); dc.paint()

    def arkaplan(ad):
        if ad not in onb:
            s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); q = cairo.Context(s); (BG[ad] if isinstance(ad, str) else ad)(q); onb[ad] = s
        return onb[ad]

    def kare(c, t):
        i = max([k for k, b in enumerate(bas) if t >= b - 1e-6] + [0]); s = SAH[i]; t0 = s.t; t1 = SAH[i + 1].t if i + 1 < len(SAH) else ep.end; d = t - t0
        z = s.zoom * (1 + .045 * min(1, d / max(.5, t1 - t0))) * (1 + .05 * max(0, 1 - d / .3) * (i > 0)); z = max(z, 1.0)
        cx = min(max(s.cx, 540 / z), W - 540 / z); cy = min(max(s.cy, 960 / z), H - 960 / z); q = s.shake
        c.save(); c.translate(540 + q * math.sin(t * 41), 960 + q * math.cos(t * 33)); c.scale(z * (1.02 if q else 1), z * (1.02 if q else 1)); c.translate(-cx, -cy)
        c.set_source_surface(arkaplan(s.bg), 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint()
        def pr(L):
            for (ad, xy, *_r) in _parcala(L):
                c.save(); c.translate(xy[0], xy[1] if len(xy) > 1 else FY); k = xy[2] if len(xy) > 2 else 1.0; c.scale(k, k); P[ad](c, t); c.restore()
        pr(s.arka); K = _parcala(s.kim); yer = {}
        olcek = {1: 1.06, 2: 1.0, 3: .86}.get(len(K), .74); sp = s.sp(t) if callable(s.sp) else s.sp; sp = sp if isinstance(sp, (list, tuple)) else [sp]
        for (ad, xy, poz, ifa, bay) in K:
            y = xy[1] if len(xy) > 1 else FY; k = xy[2] if len(xy) > 2 else olcek; kk = dict(KIS[ad]); x = xy[0]; ks = ad in sp
            if 'y' in bay: x += (60 if '<' not in bay else -60) * (d - (t1 - t0) / 2)
            if ifa: kk['ifade'] = ifa
            kisi(c, x, y, k, t, ep.M(t) if ks else 0.0, poz=poz, bak=(-1 if '<' in bay else 1 if '>' in bay else 0) * .85, konusuyor=ks, titre='t' in bay, yuru='y' in bay, yat=(1 if '>' in bay else -1) if 'l' in bay else 0, egik=.16 * (1 if '>' in bay else -1) if 's' in bay else 0, sabit='0' in bay, terle='d' in bay, faz=faz[ad], **kk)
            yer[ad] = (x, y - 930 * k if 'l' not in bay else y - 330 * k, k)
        pr(s.prop)
        if s.ek: s.ek(c, t, d)
        for f in ([s.fx] if isinstance(s.fx, str) else (s.fx or [])):
            ad, _, kim = f.partition('@'); fx_, fy_ = (yer[kim][0], yer[kim][1]) if kim in yer else (tuple(map(float, kim.split(','))) if kim else ((yer[K[0][0]][0], yer[K[0][0]][1]) if K else (540, 700))); efekt(c, ad, fx_, fy_, t, d)
        c.restore()
        if i > 0 and t0 > .3 and d < .2:       # geçiş
            e = ease(d / .2)
            if i % 2: c.rectangle(W * e, 0, W, H); src(c, '#ffd23f' if i % 4 == 1 else INKC); c.fill()
            else: c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.new_path(); c.rectangle(0, 0, W, H); c.new_sub_path(); c.arc(540, 860, 20 + 1250 * e, 0, math.tau); src(c, INKC); c.fill(); c.restore()
        c.set_source_surface(vig, 0, 0); c.paint()
        if s.yazi and (t > 3.05 or t0 > 2.9):
            tt = max(t0 + .06, 3.0 if t0 < 2.9 else 0); k = back((t - tt) / .28)
            if k > 0 and t >= tt:
                L = _sar(c, s.yazi, 74, 960) if tw(c, s.yazi, 74) > 960 else [s.yazi]; sz = 74 if len(L) < 3 else 60; y0 = s.yazi_y or (345 if callable(s.bg) or s.bg in TABELALI else 330 if len(L) < 2 else 262)
                c.save(); c.translate(540, y0); c.rotate(-.025); c.scale(k, k)
                for j, l in enumerate(L): yaz(c, l, 0, j * sz * 1.18, sz, s.renk, INKC, 20)
                c.restore()
        if s.balon and d > .12:
            ad, soz = s.balon[0], s.balon[1]; gec = s.balon[2] if len(s.balon) > 2 else .12
            if d > gec:
                X, Y, k0 = yer.get(ad, (540, 700, 1)); X, Y = (X - cx) * z + 540, (Y - cy) * z + 960; L = _sar(c, soz, 50, 600); w = max(tw(c, l, 50) for l in L) + 76; h = len(L) * 60 + 46; bx = min(max(X, w / 2 + 24), W - w / 2 - 24); by = max(Y - 46 - h / 2, 210 + h / 2); k = back((d - gec) / .22)
                if s.yazi: by = max(by, (s.yazi_y or 330) + 90 + h / 2)
                c.save(); c.translate(bx, by); c.scale(max(.01, k), max(.01, k)); tx = min(max(X - bx, -w / 2 + 50), w / 2 - 50)
                def bp(): rr(c, -w / 2, -h / 2, w, h, 40)
                fl(c, bp, '#ffffff'); bp(); src(c, INKC); c.set_line_width(7); c.stroke(); poly(c, [(tx - 22, h / 2 - 5), (tx + 22, h / 2 - 5), (tx + 6, h / 2 + 40)]); src(c, '#ffffff'); c.fill(); cizgi(c, [(tx - 22, h / 2), (tx + 6, h / 2 + 42), (tx + 22, h / 2)], 7, INKC); poly(c, [(tx - 19, h / 2 - 9), (tx + 19, h / 2 - 9), (tx + 14, h / 2 + 6), (tx - 14, h / 2 + 6)]); src(c, '#ffffff'); c.fill()
                for j, l in enumerate(L): yaz(c, l, 0, -h / 2 + 68 + j * 60, 50, INKC, None)
                c.restore()
        if t < 3.0 and hook:        # kanca kartı
            a = min(1, (3.0 - t) / .25); k = .92 + .08 * back(t / .25); c.save(); c.translate(540, 290); c.scale(k, k); c.push_group()
            sz2 = 68
            while tw(c, hook[1], sz2) > 900: sz2 -= 2
            sz1 = min(54, 54 * 900 / max(900, tw(c, hook[0], 54))); rr(c, -490, -112, 980, 224, 34); src(c, '#fff6df'); c.fill_preserve(); src(c, INKC); c.set_line_width(9); c.stroke(); yaz(c, hook[0], 0, -26, sz1, INKC, None); yaz(c, hook[1], 0, 64, sz2, '#e0331f', None); c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
        for ch in ep.chunks:        # altyazı
            if ch[0] - .04 <= t < ch[1]:
                ws = [TRU(sansur(w[2])) for w in ch[2]]; hi = max([j for j, w in enumerate(ch[2]) if t >= w[0] - .03] + [0]); sz = 68; sp_ = sz * .36; wd = [tw(c, w, sz) for w in ws]; tot = sum(wd) + sp_ * (len(ws) - 1); k = min(1, 980 / tot); c.save(); c.translate(540, 1610); c.scale(k, k); X = -tot / 2
                for j, (w, q) in enumerate(zip(ws, wd)):
                    c.save(); c.translate(X + q / 2, 0); (j == hi) and c.scale(1.1, 1.1); yaz(c, w, 0, 0, sz, '#ffd23f' if j == hi else '#ffffff', INKC, 20); c.restore(); X += q + sp_
                c.restore(); break
        if soru and t > ep.end - 2.4: yaz(c, soru, 540, 1716, min(44, 44 * 980 / max(980, tw(c, soru, 44))), '#ffffff', INKC, 12)
        if t > ep.end - 1.2: yaz(c, "@cizgikesitai", 540, 1786, 38, '#ffd23f', INKC, 10)
        if ep.chunks: c.rectangle(0, 0, W, 12); src(c, '#2b1a1c', .6); c.fill(); c.rectangle(0, 0, W * min(1, t / ep.end), 12); src(c, '#ffd23f'); c.fill()
    return kare


def calistir(ep, kare, argv):
    if argv[1] == 'on':       # önizleme: on t1 t2 ...  → /tmp/on_<klasör>.jpg
        import cv2
        T = [float(v) for v in argv[2:]] or ep.orta; R = []
        for tm in T:
            s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); kare(cairo.Context(s), min(tm, ep.end - .05)); s.flush(); a = np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3]; R.append(cv2.resize(a, (270, 480), interpolation=cv2.INTER_AREA))
        while len(R) % 8: R.append(np.zeros_like(R[0]))
        n = 8; out = f"/tmp/on_{os.path.basename(os.getcwd())}.jpg"; cv2.imwrite(out, np.vstack([np.hstack(R[k:k + n]) for k in range(0, len(R), n)]), [1, 86]); print(out); return
    n = int(ep.end * FPS); out = argv[1]
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-ss", str(ep.start), "-i", ep.src, "-map", "0:v", "-map", "1:a", "-t", str(ep.end), "-af", f"afade=t=out:st={ep.end - .3}:d=0.3",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "26", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out + ".tmp.mp4"]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    for i in range(n): kare(cairo.Context(s), i / FPS); s.flush(); p.stdin.write(s.get_data())
    p.stdin.close(); r = p.wait()
    if r == 0: os.replace(out + ".tmp.mp4", out)
    sys.exit(r)


# ================================================================ bölüm paketi
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _duzelt(tr, fix):
    """fix: {"kelime": "yeni"} her yerde; {"kelime@12": "yeni"} 12. saniyeden sonraki ilk eşleşme; "" siler."""
    import json
    W_ = [w for s in tr for w in s['w']]; fix = dict(fix or {})
    for a_, b_ in fix.pop('SIL', []):     # anlaşılmayan konuşma: altyazısız aralık
        for w in W_:
            if a_ <= w[0] < b_: w[2] = ''
    for w in W_: w[2] = w[2].replace("''", '').replace('"', '').replace('“', '').replace('”', '')
    for a_, b_ in zip(W_, W_[1:]):      # "10" + ".000" / "1" + ".5" birleştir
        q_ = b_[2].strip()
        if len(q_) > 1 and ((q_[0] in '.,-' and q_[1].isdigit() and a_[2].strip()[-1:].isdigit()) or (q_[0] in "'’" and b_[2][:1] != ' ')): b_[2] = ' ' + a_[2].strip() + q_; b_[0] = a_[0]; a_[2] = ''
    for k, v in (fix or {}).items():
        ad, _, z = k.partition('@')
        for w in W_:
            c_ = w[2].strip(); core = c_.strip('.,?!…"'); 
            if core == ad and (not z or w[0] >= float(z) - .3):
                w[2] = ' ' + (c_.replace(core, v) if v else ''); 
                if z: break
    for s in tr: s['w'] = [w for w in s['w'] if w[2].strip()]
    return tr


def kur(vid, end, KIS, SAH, hook, soru, meta, fix=None, start=0.0, kes=None, stil='cizgi', argv=None):
    """Tek komutla bölüm: python3 animasyon.py on [t...] | paket"""
    import json
    argv = argv or sys.argv; d = os.path.dirname(os.path.abspath(argv[0])); os.chdir(d)
    D = next(p for p in (f'/home/claude/aday{k}/{vid}' for k in range(16, 40)) if os.path.exists(p)); src_, trp = D + '/src.mp4', D + '/tr.json'
    if kes and kes.startswith('oto'):      # "oto:a-b,c-d" → bu aralıklarda uzun susmaları kısalt
        ar = [tuple(map(float, p.split('-'))) for p in kes.split(':', 1)[1].split(',')] if ':' in kes else [(start, end)]; kp = []
        for a, b in ar:
            son_ = a
            for w in [w for s_ in json.load(open(trp)) for w in s_['w'] if a - .05 <= w[0] < b]:
                if w[0] - son_ > .75: kp.append((a, son_ + .28)); a = w[0] - .22
                son_ = max(son_, min(w[1], w[0] + 1.6))
            kp.append((a, b))
        kes = ','.join(f'{a:.2f}-{b:.2f}' for a, b in kp if b - a > .15)
    if kes:
        kp = [tuple(map(float, p.split('-'))) for p in kes.split(',')]
        def mp_(t):
            o = 0.0
            for a, b in kp:
                if t < a: return o
                if t <= b: return o + t - a
                o += b - a
            return o
        for x_ in SAH: x_.t = mp_(x_.t)
        SAH = [x_ for i_, x_ in enumerate(SAH) if i_ == len(SAH) - 1 or SAH[i_ + 1].t - x_.t > .35]
        fix = dict(fix or {}); sil_ = [(mp_(a), mp_(b)) for a, b in fix.pop('SIL', [])]
        fix = {(k.split('@')[0] + '@' + str(mp_(float(k.split('@')[1]) - .3) + .3) if '@' in k else k): v for k, v in (fix or {}).items()}
        if sil_: fix['SIL'] = sil_
        end = min(mp_(end), sum(b - a for a, b in kp)); start = 0.0
        if 'kapak' in meta: meta['kapak'] = mp_(meta['kapak'])
        imz = D + '/kes.txt'
        if not os.path.exists(imz) or open(imz).read() != kes:
            subprocess.run([sys.executable, KOK + '/araclar/kes.py', src_, trp, D, kes], check=True, stdout=subprocess.DEVNULL); open(imz, 'w').write(kes)
        src_, trp = D + '/src_cut.mp4', D + '/tr_cut.json'
    t2 = f'/tmp/_tr_{vid}.json'; json.dump(_duzelt(json.load(open(trp)), fix), open(t2, 'w'))
    ep = Episode(src_, t2, end, {}, start=start)
    if argv[1] == 'yazi': print(' '.join(f"{a:.1f}:{w}" for a, b, w in ep.words)); return
    b_ = sorted(x.t for x in SAH) + [end]; ep.orta = [min(a + .62 * (z - a), end - .1) for a, z in zip(b_, b_[1:])]
    kare = bolum(ep, KIS, SAH, hook, soru, stil)
    if argv[1] == 'on': return calistir(ep, kare, argv)
    if argv[1] in ('paket', 'video'):
        if os.fork() == 0: calistir(ep, kare, ['', 'video.mp4'])
        _, r = os.wait()
        if r: sys.exit('render hatası')
    # kapak
    if argv[1] == 'video': return
    ts = meta.get('kapak', end * .5); sv, c_ = ep.chunks, None; ep.chunks = []
    k2 = bolum(ep, KIS, [S(**{k: (None if k in ('yazi', 'balon') else v) for k, v in s.__dict__.items()}) for s in SAH], None, None, stil); s0 = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); k2(cairo.Context(s0), ts); ep.chunks = sv; c0 = cairo.Context(s0); L1_ = _sar(c0, hook[0], 72, 860); L2_ = _sar(c0, hook[1], 104, 900); alt_ = 250 + 70 + len(L1_) * 84 + len(L2_) * 112
    sc_ = [x for x in SAH if x.t <= ts + 1e-6][-1]; K_ = _parcala(sc_.kim); o_ = {1: 1.06, 2: 1.0, 3: .86}.get(len(K_), .74); ust_ = min([(p[1][1] if len(p[1]) > 1 else FY) - 950 * (p[1][2] if len(p[1]) > 2 else o_) for p in K_ if 'l' not in p[4]] or [500]); dy = meta.get('kaydir', max(0, alt_ + 30 - ust_))
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.save(); c.translate(0, dy); c.set_source_surface(s0, 0, 0); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); c.restore()
    L1 = _sar(c, hook[0], 72, 860); L2 = _sar(c, hook[1], 104, 900); hh = 70 + len(L1) * 84 + len(L2) * 112; y0 = 250
    c.save(); c.translate(540, y0); c.rotate(-.025); rr(c, -496, 0, 992, hh, 40); src(c, '#fff6df'); c.fill_preserve(); src(c, INKC); c.set_line_width(12); c.stroke(); y = 82
    for l in L1: yaz(c, l, 0, y, 72, INKC, None); y += 84
    y += 28
    for l in L2: yaz(c, l, 0, y, min(104, 104 * 920 / max(920, tw(c, l, 104))), '#e0331f', None); y += 112
    c.restore(); st = meta.get('serit', 'GERÇEK HİKÂYE'); sf_ = min(56, 56 * 900 / tw(c, st, 56)); w_ = tw(c, st, sf_) + 100; rr(c, 540 - w_ / 2, 1640, w_, 110, 55); src(c, '#ffd23f'); c.fill_preserve(); src(c, INKC); c.set_line_width(9); c.stroke(); yaz(c, st, 540, 1715, sf_, INKC, None)
    s.write_to_png('kapak.png'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'kapak.png', '-q:v', '3', 'kapak.jpg'], check=True, stdin=subprocess.DEVNULL); os.remove('kapak.png')
    # metinler
    J = meta['juri']; kanca = f"{hook[0]} {hook[1]}"; adlar = ['Kanca', 'Hikâye akışı', 'Final vuruşu', 'Karikatüre uygunluk', 'Hedef kitle', 'Risk (yüksek = düşük risk)']; hes = meta['hesap']
    sah = [str(x.yazi or (x.balon[1] if x.balon else x.bg)) for x in SAH]
    import datetime
    open('kaynak.md', 'w').write('\n'.join([f"# {os.path.basename(d)}", '', '| Alan | Değer |', '|---|---|', f"| Kaynak | https://www.tiktok.com/{hes}/video/{vid} |", f"| Sahibi | {hes} (anlatan: {meta['anlatan']}) |", f"| Kaynak istatistik (listelendiğinde) | {meta['izl']} izlenme |", f"| Tür | {meta['tur']} |", f"| Süre | {end:.0f} sn{' (kırpıldı)' if kes or start else ''} |", f"| Kanca yazısı | \"{kanca}\" |", "| Açılış tekniği | Yarım kalan olay kancası |", f"| Çizim tarzı | yeni kit ({'mürekkepli' if stil == 'cizgi' else 'vektör'}, araclar/yeni_kit.py) |", '', '## Viral Jürisi', '', '| Ölçüt | Puan |', '|---|---|'] + [f"| {n} | {v}/10 |" for n, v in zip(adlar, J)] + [f"| **Toplam** | **{sum(J)}/60** |", '', '## Sahneler', ''] + [f"{i + 1}. {x}" for i, x in enumerate(sah)]) + '\n')
    open('aciklama.txt', 'w').write(f"{kanca}\n\n{meta['ozet']}\n\n{soru}\n\n🎙️ Ses: {hes}\n\n{' '.join(['#cizgikesitai'] + meta['etiket'])}\n")
    open('ONAYLANDI', 'w').write(f"Viral Jürisi: {sum(J)}/60 — onaylandı ({datetime.date.today()})\n")
    r = subprocess.run([sys.executable, KOK + '/araclar/aciklama_kontrol.py', d], capture_output=True, text=True).stdout; print(os.path.basename(d), sum(J), 'HAZIR' if 'HAZIR' in r else 'BAK' if 'BAK' in r else r[-300:], os.path.exists('video.mp4') and f"{os.path.getsize('video.mp4') / 1e6:.1f} MB")
