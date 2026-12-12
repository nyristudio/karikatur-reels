import sys, math
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

# Kaynak: TikTok @standupfalan 7695072816856714517 — Yusuf Demirkıran stand-up, "kira zammı / ev sahibinin patronu"
# src_cut.mp4 / tr_cut.json: kes.py ile >0,5 sn sessizlik ve kahkaha araları kesildi (47,35 sn)
D = "/tmp/claude-0/w71"
FIX = {"FETÜFE": "TÜFE", "amına": "a**na", "kaynağıydım": "kaynağıyım"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 47.35, FIX)
HOOK = ("Kiracıya %30 kira zammı…", "BAKIN NE CEVAP VERDİ?!")
T = ep.wt

# Kim konuşuyor: Y = Yusuf (anlatıcı, kiracı), M = Mehmet abi (ev sahibi)
SPANS = [(30.80, 36.25, "M"), (44.30, 46.20, "M")]


def who(t):
    for a, b, k in SPANS:
        if a <= t <= b:
            return k
    return "Y"


MY = lambda t: ep.M(t) if who(t) == "Y" else 0.0
MMh = lambda t: ep.M(t) if who(t) == "M" else 0.0

SKY = "#e6b08a"
SKM = "#d9976b"
HOOD = "#c9733a"
NOW_T = [0.0]


# ------------------------------------------------------------------ karakterler
def yusuf(ctx, x, y, s, t, m=None, look=(0, 0), smile=0.2, wide=1.0, sweat=False, suit=False, glasses=False,
          legs_on=True, walk=0.0, angry=0.0, sleepy=0.0, folder=False):
    if legs_on:
        legs(ctx, x, y + 300 * s, s, "#2f3a4f" if suit else "#4a5568", shoes="#1b1b1b", walk=walk)
    body(ctx, x, y + 70 * s, s, "#26324d" if suit else HOOD)
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    if suit:   # gömlek yakası + kırmızı kravat
        ctx.move_to(-40, 0); ctx.line_to(0, 70); ctx.line_to(40, 0); ctx.close_path(); fs(ctx, "#f4f1ea", 4)
        ctx.move_to(-12, 14); ctx.line_to(12, 14); ctx.line_to(18, 130); ctx.line_to(0, 150); ctx.line_to(-18, 130)
        ctx.close_path(); fs(ctx, "#c8553d", 4)
    else:      # kapüşon ipi + cep
        for sg in (-1, 1):
            ctx.set_source_rgb(*rgb("#f4f1ea")); ctx.set_line_width(6)
            ctx.move_to(sg * 24, 6); ctx.line_to(sg * 28, 80); ctx.stroke()
        rrect(ctx, -70, 160, 140, 60, 18); fs(ctx, "#b5652f", 4)
    ctx.restore()
    head(ctx, x, y - 30 * s, s, SKY, MY(t) if m is None else m, look, hair="short", beard=True, smile=smile,
         wide=wide, angry=angry, sleepy=sleepy)
    if glasses:
        ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(7)
        for sg in (-1, 1):
            rrect(ctx, sg * 34 - 30, -22, 60, 44, 10); ctx.stroke()
        ctx.move_to(-4, -2); ctx.line_to(4, -2); ctx.stroke()
        ctx.restore()
    if folder:
        ctx.save(); ctx.translate(x - 150 * s, y + 140 * s); ctx.rotate(-0.15); ctx.scale(s, s)
        rrect(ctx, -70, -90, 140, 180, 8); fs(ctx, "#d9a441", 5)
        ctx.restore()
        ell(ctx, x - 120 * s, y + 200 * s, 26 * s, 26 * s); fs(ctx, SKY, 5)
    if sweat:
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1
            ctx.set_source_rgba(0.5, 0.8, 1, 1 - ph); ell(ctx, x + 100 * s, y - 80 * s + ph * 120 * s, 10 * s, 16 * s); ctx.fill()


