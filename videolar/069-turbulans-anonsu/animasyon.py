import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

# Kaynak: TikTok @tuzbiberstandup 7413350923902176530 — "Türbülans 🎤 Buse Sinem İren"
# src_cut.mp4 / tr_cut.json: kes.py ile kahkaha araları kısaltılmış ses (52,25 sn)
D = "/tmp/claude-0/w/ep"
FIX = {"komediyeni": "komedyeni", "komediyen": "komedyen", "Alıvırır": "Alıverir", "Sumuk": "Sümük", "oduracak": "oturacak", "çit": "çıt", "Kebri": "Kabre",
       "Orijinali": "Orijinali"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 52.25, FIX)
HOOK = ("Hostes türbülans anonsunu…", "LAZ ŞİVESİYLE YAPSAYDI?!")
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
SEGE = [s["w"][-1][1] for s in segs]
T = ep.wt
M = ep.M

NAVY = "#24345c"
SCARF = "#c8553d"
HAIR = "#3b2419"
YEL = "#ffd23f"


# ------------------------------------------------------------------ karakterler
def hostes(ctx, x, y, s, t, m=None, look=(0, 0), legs_on=True, arm_up=0.0, mic_up=0.0, shake=0.0, laz=0.0, **hk):
    """Hostes Buse: lacivert üniforma + kırmızı fular, topuz saç, kep. laz>0: kep yan, kaşlar çatık."""
    m = M(t) if m is None else m
    dx = shake * 10 * math.sin(t * 37)
    x = x + dx
    if legs_on:
        legs(ctx, x, y + 300 * s, s, NAVY, shoes="#1c1c22", stance=0.7)
        ctx.save(); ctx.translate(x, y + 300 * s); ctx.scale(s, s)
        ctx.move_to(-130, -20); ctx.line_to(130, -20); ctx.line_to(145, 140); ctx.line_to(-145, 140); ctx.close_path(); fs(ctx, NAVY, 6)
        ctx.restore()
    body(ctx, x, y + 70 * s, s, NAVY)
    # yaka + fular
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.move_to(-60, 0); ctx.line_to(0, 90); ctx.line_to(60, 0); ctx.close_path(); fs(ctx, "#f4f1ea", 5)
    ctx.move_to(-70, 5); ctx.curve_to(-30, 50, 30, 50, 70, 5); ctx.line_to(40, 60); ctx.line_to(0, 40); ctx.line_to(-40, 60)
    ctx.close_path(); fs(ctx, SCARF, 5)
    ctx.move_to(10, 40); ctx.line_to(60, 130); ctx.line_to(20, 120); ctx.close_path(); fs(ctx, SCARF, 5)
    for k in range(3):
        ell(ctx, 0, 140 + k * 45, 7, 7); fs(ctx, "#e3c34a", 3)
    rrect(ctx, 50, 95, 60, 20, 4); fs(ctx, "#e3c34a", 3)   # isim kartı
    ctx.restore()
    if mic_up > 0:   # telsiz/anons ahizesi ağza
        hx, hy = x + (120 - 50 * mic_up) * s, y + (110 - 80 * mic_up) * s
        arm(ctx, x + 110 * s, y + 110 * s, hx + 10 * s, hy + 30 * s, s, sleeve=NAVY, skin=PAL["skin"], lw=40)
        ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s); ctx.rotate(-0.5)
        rrect(ctx, -18, -70, 36, 120, 14); fs(ctx, "#2b2b2b", 5)
        ell(ctx, 0, -70, 24, 18); fs(ctx, "#555555", 4)
        ctx.restore()
        ctx.set_source_rgb(*rgb("#2b2b2b")); ctx.set_line_width(5 * s)
        ctx.move_to(hx, hy + 50 * s); ctx.curve_to(hx + 60 * s, hy + 200 * s, hx + 160 * s, hy + 120 * s, hx + 200 * s, hy + 240 * s); ctx.stroke()
    if arm_up > 0:
        arm(ctx, x - 110 * s, y + 110 * s, x - (190 + 60 * arm_up) * s, y + (80 - 300 * arm_up) * s, s, sleeve=NAVY, skin=PAL["skin"], lw=40)
    # saç arkası + topuz
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ell(ctx, 0, -10, 102, 108); ctx.set_source_rgb(*rgb(HAIR)); ctx.fill()
    ell(ctx, 0, -125, 50, 40); fs(ctx, HAIR, 5)
    ctx.restore()
    ang = 0.6 * laz
    head(ctx, x, y - 30 * s, s, PAL["skin"], m, look, blush=True, angry=hk.pop("angry", ang), **hk)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.move_to(-95, -10); ctx.curve_to(-100, -135, 100, -135, 95, -10)
    ctx.curve_to(40, -80, -40, -88, -95, -10); ctx.set_source_rgb(*rgb(HAIR)); ctx.fill()
    # kep
    ctx.save(); ctx.translate(-20 + 30 * laz, -95); ctx.rotate(-0.25 + 0.55 * laz)
    rrect(ctx, -55, -30, 110, 48, 14); fs(ctx, NAVY, 5)
    ctx.rectangle(-55, 4, 110, 10); ctx.set_source_rgb(*rgb("#e3c34a")); ctx.fill()
    ell(ctx, 0, -8, 10, 10); fs(ctx, "#e3c34a", 3)
    ctx.restore()
    for sg in (-1, 1):
        ell(ctx, sg * 94, 42, 8, 8); fs(ctx, "#e3c34a", 3)
    ctx.restore()


