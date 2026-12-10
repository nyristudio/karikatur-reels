import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7534447590952226068"
FIX = {"Ağra": "Ahıra", "doğrulturum": "doğurmaya", "ayağı": "", "önü": "en", "Köydeler": "Köydeler,"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 25.9, FIX)
HOOK = ("Elektrik kesildi…", "İNEK YERİNE EŞEK GİTTİ!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
HOST = {0, 15, 17}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "A") for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MA = lambda t: ep.M(t) if who(t) == "A" else 0.0


def azat(ctx, x, y, s, t, m=None, **k):
    groom(ctx, x, y, s, t, MA(t) if m is None else m, shirt="#8a3b3b", **k)


def koylu(ctx, x, y, s, t, col, **k):
    groom(ctx, x, y, s, t, 0.0, shirt=col, **k)


def inek(ctx, x, y, s, t, sad=False, ikiz=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for lx in (-110, -50, 60, 120):
        rrect(ctx, lx - 20, 20, 40, 120, 12); fs(ctx, "#f4f1ea", 6)
    ell(ctx, 0, 0, 180, 100); fs(ctx, "#f4f1ea", 7)
    for (sx, sy, r) in ((-60, -20, 40), (50, 30, 34), (110, -40, 26)):
        ell(ctx, sx, sy, r, r * 0.8); fs(ctx, "#2a2a2a", 0)
    ell(ctx, 200, -50, 80, 70); fs(ctx, "#f4f1ea", 7)
    ell(ctx, 240, -20, 46, 32); fs(ctx, "#f2b8c6", 5)
    for ex in (170, 220):
        ell(ctx, ex, -80, 9, 9 if not sad else 4); fs(ctx, INK, 0)
    for hx in (165, 235):
        ctx.move_to(hx, -110); ctx.line_to(hx + (-20 if hx < 200 else 20), -160); ctx.set_line_width(14); ctx.set_source_rgb(*rgb("#d9c79a")); ctx.stroke()
    ctx.restore()
    if ikiz:
        for k in range(2):
            ctx.save(); ctx.translate(x - 120 + k * 120, y + 120 * s); ctx.scale(s * 0.35, s * 0.35)
            ell(ctx, 0, 0, 160, 90); fs(ctx, "#f4f1ea", 6); ell(ctx, -40, -10, 34, 28); fs(ctx, "#2a2a2a", 0)
            ell(ctx, 170, -40, 70, 60); fs(ctx, "#f4f1ea", 6); ell(ctx, 180, -60, 8, 8); fs(ctx, INK, 0)
            ctx.restore()


def esek(ctx, x, y, s, t, melek=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if melek:
        for sg in (-1, 1):
            ctx.save(); ctx.scale(sg, 1); ell(ctx, 80, -110, 110, 50); fs(ctx, "#ffffff", 5); ctx.restore()
        ell(ctx, 200, -190, 70, 16); ctx.set_line_width(10); ctx.set_source_rgb(*rgb("#ffd23f")); ctx.stroke()
    for lx in (-100, -45, 55, 110):
        rrect(ctx, lx - 16, 20, 32, 110, 10); fs(ctx, "#8a8a8a", 6)
    ell(ctx, 0, 0, 160, 80); fs(ctx, "#9a9a9a", 7)
    ell(ctx, 190, -60, 70, 56); fs(ctx, "#9a9a9a", 7)
    ell(ctx, 230, -40, 36, 26); fs(ctx, "#cfcfcf", 4)
    for ex in (165, 205):
        ctx.save(); ctx.translate(ex, -120); ctx.rotate(-0.2 if ex < 190 else 0.2); ell(ctx, 0, -40, 20, 60); fs(ctx, "#9a9a9a", 6); ctx.restore()
    ell(ctx, 180, -70, 8, 8); fs(ctx, INK, 0)
    ctx.restore()


def koy_bg(ctx, t):
    bg_flat(ctx, "#bfe0e6")
    for k in range(3):
        ctx.move_to(-100 + k * 450, 900); ctx.line_to(150 + k * 450, 480); ctx.line_to(400 + k * 450, 900); ctx.close_path()
        ctx.set_source_rgb(*rgb("#8fb06a")); ctx.fill()
    ctx.rectangle(0, 1100, W, 820); ctx.set_source_rgb(*rgb("#a88c5a")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def ahir_bg(ctx, t):
    bg_flat(ctx, "#7a4a2a")
    for k in range(8):
        ctx.rectangle(k * 140, 0, 6, 1100); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    ctx.rectangle(0, 1100, W, 820); ctx.set_source_rgb(*rgb("#c9a75a")); ctx.fill()
    for k in range(20):
        ctx.move_to(k * 57, 1100); ctx.line_to(k * 57 + 20, 1060); ctx.set_line_width(4); ctx.set_source_rgb(*rgb("#e0c070")); ctx.stroke()
    ell(ctx, 540, 120, 30, 30); fs(ctx, "#fff3b0", 4)
    hatch(ctx, 0, 0, W, H, 0.05)


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):           # Anlat bakalım — bir akraba hikayesi
    studio(ctx, t, 0.4)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.7)
    azat(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.6)
    vignette(ctx)
    pop_text(ctx, t, SEG[1], "BİR AKRABA HİKAYESİ", 540, 440, 70, "#ffd23f")


def s_inek(ctx, t, ep):            # Köydeler, bir inek var, hasta — ahıra gidiyorlar — bu doğurmuyor, keselim — içeri gidiyorlar
    if t < SEG[6]:
        koy_bg(ctx, t)
        inek(ctx, 460, 1080, 1.4, t, sad=True)
        vignette(ctx)
        if t < SEG[3]:
            pop_text(ctx, t, SEG[2], "KÖYDE BİR İNEK…", 540, 360, 80, "#ffffff")
        else:
            pop_text(ctx, t, SEG[3], "İNEK HASTA!", 540, 360, 90, "#ffd23f")
    else:
        ahir_bg(ctx, t)
        inek(ctx, 330, 1060, 0.8, t, sad=True)
        esek(ctx, 820, 1060, 0.75, t)
        koylu(ctx, 560, 940, 0.75, t, "#5c6b3a", look=(-0.5, 0), smile=-0.2)
        koylu(ctx, 960, 940, 0.7, t, "#7a5c3a", look=(-0.5, 0), smile=-0.2)
        vignette(ctx)
        if t < SEG[7]:
            pop_text(ctx, t, SEG[6], "AHIRA GİTTİLER", 540, 360, 80, "#ffffff")
        elif t < SEG[9]:
            pop_text(ctx, t, SEG[7], "BU DOĞURMUYOR ZATEN…", 540, 360, 64, "#ffd23f")
        else:
            pop_text(ctx, t, SEG[9], "BİR ŞEY ALMAYA GİTTİLER", 540, 360, 60, "#ffffff")


def s_karanlik(ctx, t, ep):        # Elektrik kesiliyor — yerde yatıyor — hallediyorlar — elektrik geliyor — eşeği...
    if t < SEG[13]:
        bg_flat(ctx, "#050505")
        for (x, y) in ((300, 900), (560, 880), (820, 920)):
            if int(t * 2 + x) % 5:
                ell(ctx, x - 18, y, 10, 10); fs(ctx, "#ffffff", 0); ell(ctx, x + 18, y, 10, 10); fs(ctx, "#ffffff", 0)
        vignette(ctx)
        if t < SEG[11]:
            pop_text(ctx, t, SEG[10], "ELEKTRİK KESİLDİ!", 540, 400, 80, "#ffd23f")
        else:
            pop_text(ctx, t, SEG[11], "YERDE YATIYOR, BUDUR!", 540, 400, 64, "#ffffff")
    else:
        ahir_bg(ctx, t)
        ctx.set_source_rgba(1, 1, 0.8, max(0, 0.6 - (t - SEG[13]) * 0.8)); ctx.paint()
        inek(ctx, 330, 1060, 0.8, t)
        koylu(ctx, 620, 940, 0.75, t, "#5c6b3a", look=(0.5, 0), smile=-0.6, wide=1.6)
        koylu(ctx, 880, 940, 0.7, t, "#7a5c3a", look=(0.3, 0), smile=-0.6, wide=1.6)
        if t > SEG[14]:
            esek(ctx, 640, 640 - (t - SEG[14]) * 60, 0.8, t, melek=True)
        vignette(ctx)
        if t < SEG[14]:
            pop_text(ctx, t, SEG[13], "IŞIKLAR GELDİ…", 540, 360, 80, "#ffffff")
        else:
            pop_text(ctx, t, SEG[14], "EŞEK GİTMİŞ!", 540, 360, 100, "#ffd23f")


def s_final(ctx, t, ep):           # İnek peki? — travma geçirdi — ondan sonra ikiz doğurmaya başladı — hayatımın en saçma hikayesi
    if t < SEG[18]:
        studio(ctx, t, 1.0)
        host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=1.0, laugh=t < SEG[17])
        azat(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.8)
        vignette(ctx)
        pop_text(ctx, t, SEG[17], "İNEK PEKİ?!", 540, 440, 96, "#ffd23f")
    else:
        koy_bg(ctx, t)
        inek(ctx, 440, 1040, 1.4, t, sad=t < SEG[19], ikiz=t > SEG[19])
        vignette(ctx)
        if t < SEG[19]:
            pop_text(ctx, t, SEG[18], "TRAVMA GEÇİRDİ!", 540, 360, 84, "#ffffff")
        elif t < SEG[20]:
            pop_text(ctx, t, SEG[19], "İKİZ DOĞURMAYA BAŞLADI!", 540, 360, 62, "#ffd23f")
        else:
            pop_text(ctx, t, SEG[20], "EN SAÇMA HİKAYE!", 540, 360, 80, "#ffffff")
        if t > ep.end - 1.0:
            text(ctx, "Sizin köyde böyle olay var mı?", 540, 1700, 38, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[2] - 0.05, s_inek), (SEG[10] - 0.05, s_karanlik), (SEG[17] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
