import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

# Kaynak: TikTok @tuzbiberstandup 7593051139235433746 — "Cüneyt Nergiz 🎤 Çift Görmek"
# src_cut.mp4 / tr_cut.json: kes.py ile kahkaha araları kısaltılmış ses (35,9 sn)
D = "/tmp/claude-0/-home-claude-karikatur-reels/b16be1d6-b69c-570c-89d3-d306d47a77a3/scratchpad/ep"
FIX = {}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 35.9, FIX)
HOOK = ("Ameliyat parası yerine…", "ANNESİNE MATEMATİK DERSİ!")
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
T = ep.wt

OGUL = "#4f8a8b"
ANNE_SCARF = "#c8553d"
BABA = "#7a5c3e"


def ghost(ctx, draw, dx, dy=0.0, a=0.42):
    """Çift görme: aynı çizimin yarı saydam kaydırılmış kopyası + kendisi."""
    ctx.save(); ctx.translate(dx, dy); ctx.push_group(); draw(); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()
    draw()


def wob(t, k=1.0):
    return 34 * k * (0.75 + 0.25 * math.sin(t * 2.3))


# ------------------------------------------------------------------ karakterler
def ogul(ctx, x, y, s, t, m, look=(0, 0), smile=0.3, sweat=False, point=0.0, hug=False, wide=1.0, full=True):
    """Anlatıcı (oğul): sakallı, kısa saç, yeşilimsi kazak. y = boyun."""
    if full:
        legs(ctx, x, y + 300 * s, s, "#33415c")
    body(ctx, x, y + 70 * s, s, OGUL)
    if point:
        a = -0.75 + 0.1 * math.sin(t * 4)
        arm(ctx, x + 105 * s, y + 120 * s, x + 105 * s + math.cos(a) * 230 * s * point,
            y + 120 * s + math.sin(a) * 230 * s * point, s, sleeve=OGUL)
    head(ctx, x, y - 30 * s, s, PAL["skin"], m, look, hair="short", beard=True, smile=smile, wide=wide)
    if hug:   # cüzdana sarılmış
        wallet(ctx, x, y + 190 * s, s * 1.1, t)
        for sg in (-1, 1):
            arm(ctx, x + sg * 110 * s, y + 110 * s, x - sg * 40 * s, y + 200 * s, s, sleeve=OGUL)
    if sweat:
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1
            ctx.set_source_rgba(0.5, 0.8, 1, 1 - ph)
            ell(ctx, x + 110 * s, y - 80 * s + ph * 120 * s + k * 10, 10 * s, 16 * s); ctx.fill()


def anne(ctx, x, y, s, t, m, look=(0, 0), smile=0.4, wide=1.0, angry=0.0, sit=True, glasses=True):
    """Anne: başörtülü, hırkalı, kalın gözlüklü. y = boyun."""
    if not sit:
        legs(ctx, x, y + 300 * s, s, "#6b4f6b")
    body(ctx, x, y + 70 * s, s, "#8c6a9e")
    head(ctx, x, y - 30 * s, s, "#e2a97f", m, look, scarf=ANNE_SCARF, smile=smile, wide=wide, angry=angry, blush=True)
    if glasses:
        ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(7)
        for sg in (-1, 1):
            ell(ctx, sg * 34 + look[0] * 4, 0, 32, 28); ctx.stroke()
        ctx.move_to(-4, 0); ctx.line_to(4, 0); ctx.stroke()
        ctx.restore()


