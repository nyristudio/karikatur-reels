import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

# Kaynak: TikTok @tuzbiberstandup 7335054193394208006 — "Devlet Hastaneleri 🎤 Ali Congun"
# src_cut.mp4 / tr_cut.json: kes.py ile seyirci kahkahaları ve "sıradaki/çık git" ara bölümü (51,5–68,3 sn) kesilmiş ses (53,9 sn)
D = "/tmp/claude-0/b067"
FIX = {"serp": "sert", "koştular": "koçları", "hastaneler": "hastaneleri", "he": "Ha"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 53.9, FIX)
HOOK = ("'Her şeyi çıkar' dedi…", "ATLETİ DE Mİ?!")
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
T = ep.wt

SHIRT = "#c98b3a"
COAT = "#f6f6f2"
SCRUB = "#4f8a8b"
WHITE = "#f4efe4"


# ------------------------------------------------------------------ karakterler
def hasta(ctx, x, y, s, t, m=0.0, look=(0, 0), atlet=False, bare=False, legs_on=True, walk=0.0, ego=0.0, **hk):
    """Anlatıcı: kısa saçlı, bıyıklı, hardal gömlekli. atlet=True: beyaz atlet; bare=True: atletsiz."""
    if legs_on:
        legs(ctx, x, y + 300 * s, s, "#3c3a3f", walk=walk)
    skin = PAL["skin"]
    if atlet or bare:
        body(ctx, x, y + 70 * s, s, skin)
        if atlet:
            ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
            ctx.move_to(-100, 260); ctx.line_to(-92, 40); ctx.line_to(-60, 0); ctx.curve_to(-40, 70, 40, 70, 60, 0)
            ctx.line_to(92, 40); ctx.line_to(100, 260); ctx.close_path(); fs(ctx, WHITE, 6)
            ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(3)
            for k in range(-80, 100, 22):
                ctx.move_to(k, 80); ctx.line_to(k, 255); ctx.stroke()
            ctx.restore()
        else:   # kıllı göğüs
            ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
            ctx.set_source_rgb(*rgb("#3a2a22")); ctx.set_line_width(3)
            for k in range(14):
                a = k * 2.4
                cx, cy = 30 * math.cos(a) * (k % 3), 70 + 9 * k
                ctx.move_to(cx - 6, cy); ctx.line_to(cx + 6, cy - 8); ctx.stroke()
            ctx.restore()
    else:
        body(ctx, x, y + 70 * s, s, SHIRT)
        ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
        ctx.move_to(-30, 0); ctx.line_to(0, 46); ctx.line_to(30, 0); ctx.close_path(); fs(ctx, "#e9e2cf", 4)
        ctx.restore()
    sc = s * (1 + 0.45 * ego)
    head(ctx, x, y - 30 * s - 40 * s * ego, sc, skin, m, look, hair="short", moustache=True, **hk)


def doktor(ctx, x, y, s, t, m=0.0, look=(0, 0), legs_on=False, point=False, **hk):
    if legs_on:
        legs(ctx, x, y + 300 * s, s, "#6b7a8a")
    body(ctx, x, y + 70 * s, s, COAT)
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.move_to(-40, 0); ctx.line_to(0, 90); ctx.line_to(40, 0); ctx.close_path(); fs(ctx, "#8fb3c9", 4)
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6)
    ctx.move_to(-50, 10); ctx.curve_to(-70, 150, 70, 150, 50, 10); ctx.stroke()
    ell(ctx, 0, 140, 16, 16); fs(ctx, "#9aa3ad", 4)
    ctx.restore()
    if point:
        arm(ctx, x + 100 * s, y + 120 * s, x + 260 * s, y + 20 * s, s, sleeve=COAT)
    head(ctx, x, y - 30 * s, s, "#e9b48f", m, look, hair="bald", **hk)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)                 # gözlük
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(5)
    for sg in (-1, 1):
        ctx.arc(sg * 34, 0, 26, 0, 2 * math.pi); ctx.stroke()
    ctx.move_to(-8, 0); ctx.line_to(8, 0); ctx.stroke()
    ctx.restore()


