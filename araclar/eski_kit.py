"""Eski usul (retro sıcak, pycairo motor) bölümleri için veri odaklı sahne kiti.

Bir bölüm = Episode + VURUŞ listesi. Her vuruş bir sözlük:
  t      : başlangıç saniyesi
  bg     : arka plan adı (BG sözlüğü)
  cast   : [(x, ölçek, {kişi özellikleri}), ...]  — y otomatik (zemin), 'y' ile değişir
  sp     : konuşan oyuncunun indeksi (ağız ses zarfıyla); None = kimse
  yazi   : ("METİN", renk)  — vuruşun ana şakası, büyük pop yazı
  yazi2  : (gecikme_sn, "METİN", renk) — aynı sahnede ikinci yazı
  balon  : ("Söz", x, y, (kuyruk_x, kuyruk_y)) — konuşma balonu
  prop   : [(ad, x, y, ölçek), ...]  — P sözlüğünden nesneler (karakterlerin önünde)
  arka   : [(ad, x, y, ölçek), ...]  — karakterlerin arkasında
  fx     : 'yildiz' | 'kalp' | 'ter' | 'unlem' | 'zz' | 'para' | 'ofke' | 'notalar'
  zoom   : kamera yakınlığı (1 = geniş); cx, cy kamera merkezi
  shake  : sarsıntı şiddeti
Kişi özellikleri: tip (erkek|kadin|asker|yasli|abi|cocuksuz), shirt, pants, skin, hair (short|bald|None),
  cap, beard, moustache, scarf, smile, angry, sleepy, wide, closed, look, kol (yukari|telefon|None),
  rot (devrilme radyan), walk (yürüme 0..1), dx_hiz (px/sn yürüme), flip
"""
import math, random
import cairo
from motor import *
from retro import *
from sahne import *
import toon

GROUND = 900


# ------------------------------------------------------------------ kişiler
def kisi(ctx, x, y, s, t, m, k):
    k = dict(k)
    tip = k.pop("tip", "erkek")
    look = k.pop("look", (0, 0))
    rot = k.pop("rot", 0.0)
    kol = k.pop("kol", None)
    dxh = k.pop("dx_hiz", 0.0)
    t0 = k.pop("_t0", 0.0)
    x = x + dxh * (t - t0)
    walk = k.pop("walk", 1.0 if dxh else 0.0)
    if rot:
        ctx.save(); ctx.translate(x, y + 250 * s); ctx.rotate(rot); ctx.translate(-x, -(y + 250 * s))
    if tip == "kadin":
        bride(ctx, x, y, s, t, m, look=look, smile=k.get("smile", 0.4), shirt=k.get("shirt", "#8c2f3a"),
              hair=k.get("hair_col", "#3b2419"), collar=False, wide=k.get("wide", 1.0), angry=k.get("angry", 0.0))
    elif tip == "host":
        host(ctx, x, y, s, t, m, look=look, smile=k.get("smile", 0.7), laugh=k.get("laugh", False))
    else:
        shirt = k.pop("shirt", {"asker": "#5d6b3a", "yasli": "#6b5a4a"}.get(tip, PAL["teal"]))
        pants = k.pop("pants", {"asker": "#4a5530"}.get(tip, "#3c3a3f"))
        skin = k.pop("skin", PAL["skin"])
        hk = {kk: v for kk, v in k.items() if kk in ("hair", "cap", "scarf", "moustache", "beard", "blush", "smile",
                                                     "wide", "closed", "angry", "sleepy", "tilt")}
        if tip == "asker":
            hk.setdefault("hair", "bald")
        if tip == "yasli":
            hk.setdefault("moustache", True); hk.setdefault("hair", "bald")
        if tip == "abi":
            hk.setdefault("moustache", True); hk.setdefault("hair", "short")
        hk.setdefault("hair", "short")
        if hk.get("hair") is None:
            hk.pop("hair")
        legs(ctx, x, y + 300 * s, s, pants, walk=walk * math.sin(t * 9))
        if kol == "yukari":
            for sg in (-1, 1):
                arm(ctx, x + sg * 110 * s, y + 110 * s, x + sg * 190 * s, y - 120 * s + 10 * s * math.sin(t * 10 + sg), s, sleeve=shirt, skin=skin)
        body(ctx, x, y + 70 * s, s, shirt, phone_side=1 if kol == "telefon" else 0)
        if tip == "asker":
            ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
            for (a, b) in ((-70, 60), (40, 120), (-30, 190), (60, 30)):
                ell(ctx, a, b, 30, 18); ctx.set_source_rgba(0.25, 0.3, 0.15, 0.5); ctx.fill()
            ctx.restore()
        head(ctx, x, y - 30 * s, s, skin, m, look, **hk)
        if kol == "telefon":
            phone_hand(ctx, x + 70 * s, y - 40 * s, s, side=1, skin=skin)
        if kol == "isaret":
            arm(ctx, x + 110 * s, y + 110 * s, x + 260 * s, y + 20 * s, s, sleeve=shirt, skin=skin)
    if rot:
        ctx.restore()


