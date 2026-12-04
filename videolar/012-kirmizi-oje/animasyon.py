import sys, math
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *

FIX = {"hamilinde": "amirliğinde", "Sağol.": "Sağ olun."}
ep = Episode("/home/claude/aday2/C1/src_cut.mp4", "/home/claude/aday2/C1/tr_cut.json", 51.5, FIX)
HOOK = ("Kızı tırnaklarını boyadı…", "ertesi gün ASKERİ MUAYENE!")
T = ep.wt

# Konuşmacı aralıkları: H = sunucu (soru, "çıplak ayakla kontrol", doktoru taklit eden "göreyim", "bir alkış")
H_IV = [(0.0, 1.92), (17.7, 18.3), (25.15, 26.25), (31.1, 32.9), (49.85, 50.6)]


def is_h(t):
    return any(a <= t <= b for a, b in H_IV)


def MD(t):   # baba (anlatıcı)
    return 0.0 if is_h(t) else ep.M(t)


def MH(t):   # sunucu / doktor rolü
    return ep.M(t) if is_h(t) else 0.0


SKD = "#e7b48f"


def dad(ctx, x, y, s, t, m, look=(0, 0), uniform=False, wide=1.0, smile=0.3, sweat=False, angry=0.0, arm_up=0.0):
    shirt = "#56603d" if uniform else "#1d1d22"
    body(ctx, x, y + 70 * s, s, shirt)
    if uniform:   # kamuflaj lekeleri
        ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
        for dx, dy, c in ((-60, 80, "#3f4a2c"), (40, 60, "#7a7a4e"), (-10, 140, "#3f4a2c"), (70, 150, "#6b5a3a")):
            ell(ctx, dx, dy, 34, 20); ctx.set_source_rgb(*rgb(c)); ctx.fill()
        ctx.restore()
    head(ctx, x, y - 30 * s, s, SKD, m, look, hair="short", wide=wide, smile=smile, angry=angry)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.set_source_rgba(0.25, 0.18, 0.14, 0.28)   # sakal gölgesi
    ctx.move_to(-82, 20); ctx.curve_to(-72, 105, 72, 105, 82, 20); ctx.curve_to(40, 62, -40, 62, -82, 20); ctx.fill()
    if uniform:
        ctx.move_to(-95, -40); ctx.curve_to(-90, -130, 95, -130, 95, -40); ctx.close_path(); fs(ctx, "#4b5530", 5)
        ell(ctx, 40, -95, 14, 14); fs(ctx, "#e1b12c", 3)
    ctx.restore()
    if sweat:
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1
            ctx.set_source_rgba(0.5, 0.8, 1, 1 - ph)
            ell(ctx, x + 105 * s, y - 90 * s + ph * 120 * s + k * 10, 10 * s, 16 * s); ctx.fill()
    if arm_up > 0:
        for sg in (-1, 1):
            ctx.save(); ctx.translate(x + sg * 200 * s, y - 120 * s * arm_up); ctx.scale(s, s)
            rrect(ctx, -30, -40, 60, 80, 18); fs(ctx, SKD, 5)
            for f in range(4):
                rrect(ctx, -28 + f * 15, -80, 12, 44, 6); fs(ctx, SKD, 3)
            ctx.restore()


def host(ctx, x, y, s, t, m, look=(0, 0), smile=0.6):
    body(ctx, x, y + 70 * s, s, "#f4f4f4")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.move_to(-12, 0); ctx.line_to(12, 0); ctx.line_to(20, 170); ctx.line_to(0, 195); ctx.line_to(-20, 170); ctx.close_path()
    ctx.set_source_rgb(*rgb("#111111")); ctx.fill()
    ctx.restore()
    head(ctx, x, y - 30 * s, s, "#e2a97f", m, look, beard=True, smile=smile)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.set_source_rgb(*rgb("#1a1310"))
    for k in range(8):
        a = math.pi * (1.08 + k * 0.12)
        ell(ctx, math.cos(a) * 80, math.sin(a) * 90 - 16, 30, 30); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(x + 120 * s, y + 10 * s); ctx.scale(s, s); ctx.rotate(-0.35)
    rrect(ctx, -12, -10, 24, 110, 8); fs(ctx, "#222222", 4); ell(ctx, 0, -20, 24, 28); fs(ctx, "#555555", 4)
    ctx.restore()