def rontgenci(ctx, x, y, s, t, m=0.0, look=(0, 0), legs_on=True, cool=True, **hk):
    if legs_on:
        legs(ctx, x, y + 300 * s, s, SCRUB)
    body(ctx, x, y + 70 * s, s, SCRUB)
    head(ctx, x, y - 30 * s, s, "#d9976b", m, look, hair="short", **hk)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.move_to(-92, -30); ctx.curve_to(-90, -60, 90, -60, 92, -30); ctx.curve_to(60, -48, -60, -48, -92, -30)
    fs(ctx, "#2b2b2b", 4)                                               # jöleli saç
    if cool:                                                             # güneş gözlüğü
        rrect(ctx, -72, -18, 62, 36, 12); fs(ctx, "#1d1a18", 4)
        rrect(ctx, 10, -18, 62, 36, 12); fs(ctx, "#1d1a18", 4)
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.rectangle(-60, -10, 14, 6); ctx.fill(); ctx.rectangle(22, -10, 14, 6); ctx.fill()
    ctx.restore()


# ------------------------------------------------------------------ arka planlar
def koridor_bg(ctx, t, door_label="DR. ODASI  3"):
    ctx.rectangle(0, 0, W, 760); ctx.set_source_rgb(*rgb("#efe4c9")); ctx.fill()
    ctx.rectangle(0, 760, W, 500); ctx.set_source_rgb(*rgb("#9fbfa8")); ctx.fill()
    ctx.set_source_rgb(*rgb(INK)); ctx.rectangle(0, 752, W, 10); ctx.fill()
    rrect(ctx, 600, 330, 330, 930, 6); fs(ctx, "#c9a272", 8)               # kapı
    rrect(ctx, 640, 380, 250, 220, 4); fs(ctx, "#d8ecf2", 5)
    ell(ctx, 640, 860, 18, 18); fs(ctx, "#d9a441", 4)
    rrect(ctx, 610, 240, 310, 70, 8); fs(ctx, "#2f5f9e", 5)
    text(ctx, door_label, 765, 288, 34, "#ffffff", None)
    rrect(ctx, 80, 400, 380, 110, 8); fs(ctx, "#fff4d6", 5)
    text(ctx, "SESSİZ OLUNUZ", 270, 470, 40, PAL["red"], None)
    ctx.rectangle(60, 1020, 440, 40); fs(ctx, "#5f7f9e", 5)              # bekleme bankı
    for xx in (90, 470):
        ctx.rectangle(xx - 6, 1060, 12, 200); fs(ctx, "#7d7d7d", 4)
    ctx.rectangle(0, 1260, W, 660); ctx.set_source_rgb(*rgb("#cdbf9f")); ctx.fill()
    for k in range(0, W, 120):
        ctx.set_source_rgba(0.3, 0.25, 0.15, 0.25); ctx.rectangle(k, 1260, 4, 660); ctx.fill()
    for k in range(1260, H, 120):
        ctx.rectangle(0, k, W, 4); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def oda_bg(ctx, t):
    ctx.rectangle(0, 0, W, 1250); ctx.set_source_rgb(*rgb("#e6dcc0")); ctx.fill()
    rrect(ctx, 80, 300, 300, 360, 8); fs(ctx, "#bfe0ea", 8)               # pencere
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6)
    ctx.move_to(230, 300); ctx.line_to(230, 660); ctx.stroke(); ctx.move_to(80, 480); ctx.line_to(380, 480); ctx.stroke()
    rrect(ctx, 720, 280, 240, 360, 6); fs(ctx, "#fdf6e3", 6)              # iskelet afişi
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(7)
    ctx.arc(840, 360, 34, 0, 2 * math.pi); ctx.stroke()
    ctx.move_to(840, 394); ctx.line_to(840, 540); ctx.stroke()
    for k in range(4):
        ctx.move_to(800, 420 + k * 22); ctx.line_to(880, 420 + k * 22); ctx.stroke()
    ctx.move_to(840, 540); ctx.line_to(800, 610); ctx.stroke(); ctx.move_to(840, 540); ctx.line_to(880, 610); ctx.stroke()
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#b9a98a")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def desk(ctx, y=1080, screen=None):
    ctx.rectangle(80, y, 920, 60); fs(ctx, "#8a5a2b", 6)
    ctx.rectangle(80, y + 60, 920, 220); fs(ctx, "#a06c38", 6)
    rrect(ctx, 600, y - 260, 330, 230, 14); fs(ctx, "#2f3640", 7)        # bilgisayar
    ctx.rectangle(620, y - 240, 290, 190); ctx.set_source_rgb(*rgb("#cfe8ff")); ctx.fill()
    ctx.rectangle(745, y - 30, 40, 30); fs(ctx, "#2f3640", 4)
    if screen:
        screen(ctx, 765, y - 145)


