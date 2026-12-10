import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *

D = "/home/claude/aday8/7333617014117846304"
FIX = {"Barlar": "Barolar", "Arkadaşımızı": "Arkadaşımız", "ola": "", "geçi": "geçe", "9": "9:59'u", ".59": ""}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 50.38, FIX)
HOOK = ("Görür görmez âşık oldu…", "AMA KIZ YARIN UMREDE!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
HOST = {0, 2, 4, 20, 22, 23, 29, 30}
WIFE = {1, 6}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else ("W" if i in WIFE else "M")) for i, s in enumerate(segs)]
SEG = [s["w"][0][0] for s in segs]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MW = lambda t: ep.M(t) if who(t) == "W" else 0.0
MM = lambda t: ep.M(t) if who(t) == "M" else 0.0
def host(ctx, x, y, s, t, m, look=(0, 0), smile=0.7, laugh=False, note=False):
    legs(ctx, x, y + 300 * s, s, "#2b2b30")
    body(ctx, x, y + 70 * s, s, "#f4f1ea")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.move_to(-12, 0); ctx.line_to(12, 0); ctx.line_to(20, 170); ctx.line_to(0, 195); ctx.line_to(-20, 170); ctx.close_path()
    ctx.set_source_rgb(*rgb("#1c1c1c")); ctx.fill(); ctx.restore()
    head(ctx, x, y - 30 * s, s, "#e2a97f", m, look, beard=True, smile=smile, closed=laugh)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s); ctx.set_source_rgb(*rgb("#1a1310"))
    for k in range(8):
        a = math.pi * (1.08 + k * 0.12); ell(ctx, math.cos(a) * 80, math.sin(a) * 90 - 16, 30, 30); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(x + 120 * s, y + 10 * s); ctx.scale(s, s); ctx.rotate(-0.35)
    rrect(ctx, -12, -10, 24, 110, 8); fs(ctx, "#222222", 4); ell(ctx, 0, -20, 24, 28); fs(ctx, "#555555", 4); ctx.restore()
    if note:   # not defteri + kalem
        ctx.save(); ctx.translate(x - 130 * s, y + 120 * s); ctx.scale(s, s); ctx.rotate(0.15)
        rrect(ctx, -70, -90, 140, 180, 10); fs(ctx, PAL["cream"], 5)
        for k in range(5):
            ctx.rectangle(-50, -60 + k * 30, 100 * (0.5 + 0.5 * ((k * 7) % 3) / 2), 6); ctx.set_source_rgba(0.2, 0.2, 0.4, 0.6); ctx.fill()
        ctx.rotate(-0.6 + 0.15 * math.sin(t * 14)); rrect(ctx, 10, -10, 120, 16, 6); fs(ctx, PAL["mustard"], 4)
        ctx.restore()


