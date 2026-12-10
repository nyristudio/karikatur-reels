import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7371857128249691398"
FIX = {"açar.": "açıyor."}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 25.85, FIX)
HOOK = ("Kahvaltıya çağırdı…", "KAPIDA BÜTÜN AİLE!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
HOST = {0, 7, 9, 10}
KIZ = {11}


def tag(i):
    return "H" if i in HOST else ("K" if i in KIZ else "B")


IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, tag(i)) for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MB = lambda t: ep.M(t) if who(t) == "B" else 0.0
MK = lambda t: ep.M(t) if who(t) == "K" else 0.0


def berk(ctx, x, y, s, t, m=None, **k):
    groom(ctx, x, y, s, t, MB(t) if m is None else m, shirt="#2b3f6b", **k)


def sevgili(ctx, x, y, s, t, m=None, **k):
    bride(ctx, x, y, s, t, MK(t) if m is None else m, shirt="#222222", hair="#2a1d17", collar=False, **k)


def anne(ctx, x, y, s, t, **k):
    bride(ctx, x, y, s, t, 0.0, shirt="#b5523b", hair="#6b4a2b", collar=False, **k)


def teyze(ctx, x, y, s, t, **k):
    bride(ctx, x, y, s, t, 0.0, shirt="#5aa05a", hair="#bdbdbd", collar=False, **k)


def baba(ctx, x, y, s, t, **k):
    groom(ctx, x, y, s, t, 0.0, shirt="#7a6a5a", **k)


def ev_bg(ctx, t):
    room_bg(ctx, t)
    rrect(ctx, 120, 1060, 840, 70, 10); fs(ctx, "#8a5a3c", 7)
    for k in range(6):
        ell(ctx, 200 + k * 140, 1050, 44, 18); fs(ctx, ("#ffd23f", "#e8433f", "#ffffff", "#5aa05a", "#f2c29b", "#e0a040")[k], 4)


def kapi(ctx, x, y, s, acik):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -170, -560, 340, 600, 10); fs(ctx, "#3a2a20", 8)
    if acik < 1:
        ctx.save(); ctx.scale(1 - 0.85 * acik, 1)
        rrect(ctx, -160, -550, 320, 580, 8); fs(ctx, "#a0703f", 6); ell(ctx, 110, -250, 16, 16); fs(ctx, "#ffd23f", 4)
        ctx.restore()
    ctx.restore()


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):           # Sevgilinin götürdüğü en tuhaf yer — saçma olay var
    studio(ctx, t, 0.4)
    host(ctx, 220, 880, 0.95, t, MH(t), look=(0.6, 0), smile=0.7)
    berk(ctx, 560, 900, 0.9, t, look=(-0.4, 0), smile=0.6)
    sevgili(ctx, 860, 910, 0.85, t, look=(-0.5, 0), smile=0.7)
    vignette(ctx)
    if t < SEG[1]:
        pop_text(ctx, t, 0.3, "EN TUHAF YER?", 540, 440, 86, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[1], "SAÇMA BİR OLAY VAR!", 540, 440, 70, "#ffffff")


def s_davet(ctx, t, ep):           # 1 haftalık sevgiliyiz — bize gel kahvaltı hazırlayacağım — yeni sevgili, gidiyorsun
    room_bg(ctx, t)
    berk(ctx, 330, 920, 1.0, t, look=(0.6, 0), smile=0.9, hearts=1.0 if t > SEG[3] else 0.0)
    def scr(c):
        c.set_source_rgb(*rgb("#f4f4f4")); c.paint()
        rrect(c, -230, -200, 440, 180, 24); fs(c, "#ffffff", 4)
        text(c, "BİZE GEL!", -10, -130, 36, INK, None)
        text(c, "KAHVALTI", -10, -80, 36, PAL["red"], None)
        text(c, "HAZIRLAYACAĞIM", -10, -40, 30, INK, None)
    if t > SEG[3]:
        phone_photo(ctx, 790, 820, 0.7, t, SEG[3], scr)
    vignette(ctx)
    if t < SEG[3]:
        pop_text(ctx, t, SEG[2], "1 HAFTALIK SEVGİLİ", 540, 560, 76, "#ffd23f")
    elif t < SEG[4]:
        pop_text(ctx, t, SEG[3], "KAHVALTI DAVETİ!", 540, 560, 80, "#ffffff")
    else:
        pop_text(ctx, t, SEG[4], "TABİ Kİ GİDİYORSUN!", 540, 560, 72, "#ffd23f")


def s_kapi(ctx, t, ep):            # Kapıyı çaldım: annesi, teyzesi, yeğenler — herkes içeride
    ev_bg(ctx, t)
    a = min(1, max(0, (t - SEG[5] - 0.6) / 0.5))
    if a > 0.3:
        anne(ctx, 300, 920, 0.85, t, look=(0.5, 0), smile=0.9)
        teyze(ctx, 520, 930, 0.8, t, look=(0.5, 0), smile=0.9)
        baba(ctx, 760, 920, 0.85, t, look=(0.4, 0), smile=0.4)
    else:
        kapi(ctx, 540, 1150, 1.6, a)
    vignette(ctx)
    if t < SEG[5] + 0.6:
        pop_text(ctx, t, SEG[5], "TAK TAK…", 540, 560, 90, "#ffffff")
    elif t < SEG[6]:
        pop_text(ctx, t, SEG[5] + 0.6, "ANNESİ! TEYZESİ!", 540, 560, 80, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[6], "HERKES İÇERİDE!", 540, 560, 86, "#ffffff")


def s_nikah(ctx, t, ep):           # Nikah memuru eksik — babası kapıyı açıyor, na na na
    ev_bg(ctx, t)
    anne(ctx, 200, 920, 0.8, t, look=(0.5, 0), smile=0.9)
    teyze(ctx, 380, 930, 0.75, t, look=(0.5, 0), smile=0.9)
    berk(ctx, 600, 920, 0.85, t, look=(0.3, 0), smile=-0.4, wide=1.4)
    baba(ctx, 860, 920, 0.9, t, look=(-0.6, 0), smile=0.2 if t > SEG[9] else 0.6, angry=0.5 if t > SEG[9] else 0.0)
    vignette(ctx)
    if t < SEG[9]:
        ctx.save(); ctx.translate(540, 560); ctx.rotate(-0.05); rrect(ctx, -400, -70, 800, 140, 16); fs(ctx, "#fff4d6", 7)
        text(ctx, "NİKAH MEMURU EKSİK!", 0, 22, 54, PAL["red"], None); ctx.restore()
    elif t < SEG[10]:
        pop_text(ctx, t, SEG[9], "KAPIYI BABA AÇIYOR!", 540, 560, 72, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[10], "NA NA NA NA!", 540, 560, 90, "#ffffff")


def s_final(ctx, t, ep):           # Kız: Berk beni bırakıp kapıdan kaçmaya çalıştı
    studio(ctx, t, 1.0)
    host(ctx, 220, 880, 0.95, t, 0.0, look=(0.6, 0), smile=1.0, laugh=True)
    berk(ctx, 560, 900, 0.9, t, look=(0.4, 0), smile=0.3)
    sevgili(ctx, 860, 910, 0.85, t, look=(-0.5, 0), smile=0.6)
    vignette(ctx)
    pop_text(ctx, t, T("gitmeye", SEG[11], SEG[11] + 2.5), "KAPIDAN KAÇMAYA ÇALIŞTI!", 540, 440, 58, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Siz olsanız kaçar mıydınız?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[2] - 0.05, s_davet), (SEG[5] - 0.05, s_kapi), (SEG[7] - 0.05, s_nikah), (SEG[11] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