def rontgen_bg(ctx, t):
    ctx.set_source_rgb(*rgb("#3c4a52")); ctx.paint()
    g = cairo.RadialGradient(540, 700, 50, 540, 700, 900)
    g.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.35); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(g); ctx.paint()
    rrect(ctx, 60, 330, 260, 90, 10); fs(ctx, "#1d1a18", 5)                # kırmızı lamba
    on = (int(t * 2) % 2) == 0
    text(ctx, "RÖNTGEN", 190, 390, 38, "#ff5a4a" if on else "#6b2a24", None)
    ctx.save(); ctx.translate(890, 400)                                    # radyasyon işareti
    ctx.arc(0, 0, 70, 0, 2 * math.pi); fs(ctx, "#ffd23f", 6)
    ctx.set_source_rgb(*rgb(INK))
    for k in range(3):
        a = k * 2 * math.pi / 3 - math.pi / 2
        ctx.move_to(0, 0); ctx.arc(0, 0, 58, a - 0.5, a + 0.5); ctx.close_path(); ctx.fill()
    ctx.arc(0, 0, 14, 0, 2 * math.pi); fs(ctx, "#ffd23f", 4)
    ctx.restore()
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#5d6b70")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def plate(ctx, x, y):
    rrect(ctx, x - 190, y - 260, 380, 520, 20); fs(ctx, "#cfd6da", 8)
    rrect(ctx, x - 150, y - 220, 300, 440, 10); fs(ctx, "#9fb3bd", 5)
    ctx.rectangle(x - 12, y + 260, 24, 420); fs(ctx, "#7d8a90", 5)


def stamp(ctx, t, t0, s, x, y, size, col=PAL["red"], rot=-0.18):
    if t < t0:
        return
    k = min(1, (t - t0) / 0.18)
    sc = 1.8 - 0.8 * ease(k)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance + 50
    rrect(ctx, -w / 2, -size * 0.85, w, size * 1.4, 14)
    ctx.set_source_rgba(*rgb(col), 0.9 * k); ctx.set_line_width(9); ctx.stroke()
    text(ctx, s, 0, size * 0.1, size, col, None)
    ctx.restore()


def speech(ctx, x, y, w, h, tail, l1, l2=None, c2=PAL["red"], size=58):
    bubble(ctx, x, y, w, h, tail)
    if l2:
        text(ctx, l1, x, y - 22, size, INK, None)
        text(ctx, l2, x, y + 50, size, c2, None)
    else:
        text(ctx, l1, x, y + 18, size, c2, None)


def barcode(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -130, -80, 260, 160, 8); fs(ctx, "#ffffff", 5)
    ctx.set_source_rgb(*rgb(INK))
    xx = -105
    for k in range(26):
        wd = 3 + (k * 7 % 5) * 2
        ctx.rectangle(xx, -55, wd, 80); ctx.fill(); xx += wd + 3
    ctx.restore()


# ------------------------------------------------------------------ sahneler
def s_kapi(ctx, t, ep):           # kapıyı çalıyorum, kolay gelsin hocam — "ver" diyor
    z = 1.2 - 0.2 * ease(min(1, t / 2.6))
    ctx.save(); ctx.translate(540, 1000); ctx.scale(z, z); ctx.translate(-540, -1000)
    koridor_bg(ctx, t)
    knock = t < T("kolay") and t > 0.3
    hasta(ctx, 360, 860, 0.62, t, ep.M(t) if t < T("ver") - 0.1 else 0.0, look=(0.6, 0), smile=0.5)
    if knock:
        arm(ctx, 420, 960, 590, 760 + 20 * math.sin(t * 22), 0.62, sleeve=SHIRT)
        for k in range(2):
            text(ctx, "TAK!", 560 + k * 40, 690 - k * 70, 46, "#ffffff", INK, 7)
    ctx.restore()
    vignette(ctx)
    tv = T("ver")
    if t > tv - 0.05:
        speech(ctx, 760, 620, 300, 170, (760, 760), "VER!", size=96)
        stamp(ctx, t, tv + 0.6, "BAKMADAN!", 300, 1340, 56)