def baba(ctx, x, y, s, t, m=0.0, look=(0, 0), smile=-0.2, paper=True, angry=0.0):
    """Baba: bıyıklı, kasketli, yelekli; gazete okuyor. y = boyun."""
    body(ctx, x, y + 70 * s, s, BABA)
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.move_to(-40, 0); ctx.line_to(0, 60); ctx.line_to(40, 0); ctx.close_path(); fs(ctx, "#efe6d0", 4)
    ctx.restore()
    head(ctx, x, y - 30 * s, s, "#d9976b", m, look, moustache=True, hair="bald", smile=smile, angry=angry)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)       # kasket
    ctx.move_to(-96, -40); ctx.curve_to(-90, -120, 90, -120, 96, -40); ctx.close_path(); fs(ctx, "#5a4a44", 6)
    ctx.move_to(-20, -48); ctx.curve_to(40, -62, 110, -56, 130, -36); ctx.curve_to(80, -30, 20, -32, -20, -48); fs(ctx, "#4a3c36", 5)
    ctx.restore()
    if paper:
        ctx.save(); ctx.translate(x, y + 190 * s); ctx.scale(s, s); ctx.rotate(0.05 * math.sin(t * 1.3))
        rrect(ctx, -150, -60, 300, 200, 6); fs(ctx, "#f1ead8", 5)
        ctx.move_to(0, -60); ctx.line_to(0, 140); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(3); ctx.stroke()
        text(ctx, "GAZETE", -75, -20, 30, INK, None)
        for k in range(4):
            ctx.rectangle(-130, 10 + k * 28, 110, 8); ctx.rectangle(20, -30 + k * 36, 110, 8)
            ctx.set_source_rgba(0.2, 0.15, 0.1, 0.55); ctx.fill()
        ctx.restore()


# ------------------------------------------------------------------ nesneler
def wallet(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.08)
    for k in range(3):     # dışarı taşan paralar
        ctx.save(); ctx.rotate(-0.25 + k * 0.22)
        rrect(ctx, -70, -110, 140, 80, 8); fs(ctx, "#8fbf7a", 4)
        text(ctx, "₺", 0, -55, 40, "#2f5f2f", None)
        ctx.restore()
    rrect(ctx, -110, -60, 220, 140, 18); fs(ctx, "#6b3f2a", 6)
    ctx.rectangle(-110, -10, 220, 12); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    ctx.restore()


def sofa(ctx, y=1060):
    rrect(ctx, 60, y - 160, 960, 260, 50); fs(ctx, "#9c4a3a", 8)          # sırt
    rrect(ctx, 40, y + 60, 1000, 200, 40); fs(ctx, "#b45a44", 8)          # oturak
    for sg in (60, 1020):
        rrect(ctx, sg - 60, y - 40, 120, 300, 40); fs(ctx, "#8a3f31", 8)  # kolçak
    ctx.rectangle(80, y + 260, 30, 60); ctx.rectangle(970, y + 260, 30, 60); fs(ctx, "#4a2c20", 4)
    # dantel örtü
    for k in range(5):
        ell(ctx, 300 + k * 120, y - 150, 40, 20); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.fill()


def living(ctx, t):
    room_bg(ctx, t)
    sofa(ctx)
    # sehpa + çay
    rrect(ctx, 380, 1390, 320, 40, 10); fs(ctx, "#7a4a2b", 5)
    for k in range(2):
        ctx.save(); ctx.translate(480 + k * 120, 1360)
        ctx.move_to(-20, -50); ctx.line_to(20, -50); ctx.line_to(12, 0); ctx.line_to(-12, 0); ctx.close_path(); fs(ctx, "#c8553d", 3)
        ctx.restore()


