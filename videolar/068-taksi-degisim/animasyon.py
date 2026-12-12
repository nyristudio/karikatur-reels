import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

# Kaynak: TikTok @tuzbiberstandup 7003241508463840514 — "Aranızda taksiye binebilen var mı? - Seda Yüz"
# src_cut.mp4 / tr_cut.json: kes.py ile kahkaha araları kısaltılmış ses (35,45 sn)
D = "/tmp/claude-0/w/ep"
FIX = {"Metrobüs'de": "Metrobüste", "Şimdi": "", "benim": "", "çıldınca": "binince", "çevirdiğim": "çevirdim,",
       "taksi": "TAKSİİ!"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 35.45, FIX)
HOOK = ("İstanbul'da taksi çevirdi…", "TAKSİCİ NE DEDİ?!")
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
SEGE = [s["w"][-1][1] for s in segs]
T = ep.wt

DRV = {7, 8, 9}
OFF = {1}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "D" if i in DRV else ("O" if i in OFF else "S")) for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MS = lambda t: ep.M(t) if who(t) == "S" else 0.0
MD = lambda t: ep.M(t) if who(t) == "D" else 0.0
MO = lambda t: ep.M(t) if who(t) == "O" else 0.0

YEL = "#f2c230"
HAIR = "#5a3424"


# ------------------------------------------------------------------ karakterler
def seda(ctx, x, y, s, t, m=None, look=(0, 0), arm_up=0.0, wind=0.0, legs_on=True, **hk):
    """Anlatıcı: topuz saç (turuncu toka), beyaz tişört, pembe çiçekli etek."""
    m = MS(t) if m is None else m
    if legs_on:
        legs(ctx, x, y + 300 * s, s, PAL["skin"], shoes="#c8553d", stance=0.8)
        ctx.save(); ctx.translate(x, y + 300 * s); ctx.scale(s, s)
        ctx.move_to(-125, -20); ctx.line_to(125, -20); ctx.line_to(165, 150); ctx.curve_to(60, 175, -60, 175, -165, 150)
        ctx.close_path(); fs(ctx, "#e27a92", 6)
        for k in range(16):
            ell(ctx, -130 + (k * 53) % 260, 10 + (k * 37) % 130, 7, 7); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.restore()
    body(ctx, x, y + 70 * s, s, "#f1efe6")
    if arm_up > 0:
        sx, sy = x + 110 * s, y + 110 * s
        ex, ey = x + (180 + 60 * arm_up) * s, y + (60 - 330 * arm_up) * s
        arm(ctx, sx, sy, ex, ey, s, sleeve="#f1efe6", skin=PAL["skin"], lw=40)
    # saç (arkası) + topuz
    wx = wind * 40 * math.sin(t * 20)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ell(ctx, wx * 0.5, -10, 100, 108); ctx.set_source_rgb(*rgb(HAIR)); ctx.fill()
    ell(ctx, 10 + wx, -150, 46, 40); fs(ctx, HAIR, 5)
    rrect(ctx, -22 + wx, -118, 60, 18, 8); fs(ctx, "#f08a3a", 4)
    ctx.restore()
    head(ctx, x, y - 30 * s, s, PAL["skin"], m, look, blush=True, **hk)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.move_to(-95, -10); ctx.curve_to(-100, -130, 100, -130, 95, -10)
    ctx.curve_to(40, -85, -40, -85, -95, -10); ctx.set_source_rgb(*rgb(HAIR)); ctx.fill()
    # kiraz küpe
    for sg in (-1, 1):
        ctx.set_source_rgb(*rgb("#2f6b2a")); ctx.set_line_width(3)
        ctx.move_to(sg * 92, 30); ctx.line_to(sg * 96, 62); ctx.stroke()
        ell(ctx, sg * 96, 70, 10, 10); fs(ctx, "#d33a2c", 3)
    ctx.restore()