def mehmet(ctx, x, y, s, t, m=None, look=(0, 0), angry=0.0, smile=0.3, wide=1.0, red=0.0, legs_on=True,
           point=False, tespih=True, steam=False, sweat=False):
    if legs_on:
        legs(ctx, x, y + 300 * s, s, "#5b5146", shoes="#2b2420")
    body(ctx, x, y + 70 * s, s, "#e9e2d0")                       # gömlek
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)    # yelek
    for sg in (-1, 1):
        ctx.move_to(sg * 20, 4); ctx.curve_to(sg * 90, 10, sg * 135, 60, sg * 130, 260); ctx.line_to(sg * 40, 260)
        ctx.line_to(sg * 20, 120); ctx.close_path(); fs(ctx, "#7a5a3a", 5)
    for k in range(3):
        ell(ctx, 32, 150 + k * 36, 7, 7); fs(ctx, "#d9a441", 2)
    ctx.restore()
    head(ctx, x, y - 30 * s, s, SKM, MMh(t) if m is None else m, look, hair="bald", moustache=True, angry=angry,
         smile=smile, wide=wide)
    if red > 0:
        ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
        ctx.set_source_rgba(0.85, 0.12, 0.1, 0.55 * red); ell(ctx, 0, 0, 92, 100); ctx.fill(); ctx.restore()
    if tespih:   # sol elde tespih
        hx, hy = x - 140 * s, y + 230 * s
        for k in range(12):
            a = k / 12 * 2 * math.pi + t * 1.5
            ell(ctx, hx + math.cos(a) * 30 * s, hy + 40 * s + math.sin(a) * 50 * s, 7 * s, 7 * s); fs(ctx, "#8c2f3a", 2)
        ell(ctx, hx, hy, 26 * s, 26 * s); fs(ctx, SKM, 5)
    if point:
        arm(ctx, x + 110 * s, y + 100 * s, x + 270 * s, y + 20 * s, s, "#e9e2d0", SKM)
    if steam:
        for sg in (-1, 1):
            for k in range(3):
                ph = (t * 2 + k / 3) % 1
                ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - ph))
                ell(ctx, x + sg * (110 + 60 * ph) * s, y - (110 + 160 * ph) * s, (22 + 30 * ph) * s, (18 + 24 * ph) * s); ctx.fill()
    if sweat:
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1
            ctx.set_source_rgba(0.5, 0.8, 1, 1 - ph); ell(ctx, x - 100 * s, y - 80 * s + ph * 120 * s, 10 * s, 16 * s); ctx.fill()


# ------------------------------------------------------------------ nesneler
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


def digital_clock(ctx, x, y, s, txt="04:00"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -130, -60, 260, 120, 20); fs(ctx, "#2b2420", 6)
    blink = (int(NOW_T[0] * 2) % 2) == 0
    text(ctx, txt if blink else txt.replace(":", " "), 0, 22, 66, "#ff5a4a", None)
    ctx.restore()


def coin(ctx, x, y, r, a=1.0):
    ctx.save(); ell(ctx, x, y, r, r); ctx.set_source_rgba(*rgb("#ffd23f"), a); ctx.fill_preserve()
    ctx.set_source_rgba(*rgb(INK), a); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    text(ctx, "₺", x, y + r * 0.35, int(r), "#a8741a", None)


def paper(ctx, x, y, w, h, rot, lines, t, t0, head_col="#c8553d"):
    if t < t0:
        return
    u = back_out(min(1, (t - t0) / 0.3))
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(u, u)
    rrect(ctx, -w / 2, -h / 2, w, h, 10); fs(ctx, "#fbf5e6", 7)
    ctx.rectangle(-w / 2 + 6, -h / 2 + 6, w - 12, 90); ctx.set_source_rgb(*rgb(head_col)); ctx.fill()
    for i, (l, sz, col) in enumerate(lines):
        if i == 0:
            text(ctx, l, 0, -h / 2 + 68, sz, "#ffffff", None)
        else:
            text(ctx, l, 0, -h / 2 + 100 + i * (sz + 26), sz, col, None)
    ctx.restore()


