import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/karikatur-reels/videolar/040-ehliyet-sinavi"  # src_cut.mp4: ses kesiti (depoya konmaz)
FIX = {"önemli": "", "emine": "", "sikere": "s*kine", "amcık": "a*cık", "piç": "p*ç", "puşt": "p*şt",
       "şıtımı": "çıtımı", "karı": "kadın", "üf": "pat"}
ep = Episode(D + "/src_cut.mp4", D + "/altyazi.json", 57.0, FIX)
HOOK = ("10 yıllık şoför…", "EHLİYET SINAVINDA 2 KEZ KALDI!")
T = ep.wt

# anahtar zamanlar (kesilmiş ses)
T_KADIN = T("kadın")                 # 3.46
T_KAMIL = T("Kamil")                 # 4.46
T_OTURDU = T("yanıma")               # 9.0
T_LUTFEN = T("lütfen")
T_YUZ = T("yüzüme")                  # 11.48
T_SUS = T("sustum")
T_DMV = T("DMV")                     # 14.54
T_VURDU = T("vurdu")
T_CRIM = T("criminal")               # 18.26
T_KALDIM = T("kaldım")
T_NIYE = T("niye")                   # 20.06
T_KURAL = T("birinci")
T_SUR = T("sürerken")
T_13 = T("13")                       # 27.46
T_GELMESIN = T("gelmesin")
T_3GUN = T("3", T_13 + 1)            # 31.08
T_TUZAK = T("a*cık")                 # 32.98
T_KONUS = T("konuş")                 # 36.42
T_MERAK = T("merak")
T_SF = T("a*cık", T_MERAK)           # 38.65
T_BENZIN = T("benzin")
T_KIRMIZI = T("Amerika'da", 40)      # 43.71
T_GOTURDU = T("adam", 44)            # 46.30
T_DONDUM = T("sağa", T_GOTURDU)      # 48.16
T_KOSKOCA = T("koskoca")             # 49.65
T_IKI = T("iki")
T_BIRINE = T("birine")
T_CRIM2 = T("criminal", 50)          # 54.79
T_KUFUR = T("Türkçe")

HERO_SKIN = PAL["skin"]


def hero_m(t):
    return ep.M(t)


# ------------------------------------------------------------------ karakterler
def glasses(ctx, x, y, s, col="#2b2420"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sg in (-1, 1):
        ell(ctx, sg * 36, 2, 30, 26); ctx.set_source_rgba(0.8, 0.9, 1, 0.25); ctx.fill_preserve()
        ctx.set_source_rgb(*rgb(col)); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(-6, 0); ctx.line_to(6, 0); ctx.stroke()
    ctx.restore()


def hero_head(ctx, x, y, s, t, m=None, look=(0.3, 0), **k):
    """Elraen: kısa koyu saç, hafif sakal; y = baş merkezi."""
    k.setdefault("smile", 0.3)
    head(ctx, x, y, s, HERO_SKIN, hero_m(t) if m is None else m, look, hair="short", beard=False, **k)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)   # kirli sakal
    ctx.move_to(-78, 30); ctx.curve_to(-70, 110, 70, 110, 78, 30); ctx.curve_to(50, 85, -50, 85, -78, 30)
    ctx.set_source_rgba(0.23, 0.16, 0.13, 0.55); ctx.fill()
    ctx.restore()


def hero(ctx, x, y, s, t, m=None, look=(0.3, 0), full=True, steam=0.0, sweat=False, **k):
    if full:
        legs(ctx, x, y + 300 * s, s, "#3b4a6b")
    body(ctx, x, y + 70 * s, s, "#c8553d")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)          # kapüşon ipi
    for sg in (-1, 1):
        ctx.move_to(sg * 22, 10); ctx.line_to(sg * 26, 90); ctx.set_source_rgb(*rgb(PAL["cream"])); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()
    hero_head(ctx, x, y - 30 * s, s, t, m, look, **k)
    if sweat:
        for kk in range(3):
            ph = (t * 1.5 + kk / 3) % 1
            ctx.set_source_rgba(0.5, 0.8, 1, 1 - ph)
            ell(ctx, x + 100 * s, y - 80 * s + ph * 120 * s + kk * 10, 10 * s, 16 * s); ctx.fill()
    if steam > 0:
        for i in range(4):
            ph = (t * 1.6 + i / 4) % 1
            ctx.set_source_rgba(1, 1, 1, steam * (1 - ph))
            for sg in (-1, 1):
                ell(ctx, x + sg * (110 + 40 * ph) * s, y - (140 + 160 * ph) * s, (26 + 30 * ph) * s, (20 + 24 * ph) * s); ctx.fill()