def doctor(ctx, x, y, s, t, m, look=(0, 0), eyes_out=0.0, stand=True):
    body(ctx, x, y + 70 * s, s, "#f7f7f7")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.set_source_rgb(*rgb("#56603d")); ctx.rectangle(-18, 0, 36, 200); ctx.fill()   # altında üniforma
    ctx.set_source_rgb(*rgb("#333333")); ctx.set_line_width(6)
    ctx.move_to(-50, 10); ctx.curve_to(-70, 90, 30, 110, 40, 60); ctx.stroke()       # steteskop
    ctx.restore()
    head(ctx, x, y - 30 * s, s, "#efc39f", m, look, hair="bald", moustache=True, wide=1.0 + 0.6 * min(1, eyes_out))
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.set_line_width(6); ctx.set_source_rgb(*rgb(INK))
    for sg in (-1, 1):
        ctx.arc(sg * 38, -10, 28, 0, 2 * math.pi); ctx.stroke()
    if eyes_out > 0:   # gözler yaylanarak fırlıyor
        k = back_out(min(1, eyes_out / 0.35))
        wob = math.sin(t * 25) * 10 * max(0, 1 - eyes_out / 1.5)
        for sg in (-1, 1):
            ex, ey = sg * (50 + 40 * k), -10 - 10 * k
            ctx.set_line_width(5); ctx.set_source_rgb(*rgb(INK))
            for j in range(6):
                f0, f1 = j / 6, (j + 1) / 6
                ctx.move_to(sg * 38 + (ex - sg * 38) * f0 + (8 if j % 2 else -8), -10 + (ey + 10) * f0)
                ctx.line_to(sg * 38 + (ex - sg * 38) * f1 + (-8 if j % 2 else 8), -10 + (ey + 10) * f1)
            ctx.stroke()
            ctx.save(); ctx.translate(ex + wob, ey + 170 * k * 0 - 120 * k)
            ell(ctx, 0, 0, 52, 52); fs(ctx, "#ffffff", 6); ell(ctx, 0, 6, 20, 20); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
            ctx.restore()
    ctx.restore()


def feet(ctx, x, y, s, red=0.0, shine=0.0):
    """İki çıplak ayak (önden); red 0..10 boyalı tırnak sayısı."""
    n = 0
    for sg in (-1, 1):
        cx = x + sg * 130 * s
        ell(ctx, cx, y, 105 * s, 150 * s); fs(ctx, SKD, 6)
        toes = [(-62, -128, 26), (-24, -150, 22), (10, -152, 20), (42, -142, 18), (68, -122, 16)]
        for tx, ty, r in toes:
            tx = tx * sg
            ell(ctx, cx + tx * s, y + ty * s, r * s, r * 1.2 * s); fs(ctx, SKD, 5)
            col = "#e3261f" if n < red else "#f6dcc6"
            ell(ctx, cx + tx * s, y + (ty - 6) * s, r * 0.6 * s, r * 0.55 * s); fs(ctx, col, 3)
            if n < red and shine > 0:
                ctx.set_source_rgba(1, 1, 1, 0.8 * shine)
                ell(ctx, cx + (tx - 4) * s, y + (ty - 10) * s, r * 0.18 * s, r * 0.12 * s); ctx.fill()
            n += 1


def polish(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -22, -150, 44, 80, 10); fs(ctx, "#222222", 5)
    rrect(ctx, -55, -75, 110, 130, 30); fs(ctx, "#e3261f", 6)
    ctx.set_source_rgba(1, 1, 1, 0.5); ell(ctx, -25, -30, 10, 28); ctx.fill()
    text(ctx, "OJE", 0, 30, 34, "#ffffff", None)
    ctx.restore()


