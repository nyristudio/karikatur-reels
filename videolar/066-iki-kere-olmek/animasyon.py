import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

# Kaynak: TikTok @tuzbiberstandup 7391822271876271366 — "İnsan iki kere ölür mü? 🎤 Fırat Aksal"
# src_cut.mp4 / tr_cut.json: kes.py ile seyirci etkileşimi (19–36,8 sn) ve kahkaha araları kesilmiş ses (55,15 sn)
D = "/tmp/claude-0/-home-claude-karikatur-reels/b2248506-f291-52a6-9964-e24e442c110b/scratchpad/ep"
FIX = {"inçede": "ilçede", "taşak": "t*şak", "amına": "a*ına", "bokay": "b*ka", "aramaz": "yaramaz",
       "Hala": "Hâlâ", "Morg'da": "Morgda"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 55.15, FIX)
HOOK = ("Mezarını kazarken…", "ÖLÜ DİRİLDİ!")
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
T = ep.wt

AMCA = "#7a5c3e"      # amcanın yeleği
BABA = "#5f7f9e"
BEN = "#2b2b2b"
MEHMET = "#6d8a4a"
WHITE = "#f4efe4"


# ------------------------------------------------------------------ karakterler
def kasket(ctx, x, hy, s, col="#5a4636"):
    ctx.save(); ctx.translate(x, hy); ctx.scale(s, s)
    ctx.move_to(-100, -38); ctx.curve_to(-104, -132, 96, -140, 104, -44); ctx.curve_to(40, -62, -40, -60, -100, -38)
    fs(ctx, col, 6)
    ctx.move_to(-20, -50); ctx.curve_to(60, -70, 150, -58, 160, -34); ctx.curve_to(110, -30, 40, -34, -20, -50)
    fs(ctx, col, 6)
    ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(3)
    for k in range(-60, 80, 30):
        ctx.move_to(k, -60); ctx.line_to(k + 10, -120); ctx.stroke()
    ctx.restore()


def amca(ctx, x, y, s, t, m=0.0, look=(0, 0), angry=0.0, smile=0.0, wide=1.0, red=0.0, legs_on=True,
         shake=0.0, arms_up=False, **hk):
    """Amca: kasketli, kalın bıyıklı, yelekli. y = boyun."""
    x += shake * 7 * math.sin(t * 55)
    if legs_on:
        legs(ctx, x, y + 300 * s, s, "#4a4440")
    body(ctx, x, y + 70 * s, s, AMCA)
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)          # gömlek
    ctx.move_to(-34, 0); ctx.line_to(0, 90); ctx.line_to(34, 0); ctx.close_path(); fs(ctx, "#e9e2cf", 4)
    ctx.restore()
    if arms_up:
        for sg in (-1, 1):
            arm(ctx, x + sg * 100 * s, y + 120 * s, x + sg * 190 * s, y - 120 * s, s, sleeve=AMCA)
    skin = "#e2a97f"
    if red > 0:
        k = min(1, red)
        c0 = rgb(skin); c1 = rgb("#e0574a")
        skin = "#%02x%02x%02x" % tuple(int(255 * (c0[i] * (1 - k) + c1[i] * k)) for i in range(3))
    head(ctx, x, y - 30 * s, s, skin, m, look, moustache=True, angry=angry, smile=smile, wide=wide, **hk)
    kasket(ctx, x, y - 30 * s, s)
    if red > 0.5:                                                      # buhar
        for sg in (-1, 1):
            ph = (t * 1.8 + (0.5 if sg > 0 else 0)) % 1
            ctx.set_source_rgba(1, 1, 1, 0.85 * (1 - ph))
            ell(ctx, x + sg * (120 + 40 * ph) * s, y - (90 + 140 * ph) * s, (26 + 30 * ph) * s, (20 + 24 * ph) * s); ctx.fill()


def baba(ctx, x, y, s, t, m=0.0, look=(0, 0), **hk):
    person(ctx, x, y, s, t, m, look, shirt=BABA, skin="#e2a97f", hair="short", moustache=True, **hk)


def ben(ctx, x, y, s, t, m=0.0, look=(0, 0), **hk):
    person(ctx, x, y, s, t, m, look, shirt=BEN, hair="short", beard=True, **hk)


def white_beard(ctx, x, hy, s):
    ctx.save(); ctx.translate(x, hy); ctx.scale(s, s)
    ctx.move_to(-82, 30); ctx.curve_to(-80, 150, -20, 170, 0, 175); ctx.curve_to(20, 170, 80, 150, 82, 30)
    ctx.curve_to(50, 95, -50, 95, -82, 30); fs(ctx, WHITE, 5)
    ctx.move_to(-40, 50); ctx.curve_to(-20, 38, 20, 38, 40, 50); ctx.curve_to(20, 60, -20, 60, -40, 50); fs(ctx, WHITE, 4)
    ctx.restore()