def examiner_w(ctx, x, y, s, t, look=(-0.3, 0), angry=0.5, smile=-0.4, clip=True, full=False):
    """Sert kadın eğitmen: gri topuz, gözlük, lacivert ceket, yaka kartı."""
    if full:
        legs(ctx, x, y + 300 * s, s, "#2c3446")
    ell(ctx, x, y - 160 * s, 46 * s, 40 * s); fs(ctx, "#8d8a86", 5)      # topuz
    woman(ctx, x, y, s, t, 0.0, look, shirt=PAL["navy"], hair_col="#8d8a86", angry=angry, smile=smile)
    glasses(ctx, x, y - 30 * s, s)
    ctx.save(); ctx.translate(x + 60 * s, y + 140 * s); ctx.scale(s, s)
    rrect(ctx, -30, -20, 60, 44, 6); fs(ctx, "#ffffff", 3); text(ctx, "DMV", 0, 10, 18, PAL["navy"], None)
    ctx.restore()
    if clip:
        ctx.save(); ctx.translate(x - 80 * s, y + 200 * s); ctx.rotate(0.2); ctx.scale(s, s)
        rrect(ctx, -70, -90, 140, 180, 10); fs(ctx, "#b07a45", 5); rrect(ctx, -58, -76, 116, 156, 4); fs(ctx, "#fbf7ee", 3)
        for kk in range(5):
            ctx.rectangle(-44, -56 + kk * 28, 88 - (kk % 2) * 30, 6); ctx.set_source_rgba(0.2, 0.2, 0.3, 0.5); ctx.fill()
        ctx.restore()


def examiner_m(ctx, x, y, s, t, look=(-0.5, 0), smile=0.6, lean=0.0, full=False):
    """Sinsi erkek eğitmen: bıyık, gözlük, hardal gömlek; lean: sürücüye eğilme."""
    if full:
        legs(ctx, x, y + 300 * s, s, "#4a4540")
    ctx.save(); ctx.translate(x, y + 330 * s); ctx.rotate(-0.18 * lean); ctx.translate(-x, -(y + 330 * s))
    man(ctx, x, y, s, t, 0.0, look, shirt=PAL["mustard"], hair="short", moustache=True, smile=smile, skin=PAL["skin2"])
    glasses(ctx, x, y - 30 * s, s)
    ctx.save(); ctx.translate(x + 60 * s, y + 140 * s); ctx.scale(s, s)
    rrect(ctx, -30, -20, 60, 44, 6); fs(ctx, "#ffffff", 3); text(ctx, "DMV", 0, 10, 18, PAL["navy"], None)
    ctx.restore()
    ctx.restore()


def kamil_head(ctx, x, y, s, t, m=0.0, smile=0.8):
    head(ctx, x, y, s, PAL["skin2"], m, (0, 0), hair="short", moustache=True, smile=smile)


def think(ctx, x, y, w, h, tail_to, t, t0):
    if t < t0:
        return False
    u = back_out(min(1, (t - t0) / 0.3))
    ctx.save(); ctx.translate(x, y); ctx.scale(u, u); ctx.translate(-x, -y)
    bubble(ctx, x, y, w, h, tail_to, fill="#fffaf0")
    ctx.restore()
    return u > 0.9


# ------------------------------------------------------------------ nesneler / arka planlar
def dmv_bg(ctx, t, night=0.0):
    sky_bg(ctx, night)
    for i, x in enumerate((60, 1010)):                                   # palmiyeler (Kaliforniya)
        ctx.save(); ctx.translate(x, 1000)
        ctx.move_to(-14, 0); ctx.curve_to(-10, -200, 10, -400, 20, -560); ctx.line_to(36, -560)
        ctx.curve_to(26, -400, 14, -200, 14, 0); ctx.close_path(); fs(ctx, "#8a6a45", 4)
        for a in range(6):
            ang = -math.pi / 2 + (a - 2.5) * 0.5 + 0.05 * math.sin(t * 2 + a)
            ctx.move_to(28, -560); ctx.curve_to(28 + math.cos(ang) * 90, -600 + math.sin(ang) * 60,
                                                28 + math.cos(ang) * 170, -560 + math.sin(ang) * 40 + 70,
                                                28 + math.cos(ang) * 200, -520 + math.sin(ang) * 30 + 60)
            ctx.set_source_rgb(*rgb(PAL["tree"])); ctx.set_line_width(26); ctx.stroke()
        ctx.restore()
    rrect(ctx, 150, 420, 780, 590, 10); fs(ctx, PAL["wall"], 7)                # bina
    rrect(ctx, 220, 450, 640, 130, 12); fs(ctx, PAL["navy"], 6)
    text(ctx, "DMV", 540, 515, 76, "#ffffff", None)
    text(ctx, "DEPARTMENT OF MOTOR VEHICLES", 540, 560, 26, PAL["mustard"], None)
    for wx in (230, 410, 670, 850):
        if wx in (410, 670):
            continue
        rrect(ctx, wx - 60, 640, 120, 150, 8); fs(ctx, "#9fc7d6", 5)
    rrect(ctx, 440, 650, 200, 360, 8); fs(ctx, "#7a5a3a", 6)                # kapı
    ctx.rectangle(560, 830, 18, 8); ctx.set_source_rgb(*rgb(PAL["mustard"])); ctx.fill()
    ctx.rectangle(900, 300, 8, 200); fs(ctx, "#777777", 3)                    # bayrak direği
    ctx.save(); ctx.translate(908, 306)
    for k in range(7):
        ctx.rectangle(0, k * 14 + 4 * math.sin(t * 4 + k * 0.4), 130, 14)
        ctx.set_source_rgb(*rgb(PAL["red"] if k % 2 == 0 else PAL["cream"])); ctx.fill()
    ctx.rectangle(0, 0, 56, 50); ctx.set_source_rgb(*rgb(PAL["navy"])); ctx.fill()
    ctx.restore()
    ctx.rectangle(0, 1000, W, 920); ctx.set_source_rgb(*rgb(PAL["road"])); ctx.fill()        # otopark
    for k in range(6):
        ctx.rectangle(40 + k * 200, 1080, 14, 300); ctx.set_source_rgba(0.97, 0.94, 0.85, 0.85); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def car(ctx, x, y, s, t, col="#4f8a8b", tilt=0.0, sign=None):
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s)
    rrect(ctx, -330, -170, 660, 150, 40); fs(ctx, col, 7)
    ctx.move_to(-200, -170); ctx.curve_to(-160, -300, 140, -300, 200, -170); ctx.close_path(); fs(ctx, col, 7)
    ctx.move_to(-170, -175); ctx.curve_to(-140, -270, -10, -270, -10, -175); ctx.close_path(); fs(ctx, "#9fc7d6", 5)
    ctx.move_to(10, -175); ctx.line_to(10, -265); ctx.curve_to(120, -265, 160, -220, 175, -175); ctx.close_path(); fs(ctx, "#9fc7d6", 5)
    for wx in (-200, 200):
        ell(ctx, wx, -20, 70, 70); fs(ctx, "#222222", 7)
        ctx.save(); ctx.translate(wx, -20); ctx.rotate(t * 8)
        ell(ctx, 0, 0, 28, 28); fs(ctx, "#bdb6a8", 4); ctx.rectangle(-4, -26, 8, 52); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
        ctx.restore()
    ell(ctx, 310, -120, 20, 16); fs(ctx, "#ffe08a", 4)
    if sign:
        ctx.save(); ctx.translate(0, -300)
        rrect(ctx, -110, -30, 220, 60, 8); fs(ctx, "#ffffff", 4); text(ctx, sign, 0, 12, 30, PAL["red"], None); ctx.restore()
    ctx.restore()


