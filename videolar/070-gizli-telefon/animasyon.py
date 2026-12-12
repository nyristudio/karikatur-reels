import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

# Kaynak: TikTok @asker.kolisi 7402510080458951944 — "Oyuncu Toygan Avanoğlu'nun Güldüren Askerlik Anısı"
# (asıl kayıt: YouTube / Son Kabile "İşin İçinden"). src_cut.mp4 / tr_cut.json: kes.py ile sessizlik + basketbol arası kesildi (41,28 sn)
D = "/tmp/claude-0/w/ep"
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 41.28, {})
HOOK = ("Askerde gizli telefon soktu…", "ONU KİM YAKALATTI DERSİN?!")
T = ep.wt
CAMO = "#6b7a45"
SK = "#e6b08a"
ANNE_SCARF = "#b0483c"

# Kim konuşuyor (ağız hareketi): A = anlatıcı Sabri (asker), Y = yüzbaşı, M = anne, N = nizamiye nöbetçisi
SPANS = [(9.80, 10.55, "Y"), (23.25, 25.65, "Y"), (34.35, 34.95, "Y"), (27.55, 29.10, "M"), (29.45, 33.10, "N"),
         (35.45, 36.75, "M"), (38.00, 41.28, "M")]


def who(t):
    for a, b, k in SPANS:
        if a <= t <= b:
            return k
    return "A"


def MM(k):
    return lambda t: ep.M(t) if who(t) == k else 0.0


MA, MY, MMo, MN = MM("A"), MM("Y"), MM("M"), MM("N")


# ------------------------------------------------------------------ karakterler
def soldier(ctx, x, y, s, t, m=None, look=(0, 0), smile=0.3, wide=1.0, sweat=False, salute=False, angry=0.0,
            hearts=0.0, legs_on=True, phone=False, helmet=False, blush=False):
    if legs_on:
        legs(ctx, x, y + 300 * s, s, "#56633a", shoes="#1b1b1b")
    body(ctx, x, y + 70 * s, s, CAMO)
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    for k in range(7):
        ell(ctx, -90 + (k * 53) % 180, 60 + (k * 71) % 170, 26, 16); ctx.set_source_rgba(0.25, 0.3, 0.15, 0.55); ctx.fill()
    rrect(ctx, 25, 40, 80, 24, 4); fs(ctx, "#f4f1ea", 3)        # isim bandı
    ctx.restore()
    head(ctx, x, y - 30 * s, s, SK, MA(t) if m is None else m, look, cap=not helmet, smile=smile, wide=wide,
         angry=angry, blush=blush)
    if helmet:
        ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
        ctx.move_to(-110, -20); ctx.curve_to(-110, -150, 110, -150, 110, -20); ctx.close_path(); fs(ctx, "#56633a", 6)
        ctx.restore()
    if salute:
        arm(ctx, x + 110 * s, y + 100 * s, x + 80 * s, y - 70 * s, s, CAMO, SK)
    if phone:
        phone_hand(ctx, x - 95 * s, y - 20 * s, s * 1.3, side=-1, skin=SK)
    if sweat:
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1
            ctx.set_source_rgba(0.5, 0.8, 1, 1 - ph); ell(ctx, x + 100 * s, y - 80 * s + ph * 120 * s, 10 * s, 16 * s); ctx.fill()
    if hearts > 0:
        for k in range(4):
            ph = (t * 0.9 + k / 4) % 1
            heart(ctx, x + (-120 + k * 80) * s, y - (150 + 260 * ph) * s, 26 * s * hearts, 1 - ph)


