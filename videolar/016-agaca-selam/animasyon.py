import sys, math
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *

ep = Episode("/home/claude/aday16/src_cut.mp4", "/home/claude/karikatur-reels/videolar/016-agaca-selam/altyazi.json", 54.7, {})
HOOK = ("Askerde adını söyledi…", "3,5 SAAT AĞACA SELAM!")
T = ep.wt

# Konuşan: K1 = ilk komutan, Z = Zaza arkadaş, K2 = nizamiyedeki komutan; geri kalanı Davut (anlatan)
SPK = [("K1", 0.10, 1.55), ("K1", 2.75, 3.98), ("Z", 6.74, 9.95),
       ("K2", 30.96, 33.65), ("K2", 33.70, 34.70), ("K2", 36.68, 37.85), ("K2", 39.30, 40.65),
       ("K2", 40.70, 42.60), ("K2", 46.28, 48.95), ("K2", 51.90, 54.70)]


def who(t):
    for k, a, b in SPK:
        if a <= t <= b:
            return k
    return "D"


def MS(name):
    return lambda t: ep.M(t) if who(t) == name else 0.0


MD, MK1, MK2, MZ = MS("D"), MS("K1"), MS("K2"), MS("Z")
OLIVE, OLIVE_D = "#6f7d3c", "#4d5a28"
DSKIN, KSKIN = "#d9a06f", "#e2a97f"