def car_inside(ctx, t, speed=1.0, night=0.0):
    """Araba içi: ön camdan akan yol, tavan, gösterge paneli."""
    sky_bg(ctx, night)
    off = (t * 600 * speed) % 400
    ctx.rectangle(0, 760, W, 500); ctx.set_source_rgb(*rgb(PAL["grass"])); ctx.fill()
    ctx.move_to(380, 760); ctx.line_to(700, 760); ctx.line_to(1300, 1260); ctx.line_to(-220, 1260); ctx.close_path()
    ctx.set_source_rgb(*rgb(PAL["road"])); ctx.fill()
    for k in range(4):                                                     # şerit çizgileri yaklaşır
        u = ((k * 100 + off) % 400) / 400
        yy = 760 + 500 * u * u; ww = 8 + 40 * u
        ctx.rectangle(540 - ww / 2, yy, ww, 30 * u + 6); ctx.set_source_rgba(0.97, 0.94, 0.85, 0.9); ctx.fill()
    for k in range(3):                                                     # palmiyeler kayar
        u = ((k * 133 + off) % 400) / 400
        px = 330 - 700 * u * u; py = 760 + 120 * u
        ctx.rectangle(px - 6 * (1 + 3 * u), py - 260 * (0.4 + u), 12 * (1 + 3 * u), 260 * (0.4 + u)); ctx.set_source_rgb(*rgb("#8a6a45")); ctx.fill()
        ell(ctx, px, py - 260 * (0.4 + u), 60 * (0.4 + 1.6 * u), 30 * (0.4 + 1.6 * u)); ctx.set_source_rgb(*rgb(PAL["tree"])); ctx.fill()
    # çerçeve (tavan, direkler, kaput/pano)
    ctx.set_source_rgb(*rgb("#3c3a3f"))
    ctx.rectangle(0, 0, W, 300); ctx.fill()
    ctx.move_to(0, 300); ctx.line_to(140, 300); ctx.line_to(30, 1300); ctx.line_to(0, 1300); ctx.close_path(); ctx.fill()
    ctx.move_to(W, 300); ctx.line_to(W - 140, 300); ctx.line_to(W - 30, 1300); ctx.line_to(W, 1300); ctx.close_path(); ctx.fill()
    rrect(ctx, 470, 300, 140, 60, 10); fs(ctx, "#20242a", 5)               # dikiz aynası
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#57524c")); ctx.fill()
    ctx.move_to(0, 1250); ctx.curve_to(300, 1200, 780, 1200, W, 1250); ctx.line_to(W, 1320); ctx.line_to(0, 1320)
    ctx.close_path(); fs(ctx, "#2f2c2a", 6)
    hatch(ctx, 0, 0, W, H, 0.04)