def stage(ctx):
    bg_stage(ctx)


def home(ctx):
    bg_flat(ctx, "#f3e1c7", "#e6cfac")
    rrect(ctx, 640, 260, 300, 240, 10); fs(ctx, "#bfe3f5", 8)
    ctx.set_source_rgb(*rgb(INK)); ctx.rectangle(785, 260, 8, 240); ctx.fill(); ctx.rectangle(640, 376, 300, 8); ctx.fill()


def office(ctx):
    bg_flat(ctx, "#dfe7d6", "#c9d6bc")
    rrect(ctx, 80, 170, 560, 110, 14); fs(ctx, "#2f3b24", 6)
    text(ctx, "SAĞLIK AMİRLİĞİ", 360, 245, 54, "#ffffff", None)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#b8b39e")); ctx.fill()


# ------------------------------------------------------------------ sahneler
def s_soru(ctx, t, ep):
    stage(ctx)
    host(ctx, 540, 1080, 1.35, t, MH(t), look=(0, 0.1))


def s_yemek(ctx, t, ep):        # 3 yaşında kızım yemek yemiyordu
    home(ctx)
    ctx.rectangle(80, 1150, 920, 40); ctx.set_source_rgb(*rgb("#8b5a2b")); ctx.fill()   # masa
    ell(ctx, 700, 1120, 150, 40); fs(ctx, "#ff9ec7", 6)                                 # pembe tabak
    for k in range(6):
        ell(ctx, 640 + k * 24, 1108 + (k % 2) * 10, 12, 12); ctx.set_source_rgb(*rgb("#6ab04c")); ctx.fill()
    ctx.save(); ctx.translate(880, 1090); ctx.rotate(0.6); rrect(ctx, -8, -90, 16, 90, 6); fs(ctx, "#c0c0c0", 4); ctx.restore()
    dad(ctx, 300, 900, 1.2, t, MD(t), look=(0.6, 0.3), smile=0.0)
    pop_text(ctx, t, T("yemiyordu"), "YEMEK YOK!", 720, 700, 84, "#e3261f")


def s_anlasma(ctx, t, ep):      # ojeye izin verirsem yemek yer misin — yerim
    home(ctx)
    dad(ctx, 330, 1060, 1.25, t, MD(t), look=(0.5, 0), smile=0.5)
    t0 = T("oje")
    if t > t0:
        u = back_out(min(1, (t - t0) / 0.35))
        ctx.save(); ctx.translate(780, 800); ctx.scale(u, u); ctx.rotate(math.sin(t * 3) * 0.08); polish(ctx, 0, 0, 1.6); ctx.restore()
    if t > T("yerim"):
        u = back_out(min(1, (t - T("yerim")) / 0.3))
        ctx.save(); ctx.translate(540, 380); ctx.rotate(-0.12); ctx.scale(u, u)
        rrect(ctx, -330, -80, 660, 160, 24); ctx.set_source_rgba(0.2, 0.6, 0.25, 0.95); ctx.fill()
        text(ctx, "ANLAŞMA TAMAM!", 0, 26, 76, "#ffffff", INK, 8)
        ctx.restore()


def s_boya(ctx, t, ep):         # ayakkabıları çıkardım, ayağımı kırmızıya boyadı
    home(ctx)
    ctx.rectangle(0, 1000, W, 920); ctx.set_source_rgb(*rgb("#c49a6c")); ctx.fill()
    t0, t1 = T("Ayağımı"), T("sürdü") + 0.4
    red = 0 if t < t0 else min(10, 10 * (t - t0) / (t1 - t0))
    feet(ctx, 540, 1180, 1.25, red=int(red), shine=1 if red >= 10 else 0)
    if t0 < t < t1:   # kendi kendine boyayan fırça
        k = int(red)
        sg = -1 if k < 5 else 1
        bx = 540 + sg * 130 * 1.25 + [-62, -24, 10, 42, 68][k % 5] * sg * 1.25
        ctx.save(); ctx.translate(bx + 20, 980 + 10 * math.sin(t * 30)); ctx.rotate(0.5)
        rrect(ctx, -10, -120, 20, 120, 6); fs(ctx, "#222222", 4); ell(ctx, 0, 6, 12, 18); fs(ctx, "#e3261f", 3)
        ctx.restore()
    polish(ctx, 880, 1500, 0.9)
    pop_text(ctx, t, T("kırmızı"), "KIPKIRMIZI!", 540, 420, 100, "#e3261f")
    dad(ctx, 230, 760, 0.7, t, MD(t), look=(0.4, 0.5), smile=0.6)


