"""Vektör tarzı kit (kullanıcı 2026-12-17'de seçti): sinematik düz vektör, renk geçişleri, yumuşak gölge, kenar ışığı.
Ses/kelime altyapısı motor.Episode + motor.run ile ortak. Kullanım: videolar/*-v bölümlerine bak."""
import math, random
import cairo
import numpy as np

W, H, FPS = 1080, 1920, 30
_RNG = random.Random(7)


# ================================================================ temel yardımcılar
def hx(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)


def mixc(a, b, t):
    A, B = hx(a), hx(b); return '#%02x%02x%02x' % tuple(int(255 * (A[i] * (1 - t) + B[i] * t)) for i in range(3))


def lin(x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, col in stops:
        g.add_color_stop_rgba(o, *(hx(col) if isinstance(col, str) else col))
    return g


def src(c, col, a=1.0):
    r, g, b, _ = hx(col); c.set_source_rgba(r, g, b, a)


def blob(c, pts):
    n = len(pts); P = [np.array(p, float) for p in pts]
    c.new_path(); c.move_to(*P[0])
    for i in range(n):
        p0, p1, p2, p3 = P[i - 1], P[i], P[(i + 1) % n], P[(i + 2) % n]
        c.curve_to(*(p1 + (p2 - p0) / 6), *(p2 - (p3 - p1) / 6), *p2)
    c.close_path()


def ell(c, cx, cy, rx, ry, rot=0.0):
    c.new_path(); c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(max(rx, .1), max(ry, .1))
    c.arc(0, 0, 1, 0, math.tau); c.restore(); c.close_path()


def cap(c, p0, p1, r):
    x0, y0 = p0; x1, y1 = p1; a = math.atan2(y1 - y0, x1 - x0)
    c.new_path(); c.arc(x1, y1, r, a - math.pi / 2, a + math.pi / 2); c.arc(x0, y0, r, a + math.pi / 2, a + 3 * math.pi / 2); c.close_path()


def rr(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2); c.new_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def shade(c, path, base, dark=None, off=(22, 14), rim_col=None, rim_w=6):
    """Düz gölgelendirme: koyu taban + ışığa kaydırılmış açık kopya (+ isteğe bağlı kenar ışığı)."""
    dark = dark or mixc(base, '#2a1f3d', 0.28)
    path(); src(c, dark); c.fill()
    c.save(); path(); c.clip(); c.translate(-off[0], -off[1]); path(); src(c, base); c.fill(); c.restore()
    if rim_col:
        c.save(); path(); c.clip(); c.translate(-5, -4); path(); c.set_line_width(rim_w); src(c, rim_col, .75); c.stroke(); c.restore()


def flat(c, path, col, a=1.0):
    path(); src(c, col, a); c.fill()


def soft_shadow(c, x, y, rx, ry, a=0.28):
    g = cairo.RadialGradient(x, y, 1, x, y, rx)
    g.add_color_stop_rgba(0, 0.16, 0.08, 0.16, a); g.add_color_stop_rgba(1, 0.16, 0.08, 0.16, 0)
    c.save(); c.translate(x, y); c.scale(1, ry / rx); c.translate(-x, -y)
    c.arc(x, y, rx, 0, math.tau); c.set_source(g); c.fill(); c.restore()


# ================================================================ karakter
SKINS = {'acik': '#f6cfae', 'bugday': '#eab48d', 'esmer': '#c98d68', 'yanik': '#f4a383'}


def kisi(c, x, y, s, t, m=0.0, *, skin='bugday', hair='#3a2a22', style='kisa', beard=None, glasses=False,
         top='#3d6fb6', bottom='#2f3a4f', shoes='#2a2430', body='normal', female=False, expr='normal',
         pose='dur', face=0.0, hat=None, headset=False, phase=0.0, look=0.0):
    """3/4 önden tam boy karakter. (x, y) ayak ortası, boy ~ 720*s. m: ağız açıklığı 0..1.
    style: kisa|kel|uzun|topuz|kivircik|yan ; beard: None|sakal|biyik|kirli ; body: normal|sisman|zayif
    expr: normal|soku|gulme|kizgin|uzgun|sinsi ; pose: dur|anlat|eller_yuzde|telefon|kollar_yukari|isaret|bel"""
    SK = SKINS.get(skin, skin); SKD = mixc(SK, '#8a4a3a', 0.35); SKR = mixc(SK, '#ffffff', 0.45)
    br = 2.5 * math.sin(t * 2.2 + phase)                       # nefes
    wide = {'normal': 1.0, 'sisman': 1.32, 'zayif': 0.85}[body]
    c.save(); c.translate(x, y); c.scale(s, s)
    soft_shadow(c, 0, 0, 150 * wide, 26)
    # bacaklar
    for lx in (-42, 42):
        shade(c, lambda lx=lx: cap(c, (lx * wide * 0.9, -300), (lx * 1.05, -30), 34 * min(wide, 1.15)), bottom, off=(14, 0))
        shade(c, lambda lx=lx: ell(c, lx * 1.05 + 10, -14, 52, 22), shoes, off=(8, 6))
    hy = -735 - br
    if style == 'uzun' or (female and style in ('uzun', 'yan')):   # arka saç gövdenin arkasında
        shade(c, lambda: blob(c, [(-140, hy - 60), (-150, hy + 140), (-110, hy + 250), (110, hy + 250), (150, hy + 140), (140, hy - 60)]),
              hair, off=(16, 10))
    # gövde
    tw = 118 * wide
    torso = lambda: blob(c, [(-tw, -300), (-tw - 8, -420), (-tw * 0.85, -540 - br), (0, -560 - br), (tw * 0.85, -540 - br),
                             (tw + 8, -420), (tw, -300), (0, -285)])
    if female:
        torso = lambda: blob(c, [(-tw * 1.05, -280), (-tw * 0.8, -420), (-tw * 0.78, -540 - br), (0, -560 - br),
                                 (tw * 0.78, -540 - br), (tw * 0.8, -420), (tw * 1.05, -280), (0, -270)])
    shade(c, torso, top, off=(26, 16), rim_col=mixc(top, '#ffffff', .55))
    if body == 'sisman':
        shade(c, lambda: ell(c, 10, -390, tw * 0.85, 120), top, off=(24, 14))
    # kollar (poza göre)
    sw = tw * 0.92
    wave = math.sin(t * 5 + phase)
    L, R = (-sw, -520), (sw, -520)
    if pose == 'dur':
        arms = [(L, (-sw - 30, -400), (-sw - 10, -300)), (R, (sw + 30, -400), (sw + 10, -300))]
    elif pose == 'anlat':
        arms = [(L, (-sw - 30, -400), (-sw - 10, -300)), (R, (sw + 70, -420), (sw + 120 + 25 * wave, -540 + 30 * wave))]
    elif pose == 'eller_yuzde':
        arms = [(L, (-sw - 50, -420), (-62, -650)), (R, (sw + 50, -420), (62, -650))]
    elif pose == 'telefon':
        arms = [(L, (-sw - 30, -400), (-sw - 10, -300)), (R, (sw + 60, -430), (90, -690))]
    elif pose == 'kollar_yukari':
        arms = [(L, (-sw - 80, -640), (-sw - 60 + 15 * wave, -800)), (R, (sw + 80, -640), (sw + 60 - 15 * wave, -800))]
    elif pose == 'isaret':
        arms = [(L, (-sw - 30, -400), (-sw - 10, -300)), (R, (sw + 110, -540), (sw + 230, -560))]
    else:  # bel
        arms = [(L, (-sw - 70, -420), (-sw + 10, -340)), (R, (sw + 70, -420), (sw - 10, -340))]
    for (p0, p1, p2) in arms:
        shade(c, lambda p0=p0, p1=p1: cap(c, p0, p1, 30), top, off=(10, 8))
        shade(c, lambda p1=p1, p2=p2: cap(c, p1, p2, 27), top, off=(10, 8))
        shade(c, lambda p2=p2: ell(c, p2[0], p2[1], 30, 30), SK, SKD, off=(8, 6))
    if pose == 'telefon':
        shade(c, lambda: rr(c, 70, -760, 46, 92, 10), '#2b2b33', off=(6, 4))
    # boyun + kafa
    fx = 40 * face
    shade(c, lambda: cap(c, (0, -560), (fx * 0.3, -620), 42), SK, SKD, off=(12, 6))
    hy = -735 - br
    head = lambda: blob(c, [(-118 + fx * .3, hy - 10), (-100 + fx * .3, hy - 110), (fx * .5, hy - 150), (100 + fx * .6, hy - 110),
                             (120 + fx * .6, hy - 10), (90 + fx * .6, hy + 85), (fx * .6, hy + 120), (-88 + fx * .3, hy + 85)])
    shade(c, head, SK, SKD, off=(26, 16), rim_col=SKR)
    for ex in (-1, 1):  # kulaklar
        if style in ('uzun',) and female:
            break
        shade(c, lambda ex=ex: ell(c, ex * 118 + fx * (0.3 if ex < 0 else 0.6), hy + 5, 22, 34), SK, SKD, off=(6, 4))
    # saç
    if style == 'kisa':
        shade(c, lambda: blob(c, [(-118 + fx * .3, hy - 20), (-112, hy - 110), (fx * .5, hy - 160), (112 + fx * .6, hy - 110),
                                   (120 + fx * .6, hy - 30), (80 + fx * .6, hy - 95), (fx * .5, hy - 105), (-80, hy - 92)]), hair, off=(12, 8))
    elif style == 'kivircik':
        for k in range(11):
            a = math.pi + k / 10 * math.pi
            shade(c, lambda a=a: ell(c, fx * .5 + 112 * math.cos(a), hy - 70 + 85 * math.sin(a), 42, 42), hair, off=(8, 6))
    elif style == 'yan':
        shade(c, lambda: blob(c, [(-120, hy - 10), (-110, hy - 120), (fx * .5, hy - 158), (118 + fx * .6, hy - 100), (125 + fx * .6, hy - 20),
                                   (60 + fx * .6, hy - 110), (-40, hy - 70)]), hair, off=(12, 8))
    elif style in ('uzun', 'topuz'):
        shade(c, lambda: blob(c, [(-125, hy + 20), (-115, hy - 110), (fx * .5, hy - 162), (115 + fx * .6, hy - 110), (125 + fx * .6, hy + 20),
                                   (95 + fx * .6, hy - 70), (fx * .5, hy - 110), (-95, hy - 70)]), hair, off=(12, 8))
        if style == 'topuz':
            shade(c, lambda: ell(c, fx * .5, hy - 190, 62, 52), hair, off=(10, 8))
    elif style == 'kel':
        flat(c, lambda: ell(c, -30 + fx * .4, hy - 105, 46, 18, -0.3), '#ffffff', .25)
    if hat:
        shade(c, lambda: blob(c, [(-125, hy - 60), (-110, hy - 140), (fx * .5, hy - 175), (115, hy - 140), (128, hy - 60)]), hat, off=(10, 8))
        shade(c, lambda: ell(c, 40 + fx, hy - 62, 150, 26), hat, off=(6, 4))
    # yüz
    blink = (t + phase * 1.3) % 3.7 < 0.12
    eye_y = hy - 20
    ew = {'soku': 30, 'normal': 24, 'gulme': 22, 'kizgin': 22, 'uzgun': 22, 'sinsi': 22}[expr]
    for ex in (-1, 1):
        exx = ex * 48 + fx
        if blink or expr == 'gulme':
            c.new_path(); c.arc(exx, eye_y + 8, 18, math.pi * 1.15, math.pi * 1.85) if expr == 'gulme' else (c.move_to(exx - 18, eye_y), c.line_to(exx + 18, eye_y))
            c.set_line_width(7); src(c, '#2a1a20'); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        else:
            flat(c, lambda exx=exx: ell(c, exx, eye_y, ew, ew * 1.15), '#ffffff')
            flat(c, lambda exx=exx: ell(c, exx + 6 * face + 8 * look, eye_y + 2, ew * 0.45, ew * 0.55), '#20141a')
            flat(c, lambda exx=exx: ell(c, exx + 3 + 6 * face, eye_y - 5, 4, 4), '#ffffff')
            if expr == 'sinsi':
                flat(c, lambda exx=exx: ell(c, exx, eye_y - 14, ew + 4, 14), SK)
        tilt = {'normal': 0, 'soku': -0.15, 'gulme': 0, 'kizgin': 0.35, 'uzgun': -0.35, 'sinsi': 0.2}[expr] * -ex
        by = eye_y - 48 - (10 if expr == 'soku' else 0)
        c.save(); c.translate(exx, by); c.rotate(tilt); rr(c, -26, -8, 52, 16, 8); src(c, hair if style != 'kel' else '#5a4035'); c.fill(); c.restore()
        if glasses:
            c.new_path(); c.arc(exx, eye_y, 34, 0, math.tau); c.set_line_width(6); src(c, '#1d1d24'); c.stroke()
    if glasses:
        c.new_path(); c.move_to(fx - 14, eye_y); c.line_to(fx + 14, eye_y); c.set_line_width(6); c.stroke()
    shade(c, lambda: ell(c, 14 + fx * 1.3, hy + 22, 20, 26), mixc(SK, '#d4684f', .25), off=(6, 4))
    my = hy + 68
    if beard in ('sakal', 'kirli'):
        a = 1.0 if beard == 'sakal' else 0.35
        bc = hair if style != 'kel' else '#6b5a50'
        c.save(); c.push_group()
        blob(c, [(-112 + fx * .3, hy - 5), (-90, hy + 90), (fx * .6, hy + 132), (92 + fx * .6, hy + 90), (118 + fx * .6, hy - 5),
                 (70 + fx, hy + 40), (fx, hy + 58), (-60 + fx * .5, hy + 40)]); src(c, bc); c.fill()
        c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    open_ = max(m, 0.55 if expr in ('soku',) else 0.0, 0.35 if expr == 'gulme' else 0.0)
    if open_ > 0.08:
        shade(c, lambda: ell(c, 6 + fx, my, 22 + 12 * open_, 6 + 24 * open_), '#4a1420', off=(0, 0))
        flat(c, lambda: ell(c, 6 + fx, my + 8 + 10 * open_, 14 + 6 * open_, 4 + 6 * open_), '#e0606a')
    else:
        c.new_path()
        if expr in ('gulme', 'normal', 'sinsi'):
            c.arc(6 + fx, my - 16, 26, math.pi * 0.2, math.pi * 0.8)
        elif expr == 'uzgun':
            c.arc(6 + fx, my + 16, 22, math.pi * 1.2, math.pi * 1.8)
        else:
            c.move_to(-14 + fx, my); c.line_to(26 + fx, my)
        c.set_line_width(7); src(c, '#4a1a20'); c.stroke()
    if beard in ('biyik', 'sakal'):
        shade(c, lambda: blob(c, [(-34 + fx, my - 14), (6 + fx, my - 26), (46 + fx, my - 14), (40 + fx, my - 4), (6 + fx, my - 12), (-28 + fx, my - 4)]),
              hair if style != 'kel' else '#5a4035', off=(4, 4))
    if headset:
        c.new_path(); c.arc(fx * .5, hy - 20, 138, math.pi * 1.05, math.pi * 1.95); c.set_line_width(16); src(c, '#1d1d24'); c.stroke()
        shade(c, lambda: rr(c, -150 + fx * .3, hy - 40, 40, 80, 14), '#1d1d24', off=(4, 4))
        shade(c, lambda: rr(c, 112 + fx * .6, hy - 40, 40, 80, 14), '#e94560', off=(4, 4))
    c.restore()


# ================================================================ mekânlar
def _sky(c, top, mid, low, horizon=1100):
    c.rectangle(0, 0, W, horizon); c.set_source(lin(0, 0, 0, horizon, [(0, top), (0.6, mid), (1, low)])); c.fill()


def _floor(c, y0, a, b, lines='#00000014'):
    c.rectangle(0, y0, W, H - y0); c.set_source(lin(0, y0, 0, H, [(0, a), (1, b)])); c.fill()


def _wall(c, y1, a, b):
    c.rectangle(0, 0, W, y1); c.set_source(lin(0, 0, 0, y1, [(0, a), (1, b)])); c.fill()


def _window(c, x, y, w, h, sky=('#ffb38a', '#ffd9a8'), frame='#f4ead8'):
    shade(c, lambda: rr(c, x - 14, y - 14, w + 28, h + 28, 12), frame, off=(8, 6))
    rr(c, x, y, w, h, 6); c.set_source(lin(0, y, 0, y + h, [(0, sky[0]), (1, sky[1])])); c.fill()
    c.rectangle(x + w / 2 - 6, y, 12, h); src(c, frame); c.fill(); c.rectangle(x, y + h / 2 - 6, w, 12); c.fill()


def _lamp_glow(c, x, y, r, col='#ffd9a0', a=0.45):
    g = cairo.RadialGradient(x, y, 5, x, y, r); g.add_color_stop_rgba(0, *hx(col, a)); g.add_color_stop_rgba(1, *hx(col, 0))
    c.rectangle(x - r, y - r, 2 * r, 2 * r); c.set_source(g); c.fill()


def bg_yayin(c, t):
    """Yayıncı odası: koyu duvar, RGB şerit, monitörler, masa, mikrofon kolu (anlatıcı sahneleri)."""
    _wall(c, 1300, '#1c1730', '#2b2148')
    hue = (t * 0.15) % 1
    for i, col in enumerate(('#7b2ff7', '#f107a3', '#00d4ff')):
        _lamp_glow(c, 200 + i * 340, 380, 360, col, 0.22 + 0.08 * math.sin(t * 2 + i))
    c.rectangle(0, 300, W, 10); c.set_source(lin(0, 0, W, 0, [(0, '#7b2ff7'), (0.5, '#f107a3'), (1, '#00d4ff')])); c.fill()
    for k in range(6):   # akustik panel
        shade(c, lambda k=k: rr(c, 70 + k * 160, 420, 130, 130, 10), '#2f2552', off=(8, 6))
    shade(c, lambda: rr(c, 80, 820, 420, 260, 14), '#111018', off=(8, 6))
    rr(c, 96, 836, 388, 228, 8); c.set_source(lin(0, 836, 0, 1064, [(0, '#3a2f7a'), (1, '#1a1440')])); c.fill()
    shade(c, lambda: rr(c, 560, 800, 460, 290, 14), '#111018', off=(8, 6))
    rr(c, 576, 816, 428, 258, 8); c.set_source(lin(0, 816, 0, 1074, [(0, '#0f6e8c'), (1, '#0a2a44')])); c.fill()
    for k in range(5):
        rr(c, 600, 840 + k * 44, 200 + 120 * ((k * 37) % 3) / 3, 22, 8); src(c, '#7fe3ff', .35); c.fill()
    _floor(c, 1300, '#3a2c55', '#201933')
    shade(c, lambda: rr(c, -20, 1240, W + 40, 70, 10), '#4a3a2e', off=(0, 10), rim_col='#a88a6a')


def bg_ev(c, t, gece=False):
    _wall(c, 1300, '#f3d9c0' if not gece else '#36324f', '#e8c2a0' if not gece else '#29243f')
    _window(c, 620, 380, 340, 400, ('#ff9e7a', '#ffd6a0') if not gece else ('#0f1530', '#24305c'))
    if gece:
        flat(c, lambda: ell(c, 860, 460, 36, 36), '#fff3c4')
    shade(c, lambda: rr(c, 90, 520, 300, 220, 8), '#c99a6b', off=(8, 6))     # tablo
    rr(c, 108, 538, 264, 184, 4); c.set_source(lin(0, 538, 0, 722, [(0, '#7fb3d5'), (1, '#9fd39a')])); c.fill()
    _floor(c, 1300, '#b98a64', '#8a6146')
    shade(c, lambda: rr(c, 40, 1020, 600, 220, 60), '#6b8fb8', off=(16, 10), rim_col='#a9c8ee')   # kanepe
    shade(c, lambda: rr(c, 70, 950, 540, 130, 50), '#5a7aa3', off=(10, 8))
    if not gece:
        _lamp_glow(c, 790, 580, 520, '#ffcf9a', 0.35)


def bg_sokak(c, t, gece=False):
    if gece:
        _sky(c, '#0b1030', '#26245a', '#5a3d7a', 1250)
    else:
        _sky(c, '#5aa9e6', '#9fd3f0', '#ffe2b8', 1250)
    cols = ['#e07a5f', '#f2cc8f', '#81b29a', '#3d405b', '#e9c46a', '#a07aa8']
    for i in range(6):
        x = -40 + i * 190; h = 520 + 140 * ((i * 53) % 4) / 3
        shade(c, lambda x=x, h=h: rr(c, x, 1250 - h, 200, h, 6), cols[i] if not gece else mixc(cols[i], '#1a1838', .55), off=(14, 0))
        for wy in range(int(1250 - h + 50), 1200, 110):
            for wx in (x + 30, x + 115):
                lit = gece and ((wx + wy) % 3 == 0)
                rr(c, wx, wy, 55, 70, 4); src(c, '#ffd27a' if lit else ('#bfe3f5' if not gece else '#2a2a4a')); c.fill()
    _floor(c, 1250, '#8d8f99' if not gece else '#3a3a52', '#6a6c78' if not gece else '#24243a')
    for k in range(8):
        rr(c, k * 150 + ((t * 0) % 150), 1560, 90, 16, 6); src(c, '#f2f2f2' if not gece else '#c9c9d9', .8); c.fill()
    shade(c, lambda: rr(c, 0, 1250, W, 60, 0), '#b9b2a6' if not gece else '#4a4860', off=(0, 8))
    if gece:
        for lx in (150, 930):
            c.rectangle(lx - 6, 800, 12, 450); src(c, '#2a2840'); c.fill()
            _lamp_glow(c, lx, 800, 300, '#ffd27a', 0.5); flat(c, lambda lx=lx: ell(c, lx, 800, 24, 14), '#fff1c4')


def bg_hastane(c, t):
    _wall(c, 1300, '#d9f0ec', '#bfe3dc')
    c.rectangle(0, 900, W, 400); src(c, '#9fcfc6'); c.fill()
    shade(c, lambda: rr(c, 320, 220, 440, 110, 14), '#e63946', off=(8, 6))
    _txt(c, "ACİL", 540, 300, 70, '#ffffff')
    for k in range(4):
        shade(c, lambda k=k: rr(c, 70 + k * 250, 1000, 200, 150, 20), '#5f8fb5', off=(8, 6))
        shade(c, lambda k=k: rr(c, 70 + k * 250, 900, 200, 120, 20), '#6fa0c6', off=(8, 6))
    _floor(c, 1300, '#e7efef', '#c9d6d6')
    _lamp_glow(c, 540, 120, 700, '#ffffff', 0.25)


def bg_ucak(c, t):
    _wall(c, 1300, '#ecebe7', '#d6d3cc')
    for k in range(3):
        x = 110 + k * 320
        shade(c, lambda x=x: rr(c, x, 360, 180, 250, 90), '#c9c4bb', off=(8, 6))
        rr(c, x + 22, 382, 136, 206, 68); c.set_source(lin(0, 382, 0, 588, [(0, '#5aa9e6'), (0.7, '#cfe8f7'), (1, '#ffffff')])); c.fill()
        flat(c, lambda x=x: ell(c, x + 70 - (t * 30 % 60), 470, 40, 14), '#ffffff', .9)
    shade(c, lambda: rr(c, 0, 120, W, 120, 0), '#d6d1c7', off=(0, 10))
    _floor(c, 1300, '#4a5a7a', '#33405a')
    for k in range(3):   # koltuk sırtları
        shade(c, lambda k=k: rr(c, 40 + k * 350, 1080, 300, 420, 60), '#2f4f8f', off=(14, 8), rim_col='#7aa0e6')
        shade(c, lambda k=k: rr(c, 70 + k * 350, 1060, 240, 70, 30), '#e8e4da', off=(6, 4))


def bg_kisla(c, t):
    _sky(c, '#7fb8e6', '#b9dcf2', '#f2e6c8', 1150)
    shade(c, lambda: rr(c, 40, 620, 1000, 530, 6), '#c8b48a', off=(18, 0))
    shade(c, lambda: blob(c, [(10, 640), (540, 480), (1070, 640)]), '#8a5a3a', off=(10, 6))
    for k in range(5):
        _window(c, 100 + k * 190, 760, 110, 150, ('#9fc4de', '#d6e9f5'), '#efe6d2')
    c.rectangle(530, 300, 8, 340); src(c, '#6a6a6a'); c.fill()
    wv = math.sin(t * 3) * 10
    blob(c, [(538, 300), (700, 310 + wv), (700, 400 + wv), (538, 395)]); src(c, '#e30a17'); c.fill()
    flat(c, lambda: ell(c, 600, 352 + wv * .5, 26, 26), '#ffffff'); flat(c, lambda: ell(c, 610, 352 + wv * .5, 21, 21), '#e30a17')
    _floor(c, 1150, '#b7a98c', '#8c7f66')
    for k in range(12):
        c.new_path(); c.move_to(k * 100, 1150); c.line_to(k * 100 - 300, H); src(c, '#00000014'); c.set_line_width(3); c.stroke()


def bg_araba(c, t, gece=False):
    _sky(c, '#4f8fd6' if not gece else '#0c1230', '#a8d4f2' if not gece else '#2a2a5e', '#ffe3bf' if not gece else '#4a3a6a', 1000)
    off = (t * 600) % 400
    for k in range(5):
        x = 1200 - ((off + k * 400) % 1600)
        shade(c, lambda x=x: ell(c, x, 950, 120, 160), '#6a9e5a' if not gece else '#1f2a3a', off=(12, 6))
    c.rectangle(0, 980, W, 120); src(c, '#5a5a66' if not gece else '#2a2a3a'); c.fill()
    # iç: tavan, ön panel, direksiyon
    blob(c, [(-60, -60), (W + 60, -60), (W + 60, 340), (W - 80, 260), (80, 260), (-60, 340)]); src(c, '#2b2b33'); c.fill()
    c.rectangle(0, 1100, W, H - 1100); c.set_source(lin(0, 1100, 0, H, [(0, '#3a3a46'), (1, '#1d1d24')])); c.fill()
    shade(c, lambda: rr(c, -20, 1080, W + 40, 90, 30), '#2f2f3a', off=(0, 8), rim_col='#6a6a7a')
    for k in (-1, 1):
        c.new_path(); c.move_to(540 + k * 520, 260); c.line_to(540 + k * 440, 1100); c.set_line_width(60); src(c, '#2b2b33'); c.stroke()


def bg_dukkan(c, t):
    """Market / dönerci / restoran tezgâhı."""
    _wall(c, 1250, '#fbe3b8', '#f1c98a')
    for r in range(3):
        shade(c, lambda r=r: rr(c, 40, 260 + r * 220, 1000, 26, 6), '#9a6a44', off=(0, 6))
        for k in range(9):
            cols = ['#e63946', '#2a9d8f', '#e9c46a', '#f4a261', '#457b9d']
            shade(c, lambda r=r, k=k: rr(c, 70 + k * 108, 150 + r * 220, 84, 110, 10), cols[(k + r) % 5], off=(6, 4))
    _floor(c, 1250, '#d9c3a0', '#b89c74')
    shade(c, lambda: rr(c, -20, 1180, W + 40, 260, 20), '#e9e2d4', off=(0, 14), rim_col='#ffffff')
    c.rectangle(-20, 1180, W + 40, 40); src(c, '#c94f4f'); c.fill()


def bg_orman(c, t, gece=False):
    _sky(c, '#2b4f7a' if not gece else '#070b1e', '#e98a5a' if not gece else '#1c2450', '#ffd29a' if not gece else '#3a2e5a', 1150)
    if gece:
        for k in range(40):
            r = random.Random(k); flat(c, lambda r=r: ell(c, r.random() * W, r.random() * 700, 3, 3), '#ffffff', .8)
    for layer, (col, y0, n) in enumerate((('#5d4a7a', 950, 7), ('#3f3560', 1050, 6), ('#2a2445', 1150, 5))):
        for k in range(n):
            x = (k + 0.5) * W / n + (layer * 60) % 120 - 60
            blob(c, [(x - 120, y0 + 120), (x, y0 - 260 - 40 * (k % 3)), (x + 120, y0 + 120)])
            src(c, col if not gece else mixc(col, '#05050f', .5)); c.fill()
    _floor(c, 1250, '#3a4a2e' if not gece else '#1a2018', '#232c1c' if not gece else '#0e120c')
    if gece:
        _lamp_glow(c, 540, 1350, 420, '#ff9a3c', 0.5)


def bg_sinif(c, t):
    _wall(c, 1250, '#e9e4d2', '#d8d0b6')
    shade(c, lambda: rr(c, 120, 260, 840, 480, 12), '#2f5d50', off=(10, 6), rim_col='#7aa596')
    for k, w in enumerate((420, 300, 520)):
        c.new_path(); c.move_to(200, 360 + k * 110); c.line_to(200 + w, 360 + k * 110 + 6 * math.sin(k)); c.set_line_width(8); src(c, '#e8f0e8', .8); c.stroke()
    _floor(c, 1250, '#c9a57a', '#a07c52')
    for k in range(3):
        shade(c, lambda k=k: rr(c, 40 + k * 350, 1300, 300, 60, 8), '#b07a4a', off=(6, 6))


BG = {'yayin': bg_yayin, 'ev': bg_ev, 'ev_gece': lambda c, t: bg_ev(c, t, True), 'sokak': bg_sokak,
      'sokak_gece': lambda c, t: bg_sokak(c, t, True), 'hastane': bg_hastane, 'ucak': bg_ucak, 'kisla': bg_kisla,
      'araba': bg_araba, 'araba_gece': lambda c, t: bg_araba(c, t, True), 'dukkan': bg_dukkan, 'orman': bg_orman,
      'orman_gece': lambda c, t: bg_orman(c, t, True), 'sinif': bg_sinif}


# ================================================================ yazı / kaplama
FONT = "Inter Display"


def _txt(c, s, x, y, size, col, shadow=True, weight=cairo.FONT_WEIGHT_BOLD):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, weight); c.set_font_size(size)
    e = c.text_extents(s); x0 = x - e.x_advance / 2
    if shadow:
        c.move_to(x0 + 5, y + 7); c.text_path(s); src(c, '#1f1830', .45); c.fill()
    c.move_to(x0, y); c.text_path(s); src(c, col); c.fill()
    return e