def yuzbasi(ctx, x, y, s, t, m=None, look=(0, 0), angry=0.6, smile=-0.2, point=False, wide=1.0, kick=0.0):
    # bacaklar: kick>0 iken sağ ayak öne fırlar
    for sg in (-1, 1):
        ctx.save()
        if sg < 0 and kick > 0:
            ctx.translate(x - 52 * s, y + 300 * s); ctx.rotate(1.1 * kick); ctx.translate(-x + 52 * s, -y - 300 * s)
        ctx.translate(x + sg * 52 * s, y + 300 * s); ctx.scale(s, s)
        rrect(ctx, -38, 0, 76, 250, 26); fs(ctx, "#4b5730", 6)
        ell(ctx, sg * 16, 258, 66, 30); fs(ctx, "#111111", 5)
        ctx.restore()
    body(ctx, x, y + 70 * s, s, "#5d6b3a")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    for sg in (-1, 1):
        rrect(ctx, sg * 95 - 30, 10, 60, 24, 6); fs(ctx, "#d9a441", 4)
        for j in range(3):   # yüzbaşı: 3 yıldız
            ell(ctx, sg * 95 - 18 + j * 18, 22, 5, 5); ctx.set_source_rgb(*rgb("#fff3a0")); ctx.fill()
    for k in range(3):
        ell(ctx, -60 + k * 22, 90, 9, 9); fs(ctx, PAL["red"], 2)
    ctx.restore()
    head(ctx, x, y - 30 * s, s, "#d9976b", MY(t) if m is None else m, look, cap=True, moustache=True, angry=angry,
         smile=smile, wide=wide)
    if point:
        arm(ctx, x - 110 * s, y + 100 * s, x - 260 * s, y + 40 * s, s, "#5d6b3a", "#d9976b")


def anne(ctx, x, y, s, t, m=None, look=(0, 0), angry=0.0, smile=0.2, wide=1.0, phone=True, cord=True):
    body(ctx, x, y + 70 * s, s, "#7a5c8a")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    for k in range(9):
        ell(ctx, -100 + (k * 47) % 200, 50 + (k * 83) % 190, 10, 10); ctx.set_source_rgba(1, 0.9, 0.6, 0.6); ctx.fill()
    ctx.restore()
    head(ctx, x, y - 30 * s, s, "#efc39e", MMo(t) if m is None else m, look, scarf=ANNE_SCARF, angry=angry,
         smile=smile, wide=wide, blush=True)
    if phone:   # ev telefonu ahizesi
        hx, hy = x + 100 * s, y - 20 * s
        arm(ctx, x + 110 * s, y + 140 * s, hx, hy + 50 * s, s, "#7a5c8a", "#efc39e", lw=40)
        ctx.save(); ctx.translate(hx, hy); ctx.scale(s, s); ctx.rotate(0.2)
        rrect(ctx, -22, -80, 44, 160, 20); fs(ctx, "#c8553d", 5)
        ell(ctx, 0, -80, 34, 24); fs(ctx, "#c8553d", 5); ell(ctx, 0, 80, 34, 24); fs(ctx, "#c8553d", 5)
        ctx.restore()
        if cord:
            ctx.set_source_rgb(*rgb("#8a2f22")); ctx.set_line_width(5 * s)
            ctx.move_to(hx, hy + 90 * s)
            for k in range(10):
                ctx.line_to(hx + 20 * s * (1 if k % 2 else -1), hy + (110 + k * 22) * s)
            ctx.stroke()