def heart(ctx, x, y, r, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(r / 20, r / 20)
    ctx.move_to(0, 18); ctx.curve_to(-30, -4, -18, -28, 0, -10); ctx.curve_to(18, -28, 30, -4, 0, 18)
    ctx.set_source_rgba(0.88, 0.25, 0.3, a); ctx.fill_preserve(); ctx.set_source_rgba(0.14, 0.1, 0.09, a); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def audience(ctx, t, laugh=0.0):
    for i in range(7):
        x = 80 + i * 155; bob = laugh * abs(math.sin(t * 9 + i)) * 18
        ell(ctx, x, 1800 - bob, 70, 90); ctx.set_source_rgb(*rgb(["#3a2a22", "#2a2f3a", "#4a3022", "#2f2a2a"][i % 4])); ctx.fill()




# ------------------------------------------------------------------ karakterler
def groom(ctx, x, y, s, t, m, look=(0, 0), smile=0.3, wide=1.0, sleepy=0.0, angry=0.0, hearts=0.0, bag=False, glass=False):
    """Avukat koca: kısa saç, sakal, beyaz tişört."""
    legs(ctx, x, y + 300 * s, s, "#2e3440")
    body(ctx, x, y + 70 * s, s, "#efefe8")
    head(ctx, x, y - 30 * s, s, "#e6b08a", m, look, hair="short", beard=True, smile=smile, wide=wide, sleepy=sleepy, angry=angry)
    if bag:   # sırt çantası askısı + valiz
        ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
        for sg in (-1, 1):
            ctx.rectangle(sg * 70 - 10, 10, 20, 200); ctx.set_source_rgb(*rgb(PAL["red"])); ctx.fill()
        ctx.restore()
        ctx.save(); ctx.translate(x + 200 * s, y + 380 * s); ctx.scale(s, s)
        rrect(ctx, -70, -110, 140, 200, 18); fs(ctx, PAL["mustard"], 6)
        rrect(ctx, -30, -150, 60, 44, 10); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(8); ctx.stroke()
        for wx in (-40, 40):
            ell(ctx, wx, 100, 14, 14); fs(ctx, "#2b2420", 3)
        ctx.restore()
    if glass:  # bira bardağı
        gx, gy = x + 150 * s, y + 160 * s + 6 * s * math.sin(t * 3)
        ctx.save(); ctx.translate(gx, gy); ctx.scale(s, s); ctx.rotate(0.15 * math.sin(t * 2))
        rrect(ctx, -45, -90, 90, 170, 14); fs(ctx, "#e8b23a", 6)
        ell(ctx, 0, -95, 52, 28); fs(ctx, "#fbf6e9", 5)
        rrect(ctx, 40, -50, 40, 90, 18); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(8); ctx.stroke()
        ctx.restore()
        ell(ctx, gx - 10 * s, gy + 20 * s, 28 * s, 28 * s); fs(ctx, "#e6b08a", 5)
    if hearts > 0:
        for k in range(4):
            ph = (t * 0.9 + k / 4) % 1
            heart(ctx, x + (k - 1.5) * 80 * s + 20 * math.sin(t * 3 + k), y - 170 * s - ph * 260 * s, 26 * s * hearts, 1 - ph)


def bride(ctx, x, y, s, t, m, look=(0, 0), smile=0.5, glow=False):
    """Ünzile: avukat stajyer, uzun koyu saç, bordo ceket."""
    if glow:
        g = cairo.RadialGradient(x, y + 100 * s, 20, x, y + 100 * s, 520 * s)
        g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.85); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
        ctx.set_source(g); ctx.paint()
    ell(ctx, x, y + 10 * s, 118 * s, 175 * s); ctx.set_source_rgb(*rgb("#3b2419")); ctx.fill()
    legs(ctx, x, y + 300 * s, s, "#2b2b30", shoes="#5a1f24")
    body(ctx, x, y + 70 * s, s, "#8c2f3a")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.move_to(-30, 0); ctx.line_to(0, 70); ctx.line_to(30, 0); ctx.close_path(); fs(ctx, "#f6ecd6", 4)
    ctx.restore()
    head(ctx, x, y - 30 * s, s, "#f0c6a4", m, look, blush=True, smile=smile)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.move_to(-95, -10); ctx.curve_to(-100, -140, 100, -140, 95, -10); ctx.curve_to(30, -90, -50, -80, -95, -10)
    ctx.set_source_rgb(*rgb("#3b2419")); ctx.fill(); ctx.restore()


def chief(ctx, x, y, s, t, m, wave=0.0):
    """Baro başkanı: gri saç, bıyık, lacivert takım, kırmızı kravat."""
    legs(ctx, x, y + 300 * s, s, "#232a3a")
    body(ctx, x, y + 70 * s, s, "#2f3b57")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.move_to(-30, 0); ctx.line_to(0, 60); ctx.line_to(30, 0); ctx.close_path(); fs(ctx, "#ffffff", 4)
    ctx.move_to(-10, 10); ctx.line_to(10, 10); ctx.line_to(16, 120); ctx.line_to(0, 140); ctx.line_to(-16, 120); ctx.close_path(); fs(ctx, PAL["red"], 3)
    ctx.restore()
    head(ctx, x, y - 30 * s, s, "#e2a97f", m, (0.4, 0), moustache=True, smile=0.8)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    for sg in (-1, 1):
        ell(ctx, sg * 80, -30, 26, 42); ctx.set_source_rgb(*rgb("#c9c4bb")); ctx.fill()
    ctx.restore()
    if wave > 0:
        a = math.sin(t * 9) * 0.3
        arm(ctx, x + 120 * s, y + 90 * s, x + (220 + 30 * a) * s, y - 40 * s, s, "#2f3b57", "#e2a97f")


