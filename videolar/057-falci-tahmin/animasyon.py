import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7414230388060491014"
FIX = {"İstene": "İstediğini,", "gelemez": "gelemem"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 35.9, FIX)
HOOK = ("Falcıya canlı sınav…", "TAHMİNİ TUTTU MU?")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
BAT = {1, 19}
ZEY = {6, 7, 8, 13, 16, 23}


def tag(i):
    return "B" if i in BAT else ("Z" if i in ZEY else "H")


IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, tag(i)) for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MB = lambda t: ep.M(t) if who(t) == "B" else 0.0
MZ = lambda t: ep.M(t) if who(t) == "Z" else 0.0


def batu(ctx, x, y, s, t, m=None, **k):
    groom(ctx, x, y, s, t, MB(t) if m is None else m, shirt="#2a2a2a", **k)
    ctx.save(); ctx.translate(x, y - 85 * s); ctx.scale(s, s)
    ell(ctx, 0, 0, 150, 26); fs(ctx, "#1a1a1a", 5)
    rrect(ctx, -80, -110, 160, 110, 20); fs(ctx, "#1a1a1a", 5)
    rrect(ctx, -80, -30, 160, 18, 0); fs(ctx, "#7a2a8a", 0)
    ctx.restore()


def zeynep(ctx, x, y, s, t, m=None, **k):
    bride(ctx, x, y, s, t, MZ(t) if m is None else m, shirt="#b5523b", hair="#6b3a1f", collar=False, **k)


def kure(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -90, 60, 180, 50, 10); fs(ctx, "#6b4a2b", 6)
    g = cairo.RadialGradient(-30, -30, 10, 0, 0, 110); g.add_color_stop_rgba(0, 0.9, 0.85, 1, 1); g.add_color_stop_rgba(1, 0.45, 0.25, 0.8, 1)
    ctx.arc(0, 0, 100, 0, 2 * math.pi); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(7); ctx.stroke()
    for k in range(5):
        a = t * 1.5 + k * 1.26
        ell(ctx, math.cos(a) * 50, math.sin(a) * 40, 8, 8); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    ctx.restore()


def fal_bg(ctx, t):
    bg_flat(ctx, "#2a1640")
    for k in range(40):
        x = (k * 173) % W; y = (k * 97) % 1100
        ell(ctx, x, y, 3, 3); ctx.set_source_rgba(1, 1, 0.8, 0.5 + 0.5 * math.sin(t * 3 + k)); ctx.fill()
    ctx.rectangle(0, 1150, W, 770); ctx.set_source_rgb(*rgb("#3b2356")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):           # Ne iş yapıyorsun? Falcıyım — Batu'ya fal baktırmak isteyen? — baktırmış biri var
    if t < SEG[3]:
        fal_bg(ctx, t)
        batu(ctx, 540, 900, 1.0, t, look=(0, 0), smile=0.7)
        kure(ctx, 540, 1180, 1.0, t)
        vignette(ctx)
        if t < SEG[2]:
            pop_text(ctx, t, SEG[1], "FALCIYIM!", 540, 560, 100, "#ffd23f")
        else:
            pop_text(ctx, t, SEG[2], "FALCI MISIN?!", 540, 560, 90, "#ffffff")
    else:
        studio(ctx, t, 0.4)
        host(ctx, 220, 880, 0.95, t, MH(t), look=(0.6, 0), smile=0.8)
        batu(ctx, 560, 910, 0.85, t, look=(0.4, 0), smile=0.6)
        zeynep(ctx, 860, 910, 0.85, t, look=(-0.5, 0), smile=0.7)
        vignette(ctx)
        if t < SEG[4]:
            pop_text(ctx, t, SEG[3], "FAL BAKTIRAN VAR MI?", 540, 440, 66, "#ffffff")
        else:
            pop_text(ctx, t, SEG[4], "VARMIŞ!", 540, 440, 100, "#ffd23f")