def mic(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(0.5)
    rrect(ctx, -12, 0, 24, 110, 8); fs(ctx, "#2a2a2a", 4); ell(ctx, 0, -10, 24, 28); fs(ctx, "#8a8a8a", 4)
    ctx.restore()


def taksici(ctx, x, y, s, t, m=None, look=(0, 0), legs_on=False, cry=0.0, **hk):
    """Taksici dayı: kel, bıyıklı, ekose gömlek."""
    m = MD(t) if m is None else m
    if legs_on:
        legs(ctx, x, y + 300 * s, s, "#3c3a3f")
    body(ctx, x, y + 70 * s, s, "#7a5a3a", stripes="#a8804f")
    head(ctx, x, y - 30 * s, s, "#d9976b", m, look, hair="bald", moustache=True, **hk)
    if cry > 0:
        for sg in (-1, 1):
            for k in range(3):
                ph = (t * 1.6 + k / 3) % 1
                ctx.set_source_rgba(0.45, 0.75, 1, (1 - ph) * cry)
                ell(ctx, x + sg * 40 * s + sg * ph * 70 * s, y - 15 * s + ph * 180 * s, 10 * s, 16 * s); ctx.fill()


def gorevli(ctx, x, y, s, t, point=0.0, **hk):
    """Metrobüs görevlisi: lacivert yelek, şapka."""
    legs(ctx, x, y + 300 * s, s, "#232a3a")
    body(ctx, x, y + 70 * s, s, "#33415c")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.rectangle(-120, 120, 240, 26); ctx.set_source_rgb(*rgb("#e9e27a")); ctx.fill()
    ctx.restore()
    if point > 0:
        arm(ctx, x - 110 * s, y + 110 * s, x - (200 + 160 * point) * s, y + (60 - 60 * point) * s, s, sleeve="#33415c", skin="#e3a77d")
    head(ctx, x, y - 30 * s, s, "#e3a77d", MO(t), (-0.6, 0), moustache=True, **hk)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.move_to(-96, -40); ctx.curve_to(-96, -125, 96, -125, 96, -40); ctx.close_path(); fs(ctx, "#33415c", 6)
    ell(ctx, -40, -40, 80, 16); fs(ctx, "#232a3a", 5)
    ctx.restore()


def taksi(ctx, x, y, s, t, sign="TAKSİ", driver=False, dm=0.0, speed=0.0, flip=False, door=0.0, light=True):
    """Sarı taksi (yandan). (x,y) = tekerlek altı ortası. speed>0: hız çizgileri."""
    ctx.save(); ctx.translate(x, y); ctx.scale(-s if flip else s, s)
    bob = math.sin(t * 22) * 3 * (1 if speed else 0.2)
    ctx.translate(0, bob)
    # gövde
    ctx.move_to(-360, -60); ctx.line_to(-360, -150); ctx.curve_to(-350, -180, -320, -185, -260, -190)
    ctx.line_to(-170, -290); ctx.curve_to(-150, -310, 140, -310, 170, -290); ctx.line_to(260, -190)
    ctx.curve_to(330, -185, 360, -170, 365, -140); ctx.line_to(365, -60); ctx.close_path(); fs(ctx, YEL, 7)
    # damalı şerit
    for k in range(18):
        ctx.rectangle(-340 + k * 38, -150 + (k % 2) * 16, 38, 16); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
    # camlar
    ctx.move_to(-230, -195); ctx.line_to(-160, -275); ctx.line_to(-10, -275); ctx.line_to(-10, -195); ctx.close_path(); fs(ctx, "#bfe6ff", 5)
    ctx.move_to(10, -195); ctx.line_to(10, -275); ctx.line_to(150, -275); ctx.line_to(230, -195); ctx.close_path(); fs(ctx, "#bfe6ff", 5)
    if driver:
        ctx.save(); ctx.move_to(-230, -195); ctx.line_to(-160, -275); ctx.line_to(-10, -275); ctx.line_to(-10, -195); ctx.close_path(); ctx.clip()
        ctx.save(); ctx.scale(-1 if flip else 1, 1)
        head(ctx, (-110 if not flip else 110), -215, 0.55, "#d9976b", dm, (-0.6 if not flip else 0.6, 0), hair="bald", moustache=True)
        ctx.restore(); ctx.restore()
    if door > 0:   # arka kapı açılır
        ctx.save(); ctx.translate(10, -60); ctx.scale(1, 1)
        ctx.move_to(0, 0); ctx.line_to(0, -215); ctx.line_to(170 * door, -235); ctx.line_to(170 * door, -10); ctx.close_path(); fs(ctx, "#e0ad22", 6)
        ctx.restore()
    # tepe lambası
    rrect(ctx, -90, -350, 180, 56, 12); fs(ctx, "#fff4c2" if light else "#d8d0b0", 6)
    ctx.save(); ctx.scale(-1 if flip else 1, 1)
    text(ctx, sign, 0, -309, 34 if len(sign) < 7 else 28, "#c8553d" if sign != "TAKSİ" else INK, None)
    ctx.restore()
    # farlar, tekerlek
    ell(ctx, -355, -110, 10, 18); fs(ctx, "#fff3a0", 3)
    for wx in (-210, 220):
        ctx.arc(wx, -40, 58, 0, 2 * math.pi); fs(ctx, "#2b2b2b", 6)
        ctx.arc(wx, -40, 24, 0, 2 * math.pi); fs(ctx, "#bbbbbb", 4)
        a = t * 20 * (1 if speed else 0)
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(4)
        ctx.move_to(wx, -40); ctx.line_to(wx + 22 * math.cos(a), -40 + 22 * math.sin(a)); ctx.stroke()
    ctx.restore()
    if speed > 0:
        ctx.set_source_rgba(1, 1, 1, 0.8)
        for k in range(6):
            yy = y - 60 * s - k * 45 * s
            xx = x + (380 if not flip else -380) * s
            ctx.rectangle(xx if not flip else xx - 260 * speed, yy, 260 * speed, 10); ctx.fill()


# ------------------------------------------------------------------ arka planlar
def istanbul_bg(ctx, t, ground=1300, dusk=0.0):
    g = cairo.LinearGradient(0, 0, 0, ground)
    g.add_color_stop_rgb(0, *rgb("#f3dcb4")); g.add_color_stop_rgb(1, *rgb("#e9b98a" if dusk else "#e9c99a"))
    ctx.set_source(g); ctx.rectangle(0, 0, W, ground); ctx.fill()
    # Galata kulesi + uzak silüet
    ctx.set_source_rgba(0.55, 0.42, 0.35, 0.45)
    ctx.rectangle(0, 700, W, 300); ctx.fill()
    ctx.rectangle(760, 420, 110, 400); ctx.fill()
    ctx.move_to(745, 425); ctx.line_to(815, 300); ctx.line_to(885, 425); ctx.close_path(); ctx.fill()
    ell(ctx, 260, 640, 120, 80); ctx.fill(); ctx.rectangle(150, 640, 240, 120); ctx.fill()
    ctx.rectangle(110, 500, 14, 180); ctx.fill(); ctx.rectangle(400, 520, 14, 160); ctx.fill()
    # apartmanlar
    cols = ["#c8553d", "#d9a441", "#4f8a8b", "#b98a6a", "#8a6a8a", "#c27b52"]
    xs = [-20, 190, 380, 560, 760, 930]
    hs = [520, 430, 560, 470, 540, 450]
    for i, (bx, bh) in enumerate(zip(xs, hs)):
        top = ground - 260 - bh
        ctx.rectangle(bx, top, 200, bh + 260); fs(ctx, cols[i], 5)
        for r in range(int(bh / 95)):
            for c in range(2):
                wx, wy = bx + 34 + c * 82, top + 30 + r * 95
                ctx.rectangle(wx, wy, 52, 62); fs(ctx, "#f6ecd6" if (i + r + c) % 3 else "#ffd27a", 4)
    # tabelalar
    rrect(ctx, 200, ground - 330, 170, 56, 8); fs(ctx, "#33415c", 4); text(ctx, "BÜFE", 285, ground - 290, 34, "#ffd23f", None)
    rrect(ctx, 760, ground - 340, 200, 56, 8); fs(ctx, "#2f6b2a", 4); text(ctx, "ECZANE", 860, ground - 300, 32, "#ffffff", None)
    # kaldırım + yol
    ctx.rectangle(0, ground - 30, W, 70); fs(ctx, "#bdb3a2", 4)
    for k in range(0, W, 120):
        ctx.rectangle(k, ground - 30, 4, 70); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill()
    ctx.rectangle(0, ground + 40, W, H - ground); ctx.set_source_rgb(*rgb(PAL["road"])); ctx.fill()
    for k in range(5):
        ctx.rectangle(((60 + k * 240 - t * 300) % (W + 200)) - 100, ground + 330, 140, 18); ctx.set_source_rgba(0.95, 0.92, 0.82, 0.8); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def brick_bg(ctx, t):
    bg_flat(ctx, "#8a4a35")
    for r in range(22):
        for c in range(7):
            x = c * 170 - (85 if r % 2 else 0); y = r * 60
            rrect(ctx, x + 4, y + 4, 162, 52, 6); ctx.set_source_rgba(0.62 + 0.05 * ((r * c) % 3), 0.33, 0.24, 1); ctx.fill()
    g = cairo.RadialGradient(540, 700, 50, 540, 800, 800); g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.35); g.add_color_stop_rgba(1, 0, 0, 0, 0.55)
    ctx.set_source(g); ctx.paint()
    ell(ctx, 130, 640, 140, 140); fs(ctx, "#1c1c1c", 6)
    text(ctx, "TUZ", 130, 620, 60, "#f2e04a", None); text(ctx, "BİBER", 130, 685, 48, "#f2e04a", None)
    ctx.rectangle(0, 1300, W, 620); ctx.set_source_rgb(*rgb("#1c1410")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def metrobus(ctx, x, y, s, t):
    """Tıklım tıklım metrobüs (yandan), camlarda sıkışmış yüzler."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -560, -420, 1120, 380, 40); fs(ctx, "#e8e2d4", 7)
    ctx.rectangle(-560, -150, 1120, 40); ctx.set_source_rgb(*rgb("#c8553d")); ctx.fill()
    for k in range(5):
        wx = -520 + k * 210
        rrect(ctx, wx, -380, 180, 200, 14); fs(ctx, "#bfe6ff", 5)
        ctx.save(); rrect(ctx, wx, -380, 180, 200, 14); ctx.clip()
        for j in range(3):
            hx = wx + 30 + j * 62 + 4 * math.sin(t * 3 + j + k)
            ell(ctx, hx, -250 + (j % 2) * 30, 42, 50); fs(ctx, ["#e8b48c", "#d9976b", "#f0c6a4"][(j + k) % 3], 4)
            ell(ctx, hx - 12, -260 + (j % 2) * 30, 5, 6); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
            ell(ctx, hx + 12, -260 + (j % 2) * 30, 5, 6); ctx.fill()
        ctx.restore()
    text(ctx, "34 AS", 380, -200, 40, "#c8553d", None)
    for wx in (-380, 380):
        ctx.arc(wx, -40, 60, 0, 2 * math.pi); fs(ctx, "#2b2b2b", 6)
        ctx.arc(wx, -40, 24, 0, 2 * math.pi); fs(ctx, "#bbbbbb", 4)
    ctx.restore()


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


def yolcu(ctx, x, y, s, rot, col):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -60, 0, 120, 160, 40); fs(ctx, col, 5)
    for sg in (-1, 1):
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(14); ctx.move_to(sg * 50, 30); ctx.line_to(sg * 110, -30); ctx.stroke()
    ell(ctx, 0, -40, 55, 60); fs(ctx, "#e8b48c", 5)
    ell(ctx, -18, -50, 9, 12); fs(ctx, "#ffffff", 3); ell(ctx, 18, -50, 9, 12); fs(ctx, "#ffffff", 3)
    ell(ctx, 0, -15, 14, 16); fs(ctx, "#5b1f2a", 3)
    ctx.restore()


# ------------------------------------------------------------------ sahneler
def s_metrobus(ctx, t, ep):        # Metrobüste şikâyet ettiğin zaman alacağın cevap çok belli — O zaman taksiye bineceksin
    istanbul_bg(ctx, t)
    zm = 1.0 + 0.06 * min(1, t / 2.5)
    ctx.save(); ctx.translate(540, 960); ctx.scale(zm, zm); ctx.translate(-540, -960)
    metrobus(ctx, 540 - max(0, 1.2 - t) * 500, 1240, 0.92, t)
    if t < SEG[1] - 0.05:
        seda(ctx, 330, 1000, 0.85, t, look=(0.5, -0.2), angry=0.6)
        if t > 0.75:
            bubble(ctx, 660, 820, 400, 150, (420, 900))
            text(ctx, "ŞİKÂYETİM VAR!", 660, 838, 40, PAL["red"], None)
    else:
        seda(ctx, 300, 1000, 0.85, t, look=(0.6, 0), wide=1.4, smile=-0.4)
        gorevli(ctx, 780, 980, 0.85, t, point=min(1, (t - SEG[1]) / 0.3), smile=0.6)
    ctx.restore()
    vignette(ctx)
    if t < SEG[1] - 0.05:
        if t > 3.0:
            pop_text(ctx, t, 3.0, "CEVAP BELLİ…", 540, 520, 80, "#ffffff")
    else:
        pop_text(ctx, t, SEG[1], "\"O ZAMAN TAKSİYE BİN!\"", 540, 470, 66, "#ffd23f")


def s_sokak(ctx, t, ep):           # Taksiye binmeyi ben de çok istiyorum ama taksiciler prensip olarak yolcu almıyor — İstanbul'da
    istanbul_bg(ctx, t)
    up = min(1, max(0, (t - SEG[2] - 0.3) / 0.3))
    seda(ctx, 260, 980, 0.9, t, look=(0.6, 0), arm_up=up, smile=0.6 if t < T("ama", SEG[2]) else -0.3)
    # boş taksiler vınnn geçiyor
    for k in range(4):
        ph = ((t - SEG[2]) * 0.75 + k * 0.25) % 1
        xx = 1500 - ph * 2300
        taksi(ctx, xx, 1520, 0.8, t, driver=True, speed=1.0)
    vignette(ctx)
    tp = T("prensip", SEG[2])
    if t < tp - 0.4:
        pop_text(ctx, t, SEG[2], "TAKSİYE BİNMEK İSTİYOR…", 540, 470, 66, "#ffffff")
    else:
        card(ctx, t, tp - 0.4, 560, 520, 900, 300)
        if t > tp - 0.25:
            text(ctx, "TAKSİCİ KURALI #1", 560, 460, 44, PAL["red"], None)
            text(ctx, "YOLCU ALINMAZ!", 560, 545, 70, INK, None)
            text(ctx, "(PRENSİP MESELESİ)", 560, 615, 36, "#6b5a49", None)
        ti = T("İstanbul", SEG[2])
        stamp(ctx, t, ti, "İSTANBUL", 760, 760, 54)


def s_seyirci(ctx, t, ep):         # Siz hiç taksiye binebildiniz mi?
    brick_bg(ctx, t)
    seda(ctx, 540, 820, 0.95, t, look=(0, 0.4), smile=0.4)
    mic(ctx, 650, 870, 0.95)
    for i in range(7):
        x = 80 + i * 155
        sh = 14 * math.sin(t * 9 + i) if t > SEG[3] + 1.0 else 0
        ell(ctx, x + sh, 1780, 75, 95); ctx.set_source_rgb(*rgb(["#3a2a22", "#2a2f3a", "#4a3022", "#2f2a2a"][i % 4])); ctx.fill()
    vignette(ctx)
    pop_text(ctx, t, SEG[3], "SİZ HİÇ BİNEBİLDİNİZ Mİ?", 540, 330, 64, "#ffffff")
    if t > SEG[3] + 1.0:
        card(ctx, t, SEG[3] + 1.0, 540, 1420, 620, 150)
        if t > SEG[3] + 1.15:
            text(ctx, "BİNEBİLEN: 0", 540, 1445, 62, PAL["red"], None)


def s_taksi_bagir(ctx, t, ep):     # Çünkü ben sürekli şöyle şeyler yaşıyorum — TAKSİİ!
    istanbul_bg(ctx, t)
    tx = T("TAKSİ", SEG[4])
    yell = t > tx
    seda(ctx, 300, 980, 0.9, t, look=(0.7, 0), arm_up=1.0 if yell else 0.4, wind=1.0 if t > tx + 0.5 else 0.0,
         wide=1.3 if yell else 1.0)
    if t > tx + 0.4:
        ph = min(1.2, (t - tx - 0.4) / 1.4)
        taksi(ctx, 1500 - ph * 2400, 1560, 0.95, t, driver=True, speed=1.0)
        for k in range(8):   # toz
            pp = ((t - tx) * 1.2 + k / 8) % 1
            ctx.set_source_rgba(0.85, 0.8, 0.7, 0.7 * (1 - pp)); ell(ctx, 600 - pp * 400 + k * 30, 1480 - pp * 120, 40 + 60 * pp, 30 + 40 * pp); ctx.fill()
    vignette(ctx)
    if not yell:
        pop_text(ctx, t, SEG[4], "SÜREKLİ ŞÖYLE ŞEYLER…", 540, 470, 68, "#ffffff")
    else:
        pop_text(ctx, t, tx, "TAKSİİİ!", 620, 520, 130, "#ffd23f", rot=-0.08)
        if t > tx + 1.1:
            stamp(ctx, t, tx + 1.1, "DURMADI!", 680, 800, 66)


def s_degisim(ctx, t, ep):         # Değişim saati diye bir şey var, sürekli değişim saatine denk geliyorum
    bg_burst(ctx, "#f3dcb4", "#d9a441")
    hatch(ctx, 0, 0, W, H, 0.05)
    clock(ctx, 540, 820, 270, (t * 3) % 12, (t * 300) % 60)
    ctx.save(); ctx.translate(540, 820); ctx.rotate(-0.06)
    rrect(ctx, -230, -420, 460, 100, 16); fs(ctx, "#fff4c2", 7)
    text(ctx, "DEĞİŞİM", 0, -350, 60, PAL["red"], None)
    ctx.restore()
    ts = T("sürekli", SEG[5])
    if t > ts:
        n = min(999, int(1 + (t - ts) * 400))
        card(ctx, t, ts, 540, 1330, 700, 150)
        text(ctx, "DENK GELME: %d / %d" % (n, n), 540, 1352, 52, INK, None)
    vignette(ctx)
    pop_text(ctx, t, SEG[5], "DEĞİŞİM SAATİ!", 540, 330, 92, "#ffd23f")


def s_indir(ctx, t, ep):           # (Binince) indiriyorlar, indiriyorlar — geçen bir tanesini çevirdim, şey diyor
    istanbul_bg(ctx, t)
    tg = T("geçen", SEG[6])
    if t < tg:
        taksi(ctx, 560, 1560, 0.95, t, sign="DEĞİŞİM", driver=True, door=1.0, light=False)
        for k in range(3):
            t0 = SEG[6] + 0.3 + k * 0.55
            if t > t0:
                u = min(1, (t - t0) / 0.7)
                yolcu(ctx, 650 + u * (250 + 120 * k), 1380 - math.sin(u * math.pi) * 380 + u * 160, 0.7, u * 3, ["#4f8a8b", "#8a6a8a", "#c27b52"][k])
        pop_text(ctx, t, SEG[6] + 0.2, "İNDİRİYORLAR!", 540, 470, 88, "#ffffff")
        if t > T("indiriyorlar", SEG[6] + 0.7, SEG[6] + 1.0):
            stamp(ctx, t, T("indiriyorlar", SEG[6] + 0.7, SEG[6] + 1.0), "İNİN!", 760, 700, 80)
    else:
        seda(ctx, 250, 980, 0.9, t, look=(0.7, 0), arm_up=1.0, smile=0.7)
        ph = min(1, (t - tg) / 0.8)
        taksi(ctx, 1500 - ph * 800, 1560, 0.95, t, driver=True, speed=0 if ph >= 1 else 1)
        pop_text(ctx, t, tg, "BİRİNİ ÇEVİRDİM…", 540, 470, 76, "#ffd23f")
    vignette(ctx)


def s_abla(ctx, t, ep):            # Değişeceğim abla
    istanbul_bg(ctx, t)
    # cam çerçevesi: yakın plan taksici
    ctx.rectangle(0, 300, W, 1100); fs(ctx, YEL, 0)
    rrect(ctx, 90, 380, 900, 860, 60); fs(ctx, "#bfe6ff", 10)
    ctx.save(); rrect(ctx, 90, 380, 900, 860, 60); ctx.clip()
    ctx.rectangle(90, 380, 900, 860); ctx.set_source_rgb(*rgb("#3a3a48")); ctx.fill()
    taksici(ctx, 560, 820, 1.25, t, look=(-0.5, 0.1), smile=0.2, sleepy=0.3)
    ctx.restore()
    rrect(ctx, 380, 300, 320, 70, 12); fs(ctx, "#fff4c2", 6); text(ctx, "DEĞİŞİM", 540, 350, 40, PAL["red"], None)
    # ablanın şaşkın yüzü köşede
    head(ctx, 200, 1360, 0.9, PAL["skin"], 0.0, (0.6, -0.2), blush=True, wide=1.5, smile=-0.5)
    ctx.save(); ctx.translate(200, 1360); ctx.scale(0.9, 0.9)
    ctx.move_to(-95, -10); ctx.curve_to(-100, -130, 100, -130, 95, -10); ctx.curve_to(40, -85, -40, -85, -95, -10)
    ctx.set_source_rgb(*rgb(HAIR)); ctx.fill(); ell(ctx, 10, -150, 46, 40); fs(ctx, HAIR, 5); ctx.restore()
    vignette(ctx)
    if t < SEGE[7] + 0.1:
        bubble(ctx, 540, 175, 760, 140, (780, 330))
        text(ctx, "DEĞİŞECEĞİM ABLA…", 540, 195, 54, INK, None)
    else:
        pop_text(ctx, t, SEGE[7] + 0.1, "?!", 360, 1180, 140, "#ffd23f")
        stamp(ctx, t, SEGE[7] + 0.4, "TAKSİ BOŞ AMA…", 540, 230, 50, rot=-0.06)


def s_istifa(ctx, t, ep):          # Artık taksici olmak istemiyorum
    bg_burst(ctx, "#5a6a8a", "#2a2f45")
    hatch(ctx, 0, 0, W, H, 0.05)
    taksici(ctx, 540, 900, 1.25, t, look=(0, 0.2), cry=1.0, smile=-0.8, closed=t > SEG[8] + 1.2)
    # elinde taksi lambası
    ctx.save(); ctx.translate(820, 1260); ctx.rotate(0.25)
    rrect(ctx, -110, -40, 220, 70, 14); fs(ctx, "#d8d0b0", 6); text(ctx, "TAKSİ", 0, 12, 40, INK, None)
    ctx.restore()
    ell(ctx, 760, 1270, 34, 30); fs(ctx, "#d9976b", 5)
    vignette(ctx)
    bubble(ctx, 540, 420, 900, 200, (560, 640))
    text(ctx, "ARTIK TAKSİCİ OLMAK", 540, 410, 50, INK, None)
    text(ctx, "İSTEMİYORUM!", 540, 475, 56, PAL["red"], None)


def s_bataklik(ctx, t, ep):        # Çıkar beni bu bataklıktan
    istanbul_bg(ctx, t, dusk=1.0)
    # trafik bataklığı
    ctx.rectangle(0, 1240, W, H - 1240); ctx.set_source_rgb(*rgb("#5d6b3a")); ctx.fill()
    for k in range(10):
        ell(ctx, (k * 157 + t * 30) % W, 1300 + (k * 71) % 400, 60, 14); ctx.set_source_rgba(0.3, 0.35, 0.18, 0.7); ctx.fill()
    sink = min(1, (t - SEG[9]) / 2.5)
    for i, (bx, sc) in enumerate(((-40, 0.5), (980, 0.5))):
        taksi(ctx, bx, 1420 + 30 * math.sin(t * 2 + i), sc, t, light=False)
    ctx.save(); ctx.rectangle(0, 0, W, 1520); ctx.clip()
    taksi(ctx, 600, 1600 + 120 * sink, 0.95, t, sign="DEĞİŞİM", light=False)
    ctx.restore()
    ctx.save(); ctx.rectangle(0, 0, W, 1400); ctx.clip()
    taksici(ctx, 600, 1180 + 140 * sink, 0.8, t, look=(-0.7, -0.3), wide=1.4, cry=0.7)
    ctx.restore()
    ctx.rectangle(0, 1400, W, H - 1400); ctx.set_source_rgba(0.36, 0.42, 0.23, 0.95); ctx.fill()
    for k in range(6):
        ell(ctx, (k * 197 + t * 40) % W, 1420 + (k * 53) % 300, 70, 12); ctx.set_source_rgba(0.25, 0.3, 0.15, 0.8); ctx.fill()
    arm(ctx, 520, 1290 + 140 * sink, 330, 1160 + 15 * math.sin(t * 8), 0.9, sleeve="#7a5a3a", skin="#d9976b")
    seda(ctx, 190, 960, 0.6, t, m=0.0, look=(0.8, 0.3), wide=1.5, smile=-0.5)
    vignette(ctx)
    pop_text(ctx, t, SEG[9], "ÇIKAR BENİ", 540, 420, 100, "#ffffff")
    if t > T("bataklık", SEG[9]):
        pop_text(ctx, t, T("bataklık", SEG[9]), "BU BATAKLIKTAN!", 540, 540, 84, "#9bd35a")
    if t > ep.end - 1.6:
        text(ctx, "Siz hiç taksiye binebildiniz mi?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_metrobus), (SEG[2] - 0.05, s_sokak), (SEG[3] - 0.05, s_seyirci), (SEG[4] - 0.05, s_taksi_bagir),
          (SEG[5] - 0.05, s_degisim), (SEG[6] - 0.05, s_indir), (SEG[7] - 0.05, s_abla), (SEG[8] - 0.05, s_istifa),
          (SEG[9] - 0.05, s_bataklik)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