def s_muhakeme(ctx, t, ep):       # devletin doktorunu yorma, ne istemiş olabilir — muhakeme
    koridor_bg(ctx, t)
    ctx.set_source_rgba(0.15, 0.1, 0.2, 0.35); ctx.paint()
    hasta(ctx, 540, 880, 0.75, t, 0.0, look=(0.3, -0.6), angry=0.2)
    arm(ctx, 620, 1010, 600, 840, 0.75, sleeve=SHIRT)                       # çene kaşıma
    bubble(ctx, 540, 450, 860, 300, (560, 640))
    items = [("KİMLİK?", 300, 400), ("RÜŞVET?", 540, 380), ("ÇAY?", 780, 400), ("SEVK?", 420, 500), ("TAHLİL?", 680, 500)]
    for i, (s, xx, yy) in enumerate(items):
        if t > SEG[1] + 0.5 + i * 0.55:
            text(ctx, s, xx, yy, 46, INK if i != 1 else PAL["red"], None)
    vignette(ctx)
    pop_text(ctx, t, T("muhakeme", SEG[1]) - 0.05, "MUHAKEME…", 540, 1300, 80, "#ffd23f")


def s_barkod(ctx, t, ep):         # ha, barkod — git bir röntgen çek gel
    oda_bg(ctx, t)
    t3 = SEG[3]
    desk(ctx, screen=lambda c, x, y: barcode(c, x, y, 0.8) if t > SEG[2] + 0.3 else None)
    doktor(ctx, 360, 870, 0.62, t, ep.M(t) if t > T("git", t3) - 0.1 else 0.0, look=(0.6, 0) if t < t3 else (0.3, 0.2),
           point=t > T("git", t3))
    k = min(1, max(0, (t - SEG[2]) / 0.5))
    barcode(ctx, 1000 - 220 * ease(k), 1210 - 80 * ease(k), 0.9, -0.15)
    vignette(ctx)
    if t < t3:
        pop_text(ctx, t, SEG[2] + 0.05, "HA… BARKOD!", 540, 300, 92, "#ffd23f")
    else:
        stamp(ctx, t, t3, "BARKOD ✓", 780, 300, 64, "#2f7a4a", 0.12)
        if t > T("git", t3) - 0.05:
            speech(ctx, 560, 520, 880, 170, (380, 700), "Git bir RÖNTGEN çek,", "gel yine konuşalım!", size=50)


def s_nerede(ctx, t, ep):         # röntgen nerede hocam — dışarıda sor çık — köpek de diyecek
    koridor_bg(ctx, t, "RÖNTGEN ?")
    arrows = [("← RÖNTGEN", 300, 220, -0.08), ("RÖNTGEN →", 780, 170, 0.06), ("↑ RÖNTGEN", 540, 590, -0.02),
              ("RÖNTGEN ↓", 250, 640, 0.1), ("← RÖNTGEN?", 820, 680, -0.05)]
    for i, (s, xx, yy, r) in enumerate(arrows):
        if t > SEG[4] + 0.3 + i * 0.35:
            ctx.save(); ctx.translate(xx, yy); ctx.rotate(r)
            rrect(ctx, -170, -40, 340, 80, 8); fs(ctx, "#2f5f9e", 5)
            text(ctx, s, 0, 14, 38, "#ffffff", None)
            ctx.restore()
    look = (math.sin(t * 5) * 0.8, -0.3)
    hasta(ctx, 380, 900, 0.62, t, ep.M(t) if t < T("dışarıda", SEG[4]) - 0.05 or t > T("köpek", SEG[4]) - 0.1 else 0.0,
          look=look, wide=1.3)
    td = T("dışarıda", SEG[4]); tk = T("köpek", SEG[4])
    if t > td - 0.05:
        doktor(ctx, 860, 900, 0.5, t, ep.M(t) if t < tk - 0.1 else 0.0, look=(-0.7, 0), legs_on=True)
        if t < tk:
            speech(ctx, 640, 1210, 620, 150, (820, 1080), "DIŞARIDA SOR!", size=64)
    vignette(ctx)
    if t > tk - 0.05:
        ctx.save(); ctx.translate(820, 1350)                               # köpek kulübesi şakası
        ctx.move_to(-130, 0); ctx.line_to(0, -120); ctx.line_to(130, 0); ctx.close_path(); fs(ctx, "#b0573f", 6)
        ctx.rectangle(-110, 0, 220, 170); fs(ctx, "#c9a272", 6)
        ell(ctx, 0, 110, 50, 60); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
        ctx.restore()
        pop_text(ctx, t, tk, "'KUÇU KUÇU' DEMEDİĞİ KALDI!", 540, 1180, 48, "#ffd23f")