def takke(ctx, x, hy, s):
    ctx.save(); ctx.translate(x, hy); ctx.scale(s, s)
    ctx.move_to(-80, -62); ctx.curve_to(-70, -120, 70, -120, 80, -62); ctx.close_path(); fs(ctx, WHITE, 5)
    ctx.restore()


def ahmet_head(ctx, x, hy, s, closed=True, one_eye=False, wide=1.0):
    head(ctx, x, hy, s, "#e8b48c", 0.0, (0, 0), closed=closed and not one_eye, wide=wide)
    if one_eye:      # bir gözü açık, biri kapalı
        ctx.save(); ctx.translate(x, hy); ctx.scale(s, s)
        ell(ctx, 34, 0, 24, 8); ctx.set_source_rgb(*rgb("#e8b48c")); ctx.fill()
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6); ctx.move_to(14, 2); ctx.line_to(54, 2); ctx.stroke()
        ctx.restore()
    white_beard(ctx, x, hy, s)
    takke(ctx, x, hy, s)


def ahmet(ctx, x, y, s, t, look=(0, 0), cane=True):
    """Hacı Ahmet Dayı: beyaz takke, beyaz sakal, bastonlu (konuşmaz)."""
    legs(ctx, x, y + 300 * s, s, "#5b5f4a")
    body(ctx, x, y + 70 * s, s, "#8f8a73")
    if cane:
        ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_source_rgb(*rgb("#6b4a2b")); ctx.set_line_width(16 * s)
        ctx.move_to(x + 170 * s, y + 190 * s); ctx.line_to(x + 190 * s, y + 560 * s); ctx.stroke()
        ctx.arc(x + 140 * s, y + 190 * s, 30 * s, math.pi, 0); ctx.stroke()
        ctx.restore()
        arm(ctx, x + 100 * s, y + 120 * s, x + 172 * s, y + 200 * s, s, sleeve="#8f8a73")
    head(ctx, x, y - 30 * s, s, "#e8b48c", 0.0, look, smile=0.4)
    white_beard(ctx, x, y - 30 * s, s)
    takke(ctx, x, y - 30 * s, s)


def mehmet(ctx, x, y, s, t, m=0.0, look=(0, 0), legs_on=True, **hk):
    if legs_on:
        legs(ctx, x, y + 300 * s, s, "#3c3a3f")
    body(ctx, x, y + 70 * s, s, MEHMET)
    head(ctx, x, y - 30 * s, s, "#e9b48f", m, look, hair="short", moustache=True, **hk)