def plane(ctx, x, y, s, rot=0.0, label=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(rot)
    rrect(ctx, -170, -34, 340, 68, 34); fs(ctx, "#f4f1ea", 6)
    ctx.move_to(-20, 0); ctx.line_to(-90, 130); ctx.line_to(-40, 130); ctx.line_to(60, 0); ctx.close_path(); fs(ctx, PAL["teal"], 5)
    ctx.move_to(-20, 0); ctx.line_to(-90, -130); ctx.line_to(-40, -130); ctx.line_to(60, 0); ctx.close_path(); fs(ctx, PAL["teal"], 5)
    ctx.move_to(-150, 0); ctx.line_to(-200, -80); ctx.line_to(-160, -80); ctx.line_to(-110, 0); ctx.close_path(); fs(ctx, PAL["red"], 5)
    for k in range(5):
        ell(ctx, 30 + k * 26, -6, 8, 9); fs(ctx, "#9fc7d6", 3)
    ctx.restore()
    if label:
        text(ctx, label, x, y + 120 * s, 44, "#ffffff", INK, 8)


def boarding(ctx, x, y, s, t, t0, dest, when, rot=-0.05, torn=0.0):
    """Uçak bileti; torn>0 ise ikiye yırtılır."""
    u = back_out(min(1, max(0, (t - t0) / 0.3)))
    if u <= 0:
        return
    for half in ((0,) if torn <= 0 else (-1, 1)):
        ctx.save(); ctx.translate(x + half * 120 * torn, y + abs(half) * 80 * torn); ctx.scale(s * u, s * u)
        ctx.rotate(rot + half * 0.35 * torn)
        if torn > 0:
            ctx.rectangle(-400 if half < 0 else 0, -200, 400, 400); ctx.clip()
        rrect(ctx, -380, -150, 760, 300, 26); fs(ctx, PAL["cream"], 7)
        ctx.rectangle(-380, -150, 760, 80); ctx.set_source_rgb(*rgb(PAL["navy"])); ctx.fill()
        text(ctx, "✈ BİNİŞ KARTI", 0, -95, 40, "#ffffff", None)
        text(ctx, dest, -40, 10, 84, PAL["red"], None)
        text(ctx, when, -40, 100, 40, INK, None)
        for k in range(8):
            ctx.rectangle(250, -55 + k * 22, 90, 10); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
        ctx.restore()


def map_bg(ctx, t):
    bg_flat(ctx, "#bfd8d2")
    ctx.set_source_rgb(*rgb("#e8d9b0"))
    for cx, cy, rx, ry in ((300, 700, 420, 300), (760, 520, 360, 260), (650, 1050, 420, 260), (260, 1200, 220, 160)):
        ell(ctx, cx, cy, rx, ry); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.06)


def pin(ctx, x, y, lab, t, t0):
    u = back_out(min(1, max(0, (t - t0) / 0.3)))
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
    ctx.move_to(0, 0); ctx.curve_to(-60, -70, -50, -130, 0, -130); ctx.curve_to(50, -130, 60, -70, 0, 0); fs(ctx, PAL["red"], 5)
    ell(ctx, 0, -95, 18, 18); fs(ctx, "#ffffff", 3)
    ctx.restore()
    text(ctx, lab, x, y + 60, 46, "#ffffff", INK, 8)


