import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7363679116618452230"
FIX = {"Deneye": "Deney", "Nedir": "", "dost": "düştü", "başım.": "başına.", "zeşi.": "zeki."}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 32.7, FIX)
HOOK = ("Doktor sevgilisiyle…", "TANIŞMALARI BİR KAZAYMIŞ!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
FEM = {1, 3, 5, 7, 10}
ERC = {12, 14, 15, 19}


def tag(i):
    return "F" if i in FEM else ("E" if i in ERC else "H")


IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, tag(i)) for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MF = lambda t: ep.M(t) if who(t) == "F" else 0.0
ME = lambda t: ep.M(t) if who(t) == "E" else 0.0


def doktor(ctx, x, y, s, t, m=None, onluk=False, **k):
    bride(ctx, x, y, s, t, MF(t) if m is None else m, shirt="#ffffff" if onluk else "#5a3a2e", hair="#1a1410", collar=False, **k)


def ercan(ctx, x, y, s, t, m=None, **k):
    groom(ctx, x, y, s, t, ME(t) if m is None else m, shirt="#3b5fa0", **k)
    ctx.save(); ctx.translate(x, y - 40 * s); ctx.scale(s, s)
    ctx.move_to(-92, -10); ctx.curve_to(-100, -140, 100, -140, 92, -10); ctx.close_path(); fs(ctx, "#e3b08a", 5)
    ctx.set_source_rgba(1, 1, 1, 0.35); ell(ctx, -30, -80, 22, 12); ctx.fill()
    ctx.restore()


def araba(ctx, x, y, s, col, ezik=0.0, flip=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * flip, s)
    rrect(ctx, -260, -120, 520, 130, 30); fs(ctx, col, 7)
    ctx.move_to(-150, -120); ctx.curve_to(-120, -230, 130, -230, 160, -120); ctx.close_path(); fs(ctx, col, 7)
    rrect(ctx, -110, -200, 100, 70, 8); fs(ctx, "#bfe3f2", 4); rrect(ctx, 10, -200, 110, 70, 8); fs(ctx, "#bfe3f2", 4)
    if ezik > 0:
        ctx.move_to(250, -110); ctx.line_to(200, -60); ctx.line_to(240, -30); ctx.line_to(200, 0); ctx.set_line_width(10); ctx.set_source_rgb(*rgb(INK)); ctx.stroke()
    for wx in (-160, 160):
        ell(ctx, wx, 20, 60, 60); fs(ctx, "#222222", 7); ell(ctx, wx, 20, 24, 24); fs(ctx, "#888888", 4)
    ctx.restore()


def yol_bg(ctx, t):
    bg_flat(ctx, "#bfe0e6")
    ctx.rectangle(0, 950, W, 970); ctx.set_source_rgb(*rgb("#6a6a6a")); ctx.fill()
    for k in range(6):
        rrect(ctx, k * 200 + 20, 1180, 120, 20, 6); fs(ctx, "#f4f4f4", 0)
    hatch(ctx, 0, 0, W, H, 0.05)


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):           # Kimle geldin? Sevgilimle — Türk müsün — doktorum — deney mi yapıyorsun Ercan'la
    studio(ctx, t, 0.4 if t < SEG[8] else 1.0)
    host(ctx, 220, 880, 0.95, t, MH(t), look=(0.6, 0), smile=0.8, laugh=t > SEG[8] + 0.5)
    doktor(ctx, 560, 910, 0.85, t, look=(-0.4, 0), smile=0.8)
    ercan(ctx, 860, 900, 0.95, t, look=(-0.5, 0), smile=0.9)
    vignette(ctx)
    if t < SEG[2]:
        pop_text(ctx, t, SEG[1], "SEVGİLİMLE GELDİM", 540, 440, 70, "#ffffff")
    elif t < SEG[7]:
        pop_text(ctx, t, SEG[2], "BU MU SEVGİLİN?!", 540, 440, 78, "#ffd23f")
    elif t < SEG[8]:
        pop_text(ctx, t, SEG[7], "DOKTORUM!", 540, 440, 96, "#ffffff")
    else:
        pop_text(ctx, t, SEG[8], "ERCAN'LA DENEY Mİ?!", 540, 440, 72, "#ffd23f")