def turkey(ctx, x, y, s, t, ph=0.0):
    ctx.save(); ctx.translate(x, y + 6 * math.sin(t * 5 + ph)); ctx.scale(s, s)
    for k in range(7):        # kuyruk yelpazesi
        a = -math.pi / 2 + (k - 3) * 0.32
        ctx.save(); ctx.rotate(a + math.pi / 2)
        ell(ctx, 0, -110, 34, 80); fs(ctx, ["#8a5a2b", "#c8553d", "#d9a441"][k % 3], 4)
        ctx.restore()
    ell(ctx, 0, 0, 80, 70); fs(ctx, "#6b4a2b", 5)
    ell(ctx, 50, -70, 34, 36); fs(ctx, "#c9a27a", 5)
    ctx.move_to(78, -72); ctx.line_to(104, -64); ctx.line_to(78, -58); ctx.close_path(); fs(ctx, "#e3c34a", 3)
    ell(ctx, 82, -46, 10, 22); fs(ctx, "#d8403a", 3)
    ell(ctx, 56, -80, 7, 7); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
    for sg in (-1, 1):
        ctx.move_to(sg * 25, 60); ctx.line_to(sg * 25, 110); ctx.set_source_rgb(*rgb("#d9a441")); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def coop_bg(ctx, t):
    sky_bg(ctx)
    ctx.rectangle(0, 1000, W, 920); ctx.set_source_rgb(*rgb(PAL["grass"])); ctx.fill()
    # kümes
    ctx.rectangle(80, 520, 920, 520); fs(ctx, "#a0703f", 8)
    for k in range(8):
        ctx.rectangle(80 + k * 115, 520, 6, 520); ctx.set_source_rgba(0.3, 0.18, 0.08, 0.6); ctx.fill()
    ctx.move_to(40, 540); ctx.line_to(540, 330); ctx.line_to(1040, 540); ctx.close_path(); fs(ctx, PAL["red"], 8)
    rrect(ctx, 380, 400, 320, 90, 10); fs(ctx, "#fff4d6", 5)
    text(ctx, "KÜMES", 540, 460, 46, INK, None)
    # tel örgü
    ctx.set_source_rgba(0.3, 0.3, 0.3, 0.35); ctx.set_line_width(3)
    for k in range(-20, 40):
        ctx.move_to(k * 40, 1000); ctx.line_to(k * 40 + 300, 1400); ctx.stroke()
        ctx.move_to(k * 40, 1400); ctx.line_to(k * 40 + 300, 1000); ctx.stroke()
    hatch(ctx, 0, 0, W, H, 0.05)


def hospital_bg(ctx, t):
    ctx.set_source_rgb(*rgb("#d6e3d8")); ctx.paint()
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#9fb3a6")); ctx.fill()
    rrect(ctx, 280, 160, 520, 130, 16); fs(ctx, "#ffffff", 6)
    text(ctx, "AMELİYATHANE", 540, 245, 52, PAL["red"], None)
    ctx.rectangle(330, 330, 420, 900); fs(ctx, "#b7c9c0", 8)
    ctx.rectangle(533, 330, 14, 900); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
    for sg in (-1, 1):
        ell(ctx, 540 + sg * 110, 600, 60, 50); fs(ctx, "#e8f1f4", 5)
    hatch(ctx, 0, 0, W, H, 0.05)


def board_bg(ctx, t):
    room_bg(ctx, t)
    rrect(ctx, 90, 520, 900, 560, 12); fs(ctx, "#8a5a2b", 14)
    ctx.rectangle(112, 542, 856, 516); ctx.set_source_rgb(*rgb("#2f4f3a")); ctx.fill()


def chalk(ctx, s, x, y, size, t, t0, col="#f6f3e6"):
    if t < t0:
        return
    k = min(1, (t - t0) / 0.35)
    ctx.save(); ctx.rectangle(x - 450, y - size, 900 * k, size * 1.6); ctx.clip()
    text(ctx, s, x, y, size, col, None); ctx.restore()


def chair(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -60, -220, 120, 170, 12); fs(ctx, "#a0703f", 6)
    rrect(ctx, -75, -60, 150, 34, 8); fs(ctx, "#8a5a2b", 6)
    for sg in (-1, 1):
        ctx.rectangle(sg * 55 - 8, -26, 16, 130); fs(ctx, "#6b4a2b", 4)
    ctx.restore()


def double_text(ctx, t, t0, s, x, y, size, col="#ffffff"):
    if t < t0:
        return
    ctx.save(); ctx.push_group(); pop_text(ctx, t, t0, s, x + wob(t, 0.6), y - 8, size, col); ctx.pop_group_to_source()
    ctx.paint_with_alpha(0.4); ctx.restore()
    pop_text(ctx, t, t0, s, x, y, size, col)