def yolcu(ctx, x, y, s, t, m=0.0, shirt="#4f8a8b", skin=None, hair="short", scared=0.0, bounce=0.0, ph=0.0,
          moustache=False, female=False, belt=False):
    """Koltukta oturan yolcu (göğüsten yukarısı). bounce: türbülansta zıplama."""
    by = -abs(math.sin(t * 11 + ph)) * 60 * bounce
    yy = y + by
    if female:
        ell(ctx, x, yy - 40 * s, 110 * s, 140 * s); ctx.set_source_rgb(*rgb("#6a3b2a")); ctx.fill()
    body(ctx, x, yy + 70 * s, s, shirt)
    if belt:
        ctx.save(); ctx.translate(x, yy + 70 * s); ctx.scale(s, s)
        ctx.rectangle(-135, 200, 270, 26); fs(ctx, "#6b6b6b", 4); rrect(ctx, -25, 196, 50, 34, 6); fs(ctx, "#c9c9c9", 4)
        ctx.restore()
    head(ctx, x, yy - 30 * s, s, skin or PAL["skin"], m, (0, -0.2 * scared), hair=None if female else hair,
         wide=1.0 + 0.6 * scared, smile=0.4 - 1.0 * scared, moustache=moustache, blush=female)
    if female:
        ctx.save(); ctx.translate(x, yy - 30 * s); ctx.scale(s, s)
        ctx.move_to(-95, -10); ctx.curve_to(-100, -135, 100, -135, 95, -10); ctx.curve_to(40, -80, -40, -88, -95, -10)
        ctx.set_source_rgb(*rgb("#6a3b2a")); ctx.fill(); ctx.restore()
    if scared > 0.5:
        for k in range(2):
            p = (t * 1.5 + k / 2 + ph) % 1
            ctx.set_source_rgba(0.5, 0.8, 1, 1 - p)
            ell(ctx, x + 95 * s, yy - 90 * s + p * 110 * s, 9 * s, 15 * s); ctx.fill()


def seat(ctx, x, y, s, col="#3d5a8a"):
    """Koltuk sırtı (arkadan/önden); y = oturma hizası."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -150, -330, 300, 420, 50); fs(ctx, col, 6)
    rrect(ctx, -110, -350, 220, 70, 24); fs(ctx, "#e8e2d4", 5)
    ctx.restore()


def seat_front(ctx, x, y, s, col="#3d5a8a"):
    """Yolcunun önündeki alt koltuk/kolçak kısmı (yolcunun gövdesini örter)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -170, 210, 340, 160, 30); fs(ctx, col, 6)
    for sg in (-1, 1):
        rrect(ctx, sg * 170 - 22, 160, 44, 180, 18); fs(ctx, "#2b3c5e", 5)
    ctx.restore()