# ------------------------------------------------------------------ arka planlar
def bedroom_bg(ctx, t):
    """Gece, kiralık bekâr odası: pencere + ay, rutubet lekesi, ucuz lamba."""
    bg_flat(ctx, "#2f3550")
    for y in range(60, 1250, 110):
        for x in range(40 + (y // 110 % 2) * 60, W, 120):
            ell(ctx, x, y, 7, 10); ctx.set_source_rgba(0.75, 0.75, 0.95, 0.12); ctx.fill()
    rrect(ctx, 600, 180, 380, 420, 10); fs(ctx, "#1a1f38", 10)            # pencere
    ell(ctx, 830, 300, 60, 60); ctx.set_source_rgb(*rgb("#f6ecd6")); ctx.fill()
    ell(ctx, 805, 285, 60, 60); ctx.set_source_rgb(*rgb("#1a1f38")); ctx.fill()
    for k in range(5):
        ell(ctx, 640 + k * 70, 480 - (k * 53) % 120, 4, 4); ctx.set_source_rgb(1, 1, 0.85); ctx.fill()
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(8)
    ctx.move_to(790, 180); ctx.line_to(790, 600); ctx.stroke(); ctx.move_to(600, 390); ctx.line_to(980, 390); ctx.stroke()
    ell(ctx, 200, 230, 110, 70); ctx.set_source_rgba(0.4, 0.45, 0.3, 0.35); ctx.fill()  # rutubet
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#4a3a33")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def bed_front(ctx, t, y=1180):
    rrect(ctx, 60, y, 960, 330, 30); fs(ctx, "#7c3b3b", 7)                 # yorgan
    for k in range(6):
        ctx.move_to(90 + k * 160, y + 30); ctx.curve_to(130 + k * 160, y + 120, 60 + k * 160, y + 220, 120 + k * 160, y + 300)
        ctx.set_source_rgba(1, 0.85, 0.6, 0.25); ctx.set_line_width(12); ctx.stroke()
    rrect(ctx, 40, y + 300, 1000, 70, 10); fs(ctx, "#5a3a28", 6)


def office_bg(ctx, t):
    """Plaza ofisi: cam bölmeler, şirket tabelası, saksı."""
    bg_flat(ctx, "#e8dcc2")
    for k in range(4):
        rrect(ctx, 40 + k * 260, 180, 230, 760, 6); fs(ctx, "#cfe0e6", 5)
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.move_to(80 + k * 260, 220); ctx.line_to(180 + k * 260, 220)
        ctx.line_to(80 + k * 260, 420); ctx.close_path(); ctx.fill()
    rrect(ctx, 250, 80, 580, 90, 12); fs(ctx, "#26324d", 6)
    text(ctx, "YUSUF HOLDİNG A.Ş.", 540, 142, 50, "#ffd23f", None)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#8a7a66")); ctx.fill()
    for k in range(9):
        ctx.rectangle(k * 125, 1250, 4, 670); ctx.set_source_rgba(0, 0, 0, 0.1); ctx.fill()
    rrect(ctx, 930, 1050, 90, 120, 10); fs(ctx, "#a8553e", 5)            # saksı
    for k in range(5):
        ell(ctx, 975 + (k - 2) * 24, 1000 - (k % 2) * 40, 22, 50); fs(ctx, "#7c8f52", 4)
    hatch(ctx, 0, 0, W, H, 0.05)


def desk(ctx, y, plate=None):
    rrect(ctx, 100, y, 880, 70, 12); fs(ctx, "#6b4a2b", 7)
    rrect(ctx, 140, y + 70, 800, 320, 8); fs(ctx, "#7c5634", 7)
    if plate:
        rrect(ctx, 330, y - 70, 420, 80, 10); fs(ctx, "#d9a441", 6)
        text(ctx, plate, 540, y - 15, 44, INK, None)


def landlord_bg(ctx, t):
    """Ev sahibinin salonu: kilim, berjer, duvar saati, tapu çerçevesi, anahtarlık."""
    room_bg(ctx, t)
    rrect(ctx, 560, 560, 240, 190, 8); fs(ctx, "#8a5a2b", 9)
    ctx.rectangle(575, 575, 210, 160); ctx.set_source_rgb(*rgb("#f4e6c4")); ctx.fill()
    text(ctx, "TAPU", 680, 665, 52, "#c8553d", None)
    rrect(ctx, 120, 640, 240, 90, 10); fs(ctx, "#6b4a2b", 5)               # anahtar askısı
    for k in range(5):
        ctx.set_source_rgb(*rgb("#d9a441")); ctx.set_line_width(6)
        ctx.move_to(150 + k * 45, 700); ctx.line_to(150 + k * 45, 760 + 10 * math.sin(t * 3 + k)); ctx.stroke()
        ell(ctx, 150 + k * 45, 770 + 10 * math.sin(t * 3 + k), 12, 12); fs(ctx, "#d9a441", 3)


def split_line(ctx, y):
    ctx.rectangle(0, y - 9, W, 18); ctx.set_source_rgb(*rgb(INK)); ctx.fill()


# ------------------------------------------------------------------ sahneler
def s_yatak(ctx, t, ep, loop=False):     # Kafa artık felsefe yapma noktasına geldi… Kirayı ödeyemiyorum, gece uyuyamıyorum.
    bedroom_bg(ctx, t)
    zm = 1.0 + 0.07 * min(1, t / 3.0) if not loop else 1.04
    ctx.save(); ctx.translate(540, 1100); ctx.scale(zm, zm); ctx.translate(-540, -1100)
    pop_in = ease(min(1, t / 0.45)) if not loop else 1
    yusuf(ctx, 420, 1000 + (1 - pop_in) * 400, 0.95, t, look=(0.3, -0.3), smile=-0.2, wide=1.3, legs_on=False,
          m=0.0 if loop else None)
    bed_front(ctx, t)
    digital_clock(ctx, 860, 1110, 0.9)
    ctx.restore()
    vignette(ctx)
    if loop:
        return
    tk = T("Kirayı")
    if t < tk:
        # felsefe: düşünce balonunda büst + "?"
        if t > 0.6:
            bubble(ctx, 760, 760, 360, 300, (560, 880))
            ctx.save(); ctx.translate(760, 760); ctx.scale(0.55, 0.55)
            head(ctx, 0, -30, 1, "#e3dccb", 0, (0, 0), beard=True, closed=True)
            rrect(ctx, -110, 70, 220, 90, 10); fs(ctx, "#e3dccb", 6)
            ctx.restore()
        pop_text(ctx, t, T("felsefe"), "FELSEFE…", 300, 560, 84, "#ffd23f", rot=-0.06)
        if t > T("Fakirlikten") - 0.05:
            stamp(ctx, t, T("Fakirlikten"), "FAKİRLİKTEN!", 600, 640, 70, col="#ff8a5c", rot=0.05)
    else:
        paper(ctx, 760, 760, 360, 330, 0.08, [("KİRA", 60, None), ("SON ÖDEME:", 34, "#6b5a49"), ("DÜN!", 70, "#c8553d")], t, tk)
        if t > T("uyuyamıyorum") - 0.1:
            pop_text(ctx, t, T("uyuyamıyorum") - 0.1, "UYKU YOK!", 300, 560, 92, "#ffffff", rot=-0.05)


def s_zam(ctx, t, ep):                    # Düşündüm lan, zam da gelecek.
    bg_burst(ctx, "#f3dcb4", "#c8553d")
    hatch(ctx, 0, 0, W, H, 0.05)
    tz = T("zam", 5.0)
    # grafik: yükselen ok
    ctx.save(); ctx.translate(540, 980)
    rrect(ctx, -420, -380, 840, 600, 20); fs(ctx, "#fbf5e6", 8)
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(8)
    ctx.move_to(-360, -330); ctx.line_to(-360, 170); ctx.line_to(370, 170); ctx.stroke()
    u = ease(min(1, max(0, (t - tz) / 0.9)))
    pts = [(-340, 140), (-180, 100), (-40, 60), (100, -60), (240, -180), (340, -320)]
    n = 1 + u * (len(pts) - 1)
    ctx.set_source_rgb(*rgb("#c8553d")); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(*pts[0])
    for i in range(1, len(pts)):
        if i <= n:
            ctx.line_to(*pts[i])
        else:
            f = n - (i - 1)
            if f > 0:
                ctx.line_to(pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f)
            break
    ctx.stroke()
    if u >= 1:
        ctx.move_to(340, -380); ctx.line_to(395, -290); ctx.line_to(290, -300); ctx.close_path(); fs(ctx, "#c8553d", 5)
    text(ctx, "KİRA", -230, -270, 54, "#6b5a49", None)
    ctx.restore()
    yusuf(ctx, 160, 1300, 0.5, t, look=(0.5, -0.4), smile=-0.6, wide=1.5, sweat=True, legs_on=False)
    vignette(ctx)
    pop_text(ctx, t, T("Düşündüm"), "DÜŞÜNDÜM…", 540, 330, 80, "#ffffff")
    if t > tz:
        stamp(ctx, t, tz, "ZAM DA GELECEK!", 600, 500, 70, col="#ffd23f", rot=-0.06)


def s_ampul(ctx, t, ep):                  # Gece düşündüm, aslında bir bakıma ben ev sahibimin gelir kaynağıyım.
    bedroom_bg(ctx, t)
    tb = T("aslında")
    tg = T("gelir")
    yusuf(ctx, 300, 1000, 0.85, t, look=(0.3, -0.5), smile=0.7 if t > tb else -0.1, wide=1.4 if t > tb else 1.0,
          legs_on=False)
    bed_front(ctx, t)
    # ampul
    if t > tb:
        u = back_out(min(1, (t - tb) / 0.3))
        ctx.save(); ctx.translate(300, 560); ctx.scale(u, u)
        ctx.set_source_rgba(1, 0.95, 0.5, 0.35 + 0.15 * math.sin(t * 12)); ell(ctx, 0, 0, 150, 150); ctx.fill()
        ell(ctx, 0, 0, 70, 80); fs(ctx, "#ffe066", 6)
        rrect(ctx, -32, 70, 64, 50, 8); fs(ctx, "#9a9a9a", 5)
        ctx.restore()
    # para akışı: Yusuf → ev sahibi kartı
    if t > T("ev", tb):
        card(ctx, t, T("ev", tb), 780, 820, 400, 380)
        if t > T("ev", tb) + 0.15:
            ctx.save(); ctx.rectangle(580, 630, 400, 380); ctx.clip()
            mehmet(ctx, 780, 840, 0.55, t, m=0.0, smile=0.8, legs_on=False, tespih=False)
            ctx.restore()
            text(ctx, "EV SAHİBİ", 780, 990, 40, INK, None)
        for k in range(4):
            ph = ((t - T("ev", tb)) * 0.9 + k / 4) % 1
            coin(ctx, 420 + 260 * ph, 900 - 120 * math.sin(ph * math.pi), 30, 1 - ph * 0.3)
    vignette(ctx)
    pop_text(ctx, t, T("Gece", 7.5), "GECE DÜŞÜNDÜM…", 540, 260, 70, "#ffffff")
    if t > tg:
        stamp(ctx, t, tg, "GELİR KAYNAĞI BENİM!", 540, 440, 58, col="#ffd23f", rot=-0.05)


def s_maas(ctx, t, ep):                   # Bir nevi maaşını benden alıyor yani bu adam.
    bg_burst(ctx, "#f6ecd6", "#d9a441")
    hatch(ctx, 0, 0, W, H, 0.05)
    tm = T("maaşını", 14.0)
    paper(ctx, 540, 900, 760, 760, -0.04, [("MAAŞ BORDROSU", 52, None), ("Personel: MEHMET", 48, INK),
          ("Görevi: EV SAHİBİ", 44, "#6b5a49"), ("Ödeyen:", 44, "#6b5a49")], t, T("Bir", 14.0))
    if t > T("benden", tm):
        stamp(ctx, t, T("benden", tm), "YUSUF (KİRACI)", 560, 1150, 62, col="#c8553d", rot=-0.08)
    mehmet(ctx, 960, 1290, 0.5, t, m=0.0, smile=0.6, legs_on=False, tespih=False)
    yusuf(ctx, 120, 1290, 0.5, t, look=(0.4, 0), smile=0.8, legs_on=False)
    vignette(ctx)
    pop_text(ctx, t, tm, "MAAŞINI BENDEN ALIYOR!", 540, 330, 66, "#ffffff")


def s_beyin(ctx, t, ep):                  # Gece dört, kafa bu kadar çalışıyor.
    bedroom_bg(ctx, t)
    digital_clock(ctx, 540, 330, 1.3)
    # dev kafa + dönen çarklar
    ctx.save(); ctx.translate(540, 980)
    ell(ctx, 0, 0, 380, 330); fs(ctx, "#f2a7b4", 8)
    for k in range(-3, 4):
        ctx.move_to(k * 90, -300 + abs(k) * 25); ctx.curve_to(k * 90 + 60, -150, k * 90 - 60, 0, k * 90, 200 - abs(k) * 30)
        ctx.set_source_rgba(0.6, 0.25, 0.35, 0.5); ctx.set_line_width(10); ctx.stroke()
    for (gx, gy, r, sp) in ((-130, -40, 110, 1), (100, 60, 80, -1.4), (130, -150, 60, 2)):
        ctx.save(); ctx.translate(gx, gy); ctx.rotate(t * 4 * sp)
        for j in range(10):
            ctx.save(); ctx.rotate(j * math.pi / 5); rrect(ctx, -14, -r - 24, 28, 34, 4); fs(ctx, "#8e877c", 4); ctx.restore()
        ell(ctx, 0, 0, r, r); fs(ctx, "#a39b8e", 6); ell(ctx, 0, 0, r * 0.3, r * 0.3); fs(ctx, "#6b6b6b", 4)
        ctx.restore()
    ctx.restore()
    for k in range(3):   # buhar
        ph = (t * 1.2 + k / 3) % 1
        ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - ph)); ell(ctx, 380 + k * 160, 640 - 200 * ph, 40 + 30 * ph, 30 + 20 * ph); ctx.fill()
    vignette(ctx)
    pop_text(ctx, t, T("Gece", 17.0), "GECE 4!", 540, 520, 90, "#ffd23f")
    if t > T("çalışıyor"):
        stamp(ctx, t, T("çalışıyor"), "TAM KAPASİTE", 540, 1420, 66, col="#ffffff", rot=0.06)