# ------------------------------------------------------------------ karakterler
def camo(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.move_to(-130, 260); ctx.curve_to(-140, 40, -90, 0, 0, 0); ctx.curve_to(90, 0, 140, 40, 130, 260); ctx.close_path()
    ctx.clip()
    for i, (cx, cy, r) in enumerate([(-80, 60, 30), (40, 40, 26), (90, 150, 34), (-30, 170, 32), (-110, 200, 22), (20, 230, 26)]):
        ctx.set_source_rgb(*rgb(["#55622c", "#8a8f4a", "#3f4a20"][i % 3])); ell(ctx, cx, cy, r * 1.3, r); ctx.fill()
    ctx.restore()


def arm_salute(ctx, x, y, s, k, sleeve=OLIVE, skin=DSKIN, side=1):
    """k: 0 = kol aşağıda, 1 = selam (el alında). y = karakterin baş referansı."""
    sx, sy = x + side * 105 * s, y + 120 * s
    hx = x + side * (150 - 95 * k) * s
    hy = y + (330 - 420 * k) * s
    ex, ey = x + side * 190 * s, y + (230 - 150 * k) * s
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(sx, sy); ctx.line_to(ex, ey); ctx.line_to(hx, hy)
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(58 * s); ctx.stroke_preserve()
    ctx.set_source_rgb(*rgb(sleeve)); ctx.set_line_width(44 * s); ctx.stroke()
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(side * (-0.9 * k)); ctx.scale(s, s)
    rrect(ctx, -26, -18, 52, 36, 14); fs(ctx, skin, 5)
    ctx.restore()


def davut(ctx, x, y, s, t, m, look=(0, 0), salute=0.0, smile=0.2, sweat=False, wide=1.0, sleepy=0.0,
          scarf=None, closed=False, angry=0.0, tilt=0.0, cig=False):
    body(ctx, x, y + 70 * s, s, OLIVE); camo(ctx, x, y, s)
    if scarf:
        c1, c2 = scarf
        ctx.save(); ctx.translate(x, y + 75 * s); ctx.scale(s, s)
        rrect(ctx, -95, -18, 190, 46, 20); fs(ctx, c1, 5)
        for k in range(-80, 90, 40):
            ctx.rectangle(k, -16, 18, 42); ctx.set_source_rgb(*rgb(c2)); ctx.fill()
        rrect(ctx, 30, 10, 46, 170, 14); fs(ctx, c1, 5)
        for k in range(30, 180, 36):
            ctx.rectangle(32, k, 42, 16); ctx.set_source_rgb(*rgb(c2)); ctx.fill()
        ctx.restore()
    head(ctx, x, y - 30 * s, s, DSKIN, m, look, cap=True, smile=smile, wide=wide, sleepy=sleepy,
         closed=closed, angry=angry, tilt=tilt)
    if salute > 0:
        arm_salute(ctx, x, y - 30 * s, s, salute)
    if cig:
        ctx.save(); ctx.translate(x + 30 * s, y + 35 * s); ctx.scale(s, s); ctx.rotate(0.2)
        ctx.rectangle(0, -6, 70, 12); fs(ctx, "#fdfdfd", 3); ctx.rectangle(60, -6, 12, 12); ctx.set_source_rgb(1, 0.4, 0.1); ctx.fill()
        for k in range(3):
            ph = (t * 0.8 + k / 3) % 1
            ctx.set_source_rgba(0.85, 0.85, 0.85, 0.7 * (1 - ph)); ell(ctx, 80 + 20 * math.sin(ph * 6), -20 - ph * 140, 14 + 20 * ph, 10 + 14 * ph); ctx.fill()
        ctx.restore()
    if sweat:
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1
            ctx.set_source_rgba(0.5, 0.8, 1, 1 - ph)
            ell(ctx, x - 100 * s, y - 90 * s + ph * 120 * s + k * 10, 10 * s, 16 * s); ctx.fill()


def officer_cap(ctx, s, band="#c9a227", top=OLIVE_D):
    ctx.move_to(-110, -60); ctx.curve_to(-120, -150, 120, -150, 110, -60); ctx.close_path(); fs(ctx, top, 6)
    rrect(ctx, -100, -78, 200, 34, 10); fs(ctx, band, 5)
    ctx.move_to(-100, -46); ctx.curve_to(-60, -10, 60, -10, 100, -46); ctx.close_path(); fs(ctx, "#1b1b1b", 5)
    ctx.set_source_rgb(*rgb("#f1d36b")); ell(ctx, 0, -108, 16, 16); ctx.fill()


def komutan(ctx, x, y, s, t, m, look=(0, 0), angry=0.5, red=0.0, wide=1.0, v=1, smile=0.0, hands_up=0.0,
            point=0.0, steam=False):
    body(ctx, x, y + 70 * s, s, "#56632e" if v == 1 else "#3e4a26")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)       # apoletler + rütbe
    for sg in (-1, 1):
        rrect(ctx, sg * 95 - 35, 20, 70, 24, 8); fs(ctx, "#3a431e", 4)
        for k in range(2 if v == 1 else 3):
            ctx.set_source_rgb(*rgb("#f1d36b")); ell(ctx, sg * 95 - 20 + k * 20, 32, 7, 7); ctx.fill()
    ctx.restore()
    skin = KSKIN
    if red > 0:
        r0 = rgb(KSKIN); r1 = rgb("#e0413a")
        skin = "#%02x%02x%02x" % tuple(int(255 * (a + (b - a) * red)) for a, b in zip(r0, r1))
    hy = y - 30 * s
    head(ctx, x, hy, s * 1.05, skin, m, look, angry=angry, moustache=True, wide=wide, smile=smile,
         beard=False, hair=None)
    b = breath(x)
    ctx.save(); ctx.translate(x, hy - 3 * s * b); ctx.scale(s * 1.05, s * 1.05)
    if v == 2:                       # gür bıyık + favoriler
        ctx.move_to(-60, 48); ctx.curve_to(-30, 26, -4, 32, 0, 42); ctx.curve_to(4, 32, 30, 26, 60, 48)
        ctx.curve_to(40, 70, 4, 56, 0, 54); ctx.curve_to(-4, 56, -40, 70, -60, 48); ctx.set_source_rgb(*rgb("#2a1d18")); ctx.fill()
        for sg in (-1, 1):
            ell(ctx, sg * 84, -10, 14, 36); ctx.set_source_rgb(*rgb("#9a9a9a")); ctx.fill()
    officer_cap(ctx, s, band="#c9a227" if v == 1 else "#b33a2e")
    ctx.restore()
    if steam:
        for k in range(4):
            ph = (t * 1.4 + k / 4) % 1
            for sg in (-1, 1):
                ctx.set_source_rgba(1, 1, 1, 0.85 * (1 - ph))
                ell(ctx, x + sg * (120 + 40 * ph) * s, hy - (60 + 200 * ph) * s, (22 + 30 * ph) * s, (18 + 22 * ph) * s); ctx.fill()
    if hands_up > 0:
        for sg in (-1, 1):
            sx, sy = x + sg * 105 * s, y + 120 * s
            hx, hy2 = x + sg * (220 + 20 * hands_up) * s, y + (200 - 420 * hands_up) * s
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(sx, sy); ctx.line_to(hx, hy2)
            ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(58 * s); ctx.stroke_preserve()
            ctx.set_source_rgb(*rgb("#3e4a26")); ctx.set_line_width(44 * s); ctx.stroke()
            ell(ctx, hx, hy2, 32 * s, 32 * s); fs(ctx, KSKIN, 5)
    if point > 0:                    # "gel buraya" işaret parmağı
        px, py = x + 200 * s, y + 60 * s
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(x + 105 * s, y + 120 * s); ctx.line_to(px, py)
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(58 * s); ctx.stroke_preserve()
        ctx.set_source_rgb(*rgb("#3e4a26")); ctx.set_line_width(44 * s); ctx.stroke()
        ctx.save(); ctx.translate(px, py); ctx.scale(s, s)
        ell(ctx, 0, 0, 32, 30); fs(ctx, KSKIN, 5)
        bend = 0.5 + 0.5 * math.sin(t * 12)
        ctx.move_to(20, -10); ctx.line_to(60 - 25 * bend, -30 - 10 * bend)
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(22); ctx.stroke_preserve()
        ctx.set_source_rgb(*rgb(KSKIN)); ctx.set_line_width(13); ctx.stroke()
        ctx.restore()