def s_havali(ctx, t, ep):         # röntgenciye gidiyorum, o da ayrı bir havalarda — üstünü çıkar
    rontgen_bg(ctx, t)
    tu = T("üstünü", SEG[5])
    k = min(1, (t - SEG[5]) / 0.6)
    rontgenci(ctx, 700, 860, 0.66, t, ep.M(t) if t > tu - 0.1 else 0.0, look=(-0.5, 0), smile=0.3)
    # kollarını kavuşturmuş
    ctx.save(); ctx.translate(700, 860 + 0.66 * 150); ctx.scale(0.66, 0.66)
    rrect(ctx, -120, -20, 240, 70, 35); fs(ctx, SCRUB, 6)
    ctx.restore()
    hasta(ctx, -200 + 450 * ease(k), 900, 0.6, t, 0.0, look=(0.6, 0), walk=t * 12 if k < 1 else 0.0)
    for j in range(4):                                                    # "havalı" parıltı
        a = t * 3 + j * 1.6
        text(ctx, "✦", 700 + 190 * math.cos(a), 700 + 120 * math.sin(a), 50, "#ffd23f", INK, 5)
    vignette(ctx)
    if t < tu:
        pop_text(ctx, t, T("ayrı", SEG[5]), "AYRI BİR HAVALARDA", 540, 300, 64, "#ffffff")
    else:
        speech(ctx, 640, 380, 640, 170, (700, 580), "ÜSTÜNÜ ÇIKAR!", size=70)


def s_atlet(ctx, t, ep):          # her şeyi mi? her şeyi — atleti niye çıkardın — siz her şeyi dediniz — atlet her şey mi?
    rontgen_bg(ctx, t)
    t6 = SEG[6]; t7 = SEG[7]
    th = T("her", t6); thr = T("her", th + 0.3); ta = T("atleti", t6)
    bare = t > T("diyorum", t6) + 0.9
    # konuşan: hasta "her şeyi mi" ve "siz her şeyi çıkar dediniz"; röntgenci "her şeyi", "atleti niye", "atlet her şeyi mi"
    p_spk = (th - 0.05 < t < thr - 0.1) or (t7 - 0.05 < t < T("atlet", t7) - 0.1)
    hasta(ctx, 330, 880, 0.66, t, ep.M(t) if p_spk else 0.0, look=(0.6, 0), atlet=not bare, bare=bare,
          wide=1.3 if ta < t < t7 else 1.0, blush=bare)
    rontgenci(ctx, 790, 880, 0.6, t, 0.0 if p_spk else ep.M(t), look=(-0.6, 0.3 if bare else 0),
              cool=t < ta, wide=1.4 if ta < t < t7 + 0.3 else 1.0)
    if bare and t < t7 + 1.0:                                              # yere düşen atlet
        ctx.save(); ctx.translate(540, 1340); ctx.rotate(0.3)
        ctx.move_to(-90, 60); ctx.line_to(-80, -40); ctx.curve_to(-30, 10, 30, 10, 80, -40); ctx.line_to(90, 60); ctx.close_path()
        fs(ctx, WHITE, 5); ctx.restore()
    vignette(ctx)
    if t < thr - 0.05:
        speech(ctx, 360, 380, 520, 160, (330, 560), "HER ŞEYİ Mİ?", c2=INK, size=62)
    elif t < ta - 0.05:
        speech(ctx, 720, 380, 520, 160, (790, 560), "HER ŞEYİ!", size=70)
    elif t < t7 - 0.05:
        speech(ctx, 640, 380, 780, 180, (790, 560), "ATLETİ", "NİYE ÇIKARDIN?!", size=60)
    elif t < T("atlet", t7) - 0.05:
        speech(ctx, 400, 380, 720, 180, (330, 560), "Siz 'HER ŞEYİ", "ÇIKAR' dediniz!", c2=INK, size=56)
    else:
        speech(ctx, 640, 380, 780, 180, (790, 560), "ATLET", "HER ŞEY Mİ?!", size=66)