def s_hafiza(ctx, t, ep):          # Ne baktırdığımı hatırlamıyorum — girdiğim anda bu beye fal baktırmıştım — bunlara bakmak kolay, hafızası yok, istediğini uydurursun
    studio(ctx, t, 0.5 if t < SEG[9] else 1.0)
    host(ctx, 220, 880, 0.95, t, MH(t), look=(0.6, 0), smile=0.8, laugh=t > SEG[10])
    batu(ctx, 560, 910, 0.85, t, look=(0.4, 0), smile=0.4 if t < SEG[9] else 0.9)
    zeynep(ctx, 860, 910, 0.85, t, look=(-0.5, 0), smile=0.5)
    if t < SEG[9]:
        bubble(ctx, 780, 560, 300, 160, (840, 700), fill="#f4f0e4")
        text(ctx, "???", 780, 580, 80, "#7a2a8a", None)
    vignette(ctx)
    if t < SEG[9]:
        pop_text(ctx, t, SEG[6], "NE DEDİĞİNİ HATIRLAMIYOR!", 540, 400, 58, "#ffd23f")
    elif t < SEG[11]:
        pop_text(ctx, t, SEG[9], "HAFIZASI YOK!", 540, 400, 90, "#ffffff")
    elif t < SEG[12]:
        pop_text(ctx, t, SEG[11], "İSTEDİĞİNİ UYDUR!", 540, 400, 76, "#ffd23f")
    else:
        bubble(ctx, 560, 560, 760, 140, (560, 700)); text(ctx, "BAK, DEDİĞİM ÇIKTI!", 560, 580, 50, INK, None)


def s_tahmin(ctx, t, ep):          # Zeynep'i sahneye almak istiyorum — hayır gelmem — Batu'ya sorayım — gelecek mi? — gelecek — alkış
    fal_bg(ctx, t)
    batu(ctx, 300, 920, 0.95, t, look=(0.5, 0), smile=0.9)
    kure(ctx, 300, 1190, 0.8, t)
    zeynep(ctx, 800, 930, 0.9, t, look=(-0.5, 0), angry=0.6 if SEG[16] < t < SEG[17] else 0.0, smile=0.5)
    if SEG[19] < t:
        ctx.save(); ctx.translate(560, 680); ctx.rotate(-0.06)
        rrect(ctx, -260, -70, 520, 140, 16); fs(ctx, "#fff4d6", 7); text(ctx, "GELECEK!", 0, 26, 76, "#7a2a8a", None); ctx.restore()
    vignette(ctx)
    if t < SEG[16]:
        pop_text(ctx, t, SEG[15], "ZEYNEP SAHNEYE!", 540, 420, 82, "#ffffff")
    elif t < SEG[17]:
        pop_text(ctx, t, SEG[16], "HAYIR, GELMEM!", 540, 420, 86, "#ffd23f")
    elif t < SEG[19]:
        pop_text(ctx, t, SEG[18], "BATU, GELECEK Mİ?", 540, 420, 76, "#ffffff")
    else:
        pop_text(ctx, t, SEG[21] if t > SEG[21] else SEG[19], "BİR ALKIŞ!" if t > SEG[21] else "FALCI KONUŞTU!", 540, 420, 80, "#ffd23f")


def s_final(ctx, t, ep):           # Sen Batu Efendi'den daha mı iyi bileceksin? — hayır gelemem
    studio(ctx, t, 1.0)
    host(ctx, 220, 880, 0.95, t, MH(t), look=(0.6, 0), smile=1.0, laugh=t > SEG[23])
    batu(ctx, 560, 910, 0.85, t, look=(0.4, 0), smile=0.2 if t > SEG[23] else 0.8, wide=1.4 if t > SEG[23] else 1.0)
    zeynep(ctx, 860, 910, 0.85, t, look=(-0.5, 0), smile=0.9)
    vignette(ctx)
    if t < SEG[23]:
        pop_text(ctx, t, SEG[22], "FALCIDAN İYİ Mİ BİLECEKSİN?", 540, 440, 54, "#ffffff")
    else:
        sh = 6 * math.sin(t * 40)
        pop_text(ctx, t, SEG[23], "GELMEM! FAL TUTMADI", 540 + sh, 440, 66, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Siz fala inanır mısınız?", 540, 1700, 42, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[6] - 0.05, s_hafiza), (SEG[15] - 0.05, s_tahmin), (SEG[22] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