def shovel(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.rectangle(-8, -260, 16, 300); fs(ctx, "#8a5a2b", 4)
    ctx.move_to(-46, 30); ctx.line_to(46, 30); ctx.line_to(40, 110); ctx.curve_to(20, 140, -20, 140, -40, 110); ctx.close_path()
    fs(ctx, "#9aa3ad", 5)
    ctx.restore()


def portrait(ctx, x, y, s, t, t0, ribbon=True, label=None):
    if t < t0:
        return
    u = back_out(min(1, (t - t0) / 0.3))
    ctx.save(); ctx.translate(x, y); ctx.scale(u * s, u * s)
    rrect(ctx, -170, -210, 340, 420, 12); fs(ctx, "#6b4a2b", 12)
    ctx.rectangle(-145, -185, 290, 370); ctx.set_source_rgb(*rgb("#e9dcc0")); ctx.fill()
    ahmet_head(ctx, 0, -20, 1.0, closed=False)
    body(ctx, 0, 90, 0.7, "#8f8a73")
    if ribbon:
        ctx.save(); ctx.translate(110, -170); ctx.rotate(0.6)
        ctx.rectangle(-120, -24, 240, 48); fs(ctx, "#1d1a18", 3)
        ctx.restore()
    ctx.restore()
    if label:
        text(ctx, label, x, y + 260 * s * u, 44, "#ffffff", INK, 8)


# ------------------------------------------------------------------ arka planlar
def village_bg(ctx, t):
    sky_bg(ctx)
    ell(ctx, 860, 230, 70, 70); ctx.set_source_rgb(1, 0.93, 0.7); ctx.fill()
    for k, (hx, hc) in enumerate(((0, "#a7a265"), (520, "#98955a"))):          # tepeler
        ctx.move_to(hx - 200, 900); ctx.curve_to(hx + 100, 520, hx + 400, 520, hx + 760, 900); ctx.close_path()
        fs(ctx, hc, 4)
    for i, (hx, hw, hh, col) in enumerate(((40, 300, 300, "#e6d3ac"), (380, 260, 260, "#d9b98a"), (720, 320, 320, "#e8d9b8"))):
        ctx.rectangle(hx, 960 - hh, hw, hh); fs(ctx, col, 6)                  # köy evleri
        ctx.move_to(hx - 30, 960 - hh); ctx.line_to(hx + hw / 2, 960 - hh - 120); ctx.line_to(hx + hw + 30, 960 - hh)
        ctx.close_path(); fs(ctx, "#b0573f", 6)
        rrect(ctx, hx + hw / 2 - 45, 960 - hh + 60, 90, 90, 6); fs(ctx, "#5d7f9a", 5)
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(4)
        ctx.move_to(hx + hw / 2, 960 - hh + 60); ctx.line_to(hx + hw / 2, 960 - hh + 150); ctx.stroke()
    rrect(ctx, 760, 480, 270, 80, 8); fs(ctx, "#2f5f9e", 5)
    text(ctx, "İLÇE MEYDANI", 895, 532, 30, "#ffffff", None)
    ctx.rectangle(886, 560, 16, 400); fs(ctx, "#7d7d7d", 4)
    ctx.rectangle(0, 960, W, 960); ctx.set_source_rgb(*rgb("#bfa47a")); ctx.fill()
    for k in range(6):
        ctx.rectangle(0, 1010 + k * 120, W, 10); ctx.set_source_rgba(0.45, 0.3, 0.15, 0.25); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def cemetery_bg(ctx, t, hole=True):
    sky_bg(ctx, 0.15)
    for x in (90, 980, 820):                                              # selviler
        ctx.move_to(x, 960); ctx.curve_to(x - 50, 760, x - 12, 560, x, 470)
        ctx.curve_to(x + 12, 560, x + 50, 760, x, 960); fs(ctx, PAL["tree"], 4)
    ctx.rectangle(0, 860, W, 1060); ctx.set_source_rgb(*rgb("#9c9a62")); ctx.fill()
    for i, (gx, gy) in enumerate(((230, 860), (420, 840), (640, 870), (900, 850), (330, 930), (760, 935))):
        rrect(ctx, gx - 40, gy - 130, 80, 140, 30); fs(ctx, "#b9b4a8", 5)
        ctx.set_source_rgba(0, 0, 0, 0.25); ctx.rectangle(gx - 22, gy - 90, 44, 6); ctx.fill()
    rrect(ctx, 70, 380, 260, 80, 8); fs(ctx, "#3e5a3a", 5)
    text(ctx, "MEZARLIK", 200, 432, 34, "#ffffff", None)
    if hole:
        ell(ctx, 540, 1230, 330, 70); ctx.set_source_rgb(*rgb("#3a2a1e")); ctx.fill()
        ctx.move_to(780, 1250); ctx.curve_to(820, 1080, 1000, 1060, 1060, 1250); ctx.close_path(); fs(ctx, "#7a5a3a", 5)
    hatch(ctx, 0, 0, W, H, 0.05)


def morgue_bg(ctx, t):
    ctx.set_source_rgb(*rgb("#bcd3cb")); ctx.paint()
    ctx.set_source_rgba(0.3, 0.45, 0.42, 0.35); ctx.set_line_width(3)
    for k in range(0, W, 90):
        ctx.move_to(k, 0); ctx.line_to(k, 1250); ctx.stroke()
    for k in range(0, 1250, 90):
        ctx.move_to(0, k); ctx.line_to(W, k); ctx.stroke()
    for k in range(3):                                                    # morg dolapları
        rrect(ctx, 60 + k * 170, 300, 150, 150, 8); fs(ctx, "#a7b3b8", 5)
        ell(ctx, 135 + k * 170, 375, 16, 10); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
    rrect(ctx, 760, 470, 240, 80, 8); fs(ctx, "#fff4d6", 5)
    text(ctx, "MORG", 880, 524, 40, INK, None)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#7f8f8a")); ctx.fill()
    g = cairo.RadialGradient(540, 120, 20, 540, 300, 900)                # tavan lambası
    g.add_color_stop_rgba(0, 1, 1, 0.85, 0.55); g.add_color_stop_rgba(1, 1, 1, 0.85, 0)
    ctx.set_source(g); ctx.paint()
    hatch(ctx, 0, 0, W, H, 0.05)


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


def dirt(ctx, t, x, y, n=7, sp=1.0):
    for k in range(n):
        ph = (t * 1.6 * sp + k / n) % 1
        dx = (k - n / 2) * 26 + ph * 220
        ell(ctx, x + dx, y - 320 * ph + 360 * ph * ph, 14, 11); ctx.set_source_rgba(0.35, 0.24, 0.14, 1 - ph * 0.5); ctx.fill()


# ------------------------------------------------------------------ sahneler
def s_aile(ctx, t, ep):           # baba tarafında çok pot kırılır: amcamda, babamda, bende
    z = 1.18 - 0.18 * ease(min(1, t / 2.8))
    ctx.save(); ctx.translate(540, 1000); ctx.scale(z, z); ctx.translate(-540, -1000)
    village_bg(ctx, t)
    amca(ctx, 210, 860, 0.62, t, 0.0, look=(0.4, 0), smile=0.3)
    baba(ctx, 540, 880, 0.62, t, 0.0, look=(0.3, 0), smile=0.3)
    ben(ctx, 860, 880, 0.62, t, ep.M(t), look=(-0.3, 0), smile=0.5)
    ctx.restore()
    vignette(ctx)
    stamp(ctx, t, T("amcamda") , "POT ✓", 210, 560, 54)
    stamp(ctx, t, T("babamda"), "POT ✓", 540, 580, 54)
    stamp(ctx, t, T("bende"), "POT ✓", 860, 580, 54)


def s_ahmet(ctx, t, ep):          # ilçede Hacı Ahmet dayı öldü — uzaktan akraba, oğlu amcamın kankası
    village_bg(ctx, t)
    to = T("öldü", SEG[1])
    if t < SEG[2]:
        if t < to:
            ahmet(ctx, 540, 860, 0.72, t, look=(0, 0.1))
            pop_text(ctx, t, T("Hacı", SEG[1]) - 0.05, "HACI AHMET DAYI", 540, 360, 78, "#ffffff")
        else:
            portrait(ctx, 540, 820, 1.1, t, to, ribbon=True)
            pop_text(ctx, t, to, "ÖLDÜ…", 540, 360, 96, "#ffffff")
        vignette(ctx)
        return
    portrait(ctx, 540, 560, 0.62, t, -1, ribbon=True)
    text(ctx, "UZAKTAN AKRABA", 540, 300, 50, "#ffd23f", INK, 8)
    tk = T("oğlu", SEG[2])
    if t > tk - 0.1:
        mehmet(ctx, 330, 1020, 0.55, t, 0.0, look=(0.5, 0), smile=0.6)
        text(ctx, "OĞLU MEHMET", 330, 1440, 40, "#ffffff", INK, 7)
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(8)
        ctx.move_to(470, 790); ctx.line_to(380, 870); ctx.stroke()
    ta = T("amcamın", SEG[2])
    if t > ta - 0.1:
        amca(ctx, 760, 1020, 0.55, t, 0.0, look=(-0.5, 0), smile=0.6)
        heart(ctx, 545, 980 + 8 * math.sin(t * 6), 46)
        pop_text(ctx, t, T("yakın", SEG[2]), "KANKA!", 545, 880, 64, PAL["red"])
    vignette(ctx)


def s_kazma(ctx, t, ep):          # direkt gömmeye gittiler — mezar kazmaya gitti amcamlar
    cemetery_bg(ctx, t)
    dig = math.sin(t * 7)
    for k, (xx, who) in enumerate(((400, 0), (690, 1))):
        if who == 0:
            amca(ctx, xx, 900, 0.58, t, 0.0, look=(0.3, 0.5), smile=0.2)
        else:
            man(ctx, xx, 900, 0.58, t, 0.0, look=(-0.3, 0.5), shirt="#8a6b4a", moustache=True)
            legs(ctx, xx, 900 + 300 * 0.58, 0.58, "#4a4440")
        shovel(ctx, xx + (60 if who == 0 else -60), 1060 + 20 * (dig if k == 0 else -dig), 0.8, 0.5 * (1 if who == 0 else -1))
    dirt(ctx, t, 520, 1180)
    vignette(ctx)
    if t < SEG[4]:
        pop_text(ctx, t, T("direkt", SEG[3]), "DİREKT GÖMMEYE!", 540, 330, 82, "#ffffff")
    else:
        pop_text(ctx, t, SEG[4] + 0.1, "MEZAR HAZIRLANIYOR", 540, 330, 70, "#ffd23f")


def s_dogu(ctx, t, ep):           # bizim doğuda öyledir — hemen gömerler, çok bekletmezler
    bg_burst(ctx, "#f3dcb4", "#c98b58")
    hatch(ctx, 0, 0, W, H, 0.05)
    cx, cy, r = 540, 930, 270
    rrect(ctx, cx - 40, cy - r - 70, 80, 60, 10); fs(ctx, "#9aa3ad", 5)
    ctx.arc(cx, cy, r, 0, 2 * math.pi); fs(ctx, "#fdf6e3", 12)
    for k in range(12):
        a = k * math.pi / 6
        ctx.set_source_rgb(*rgb(INK)); ctx.arc(cx + math.sin(a) * r * 0.82, cy - math.cos(a) * r * 0.82, 8, 0, 2 * math.pi); ctx.fill()
    a = (t - SEG[5]) * 14
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(*rgb(PAL["red"])); ctx.set_line_width(16)
    ctx.move_to(cx, cy); ctx.line_to(cx + math.sin(a) * r * 0.75, cy - math.cos(a) * r * 0.75); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    for k in range(5):                                                    # hız çizgileri
        ctx.set_source_rgba(0.17, 0.14, 0.12, 0.6); ctx.rectangle(cx + r + 30, cy - 100 + k * 50, 60 + 30 * (k % 2), 10); ctx.fill()
        ctx.rectangle(cx - r - 90 - 30 * (k % 2), cy - 100 + k * 50, 60 + 30 * (k % 2), 10); ctx.fill()
    vignette(ctx)
    pop_text(ctx, t, SEG[5] + 0.1, "BİZİM DOĞUDA:", 540, 330, 76, "#ffffff")
    pop_text(ctx, t, T("hemen", SEG[5]), "ÖLDÜN → HEMEN GÖMÜLDÜN", 540, 470, 54, "#ffd23f")
    stamp(ctx, t, T("bekletmezler", SEG[5]), "BEKLEME YOK!", 540, 1330, 64)


def newspaper(ctx, t, t0, x, y, head1, head2):
    if t < t0:
        return
    k = min(1, (t - t0) / 0.5)
    ctx.save(); ctx.translate(x, y); ctx.rotate((1 - ease(k)) * 6.0); ctx.scale(0.2 + 0.8 * ease(k), 0.2 + 0.8 * ease(k))
    ctx.rotate(-0.04)
    ctx.rectangle(-400, -300, 800, 600); fs(ctx, "#f3ecd9", 8)
    text(ctx, "İLÇE GAZETESİ", 0, -230, 40, INK, None)
    ctx.set_source_rgb(*rgb(INK)); ctx.rectangle(-370, -200, 740, 6); ctx.fill()
    text(ctx, head1, 0, -110, 84, PAL["red"], None)
    text(ctx, head2, 0, -10, 84, PAL["red"], None)
    for j in range(5):
        ctx.set_source_rgba(0.2, 0.2, 0.2, 0.35); ctx.rectangle(-370, 60 + j * 40, 420, 14); ctx.fill()
    rrect(ctx, 90, 50, 270, 210, 6); fs(ctx, "#d8cdb2", 4)
    ahmet_head(ctx, 225, 150, 0.6, closed=False, wide=1.4)
    ctx.restore()


def s_haber(ctx, t, ep):          # sonra bir haber geldi: ölmedi, dirildi — tıpta var mıymış, milyonda bir
    village_bg(ctx, t)
    if t < SEG[7]:
        newspaper(ctx, t, SEG[6], 540, 860, "ÖLMEDİ,", "DİRİLDİ!")
        pop_text(ctx, t, SEG[6] + 0.1, "SON DAKİKA!", 540, 330, 90, "#ffd23f")
        vignette(ctx)
        return
    # doktor kafa kaşıyor
    legs(ctx, 540, 900 + 300 * 0.66, 0.66, "#6b7a8a")
    body(ctx, 540, 900 + 70 * 0.66, 0.66, "#f6f6f2")
    arm(ctx, 540 + 100 * 0.66, 900 + 110 * 0.66, 540 + 110 * 0.66, 900 - 100 * 0.66, 0.66, sleeve="#f6f6f2")
    head(ctx, 540, 900 - 30 * 0.66, 0.66, "#e9b48f", 0.0, (0.2, -0.4), hair="short", wide=1.3)
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6)
    ctx.move_to(500, 960); ctx.curve_to(470, 1060, 610, 1060, 580, 960); ctx.stroke()     # steteskop
    for k in range(3):
        aa = t * 3 + k * 2.1
        text(ctx, "?", 540 + math.cos(aa) * 170, 680 + math.sin(aa) * 30, 80, "#ffd23f", INK, 6)
    vignette(ctx)
    pop_text(ctx, t, SEG[7] + 0.1, "TIPTA VAR MIYMIŞ?", 540, 330, 76, "#ffffff")
    stamp(ctx, t, T("milyonda", SEG[7]), "1 / 1.000.000", 540, 1340, 64, "#2f5f9e", 0.08)