def arkadas(ctx, x, y, s, t, m, look=(0, 0), smile=0.6):
    body(ctx, x, y + 70 * s, s, OLIVE); camo(ctx, x, y, s)
    head(ctx, x, y - 30 * s, s, "#c98d5e", m, look, cap=True, moustache=True, smile=smile)


def tree(ctx, x, y, s, t, face=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, 0); ctx.curve_to(-50, -200, -40, -320, -30, -420); ctx.line_to(30, -420)
    ctx.curve_to(40, -320, 50, -200, 60, 0); ctx.close_path(); fs(ctx, "#7a5230", 7)
    sw = 6 * math.sin(t * 1.3)
    for cx, cy, r in [(-120, -470, 130), (110, -480, 140), (0, -600, 170), (-60, -380, 110), (80, -380, 110)]:
        ell(ctx, cx + sw, cy, r, r * 0.9); fs(ctx, "#4f9a3a", 7)
    if face > 0:
        ctx.set_source_rgb(*rgb(INK))
        for sg in (-1, 1):
            ell(ctx, sg * 18, -230, 8, 10); ctx.fill()
        ctx.set_line_width(5); ctx.move_to(-16, -195); ctx.curve_to(-6, -188, 6, -188, 16, -195); ctx.stroke()
    ctx.restore()


def slap_fx(ctx, t, t0, x, y, word="ŞAK!"):
    if not (t0 <= t < t0 + 0.9):
        return
    k = (t - t0) / 0.9
    u = back_out(min(1, k * 3))
    ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
    n = 14
    ctx.move_to(170, 0)
    for i in range(1, 2 * n + 1):
        a = i * math.pi / n; r = 170 if i % 2 == 0 else 95
        ctx.line_to(r * math.cos(a), r * math.sin(a))
    ctx.close_path(); fs(ctx, "#ffd23f", 8)
    text(ctx, word, 0, 26, 74, "#e3261f", INK, 10)
    ctx.restore()
    for i in range(5):      # dönen yıldızlar
        a = t * 6 + i * 2 * math.pi / 5
        star(ctx, x + math.cos(a) * 200, y - 160 + math.sin(a) * 50, 22)


def star(ctx, x, y, r):
    ctx.move_to(x + r, y)
    for i in range(1, 10):
        a = i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        ctx.line_to(x + rr * math.cos(a), y + rr * math.sin(a))
    ctx.close_path(); fs(ctx, "#ffd23f", 3)


def hand_slap(ctx, x, y, s, k, side=1):
    """Kenardan gelen tokat eli. k 0..1 (1 = vurdu)."""
    hx = x + side * (520 - 400 * ease(k)) * s
    ctx.save(); ctx.translate(hx, y); ctx.scale(-side * s, s)
    rrect(ctx, -200, -30, 220, 60, 26); fs(ctx, "#56632e", 6)
    rrect(ctx, -60, -60, 100, 120, 40); fs(ctx, KSKIN, 6)
    for f in range(4):
        rrect(ctx, 20, -55 + f * 28, 60, 24, 12); fs(ctx, KSKIN, 4)
    ctx.restore()


def shake(t, t0, amp=26, dur=0.4):
    if t0 <= t < t0 + dur:
        return amp * (1 - (t - t0) / dur) * math.sin((t - t0) * 70)
    return 0.0