def hall_bg(ctx, t):
    """Baro yemeği salonu: avize, uzun masa, pankart."""
    bg_flat(ctx, "#6b2d2a")
    for k in range(0, W, 110):
        ctx.rectangle(k, 0, 55, 1250); ctx.set_source_rgba(0.5, 0.15, 0.12, 0.5); ctx.fill()
    rrect(ctx, 140, 200, 800, 120, 16); fs(ctx, PAL["cream"], 6)
    text(ctx, "BAROLAR BİRLİĞİ YEMEĞİ", 540, 278, 46, PAL["navy"], None)
    for cx in (220, 860):   # avize
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(4); ctx.move_to(cx, 0); ctx.line_to(cx, 420); ctx.stroke()
        for k in range(5):
            ell(ctx, cx - 80 + k * 40, 440, 14, 22); fs(ctx, "#ffe8a0", 3)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#4a2a1e")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def table(ctx, y, t, plates=6):
    rrect(ctx, -20, y, W + 40, 90, 10); fs(ctx, "#f6f2e8", 6)
    ctx.rectangle(-20, y + 90, W + 40, 260); ctx.set_source_rgb(*rgb("#e9e2d2")); ctx.fill()
    for k in range(plates):
        px = 90 + k * (900 / max(1, plates - 1))
        ell(ctx, px, y + 40, 60, 20); fs(ctx, "#ffffff", 4)
        rrect(ctx, px + 50, y - 60, 16, 80, 6); fs(ctx, "#b8d6dd", 3)


def phone_screen(ctx, t, ts, tok):
    def fn(c):
        c.set_source_rgb(*rgb("#f4f4f4")); c.paint()
        ell(c, 0, -170, 70, 70); fs(c, "#d9c29a", 4)
        text(c, "Ünzile", 0, -60, 44, INK, None)
        if t < tok:
            rrect(c, -120, 20, 240, 80, 40); fs(c, "#3b82f6", 4)
            text(c, "İstek gitti", 0, 72, 34, "#ffffff", None)
            for k in range(3):
                ell(c, -40 + k * 40, 170, 12 * (1 + 0.4 * math.sin(t * 8 + k)), 12); c.set_source_rgb(*rgb("#9a9a9a")); c.fill()
        else:
            rrect(c, -130, 20, 260, 80, 40); fs(c, "#34a853", 4)
            text(c, "✓ KABUL", 0, 72, 38, "#ffffff", None)
    return fn


def studio(ctx, t, laugh=0.0):
    studio_bg(ctx); audience(ctx, t, laugh)


# ------------------------------------------------------------------ sahneler
def s_evli(ctx, t, ep):           # Ne zamandır evlisiniz? — Dört yıldır.
    studio(ctx, t)
    host(ctx, 230, 900, 0.9, t, MH(t), look=(0.6, 0), smile=0.6)
    groom(ctx, 560, 890, 0.9, t, MM(t), look=(0.5, 0), smile=0.5)
    bride(ctx, 860, 910, 0.85, t, MW(t), look=(-0.5, 0), smile=0.7)
    vignette(ctx)
    if t > SEG[1]:
        pop_text(ctx, t, SEG[1], "4 YIL", 860, 470, 110, "#ffd23f")


def s_tanisma(ctx, t, ep):        # Nasıl tanıştınız? — Barolar Birliği yemeği — avukatsın? Evet. Evet.
    studio(ctx, t)
    host(ctx, 230, 900, 0.9, t, MH(t), look=(0.6, 0), smile=0.6)
    groom(ctx, 560, 890, 0.9, t, MM(t), look=(-0.5, 0), smile=0.6)
    bride(ctx, 860, 910, 0.85, t, MW(t), look=(-0.5, 0), smile=0.7)
    vignette(ctx)
    if t > SEG[4] - 0.1:
        for i, (xx, tt) in enumerate(((560, SEG[5]), (860, SEG[6]))):
            if t > tt:
                pop_text(ctx, t, tt, "AVUKAT", xx, 480, 64, "#ffffff")
        pop_text(ctx, t, SEG[4], "⚖", 230, 470, 120, "#ffd23f")
    elif t > SEG[3]:
        pop_text(ctx, t, SEG[3], "BARO YEMEĞİ", 560, 470, 72, "#ffd23f")