def wheel(ctx, x, y, s, t, turn=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(turn + 0.05 * math.sin(t * 2))
    ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(40); ctx.stroke()
    ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.set_source_rgb(*rgb("#3a3a3a")); ctx.set_line_width(28); ctx.stroke()
    for a in (math.pi / 2, math.pi * 7 / 6, -math.pi / 6):
        ctx.move_to(0, 0); ctx.line_to(math.cos(a) * 140, math.sin(a) * 140); ctx.set_line_width(22); ctx.stroke()
    ell(ctx, 0, 0, 40, 40); fs(ctx, "#2b2b2b", 5)
    ctx.restore()


def seated_pair(ctx, t, left_fn, right_fn, turn=0.0, shake=0.0):
    """Ön koltuk: solda sürücü, sağda eğitmen; koltuk başlıkları + direksiyon."""
    sx = shake * math.sin(t * 40) * 6
    ctx.save(); ctx.translate(sx, 0)
    for x in (300, 790):
        rrect(ctx, x - 170, 900, 340, 760, 60); fs(ctx, "#6b4a3a", 6)
    left_fn(ctx, 300, 1000, 0.95)
    right_fn(ctx, 790, 1000, 0.95)
    wheel(ctx, 300, 1360, 1.0, t, turn)
    ctx.restore()


def stamp(ctx, t, t0, x, y, s, label, col="#c8553d", rot=-0.18):
    if t < t0:
        return
    k = back_out(min(1, (t - t0) / 0.22))
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s * (2.2 - 1.2 * k), s * (2.2 - 1.2 * k))
    ctx.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(70)
    w = ctx.text_extents(label).x_advance + 70
    rrect(ctx, -w / 2, -60, w, 120, 14); ctx.set_source_rgba(*rgb(col), 0.12); ctx.fill_preserve()
    ctx.set_source_rgb(*rgb(col)); ctx.set_line_width(12); ctx.stroke()
    text(ctx, label, 0, 25, 70, col, None)
    ctx.restore()


def form(ctx, x, y, s, t, t0, title, lines):
    u = back_out(min(1, max(0, (t - t0) / 0.3)))
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * u, s * u); ctx.rotate(-0.05)
    rrect(ctx, -260, -330, 520, 660, 14); fs(ctx, PAL["cream"], 7)
    text(ctx, title, 0, -250, 38, PAL["navy"], None)
    for i, ln in enumerate(lines):
        text(ctx, ln, -220, -170 + i * 62, 32, INK, None, center=False)
        rrect(ctx, 170, -200 + i * 62, 40, 40, 6); fs(ctx, "#ffffff", 4)
    ctx.restore()


def traffic_light(ctx, x, y, s, t, state="red"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-12, 0, 24, 700); fs(ctx, "#5a5a5a", 4)
    rrect(ctx, -70, -300, 140, 320, 26); fs(ctx, "#2b2b2b", 6)
    for i, (c, on) in enumerate((("#e8433f", state == "red"), ("#ffd23f", False), ("#5fbf4a", state == "green"))):
        ell(ctx, 0, -240 + i * 100, 40, 40)
        ctx.set_source_rgb(*(rgb(c) if on else (0.25, 0.22, 0.2))); ctx.fill_preserve(); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(5); ctx.stroke()
        if on:
            g = cairo.RadialGradient(0, -240 + i * 100, 30, 0, -240 + i * 100, 140)
            g.add_color_stop_rgba(0, *rgb(c), 0.5 + 0.2 * math.sin(t * 8)); g.add_color_stop_rgba(1, *rgb(c), 0)
            ctx.set_source(g); ell(ctx, 0, -240 + i * 100, 140, 140); ctx.fill()
    ctx.restore()


def no_turn_sign(ctx, x, y, s, t, t0):
    u = back_out(min(1, max(0, (t - t0) / 0.3)))
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * u, s * u); ctx.rotate(0.03 * math.sin(t * 3))
    ctx.rectangle(-10, 200, 20, 500); fs(ctx, "#7d7d7d", 4)
    rrect(ctx, -170, -220, 340, 440, 16); fs(ctx, "#ffffff", 8)
    text(ctx, "NO", 0, -130, 70, INK, None)
    text(ctx, "TURN", 0, -50, 70, INK, None)
    ctx.move_to(-40, 120); ctx.line_to(-40, 40); ctx.curve_to(-40, 10, -20, 0, 20, 0); ctx.line_to(20, -25); ctx.line_to(70, 15)
    ctx.line_to(20, 55); ctx.line_to(20, 30); ctx.curve_to(0, 30, -10, 35, -10, 60); ctx.line_to(-10, 120); ctx.close_path()
    ctx.set_source_rgb(*rgb(INK)); ctx.fill()
    ell(ctx, 10, 60, 95, 95); ctx.set_source_rgb(*rgb("#e8433f")); ctx.set_line_width(16); ctx.stroke()
    ctx.move_to(-57, -7); ctx.line_to(77, 127); ctx.stroke()
    text(ctx, "ON RED", 0, 200, 54, "#e8433f", None)
    ctx.restore()