def bg_kisla(ctx, t, sky="#bfe3f5"):
    ctx.set_source_rgb(*rgb(sky)); ctx.paint()
    ctx.rectangle(0, 1000, W, 920); ctx.set_source_rgb(*rgb("#cdb994")); ctx.fill()
    ctx.rectangle(0, 620, W, 380); ctx.set_source_rgb(*rgb("#e6dcc5")); ctx.fill()   # koğuş binası
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6); ctx.move_to(0, 620); ctx.line_to(W, 620); ctx.stroke()
    for wx in range(60, W, 200):
        rrect(ctx, wx, 680, 110, 130, 8); fs(ctx, "#9fc7dd", 5)
    ctx.move_to(860, 620); ctx.line_to(860, 470); ctx.set_line_width(8); ctx.stroke()   # bayrak direği
    wav = math.sin(t * 5) * 10
    ctx.save(); ctx.translate(0, 110)
    ctx.move_to(860, 360); ctx.curve_to(920, 350 + wav, 960, 380 - wav, 1020, 370); ctx.line_to(1020, 450)
    ctx.curve_to(960, 460 + wav, 920, 430 - wav, 860, 440); ctx.close_path(); fs(ctx, "#e3261f", 5)
    ctx.set_source_rgb(1, 1, 1); ctx.arc(925, 405, 22, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgb(*rgb("#e3261f")); ctx.arc(933, 405, 18, 0, 2 * math.pi); ctx.fill()
    ctx.restore()


def bubble_text(ctx, t, t0, lines, x, y, w, h, tail, size=54, col=INK):
    if t < t0:
        return
    u = back_out((t - t0) / 0.25)
    ctx.save(); ctx.translate(x, y); ctx.scale(u, u); ctx.translate(-x, -y)
    bubble(ctx, x, y, w, h, tail)
    for i, ln in enumerate(lines):
        text(ctx, ln, x, y + 18 + (i - (len(lines) - 1) / 2) * (size + 12), size, col, None)
    ctx.restore()


GS = ("#f5b800", "#c8102e"); FB = ("#f2d400", "#0c2340"); BJK = ("#111111", "#ffffff"); TS = ("#7b1e3a", "#5fb4e5")


# ------------------------------------------------------------------ sahneler
def s_kimsin(ctx, t, ep):          # Oğlum sen kimsin? — Davut komutanım.
    z = 1.0 + 0.10 * ease(t / 2.6)
    ctx.save(); ctx.translate(540, 1000); ctx.scale(z, z); ctx.translate(-540, -1000)
    bg_kisla(ctx, t)
    komutan(ctx, 290, 1000, 1.05, t, MK1(t), look=(0.6, 0), angry=0.6)
    sal = ease((t - T("Dedim")) / 0.25) if t > T("Dedim") else 0
    davut(ctx, 790, 1020, 1.0, t, MD(t), look=(-0.6, 0), salute=sal, smile=0.6)
    ctx.restore()
    pop_text(ctx, t, T("kimsin"), "SEN KİMSİN?", 330, 520, 78, "#ffffff")
    pop_text(ctx, t, T("Davut"), "DAVUT KOMUTANIM!", 600, 650, 70, "#ffd23f")


def s_tokat1(ctx, t, ep):          # Nasıl? Davut? — çarptı bana. Herkes bana vuruyor.
    ts = T("Çarptı") - 0.15
    dx = shake(t, ts + 0.15)
    bg_burst(ctx, "#fff1c1", "#e67e22")
    ctx.save(); ctx.translate(dx, 0)
    komutan(ctx, 300, 900, 1.15, t, MK1(t), look=(0.7, 0), angry=1.0, red=min(1, max(0, (t - 2.8) / 1.0)))
    hit = t > ts + 0.15
    davut(ctx, 790, 1020 + (20 if hit else 0), 1.0, t, MD(t), look=(-0.5, 0.2), smile=-0.2 if hit else 0.3,
          wide=1.3 if hit else 1.0, tilt=0.25 if hit else 0.0, sweat=hit)
    if ts - 0.3 < t < ts + 0.5:
        hand_slap(ctx, 790, 940, 1.0, min(1, (t - ts + 0.3) / 0.45), side=-1)
    ctx.restore()
    pop_text(ctx, t, T("Nasıl"), "NASIL?! DAVUT?", 380, 430, 86, "#ffffff")
    slap_fx(ctx, t, ts + 0.15, 800, 700)
    th = T("Herkes")
    if t > th:                      # herkes vuruyor: iki yandan tokat yağmuru
        for i in range(4):
            t0 = th + i * 0.22
            if t0 < t < t0 + 0.35:
                hand_slap(ctx, 790, 900 + (i % 2) * 120, 1.0, (t - t0) / 0.2, side=1 if i % 2 else -1)
        n = min(4, int((t - th) / 0.22) + 1)
        pop_text(ctx, t, th, f"HERKES VURUYOR! x{n}", 540, 1330, 70, "#e3261f")


def s_zaza(ctx, t, ep):            # Zaza arkadaş fısıldıyor: kendini tanıt, selam ver
    bg_kisla(ctx, t, "#d8ecf7")
    ctx.set_source_rgba(0, 0, 0, 0.15); ctx.paint()
    arkadas(ctx, 300, 1050, 0.95, t, MZ(t), look=(0.6, 0), smile=0.7)
    davut(ctx, 760, 1060, 0.95, t, MD(t), look=(-0.5, 0), smile=0.3, wide=1.1)
    pop_text(ctx, t, 6.55, "ZAZA ARKADAŞ", 300, 760, 46, "#ffd23f")
    bubble_text(ctx, t, T("kendini"), ["KENDİNİ TANIT!"], 540, 470, 760, 150, (360, 760), 60)
    bubble_text(ctx, t, T("selam"), ["SELAM VER:", "“DAVUT HÜSEYİNOĞULLARI”"], 540, 470, 960, 230, (360, 760), 52)


def s_selam(ctx, t, ep):           # Davut Hüseyinoğulları, Diyarbakır, selamün aleyküm komutanım!
    bg_kisla(ctx, t)
    tsel = T("selamun")
    komutan(ctx, 280, 1020, 1.0, t, MK1(t), look=(0.6, 0), angry=0.2 if t < tsel else 0.0,
            wide=1.0 if t < tsel else 1.6, red=0.0 if t < tsel else min(1, (t - tsel) / 0.8))
    davut(ctx, 780, 1020, 1.0, t, MD(t), look=(-0.5, 0), salute=ease((t - 10.06) / 0.25), smile=0.8)
    pop_text(ctx, t, T("Davut", 10.5), "DAVUT HÜSEYİNOĞULLARI", 540, 420, 64, "#ffffff")
    pop_text(ctx, t, T("Diyarbakır"), "DİYARBAKIR", 540, 530, 70, "#ffd23f")
    pop_text(ctx, t, tsel, "SELAMÜN ALEYKÜM!", 540, 650, 84, "#7bed9f")
    if t > tsel + 0.2:
        pop_text(ctx, t, tsel + 0.2, "?!", 110, 900, 100, "#e3261f")


def s_masa(ctx, t, ep):            # o da diyecekti aleyküm selam
    tg = 13.45
    dy = shake(t, tg, 30, 0.5)
    bg_burst(ctx, "#ffd1c1", "#c0392b")
    ctx.save(); ctx.translate(0, dy)
    komutan(ctx, 540, 860, 1.25, t, MK1(t), look=(0, 0.2), angry=1.0, red=1.0, steam=True)
    ctx.rectangle(80, 1200, 920, 60); fs(ctx, "#8e5b34", 7)                   # masa
    for lx in (140, 900):
        ctx.rectangle(lx, 1260, 40, 260); fs(ctx, "#8e5b34", 6)
    k = 1 - min(1, max(0, (t - tg) / 0.15))
    for sg in (-1, 1):                                                        # yumruklar masaya
        ell(ctx, 540 + sg * 230, 1170 - 120 * k, 60, 50); fs(ctx, KSKIN, 6)
    ctx.restore()
    pop_text(ctx, t, tg, "GÜM!", 540, 330, 120, "#ffd23f")
    tb = T("diyecekti")
    if t > tb:
        bubble_text(ctx, t, tb, ["“ALEYKÜM SELAM”"], 540, 560, 760, 140, (560, 720), 60)
    tx = T("selam", 16.0)
    if t > tx:
        u = back_out((t - tx) / 0.2)
        ctx.save(); ctx.translate(540, 560); ctx.scale(u, u)
        ctx.set_source_rgb(*rgb("#e3261f")); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-300, -60); ctx.line_to(300, 60); ctx.move_to(-300, 60); ctx.line_to(300, -60); ctx.stroke()
        ctx.restore()