def s_morg(ctx, t, ep):           # morgda nabzının tekrar attığını fark etmişler
    morgue_bg(ctx, t)
    tn = T("nabzını", SEG[8])
    alive = t > tn
    PERS = lambda: person(ctx, 900, 960, 0.5, t, 0.0, look=(-0.6, 0.4), shirt="#4f8a8b", wide=1.5 if alive else 1.0, smile=-0.5 if alive else 0.0)
    # sedye
    ctx.rectangle(140, 1090, 640, 40); fs(ctx, "#c9ced2", 5)
    for xx in (190, 730):
        ctx.rectangle(xx - 8, 1130, 16, 160); fs(ctx, "#9aa3ad", 4)
        ell(ctx, xx, 1300, 22, 22); fs(ctx, "#3a3a3a", 4)
    ahmet_head(ctx, 260, 1020, 0.55, closed=True, one_eye=alive)
    ctx.move_to(330, 1100); ctx.curve_to(380, 1000, 760, 1000, 790, 1100); ctx.close_path(); fs(ctx, "#f4f4f0", 5)
    # monitör
    ctx.save(); ctx.translate(-200, 0)
    rrect(ctx, 720, 560, 300, 230, 14); fs(ctx, "#2f3640", 7)
    ctx.rectangle(740, 580, 260, 190); ctx.set_source_rgb(*rgb("#0d2216")); ctx.fill()
    ctx.set_source_rgb(*rgb("#4cff7a")); ctx.set_line_width(5)
    ctx.move_to(745, 675)
    for i in range(50):
        xx = 745 + i * 5
        yy = 675
        if alive:
            ph = ((t - tn) * 1.4 + i / 50) % 1
            if 0.45 < ph < 0.5: yy = 600
            elif 0.5 <= ph < 0.55: yy = 740
        ctx.line_to(xx, yy)
    ctx.stroke()
    ctx.rectangle(860, 790, 20, 300); fs(ctx, "#9aa3ad", 4)
    ctx.restore()
    PERS()
    vignette(ctx)
    if not alive:
        pop_text(ctx, t, SEG[8] + 0.1, "MORG…", 540, 330, 90, "#ffffff")
    else:
        pop_text(ctx, t, tn, "BİP! BİP! NABIZ VAR!", 540, 330, 72, "#4cff7a")