def map_bg(ctx, t, t0, t1):
    """San Francisco haritası; zikzak rota t0→t1 arası çizilir."""
    ctx.set_source_rgb(*rgb("#e6dcc2")); ctx.paint()
    ctx.move_to(0, 0); ctx.line_to(260, 0); ctx.curve_to(200, 500, 120, 900, 0, 1300); ctx.close_path()   # okyanus
    ctx.set_source_rgb(*rgb("#9fc7d6")); ctx.fill()
    ctx.set_source_rgba(0.55, 0.5, 0.42, 0.5); ctx.set_line_width(5)
    for x in range(260, W, 110):
        ctx.move_to(x, 120); ctx.line_to(x - 60, 1350); ctx.stroke()
    for y in range(160, 1350, 110):
        ctx.move_to(150, y); ctx.line_to(W, y - 40); ctx.stroke()
    rrect(ctx, 300, 140, 560, 110, 14); fs(ctx, PAL["cream"], 6)
    text(ctx, "SAN FRANCISCO", 580, 215, 54, PAL["navy"], None)
    pts = [(820, 1240), (820, 900), (450, 900), (450, 1150), (330, 1150), (330, 500), (700, 500), (700, 760),
           (950, 760), (950, 360), (420, 360), (420, 680)]
    k = max(0.0, min(1.0, (t - t0) / max(0.1, t1 - t0)))
    segs = len(pts) - 1; done = k * segs
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(*pts[0]); cx, cy = pts[0]
    for i in range(segs):
        if done <= i:
            break
        f = min(1, done - i); (ax, ay), (bx, by) = pts[i], pts[i + 1]
        cx, cy = ax + (bx - ax) * f, ay + (by - ay) * f; ctx.line_to(cx, cy)
    ctx.set_source_rgb(*rgb("#e8433f")); ctx.set_line_width(18); ctx.set_dash([30, 18]); ctx.stroke(); ctx.set_dash([])
    ctx.save(); ctx.translate(cx, cy); ctx.scale(0.22, 0.22); car(ctx, 0, 80, 1.0, t); ctx.restore()
    text(ctx, "DMV", 820, 1300, 40, PAL["navy"], None)
    hatch(ctx, 0, 0, W, H, 0.05)


def fuel(ctx, x, y, s, lvl):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 130, math.pi, 2 * math.pi); ctx.close_path(); fs(ctx, "#fbf7ee", 7)
    text(ctx, "E", -100, -20, 40, "#e8433f", None); text(ctx, "F", 100, -20, 40, INK, None)
    a = math.pi + math.pi * lvl
    ctx.move_to(0, 0); ctx.line_to(math.cos(a) * 110, math.sin(a) * 110); ctx.set_source_rgb(*rgb("#e8433f")); ctx.set_line_width(10); ctx.stroke()
    ell(ctx, 0, 0, 16, 16); fs(ctx, INK, 3)
    ctx.restore()


def receipt(ctx, x, y, s, t, t0):
    u = back_out(min(1, max(0, (t - t0) / 0.3)))
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * u, s * u); ctx.rotate(0.06)
    ctx.move_to(-170, -230)
    for i in range(9):
        ctx.line_to(-170 + i * 42.5 + 21, -250); ctx.line_to(-170 + (i + 1) * 42.5, -230)
    ctx.line_to(170, 230); ctx.line_to(-170, 230); ctx.close_path(); fs(ctx, "#fbf7ee", 6)
    text(ctx, "DMV", 0, -170, 40, PAL["navy"], None)
    text(ctx, "RE-TEST FEE", 0, -110, 32, INK, None)
    ctx.rectangle(-130, -80, 260, 4); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
    text(ctx, "+ 13 $", 0, 20, 96, "#e8433f", None)
    text(ctx, "YENİ RANDEVU", 0, 130, 34, INK, None)
    ctx.restore()


def calendar(ctx, x, y, s, t, t0):
    u = back_out(min(1, max(0, (t - t0) / 0.3)))
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * u, s * u); ctx.rotate(-0.05)
    rrect(ctx, -200, -200, 400, 400, 20); fs(ctx, "#fbf7ee", 7)
    rrect(ctx, -200, -200, 400, 110, 20); fs(ctx, "#e8433f", 7)
    flip = min(3, int((t - t0) / 0.35))
    text(ctx, "+%d GÜN" % (flip), 0, -125, 50, "#ffffff", None)
    text(ctx, str(14 + flip), 0, 110, 190, INK, None)
    ctx.restore()


def zipper(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-40, 0); ctx.line_to(40, 0); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(14); ctx.stroke()
    for k in range(-36, 40, 12):
        ctx.move_to(k, -10); ctx.line_to(k, 10); ctx.set_line_width(5); ctx.stroke()
    rrect(ctx, 34, -12, 26, 24, 4); fs(ctx, "#d0d0d0", 3)
    ctx.restore()


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):          # Amerika'da ehliyet almak çok kolay
    dmv_bg(ctx, t)
    z = 1.0 + 0.04 * t
    ctx.save(); ctx.translate(540, 1300); ctx.scale(z, z); ctx.translate(-540, -1300)
    car(ctx, 780, 1500, 0.9, 0)
    hero(ctx, 330, 1040, 0.95, t, look=(0.4, 0), smile=0.9)
    ctx.restore()
    vignette(ctx)
    pop_text(ctx, t, 0.9, "ÇOK KOLAY!", 540, 860, 92, "#ffd23f")