def s_agac(ctx, t, ep):            # öğlene kadar o ağaca selam — 3,5 saat
    t0 = 16.7
    p = min(1, (t - t0) / 7.3)
    sky = cairo.LinearGradient(0, 0, 0, 1100)
    c_top = (0.55 + 0.35 * p, 0.8 - 0.1 * p, 0.95 - 0.35 * p)
    sky.add_color_stop_rgb(0, *c_top); sky.add_color_stop_rgb(1, 0.98, 0.93, 0.78)
    ctx.set_source(sky); ctx.paint()
    sa = math.pi * (1.05 + 0.6 * p)                                            # güneş yay çizer
    ell(ctx, 540 + 620 * math.cos(sa), 1000 + 720 * math.sin(sa), 70, 70); fs(ctx, "#ffd23f", 6)
    ctx.rectangle(0, 1150, W, 770); ctx.set_source_rgb(*rgb("#8fbf5a")); ctx.fill()
    tr = T("Üç", 19.9)
    tree(ctx, 300, 1250, 1.05, t, face=1.0 if t > 22.6 else 0.0)
    davut(ctx, 790, 1060, 0.9, t, MD(t), look=(-0.6, -0.2), salute=1.0, smile=0.4 - 0.6 * p,
          sleepy=0.6 * p, sweat=p > 0.4)
    if t > 21.0:                                                              # kuş ele konar
        k = min(1, (t - 21.0) / 0.8)
        bx, by = 1100 - 360 * ease(k), 560 + 120 * ease(k) - 80 * math.sin(k * math.pi)
        ell(ctx, bx, by, 34, 24); fs(ctx, "#6c5ce7", 5); ell(ctx, bx - 26, by - 12, 14, 14); fs(ctx, "#6c5ce7", 4)
        ctx.move_to(bx - 40, by - 14); ctx.line_to(bx - 58, by - 8); ctx.line_to(bx - 40, by - 4); ctx.close_path(); fs(ctx, "#f39c12", 3)
        wing = 0 if k >= 1 else math.sin(t * 40) * 20
        ctx.move_to(bx, by - 10); ctx.line_to(bx + 20, by - 50 - wing); ctx.line_to(bx + 34, by - 6); ctx.close_path(); fs(ctx, "#a29bfe", 3)
    pop_text(ctx, t, T("öğlene"), "ÖĞLENE KADAR!", 540, 240, 84, "#ffffff")
    if t > tr:                                                                # saat sayacı
        hrs = 3.0 if t < T("buçuk") else min(3.5, 3.0 + (t - T("buçuk")) * 1.5)
        hrs = min(hrs, 3.0 * min(1, (t - tr) / 0.6) + (hrs - 3.0))
        rrect(ctx, 530, 380, 500, 170, 30); fs(ctx, "#fff4d6", 7)
        text(ctx, (f"{hrs:.1f}".replace(".", ",") + " SAAT"), 780, 495, 84, "#e3261f", None)
        if t > T("ağaca", 22.6):
            pop_text(ctx, t, T("ağaca", 22.6), "AĞACA SELAM!", 700, 650, 80, "#ffd23f")