def s_namus(ctx, t, ep):          # kardeşim bizim orada atlet her şey, kilot namus
    bg_burst(ctx, "#f3dcb4", "#c98b58")
    hatch(ctx, 0, 0, W, H, 0.05)
    t8 = SEG[8]
    hasta(ctx, 300, 1000, 0.62, t, ep.M(t), look=(0.5, -0.1), atlet=True, angry=0.3)
    rrect(ctx, 560, 560, 460, 600, 20); fs(ctx, "#fdf6e3", 8)
    text(ctx, "BİZİM ORADA", 790, 640, 44, PAL["red"], None)
    ctx.set_source_rgb(*rgb(INK)); ctx.rectangle(590, 670, 400, 6); ctx.fill()
    if t > T("atlet", t8) - 0.05:
        text(ctx, "ATLET =", 720, 780, 50, INK, None)
        stamp(ctx, t, T("her", t8), "HER ŞEY", 790, 860, 54, "#2f5f9e", 0.05)
    if t > T("kilot", t8) - 0.05:
        text(ctx, "KİLOT =", 720, 990, 50, INK, None)
        stamp(ctx, t, T("namus", t8), "NAMUS", 790, 1070, 70, PAL["red"], -0.08)
    vignette(ctx)
    pop_text(ctx, t, t8 + 0.05, "KARDEŞİM!", 540, 330, 92, "#ffffff")


def s_daya(ctx, t, ep):           # hadi daya — neyi dayayım — çeneni daya
    rontgen_bg(ctx, t)
    plate(ctx, 540, 820)
    tc = T("çeneni", SEG[9])
    k = min(1, max(0, (t - tc) / 0.4))
    hasta(ctx, 540, 900 - 40 * ease(k), 0.62, t, 0.0, look=(0, -0.2), bare=True, wide=1.3, blush=True, tilt=-0.15 * ease(k))
    rontgenci(ctx, 900, 900, 0.5, t, ep.M(t) if t < T("neyi", SEG[9]) - 0.1 or t > tc - 0.1 else 0.0, look=(-0.6, 0), cool=False)
    vignette(ctx)
    tn = T("neyi", SEG[9])
    if t < tn - 0.05:
        speech(ctx, 640, 360, 540, 160, (880, 560), "HADİ DAYA!", size=72)
    elif t < tc - 0.05:
        speech(ctx, 400, 360, 560, 160, (540, 560), "NEYİ?!", c2=INK, size=86)
        for j in range(3):
            text(ctx, "?", 380 + j * 120, 620 + 20 * math.sin(t * 8 + j), 70, "#ffd23f", INK, 6)
    else:
        speech(ctx, 640, 360, 640, 160, (880, 560), "ÇENENİ DAYA!", size=68)


