import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7366702624713739525"
FIX = {"gezeye": "geziye", "birizimle": "benimle", "Beyaz": "Beyazıt"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 34.75, FIX)
HOOK = ("Ünlü için otobüsü durdurdu…", "AMA FOTOĞRAF YOK!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
HOST = {0, 2, 14}
ARK = {15}


def tag(i):
    return "H" if i in HOST else ("A" if i in ARK else "K")


IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, tag(i)) for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MK = lambda t: ep.M(t) if who(t) == "K" else 0.0
MA = lambda t: ep.M(t) if who(t) == "A" else 0.0


def kiz(ctx, x, y, s, t, m=None, **k):
    bride(ctx, x, y, s, t, MK(t) if m is None else m, shirt="#c94f7c", hair="#3a2418", collar=False, **k)


def ark(ctx, x, y, s, t, m=None, **k):
    groom(ctx, x, y, s, t, MA(t) if m is None else m, shirt="#3b6b4a", **k)


def unlu(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ell(ctx, 0, -230, 90, 100); fs(ctx, "#2a2a2a", 6)
    rrect(ctx, -110, -130, 220, 260, 60); fs(ctx, "#2a2a2a", 6)
    rrect(ctx, -70, -300, 140, 40, 12); fs(ctx, "#111111", 4)
    text(ctx, "?", 0, -200, 90, "#ffd23f", None)
    ctx.restore()
    for k in range(6):
        a = t * 2 + k
        ell(ctx, x + math.cos(a) * 160 * s, y - 230 * s + math.sin(a) * 60 * s, 10, 10); fs(ctx, "#ffd23f", 0)


def sahil_bg(ctx, t):
    bg_flat(ctx, "#bfe0e6")
    ctx.rectangle(0, 700, W, 300); ctx.set_source_rgb(*rgb("#4f9fc0")); ctx.fill()
    for k in range(4):
        ctx.rectangle((k * 300 + t * 40) % 1200 - 100, 760 + k * 50, 160, 6); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    ctx.rectangle(0, 1000, W, 920); ctx.set_source_rgb(*rgb("#e9d6b0")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def otobus(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -420, -340, 840, 380, 40); fs(ctx, "#f2f2f2", 8)
    rrect(ctx, -420, -80, 840, 40, 0); fs(ctx, "#e8433f", 0)
    for k in range(5):
        rrect(ctx, -380 + k * 150, -290, 120, 140, 12); fs(ctx, "#bfe3f2", 5)
    text(ctx, "LİSE GEZİSİ", 0, -100, 46, INK, None)
    for wx in (-260, 260):
        ell(ctx, wx, 40, 70, 70); fs(ctx, "#222222", 7); ell(ctx, wx, 40, 28, 28); fs(ctx, "#888888", 4)
    ctx.restore()


def ogrenci(ctx, x, y, s, t, col, kiz_mi=False):
    if kiz_mi:
        bride(ctx, x, y, s, t, 0.0, shirt=col, hair="#6b3a1f", collar=False, smile=0.9, look=(0.5, 0))
    else:
        groom(ctx, x, y, s, t, 0.0, shirt=col, smile=0.9, look=(0.5, 0))


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):           # Çektiremediğim, içimde kalan bir fotoğraf — senelerdir içimde
    studio(ctx, t, 0.4)
    host(ctx, 220, 880, 0.95, t, MH(t), look=(0.6, 0), smile=0.6)
    kiz(ctx, 560, 910, 0.9, t, look=(-0.4, 0), smile=0.4)
    ark(ctx, 860, 900, 0.9, t, look=(-0.5, 0), smile=0.4)
    vignette(ctx)
    if t < SEG[3]:
        pop_text(ctx, t, SEG[1], "İÇİMDE KALAN FOTOĞRAF", 540, 440, 64, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[3], "SENELERDİR İÇİMDE!", 540, 440, 72, "#ffffff")


def s_otobus(ctx, t, ep):          # Lisede İstanbul gezisi — Ankara'da okudum — sahilde ünlüyü gördüm — otobüsü durdurdum
    sahil_bg(ctx, t)
    stop = SEG[8] + 0.6
    x = 380 if t > stop else 380 + 500 * math.sin(min(1, (stop - t) / 3) * 1.2)
    otobus(ctx, x, 1150, 0.75, t)
    if t > SEG[7]:
        unlu(ctx, 920, 1000, 0.7, t)
    vignette(ctx)
    if t < SEG[7]:
        pop_text(ctx, t, SEG[5], "LİSE GEZİSİ, İSTANBUL", 540, 360, 68, "#ffffff")
    elif t < SEG[8]:
        pop_text(ctx, t, SEG[7], "SAHİLDE BİR ÜNLÜ!", 540, 360, 76, "#ffd23f")
    elif t < SEG[9]:
        pop_text(ctx, t, SEG[8], "DURDURUN OTOBÜSÜ!", 540, 360, 74, "#ffffff")
    else:
        pop_text(ctx, t, SEG[9], "LÜTFEN DURUN!", 540, 360, 84, "#ffd23f")


def s_kalabalik(ctx, t, ep):       # Koşa koşa yanına gittim — bütün otobüs indi — doluştular — biz ayrı çektirelim dedim
    sahil_bg(ctx, t)
    unlu(ctx, 760, 900, 0.75, t)
    kiz(ctx, 360 if t < SEG[11] else 180, 960, 0.8, t, 0.0, look=(0.6, 0), smile=0.9 if t < SEG[11] else -0.3)
    if t > SEG[11]:
        n = min(9, int((t - SEG[11]) * 4))
        cols = ["#4b7fc7", "#5aa05a", "#e0a040", "#8c5a7a", "#c74b4b", "#5c6b3a", "#2c5d9e", "#d97a3b", "#7a3b8c"]
        for i in range(n):
            ogrenci(ctx, 480 + (i % 5) * 120, 1000 + (i // 5) * 70, 0.6, t, cols[i], kiz_mi=i % 2 == 0)
    vignette(ctx)
    if t < SEG[11]:
        pop_text(ctx, t, SEG[10], "KOŞA KOŞA!", 540, 360, 90, "#ffffff")
    elif t < SEG[13]:
        pop_text(ctx, t, SEG[11], "BÜTÜN OTOBÜS İNDİ!", 540, 360, 74, "#ffd23f")
    else:
        bubble(ctx, 300, 620, 500, 130, (200, 760)); text(ctx, "BİZ AYRI ÇEKİLELİM!", 300, 640, 42, INK, None)


def s_final(ctx, t, ep):           # Millet çektirdi, siz çektiremeden gitti — 3,5 yıldır ben bunu dinliyorum
    if t < SEG[15]:
        sahil_bg(ctx, t)
        cols = ["#4b7fc7", "#5aa05a", "#e0a040", "#8c5a7a", "#c74b4b"]
        for i in range(5):
            ogrenci(ctx, 280 + i * 130, 980, 0.6, t, cols[i], kiz_mi=i % 2 == 0)
        kiz(ctx, 900, 960, 0.8, t, 0.0, look=(-0.6, 0), smile=-0.6, wide=1.3)
        for k in range(5):
            if int(t * 3 + k) % 4 == 0:
                ctx.set_source_rgba(1, 1, 1, 0.8); ell(ctx, 300 + k * 120, 700, 60, 60); ctx.fill()
        vignette(ctx)
        pop_text(ctx, t, SEG[14], "MİLLET ÇEKTİRDİ, SİZ KALDINIZ!", 540, 360, 54, "#ffd23f")
    else:
        studio(ctx, t, 1.0)
        host(ctx, 220, 880, 0.95, t, 0.0, look=(0.6, 0), smile=1.0, laugh=True)
        kiz(ctx, 560, 910, 0.9, t, look=(0.4, 0), smile=0.3)
        ark(ctx, 860, 900, 0.9, t, look=(-0.5, 0), smile=0.2, sleepy=0.6)
        vignette(ctx)
        pop_text(ctx, t, SEG[15], "3,5 YILDIR BUNU DİNLİYORUM!", 540, 440, 56, "#ffffff")
        if t > ep.end - 1.0:
            text(ctx, "Sizin içinizde kalan fotoğraf?", 540, 1700, 38, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[5] - 0.05, s_otobus), (SEG[10] - 0.05, s_kalabalik), (SEG[14] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