# ------------------------------------------------------------------ arka planlar
def cabin_bg(ctx, t, shake=0.0, light="#f6ecd6"):
    """Uçak kabini: kavisli tavan, bagaj dolapları, pencereler, koridor."""
    sx = shake * 14 * math.sin(t * 31); sy = shake * 10 * math.sin(t * 23 + 1)
    ctx.save(); ctx.translate(sx, sy)
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *rgb("#e7dcc4")); g.add_color_stop_rgb(1, *rgb("#cdbd9c"))
    ctx.set_source(g); ctx.rectangle(-40, -40, W + 80, H + 80); ctx.fill()
    # tavan + bagaj dolapları (perspektif)
    ctx.move_to(-40, 0); ctx.line_to(W + 40, 0); ctx.line_to(760, 520); ctx.line_to(320, 520); ctx.close_path()
    fs(ctx, "#f4efe2", 5)
    for side in (-1, 1):
        for k in range(4):
            u0, u1 = k / 4.0, (k + 0.92) / 4.0
            def P(u, top):
                xo = 0 if side < 0 else W
                xi = 320 if side < 0 else 760
                yt = 0 + 520 * u if top else 360 + 330 * u
                return xo + (xi - xo) * u, (yt if top else 360 + (690 - 360) * u)
            ax = (0 if side < 0 else W) + ((320 if side < 0 else 760) - (0 if side < 0 else W)) * u0
            bx = (0 if side < 0 else W) + ((320 if side < 0 else 760) - (0 if side < 0 else W)) * u1
            ctx.move_to(ax, 40 + 470 * u0); ctx.line_to(bx, 40 + 470 * u1); ctx.line_to(bx, 300 + 300 * u1)
            ctx.line_to(ax, 300 + 300 * u0); ctx.close_path(); fs(ctx, "#ece5d3", 4)
        # pencereler
        for k in range(3):
            u = (k + 0.5) / 3.6
            xo = 0 if side < 0 else W
            xi = 320 if side < 0 else 760
            wx = xo + (xi - xo) * u
            sz = 1 - 0.6 * u
            ell(ctx, wx, 760 + 80 * u, 46 * sz, 70 * sz); fs(ctx, "#9fc7d6", 4)
    # koridor
    ctx.move_to(320, 1920); ctx.line_to(470, 700); ctx.line_to(610, 700); ctx.line_to(760, 1920); ctx.close_path()
    fs(ctx, "#8a3b34", 0)
    for k in range(8):
        yy = 760 + k * 150
        ctx.set_source_rgba(0, 0, 0, 0.12); ctx.rectangle(330, yy, 420, 6); ctx.fill()
    # kemer ışığı panelleri
    ctx.restore()
    hatch(ctx, 0, 0, W, H, 0.05)


def belt_sign(ctx, x, y, s, on, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -110, -46, 220, 92, 18); fs(ctx, "#2b2b2b", 5)
    blink = on and (int(t * 4) % 2 == 0 or True)
    col = "#ffcf3f" if blink else "#555555"
    # kemer ikonu
    ctx.set_source_rgb(*rgb(col)); ctx.set_line_width(10)
    ctx.arc(-40, 0, 26, 0, 2 * math.pi); ctx.stroke()
    ctx.rectangle(0, -12, 80, 24); ctx.fill()
    ctx.rectangle(-75, -12, 20, 24); ctx.fill()
    ctx.restore()
    if on:
        ctx.set_source_rgba(1, 0.85, 0.3, 0.25); ell(ctx, x, y, 170 * s, 110 * s); ctx.fill()


def sky_storm(ctx, t, flash=0.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *rgb("#3a3f5c")); g.add_color_stop_rgb(1, *rgb("#6b6f8a"))
    ctx.set_source(g); ctx.paint()
    for k in range(9):
        cx = (k * 233 - t * 260) % (W + 600) - 300
        cy = 300 + (k * 197) % 1300
        for j in range(4):
            ell(ctx, cx + j * 90, cy + (j % 2) * 30, 130, 80); ctx.set_source_rgba(0.82, 0.82, 0.88, 0.85); ctx.fill()
    if flash > 0:
        ctx.set_source_rgba(1, 1, 0.85, 0.5 * flash); ctx.paint()
        ctx.set_source_rgb(*rgb("#fff3a0")); ctx.set_line_width(14)
        ctx.move_to(820, 200); ctx.line_to(740, 420); ctx.line_to(820, 430); ctx.line_to(700, 700); ctx.stroke()
    hatch(ctx, 0, 0, W, H, 0.05)


def big_plane(ctx, x, y, s, t, shake=0.0):
    """Yandan büyük uçak (sahne.plane'den ayrıntılı)."""
    dy = shake * 30 * math.sin(t * 13); rot = shake * 0.09 * math.sin(t * 9)
    ctx.save(); ctx.translate(x, y + dy); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-520, -40); ctx.line_to(-620, -260); ctx.line_to(-520, -260); ctx.line_to(-420, -60); ctx.close_path(); fs(ctx, SCARF, 6)
    rrect(ctx, -560, -90, 1120, 180, 90); fs(ctx, "#f4f1ea", 7)
    ctx.rectangle(-540, 10, 1080, 22); ctx.set_source_rgb(*rgb(NAVY)); ctx.fill()
    ctx.move_to(-60, 30); ctx.line_to(-250, 330); ctx.line_to(-140, 330); ctx.line_to(140, 40); ctx.close_path(); fs(ctx, "#cfd4dc", 6)
    for k in range(12):
        ell(ctx, -380 + k * 62, -25, 16, 20); fs(ctx, "#9fc7d6", 3)
    ctx.move_to(470, -70); ctx.curve_to(540, -60, 560, -10, 560, 0); ctx.line_to(470, 0); ctx.close_path(); fs(ctx, "#2b3c5e", 4)
    ctx.restore()