def ease(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)


def back(x):
    x = min(max(x, 0.0), 1.0); s = 1.7; x -= 1; return x * x * ((s + 1) * x + s) + 1


def etiket(c, t, t0, s, x, y, size=72, col='#ffd166', box=None, rot=-0.04, t1=None):
    """Sahneye 'pat' diye oturan etiket (squash&stretch)."""
    if t < t0 or (t1 is not None and t > t1):
        return
    k = back((t - t0) / 0.28); a = 1.0
    if t1 is not None:
        a = 1 - ease((t - (t1 - 0.2)) / 0.2)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(0.01, k), max(0.01, k))
    c.select_font_face(FONT, 0, 1); c.set_font_size(size); e = c.text_extents(s)
    if box:
        rr(c, -e.x_advance / 2 - 30, -size * 0.95, e.x_advance + 60, size * 1.35, 22)
        src(c, '#1f1830', .35 * a); c.save(); c.translate(6, 8); c.fill(); c.restore()
        rr(c, -e.x_advance / 2 - 30, -size * 0.95, e.x_advance + 60, size * 1.35, 22); src(c, box, a); c.fill()
    c.push_group(); _txt(c, s, 0, 0, size, col, shadow=not box); c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()


def balon(c, t, t0, s, x, y, tail=(0, 120), size=52, t1=None):
    """Konuşma balonu (iç ses / alıntı)."""
    if t < t0 or (t1 is not None and t > t1):
        return
    k = back((t - t0) / 0.25)
    c.save(); c.translate(x, y); c.scale(max(.01, k), max(.01, k))
    c.select_font_face(FONT, 0, 1); c.set_font_size(size); e = c.text_extents(s)
    w, h = e.x_advance + 70, size * 1.6
    rr(c, -w / 2, -h / 2, w, h, h / 2); c.new_sub_path()
    c.move_to(tail[0] - 20, h / 2 - 4); c.line_to(tail[0], tail[1]); c.line_to(tail[0] + 30, h / 2 - 4); c.close_path()
    src(c, '#1f1830', .3); c.save(); c.translate(5, 7); c.fill_preserve(); c.restore(); c.new_path()
    rr(c, -w / 2, -h / 2, w, h, h / 2); c.new_sub_path()
    c.move_to(tail[0] - 20, h / 2 - 4); c.line_to(tail[0], tail[1]); c.line_to(tail[0] + 30, h / 2 - 4); c.close_path()
    src(c, '#ffffff'); c.fill()
    c.move_to(-e.x_advance / 2, size * 0.36); c.text_path(s); src(c, '#1f1830'); c.fill()
    c.restore()