# ------------------------------------------------------------------ sahneler
def s_aile(ctx, t, ep):           # annem babam yaşlandılar, hastalıkları çıkmaya başladı
    z = 1.18 - 0.18 * ease(min(1, t / 2.6))
    ctx.save(); ctx.translate(540, 1000); ctx.scale(z, z); ctx.translate(-540, -1000)
    living(ctx, t)
    anne(ctx, 330, 900, 0.7, t, 0.0, look=(0.5, 0), smile=0.2)
    baba(ctx, 750, 900, 0.7, t, look=(-0.4, 0.3))
    # ilaç kutuları, tansiyon aleti
    if t > T("hastalıkları") - 0.1:
        for k, (lab, col) in enumerate((("İLAÇ", "#f6ecd6"), ("TANSİYON", "#e8f1f4"), ("ŞEKER", "#fff4d6"))):
            u = back_out(min(1, (t - T("hastalıkları") - k * 0.2) / 0.3)) if t > T("hastalıkları") + k * 0.2 else 0
            if u <= 0:
                continue
            ctx.save(); ctx.translate(250 + k * 290, 640); ctx.scale(u, u); ctx.rotate(-0.06 + 0.06 * k)
            rrect(ctx, -120, -50, 240, 100, 14); fs(ctx, col, 6)
            text(ctx, lab, 0, 14, 36, PAL["red"], None)
            ctx.restore()
    ctx.restore()
    vignette(ctx)


def s_cift(ctx, t, ep):           # annem yakını görüyor da çift görüyor
    t0 = SEG[1]
    ctx.set_source_rgb(*rgb("#e9c99a")); ctx.paint()
    hatch(ctx, 0, 0, W, H, 0.06)
    k = ease(min(1, (t - t0) / 0.6))
    dx = wob(t) * (1 if t > T("çift", t0) - 0.1 else 0.0)
    ghost(ctx, lambda: anne(ctx, 540, 900, 1.25 + 0.1 * k, t, 0.0, look=(0, -0.1), smile=0.3, wide=1.2), dx, -6, 0.4)
    vignette(ctx)
    if t < T("çift", t0) - 0.1:
        pop_text(ctx, t, t0 + 0.4, "YAKINI GÖRÜYOR ✓", 540, 300, 76, "#ffffff")
    else:
        double_text(ctx, t, T("çift", t0) - 0.1, "AMA ÇİFT GÖRÜYOR!", 540, 300, 84, "#ffd23f")


def s_kumes(ctx, t, ep):          # köyde hindi besliyoruz — kümese gidip "ne kadar çok hindimiz var!"
    coop_bg(ctx, t)
    tk = T("kümes", SEG[2]) - 0.1
    pov = t > tk
    dx = wob(t, 1.4) if pov else 0
    for i, x in enumerate((230, 540, 850)):
        if pov:
            ghost(ctx, lambda x=x, i=i: turkey(ctx, x, 1160, 0.9, t, i), dx, -4, 0.45)
        else:
            turkey(ctx, x, 1160, 0.9, t, i)
    tq = T("ne", SEG[2] + 3)
    if t > tq - 0.1:
        anne(ctx, 900, 820, 0.55, t, ep.M(t), look=(-0.6, 0.3), smile=0.9, wide=1.2, sit=False)
    vignette(ctx)
    if t < tk:
        pop_text(ctx, t, T("hindi", SEG[2]), "KÖYDE HİNDİ BESLİYORLAR", 540, 300, 64, "#ffffff")
    elif t < tq - 0.1:
        rrect(ctx, 290, 230, 500, 130, 24); fs(ctx, "#fff4d6", 7)
        text(ctx, "HİNDİ: 3", 540, 318, 66, INK, None)
    else:
        bubble(ctx, 520, 330, 900, 170, (840, 620))
        text(ctx, "Ne kadar çok", 520, 315, 56, INK, None)
        text(ctx, "hindimiz var ya!", 520, 385, 56, INK, None)
        u = back_out(min(1, (t - tq) / 0.3))
        ctx.save(); ctx.translate(300, 560); ctx.scale(u, u); ctx.rotate(-0.1)
        rrect(ctx, -170, -60, 340, 120, 20); fs(ctx, "#ffd23f", 6)
        text(ctx, "HİNDİ: 6?!", 0, 22, 56, PAL["red"], None)
        ctx.restore()