def cart(ctx, x, y, s, crossed=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -140, -300, 280, 300, 16); fs(ctx, "#cfd4dc", 6)
    for k in range(3):
        rrect(ctx, -120, -280 + k * 90, 240, 70, 8); fs(ctx, "#e8e2d4", 4)
    # üstte tepsi: yemek
    ell(ctx, -50, -320, 60, 22); fs(ctx, "#ffffff", 4); ell(ctx, -50, -330, 34, 14); fs(ctx, "#c27b52", 3)
    rrect(ctx, 30, -360, 50, 60, 8); fs(ctx, "#f2c230", 4)
    for sg in (-1, 1):
        ell(ctx, sg * 100, 15, 20, 20); fs(ctx, "#2b2b2b", 4)
    ctx.restore()
    if crossed > 0:
        ctx.set_source_rgba(*rgb(PAL["red"]), 1); ctx.set_line_width(26)
        L = crossed
        ctx.move_to(x - 220 * s, y - 420 * s); ctx.line_to(x - 220 * s + 440 * s * L, y - 420 * s + 460 * s * L); ctx.stroke()
        ctx.move_to(x + 220 * s, y - 420 * s); ctx.line_to(x + 220 * s - 440 * s * L, y - 420 * s + 460 * s * L); ctx.stroke()


def stamp(ctx, t, t0, s, x, y, size, col="#c8553d", rot=-0.12):
    if t < t0:
        return
    k = min(1, (t - t0) / 0.18)
    sc = 1.8 - 0.8 * k
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance
    rrect(ctx, -w / 2 - 30, -size * 0.95, w + 60, size * 1.35, 14)
    ctx.set_source_rgba(*rgb(col), 0.95 * k); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    text(ctx, s, 0, 0, size, col, None)
    ctx.restore()


def hamsi(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-120, 0); ctx.curve_to(-60, -40, 60, -40, 110, 0); ctx.curve_to(60, 40, -60, 40, -120, 0); ctx.close_path()
    fs(ctx, "#8fa7b8", 5)
    ctx.move_to(-60, -6); ctx.line_to(90, -6); ctx.set_source_rgba(0.25, 0.32, 0.45, 0.9); ctx.set_line_width(8); ctx.stroke()
    ctx.move_to(110, 0); ctx.line_to(160, -34); ctx.line_to(150, 0); ctx.line_to(160, 34); ctx.close_path(); fs(ctx, "#8fa7b8", 5)
    ell(ctx, -88, -6, 8, 8); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
    ctx.restore()


def mini_comic(ctx, x, y, s, t):
    """Hostesin içindeki minik komedyen: mikrofonlu, sırıtan."""
    hop = abs(math.sin(t * 7)) * 18
    body(ctx, x, y + 70 * s - hop, s, "#c8553d", stripes="#e3c34a")
    head(ctx, x, y - 30 * s - hop, s, PAL["skin"], 0.5 + 0.5 * abs(math.sin(t * 9)), (0.3, 0), hair="short", smile=1.0, wide=1.2)
    ctx.save(); ctx.translate(x + 110 * s, y + 20 * s - hop); ctx.scale(s, s); ctx.rotate(0.5)
    rrect(ctx, -12, 0, 24, 110, 8); fs(ctx, "#2a2a2a", 4); ell(ctx, 0, -10, 24, 28); fs(ctx, "#8a8a8a", 4)
    ctx.restore()


def altimeter(ctx, x, y, r, val):
    ctx.arc(x, y, r, 0, 2 * math.pi); fs(ctx, "#1f232b", 8)
    ctx.arc(x, y, r * 0.86, 0, 2 * math.pi); fs(ctx, "#2b313c", 4)
    for k in range(10):
        a = -math.pi / 2 + k * 2 * math.pi / 10
        text(ctx, str(k), x + math.cos(a) * r * 0.68, y + math.sin(a) * r * 0.68 + 14, 38, "#ffffff", None)
    a = -math.pi / 2 + val * 2 * math.pi
    ctx.set_source_rgb(*rgb("#ffd23f")); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x, y); ctx.line_to(x + math.cos(a) * r * 0.75, y + math.sin(a) * r * 0.75); ctx.stroke()
    ell(ctx, x, y, 18, 18); fs(ctx, "#ffd23f", 4)