KUFUR = ('amına', 'amina', 'amk', 'koyayım', 'koyim', 'sik', 'orospu', 'piç', 'yarra', 'göt', 'siktir', 'ananı', 'amcık')


def sansur(w):
    lw = w.lower()
    if any(lw.startswith(k) for k in KUFUR):
        core = w.rstrip('.,?!'); tail = w[len(core):]
        return core[0] + '*' * max(1, len(core) - 2) + core[-1] + tail if len(core) > 2 else core[0] + '*' + tail
    return w


def altyazi(c, ep, t, y=1600):
    """Kelime kelime karaoke, koyu yarı saydam hap içinde (motor.Episode.chunks)."""
    for a, b, ch in ep.chunks:
        if a - 0.05 <= t <= b:
            words = [sansur(w[2]).replace('i', 'İ').upper() for w in ch]
            hi = max([i for i, w in enumerate(ch) if t >= w[0] - 0.03] + [0])
            c.select_font_face(FONT, 0, 1); fz = 64; c.set_font_size(fz)
            sp = c.text_extents(' ').x_advance; ws = [c.text_extents(w).x_advance for w in words]
            tw = sum(ws) + sp * (len(words) - 1); sc = min(1.0, (W - 110) / tw)
            pop = 1 + 0.08 * max(0, 1 - (t - a) / 0.12)
            c.save(); c.translate(W / 2, y); c.scale(sc * pop, sc * pop)
            hh = fz * 1.42; rr(c, -tw / 2 - 32, -hh / 2, tw + 64, hh, hh / 2); src(c, '#16111f', .62); c.fill()
            x = -tw / 2
            for i, (wd, ww) in enumerate(zip(words, ws)):
                c.move_to(x, fz * 0.36); c.text_path(wd); src(c, '#ffd166' if i == hi else '#ffffff'); c.fill()
                x += ww + sp
            c.restore()
            return