def s_mezar2(ctx, t, ep):         # amcamlar mezar kazarken adam gelmiş: kazmayın dirildi — t*şak mı geçiyorsunuz
    cemetery_bg(ctx, t)
    tr_ = SEG[10]; ta = SEG[11]
    angry = t > ta - 0.1
    # amca çukurun içinde, belden yukarısı
    amca(ctx, 470, 1020, 0.6, t, ep.M(t) if angry else 0.0, look=(0.6, -0.1) if t > SEG[9] + 0.8 else (0, 0.6),
         angry=0.8 if angry else 0.0, red=1.0 if angry else 0.0, legs_on=False, shake=0.4 if angry else 0.0)
    ctx.move_to(140, 1210); ctx.curve_to(300, 1330, 700, 1330, 860, 1210); ctx.line_to(900, 1400); ctx.line_to(100, 1400)
    ctx.close_path(); fs(ctx, "#7a5a3a", 5)
    shovel(ctx, 340, 1120 + (0 if angry else 30 * math.sin(t * 7)), 0.8, -0.4 if not angry else -0.9)
    if not angry and t < SEG[9] + 0.8:
        dirt(ctx, t, 300, 1160)
    # koşarak gelen adam
    k = min(1, max(0, (t - SEG[9] - 0.3) / 1.6))
    mx = 1250 - 400 * ease(k)
    man(ctx, mx, 860, 0.55, t, ep.M(t) if tr_ - 0.05 < t < SEG[11] - 0.05 else 0.0, look=(-0.6, 0), shirt="#c8553d",
        moustache=True, wide=1.3 if t > tr_ else 1.0)
    legs(ctx, mx, 860 + 300 * 0.55, 0.55, "#3c3a3f", walk=t * 14 if k < 1 else 0.0)
    if k < 1 and t > SEG[9] + 0.3:
        for j in range(3):
            ctx.set_source_rgba(1, 1, 1, 0.7); ctx.rectangle(mx + 120 + j * 30, 900 + j * 60, 90, 10); ctx.fill()
    vignette(ctx)
    if t < tr_:
        pop_text(ctx, t, SEG[9] + 0.1, "AMCAM ÇUKURDA…", 540, 330, 80, "#ffffff")
    elif t < ta:
        bubble(ctx, 600, 380, 820, 180, (850, 640))
        text(ctx, "KAZMAYIN, KAZMAYIN!", 600, 365, 56, INK, None)
        text(ctx, "DİRİLDİ!", 600, 430, 56, PAL["red"], None)
    else:
        bubble(ctx, 520, 380, 900, 190, (470, 760))
        text(ctx, "T*ŞAK MI", 520, 360, 70, PAL["red"], None)
        text(ctx, "GEÇİYORSUNUZ?!", 520, 440, 70, PAL["red"], None)