def passengers_row(ctx, t, y, s, scared=0.0, bounce=0.0, belt=False, shake=0.0):
    cfg = [(150, "#4f8a8b", "#e8b48c", False, True), (390, "#8a6a8a", "#f0c6a4", True, False),
           (690, "#c27b52", "#d9976b", False, False), (930, "#d9a441", "#e8b48c", True, False)]
    for i, (x, sh, sk, fem, mo) in enumerate(cfg):
        xx = x + shake * 8 * math.sin(t * 29 + i)
        seat(ctx, xx, y, s)
        yolcu(ctx, xx, y - 120 * s, s * 0.85, t, shirt=sh, skin=sk, female=fem, moustache=mo,
              scared=scared, bounce=bounce, ph=i * 0.7, belt=belt)
        seat_front(ctx, xx, y, s)


# ------------------------------------------------------------------ sahneler
def s_kabin(ctx, t, ep):          # 0 Hosteslik benim için zor, çünkü hiçbir üniformayla gizleyemiyorsun içindeki komedyeni
    cabin_bg(ctx, t)
    zm = 1.0 + 0.08 * min(1, t / 3.0)
    ctx.save(); ctx.translate(540, 1000); ctx.scale(zm, zm); ctx.translate(-540, -1000)
    ent = ease(min(1, t / 0.7))
    hostes(ctx, 540 + (1 - ent) * 500, 720, 1.2, t, look=(0, 0.1), smile=0.8)
    ctx.restore()
    vignette(ctx)
    tu = T("üniformayla")
    if t > tu:
        card(ctx, t, tu, 540, 470, 760, 190)
        if t > tu + 0.15:
            text(ctx, "ÜNİFORMA", 540, 455, 66, NAVY, None)
            text(ctx, "HER ŞEYİ GİZLEMEZ!", 540, 520, 44, PAL["red"], None)


def s_icindeki(ctx, t, ep):       # 1 O komedyen hep içeride, artı Laz bir de
    bg_burst(ctx, "#f3dcb4", "#d9a441")
    hatch(ctx, 0, 0, W, H, 0.05)
    hostes(ctx, 540, 820, 1.0, t, smile=0.7)
    # röntgen penceresi: göğüste minik komedyen
    ctx.save(); ctx.arc(540, 1080, 150, 0, 2 * math.pi); ctx.clip()
    ctx.set_source_rgb(*rgb("#1d3b46")); ctx.paint()
    mini_comic(ctx, 540, 1060, 0.42, t)
    ctx.restore()
    ctx.arc(540, 1080, 150, 0, 2 * math.pi); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(10); ctx.stroke()
    vignette(ctx)
    pop_text(ctx, t, SEG[1], "İÇERİDE BİR KOMEDYEN VAR!", 540, 330, 58, "#ffffff")
    tl = T("Laz", SEG[1])
    if t > tl:
        for k in range(5):
            u = min(1, (t - tl - k * 0.08) / 0.4)
            if u > 0:
                hamsi(ctx, 540 + math.cos(k * 1.3) * 380 * u, 1100 + math.sin(k * 1.3) * 300 * u - 200, 0.8, k * 0.9)
        stamp(ctx, t, tl, "ARTI LAZ!", 540, 560, 96)


def s_firtina(ctx, t, ep):        # 2-3 Türbülans oluyor, çok ciddi bir ortam, gergin bir ortam. Anons yapmamız gerekiyor
    fl = max(0, 1 - abs(t - SEG[2] - 0.3) / 0.25)
    sky_storm(ctx, t, flash=fl)
    big_plane(ctx, 540, 1000, 0.85, t, shake=1.0)
    vignette(ctx)
    pop_text(ctx, t, SEG[2], "TÜRBÜLANS!", 540, 360, 120, "#ffd23f", rot=-0.06)
    tc = T("ciddi", SEG[2])
    if SEG[3] - 0.1 > t > tc:
        stamp(ctx, t, tc, "ÇOK CİDDİ ORTAM", 540, 640, 60, col="#ffffff", rot=0.05)
    if t > SEG[3] - 0.1:
        card(ctx, t, SEG[3] - 0.1, 540, 1330, 720, 150)
        if t > SEG[3]:
            text(ctx, "ANONS ŞART!", 540, 1352, 60, PAL["red"], None)