def s_patron(ctx, t, ep):                 # Maaşını benden alıyorsa o durumda ben ev sahibimin patronuyum.
    office_bg(ctx, t)
    tp = T("patronu")
    tal = T("alıyorsa")
    suit = t > tal
    # Mehmet: personel gibi önde, ellerini bağlamış
    mehmet(ctx, 800, 760, 0.8, t, m=0.0, look=(-0.5, 0), smile=-0.2 if t > tp else 0.3, wide=1.3 if t > tp else 1.0,
           sweat=t > tp, legs_on=True, tespih=False)
    yusuf(ctx, 320, 820, 0.85, t, look=(0.5, 0), smile=0.9 if suit else 0.3, suit=suit, glasses=suit, legs_on=False)
    desk(ctx, 1180, "PATRON: YUSUF" if t > tp - 0.1 else None)
    if suit:   # takım elbise geçişi: yıldız parıltısı
        k = (t - tal) / 0.5
        if k < 1:
            for j in range(6):
                a = j * math.pi / 3 + k * 2
                ctx.set_source_rgba(1, 0.9, 0.3, 1 - k)
                ell(ctx, 320 + math.cos(a) * 220 * k, 900 + math.sin(a) * 220 * k, 20, 20); ctx.fill()
    vignette(ctx)
    pop_text(ctx, t, T("Dedim", 20.0), "O ZAMAN…", 540, 300, 80, "#ffffff")
    if t > tp:
        stamp(ctx, t, tp, "PATRONU BENİM!", 540, 460, 82, col="#e8433f", rot=-0.06)