def s_oyuncak(ctx, t, ep):        # mezar kazıyoruz, çocuk oyuncağı mı?
    cemetery_bg(ctx, t, hole=False)
    ctx.set_source_rgba(0.3, 0.1, 0.05, 0.35); ctx.paint()
    amca(ctx, 400, 860, 0.95, t, ep.M(t), look=(0.3, 0), angry=1.0, red=1.0, legs_on=False, shake=0.5)
    shovel(ctx, 160, 1250, 1.1, -0.25)
    # oyuncak kova + kürek
    bx, by = 820, 1160
    ctx.move_to(bx - 90, by - 120); ctx.line_to(bx + 90, by - 120); ctx.line_to(bx + 70, by + 40); ctx.line_to(bx - 70, by + 40)
    ctx.close_path(); fs(ctx, "#ff9a1f", 6)
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6); ctx.arc(bx, by - 120, 90, math.pi, 0); ctx.stroke()
    ctx.save(); ctx.translate(bx + 120, by - 60); ctx.rotate(0.4)
    ctx.rectangle(-6, -120, 12, 120); fs(ctx, "#3d7cc9", 3)
    ell(ctx, 0, 20, 30, 40); fs(ctx, "#3d7cc9", 4)
    ctx.restore()
    stamp(ctx, t, T("çocuk", SEG[12]), "?!", 820, 900, 90)
    vignette(ctx)
    pop_text(ctx, t, T("çocuk", SEG[12]) - 0.05, "ÇOCUK OYUNCAĞI MI?!", 540, 330, 76, "#ffd23f")