def s_kadin(ctx, t, ep):          # arabanın içine oturdum — bir kadın geldi — Kamil abi: kesin geçersin — kadın oturdu — lütfen gidelim
    car_inside(ctx, t, speed=0.0 if t < T_LUTFEN + 0.6 else 1.0)
    sat = t >= T_OTURDU

    def L(c, x, y, s):
        hero(c, x, y, s, t, full=False, look=(0.5, 0), smile=0.8 if t < T_OTURDU else 0.4)

    def R(c, x, y, s):
        if sat:
            examiner_w(c, x, y, s, t, look=(-0.4, 0))
    seated_pair(ctx, t, L, R)
    if not sat and t > T_KADIN:      # kadın kapı camında görünür
        k = min(1, (t - T_KADIN) / 0.5)
        ctx.save(); ctx.rectangle(860, 300, 220, 900); ctx.clip()
        examiner_w(ctx, 1200 - 250 * ease(k), 820, 0.8, t, look=(-0.6, 0), clip=False)
        ctx.restore()
    vignette(ctx)
    if T_KAMIL <= t < T_OTURDU:
        if think(ctx, 560, 560, 760, 300, (330, 880), t, T_KAMIL):
            kamil_head(ctx, 300, 560, 0.85, t, smile=0.9)
            text(ctx, "KAMİL ABİ:", 640, 510, 40, PAL["navy"], None)
            text(ctx, "KESİN GEÇERSİN!" if t < T("10") else "10 YILLIK ŞOFÖRSÜN!", 640, 590, 46, PAL["red"], None)
    elif t >= T_LUTFEN:
        bubble(ctx, 760, 560, 560, 130, (800, 820))
        text(ctx, "PLEASE, LET'S GO.", 760, 578, 46, INK, None)
    elif T_KADIN <= t < T_KAMIL:
        pop_text(ctx, t, T_KADIN, "EĞİTMEN GELDİ", 540, 520, 64, "#ffffff")


def s_sohbet(ctx, t, ep):         # yüzüme bile bakmıyor — takmıyor — en sonunda sustum
    car_inside(ctx, t, speed=1.0)
    talk = t < T_SUS

    def L(c, x, y, s):
        hero(c, x, y, s, t, full=False, look=(0.7, 0), smile=0.7 if talk else -0.3, m=None if talk else 0.0)
        if not talk:
            zipper(c, x, y - 30 * s + 62 * s, s)

    def R(c, x, y, s):
        examiner_w(c, x, y, s, t, look=(-0.9, -0.3), angry=0.6)
    seated_pair(ctx, t, L, R)
    if talk:                          # boş laf baloncukları
        for i in range(4):
            ph = (t * 1.2 + i / 4) % 1
            ctx.save(); ctx.translate(430 + 120 * ph + (i % 2) * 120, 800 - 420 * ph); ctx.scale(1.0, 1.0)
            ctx.set_source_rgba(1, 1, 1, 1 - ph); rrect(ctx, -130, -50, 260, 100, 30); ctx.fill()
            text(ctx, ["BLA BLA", "TÜRKİYE'DE…", "10 YIL!", "HAHA"][i], 0, 14, 40, INK, None)
            ctx.restore()
    vignette(ctx)
    if t < T("s*kine"):
        pop_text(ctx, t, T_YUZ, "YÜZÜME BİLE BAKMIYOR", 540, 420, 62, "#ffffff")
    elif talk:
        pop_text(ctx, t, T("s*kine"), "TAKMIYOR!", 540, 420, 90, "#ffd23f")
    else:
        pop_text(ctx, t, T_SUS, "…SUSTUM.", 540, 420, 90, "#ffffff")


def s_otopark(ctx, t, ep):        # DMV otoparkına geldik — pat diye vurdu kırmızıyı — criminal driver — kaldım
    dmv_bg(ctx, t)
    car(ctx, 540, 1560, 1.0, t if t < T_VURDU else 0)
    shock = t > T_KALDIM
    hero(ctx, 260, 1050, 0.85, t, look=(0.5, 0), smile=0.6 if t < T_VURDU else -0.6, wide=1.4 if shock else 1.0)
    examiner_w(ctx, 820, 1050, 0.85, t, look=(-0.5, 0.2), full=True, clip=False)
    form(ctx, 560, 700, 0.75, t, T_VURDU - 0.3, "DRIVING TEST", ["Turns", "Parking", "Speed", "Signals"])
    stamp(ctx, t, T_VURDU + 0.35, 580, 760, 0.85, "FAIL", "#e8433f")
    vignette(ctx)
    if t < T_VURDU:
        pop_text(ctx, t, T_DMV + 0.2, "ONAY BEKLİYORUM…", 540, 360, 64, "#ffffff")
    elif t < T_CRIM:
        pop_text(ctx, t, T_VURDU, "PAT!", 540, 360, 110, "#ffd23f")
    elif t < T_KALDIM:
        pop_text(ctx, t, T_CRIM, "\"CRIMINAL DRIVER\"", 540, 360, 66, "#e8433f")
    else:
        pop_text(ctx, t, T_KALDIM, "KALDIM!", 540, 360, 110, "#e8433f")