def s_nefes(ctx, t, ep):          # hadi çabuk nefes al tut dur çık dışarı — sonuç doktorun ekranında
    t10 = SEG[10]; ts = T("sonuç", t10)
    if t < ts - 0.05:
        rontgen_bg(ctx, t)
        plate(ctx, 540, 820)
        puff = 1.0 + (0.12 if T("nefes", t10) < t < T("çık", t10) else 0.0)
        ctx.save(); ctx.translate(540, 1000); ctx.scale(puff, 1.0); ctx.translate(-540, -1000)
        hasta(ctx, 540, 860, 0.62, t, 0.0, look=(0, 0), bare=True, wide=1.5, blush=t > T("tut", t10))
        ctx.restore()
        if (int(t * 6) % 2) == 0 and T("tut", t10) < t < T("çık", t10):     # flaş
            ctx.set_source_rgba(1, 1, 1, 0.18); ctx.paint()
        vignette(ctx)
        cmds = [("NEFES AL!", "nefes", 300, 300), ("TUT!", "tut", 820, 330), ("DUR!", "dur", 300, 1320),
                ("ÇIK DIŞARI!", "çık", 760, 1350)]
        for s, tok, xx, yy in cmds:
            stamp(ctx, t, T(tok, t10), s, xx, yy, 64, PAL["red"] if tok != "çık" else "#2f5f9e", -0.12 + 0.08 * (xx > 540))
        return
    oda_bg(ctx, t)

    def scr(c, x, y):
        c.save(); c.translate(x, y)
        c.rectangle(-140, -90, 280, 180); c.set_source_rgb(*rgb("#0d1a22")); c.fill()
        c.set_source_rgba(0.85, 0.92, 1, 0.9); c.set_line_width(5)
        c.arc(0, -40, 22, 0, 2 * math.pi); c.stroke()
        for k in range(5):
            c.move_to(-60, -5 + k * 16); c.curve_to(-20, 5 + k * 16, 20, 5 + k * 16, 60, -5 + k * 16); c.stroke()
        c.restore()
    desk(ctx, screen=scr)
    doktor(ctx, 360, 870, 0.62, t, 0.0, look=(0.7, -0.1))
    hasta(ctx, 120, 1000, 0.5, t, 0.0, look=(0.8, 0), wide=1.2)
    vignette(ctx)
    pop_text(ctx, t, ts, "SONUÇ: DOKTORUN EKRANINDA", 540, 300, 48, "#ffd23f")
    text(ctx, "(SANA GÖSTERİLMEZ)", 540, 390, 40, "#ffffff", INK, 7)


def s_siradaki(ctx, t, ep):       # niye böyle sert davranıyorsunuz insana — sıradaki
    oda_bg(ctx, t)
    t11 = SEG[11]; tsr = T("sıradaki", t11)
    desk(ctx)
    doktor(ctx, 360, 870, 0.62, t, ep.M(t) if t > tsr - 0.1 else 0.0, look=(0.6, 0) if t < tsr else (-0.6, -0.3),
           angry=0.6 if t > tsr else 0.0)
    k = min(1, max(0, (t - tsr - 0.4) / 0.7))
    hasta(ctx, 860 + 500 * ease(k), 960, 0.62, t, ep.M(t) if t < tsr - 0.1 else 0.0, look=(-0.6, 0),
          angry=0.6 if t < tsr else 0.0, wide=1.3 if t > tsr else 1.0, legs_on=True)
    if t > tsr + 0.4 and k < 1:
        for j in range(3):
            ctx.set_source_rgba(1, 1, 1, 0.7); ctx.rectangle(700 + 500 * ease(k) - 160 - j * 30, 900 + j * 60, 90, 10); ctx.fill()
    vignette(ctx)
    if t < tsr - 0.05:
        speech(ctx, 640, 380, 820, 180, (820, 600), "Niye böyle SERT", "davranıyorsunuz?!", c2=INK, size=54)
    else:
        pop_text(ctx, t, tsr, "SIRADAKİ!", 540, 360, 120, "#ffd23f")