def s_gezi(ctx, t, ep):           # Askerden yeni gelmiştim — yurt dışına gittim — Çek Cumhuriyeti, Amsterdam
    map_bg(ctx, t)
    t0 = SEG[8]
    k = min(1, max(0, (t - t0) / 3.6))
    path = [(250, 1200), (760, 520), (330, 640)]
    if k < 0.5:
        a, b, u = path[0], path[1], k / 0.5
    else:
        a, b, u = path[1], path[2], (k - 0.5) / 0.5
    px, py = a[0] + (b[0] - a[0]) * ease(u), a[1] + (b[1] - a[1]) * ease(u)
    pin(ctx, 760, 520, "ÇEK CUMH.", t, T("Çek", default=10.6))
    pin(ctx, 330, 640, "AMSTERDAM", t, T("Amsterdam", default=11.4))
    if t > t0:
        plane(ctx, px, py, 0.55, -0.6 if k < 0.5 else 3.0)
    if t > t0:
        plane(ctx, px, py, 0.55, -0.6 if k < 0.5 else 3.0)
    groom(ctx, 760, 1150, 0.62, t, MM(t), look=(0.3, -0.3), smile=0.8, bag=True)
    ctx.save(); ctx.translate(760, 1150 - 30 * 0.62); ctx.scale(0.62, 0.62)   # asker tıraşı izi
    ctx.restore()
    vignette(ctx)
    if t < t0:
        pop_text(ctx, t, SEG[7], "ASKERDEN YENİ DÖNDÜ", 540, 330, 70, "#ffd23f")
    else:
        pop_text(ctx, t, t0, "KAFA DAĞITMAYA!", 540, 330, 76, "#ffffff")


def s_ukrayna(ctx, t, ep):        # Döndüğümde Ukrayna'ya bilet almıştım
    map_bg(ctx, t)
    groom(ctx, 540, 1000, 0.95, t, MM(t), look=(0, -0.3), smile=0.7, bag=True)
    vignette(ctx)
    boarding(ctx, 540, 520, 0.95, t, T("Ukrayna", default=13.3), "UKRAYNA", "BİLET HAZIR")


def s_yemek(ctx, t, ep):          # Barolar Birliği yemeği — Baro başkanı: buyurun stajyerlerin masasına
    hall_bg(ctx, t)
    tb = T("Baro", default=18.1)
    chief(ctx, 260, 860, 0.9, t, MM(t) if t > tb else 0.0, wave=1.0 if t > tb else 0.0)
    groom(ctx, 560, 900, 0.85, t, MM(t) if t < tb else 0.0, look=(-0.5, 0), smile=0.5)
    for i, xx in enumerate((790, 950)):
        person(ctx, xx, 960, 0.62, t, 0.0, look=(-0.4, 0), shirt=["#4f8a8b", "#33415c"][i], hair="short", smile=0.4)
    table(ctx, 1210, t, 5)
    vignette(ctx)
    if t > T("stajyerlerin", default=20.0):
        rrect(ctx, 640, 1080, 400, 90, 20); fs(ctx, PAL["cream"], 5)
        text(ctx, "STAJYERLER", 840, 1140, 46, PAL["red"], None)
    if t > tb:
        bubble(ctx, 300, 430, 480, 170, tail_to=(280, 640))
        text(ctx, "BUYURUN BURAYA!", 300, 445, 44, INK, None)
    else:
        pop_text(ctx, t, SEG[11], "BARO YEMEĞİ", 540, 450, 80, "#ffd23f")