def s_orijinal(ctx, t, ep):       # 4-5 Orijinali türbülans anonsunun şudur… kemerlerinizi bağlı tutunuz
    cabin_bg(ctx, t, shake=0.25)
    tk = T("kemerlerinizi", SEG[4])
    belt_sign(ctx, 540, 600, 1.0, t > tk, t)
    passengers_row(ctx, t, 1250, 0.75, scared=0.2, belt=t > tk + 0.3)
    hostes(ctx, 540, 820, 0.62, t, legs_on=False, mic_up=1.0, smile=0.7, sleepy=0.3)
    vignette(ctx)
    card(ctx, t, SEG[4], 540, 330, 900, 230, fill="#f4f1ea")
    if t > SEG[4] + 0.15:
        text(ctx, "ORİJİNAL ANONS", 540, 280, 40, "#6b5a49", None)
        tl = T("lütfen", SEG[4])
        line = "\"Sayın yolcularımız…\"" if t < tl else ("\"Yerlerinize geçiniz…\"" if t < tk else "\"Kemerlerinizi bağlayınız.\"")
        text(ctx, line, 540, 360, 52, NAVY, None)
        ctx.set_source_rgba(*rgb(NAVY), 0.6); ctx.set_line_width(3); ctx.move_to(200, 400); ctx.line_to(880, 400); ctx.stroke()
    if t > tk:
        stamp(ctx, t, tk, "KİBAR", 860, 720, 50, col=NAVY, rot=0.1)


def s_servis(ctx, t, ep):         # 6-7 Bu süre zarfında yemek servisi yapamayacağız… Anons bu. Ben onu şöyle yapmak istedim
    tb = SEG[7]
    ti = T("Ben", tb)
    if t < ti:
        cabin_bg(ctx, t, shake=0.25)
        ty = T("yemek", SEG[6])
        cart(ctx, 540, 1350, 1.0, crossed=min(1, max(0, (t - ty - 0.6) / 0.3)))
        hostes(ctx, 850, 760, 0.6, t, legs_on=True, mic_up=1.0, smile=0.8, sleepy=0.3)
        vignette(ctx)
        pop_text(ctx, t, ty, "YEMEK SERVİSİ YOK", 540, 360, 66, "#ffffff")
        ta = T("anlayışınızı", SEG[6])
        if t > ta:
            text(ctx, "(anlayışınız için teşekkürler)", 540, 460, 38, "#2b2420", None)
        if t > tb:
            stamp(ctx, t, tb, "ANONS BU.", 300, 640, 58, col=NAVY, rot=-0.08)
    else:
        bg_burst(ctx, "#f3b37a", "#c8553d")
        hatch(ctx, 0, 0, W, H, 0.05)
        k = min(1, (t - ti) / 0.6)
        for j in range(6):
            a = j * 1.05 + t * 0.8
            hamsi(ctx, 540 + math.cos(a) * 400, 900 + math.sin(a) * 420, 0.6 * k, a)
        hostes(ctx, 540, 760, 1.0, t, legs_on=True, laz=k, smile=1.0, look=(0.4, 0))
        # şalter: LAZ MODU
        ctx.save(); ctx.translate(860, 1340)
        rrect(ctx, -150, -70, 300, 140, 30); fs(ctx, "#2b2b2b", 6)
        rrect(ctx, -130 + 140 * k, -50, 120, 100, 24); fs(ctx, "#9bd35a" if k > 0.5 else "#bbbbbb", 5)
        ctx.restore()
        vignette(ctx)
        pop_text(ctx, t, ti, "BEN ŞÖYLE YAPARDIM:", 540, 260, 70, "#ffd23f")
        if k > 0.6:
            stamp(ctx, t, ti + 0.4, "LAZ MODU: AÇIK", 540, 400, 64, col="#ffffff", rot=-0.05)


def s_salla(ctx, t, ep):          # 8-9 E gidiyor, gidiyor… SALLAYIN! Sallayın, karıştırın ortalığı!
    ts = T("SALLAYIN", SEG[8])
    shk = 0.4 if t < ts else 1.6
    cabin_bg(ctx, t, shake=shk)
    passengers_row(ctx, t, 1250, 0.75, scared=0.4 if t < ts else 1.0, bounce=0.2 if t < ts else 1.0, shake=shk)
    hostes(ctx, 540, 820, 0.62, t, legs_on=False, mic_up=1.0, laz=1.0, arm_up=1.0 if t > ts else 0.0,
           wide=1.3, shake=shk * 0.5)
    vignette(ctx)
    if t < ts:
        pop_text(ctx, t, SEG[8], "GİDİYOR, GİDİYOR…", 540, 360, 72, "#ffffff")
    else:
        pop_text(ctx, t, ts, "SALLAYIN!", 540, 360, 140, "#ffd23f", rot=-0.08 + 0.03 * math.sin(t * 20))
    if t > SEG[9] + 0.6:
        stamp(ctx, t, SEG[9] + 0.6, "KARIŞTIRIN ORTALIĞI!", 540, 560, 56, col="#ffffff", rot=0.06)