def s_kadavra(ctx, t, ep):         # Fizik tedavi hastanesi — kadavra mıydı Ercan? — çok ilginç tanışma
    if t < SEG[11]:
        bg_flat(ctx, "#d8eef0")
        rrect(ctx, 200, 200, 680, 130, 16); fs(ctx, "#2c5d9e", 7); text(ctx, "FİZİK TEDAVİ", 540, 290, 66, "#ffffff", None)
        ctx.rectangle(0, 1150, W, 770); ctx.set_source_rgb(*rgb("#9fb8b5")); ctx.fill()
        doktor(ctx, 540, 920, 1.0, t, onluk=True, look=(0, 0), smile=0.8)
        vignette(ctx)
        pop_text(ctx, t, SEG[10], "ARAŞTIRMA HASTANESİ", 540, 480, 66, "#ffd23f")
    else:
        bg_flat(ctx, "#c9d6e0")
        rrect(ctx, 140, 1040, 800, 60, 10); fs(ctx, "#b8c0ca", 6)
        ctx.save(); ctx.translate(540, 980); ctx.rotate(-1.57); ctx.translate(-540, -980)
        ercan(ctx, 540, 980, 0.85, t, 0.0, look=(0, 0), smile=0.6)
        ctx.restore()
        ctx.move_to(570, 960); ctx.curve_to(660, 880, 800, 880, 940, 960); ctx.line_to(940, 1040); ctx.line_to(570, 1040); ctx.close_path(); fs(ctx, "#ffffff", 6)
        rrect(ctx, 720, 980, 120, 50, 6); fs(ctx, "#fff4d6", 4); text(ctx, "NO:1", 780, 1016, 26, INK, None)
        vignette(ctx)
        if t < SEG[12]:
            pop_text(ctx, t, SEG[11], "KADAVRA MIYDI ERCAN?!", 540, 480, 66, "#ffd23f")
        else:
            pop_text(ctx, t, SEG[12], "ÇOK İLGİNÇ TANIŞTIK…", 540, 480, 66, "#ffffff")


def s_kaza(ctx, t, ep):            # Nasıl tanıştınız? — yolun ortasına arabasını bırakmış, kardeşim çarpmış — kabak benim başıma patladı
    yol_bg(ctx, t)
    tc = T("çarpmış", SEG[14], SEG[14] + 3)
    k = min(1, max(0, (t - SEG[14]) / max(0.3, tc - SEG[14])))
    araba(ctx, 760, 1080, 0.85, "#e8433f", ezik=1.0 if t > tc else 0.0)
    araba(ctx, -200 + 520 * ease(k), 1080, 0.85, "#4b7fc7", flip=1)
    if t > tc:
        sh = max(0, 1 - (t - tc) * 2)
        for a in range(5):
            aa = a * 1.25 + t * 3
            text(ctx, "*", 540 + math.cos(aa) * 100, 900 + math.sin(aa) * 50, 60, "#ffd23f", INK, 5)
        ctx.set_source_rgba(1, 1, 1, 0.4 * sh); ctx.paint()
    if t > SEG[15]:
        ercan(ctx, 860, 760, 0.6, t, look=(-0.5, 0), smile=-0.4, wide=1.4)
        ell(ctx, 860, 610, 50, 36); fs(ctx, "#8fb06a", 5)
    vignette(ctx)
    if t < SEG[14]:
        pop_text(ctx, t, SEG[13], "NASIL TANIŞTINIZ?", 540, 400, 78, "#ffffff")
    elif t < tc:
        pop_text(ctx, t, SEG[14], "YOLUN ORTASINDA ARABA…", 540, 400, 62, "#ffffff")
    elif t < SEG[15]:
        pop_text(ctx, t, tc, "KARDEŞİ ÇARPMIŞ!", 540, 400, 80, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[15], "KABAK BAŞIMA PATLADI!", 540, 400, 66, "#ffd23f")


def s_final(ctx, t, ep):           # Kabak böyle düştü başına — Ercan çok yetenekli — ağzı laf yapıyor — masumdum — senin kuşağında masum yok
    studio(ctx, t, 1.0)
    host(ctx, 220, 880, 0.95, t, MH(t), look=(0.6, 0), smile=0.9, laugh=t > SEG[20] + 0.5)
    doktor(ctx, 560, 910, 0.85, t, look=(-0.4, 0), smile=0.9)
    ercan(ctx, 860, 900, 0.95, t, look=(-0.5, 0), smile=0.8)
    if t < SEG[17]:
        ell(ctx, 860, 640, 60, 42); fs(ctx, "#8fb06a", 5)
    vignette(ctx)
    if t < SEG[17]:
        pop_text(ctx, t, SEG[16], "BÖYLE KABAK MI OLUR!", 540, 440, 70, "#ffffff")
    elif t < SEG[18]:
        pop_text(ctx, t, SEG[17], "ERCAN ÇOK YETENEKLİ!", 540, 440, 70, "#ffd23f")
    elif t < SEG[19]:
        pop_text(ctx, t, SEG[18], "AĞZI LAF YAPIYOR!", 540, 440, 72, "#ffffff")
    elif t < SEG[20]:
        pop_text(ctx, t, SEG[19], "ÇOK MASUMDUM!", 540, 440, 80, "#ffffff")
    else:
        pop_text(ctx, t, SEG[20], "SENİN KUŞAĞINDA MASUM YOK!", 540, 440, 54, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Siz nasıl tanıştınız?", 540, 1700, 44, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[9] - 0.05, s_kadavra), (SEG[13] - 0.05, s_kaza), (SEG[16] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