def s_3gun(ctx, t, ep):            # ondan sonra 3 günüm geçmiş
    bg_flat(ctx, "#f6e7d8", "#ecd8c3")
    t0 = 24.0
    d = min(3, 1 + int(max(0, t - T("üç", 24.5) + 0.6) / 0.35)) if t > T("üç", 24.5) - 0.6 else 1
    rrect(ctx, 340, 300, 400, 360, 26); fs(ctx, "#ffffff", 7)
    ctx.rectangle(340, 300, 400, 90); ctx.set_source_rgb(*rgb("#c0392b")); ctx.fill()
    text(ctx, "GÜN", 540, 365, 54, "#ffffff", None)
    text(ctx, str(d), 540, 590, 190, INK, None)
    davut(ctx, 540, 1110, 1.0, t, MD(t), look=(0, -0.3), smile=0.9, closed=t > 25.5)
    pop_text(ctx, t, T("geçmiş"), "3 GÜN SONRA…", 540, 790, 72, "#e3261f")


def s_nizamiye(ctx, t, ep):        # nizamiyeye gittim sigara almaya — başka bir komutan
    ctx.set_source_rgb(*rgb("#bfe3f5")); ctx.paint()
    ctx.rectangle(0, 1100, W, 820); ctx.set_source_rgb(*rgb("#9e9e9e")); ctx.fill()
    rrect(ctx, 60, 520, 330, 600, 10); fs(ctx, "#e6dcc5", 7)                  # nöbet kulübesi
    rrect(ctx, 110, 600, 230, 160, 8); fs(ctx, "#9fc7dd", 5)
    for i in range(10):                                                       # bariyer
        ctx.rectangle(390 + i * 66, 900, 66, 36)
        ctx.set_source_rgb(*rgb("#e3261f" if i % 2 else "#ffffff")); ctx.fill()
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(5); ctx.rectangle(390, 900, 660, 36); ctx.stroke()
    rrect(ctx, 80, 430, 290, 90, 12); fs(ctx, "#2d6a2d", 6)
    text(ctx, "NİZAMİYE", 225, 492, 50, "#ffffff", None)
    tk = T("Başka", 29.0)
    wk = min(1, max(0, (t - 27.4) / 1.6))
    davut(ctx, 1000 - 280 * ease(wk), 1080 + 12 * abs(math.sin(t * 9)) * (1 - wk), 0.9, t, MD(t),
          look=(-0.5, 0), smile=0.8 if t < tk else 0.0, cig=t > T("sigara", 28.0), wide=1.0 if t < tk else 1.4)
    if t > tk:
        u = back_out((t - tk) / 0.35)
        ctx.save(); ctx.translate(230, 1100); ctx.scale(u, u)
        komutan(ctx, 0, -60, 0.85, t, MK2(t), look=(0.7, 0), angry=0.8, v=2)
        ctx.restore()
        pop_text(ctx, t, tk, "BAŞKA BİR KOMUTAN!", 540, 330, 70, "#ffd23f")
        pop_text(ctx, t, tk + 0.3, "???", 760, 760, 90, "#ffffff")
    else:
        pop_text(ctx, t, T("sigara", 28.0), "SİGARA MOLASI", 640, 330, 70, "#ffffff")