def s_gordu(ctx, t, ep):          # Eşimi gördüm — görür görmez: bu benim çocuğumun annesi
    tg = T("Görür", default=22.5)
    if t < tg:
        hall_bg(ctx, t)
        z = 1 + 0.25 * ease(min(1, (t - SEG[14]) / 0.8))
        ctx.save(); ctx.translate(540, 960); ctx.scale(z, z); ctx.translate(-540, -960)
        bride(ctx, 540, 860, 1.0, t, 0.0, look=(0, 0), smile=0.6, glow=True)
        ctx.restore()
        vignette(ctx)
        pop_text(ctx, t, SEG[14], "O AN…", 540, 360, 100, "#ffffff")
    else:
        bg_burst(ctx, "#f6c3b5", "#c8553d")
        groom(ctx, 330, 880, 1.05, t, MM(t), look=(0.6, 0), smile=1.0, wide=1.3, hearts=1.3)
        bride(ctx, 820, 920, 0.85, t, 0.0, look=(-0.6, 0), smile=0.5)
        vignette(ctx)
        if t > T("çocuğumun", default=24.0) - 0.4:
            bubble(ctx, 540, 380, 900, 220, tail_to=(380, 600))
            text(ctx, "BU, ÇOCUĞUMUN", 540, 360, 62, INK, None)
            text(ctx, "ANNESİ!", 540, 440, 72, PAL["red"], None)


def s_umre(ctx, t, ep):           # O an eşimin ertesi gün sabah Umre'ye uçak bileti vardı
    hall_bg(ctx, t)
    tu = T("Umre", default=29.0)
    groom(ctx, 300, 900, 1.0, t, MM(t), look=(0.6, 0), smile=-0.2 if t > tu else 0.6, wide=1.4 if t > tu else 1.0)
    bride(ctx, 800, 920, 0.85, t, 0.0, look=(-0.6, 0), smile=0.5)
    vignette(ctx)
    pop_text(ctx, t, T("ertesi", default=27.0), "ERTESİ SABAH…", 540, 470, 80, "#ffffff")
    if t > tu - 0.2:
        boarding(ctx, 540, 720, 0.95, t, tu - 0.2, "UMRE", "YARIN SABAH 10:00", 0.05)


def s_icki(ctx, t, ep):           # O ara içki içiyordum — alkol kullanıyordum — hiç ayık gezmiyordum
    bg_flat(ctx, "#3b2a3f")
    for k in range(9):
        x = 60 + k * 125; c = ["#e8433f", "#ffd23f", "#4a7bd1"][k % 3]
        ctx.set_source_rgba(*rgb(c), 0.18 + 0.12 * math.sin(t * 5 + k)); ell(ctx, x, 300 + 80 * math.sin(k), 80, 80); ctx.fill()
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#2a1f2a")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)
    ta = T("ayık", default=34.0)
    tilt = 0.06 * math.sin(t * 2.2) if t > ta - 0.6 else 0
    ctx.save(); ctx.translate(540, 1300); ctx.rotate(tilt); ctx.translate(-540, -1300)
    groom(ctx, 540, 880, 1.15, t, MM(t), look=(0.2, 0.1), smile=0.8, sleepy=0.6 if t > ta - 0.6 else 0.2, glass=True)
    ctx.restore()
    vignette(ctx)
    pop_text(ctx, t, T("içki", default=31.5), "İÇKİ…", 300, 380, 90, "#ffd23f")
    if t > ta - 0.4:
        pop_text(ctx, t, ta - 0.4, "HİÇ AYIK GEZMİYOR", 540, 540, 74, "#ffffff")


def s_kutla(ctx, t, ep):          # Öğrenince içmeye devam mı ettin? — Devam ettim — Ne dedin? Bunu mu kutlayalım?
    tk = T("kutlayalım", default=38.2)
    studio(ctx, t, 1.0 if t > tk + 0.3 else 0.2)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.9, laugh=t > tk + 0.4)
    groom(ctx, 760, 890, 0.95, t, MM(t), look=(-0.6, 0), smile=0.9, glass=t > SEG[21] - 0.1)
    vignette(ctx)
    if t > SEG[21] - 0.1 and t < SEG[22]:
        pop_text(ctx, t, SEG[21], "DEVAM ETTİM!", 760, 420, 80, "#ffd23f")
    if t > SEG[22]:
        pop_text(ctx, t, tk, "BUNU MU KUTLAYALIM?", 540, 380, 74, "#ffffff")


