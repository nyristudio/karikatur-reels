"""Afiş kapak motoru (kullanıcı isteği 2026-12-23: "hepsine kendiyle alakalı güzel bir kapak").
Kapak videodan kare değildir; her bölüm için ayrı çizilir. Tanımlar: araclar/kapaklar.py
Profil ızgarası ortadaki 3:4 alanı gösterir (y 240–1680); başlık ve yüzler oraya sığar."""
import math, os, random, sys, types, re
import cairo, cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yeni_kit as Y
from yeni_kit import *
from yeni_kit import _parcala
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = 'Luckiest Guy'
RENK = {  # açık, koyu, başlık vurgusu
    'sari': ('#ffd84a', '#f08a1c', '#ffffff'), 'kirmizi': ('#ff7a55', '#b81f2e', '#ffe04a'), 'mavi': ('#5cc0ff', '#1f4fb8', '#ffe04a'), 'mor': ('#b984ff', '#4a2196', '#ffe04a'),
    'yesil': ('#8be06a', '#1c7f4c', '#ffe04a'), 'pembe': ('#ff9ac8', '#c42a7c', '#ffe04a'), 'turkuaz': ('#63ead6', '#0e7c8c', '#ffe04a'), 'turuncu': ('#ffb04a', '#d9471c', '#ffffff'), 'gece': ('#4a62b8', '#141a45', '#ffe04a')}


def _yuz(w=W, h=H): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); return s, cairo.Context(s)


def _arr(s): s.flush(); return np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data())


def _etiket(c, s, kal=15, golge=(16, 22)):
    """Çizimi beyaz çıkartma kenarı ve gölgeyle bas."""
    a = _arr(s)[..., 3]; g = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * kal + 1,) * 2)); g = cv2.GaussianBlur(g, (0, 0), 1.2)
    def maske(m, col, dx=0, dy=0, al=1.0):
        m8 = np.zeros((H, cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_A8, W)), np.uint8); m8[:, :W] = m; ms = cairo.ImageSurface.create_for_data(m8, cairo.FORMAT_A8, W, H); src(c, col, al); c.mask_surface(ms, dx, dy)
    maske(cv2.GaussianBlur(g, (0, 0), 7), '#1a0a14', *golge, .42); maske(g, '#ffffff'); c.set_source_surface(s, 0, 0); c.paint()


def _zemin(c, renk, seed, bg=None):
    A, K, _ = RENK[renk]; R = random.Random(seed); cx, cy = 540, 1060
    g = cairo.RadialGradient(cx, cy, 80, cx, cy, 1250); r = lambda h: tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)); g.add_color_stop_rgb(0, *r(A)); g.add_color_stop_rgb(1, *r(K)); c.set_source(g); c.paint()
    if bg:       # hikâyenin mekânı: bulanık ve kapağın rengine boyanmış
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); (BG[bg] if isinstance(bg, str) else bg)(cairo.Context(s)); a = _arr(s); a[:] = cv2.GaussianBlur(a, (0, 0), 5); c.set_source_surface(s, 0, 0); c.paint_with_alpha(.5)
        g = cairo.RadialGradient(cx, cy, 80, cx, cy, 1250); g.add_color_stop_rgba(0, *r(A), .35); g.add_color_stop_rgba(1, *r(K), .92); c.set_source(g); c.paint()
    n = 14; f0 = R.random()
    for i in range(n):
        a = (i + f0) * 2 * math.pi / n; b = a + math.pi / n; c.move_to(cx, cy); c.line_to(cx + 1800 * math.cos(a), cy + 1800 * math.sin(a)); c.line_to(cx + 1800 * math.cos(b), cy + 1800 * math.sin(b)); c.close_path()
    c.set_source_rgba(1, 1, 1, .13); c.fill()
    for j in range(0, 26):      # noktalı baskı dokusu, alttan yukarı küçülür
        y = 1930 - j * 34; k = 13 * (1 - j / 26)
        for i in range(-1, 33): c.new_sub_path(); c.arc(i * 36 + (j % 2) * 18, y, k, 0, 7)
    c.set_source_rgba(*r(K), .42); c.fill()
    g = cairo.LinearGradient(0, 0, 0, 760); g.add_color_stop_rgba(0, *r(K), .75); g.add_color_stop_rgba(1, *r(K), 0); c.set_source(g); c.paint()


def _tw(c, s, z): c.select_font_face(F, 0, 0); c.set_font_size(z); return c.text_extents(s).x_advance