def s_gel(ctx, t, ep):             # oğlum gel buraya — kimsin? — Davut komutanım
    bg_kisla(ctx, t, "#cfe3ee")
    tg = T("gel", 32.0)
    komutan(ctx, 300, 1000, 1.05, t, MK2(t), look=(0.6, 0), angry=0.8, v=2, point=1.0 if 31.0 < t < 34.0 else 0.0)
    wk = min(1, max(0, (t - tg) / 0.8))
    td = T("Dedim", 35.0)
    davut(ctx, 960 - 160 * ease(wk), 1030, 0.95, t, MD(t), look=(-0.6, 0), smile=0.0, sweat=True,
          salute=ease((t - td) / 0.25) if t > td else 0.0, wide=1.2)
    pop_text(ctx, t, T("oğlum", 31.0), "OĞLUM GEL BURAYA!", 540, 380, 74, "#ffffff")
    pop_text(ctx, t, T("Kimsin"), "KİMSİN?", 330, 520, 90, "#ffd23f")
    pop_text(ctx, t, td, "DAVUT KOMUTANIM!", 640, 650, 66, "#ffffff")


def s_takim(ctx, t, ep):           # hangi takımdasın? — Galatasaray komutanım
    bg_kisla(ctx, t, "#cfe3ee")
    tg = T("Galatasaray")
    komutan(ctx, 300, 1000, 1.05, t, MK2(t), look=(0.6, 0), angry=0.3 if t < tg else 1.0, v=2,
            red=0 if t < tg else min(1, (t - tg) / 0.6), wide=1.0 if t < tg else 1.4)
    davut(ctx, 790, 1030, 0.95, t, MD(t), look=(-0.6, 0), smile=0.9 if t > tg else 0.1,
          scarf=GS if t > tg else None, salute=1.0)
    pop_text(ctx, t, T("Hangi", 36.5), "HANGİ TAKIMDASIN?", 540, 380, 76, "#ffffff")
    pop_text(ctx, t, tg, "GALATASARAY!", 700, 560, 78, "#f5b800")


def s_nasil(ctx, t, ep):           # nasıl? Galatasaray? — hangi takımdasın oğlum?
    bg_burst(ctx, "#ffd1c1", "#8e1b14")
    tw = T("Hangi", 40.6)
    z = 1.0 + 0.25 * ease((t - 39.3) / 0.4)
    ctx.save(); ctx.translate(540, 900); ctx.scale(z, z); ctx.translate(-540, -900)
    komutan(ctx, 540, 900, 1.2, t, MK2(t), look=(0, 0), angry=1.0, red=1.0, v=2, steam=True,
            wide=1.0 + 0.15 * math.sin(t * 30) * (t > tw))
    ctx.restore()
    ctx.save(); ctx.translate(900, 1330); ctx.scale(0.5, 0.5)
    davut(ctx, 0, 0, 1.0, t, MD(t), look=(-0.6, -0.4), sweat=True, smile=-0.3, wide=1.3, scarf=GS)
    ctx.restore()
    pop_text(ctx, t, T("Nasıl", 39.2), "NASIL?! GALATASARAY?", 540, 360, 72, "#ffffff")
    pop_text(ctx, t, tw, "HANGİ TAKIMDASIN OĞLUM?!", 540, 480, 60, "#ffd23f")


def s_fener(ctx, t, ep):           # Fenerbahçe komutanım
    bg_kisla(ctx, t, "#cfe3ee")
    tf = T("Fenerbahçe")
    komutan(ctx, 300, 1000, 1.05, t, MK2(t), look=(0.6, 0), angry=1.0, v=2, red=0.6, wide=1.3)
    k = min(1, max(0, (t - (tf - 0.2)) / 0.3))
    davut(ctx, 790, 1030, 0.95, t, MD(t), look=(-0.6, 0), smile=0.6, sweat=True, salute=1.0,
          scarf=GS if k < 0.5 else FB)
    if 0 < k < 1:                   # atkı değiştirme hızı
        ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - k))
        for i in range(5):
            ctx.rectangle(640 + i * 30, 1060 + i * 18, 260, 14); ctx.fill()
    pop_text(ctx, t, tf, "FENERBAHÇE KOMUTANIM!", 540, 420, 64, "#f2d400")