def s_cagirdi(ctx, t, ep):                # Ne olacak ya dedim, konuşurum dedim. Mehmet abi bizi çağırdı.
    landlord_bg(ctx, t)
    tc = T("Mehmet", 26.0)
    rrect(ctx, 600, 980, 420, 300, 60); fs(ctx, "#8c2f3a", 6)             # berjer
    mehmet(ctx, 810, 900, 0.78, t, m=0.0, look=(-0.6, 0), smile=0.5, legs_on=True,
           point=t > T("çağırdı"))
    ent = ease(min(1, max(0, (t - (tc - 0.4)) / 0.9))) if t > tc - 0.4 else 0
    xx = 330 if t < tc - 0.4 else -250 + 580 * ent
    yusuf(ctx, xx, 860, 0.78, t, look=(0.5, 0), smile=0.8, walk=t * 9 if 0 < ent < 1 else 0)
    vignette(ctx)
    if t < tc:
        pop_text(ctx, t, T("Ne", 26.0), "NE OLACAK YA!", 540, 300, 84, "#ffffff")
        if t > T("Konuşurum"):
            stamp(ctx, t, T("Konuşurum"), "KONUŞURUM!", 540, 450, 66, col="#ffd23f", rot=0.05)
    else:
        card(ctx, t, tc, 540, 300, 760, 140)
        if t > tc + 0.12:
            text(ctx, "MEHMET ABİ ÇAĞIRDI", 540, 322, 56, INK, None)