def s_tekrar(ctx, t, ep):         # sonra Ahmet dayı 3 gün sonra bir daha öldü
    village_bg(ctx, t)
    ctx.set_source_rgba(0.1, 0.08, 0.15, 0.35); ctx.paint()
    t0 = SEG[13]
    # takvim yaprakları
    flips = min(3, int(max(0, t - T("üç", t0)) / 0.25))
    rrect(ctx, 330, 470, 420, 380, 16); fs(ctx, "#fdf6e3", 8)
    ctx.rectangle(330, 470, 420, 90); fs(ctx, PAL["red"], 8)
    text(ctx, "ARALIK", 540, 532, 44, "#ffffff", None)
    text(ctx, str(14 + flips), 540, 760, 180, INK, None)
    portrait(ctx, 540, 1170, 0.65, t, T("öldü", t0) - 0.1, ribbon=True)
    vignette(ctx)
    pop_text(ctx, t, t0 + 0.1, "3 GÜN SONRA…", 540, 330, 86, "#ffffff")
    stamp(ctx, t, T("öldü", t0), "2. KEZ!", 760, 1020, 76)


def coffin(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-330, -40); ctx.line_to(330, -40); ctx.line_to(350, 40); ctx.line_to(-350, 40); ctx.close_path()
    fs(ctx, "#6b4a2b", 6)
    ctx.move_to(-320, -40); ctx.curve_to(-300, -140, 300, -140, 320, -40); ctx.close_path(); fs(ctx, "#2f7a4a", 6)
    ctx.set_source_rgba(1, 0.86, 0.3, 0.8); ctx.set_line_width(6)
    ctx.move_to(-280, -70); ctx.curve_to(-100, -100, 100, -100, 280, -70); ctx.stroke()
    ctx.restore()