def s_otur(ctx, t, ep):           # 10 Geç, otur yerine. Alıverir seni tavana. Ne yaparım?
    cabin_bg(ctx, t, shake=0.8)
    tt = T("tavana", SEG[10])
    ta = T("Alıverir", SEG[10])
    # ayakta yolcu: koridorda
    if t < ta:
        px, py, rot = 560, 980, 0.0
    else:
        u = ease(min(1, (t - ta) / 0.9))
        px, py, rot = 560 + 80 * u, 980 - 720 * u, u * 2.8
    ctx.save(); ctx.translate(px, py); ctx.rotate(rot); ctx.translate(-px, -py)
    person(ctx, px, py, 0.6, t, 0.0, (-0.4, 0), shirt="#4f8a8b", wide=1.3 + 0.5 * (t > ta), smile=-0.6, moustache=True)
    ctx.restore()
    hostes(ctx, 250, 1000, 0.72, t, legs_on=True, laz=1.0, arm_up=0.0, look=(0.6, 0), angry=1.0)
    # parmak
    arm(ctx, 330, 1080, 470, 980 + 10 * math.sin(t * 12), 0.72, sleeve=NAVY, skin=PAL["skin"], lw=40)
    vignette(ctx)
    pop_text(ctx, t, SEG[10], "GEÇ OTUR YERİNE!", 540, 330, 80, "#ffffff")
    if t > tt:
        stamp(ctx, t, tt, "TAVANA!", 760, 520, 80)
    tn = T("Ne", tt)
    if t > tn:
        bubble(ctx, 270, 690, 340, 120, (250, 800))
        text(ctx, "NE YAPAYIM?", 270, 705, 40, INK, None)


def s_tavan(ctx, t, ep):          # 11 Kırılır bellerin. Sümük gibi yapışırsın yukarı
    # tavandan bakış: yolcu tavana yapışmış
    cabin_bg(ctx, t, shake=0.6)
    ctx.save(); ctx.translate(540, 300); ctx.scale(1.0, -1.0)   # ters, tavana yapışık
    tsq = min(1, max(0, (t - T("Sümük", SEG[11])) / 0.3))
    ctx.scale(1 + 0.25 * tsq, 1 - 0.3 * tsq)
    person(ctx, 0, -120, 0.62, t, 0.0, (0, 0), shirt="#4f8a8b", wide=1.6, smile=-1.0, moustache=True, closed=False)
    ctx.restore()
    # yeşil sümük damlası (abartı)
    if tsq > 0:
        for k in range(3):
            ph = ((t - SEG[11]) * 0.7 + k / 3) % 1
            ctx.set_source_rgba(0.55, 0.78, 0.3, 0.9 * (1 - ph)); ell(ctx, 380 + k * 160, 520 + ph * 280, 16, 26 + 20 * ph); ctx.fill()
    passengers_row(ctx, t, 1350, 0.72, scared=1.0, bounce=0.3, shake=0.6)
    vignette(ctx)
    tk = T("Kırılır", SEG[11])
    pop_text(ctx, t, tk, "KIRILIR BELLERİN!", 540, 860, 72, "#ffffff")
    if tsq > 0:
        stamp(ctx, t, T("Sümük", SEG[11]), "SÜMÜK GİBİ YAPIŞIRSIN!", 540, 1010, 50, col="#5d8a2a", rot=0.04)