def s_unut(ctx, t, ep):         # unuttum, ertesi gün işe gittim, askeri personelim
    tk = T("askeri")
    if t < T("Ertesi"):
        bg_flat(ctx, "#1b2440", "#24305a")
        ell(ctx, 860, 260, 80, 80); ctx.set_source_rgb(*rgb("#f7f1c4")); ctx.fill()
        dad(ctx, 540, 1000, 1.2, t, MD(t), look=(0, 0), smile=0.3)
        pop_text(ctx, t, T("unuttum"), "UNUTTUM…", 540, 400, 96, "#ffffff")
    else:
        bg_flat(ctx, "#a9d18e", "#94c077")
        rrect(ctx, 560, 300, 460, 300, 10); fs(ctx, "#c9c2a5", 6)
        rrect(ctx, 600, 230, 380, 90, 10); fs(ctx, "#2f3b24", 5)
        text(ctx, "KIŞLA", 790, 295, 56, "#ffffff", None)
        uni = t > tk
        dad(ctx, 360, 1040, 1.2, t, MD(t), look=(0.2, 0), uniform=uni, smile=0.4)
        if uni:
            ctx.save(); ctx.translate(520, 860); ctx.rotate(-0.6)
            rrect(ctx, -20, -110, 40, 110, 14); fs(ctx, SKD, 5); ctx.restore()   # selam
            pop_text(ctx, t, tk, "ASKERİ PERSONEL", 540, 470, 76, "#ffd23f")


def s_sonra(ctx, t, ep):        # sunucu: sonra? — işe gittim
    if t < 18.5:
        stage(ctx); host(ctx, 540, 1080, 1.35, t, MH(t), smile=1.0)
        pop_text(ctx, t, 17.7, "SONRA?", 540, 420, 110, "#ffd23f")
    else:
        bg_flat(ctx, "#a9d18e", "#94c077")
        k = min(1, max(0, (t - 18.5) / 2.8))
        rrect(ctx, 600, 300, 420, 300, 10); fs(ctx, "#c9c2a5", 6)
        dad(ctx, 200 + 520 * k, 1060 - 260 * k, 1.2 - 0.5 * k, t, MD(t), look=(0.6, -0.2), uniform=True, smile=0.5)


def s_amirlik(ctx, t, ep):      # sağlık amirliğinde ayak kontrolü
    office(ctx)
    rrect(ctx, 560, 1000, 460, 200, 10); fs(ctx, "#8b5a2b", 6)
    doctor(ctx, 790, 830, 1.0, t, 0.0, look=(-0.4, 0))
    dad(ctx, 280, 1040, 1.15, t, MD(t), look=(0.6, 0), uniform=True, smile=0.4)
    pop_text(ctx, t, T("ayak"), "AYAK KONTROLÜ", 540, 470, 80, "#e3261f")
    if t > T("Kontrol"):
        rrect(ctx, 690, 1050, 160, 120, 8); fs(ctx, "#ffffff", 4)
        for i in range(3):
            ctx.set_source_rgb(*rgb("#3ba55d")); ctx.set_line_width(6)
            ctx.move_to(705, 1080 + i * 30); ctx.line_to(715, 1090 + i * 30); ctx.line_to(735, 1068 + i * 30); ctx.stroke()