def s_tufe(ctx, t, ep):                   # (Mehmet) Yusuf işte TÜFE oranına göre… %30 zam yapacağım kiraya. / dedim Mehmet bey.
    landlord_bg(ctx, t)
    tt = 31.62
    t30 = 34.90
    # TÜFE panosu
    ctx.save(); ctx.translate(300, 560)
    rrect(ctx, -230, -170, 460, 340, 14); fs(ctx, "#fbf5e6", 7)
    text(ctx, "TÜFE", 0, -100, 60, "#c8553d", None)
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6); ctx.move_to(-190, 140); ctx.line_to(190, 140); ctx.stroke()
    for i in range(5):
        hgt = 40 + i * 45 * (0.6 + 0.4 * ease(min(1, max(0, (t - tt) / 1.0))))
        rrect(ctx, -170 + i * 72, 140 - hgt, 50, hgt, 4); fs(ctx, "#d9a441", 4)
    ctx.restore()
    mehmet(ctx, 760, 880, 0.82, t, look=(-0.5, 0), smile=0.6 if t < t30 else 0.9, legs_on=True, point=t > tt)
    yusuf(ctx, 300, 1180, 0.62, t, look=(0.5, -0.2), smile=-0.4, wide=1.3 if t > t30 else 1.0, sweat=t > t30,
          legs_on=False, suit=t > 36.3, glasses=t > 36.3)
    vignette(ctx)
    if t < t30:
        if t > T("falan", 33.0):
            pop_text(ctx, t, T("falan", 33.0), "FALAN FİLAN…", 760, 300, 70, "#ffffff", rot=0.04)
        else:
            pop_text(ctx, t, tt, "TÜFE ORANINA GÖRE…", 540, 300, 64, "#ffffff")
    else:
        stamp(ctx, t, t30, "%30 ZAM!", 600, 330, 110, col="#e8433f", rot=-0.07)
        if t > T("Mehmet", 36.0):
            card(ctx, t, T("Mehmet", 36.0), 300, 860, 420, 120)
            if t > T("Mehmet", 36.0) + 0.12:
                text(ctx, "MEHMET BEY…", 300, 882, 50, INK, None)