def s_ameliyat(ctx, t, ep):       # annemin ameliyat olması gerekiyordu, baya para lazımdı
    hospital_bg(ctx, t)
    anne(ctx, 300, 1000, 0.62, t, 0.0, look=(0.4, -0.3), smile=-0.1, sit=False)
    tp = T("para", SEG[3]) - 0.1
    if t > tp:      # fatura uzayıp aşağı iniyor
        L = min(1, (t - tp) / 1.2)
        ctx.save(); ctx.translate(760, 420); ctx.rotate(0.04)
        rrect(ctx, -180, 0, 360, 120 + 700 * L, 10); fs(ctx, "#ffffff", 6)
        text(ctx, "FATURA", 0, 70, 44, INK, None)
        for k in range(int(L * 8)):
            ctx.rectangle(-140, 120 + k * 70, 180, 10); ctx.set_source_rgba(0.2, 0.15, 0.1, 0.5); ctx.fill()
            text(ctx, "₺₺₺", 100, 135 + k * 70, 34, PAL["red"], None)
        ctx.restore()
    vignette(ctx)
    if t < tp:
        pop_text(ctx, t, T("ameliyat", SEG[3]), "AMELİYAT LAZIM!", 540, 400, 84, "#ffffff")
    else:
        pop_text(ctx, t, tp, "BAYA PARA LAZIM…", 540, 400, 80, "#ffd23f")


def s_cuzdan(ctx, t, ep):         # bende vardı, vermeye gönüllü değildim — kolay kazanılmıyor
    ctx.set_source_rgb(*rgb("#e9c99a")); ctx.paint()
    bg_burst(ctx, "#f3dcb4", "#d9a441")
    hatch(ctx, 0, 0, W, H, 0.05)
    tg = T("gönüllü", SEG[4]) - 0.2
    hug = t > tg
    ogul(ctx, 540, 820, 1.0, t, ep.M(t), look=(0.5 if hug else 0, 0.1), smile=-0.3 if hug else 0.5,
         sweat=hug, hug=True if hug else False, wide=1.15 if hug else 1.0)
    if not hug:
        wallet(ctx, 820, 1180, 0.9, t)
    vignette(ctx)
    tk = T("kolay", SEG[4]) - 0.1
    if t < tg:
        pop_text(ctx, t, SEG[4] + 0.1, "PARA BENDE VARDI…", 540, 300, 76, "#ffffff")
    elif t < tk:
        pop_text(ctx, t, tg, "VERMEK? HIMM…", 540, 300, 84, "#ffd23f")
    else:
        pop_text(ctx, t, tk, "KOLAY KAZANILMIYOR!", 540, 300, 76, PAL["red"])


def s_ders(ctx, t, ep):           # anneme çift görmenin problem olmadığını anlattım
    board_bg(ctx, t)
    chalk(ctx, "ÇİFT GÖRMEK", 540, 680, 70, t, T("çift", SEG[5]) - 0.05)
    chalk(ctx, "= PROBLEM DEĞİL ✓", 540, 800, 66, t, T("problem", SEG[5]), "#ffd23f")
    if t > SEG[6]:
        chalk(ctx, "(bildikten sonra)", 540, 920, 54, t, T("bildikten", SEG[6]), "#f6f3e6")
    ogul(ctx, 840, 1030, 0.62, t, ep.M(t), look=(-0.6, -0.2), smile=0.7, point=1.0)
    dx = wob(t, 0.8)
    ghost(ctx, lambda: anne(ctx, 260, 1150, 0.55, t, 0.0, look=(0.5, -0.4), smile=-0.1, angry=0.2), dx, -4, 0.4)
    vignette(ctx)
    if t < SEG[6]:
        pop_text(ctx, t, T("anlattım", SEG[5]) - 0.1, "OĞUL ANLATIYOR", 540, 330, 76, "#ffffff")
    else:
        pop_text(ctx, t, T("öyle", SEG[6]), "GERÇEKTEN DE ÖYLE!", 540, 330, 76, "#ffffff")