def s_ciplak(ctx, t, ep):       # sunucu: ha, çıplak ayakla kontrol
    stage(ctx)
    host(ctx, 540, 1080, 1.35, t, MH(t), look=(0.1, 0), smile=0.9)
    pop_text(ctx, t, T("çıplak"), "ÇIPLAK AYAK!", 540, 420, 104, "#ffd23f")


def s_gerekyok(ctx, t, ep):     # baba: gerek yok, yaz gideyim — doktor: göreyim
    office(ctx)
    doc_talk = is_h(t)
    rrect(ctx, 560, 1000, 460, 200, 10); fs(ctx, "#8b5a2b", 6)
    doctor(ctx, 790, 830 - (60 if doc_talk else 0), 1.05, t, MH(t), look=(-0.5, 0))
    dad(ctx, 280, 1040, 1.15, t, MD(t), look=(0.6, 0), uniform=True, smile=0.9)
    if not doc_talk:
        pop_text(ctx, t, T("gerek"), "GEREK YOK, YAZ!", 540, 440, 84, "#ffffff")
        ctx.save(); ctx.translate(470, 900); ctx.rotate(math.sin(t * 12) * 0.4)
        ell(ctx, 0, 0, 36, 40); fs(ctx, SKD, 5); ctx.restore()
    else:
        pop_text(ctx, t, 31.1, "GÖREYİM!", 790, 440, 110, "#e3261f")


def s_kirmizi(ctx, t, ep):      # ayakkabıları çıkardım — kırmızı kırmızı
    tk = T("kırmızı", after=33)
    if t < tk:
        office(ctx)
        dad(ctx, 540, 1000, 1.2, t, MD(t), look=(0, 0.4), uniform=True, smile=0.3)
        ell(ctx, 380, 1460, 80, 40); fs(ctx, "#222222", 5); ell(ctx, 700, 1460, 80, 40); fs(ctx, "#222222", 5)
    else:
        bg_burst(ctx, "#ff7a7a", "#7a0e0e")
        z = 1.0 + 0.15 * min(1, (t - tk) / 0.5)
        ctx.save(); ctx.translate(540, 1000); ctx.scale(z, z); ctx.translate(-540, -1000)
        feet(ctx, 540, 1080, 1.5, red=10, shine=0.5 + 0.5 * math.sin(t * 10))
        ctx.restore()
        pop_text(ctx, t, tk, "KIRMIZI OJE!", 540, 420, 110, "#ffffff")
        if t > T("unutmuştum"):
            dad(ctx, 880, 560, 0.55, t, MD(t), look=(-0.3, 0.4), uniform=True, smile=0.0, sweat=True, wide=1.3)


def s_goz(ctx, t, ep):          # gözleri yerinden fırladı
    office(ctx)
    t0 = T("fırladı") - 0.25
    doctor(ctx, 540, 1000, 1.45, t, 0.0, look=(0, 0.5), eyes_out=max(0, t - t0) if t > t0 else 0)
    pop_text(ctx, t, T("fırladı"), "!!!", 540, 470, 150, "#ffd23f")


def s_anlatsam(ctx, t, ep):     # bunu anlatsam anlamazsın değil mi
    office(ctx)
    doctor(ctx, 780, 880, 0.95, t, 0.0, look=(-0.6, 0), eyes_out=2.0)
    dad(ctx, 290, 1060, 1.1, t, MD(t), look=(0.6, 0), uniform=True, smile=0.2, sweat=True)
    pop_text(ctx, t, T("anlamazsın"), "ANLATSAM ANLAMAZSIN…", 540, 520, 64, "#ffffff")