def s_cit(ctx, t, ep):            # 12-13 Herkes bağlanacak, yerine oturacak. Sakın ha, çıt yok! Bundan yukarısı Allah!
    if t < SEG[13] - 0.05:
        cabin_bg(ctx, t, shake=0.3)
        belt_sign(ctx, 540, 600, 1.0, True, t)
        tc = T("çıt", SEG[12])
        passengers_row(ctx, t, 1250, 0.75, scared=1.0, belt=True)
        hostes(ctx, 540, 820, 0.62, t, legs_on=False, mic_up=1.0, laz=1.0, angry=1.0)
        vignette(ctx)
        pop_text(ctx, t, SEG[12], "HERKES BAĞLANACAK!", 540, 330, 72, "#ffffff")
        if t > tc:
            card(ctx, t, tc, 540, 470, 520, 130)
            text(ctx, "ÇIT YOK!", 540, 495, 64, PAL["red"], None)
    else:
        u = min(1, (t - SEG[13]) / 1.0)
        g = cairo.LinearGradient(0, 0, 0, H)
        g.add_color_stop_rgb(0, *rgb("#fff7d6")); g.add_color_stop_rgb(1, *rgb("#9fc7e6"))
        ctx.set_source(g); ctx.paint()
        ctx.set_source_rgba(1, 0.95, 0.6, 0.5)
        for k in range(14):
            a = k * math.pi / 7 + t * 0.2
            ctx.move_to(540, 200); ctx.arc(540, 200, 1600, a, a + 0.12); ctx.close_path(); ctx.fill()
        for k in range(6):
            ell(ctx, (k * 211) % W, 1150 + (k % 3) * 90, 200, 70); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
        big_plane(ctx, 540, 1100 - 500 * u, 0.55, t, shake=0.3)
        hatch(ctx, 0, 0, W, H, 0.05)
        vignette(ctx)
        pop_text(ctx, t, SEG[13], "BUNDAN YUKARISI", 540, 420, 80, "#ffffff")
        if t > T("Allah", SEG[13]):
            pop_text(ctx, t, T("Allah", SEG[13]), "ALLAH!", 540, 560, 130, "#ffd23f")


def s_irtifa(ctx, t, ep):         # 14 Çok çıktık yukarı. E gidin, ne yaparım?
    bg_burst(ctx, "#4a5a8a", "#1f2742")
    hatch(ctx, 0, 0, W, H, 0.05)
    v = (t - SEG[14]) * 2.2
    altimeter(ctx, 540, 820, 300, v % 1)
    card(ctx, t, SEG[14] + 0.2, 540, 1250, 640, 130)
    if t > SEG[14] + 0.3:
        text(ctx, "İRTİFA: %s m" % format(int(11000 + (t - SEG[14]) * 9000), ",").replace(",", "."), 540, 1272, 50, INK, None)
    pop_text(ctx, t, SEG[14], "ÇOK ÇIKTIK YUKARI!", 540, 330, 76, "#ffffff")
    te = T("gidin", SEG[14])
    if t > te:
        hostes(ctx, 200, 1150, 0.45, t, legs_on=False, laz=1.0, smile=0.4, look=(0.5, 0))
        bubble(ctx, 420, 990, 360, 110, (280, 1060))
        text(ctx, "NE YAPAYIM?", 420, 1005, 40, INK, None)


def s_can(ctx, t, ep):            # 15-16 Yemek servisi de yok çünkü can boğazdan çıkar. Kabre gidiyorsunuz, canın çıkacak yeri kalsın
    tk = SEG[16]
    cabin_bg(ctx, t, shake=0.3)
    if t < tk:
        cart(ctx, 760 + min(1, (t - SEG[15]) / 0.8) * 600, 1350, 0.9)
        hostes(ctx, 330, 900, 0.7, t, legs_on=True, laz=1.0, look=(0.6, 0), smile=0.3)
        vignette(ctx)
        pop_text(ctx, t, SEG[15], "YEMEK DE YOK!", 540, 330, 86, "#ffffff")
        tc = T("can", SEG[15])
        if t > tc:
            stamp(ctx, t, tc, "CAN BOĞAZDAN ÇIKAR!", 600, 520, 56, rot=0.05)
    else:
        passengers_row(ctx, t, 1250, 0.75, scared=1.0, belt=True)
        hostes(ctx, 540, 820, 0.62, t, legs_on=False, mic_up=1.0, laz=1.0, smile=0.9)
        vignette(ctx)
        pop_text(ctx, t, tk, "KABRE GİDİYORSUNUZ…", 540, 330, 70, "#ffffff")
        tc = T("canın", tk)
        if t > tc:
            card(ctx, t, tc, 540, 480, 860, 130)
            text(ctx, "CANIN ÇIKACAK YER KALSIN!", 540, 500, 50, PAL["red"], None)
    if t > ep.end - 1.6:
        text(ctx, "Hostesler, en zor anonsunuz hangisi?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_kabin), (SEG[1] - 0.05, s_icindeki), (SEG[2] - 0.05, s_firtina), (SEG[4] - 0.05, s_orijinal),
          (SEG[6] - 0.05, s_servis), (SEG[8] - 0.05, s_salla), (SEG[10] - 0.05, s_otur), (SEG[11] - 0.05, s_tavan),
          (SEG[12] - 0.05, s_cit), (SEG[14] - 0.05, s_irtifa), (SEG[15] - 0.05, s_can)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