def s_sandalye(ctx, t, ep):       # dört tane mi sandalye görüyorsun? ikiye böl!
    room_bg(ctx, t)
    t0 = SEG[7]
    tb = T("ikiye", t0) - 0.1
    dx = wob(t, 1.6)
    for i, x in enumerate((300, 780)):
        ghost(ctx, lambda x=x: chair(ctx, x - 40, 1350, 1.4), 150 if t < tb + 0.5 else 150 * max(0, 1 - (t - tb - 0.5) / 0.5), 0, 0.85)
    vignette(ctx)
    rrect(ctx, 250, 250, 580, 160, 26); fs(ctx, "#2f4f3a", 10)
    if t < tb:
        n = 4
        text(ctx, "4 SANDALYE?", 540, 355, 70, "#f6f3e6", None)
    else:
        text(ctx, "4 ÷ 2 = 2 ✓", 540, 355, 78, "#ffd23f", None)
        pop_text(ctx, t, tb + 0.2, "İKİYE BÖL!", 540, 560, 96, PAL["red"])


def s_mantik(ctx, t, ep):         # biraz mantık yürüt yani
    bg_burst(ctx, "#fff4d6", "#9fb3a6")
    hatch(ctx, 0, 0, W, H, 0.05)
    ogul(ctx, 540, 860, 1.0, t, ep.M(t), look=(0, -0.1), smile=0.9, point=1.0, full=False)
    # beyin + çarklar
    for k in range(3):
        a = t * (2 + k) * (1 if k % 2 else -1)
        cx, cy = 260 + k * 280, 470 + (k % 2) * 60
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(a)
        for j in range(8):
            ctx.save(); ctx.rotate(j * math.pi / 4); ctx.rectangle(-14, -70, 28, 30); fs(ctx, "#d9a441", 4); ctx.restore()
        ell(ctx, 0, 0, 50, 50); fs(ctx, "#d9a441", 5); ell(ctx, 0, 0, 16, 16); fs(ctx, "#fff4d6", 4)
        ctx.restore()
    vignette(ctx)
    pop_text(ctx, t, T("mantık", SEG[8]) - 0.1, "MANTIK YÜRÜT!", 540, 290, 96, "#ffd23f")


def s_final(ctx, t, ep):          # her şey tamam da babanı iki tane görmeye dayanamıyorum
    t0 = SEG[9]
    living(ctx, t)
    tb = T("babanı", t0) - 0.1
    two = t > tb
    if two:   # ikinci baba: aynı gazete, aynı surat — düz kopya, yan yana
        dxx = 230 * ease(min(1, (t - tb) / 0.4))
        ctx.save(); ctx.push_group()
        baba(ctx, 700 + dxx, 900, 0.68, t, look=(-0.5, 0.3), angry=0.3)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(0.75); ctx.restore()
        baba(ctx, 700, 900, 0.68, t, look=(-0.5, 0.3), angry=0.3)
    else:
        baba(ctx, 750, 900, 0.7, t, look=(-0.4, 0.3))
    td = T("dayanamıyorum", t0) - 0.1
    anne(ctx, 300, 900, 0.7, t, ep.M(t) if t > T("her", t0) - 0.1 else 0.0, look=(0.6, 0),
         smile=-0.7 if two else 0.3, wide=1.4 if two else 1.0, angry=0.5 if t > td else 0.0)
    vignette(ctx)
    if t < T("her", t0) - 0.1:
        pop_text(ctx, t, t0 + 0.1, "ANNE NE DEDİ?", 540, 320, 84, "#ffffff")
    elif t < tb:
        bubble(ctx, 470, 330, 840, 140, (330, 680))
        text(ctx, "Her şey tamam da…", 470, 350, 58, INK, None)
    elif t < td:
        double_text(ctx, t, tb, "BABANI İKİ TANE?!", 540, 330, 86, "#ffd23f")
    else:
        double_text(ctx, t, td, "DAYANAMIYORUM!", 540, 330, 96, PAL["red"])
    if t > ep.end - 2.4:
        text(ctx, "Evde 2 tanesine dayanamayacağın kim?", 540, 1690, 44, "#ffd23f", INK, 7)


SCENES = [(0, s_aile), (SEG[1] - 0.05, s_cift), (SEG[2] - 0.05, s_kumes), (SEG[3] - 0.05, s_ameliyat),
          (SEG[4] - 0.05, s_cuzdan), (SEG[5] - 0.05, s_ders), (SEG[7] - 0.05, s_sandalye), (SEG[8] - 0.05, s_mantik),
          (SEG[9] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