def s_istek(ctx, t, ep):          # Saat 10'da bileti olduğunu biliyorum — 9.59'u geçe istek gönderdim — 10 saniye sonra kabul
    bg_flat(ctx, "#2b3550")
    hatch(ctx, 0, 0, W, H, 0.06)
    tg = T("istek", default=42.5); tk = T("kabul", default=43.9)
    # saat: 9:59 → 10:00
    if t < tg:
        mm, ss = 59, min(49, 30 + int((t - SEG[24]) * 6))
        hh = 9
    else:
        sec = int(min(10, (t - tg) * 10 / max(0.1, tk - tg)))
        hh, mm, ss = (9, 59, 50 + sec) if sec < 10 else (10, 0, 0)
    rrect(ctx, 140, 220, 800, 260, 40); fs(ctx, "#1a1a1a", 8)
    text(ctx, f"{hh:02d}:{mm:02d}:{ss:02d}", 540, 390, 150, "#ff5a4a" if hh == 9 else "#34a853", None)
    if t > tg - 0.2:
        phone_photo(ctx, 540, 1050, 0.95, t, tg - 0.2, phone_screen(ctx, t, tg, tk))
    else:
        groom(ctx, 540, 900, 1.0, t, MM(t), look=(0, -0.4), smile=0.3, wide=1.2)
    if t > tk:
        pop_text(ctx, t, tk, "10 SANİYEDE KABUL!", 540, 650, 76, "#ffd23f")


def s_iptal(ctx, t, ep):          # Ben de Ukrayna biletimi iptal ettim — Bir hafta sonra ben de Umre'ye gittim
    ti = T("Bir", after=46.0, default=46.6)
    if t < ti:
        map_bg(ctx, t)
        groom(ctx, 540, 1000, 0.95, t, MM(t), look=(0, -0.3), smile=0.8)
        vignette(ctx)
        tr = T("iptal", default=45.6)
        boarding(ctx, 540, 520, 0.95, t, SEG[27], "UKRAYNA", "İPTAL", torn=min(1, max(0, (t - tr) / 0.4)))
        if t > tr:
            pop_text(ctx, t, tr, "İPTAL!", 540, 820, 110, "#e8433f")
    else:
        bg_flat(ctx, "#e9c99a")
        for k in range(4):
            ph = (t * 0.3 + k / 4) % 1
            ctx.set_source_rgba(1, 1, 1, 0.8); ell(ctx, W * (1 - ph) - 100, 300 + k * 260, 120, 40); ctx.fill()
        hatch(ctx, 0, 0, W, H, 0.05)
        k = min(1, (t - ti) / 3.0)
        plane(ctx, -100 + 1100 * k, 760 - 160 * k, 1.0, -0.12, "UMRE ✈")
        vignette(ctx)
        pop_text(ctx, t, ti, "1 HAFTA SONRA…", 540, 360, 84, "#ffffff")
        if t > T("gittim", after=47.0, default=47.6):
            pop_text(ctx, t, T("gittim", after=47.0, default=47.6), "O DA UMREDE!", 540, 1250, 90, "#ffd23f")


def s_final(ctx, t, ep):          # Adam imana gelmiş aşkı için ya
    studio(ctx, t, 1.0)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=1.0, laugh=t > 49.6)
    groom(ctx, 640, 900, 0.85, t, 0.0, look=(0.6, 0), smile=0.9, hearts=0.8)
    bride(ctx, 900, 920, 0.8, t, 0.0, look=(-0.6, 0), smile=0.8)
    vignette(ctx)
    pop_text(ctx, t, T("imana", default=48.7), "AŞK İÇİN İMANA GELDİ", 540, 380, 70, "#ffd23f")
    if t > ep.end - 1.6:
        text(ctx, "Sen aşk için ne iptal ederdin?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_evli), (SEG[2] - 0.05, s_tanisma), (SEG[7] - 0.05, s_gezi), (SEG[10] - 0.05, s_ukrayna),
          (SEG[11] - 0.05, s_yemek), (SEG[14] - 0.05, s_gordu), (SEG[16] - 0.05, s_umre), (SEG[17] - 0.05, s_icki),
          (SEG[20] - 0.05, s_kutla), (SEG[24] - 0.05, s_istek), (SEG[27] - 0.05, s_iptal), (SEG[29] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