def s_tokat2(ctx, t, ep):          # bir tane daha çarptı
    ts = T("çarptı", 45.0) - 0.15
    dx = shake(t, ts + 0.15, 34)
    bg_burst(ctx, "#fff1c1", "#e67e22")
    ctx.save(); ctx.translate(dx, 0)
    komutan(ctx, 300, 900, 1.15, t, MK2(t), look=(0.7, 0), angry=1.0, red=1.0, v=2)
    hit = t > ts + 0.15
    davut(ctx, 790, 1020 + (20 if hit else 0), 1.0, t, MD(t), look=(-0.5, 0.2), smile=-0.2 if hit else 0.2,
          wide=1.3 if hit else 1.0, tilt=0.3 if hit else 0.0, sweat=True, scarf=FB)
    if ts - 0.45 < t < ts + 0.5:
        hand_slap(ctx, 790, 940, 1.0, min(1, (t - ts + 0.45) / 0.6), side=-1)
    ctx.restore()
    pop_text(ctx, t, T("Bir", 43.9), "BİR TANE DAHA!", 540, 400, 84, "#ffffff")
    slap_fx(ctx, t, ts + 0.15, 800, 700)
    pop_text(ctx, t, ts + 0.15, "2. TOKAT!", 540, 520, 80, "#e3261f")


def s_sorgu(ctx, t, ep):           # oğlum sana diyorum hangi takımdasın — Beşiktaş, Trabzon komutanım
    bg_kisla(ctx, t, "#cfe3ee")
    tb, tt = T("Beşiktaş"), T("Trabzon")
    komutan(ctx, 300, 1000, 1.05, t, MK2(t), look=(0.6, 0), angry=1.0, red=1.0, v=2, steam=t > tb)
    sc = FB if t < tb else (BJK if t < tt else TS)
    davut(ctx, 790, 1030, 0.95, t, MD(t), look=(-0.6 + 0.4 * math.sin(t * 8), 0), smile=0.4, sweat=True,
          salute=1.0, scarf=sc, wide=1.3)
    if t > tb:                      # elinde atkı yelpazesi
        for i, (c1, c2) in enumerate([GS, FB, BJK, TS]):
            a = -0.9 + i * 0.35 + 0.1 * math.sin(t * 10 + i)
            ctx.save(); ctx.translate(980, 1250); ctx.rotate(a)
            rrect(ctx, -24, -300, 48, 300, 14); fs(ctx, c1, 5)
            for y in range(-290, 0, 50):
                ctx.rectangle(-22, y, 44, 22); ctx.set_source_rgb(*rgb(c2)); ctx.fill()
            ctx.restore()
    pop_text(ctx, t, T("Oğlum", 46.0), "SANA DİYORUM!", 540, 360, 84, "#ffffff")
    pop_text(ctx, t, T("hangi", 47.0), "HANGİ TAKIM?!", 540, 470, 76, "#ffd23f")
    pop_text(ctx, t, tb, "BEŞİKTAŞ…", 640, 600, 70, "#ffffff")
    pop_text(ctx, t, tt, "TRABZON!", 700, 700, 74, "#5fb4e5")


def s_son(ctx, t, ep):             # kim seni buraya gönderdiyse Allah belasını versin
    bg_kisla(ctx, t)
    tk = T("kim", 51.5)
    komutan(ctx, 290, 1000, 1.05, t, MK2(t), look=(0, -0.8) if t > tk else (0.6, 0), angry=0.4, red=0.5, v=2,
            hands_up=ease((t - tk) / 0.4) if t > tk else 0.0)
    davut(ctx, 790, 1020, 1.0, t, MD(t), look=(-0.6, 0), salute=1.0, smile=0.6, scarf=TS)
    pop_text(ctx, t, tk, "KİM GÖNDERDİYSE…", 540, 380, 74, "#ffffff")
    pop_text(ctx, t, T("Allah", 53.0), "ALLAH BELASINI VERSİN!", 540, 500, 70, "#e3261f")


SCENES = [(0, s_kimsin), (2.72, s_tokat1), (6.5, s_zaza), (10.0, s_selam), (13.4, s_masa),
          (16.7, s_agac), (24.0, s_3gun), (27.4, s_nizamiye), (30.9, s_gel), (36.6, s_takim),
          (39.25, s_nasil), (42.85, s_fener), (43.95, s_tokat2), (46.2, s_sorgu), (50.65, s_son)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