def kanca(c, t, hook, dur=3.0):
    if t > dur + 0.3:
        return
    a = min(1, t / 0.2) * (1 - ease((t - dur) / 0.3))
    for i, (s, y, size, col) in enumerate(((hook[0], 250, 62, '#ffffff'), (hook[1], 345, 96, '#ffd166'))):
        k = ease((t - 0.12 * i) / 0.3)
        c.save(); c.translate(0, 26 * (1 - k)); c.push_group()
        c.select_font_face(FONT, 0, 1); c.set_font_size(size)
        while c.text_extents(s).x_advance > W - 90 and size > 40:
            size -= 2; c.set_font_size(size)
        _txt(c, s, W / 2, y, size, col)
        c.pop_group_to_source(); c.paint_with_alpha(a * k); c.restore()


def _make_grain():
    r = np.random.default_rng(3)
    out = []
    for _ in range(3):
        n = (r.random((H // 2, W // 2)) * 255).astype(np.uint8)
        a = np.zeros((H // 2, W // 2, 4), np.uint8); a[..., 0] = a[..., 1] = a[..., 2] = n; a[..., 3] = 7
        a[..., :3] = (a[..., :3].astype(np.uint16) * 7 // 255).astype(np.uint8)  # ön çarpılmış
        s = cairo.ImageSurface.create_for_data(np.ascontiguousarray(a), cairo.FORMAT_ARGB32, W // 2, H // 2); out.append((s, a))
    return out


GRAIN = _make_grain()


def bitir(c, t, end):
    """Vinyet + film greni + ilerleme çubuğu."""
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.25, W / 2, H / 2, H * 0.78)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.06, 0.03, 0.1, 0.42)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    s, _ = GRAIN[int(t * 4) % 3]
    c.save(); c.scale(2, 2); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
    c.rectangle(0, 0, W, 10); src(c, '#2a2238'); c.fill()
    c.rectangle(0, 0, W * min(1, t / end), 10); src(c, '#ffd166'); c.fill()


def kamera(c, z, cx, cy, sx=0.0, sy=0.0):
    c.translate(W / 2 + sx, H / 2 + sy); c.scale(z, z); c.translate(-cx, -cy)


def sahne_kare(ep, scenes, hook, punch_times=()):
    """scenes: [(t0, fn(c, t, ep))]. Sahne geçişi: 0,2 sn beyaz/renkli silme + hafif zoom."""
    starts = [s[0] for s in scenes]

    def frame(c, t):
        i = max(k for k, s in enumerate(starts) if t >= s)
        t0 = starts[i]
        c.save()
        k = ease((t - t0) / 0.35) if i else 1.0
        z = 1.06 - 0.06 * k
        p = max([1 - (t - q) / 0.18 for q in punch_times if 0 <= t - q < 0.18] + [0])
        z *= 1 + 0.025 * p
        c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
        scenes[i][1](c, t, ep)
        c.restore()
        if i and t - t0 < 0.22:   # silme geçişi
            w = W * (1 - ease((t - t0) / 0.22))
            c.rectangle(W - w, 0, w, H); src(c, '#ffd166'); c.fill()
        kanca(c, t, hook)
        altyazi(c, ep, t)
        bitir(c, t, ep.end)
    return frame


# ================================================================ ek mekân / nesneler (hastane hikâyeleri)
def bg_ameliyat(c, t):
    _wall(c, 1250, '#bfe6df', '#9fd2c9')
    c.rectangle(0, 1250, W, H - 1250); c.set_source(lin(0, 1250, 0, H, [(0, '#d7e6e4'), (1, '#b4c9c6')])); c.fill()
    shade(c, lambda: ell(c, 540, 170, 230, 70), '#e8eef0', off=(0, 10), rim_col='#ffffff')       # ameliyat lambası
    for k in (-1, 0, 1):
        flat(c, lambda k=k: ell(c, 540 + k * 120, 190, 48, 26), '#fffbe6')
    g = cairo.LinearGradient(0, 200, 0, 1300); g.add_color_stop_rgba(0, 1, 1, .95, .35); g.add_color_stop_rgba(1, 1, 1, .95, 0)
    c.move_to(350, 200); c.line_to(730, 200); c.line_to(950, 1300); c.line_to(130, 1300); c.close_path(); c.set_source(g); c.fill()
    shade(c, lambda: rr(c, 830, 520, 200, 160, 14), '#2b3540', off=(6, 6))                       # monitör
    rr(c, 845, 535, 170, 130, 8); src(c, '#0f2a24'); c.fill()
    c.new_path(); x0 = 850
    for i in range(34):
        x = x0 + i * 5; ph = (i * 5 + t * 160) % 60
        y = 600 - (40 if 20 < ph < 26 else (-15 if 26 <= ph < 30 else 0))
        c.line_to(x, y)
    c.set_line_width(4); src(c, '#46f08a'); c.stroke()


def yatan(c, x, y, s, t, m=0.0, skin='bugday', hair='#2a1a10', gown='#8fd3e8', leg_up=0.0, frozen=False, expr='normal'):
    """Sedyede/yatakta yatan hasta (yan görünüş, kafa solda). leg_up: 0..1 bacak kaldırma."""
    SK = SKINS.get(skin, skin)
    if frozen:
        SK = mixc(SK, '#c9d6e8', .45); gown = mixc(gown, '#c9d6e8', .4)
    c.save(); c.translate(x, y); c.scale(s, s)
    shade(c, lambda: rr(c, -420, -20, 840, 70, 20), '#dfe7ea', off=(0, 10), rim_col='#ffffff')   # sedye
    for lx in (-360, 360):
        c.rectangle(lx - 8, 50, 16, 160); src(c, '#8c98a0'); c.fill(); flat(c, lambda lx=lx: ell(c, lx, 215, 26, 26), '#3a3f46')
    shade(c, lambda: rr(c, -410, -80, 200, 70, 30), '#ffffff', off=(6, 6))                          # yastık
    shade(c, lambda: blob(c, [(-250, -40), (-180, -150), (60, -170), (200, -120), (230, -40)]), gown, off=(14, 10))  # gövde
    ang = -1.25 * ease(leg_up)
    c.save(); c.translate(200, -70); c.rotate(ang)
    shade(c, lambda: cap(c, (0, 0), (300, 10), 46), gown, off=(10, 8))
    shade(c, lambda: ell(c, 330, 10, 40, 34), SK, off=(6, 4)); c.restore()
    c.save(); c.translate(-300, -150)
    shade(c, lambda: ell(c, 0, 0, 105, 95), SK, off=(18, 12))
    shade(c, lambda: blob(c, [(-100, 10), (-90, -70), (0, -105), (90, -60), (60, -40), (0, -60), (-60, -30)]), hair, off=(8, 6))
    ey = -10
    if frozen:
        for ex in (-30, 30):
            flat(c, lambda ex=ex: ell(c, ex + 20, ey, 22, 24), '#ffffff'); flat(c, lambda ex=ex: ell(c, ex + 20, ey, 5, 5), '#20141a')
    else:
        for ex in (-30, 30):
            flat(c, lambda ex=ex: ell(c, ex + 20, ey, 18, 20), '#ffffff'); flat(c, lambda ex=ex: ell(c, ex + 26, ey + 2, 9, 11), '#20141a')
    if m > 0.08:
        flat(c, lambda: ell(c, 30, 45, 22, 8 + 20 * m), '#4a1420')
    else:
        c.new_path(); c.move_to(10, 48); c.line_to(52, 46); c.set_line_width(7); src(c, '#4a1a20'); c.stroke()
    c.restore(); c.restore()


def ilac_dolabi(c, x, y, s, t, glow=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    shade(c, lambda: rr(c, -170, -420, 340, 420, 14), '#eef3f4', off=(10, 8), rim_col='#ffffff')
    for r in range(3):
        c.rectangle(-150, -300 + r * 130, 300, 10); src(c, '#c9d3d6'); c.fill()
        for k in range(4):
            col = ['#e63946', '#4895ef', '#f4a261', '#9b5de5'][(k + r) % 4]
            if r == 1 and k == 2:
                col = '#3bd16f'
                if glow:
                    _lamp_glow(c, -105 + k * 70, -350 + r * 130, 120, '#7dff9a', 0.6 * glow)
            shade(c, lambda r=r, k=k, col=col: rr(c, -130 + k * 70, -390 + r * 130, 46, 86, 10), col, off=(6, 4))
    c.restore()


def fil(c, x, y, s, t, fall=0.0):
    c.save(); c.translate(x, y); c.rotate(1.4 * ease(fall)); c.scale(s, s)
    G = '#9aa7b8'
    for lx in (-120, -50, 60, 130):
        shade(c, lambda lx=lx: rr(c, lx - 30, -150, 60, 150, 24), G, off=(8, 4))
    shade(c, lambda: ell(c, 0, -230, 210, 140), G, off=(20, 12), rim_col='#dfe6ef')
    shade(c, lambda: ell(c, 220, -300, 100, 90), G, off=(14, 8))
    shade(c, lambda: ell(c, 175, -310, 70, 90), '#b9c3d1', off=(8, 6))
    shade(c, lambda: cap(c, (280, -270), (300, -130), 26), G, off=(6, 4))
    flat(c, lambda: ell(c, 250, -320, 10, 12), '#20141a')
    if fall > 0.5:
        for k in range(3):
            c.save(); c.translate(250 + k * 30, -380 - k * 20); c.rotate(t * 3 + k)
            rr(c, -6, -6, 12, 12, 3); src(c, '#ffd166'); c.fill(); c.restore()
    c.restore()


BG['ameliyat'] = bg_ameliyat


yazi = _txt
isik = _lamp_glow
pencere = _window