def s_giydim(ctx, t, ep):       # hiçbir şey söylemedim, geri giydim
    office(ctx)
    doctor(ctx, 790, 880, 0.95, t, 0.0, look=(-0.6, 0.3), eyes_out=2.0)
    dad(ctx, 290, 1040, 1.1, t, MD(t), look=(0, 0.5), uniform=True, smile=0.0)
    k = min(1, max(0, (t - T("geri")) / 0.5))
    ell(ctx, 220, 1440 - 40 * k, 80, 40); fs(ctx, "#222222", 5); ell(ctx, 360, 1440 - 40 * k, 80, 40); fs(ctx, "#222222", 5)
    if t < T("geri"):
        ctx.save(); ctx.translate(290, 1000); text(ctx, "…", 0, -330, 120, "#ffffff", INK, 10); ctx.restore()


def s_rapor(ctx, t, ep):        # 5 yıl boyunca bütün şeylerde rapor
    bg_flat(ctx, "#efe8d6", "#e0d6bd")
    t5 = T("yıl")
    years = 0 if t < t5 else min(5, int((t - t5) / 0.35) + 1)
    rrect(ctx, 600, 230, 380, 300, 20); fs(ctx, "#ffffff", 6)
    ctx.rectangle(600, 230, 380, 80); ctx.set_source_rgb(*rgb("#c0392b")); ctx.fill()
    text(ctx, "YIL", 790, 290, 50, "#ffffff", None)
    text(ctx, str(years), 790, 470, 150, INK, None)
    n = int(min(8, max(0, (t - T("Ondan")) / 0.35)))
    for i in range(n):
        rrect(ctx, 120 + i * 6, 1200 - i * 46, 400, 60, 6); fs(ctx, "#fffdf2", 4)
    tr = T("rapor")
    if t > tr:
        u = back_out(min(1, (t - tr) / 0.3))
        ctx.save(); ctx.translate(560, 820); ctx.rotate(-0.25); ctx.scale(u, u)
        rrect(ctx, -280, -80, 560, 160, 20); ctx.set_source_rgba(0.85, 0.1, 0.1, 0.95); ctx.set_line_width(14); ctx.stroke()
        text(ctx, "RAPOR!", 0, 34, 110, "#d0201b", None)
        ctx.restore()
    dad(ctx, 820, 1180, 0.75, t, MD(t), look=(-0.5, -0.3), uniform=True, smile=0.0)


def s_degilim(ctx, t, ep):      # ben öyle biri değilim
    bg_burst(ctx, "#9ad0ff", "#2f6db3")
    dad(ctx, 540, 1050, 1.5, t, MD(t), look=(0, 0), uniform=True, smile=0.4, arm_up=1.0)
    pop_text(ctx, t, T("öyle"), "BEN ÖYLE BİRİ DEĞİLİM!", 540, 380, 64, "#ffffff")


def s_alkis(ctx, t, ep):        # bir alkış — sağ olun
    stage(ctx)
    host(ctx, 300, 1080, 1.0, t, MH(t), smile=1.0)
    dad(ctx, 790, 1090, 1.0, t, MD(t), look=(-0.4, 0), uniform=True, smile=0.8)
    for k in range(6):
        ph = (t * 2 + k / 6) % 1
        ctx.save(); ctx.translate(120 + k * 170, 560 - 120 * ph); ctx.rotate(math.sin(t * 10 + k) * 0.3)
        gap = 10 + 10 * abs(math.sin(t * 14 + k))
        for sg in (-1, 1):
            ctx.save(); ctx.rotate(sg * 0.25); rrect(ctx, sg * gap - (40 if sg < 0 else 0), -50, 40, 90, 16); fs(ctx, "#f2c29b", 4); ctx.restore()
        ctx.restore()
    pop_text(ctx, t, T("alkış"), "BİR ALKIŞ!", 540, 330, 100, "#ffd23f")


SCENES = [(0, s_soru), (1.94, s_yemek), (4.66, s_anlasma), (8.52, s_boya), (12.2, s_unut), (17.66, s_sonra),
          (21.62, s_amirlik), (25.12, s_ciplak), (26.28, s_gerekyok), (32.92, s_kirmizi), (36.1, s_goz),
          (37.95, s_anlatsam), (42.18, s_giydim), (44.3, s_rapor), (47.52, s_degilim), (49.82, s_alkis)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