def s_performans(ctx, t, ep):             # Ev sahibi pozisyonunda performansınızı çok beğeniyoruz ama zam için bütçemiz yok.
    office_bg(ctx, t)
    tp = T("performansınızı")
    tb = T("bütçemiz")
    tama = T("ama", 40.5)
    yusuf(ctx, 300, 820, 0.85, t, look=(0.5, 0.1), smile=0.9, suit=True, glasses=True, legs_on=False, folder=True)
    mehmet(ctx, 800, 760, 0.8, t, m=0.0, look=(-0.5, 0), smile=0.6 if t < tama else -0.5,
           wide=1.0 if t < tama else 1.5, legs_on=True, tespih=False, sweat=t > tb)
    desk(ctx, 1180, "İNSAN KAYNAKLARI")
    vignette(ctx)
    # değerlendirme kartı
    if t > tp:
        card(ctx, t, tp, 540, 420, 900, 330)
        if t > tp + 0.12:
            text(ctx, "PERFORMANS DEĞERLENDİRME", 540, 320, 44, "#6b5a49", None)
            text(ctx, "Pozisyon: EV SAHİBİ", 540, 395, 50, INK, None)
            n = min(5, int((t - tp) / 0.18) + 1)
            text(ctx, "★" * n + "☆" * (5 - n), 540, 500, 84, "#d9a441", INK, 6)
    else:
        pop_text(ctx, t, T("Ev", 37.5), "EV SAHİBİ POZİSYONU…", 540, 330, 62, "#ffffff")
    if t > tb:
        stamp(ctx, t, tb, "ZAM BÜTÇESİ: 0 ₺", 540, 700, 72, col="#e8433f", rot=-0.06)