def boot(ctx, x, y, s, phone_in=0.0, glow=False):
    """Büyük asker postalı (yandan)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-90, -300); ctx.line_to(90, -300); ctx.line_to(100, 40); ctx.line_to(260, 70); ctx.curve_to(300, 90, 300, 160, 260, 170)
    ctx.line_to(-110, 170); ctx.close_path(); fs(ctx, "#2a2522", 7)
    ctx.rectangle(-115, 140, 390, 34); ctx.set_source_rgb(*rgb("#111111")); ctx.fill()
    for k in range(6):   # bağcık
        ctx.set_source_rgb(*rgb("#8a7a5a")); ctx.set_line_width(6)
        ctx.move_to(-60, -260 + k * 50); ctx.line_to(60, -240 + k * 50); ctx.stroke()
    ell(ctx, 0, -300, 92, 22); fs(ctx, "#151210", 6)
    if glow:
        ctx.set_source_rgba(0.6, 0.9, 1, 0.45 + 0.25 * math.sin(NOW_T[0] * 10)); ell(ctx, 0, -300, 80, 18); ctx.fill()
    ctx.restore()


NOW_T = [0.0]


def phone_obj(ctx, x, y, s, rot=0.0, on=False, lines=None, hi=None):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -110, -200, 220, 400, 34); fs(ctx, "#2f3640", 7)
    rrect(ctx, -92, -170, 184, 320, 16)
    ctx.set_source_rgb(*rgb("#cfe9f7" if on else "#101418")); ctx.fill()
    if on and lines:
        for i, l in enumerate(lines):
            yy = -130 + i * 62
            if hi == i:
                rrect(ctx, -86, yy - 30, 172, 54, 10); ctx.set_source_rgb(*rgb("#ffd23f")); ctx.fill()
            text(ctx, l, 0, yy + 12, 32, INK, None)
    ell(ctx, 0, 176, 16, 16); fs(ctx, "#555b66", 3)
    ctx.restore()


def stars(ctx, x, y, t, n=5, r=90):
    for k in range(n):
        a = t * 4 + k * 2 * math.pi / n
        sx, sy = x + math.cos(a) * r, y + math.sin(a) * r * 0.4
        ctx.save(); ctx.translate(sx, sy); ctx.rotate(a)
        ctx.move_to(0, -22)
        for j in range(1, 10):
            rr = 22 if j % 2 == 0 else 9
            ctx.line_to(rr * math.sin(j * math.pi / 5), -rr * math.cos(j * math.pi / 5))
        ctx.close_path(); fs(ctx, "#ffd23f", 3); ctx.restore()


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


# ------------------------------------------------------------------ arka planlar
def kogus_bg(ctx, t):
    bg_flat(ctx, "#d8c39a")
    for y in range(80, 1250, 90):
        ctx.rectangle(0, y, W, 4); ctx.set_source_rgba(0.45, 0.35, 0.2, 0.25); ctx.fill()
    # ranzalar
    for x0 in (40, 760):
        ctx.set_source_rgb(*rgb("#5a5f52")); ctx.set_line_width(14)
        for xx in (x0, x0 + 280):
            ctx.move_to(xx, 420); ctx.line_to(xx, 1260); ctx.stroke()
        for yy in (620, 1000):
            rrect(ctx, x0 - 10, yy, 300, 60, 10); fs(ctx, "#4f5b3a", 5)
            rrect(ctx, x0 + 10, yy - 30, 90, 40, 12); fs(ctx, "#f4f1ea", 4)
    rrect(ctx, 330, 170, 420, 110, 14); fs(ctx, "#5d6b3a", 6)
    text(ctx, "KOĞUŞ", 540, 248, 60, "#f6ecd6", None)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#7c6a4f")); ctx.fill()
    for k in range(8):
        ctx.rectangle(k * 140, 1250, 4, 670); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.06)


def plac_bg(ctx, t):
    """İçtima alanı: bayrak direği, kışla binası, asfalt."""
    g = cairo.LinearGradient(0, 0, 0, 900)
    g.add_color_stop_rgb(0, *rgb("#f3dcb4")); g.add_color_stop_rgb(1, *rgb("#e9c99a"))
    ctx.set_source(g); ctx.paint()
    rrect(ctx, 60, 420, 960, 520, 8); fs(ctx, "#cfae7d", 6)
    for k in range(6):
        rrect(ctx, 110 + k * 155, 520, 90, 120, 6); fs(ctx, "#8fb3c0", 4)
        rrect(ctx, 110 + k * 155, 720, 90, 120, 6); fs(ctx, "#8fb3c0", 4)
    ctx.set_source_rgb(*rgb("#6b6b6b")); ctx.set_line_width(12); ctx.move_to(960, 940); ctx.line_to(960, 160); ctx.stroke()
    wv = math.sin(t * 5) * 12
    ctx.move_to(966, 170); ctx.curve_to(1010, 160 + wv, 1040, 190 - wv, 1075, 175); ctx.line_to(1075, 265)
    ctx.curve_to(1040, 280 - wv, 1010, 250 + wv, 966, 260); ctx.close_path(); fs(ctx, "#d63a2f", 4)
    ctx.rectangle(0, 940, W, 980); ctx.set_source_rgb(*rgb("#8e877c")); ctx.fill()
    for k in range(5):
        ctx.rectangle(0, 1000 + k * 170, W, 6); ctx.set_source_rgba(1, 1, 1, 0.15); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.06)


def nizamiye_bg(ctx, t, x0, y0, w, h):
    ctx.save(); ctx.rectangle(x0, y0, w, h); ctx.clip()
    ctx.set_source_rgb(*rgb("#e9c99a")); ctx.paint()
    # kulübe
    rrect(ctx, x0 + 60, y0 + 140, w - 120, h - 160, 10); fs(ctx, "#cfd6b8", 6)
    rrect(ctx, x0 + w / 2 - 230, y0 + 60, 460, 100, 12); fs(ctx, "#5d6b3a", 6)
    text(ctx, "NİZAMİYE", x0 + w / 2, y0 + 132, 56, "#f6ecd6", None)
    for k in range(int(w // 120) + 1):   # kırmızı-beyaz bariyer
        ctx.rectangle(x0 + k * 120, y0 + h - 80, 60, 30); ctx.set_source_rgb(*rgb("#c8553d")); ctx.fill()
        ctx.rectangle(x0 + k * 120 + 60, y0 + h - 80, 60, 30); ctx.set_source_rgb(*rgb("#f4f1ea")); ctx.fill()
    ctx.restore()


def ev_bg(ctx, t, x0, y0, w, h):
    ctx.save(); ctx.rectangle(x0, y0, w, h); ctx.clip()
    ctx.set_source_rgb(*rgb(PAL["wall"])); ctx.paint()
    for yy in range(int(y0) + 30, int(y0 + h), 100):
        for xx in range(30 + (yy // 100 % 2) * 60, W, 120):
            ell(ctx, xx, yy, 8, 12); ctx.set_source_rgba(0.6, 0.4, 0.25, 0.25); ctx.fill()
    clock(ctx, x0 + w - 140, y0 + 140, 70, (t / 60) % 12, (t * 2) % 60)
    rrect(ctx, x0 + 60, y0 + 90, 220, 160, 8); fs(ctx, "#8a5a2b", 9)      # çerçeve: asker oğlu fotoğrafı
    ctx.save(); ctx.rectangle(x0 + 72, y0 + 102, 196, 136); ctx.clip()
    ctx.set_source_rgb(*rgb("#cfe0c8")); ctx.paint()
    head(ctx, x0 + 170, y0 + 190, 0.5, SK, 0.0, (0, 0), cap=True, smile=0.6)
    ctx.restore()
    # berjer
    rrect(ctx, x0 + 80, y0 + h - 330, w - 160, 260, 60); fs(ctx, "#8c2f3a", 6)
    ctx.rectangle(x0, y0 + h - 80, w, 80); ctx.set_source_rgb(*rgb("#a8553e")); ctx.fill()
    for k in range(3):
        ctx.rectangle(x0, y0 + h - 70 + k * 22, w, 8); ctx.set_source_rgba(0.95, 0.8, 0.5, 0.4); ctx.fill()
    ctx.restore()


def split_line(ctx, y):
    ctx.rectangle(0, y - 9, W, 18); ctx.set_source_rgb(*rgb(INK)); ctx.fill()


# ------------------------------------------------------------------ sahneler
def s_postal(ctx, t, ep):        # Askerde gizli telefon soktuk. Postalın içine koyuyoruz. Telefon kapalı tabii.
    kogus_bg(ctx, t)
    zm = 1.0 + 0.06 * min(1, t / 3.0)
    ctx.save(); ctx.translate(540, 1100); ctx.scale(zm, zm); ctx.translate(-540, -1100)
    tp = T("Postalın")
    ent = ease(min(1, t / 0.6))
    soldier(ctx, 330 - (1 - ent) * 500, 760, 0.95, t, look=(0.6, 0.2), smile=0.8)
    boot(ctx, 720, 1180, 0.95, glow=t > tp + 0.6)
    # telefon: elden postala
    if t < tp:
        phone_obj(ctx, 470, 900 + 10 * math.sin(t * 6), 0.45, rot=0.2, on=True, lines=["📞"])
    else:
        u = ease(min(1, (t - tp) / 0.6))
        if u < 1:
            phone_obj(ctx, 470 + 250 * u, 900 - 120 * math.sin(u * math.pi) + 6 * u * 0, 0.45 * (1 - 0.3 * u), rot=0.2 + 2.6 * u, on=True, lines=["📞"])
    ctx.restore()
    vignette(ctx)
    pop_text(ctx, t, T("gizli"), "GİZLİ TELEFON!", 540, 560, 92, "#ffd23f", rot=-0.05)
    if t > tp + 0.2:
        stamp(ctx, t, tp + 0.2, "POSTALIN İÇİNDE", 700, 720, 52, col="#ffffff", rot=0.06)


def s_rehber(ctx, t, ep):        # Telefon kapalı tabii. Arada açıyoruz. Numarada annem de var.
    bg_burst(ctx, "#cfe0c8", "#5d6b3a")
    hatch(ctx, 0, 0, W, H, 0.05)
    ta = T("Arada")
    on = t > ta + 0.2
    phone_obj(ctx, 540, 950, 1.9, rot=0.03 * math.sin(t * 2), on=on, lines=["REHBER", "Kantin", "Berber", "Annem ❤"],
              hi=3 if t > T("annem") else None)
    vignette(ctx)
    if not on:
        stamp(ctx, t, T("kapalı"), "KAPALI", 540, 400, 90, col="#ffffff", rot=-0.08)
    else:
        pop_text(ctx, t, ta, "ARADA AÇIYORUZ…", 540, 330, 76, "#ffffff")
    if t > T("annem"):
        stamp(ctx, t, T("annem"), "ANNEM DE VAR!", 540, 470, 64, col="#ffd23f", rot=0.05)


def s_ictima(ctx, t, ep):        # Öğlen içtiması. Yüzbaşı geldi. "Sabri!" İlk ismim Sabri benim… Sabri Toygan.
    plac_bg(ctx, t)
    ty = T("Yüzbaşı")
    # sıradaki askerler (Sabri ortada)
    for i, x in enumerate((110, 300, 680)):
        soldier(ctx, x, 1060, 0.55, t, m=0.0, look=(0.3, 0), smile=0.1)
    ts = T("Sabri")
    soldier(ctx, 490, 1040, 0.62, t, look=(0.5, 0) if t > ty else (0, 0), smile=0.5 if t < ts else -0.1,
            wide=1.3 if t > ts else 1.0)
    if t > ty:
        k = ease(min(1, (t - ty) / 0.8))
        yuzbasi(ctx, 1300 - 390 * k, 920, 0.78, t, look=(-0.6, 0), angry=0.7, point=t > ts)
    vignette(ctx)
    pop_text(ctx, t, T("içtiması"), "ÖĞLEN İÇTİMASI", 540, 560, 64, "#ffffff")
    if t > ts:
        pop_text(ctx, t, ts, "SABRİ!", 820, 690, 100, "#e8433f", rot=0.05)
    ti = T("İlk", ts)
    if t > ti:
        card(ctx, t, ti, 400, 760, 520, 150)
        if t > ti + 0.15:
            text(ctx, "İSİM BANDI:", 400, 735, 34, "#6b5a49", None)
            text(ctx, "SABRİ TOYGAN" if t > T("Toygan") else "SABRİ", 400, 795, 56, INK, None)


def s_buyurun(ctx, t, ep):       # Buyurun efendim, şey neydi? Emredersiniz. Buyurun dedim. Buyurun oldu.
    plac_bg(ctx, t)
    tb = T("Buyurun")
    te = T("Emredersiniz", tb)
    yuzbasi(ctx, 790, 900, 0.95, t, m=0.0, look=(-0.6, 0), angry=1.0 if t > tb + 0.5 else 0.6, wide=1.2 if t > tb + 0.3 else 1.0)
    soldier(ctx, 300, 920, 0.95, t, look=(0.5, 0), smile=0.9 if t < te else -0.3, salute=t > te,
            sweat=t > T("şey", tb))
    vignette(ctx)
    tb2 = T("Buyurun", te)
    if t < te:
        bubble(ctx, 400, 470, 680, 150, (320, 640))
        text(ctx, "BUYURUN EFENDİM?", 400, 490, 50, INK, None)
        if t > T("şey", tb):
            text(ctx, "?", 120, 720 + 10 * math.sin(t * 8), 110, "#ffd23f", INK, 8)
    elif t < tb2:
        pop_text(ctx, t, te, "EMREDERSİNİZ!", 540, 420, 96, "#ffffff")
    else:
        pop_text(ctx, t, tb2, "\"BUYURUN\" MU?!", 540, 380, 90, "#ffd23f", rot=0.04)
        stamp(ctx, t, T("oldu", tb2), "ASKERDE OLMAZ!", 540, 560, 62, col="#e8433f", rot=-0.06)


def s_hayatim(ctx, t, ep):       # Efendim hayatım dedim. O da ayağıma vurdu. Emredersiniz komutanım dedim.
    plac_bg(ctx, t)
    th = T("Efendim", 18.0)
    tv = T("ayağıma", th)
    te = T("Emredersiniz", th)
    kick = 0.0
    if tv - 0.25 < t < tv + 0.5:
        kick = math.sin(min(1, (t - tv + 0.25) / 0.75) * math.pi)
    yuzbasi(ctx, 700, 900, 0.95, t, m=0.0, look=(-0.6, 0.1), angry=1.0, wide=1.5 if t < tv else 1.1, kick=kick)
    ow = t > tv and t < te
    soldier(ctx, 300, 920 - (40 if ow else 0), 0.95, t, look=(0.5, -0.2 if t < tv else 0), smile=1.0 if t < tv else -0.6,
            wide=1.0 if t < tv else 1.5, hearts=1.0 if t < tv else 0.0, salute=t > te, blush=t < tv)
    if ow:
        stars(ctx, 320, 1400, t, 5, 110)
    vignette(ctx)
    if t < tv:
        pop_text(ctx, t, th, "EFENDİM HAYATIM!", 540, 400, 90, "#ff8fb1", rot=-0.04)
    elif t < te:
        pop_text(ctx, t, tv, "TAK!", 400, 1080, 120, "#ffd23f", rot=-0.1)
        stamp(ctx, t, tv + 0.1, "AYAĞINA VURDU!", 540, 420, 70, col="#e8433f", rot=0.05)
    else:
        pop_text(ctx, t, te, "EMREDERSİNİZ KOMUTANIM!", 540, 400, 66, "#ffffff")


def s_annen(ctx, t, ep):         # Annen arıyormuş. Açmıyormuşsun telefonunu dedi. Nasıl ya dedim, nizamiyeyi aramış.
    plac_bg(ctx, t)
    ta = T("Annen")
    tn = T("Nasıl", ta)
    tz = T("nizamiyeyi", ta)
    yuzbasi(ctx, 790, 900, 0.95, t, look=(-0.6, 0), angry=0.8, point=True)
    soldier(ctx, 300, 920, 0.95, t, look=(0.4, 0.1), smile=-0.6, wide=1.5, sweat=True)
    # düşünce balonu: postaldaki telefon
    if t > T("Açmıyormuşsun", ta):
        bubble(ctx, 270, 560, 340, 260, (300, 720))
        boot(ctx, 250, 640, 0.42, glow=True)
    vignette(ctx)
    if t < T("Açmıyormuşsun", ta):
        pop_text(ctx, t, ta, "ANNEN ARIYORMUŞ!", 540, 330, 86, "#ffd23f")
    elif t < tn:
        pop_text(ctx, t, T("Açmıyormuşsun", ta), "TELEFONUNU AÇMIYORMUŞSUN!", 540, 330, 56, "#ffffff")
    elif t < tz:
        pop_text(ctx, t, tn, "NASIL YA?!", 760, 330, 96, "#ffffff", rot=0.05)
    else:
        pop_text(ctx, t, tn, "NASIL YA?!", 760, 330, 96, "#ffffff", rot=0.05)
        stamp(ctx, t, tz, "NİZAMİYEYİ ARAMIŞ!", 680, 690, 58, col="#e8433f", rot=-0.05)


def s_nizamiye(ctx, t, ep):      # (Anne) Oğlumu arıyorum, telefonunu açmıyor. (Nöbetçi) Tamam, biz hallederiz teyzeciğim…
    tm = SPANS[3][0]
    tn = T("Tamam")
    ev_bg(ctx, t, 0, 0, W, 900)
    anne(ctx, 540, 400, 0.85, t, look=(0, 0.2), angry=0.6 if t < tn else 0.2, smile=-0.3 if t < tn else 0.2, wide=1.2)
    nizamiye_bg(ctx, t, 0, 900, W, 1020)
    soldier(ctx, 540, 1200, 0.85, t, m=MN(t), look=(0.1, 0), smile=0.6 if t > tn else 0.0, sweat=t > tn, phone=True,
            helmet=True, legs_on=False)
    rrect(ctx, 160, 1400, 760, 100, 10); fs(ctx, "#6b4a2b", 6)     # kulübe masası
    split_line(ctx, 900)
    vignette(ctx)
    if t < tn:
        pop_text(ctx, t, tm, "OĞLUMU ARIYORUM!", 540, 130, 76, "#ffffff")
        if t > T("açmıyor", tm):
            stamp(ctx, t, T("açmıyor", tm), "AÇMIYOR!", 820, 760, 64, col="#e8433f", rot=0.08)
    else:
        bubble(ctx, 540, 1000, 820, 120, (540, 1130))
        text(ctx, "BİZ HALLEDERİZ TEYZECİĞİM!", 540, 1018, 46, INK, None)
        if t > T("merak", tn):
            pop_text(ctx, t, T("merak", tn), "MERAK ETMEYİN!", 540, 130, 76, "#ffffff")


def s_arama(ctx, t, ep):         # Aradım. "Anneni ara." Aradım. "Oğlum neredesin?" "Anne, askerdeyim dedim ya!"
    tar = T("Anneni")
    tq = T("Oğlum", tar)
    tk = T("Anne", tq)
    if t < tq:
        # yüzbaşı: anneni ara!
        plac_bg(ctx, t)
        yuzbasi(ctx, 790, 900, 0.95, t, look=(-0.6, 0), angry=0.7, point=t > tar)
        soldier(ctx, 300, 920, 0.95, t, look=(0.4, 0), smile=-0.2, sweat=True, phone=t > T("Aradım", tar))
        vignette(ctx)
        if t > tar:
            pop_text(ctx, t, tar, "ANNENİ ARA!", 540, 380, 100, "#ffd23f")
        else:
            pop_text(ctx, t, ep.wt("Aradım", 33.0), "ARADIM…", 540, 380, 90, "#ffffff")
    else:
        # bölünmüş ekran: anne evde ↔ Sabri içtima alanında yüzbaşının önünde
        ev_bg(ctx, t, 0, 0, W, 900)
        anne(ctx, 540, 400, 0.85, t, look=(0, 0.2), angry=0.9, wide=1.3, smile=-0.4)
        ctx.save(); ctx.rectangle(0, 900, W, 1020); ctx.clip()
        plac_bg(ctx, t)
        yuzbasi(ctx, 860, 1260, 0.7, t, m=0.0, look=(-0.6, 0), angry=0.5)
        soldier(ctx, 400, 1250, 0.8, t, look=(0.3, 0), smile=-0.5 if t < tk else 0.0, wide=1.4, phone=True,
                angry=0.6 if t > tk else 0.0)
        ctx.restore()
        split_line(ctx, 900)
        vignette(ctx)
        pop_text(ctx, t, tq, "OĞLUM NEREDESİN?!", 540, 130, 76, "#ffffff")
        if t > tk:
            card(ctx, t, tk, 540, 1050, 900, 170)
            if t > tk + 0.12:
                text(ctx, "ANNE, ASKERDEYİM!", 540, 1078, 76, PAL["red"], None)


def s_final(ctx, t, ep):         # "Cep telefonundan ne?" "Oğlum tamam, bir şey yok. Çok aradım" diyor.
    tc = T("Cep")
    to = T("Oğlum", tc)
    ev_bg(ctx, t, 0, 0, W, 900)
    anne(ctx, 540, 400, 0.85, t, look=(0, 0.2), angry=0.0 if t > to else 0.5, smile=0.7 if t > to else -0.2)
    ctx.save(); ctx.rectangle(0, 900, W, 1020); ctx.clip()
    kogus_bg(ctx, t)
    soldier(ctx, 380, 1250, 0.8, t, m=0.0, look=(0.3, 0.1), smile=-0.4, wide=0.8, phone=True)
    boot(ctx, 800, 1640, 0.6)
    ctx.restore()
    split_line(ctx, 900)
    vignette(ctx)
    if t < to:
        pop_text(ctx, t, tc, "CEP TELEFONUNDAN NE?", 540, 130, 66, "#ffffff")
    else:
        pop_text(ctx, t, to, "OĞLUM TAMAM, BİR ŞEY YOK!", 540, 130, 58, "#ffffff")
        if t > T("aradım", to):
            stamp(ctx, t, T("aradım", to), "SADECE ÇOK ARADIM!", 700, 760, 52, col="#e8433f", rot=0.06)
    if t > ep.end - 1.8:
        text(ctx, "Askerde gizli telefonun var mıydı?", 540, 1700, 40, "#ffd23f", INK, 7)


def _frame_wrap(f):
    def g(ctx, t):
        NOW_T[0] = t
        f(ctx, t)
    return g


SCENES = [(0, s_postal), (T("Telefon", 4.0) - 0.05, s_rehber), (T("Öğlen") - 0.05, s_ictima),
          (T("Buyurun") - 0.05, s_buyurun), (T("Efendim", 18.0) - 0.05, s_hayatim), (T("Annen") - 0.05, s_annen),
          (T("Oğlumu") - 0.05, s_nizamiye), (T("Çok", 33.0) - 0.05, s_arama), (T("Cep") - 0.05, s_final)]
run(ep, _frame_wrap(make_frame(ep, SCENES, HOOK)), sys.argv)