def s_koc(ctx, t, ep):            # yaşam koçları: sen çok özelsin, senden bir tane daha yok — devlet hastaneleri senden dolu
    t12 = SEG[12]; t13 = SEG[13]; td = T("devlet", t13)
    if t < td - 0.05:
        studio_bg(ctx)
        g = cairo.RadialGradient(540, 700, 40, 540, 700, 700)
        g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.45); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
        ctx.set_source(g); ctx.paint()
        man(ctx, 540, 860, 0.66, t, 0.0, look=(0, 0.1), shirt="#c2477a", hair="short", moustache=False, smile=1.0)
        legs(ctx, 540, 860 + 300 * 0.66, 0.66, "#efefe8")
        arm(ctx, 540 + 100 * 0.66, 860 + 120 * 0.66, 540 + 230 * 0.66, 860 - 150 * 0.66, 0.66, sleeve="#c2477a")
        rrect(ctx, 140, 230, 800, 100, 50); fs(ctx, "#fff4d6", 6)
        text(ctx, "YAŞAM KOÇU SEMİNERİ", 540, 298, 46, "#c2477a", None)
        for j in range(5):
            a = t * 2 + j * 1.25
            text(ctx, "★", 540 + 330 * math.cos(a), 760 + 200 * math.sin(a), 56, "#ffd23f", None, 0)
        vignette(ctx)
        if t > T("sen", t12 + 0.5) - 0.05 and t < T("nereye", t12) - 0.05:
            speech(ctx, 540, 520, 820, 170, (540, 700), "SEN ÇOK ÖZELSİN!", "Senden bir tane daha yok!", c2="#c2477a", size=50)
        elif t > T("nereye", t12) - 0.05:
            pop_text(ctx, t, T("nereye", t12), "NEREDE YOK?!", 540, 520, 96, "#ffd23f")
        else:
            pop_text(ctx, t, t12 + 0.3, "GAZ VERİYORLAR…", 540, 520, 70, "#ffffff")
        return
    # devlet hastanesi bekleme salonu: herkes aynı adam
    koridor_bg(ctx, t, "POLİKLİNİK")
    rrect(ctx, 80, 220, 380, 150, 12); fs(ctx, "#1d1a18", 6)
    n = 846 + int(max(0, t - td) * 7)
    text(ctx, f"SIRA: {n}", 270, 318, 60, "#ff5a4a", None)
    for row, (yy, sc) in enumerate(((820, 0.38), (1000, 0.45), (1200, 0.52))):
        for c in range(5 - row):
            xx = 120 + c * (900 / (4 - row + 0.001)) if row < 2 else 220 + c * 320
            if xx > 1000:
                continue
            hasta(ctx, xx, yy, sc, t, 0.0, look=(math.sin(t * 2 + c + row) * 0.5, 0), legs_on=False, wide=1.0 + 0.2 * ((c + row) % 2))
    vignette(ctx)
    pop_text(ctx, t, td, "SENDEN DOLU!", 540, 520, 110, "#ffd23f")


def s_ego(ctx, t, ep):            # ne zaman egom şişse hemen devlet hastanesinden randevu alıyorum (döngü: koridor kapısı)
    t14 = SEG[14]; th = T("hemen", t14)
    koridor_bg(ctx, t)
    if t < th:
        e = min(1, max(0, (t - T("egom", t14)) / 0.7))
        hasta(ctx, 360, 860, 0.62, t, ep.M(t), look=(0.3, -0.2), smile=0.8, ego=ease(e))
        if e > 0:
            pop_text(ctx, t, T("egom", t14), "EGO ŞİŞTİ!", 380, 560, 80, "#ffd23f")
    else:
        k = min(1, (t - th) / 0.6)
        hasta(ctx, 360, 860, 0.62, t, ep.M(t), look=(0.6, 0), smile=0.2, ego=1 - ease(k))
        # telefonla randevu
        rrect(ctx, 760, 960, 240, 380, 30); fs(ctx, "#2f3640", 7)
        ctx.rectangle(782, 1000, 196, 290); ctx.set_source_rgb(*rgb("#d8ecf2")); ctx.fill()
        text(ctx, "MHRS", 880, 1060, 40, "#2f5f9e", None)
        text(ctx, "RANDEVU", 880, 1130, 32, INK, None)
        text(ctx, "✓", 880, 1230, 80, "#2f7a4a", None)
        pop_text(ctx, t, th, "İLACI: DEVLET HASTANESİ", 540, 600, 60, "#ffffff")
    vignette(ctx)
    if t > ep.end - 2.4:
        text(ctx, "Senin en uzun sıran kaç saat? ↓", 540, 1690, 50, "#ffd23f", INK, 7)


SCENES = [(0, s_kapi), (SEG[1] - 0.05, s_muhakeme), (SEG[2] - 0.05, s_barkod), (SEG[4] - 0.05, s_nerede),
          (SEG[5] - 0.05, s_havali), (SEG[6] - 0.05, s_atlet), (SEG[8] - 0.05, s_namus), (SEG[9] - 0.05, s_daya),
          (SEG[10] - 0.05, s_nefes), (SEG[11] - 0.05, s_siradaki), (SEG[12] - 0.05, s_koc), (SEG[14] - 0.05, s_ego)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