def s_kural(ctx, t, ep):          # niye cevap vermediniz — birinci kural: eğitmene cevap vermek / konuşmak — sürerken konuşmaman lazımmış
    bg_burst(ctx, "#f3dcb4", "#c8553d")
    hero(ctx, 270, 1040, 0.95, t, look=(0.6, 0), angry=0.5 if t < T_KURAL else 0.0, wide=1.0 if t < T_KURAL else 1.5,
         smile=-0.5, steam=1.0 if t < T_KURAL else 0.0)
    examiner_w(ctx, 830, 1040, 0.9, t, look=(-0.4, 0), full=True, clip=False, smile=-0.2)
    vignette(ctx)
    if t < T_KURAL:
        bubble(ctx, 380, 600, 640, 170, (300, 830))
        text(ctx, "NİYE HİÇ CEVAP", 380, 590, 48, INK, None); text(ctx, "VERMEDİNİZ?!", 380, 648, 48, PAL["red"], None)
    else:
        if card(ctx, t, T_KURAL, 540, 540, 900, 400):
            text(ctx, "KURAL 1", 540, 440, 66, PAL["red"], None)
            text(ctx, "EĞİTMENLE", 540, 540, 70, INK, None)
            text(ctx, "KONUŞMAK YASAK!", 540, 630, 70, INK, None)
        if t > T_SUR:
            stamp(ctx, t, T_SUR + 0.4, 820, 300, 0.7, "SÜRERKEN!", "#e8433f", rot=0.12)


def s_ucret(ctx, t, ep):          # 13 dolar daha — yeni randevu — o kadın gelmesin yeter — 3 gün sonra randevu
    room = t < T_3GUN
    bg_flat(ctx, "#d9c29a", "#cfae7d")
    hatch(ctx, 0, 0, W, H, 0.05)
    rrect(ctx, -20, 1180, W + 40, 120, 10); fs(ctx, "#8a5a2b", 7)          # banko
    hero(ctx, 300, 900, 1.15, t, full=False, look=(0.5, -0.1), smile=-0.6 if t < T_GELMESIN else -0.2,
         sweat=True, angry=0.4 if t >= T_GELMESIN else 0.0)
    if room:
        receipt(ctx, 760, 760, 1.0, t, T_13)
    else:
        calendar(ctx, 760, 740, 1.0, t, T_3GUN)
    vignette(ctx)
    if T_GELMESIN - 0.3 <= t < T_3GUN:
        bubble(ctx, 540, 400, 960, 150, (330, 700))
        text(ctx, "O KADIN GELMESİN YETER!", 540, 420, 56, PAL["red"], None)
    elif t >= T_3GUN:
        pop_text(ctx, t, T_3GUN, "2. SINAV", 540, 380, 90, "#ffd23f")


def s_tuzak(ctx, t, ep):          # beni tuzağa düşürüyor diye çıtımı çıkarmıyorum — konuş konuş diyor — merak etme konuşabilirsin
    car_inside(ctx, t, speed=1.0)
    lean = min(1, max(0, (t - T_KONUS) / 0.5))

    def L(c, x, y, s):
        hero(c, x, y, s, t, full=False, m=0.0, look=(0.8 if t > T_KONUS else 0, 0), smile=-0.2, sweat=True)
        zipper(c, x, y - 30 * s + 62 * s, s)

    def R(c, x, y, s):
        examiner_m(c, x, y, s, t, look=(-0.8, 0), smile=0.9 if t > T_MERAK else 0.5, lean=lean)
    seated_pair(ctx, t, L, R)
    vignette(ctx)
    if t < T_KONUS:
        pop_text(ctx, t, T_TUZAK + 0.3, "TUZAK!", 540, 430, 110, "#e8433f")
        ctx.save(); ctx.translate(560, 640); ctx.rotate(0.1 * math.sin(t * 6))
        ctx.move_to(0, -70); ctx.line_to(70, 50); ctx.line_to(-70, 50); ctx.close_path(); fs(ctx, "#ffd23f", 8)
        text(ctx, "!", 0, 36, 80, INK, None); ctx.restore()
    elif t < T_MERAK:
        bubble(ctx, 720, 560, 560, 140, (790, 830))
        text(ctx, "TALK, TALK…", 720, 580, 52, INK, None)
    else:
        bubble(ctx, 650, 560, 760, 150, (790, 830))
        text(ctx, "MERAK ETME,", 650, 540, 44, INK, None); text(ctx, "KONUŞABİLİRSİN", 650, 600, 44, PAL["red"], None)