def s_final(ctx, t, ep):                  # (Mehmet) Senin dede a**na koyarım!  → döngü: yatak sahnesine dönüş
    if t > 46.15:
        s_yatak(ctx, t, ep, loop=True)
        if t > ep.end - 1.4:
            text(ctx, "Kiracılar, ev sahibiniz ne dedi?", 540, 300, 46, "#ffd23f", INK, 7)
        return
    bg_burst(ctx, "#ff8a5c", "#8c1f1a")
    hatch(ctx, 0, 0, W, H, 0.06)
    shake = 8 * math.sin(t * 60) if t > T("Senin", 44.0) + 0.2 else 0
    ctx.save(); ctx.translate(shake, 0)
    mehmet(ctx, 540, 820, 1.15, t, look=(0, 0), angry=1.0, smile=-0.6, wide=1.3, red=min(1, (t - 44.2) / 0.6),
           steam=True, legs_on=False, tespih=True)
    ctx.restore()
    yusuf(ctx, 170, 1290, 0.5, t, m=0.0, look=(0.6, -0.4), smile=-0.7, wide=1.6, sweat=True, suit=True, glasses=True,
          legs_on=False)
    vignette(ctx)
    pop_text(ctx, t, T("Senin", 44.0), "SENİN DEDENİ…", 540, 330, 92, "#ffffff", rot=-0.05)
    if t > T("dede", 44.0) + 0.2:
        ctx.save(); ctx.translate(540, 470); ctx.rotate(0.04)
        rrect(ctx, -300, -55, 600, 110, 12); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
        text(ctx, "#@%&!!", 0, 22, 70, "#ffd23f", None)
        ctx.restore()


def _frame_wrap(f):
    def g(ctx, t):
        NOW_T[0] = t
        f(ctx, t)
    return g


SCENES = [(0, s_yatak), (T("Düşündüm") - 0.05, s_zam), (T("Gece", 7.5) - 0.05, s_ampul),
          (T("Bir", 14.0) - 0.05, s_maas), (T("Gece", 17.0) - 0.05, s_beyin), (T("Dedim", 20.0) - 0.05, s_patron),
          (T("Ne", 26.0) - 0.05, s_cagirdi), (T("Gittik") - 0.05, s_tufe), (T("Ev", 37.5) - 0.05, s_performans),
          (T("Senin", 44.0) - 0.05, s_final)]
run(ep, _frame_wrap(make_frame(ep, SCENES, HOOK)), sys.argv)