def _baslik(c, satir, renk, y0, y1, egim=-.045):
    """Büyük çizgi roman başlığı. *yıldızlı* satır kırmızı levha üstünde durur."""
    c.save(); c.translate(540, (y0 + y1) / 2); c.rotate(egim); L = [(TRU(s.strip('*')), s.startswith('*')) for s in satir]
    z = [min(250, (890 if v else 960) / _tw(c, s, 100) * 100) for s, v in L]; ekU = [.13 if set(s) & set('İÖÜĞ') else 0 for s, _ in L]; ekA = [.2 if set(s) & set('ŞÇ') else .07 * (not v) for s, v in L]; ara = 30; top = sum(q * (.76 + u + a) for q, u, a in zip(z, ekU, ekA)) + ara * (len(L) - 1) + 40 * sum(v for _, v in L); k = min(1, (y1 - y0) / top); z = [q * k for q in z]
    y = -sum(q * (.76 + u + a) for q, u, a in zip(z, ekU, ekA)) / 2 - (ara * (len(L) - 1) + 40 * sum(v for _, v in L)) * k / 2
    for (s, v), q, u, a_ in zip(L, z, ekU, ekA):
        w = _tw(c, s, q); h = q * .76; y += q * u
        if v:
            y += 20 * k; c.save(); c.translate(0, y + h / 2); c.rotate(.02)
            for dx, dy, col in ((12, 16, '#1a0a14'), (0, 0, '#ffffff')): poly(c, [(-w / 2 - 46 + dx, -h / 2 - 34 - q * u + dy), (w / 2 + 52 + dx, -h / 2 - 42 - q * u + dy), (w / 2 + 40 + dx, h / 2 + 36 + q * a_ + dy), (-w / 2 - 38 + dx, h / 2 + 42 + q * a_ + dy)]); src(c, col); c.fill()
            poly(c, [(-w / 2 - 34, -h / 2 - 22 - q * u), (w / 2 + 38, -h / 2 - 30 - q * u), (w / 2 + 28, h / 2 + 24 + q * a_), (-w / 2 - 27, h / 2 + 30 + q * a_)]); src(c, '#e3202c' if renk != 'kirmizi' else '#2a1140'); c.fill(); c.restore()
        c.select_font_face(F, 0, 0); c.set_font_size(q); c.set_line_join(cairo.LINE_JOIN_ROUND); b = y + h
        for dx, dy, col, lw in ((9, 14, '#1a0a14', q * .2), (0, 0, '#1a0a14', q * .2)) if not v else ((5, 7, '#1a0a14', q * .06),):
            c.new_path(); c.move_to(-w / 2 + dx, b + dy); c.text_path(s); src(c, col); c.set_line_width(lw); c.stroke()
        c.new_path(); c.move_to(-w / 2, b); c.text_path(s); src(c, '#ffffff' if v or RENK[renk][2] == '#ffffff' else RENK[renk][2]); c.fill(); y += h + q * a_ + ara * k + (20 * k if v else 0)
    c.restore()


def _kicker(c, s, y):
    z = min(62, 880 / _tw(c, TRU(s), 100) * 100); w = _tw(c, TRU(s), z) + 76; c.save(); c.translate(540, y); c.rotate(-.045)
    rr(c, -w / 2 + 8, -48 + 10, w, 96, 48); src(c, '#1a0a14', .5); c.fill(); rr(c, -w / 2, -48, w, 96, 48); src(c, '#fffaf0'); c.fill_preserve(); src(c, '#1a0a14'); c.set_line_width(8); c.stroke()
    c.select_font_face(F, 0, 0); c.set_font_size(z); c.move_to(-w / 2 + 38, z * .36); src(c, '#1a0a14'); c.show_text(TRU(s)); c.restore()


def afis(yol, KIS, kim, prop, ust, baslik, renk='sari', bg=None, on=None, arka=None, t=1.3, seed=0):
    Y.STIL['ink'] = 6.0; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); _zemin(c, renk, seed, bg)
    def esya(L):
        for (ad, xy, *_r) in _parcala(L or ''):
            q, k = _yuz(); k.translate(xy[0], xy[1]); k.scale(xy[2], xy[2])
            if len(xy) > 3: k.rotate(xy[3])
            P[ad](k, t); _etiket(c, q, 13)
    if arka: esya(arka)
    K = _parcala(kim); ol = {1: 1.95, 2: 1.45, 3: 1.12}.get(len(K), .9)
    q, k = _yuz()
    for i, (ad, xy, poz, ifa, bay) in enumerate(K):
        z = xy[2] if len(xy) > 2 else ol; y = xy[1] if len(xy) > 1 else 785 + 950 * z; kk = dict(KIS[ad]); kk['ifade'] = ifa or kk.get('ifade', 'normal')
        kisi(k, xy[0], y, z, t, .55 if ifa in ('soku', 'kizgin', 'gulme', 'agla') else 0.0, poz=poz, bak=(-1 if '<' in bay else 1 if '>' in bay else 0) * .85, terle='d' in bay, sabit=True, faz=.4 + i * 1.7, golge=False, yat=(1 if '>' in bay else -1) if 'l' in bay else 0, **kk)
    _etiket(c, q); esya(prop)
    if on: on(c, t)
    g = cairo.LinearGradient(0, 1500, 0, 1920); g.add_color_stop_rgba(0, .06, .02, .06, 0); g.add_color_stop_rgba(1, .06, .02, .06, .72); c.set_source(g); c.paint()
    _kicker(c, ust, 318); _baslik(c, baslik, renk, 392, 760 if len(baslik) > 1 else 640)
    c.select_font_face('Inter Display', 0, 1); c.set_font_size(38); a = '@cizgikesitai'; w = c.text_extents(a).x_advance; c.move_to(540 - w / 2, 1770); c.text_path(a); src(c, '#1a0a14'); c.set_line_width(9); c.stroke(); c.move_to(540 - w / 2, 1770); src(c, '#ffffff'); c.show_text(a)
    p = yol + '.png'; s.write_to_png(p); im = cv2.imread(p); cv2.imwrite(yol, im, [cv2.IMWRITE_JPEG_QUALITY, 90]); os.remove(p)


def kadro(bolum):
    """Yeni kitle çizilmiş bölümün karakterlerini ve eşyalarını al (render etmeden)."""
    f = f'{KOK}/videolar/{bolum}/animasyon.py'; m = {}
    if not os.path.exists(f) or 'yeni_kit' not in open(f).read(): return {}
    s = re.sub(r'(?ms)^kur\(.*', '', open(f).read()); g = {'__file__': f, '__name__': 'kadro'}; exec(compile(s, f, 'exec'), g); return g