def s_harita(ctx, t, ep):         # sanki San Francisco'yu turluyor — oraya git buraya git — benzin bitecek
    map_bg(ctx, t, T_SF, T_KIRMIZI - 0.3)
    lvl = max(0.04, 0.8 - 0.76 * max(0, (t - T_SF) / (T_KIRMIZI - T_SF)))
    rrect(ctx, 640, 1420, 360, 230, 30); fs(ctx, "#2f2c2a", 6)
    fuel(ctx, 820, 1600, 1.0, lvl)
    vignette(ctx)
    if t < T("oraya", T_SF):
        pop_text(ctx, t, T_SF + 0.3, "ŞEHİR TURU!", 540, 360, 84, "#e8433f")
    elif t < T_BENZIN:
        pop_text(ctx, t, T("oraya", T_SF), "ORAYA GİT… BURAYA GİT…", 540, 360, 60, "#e8433f")
    else:
        pop_text(ctx, t, T_BENZIN, "BENZİN BİTECEK!", 540, 360, 80, "#e8433f")


def s_kirmizi(ctx, t, ep):        # Amerika'da kırmızıda sağa dönebiliyorsun — bir yere götürdü — sağa döndüm
    road_scene(ctx, t)
    traffic_light(ctx, 860, 780, 1.0, t, "red")
    turning = t > T_DONDUM
    k = min(1, max(0, (t - T_DONDUM) / 0.8))
    car(ctx, 380 + 380 * ease(k), 1400 - 120 * ease(k), 1.0 - 0.2 * k, t if turning else 0, tilt=-0.25 * k)
    vignette(ctx)
    if t < T_GOTURDU:
        if think(ctx, 540, 520, 900, 300, (380, 1200), t, T_KIRMIZI + 0.2):
            kamil_head(ctx, 220, 520, 0.8, t, smile=0.9)
            text(ctx, "KAMİL ABİ:", 600, 470, 40, PAL["navy"], None)
            text(ctx, "KIRMIZIDA SAĞA", 600, 540, 50, PAL["red"], None)
            text(ctx, "DÖNÜLÜR!", 600, 600, 50, PAL["red"], None)
    elif not turning:
        pop_text(ctx, t, T_GOTURDU, "BİR YERE GÖTÜRDÜ…", 540, 420, 66, "#ffffff")
    else:
        pop_text(ctx, t, T_DONDUM, "SAĞA DÖNDÜM!", 540, 420, 84, "#ffd23f")


def s_tabela(ctx, t, ep):         # koskoca San Francisco'da 2 tane dönülmeyen yer var — birine götürmüş
    road_scene(ctx, t)
    traffic_light(ctx, 860, 780, 1.0, t, "red")
    no_turn_sign(ctx, 360, 640, 1.1, t, T_KOSKOCA - 0.3)
    car(ctx, 830, 1480, 0.65, 0, tilt=-0.25)
    if t > T_KOSKOCA:                                    # dev kırmızı ok sinyali
        ctx.save(); ctx.translate(360, 640); ctx.set_source_rgba(0.9, 0.2, 0.2, 0.25 + 0.15 * math.sin(t * 10))
        ell(ctx, 0, 0, 280, 300); ctx.fill(); ctx.restore()
    vignette(ctx)
    if t < T_IKI:
        pop_text(ctx, t, T_KOSKOCA, "KOSKOCA ŞEHİRDE…", 540, 1180, 66, "#ffffff")
    elif t < T_BIRINE:
        pop_text(ctx, t, T_IKI, "SADECE 2 YER!", 540, 1180, 92, "#ffd23f")
    else:
        pop_text(ctx, t, T_BIRINE, "BİRİNE GÖTÜRMÜŞ!", 540, 1180, 80, "#e8433f")


def s_final(ctx, t, ep):          # criminal falan dedi — Türkçe küfür ettim orada
    dmv_bg(ctx, t)
    rage = t > T_KUFUR
    sh = 8 * math.sin(t * 50) if rage else 0
    ctx.save(); ctx.translate(sh, 0)
    hero(ctx, 330, 1040, 0.95, t, look=(0.6, 0), angry=1.0 if rage else 0.3, smile=-0.6, steam=1.0 if rage else 0.0)
    ctx.restore()
    examiner_m(ctx, 800, 1040, 0.9, t, look=(-0.5, 0), smile=0.9, full=True)
    if rage:                                             # kızaran yüz
        ctx.set_source_rgba(0.9, 0.15, 0.1, 0.25); ell(ctx, 330 + sh, 1040 - 60, 95, 100); ctx.fill()
    vignette(ctx)
    stamp(ctx, t, T_CRIM2, 780, 640, 0.75, "CRIMINAL!", "#e8433f")
    if rage:
        bubble(ctx, 380, 760, 520, 140, (330, 900))
        text(ctx, "#@$%&!!", 380, 784, 70, PAL["red"], None)
        pop_text(ctx, t, T_KUFUR, "TÜRKÇE KÜFÜR!", 540, 330, 84, "#ffd23f")
    if t > ep.end - 1.4:
        text(ctx, "Sen kaçıncı sınavda geçtin?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (2.25, s_kadin), (T_YUZ - 0.05, s_sohbet), (T_DMV - 0.05, s_otopark),
          (T_NIYE - 0.05, s_kural), (T_13 - 0.05, s_ucret), (T_TUZAK - 0.05, s_tuzak), (T_SF - 0.05, s_harita),
          (T_KIRMIZI - 0.05, s_kirmizi), (T_KOSKOCA - 0.4, s_tabela), (T_CRIM2 - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