# ------------------------------------------------------------------ arka planlar
def _floor(ctx, col, y=1250):
    ctx.rectangle(0, y, W, H - y); ctx.set_source_rgb(*rgb(col)); ctx.fill()


def bg_sahne(ctx, t):             # stand-up sahnesi: tuğla duvar + spot
    ctx.set_source_rgb(*rgb("#4a2c2a")); ctx.paint()
    for r in range(0, 1300, 60):
        for c in range(-60 + (r // 60 % 2) * 60, W, 120):
            rrect(ctx, c + 4, r + 4, 112, 52, 6); ctx.set_source_rgba(0.75, 0.35, 0.25, 0.55); ctx.fill()
    g = cairo.RadialGradient(540, 700, 40, 540, 700, 700)
    g.add_color_stop_rgba(0, 1, 0.92, 0.6, 0.55); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    ctx.set_source(g); ctx.paint()
    _floor(ctx, "#2b1d1a", 1300)
    ctx.set_source_rgb(*rgb("#3a2a24")); ctx.rectangle(0, 1300, W, 24); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def bg_kisla(ctx, t, gece=0.0):  # kışla avlusu: bayrak direği, koğuş binası
    sky_bg(ctx, gece)
    ctx.rectangle(0, 520, W, 560); ctx.set_source_rgb(*rgb("#c9b48a")); ctx.fill()
    for k in range(7):
        rrect(ctx, 60 + k * 145, 620, 90, 120, 6); fs(ctx, "#fff3b0" if gece > 0.5 else "#7fa3b5", 5)
    ctx.rectangle(0, 500, W, 30); ctx.set_source_rgb(*rgb("#8e3b2e")); ctx.fill()
    ctx.set_source_rgb(*rgb(INK)); ctx.rectangle(905, 160, 12, 700); ctx.fill()
    wv = 8 * math.sin(t * 4)
    ctx.move_to(917, 170); ctx.curve_to(980, 150 + wv, 1020, 200 - wv, 1060, 180 + wv); ctx.line_to(1060, 280 + wv)
    ctx.curve_to(1020, 300 - wv, 980, 250 + wv, 917, 270); ctx.close_path(); fs(ctx, "#d62b2b", 5)
    ell(ctx, 975, 222, 20, 20); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    _floor(ctx, PAL["road2"], 1080)
    hatch(ctx, 0, 0, W, H, 0.05)


def bg_kogus(ctx, t):             # koğuş: ranzalar
    ctx.set_source_rgb(*rgb("#cdbf9d")); ctx.paint()
    for x in (60, 760):
        for yy in (420, 760):
            rrect(ctx, x, yy, 280, 60, 8); fs(ctx, "#5d6b3a", 5)
            rrect(ctx, x + 10, yy - 30, 80, 34, 10); fs(ctx, "#f2efe6", 4)
        ctx.set_source_rgb(*rgb("#6b6f73")); ctx.rectangle(x, 300, 14, 900); ctx.fill(); ctx.rectangle(x + 266, 300, 14, 900); ctx.fill()
    _floor(ctx, "#8e7f66", 1200)
    hatch(ctx, 0, 0, W, H, 0.05)


def bg_kantin(ctx, t):            # kantin tezgâhı, çay ocağı
    ctx.set_source_rgb(*rgb(PAL["wall2"])); ctx.paint()
    rrect(ctx, 80, 200, 920, 120, 14); fs(ctx, "#c8553d", 7); text(ctx, "KANTİN", 540, 290, 80, "#fff3b0", INK, 8)
    for k in range(5):
        rrect(ctx, 120 + k * 180, 420, 140, 200, 10); fs(ctx, ("#e0b040", "#4b7fc7", "#5aa05a", "#c74b4b", "#e08a3c")[k], 5)
    rrect(ctx, 0, 1040, W, 120, 0); fs(ctx, "#8a5a3c", 7)
    _floor(ctx, "#a39b8e", 1160)
    hatch(ctx, 0, 0, W, H, 0.05)


def bg_salon(ctx, t, gece=True):  # TV karşısında kanepe
    room_bg(ctx, t)
    if gece:
        ctx.set_source_rgba(0.05, 0.05, 0.2, 0.35); ctx.paint()
    rrect(ctx, 140, 980, 800, 200, 40); fs(ctx, "#7a4a6a", 7)
    rrect(ctx, 100, 940, 120, 240, 40); fs(ctx, "#7a4a6a", 7); rrect(ctx, 860, 940, 120, 240, 40); fs(ctx, "#7a4a6a", 7)
    hatch(ctx, 0, 0, W, H, 0.04)


def bg_mutfak(ctx, t):
    ctx.set_source_rgb(*rgb("#e9dfc7")); ctx.paint()
    for y in range(0, 700, 70):
        for x in range(0, W, 70):
            ctx.rectangle(x + 2, y + 2, 66, 66); ctx.set_source_rgba(0.6, 0.75, 0.8, 0.35 if (x // 70 + y // 70) % 2 else 0.15); ctx.fill()
    rrect(ctx, 0, 960, W, 300, 0); fs(ctx, "#b9875a", 7)
    for k in range(4):
        rrect(ctx, 40 + k * 260, 1000, 220, 220, 10); fs(ctx, "#d6a974", 5)
    rrect(ctx, 650, 220, 330, 240, 14); fs(ctx, "#f2efe6", 6)
    _floor(ctx, "#8a7a66", 1260)
    hatch(ctx, 0, 0, W, H, 0.04)


def bg_sokak(ctx, t, gece=0.0):
    road_scene(ctx, t, gece)


def bg_orman(ctx, t, gece=0.0):
    sky_bg(ctx, gece)
    for k in range(9):
        x = -40 + k * 140; hgt = 520 + (k * 73) % 180
        ctx.set_source_rgb(*rgb("#5a4030")); ctx.rectangle(x + 40, 1100 - hgt + 200, 26, hgt); ctx.fill()
        ell(ctx, x + 53, 1100 - hgt + 200, 120, 160); fs(ctx, ("#6f8a4a", "#7c8f52", "#5e7a40")[k % 3], 5)
    _floor(ctx, "#7c7a4a", 1100)
    if gece:
        ctx.set_source_rgba(0.05, 0.07, 0.2, 0.4 * gece); ctx.paint()
    hatch(ctx, 0, 0, W, H, 0.05)


def bg_ofis(ctx, t):
    ctx.set_source_rgb(*rgb("#d8d2c0")); ctx.paint()
    rrect(ctx, 600, 180, 380, 300, 10); fs(ctx, "#9fd3ec", 7)
    ctx.set_source_rgb(*rgb(INK)); ctx.rectangle(785, 180, 10, 300); ctx.fill()
    rrect(ctx, 60, 1000, 960, 70, 10); fs(ctx, "#8a5a3c", 7)
    rrect(ctx, 120, 880, 200, 130, 10); fs(ctx, "#2f3640", 6)
    _floor(ctx, "#7a7468", 1250)
    hatch(ctx, 0, 0, W, H, 0.04)


def bg_restoran(ctx, t):
    ctx.set_source_rgb(*rgb("#7a3a2e")); ctx.paint()
    for x in range(0, W, 90):
        ctx.rectangle(x, 0, 45, 1100); ctx.set_source_rgba(1, 0.85, 0.6, 0.08); ctx.fill()
    for x in (200, 540, 880):
        ell(ctx, x, 180, 70, 40); fs(ctx, "#ffd27a", 5)
        g = cairo.RadialGradient(x, 200, 10, x, 200, 400); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.3); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
        ctx.set_source(g); ctx.paint()
    rrect(ctx, 80, 1040, 920, 60, 12); fs(ctx, "#f2efe6", 6)
    _floor(ctx, "#4a2a20", 1250)
    hatch(ctx, 0, 0, W, H, 0.05)


def bg_dugun(ctx, t):             # düğün salonu, ışık zinciri
    ctx.set_source_rgb(*rgb("#5b2f4f")); ctx.paint()
    for k in range(14):
        x = 40 + k * 76; y = 160 + 40 * math.sin(k * 0.7)
        ell(ctx, x, y, 14, 14); ctx.set_source_rgba(1, 0.85, 0.3, 0.7 + 0.3 * math.sin(t * 6 + k)); ctx.fill()
    rrect(ctx, 200, 260, 680, 110, 20); fs(ctx, "#f2d06b", 6); text(ctx, "MUTLULUKLAR", 540, 340, 64, "#7a2a4a", None)
    _floor(ctx, "#c9a77a", 1150)
    for k in range(0, W, 120):
        ctx.rectangle(k, 1150, 60, 770); ctx.set_source_rgba(0.4, 0.25, 0.15, 0.15); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def bg_bar(ctx, t):
    ctx.set_source_rgb(*rgb("#1f1a2e")); ctx.paint()
    for k in range(6):
        ell(ctx, 120 + k * 170, 400, 40, 100); fs(ctx, ("#c74b4b", "#4b7fc7", "#5aa05a", "#e0b040", "#9b5ac7", "#e08a3c")[k], 5)
    ctx.set_source_rgba(1, 0.3, 0.6, 0.12 + 0.06 * math.sin(t * 5)); ctx.paint()
    rrect(ctx, 0, 1000, W, 140, 0); fs(ctx, "#5a3a2a", 7)
    _floor(ctx, "#2a2230", 1140)
    hatch(ctx, 0, 0, W, H, 0.05)


def bg_sinif(ctx, t):
    ctx.set_source_rgb(*rgb("#dccfb0")); ctx.paint()
    rrect(ctx, 120, 180, 840, 380, 12); fs(ctx, "#2f4a3a", 9)
    for k in range(3):
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(5); ctx.move_to(200, 280 + k * 90); ctx.line_to(600 + k * 80, 280 + k * 90); ctx.stroke()
    _floor(ctx, "#9a7a56", 1220)
    hatch(ctx, 0, 0, W, H, 0.05)


def bg_kamp(ctx, t, gece=0.8):
    bg_orman(ctx, t, gece)
    ctx.move_to(120, 1180); ctx.line_to(330, 820); ctx.line_to(540, 1180); ctx.close_path(); fs(ctx, "#d9a441", 7)
    ctx.move_to(330, 820); ctx.line_to(300, 1180); ctx.line_to(360, 1180); ctx.close_path(); fs(ctx, "#3a2a20", 4)


def bg_set(ctx, t):               # film seti: ışık, kamera, klaket
    bg_orman(ctx, t, 0.0)
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(10)
    ctx.move_to(90, 1180); ctx.line_to(140, 700); ctx.line_to(190, 1180); ctx.stroke()
    rrect(ctx, 80, 620, 130, 100, 12); fs(ctx, "#2f3640", 6)
    ctx.set_source_rgba(1, 1, 0.8, 0.15); ctx.move_to(210, 650); ctx.line_to(700, 500); ctx.line_to(700, 1100); ctx.close_path(); ctx.fill()


def bg_studyo_tv(ctx, t):         # TV haber stüdyosu
    ctx.set_source_rgb(*rgb("#1d2d4a")); ctx.paint()
    for k in range(8):
        ctx.rectangle(k * 140, 0, 70, 1100); ctx.set_source_rgba(0.3, 0.6, 1, 0.08); ctx.fill()
    rrect(ctx, 600, 200, 400, 240, 12); fs(ctx, "#0b1530", 7); text(ctx, "SON DAKİKA", 800, 340, 48, "#ff4b4b", None)
    rrect(ctx, 80, 1020, 920, 140, 20); fs(ctx, "#c8d4e8", 7)
    _floor(ctx, "#111a2c", 1160)


def bg_harita(ctx, t):
    map_bg(ctx, t)


def bg_studyo(ctx, t):
    studio(ctx, t, 0.4)


def bg_pizza(ctx, t):
    ctx.set_source_rgb(*rgb("#e9d3a8")); ctx.paint()
    rrect(ctx, 100, 200, 880, 130, 14); fs(ctx, "#2f6b3a", 7); text(ctx, "PİZZA", 540, 295, 88, "#fff3b0", INK, 8)
    ell(ctx, 260, 640, 160, 130); fs(ctx, "#a8553e", 8); ell(ctx, 260, 660, 90, 60); fs(ctx, "#ff8a3d", 4)
    rrect(ctx, 0, 1020, W, 140, 0); fs(ctx, "#8a5a3c", 7)
    _floor(ctx, "#c4b49a", 1160)
    hatch(ctx, 0, 0, W, H, 0.04)


def bg_araba(ctx, t, gece=0.0):   # araba içi: ön cam, direksiyon
    sky_bg(ctx, gece)
    off = (t * 600) % 400
    for j in range(4):
        ell(ctx, 1200 - off - j * 400, 760, 130, 160); fs(ctx, PAL["tree"], 5)
    ctx.set_source_rgb(*rgb(PAL["road"])); ctx.rectangle(0, 860, W, 300); ctx.fill()
    ctx.set_source_rgb(*rgb("#2f2a2a")); ctx.rectangle(0, 0, W, 180); ctx.fill(); ctx.rectangle(0, 1150, W, 770); ctx.fill()
    ctx.rectangle(0, 0, 60, 1200); ctx.fill(); ctx.rectangle(W - 60, 0, 60, 1200); ctx.fill()
    if gece:
        ctx.set_source_rgba(0.05, 0.07, 0.2, 0.45 * gece); ctx.paint()


BG = {"sahne": bg_sahne, "kisla": bg_kisla, "kisla_gece": lambda c, t: bg_kisla(c, t, 0.9), "kogus": bg_kogus,
      "kantin": bg_kantin, "salon": bg_salon, "salon_gun": lambda c, t: bg_salon(c, t, False), "mutfak": bg_mutfak,
      "oda": room_bg, "sokak": bg_sokak, "sokak_gece": lambda c, t: bg_sokak(c, t, 0.9), "orman": bg_orman,
      "orman_gece": lambda c, t: bg_orman(c, t, 0.85), "ofis": bg_ofis, "restoran": bg_restoran, "dugun": bg_dugun,
      "bar": bg_bar, "sinif": bg_sinif, "kamp": bg_kamp, "set": bg_set, "tv": bg_studyo_tv, "harita": bg_harita,
      "studyo": bg_studyo, "pizza": bg_pizza, "araba": bg_araba, "araba_gece": lambda c, t: bg_araba(c, t, 0.9),
      "duz_kirmizi": lambda c, t: bg_flat(c, "#c8553d"), "duz_lacivert": lambda c, t: bg_flat(c, "#33415c"),
      "duz_sari": lambda c, t: bg_flat(c, "#d9a441")}


# ------------------------------------------------------------------ nesneler
def p_mikrofon(c, x, y, s, t):
    c.set_source_rgb(*rgb(INK)); c.set_line_width(10 * s); c.move_to(x, y); c.line_to(x, y + 500 * s); c.stroke()
    ell(c, x, y - 20 * s, 34 * s, 44 * s); fs(c, "#5a5a5a", 5)


def p_cay(c, x, y, s, t):
    c.move_to(x - 30 * s, y - 70 * s); c.line_to(x + 30 * s, y - 70 * s); c.curve_to(x + 22 * s, y - 20 * s, x + 30 * s, y, x + 20 * s, y)
    c.line_to(x - 20 * s, y); c.curve_to(x - 30 * s, y, x - 22 * s, y - 20 * s, x - 30 * s, y - 70 * s); c.close_path(); fs(c, "#b8452a", 5)
    for k in range(2):
        c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(4)
        c.move_to(x - 10 + k * 20, y - 90 * s); c.curve_to(x + 10 * math.sin(t * 4 + k), y - 120 * s, x - 10, y - 140 * s, x + 5, y - 170 * s); c.stroke()


def p_pogaca(c, x, y, s, t):
    for k in range(2):
        ell(c, x + k * 70 * s, y, 50 * s, 32 * s); fs(c, "#e6b25c", 5)
        ell(c, x + k * 70 * s - 10, y - 12 * s, 14 * s, 6 * s); c.set_source_rgba(1, 1, 1, 0.5); c.fill()


def p_tv(c, x, y, s, t):
    rrect(c, x - 200 * s, y - 130 * s, 400 * s, 260 * s, 14 * s); fs(c, "#1d1d22", 7)
    c.rectangle(x - 180 * s, y - 112 * s, 360 * s, 224 * s)
    c.set_source_rgba(0.4 + 0.3 * math.sin(t * 7), 0.6, 0.9, 1); c.fill()
    c.set_source_rgb(*rgb(INK)); c.rectangle(x - 20 * s, y + 130 * s, 40 * s, 60 * s); c.fill()


def p_tepsi(c, x, y, s, t):
    ell(c, x, y, 170 * s, 40 * s); fs(c, "#c9a227", 6)
    for k, col in enumerate(("#c97a2a", "#e8d4a8", "#7a4a2a")):
        rrect(c, x - 120 * s + k * 85 * s, y - 110 * s, 60 * s, 100 * s, 10 * s); fs(c, col, 4)
    for k in range(3):
        ell(c, x - 90 * s + k * 70 * s, y - 15 * s, 26 * s, 14 * s); fs(c, "#b57a3c", 3)


def p_telefon(c, x, y, s, t):
    rrect(c, x - 60 * s, y - 110 * s, 120 * s, 220 * s, 18 * s); fs(c, "#1d1d22", 6)
    rrect(c, x - 50 * s, y - 96 * s, 100 * s, 180 * s, 8 * s); c.set_source_rgb(*rgb("#9fd3ec")); c.fill()


def p_silah(c, x, y, s, t):       # dizi setinde plastik tüfek (sahne aksesuarı)
    rrect(c, x - 150 * s, y - 18 * s, 300 * s, 36 * s, 8 * s); fs(c, "#3a3a3a", 5)
    rrect(c, x + 40 * s, y + 10 * s, 30 * s, 70 * s, 6 * s); fs(c, "#5a3a20", 4)
    rrect(c, x - 200 * s, y - 10 * s, 60 * s, 40 * s, 6 * s); fs(c, "#5a3a20", 4)


def p_helikopter(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(0.15 * math.sin(t * 2))
    ell(c, 0, 0, 160, 80); fs(c, "#5d6b3a", 6); rrect(c, 120, -15, 220, 30, 10); fs(c, "#5d6b3a", 5)
    ell(c, -60, -10, 50, 40); fs(c, "#9fd3ec", 4)
    w = 260 * abs(math.cos(t * 30)); c.set_source_rgb(*rgb(INK)); c.rectangle(-w, -100, 2 * w, 10); c.fill()
    c.restore()


def p_pizza(c, x, y, s, t):
    ell(c, x, y, 150 * s, 150 * s); fs(c, "#e6b25c", 6); ell(c, x, y, 125 * s, 125 * s); fs(c, "#d9552e", 3)
    for k in range(6):
        a = k * 1.05
        ell(c, x + 70 * s * math.cos(a), y + 70 * s * math.sin(a), 18 * s, 18 * s); fs(c, "#8c2f2f", 3)


def p_kutu(c, x, y, s, t):
    rrect(c, x - 140 * s, y - 30 * s, 280 * s, 60 * s, 6 * s); fs(c, "#d8b98a", 6)
    text(c, "PİZZA", x, y + 15 * s, 34 * s, "#c8553d", None)


def p_cadir(c, x, y, s, t):
    c.move_to(x - 200 * s, y); c.line_to(x, y - 330 * s); c.line_to(x + 200 * s, y); c.close_path(); fs(c, "#d9a441", 7)


def p_ates(c, x, y, s, t):
    for k in range(3):
        c.move_to(x - 60 * s + k * 10, y); c.line_to(x + 60 * s - k * 10, y); c.set_source_rgb(*rgb("#5a3a20")); c.set_line_width(20 * s); c.stroke()
    for k, col in enumerate(("#ff6b2b", "#ffb03b", "#fff3b0")):
        hh = (130 - k * 35) * s * (1 + 0.15 * math.sin(t * 12 + k))
        c.move_to(x - (60 - k * 15) * s, y); c.curve_to(x - 40 * s, y - hh * 0.6, x, y - hh, x, y - hh)
        c.curve_to(x, y - hh, x + 40 * s, y - hh * 0.6, x + (60 - k * 15) * s, y); c.close_path(); c.set_source_rgb(*rgb(col)); c.fill()


def p_saat(c, x, y, s, t):
    clock(c, x, y, 80 * s, (t * 0.5) % 12, (t * 12) % 60)


def p_masa(c, x, y, s, t):
    rrect(c, x - 260 * s, y - 20 * s, 520 * s, 40 * s, 8 * s); fs(c, "#8a5a3c", 6)
    for sg in (-1, 1):
        c.set_source_rgb(*rgb(INK)); c.rectangle(x + sg * 220 * s - 8, y + 20 * s, 16 * s, 220 * s); c.fill()


def p_yemek(c, x, y, s, t):
    ell(c, x, y, 110 * s, 34 * s); fs(c, "#f2efe6", 5)
    for k in range(5):
        ell(c, x - 60 * s + k * 30 * s, y - 14 * s, 22 * s, 14 * s); fs(c, ("#8c4a2a", "#5aa05a", "#d9552e", "#e6b25c", "#8c4a2a")[k], 3)


def p_bavul(c, x, y, s, t):
    rrect(c, x - 90 * s, y - 130 * s, 180 * s, 260 * s, 18 * s); fs(c, "#c8553d", 6)
    c.set_source_rgb(*rgb(INK)); c.set_line_width(8 * s); c.move_to(x - 30 * s, y - 130 * s); c.line_to(x - 30 * s, y - 170 * s)
    c.line_to(x + 30 * s, y - 170 * s); c.line_to(x + 30 * s, y - 130 * s); c.stroke()


def p_bardak(c, x, y, s, t):
    c.move_to(x - 30 * s, y - 90 * s); c.line_to(x + 30 * s, y - 90 * s); c.line_to(x + 22 * s, y); c.line_to(x - 22 * s, y); c.close_path(); fs(c, "#f2c94c", 5)
    ell(c, x, y - 90 * s, 30 * s, 10 * s); fs(c, "#fffbe6", 3)


def p_para(c, x, y, s, t):
    for k in range(3):
        rrect(c, x - 90 * s + k * 12, y - 40 * s - k * 14, 180 * s, 80 * s, 8 * s); fs(c, "#7fb069", 5)
        text(c, "₺", x + k * 12, y - k * 14 + 16 * s, 46 * s, "#2f5a2a", None)


def p_kurdele(c, x, y, s, t):
    for sg in (-1, 1):
        c.move_to(x, y); c.curve_to(x + sg * 60 * s, y - 60 * s, x + sg * 100 * s, y + 10 * s, x, y); fs(c, "#e8435f", 5)
    ell(c, x, y, 16 * s, 16 * s); fs(c, "#c8233f", 4)


def p_kamera(c, x, y, s, t):
    rrect(c, x - 110 * s, y - 70 * s, 220 * s, 140 * s, 14 * s); fs(c, "#2f3640", 6)
    ell(c, x + 130 * s, y, 50 * s, 50 * s); fs(c, "#1d1d22", 5)
    ell(c, x - 70 * s, y - 50 * s, 12 * s, 12 * s); c.set_source_rgb(1, 0.2, 0.2); c.fill()


def p_davul(c, x, y, s, t):
    ell(c, x, y, 110 * s, 110 * s); fs(c, "#c8553d", 7); ell(c, x, y, 80 * s, 80 * s); fs(c, "#f2e6c6", 4)
    a = math.sin(t * 14) * 0.5
    c.set_source_rgb(*rgb("#5a3a20")); c.set_line_width(12 * s); c.move_to(x + 60 * s, y - 120 * s); c.line_to(x + 60 * s + 100 * s * math.cos(a), y - 120 * s - 100 * s * math.sin(a)); c.stroke()


def p_mendil(c, x, y, s, t):
    w = 20 * math.sin(t * 10)
    c.move_to(x, y); c.curve_to(x + 40 * s, y - 40 * s + w, x + 80 * s, y - 20 * s - w, x + 110 * s, y - 50 * s + w)
    c.line_to(x + 90 * s, y + 10 * s); c.curve_to(x + 60 * s, y + 30 * s, x + 30 * s, y + 10 * s, x, y + 20 * s); c.close_path(); fs(c, "#e8435f", 4)


def p_dikiz(c, x, y, s, t):
    rrect(c, x - 140 * s, y - 40 * s, 280 * s, 80 * s, 16 * s); fs(c, "#2f2a2a", 6)
    rrect(c, x - 125 * s, y - 28 * s, 250 * s, 56 * s, 10 * s); c.set_source_rgb(*rgb("#9fb3c0")); c.fill()


def p_direksiyon(c, x, y, s, t):
    c.save(); c.translate(x, y); c.rotate(0.2 * math.sin(t * 1.5))
    c.arc(0, 0, 170 * s, 0, 2 * math.pi); c.set_source_rgb(*rgb(INK)); c.set_line_width(34 * s); c.stroke()
    c.move_to(-170 * s, 0); c.line_to(170 * s, 0); c.set_line_width(26 * s); c.stroke(); c.restore()


def p_kalp(c, x, y, s, t):
    heart(c, x, y + 10 * math.sin(t * 5), 40 * s)


def p_tabela(c, x, y, s, t, yazi=""):
    rrect(c, x - 220 * s, y - 60 * s, 440 * s, 120 * s, 14 * s); fs(c, "#f6ecd6", 6)


def p_otomobil(c, x, y, s, t, ters=False, col="#c8553d"):
    c.save(); c.translate(x, y); c.scale(s, -s if ters else s)
    c.move_to(-230, 0); c.line_to(-230, -70); c.curve_to(-200, -90, -150, -95, -120, -100); c.line_to(-70, -170)
    c.line_to(90, -170); c.line_to(150, -100); c.curve_to(200, -95, 230, -80, 235, -50); c.line_to(235, 0); c.close_path(); fs(c, col, 7)
    c.move_to(-55, -155); c.line_to(-5, -155); c.line_to(-5, -105); c.line_to(-100, -105); c.close_path(); fs(c, "#9fd3ec", 4)
    c.move_to(15, -155); c.line_to(80, -155); c.line_to(125, -105); c.line_to(15, -105); c.close_path(); fs(c, "#9fd3ec", 4)
    for wx in (-140, 140):
        ell(c, wx, 0, 48, 48); fs(c, "#2b2420", 5); ell(c, wx, 0, 20, 20); fs(c, "#bdbdbd", 3)
    c.restore()


def p_otobus(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -380, -260, 760, 260, 30); fs(c, "#e8e2d0", 7)
    c.rectangle(-380, -110, 760, 34); c.set_source_rgb(*rgb("#c8553d")); c.fill()
    for k in range(6):
        rrect(c, -350 + k * 118, -230, 96, 100, 10); fs(c, "#9fd3ec", 4)
    for wx in (-240, 240):
        ell(c, wx, 0, 56, 56); fs(c, "#2b2420", 5); ell(c, wx, 0, 22, 22); fs(c, "#bdbdbd", 3)
    c.restore()


def p_havuz(c, x, y, s, t):
    ell(c, x, y, 380 * s, 90 * s); fs(c, "#7fd0e8", 7)
    for k in range(3):
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(5)
        c.move_to(x - 200 * s + k * 120 * s, y + 10 * math.sin(t * 3 + k)); c.line_to(x - 140 * s + k * 120 * s, y + 10 * math.sin(t * 3 + k)); c.stroke()


P = {"otobus": p_otobus, "havuz": p_havuz, "otomobil": p_otomobil, "otomobil_ters": lambda c, x, y, s, t: p_otomobil(c, x, y, s, t, True),
     "otomobil_mavi": lambda c, x, y, s, t: p_otomobil(c, x, y, s, t, col="#4b7fc7"), "mikrofon": p_mikrofon, "cay": p_cay, "pogaca": p_pogaca, "tv": p_tv, "tepsi": p_tepsi, "telefon": p_telefon,
     "silah": p_silah, "helikopter": p_helikopter, "pizza": p_pizza, "kutu": p_kutu, "cadir": p_cadir, "ates": p_ates,
     "saat": p_saat, "masa": p_masa, "yemek": p_yemek, "bavul": p_bavul, "bardak": p_bardak, "para": p_para,
     "kurdele": p_kurdele, "kamera": p_kamera, "davul": p_davul, "mendil": p_mendil, "dikiz": p_dikiz,
     "direksiyon": p_direksiyon, "kalp": p_kalp, "ucak": lambda c, x, y, s, t: plane(c, x, y, s),
     "kamyon": lambda c, x, y, s, t: truck(c, x, y, s, t), "portakal": lambda c, x, y, s, t: orange(c, x, y, 40 * s)}


# ------------------------------------------------------------------ efektler
def efekt(c, fx, t, t0, cx=540, cy=640):
    d = t - t0
    if fx == "yildiz":
        for a in range(5):
            aa = t * 4 + a * 1.25
            text(c, "*", cx + math.cos(aa) * 110, cy + math.sin(aa) * 35, 56, "#ffd23f", INK, 4)
    elif fx == "kalp":
        for k in range(5):
            heart(c, 200 + k * 170, 700 - ((d * 120 + k * 60) % 300), 30)
    elif fx == "ter":
        for k in range(3):
            yy = cy - 40 + ((d * 300 + k * 70) % 200)
            ell(c, cx + 120 + k * 30, yy, 12, 18); c.set_source_rgba(0.5, 0.75, 1, 0.9); c.fill()
    elif fx == "unlem":
        u = back_out(min(1, d / 0.3))
        c.save(); c.translate(cx + 180, cy - 160); c.scale(u, u); text(c, "!", 0, 0, 160, "#e8433f", INK, 10); c.restore()
    elif fx == "zz":
        zz(c, cx + 140, cy - 120, t)
    elif fx == "para":
        for k in range(6):
            yy = ((d * 260 + k * 150) % 900) + 200
            rrect(c, 80 + k * 160, yy, 110, 54, 8); fs(c, "#7fb069", 4)
    elif fx == "ofke":
        for k in range(3):
            a = t * 3 + k * 2.1
            text(c, "#", cx + 150 * math.cos(a), cy - 180 + 30 * math.sin(a), 70, "#e8433f", INK, 5)
    elif fx == "notalar":
        for k in range(4):
            yy = cy - ((d * 160 + k * 90) % 360)
            text(c, "♪", cx - 200 + k * 130, yy, 70, "#ffd23f", INK, 5)


def _yazi_boy(s):
    return max(40, min(92, int(1350 / max(8, len(s)))))


# ------------------------------------------------------------------ bölüm kurucu
def bolum(ep, vuruslar, hook, son_soru=None):
    vs = sorted(vuruslar, key=lambda v: v["t"])
    sc = []
    for i, v in enumerate(vs):
        t_end = vs[i + 1]["t"] if i + 1 < len(vs) else ep.end
        sc.append((max(0.0, v["t"] - 0.05), _sahne(ep, v, t_end, i == len(vs) - 1, son_soru)))
    return make_frame(ep, sc, hook)


def _sahne(ep, v, t_end, son, son_soru):
    t0 = v["t"]

    def fn(ctx, t, ep_):
        dur = max(0.5, t_end - t0)
        z = v.get("zoom", 1.0) * (1 + 0.035 * min(1, (t - t0) / dur))
        z *= 1 + 0.06 * max(0, 1 - (t - t0) / 0.35)
        cx, cy = v.get("cx", 540), v.get("cy", 960)
        sh = v.get("shake", 0)
        ctx.save()
        ctx.translate(540 + sh * math.sin(t * 37), 960 + sh * math.cos(t * 29)); ctx.scale(z, z); ctx.translate(-cx, -cy)
        BG[v.get("bg", "sahne")](ctx, t)
        for (nm, x, y, s) in v.get("arka", []):
            P[nm](ctx, x, y, s, t)
        sp = v.get("sp", 0)
        for i, (x, s, k) in enumerate(v.get("cast", [])):
            k = dict(k); k["_t0"] = t0
            y = k.pop("y", GROUND)
            m = ep.M(t) if (sp == i or (isinstance(sp, (list, tuple)) and i in sp)) else 0.0
            kisi(ctx, x, y, s, t, m, k)
        for (nm, x, y, s) in v.get("prop", []):
            P[nm](ctx, x, y, s, t)
        if v.get("fx"):
            fxx, fxy = v.get("fx_xy", (540, 640))
            efekt(ctx, v["fx"], t, t0, fxx, fxy)
        ctx.restore()
        vignette(ctx)
        y_y = v.get("yazi_y", 440)
        if v.get("yazi"):
            s_, col = v["yazi"]
            t1 = t0 + v["yazi2"][0] if v.get("yazi2") else 1e9
            if t < t1:
                pop_text(ctx, t, t0 + 0.08, s_, 540, y_y, _yazi_boy(s_), col)
        if v.get("yazi2") and t >= t0 + v["yazi2"][0]:
            d2, s2, c2 = v["yazi2"]
            pop_text(ctx, t, t0 + d2, s2, 540, y_y, _yazi_boy(s2), c2)
        if v.get("balon") and t >= t0 + v.get("balon_gec", 0.2):
            s_, bx, by, tail = v["balon"]
            w = max(300, min(900, 26 * len(s_) + 80))
            bubble(ctx, bx, by, w, 120, tail)
            text(ctx, s_, bx, by + 18, min(46, int((w - 60) / max(1, len(s_)) * 1.8)), INK, None)
        if son and son_soru and t > ep.end - 2.2:
            text(ctx, son_soru, 540, 1700, 38, "#ffd23f", INK, 7)
    return fn