def s_tabut(ctx, t, ep):          # cenazesini taşıyoruz, amcam: Mehmetciğim emin miyiz? — gömdükten sonra dirilse b*ka yaramaz
    cemetery_bg(ctx, t, hole=False)
    walk = t * 6
    bob = 6 * math.sin(walk * 2)
    q = SEG[15] - 0.05 < t < SEG[17]
    tq = SEG[16]
    coffin(ctx, 540, 800 + bob, 0.85)
    mehmet(ctx, 760, 900 + bob, 0.56, t, 0.0, look=(-0.6, 0) if t > SEG[15] else (-0.2, 0),
           angry=0.5 if t > tq + 1 else 0.0, legs_on=False)
    legs(ctx, 760, 900 + bob + 300 * 0.56, 0.56, "#3c3a3f", walk=walk)
    amca(ctx, 320, 900 - bob, 0.56, t, ep.M(t) if q else 0.0, look=(0.6, 0), legs_on=False,
         smile=-0.2, wide=1.2 if t > tq else 1.0)
    legs(ctx, 320, 900 - bob + 300 * 0.56, 0.56, "#4a4440", walk=walk + 1)
    if t > tq - 0.1:                                       # amca kulağını tabuta dayamış, steteskop
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(7)
        ctx.move_to(370, 860); ctx.curve_to(420, 940, 470, 760, 520, 800 + bob); ctx.stroke()
        ell(ctx, 522, 806 + bob, 20, 20); fs(ctx, "#9aa3ad", 5)
    vignette(ctx)
    if t < SEG[15]:
        pop_text(ctx, t, SEG[14] + 0.1, "CENAZE YOLDA…", 540, 330, 84, "#ffffff")
    elif t < tq:
        bubble(ctx, 470, 400, 760, 170, (320, 700))
        text(ctx, "Mehmetciğim…", 470, 375, 56, INK, None)
        text(ctx, "EMİN MİYİZ?", 470, 445, 62, PAL["red"], None)
    else:
        u = back_out(min(1, (t - tq) / 0.3))
        ctx.save(); ctx.translate(470, 420); ctx.scale(u, u)
        for r, (bx, by) in ((14, (-150, 260)), (22, (-120, 200))):
            ell(ctx, bx, by, r, r); fs(ctx, "#ffffff", 5)
        ell(ctx, 0, 0, 440, 150); fs(ctx, "#ffffff", 6)
        text(ctx, "Gömdükten sonra dirilse", 0, -20, 46, INK, None)
        text(ctx, "B*KA YARAMAZ!", 0, 50, 58, PAL["red"], None)
        ctx.restore()


def s_gecen(ctx, t, ep):          # hâlâ hıncını alamadı — senin baban kendini rezil etti — insan iki kere ölür mü?
    village_bg(ctx, t)
    tr_ = SEG[18]; tf = SEG[19]
    spk = tr_ - 0.05 < t
    amca(ctx, 330, 860, 0.62, t, ep.M(t) if spk else 0.0, look=(0.5, 0), angry=0.5 if spk else 0.2,
         red=0.6 if t > tf else 0.0, arms_up=t > tf)
    mehmet(ctx, 770, 860, 0.62, t, 0.0, look=(-0.5, 0), smile=-0.4 if spk else 0.2, blush=t > tr_ + 0.5,
           wide=1.3 if t > tf else 1.0)
    rrect(ctx, 640, 1230, 260, 56, 10); fs(ctx, "#fff4d6", 4)
    text(ctx, "MEHMET ABİ", 770, 1270, 32, INK, None)
    vignette(ctx)
    if t < tr_:
        pop_text(ctx, t, SEG[17] + 0.1, "GEÇEN SENE…", 540, 300, 84, "#ffffff")
        pop_text(ctx, t, T("hıncını", SEG[17]), "HÂLÂ HINCINI ALAMADI!", 540, 420, 60, "#ffd23f")
    elif t < tf:
        bubble(ctx, 520, 380, 860, 180, (360, 680))
        text(ctx, "Senin o baban da", 520, 355, 54, INK, None)
        text(ctx, "KENDİNİ REZİL ETTİ!", 520, 425, 58, PAL["red"], None)
    else:
        pop_text(ctx, t, tf, "İNSAN İKİ KERE", 540, 330, 92, "#ffffff")
        pop_text(ctx, t, tf + 0.35, "ÖLÜR MÜ?!", 540, 450, 110, "#ffd23f")
    if t > ep.end - 2.2:
        text(ctx, "Sizin ailede pot kıran kim?", 540, 1690, 46, "#ffd23f", INK, 7)


SCENES = [(0, s_aile), (SEG[1] - 0.05, s_ahmet), (SEG[3] - 0.05, s_kazma), (SEG[5] - 0.05, s_dogu),
          (SEG[6] - 0.05, s_haber), (SEG[8] - 0.05, s_morg), (SEG[9] - 0.05, s_mezar2), (SEG[12] - 0.05, s_oyuncak),
          (SEG[13] - 0.05, s_tekrar), (SEG[14] - 0.05, s_tabut), (SEG[17] - 0.05, s_gecen)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
