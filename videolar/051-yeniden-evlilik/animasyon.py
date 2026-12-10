import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7534416967424412935"
FIX = {"almaya": "evlenmeye"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 45.4, FIX)
HOOK = ("Boşandılar, barıştılar…", "300 GÜN BEKLEYECEKLER!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
WF = {0, 2, 6, 8, 13, 16, 23, 26, 27, 28, 34}
MN = {3, 5, 10, 14, 17, 19, 20, 21, 22, 24, 30, 31}


def tag(i):
    return "W" if i in WF else ("M" if i in MN else "H")


IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, tag(i)) for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MW = lambda t: ep.M(t) if who(t) == "W" else 0.0
MM = lambda t: ep.M(t) if who(t) == "M" else 0.0


def es(ctx, x, y, s, t, m=None, **k):
    bride(ctx, x, y, s, t, MW(t) if m is None else m, shirt="#b03a5b", hair="#2a1d17", collar=False, **k)


def koca(ctx, x, y, s, t, m=None, **k):
    groom(ctx, x, y, s, t, MM(t) if m is None else m, shirt="#3a5a7a", **k)


def bla(ctx, x, y, t, k=0, size=60):
    ph = (t * 1.4 + k * 0.33) % 1
    text(ctx, "BLA BLA!", x + 40 * ph, y - 80 * ph, size, "#ffffff", INK, 6)


def studyo3(ctx, t, laugh=0.4, **kw):
    studio(ctx, t, laugh)
    host(ctx, 220, 880, 0.95, t, MH(t), look=(0.6, 0), smile=0.8, laugh=kw.get("hl", False))
    es(ctx, 560, 910, 0.9, t, look=(-0.4, 0), smile=0.7)
    koca(ctx, 860, 900, 0.9, t, look=(-0.5, 0), smile=0.6)
    vignette(ctx)


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):
    studyo3(ctx, t, 0.4 if t < SEG[11] else 1.0, hl=t > SEG[11])
    if t < SEG[3]:
        pop_text(ctx, t, 0.3, "BOŞANDIK…", 540, 440, 96, "#ffffff")
    elif t < SEG[4]:
        pop_text(ctx, t, SEG[3], "TEKRAR EVLENEMİYORUZ!", 540, 440, 64, "#ffd23f")
    elif t < SEG[7]:
        pop_text(ctx, t, SEG[5], "ORTAK KARAR!", 540, 440, 84, "#ffffff")
    elif t < SEG[9]:
        pop_text(ctx, t, SEG[8], "İKİMİZ DE İSTİYORUZ!", 540, 440, 66, "#ffd23f")
    elif t < SEG[11]:
        pop_text(ctx, t, SEG[10], "2 AY OLDU", 540, 440, 96, "#ffffff")
    else:
        pop_text(ctx, t, SEG[11], "OHA! 2 AY!", 540, 440, 100, "#ffd23f")


def s_sure(ctx, t, ep):            # Niye evlenemiyorsunuz? Süre varmış, 300 gün
    bg_burst(ctx, "#f5d36b", "#c98a2a")
    n = int(min(300, max(0, (t - SEG[14]) * 220)))
    ctx.save(); ctx.translate(540, 900); ctx.rotate(-0.04)
    rrect(ctx, -300, -300, 600, 600, 30); fs(ctx, "#ffffff", 8); rrect(ctx, -300, -300, 600, 140, 0); fs(ctx, "#e8433f", 0)
    text(ctx, "BEKLEME SÜRESİ", 0, -210, 46, "#ffffff", None)
    text(ctx, "%d" % n if t > SEG[14] else "?", 0, 80, 200, INK, None)
    text(ctx, "GÜN", 0, 220, 70, INK, None)
    ctx.restore()
    vignette(ctx)
    if t < SEG[13]:
        pop_text(ctx, t, SEG[12], "NİYE EVLENEMİYORSUNUZ?", 540, 330, 62, "#ffffff")
    elif t < SEG[14]:
        pop_text(ctx, t, SEG[13], "SÜRE VARMIŞ!", 540, 330, 86, "#ffffff")
    else:
        pop_text(ctx, t, SEG[14], "300 GÜN!", 540, 330, 110, "#ffffff")


def s_cene(ctx, t, ep):            # Niye ayrıldınız? Heyecan aradık — çok çenesi var — makineli tüfek gibi
    studyo3(ctx, t, 0.8)
    if t > SEG[18]:
        for k in range(6):
            ph = ((t - SEG[18]) * 2 + k / 6) % 1
            x = 520 + ph * 300
            rrect(ctx, x, 700 - k * 18, 40, 14, 6); fs(ctx, "#ffd23f", 3)
    if t < SEG[16]:
        pop_text(ctx, t, SEG[15], "NİYE AYRILDINIZ?", 540, 440, 76, "#ffffff")
    elif t < SEG[17]:
        pop_text(ctx, t, SEG[16], "HEYECAN ARADIK!", 540, 440, 80, "#ffd23f")
    elif t < SEG[18]:
        pop_text(ctx, t, SEG[17], "ÇOK ÇENESİ VAR!", 540, 440, 80, "#ffffff")
    else:
        pop_text(ctx, t, SEG[18], "MAKİNELİ TÜFEK!", 540, 440, 86, "#ffd23f")


def s_gece(ctx, t, ep):            # Kavga ediyoruz, öbür odaya geçiyorum — sustuğun kavga bitsin — öbür odaya geliyor, gece 3'e kadar
    bg_flat(ctx, "#25305a")
    ctx.rectangle(530, 0, 20, H); ctx.set_source_rgb(*rgb("#141a33")); ctx.fill()
    rrect(ctx, 720, 220, 300, 140, 16); fs(ctx, "#111111", 6)
    hh = "03:00" if t > SEG[21] + 0.6 else "23:%02d" % int(10 + (t - SEG[19]) * 8 % 50)
    text(ctx, hh, 870, 315, 80, "#e8433f", None)
    ctx.rectangle(0, 1150, W, 770); ctx.set_source_rgb(*rgb("#3d3347")); ctx.fill()
    if t < SEG[21]:
        koca(ctx, 800, 950, 0.9, t, look=(-0.4, 0), smile=-0.4)
        es(ctx, 260, 960, 0.9, t, 0.0, look=(0.6, 0), angry=0.6)
        bla(ctx, 260, 600, t)
    else:
        koca(ctx, 820, 950, 0.9, t, look=(-0.5, 0), smile=-0.6, sleepy=0.6)
        es(ctx, 620, 960, 0.9, t, 0.0, look=(0.6, 0), angry=0.6)
        bla(ctx, 600, 600, t); bla(ctx, 660, 650, t, 1)
    hatch(ctx, 0, 0, W, H, 0.05)
    vignette(ctx)
    if t < SEG[20]:
        pop_text(ctx, t, SEG[19], "ÖBÜR ODAYA KAÇIYOR", 540, 480, 70, "#ffffff")
    elif t < SEG[21]:
        pop_text(ctx, t, SEG[20], "SUSAYIM, BİTSİN…", 540, 480, 76, "#ffffff")
    elif t < SEG[23]:
        pop_text(ctx, t, SEG[21], "PEŞİNDEN GELİYOR!", 540, 480, 76, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[23], "O KADAR DA DEĞİL!", 540, 480, 76, "#ffffff")


def s_aile(ctx, t, ep):            # Kim iletişim kurdu? ikimiz — ailesinin yanına yerleşti — evdekiler daha makineli tüfek — bunun çenesi daha iyi
    room_bg(ctx, t)
    koca(ctx, 540, 940, 0.9, t, look=(0, 0), smile=-0.5, wide=1.3)
    if t > SEG[27]:
        bride(ctx, 220, 950, 0.8, t, 0.0, shirt="#5aa05a", hair="#bdbdbd", collar=False, look=(0.6, 0), smile=0.5)
        bride(ctx, 860, 960, 0.75, t, 0.0, shirt="#e0a040", hair="#6b4a2b", collar=False, look=(-0.6, 0), smile=0.5)
        bla(ctx, 220, 600, t, 0, 54); bla(ctx, 860, 620, t, 1, 54)
        if t > SEG[29]:
            groom(ctx, 1000, 980, 0.7, t, 0.0, shirt="#7a6a5a", look=(-0.6, 0)); bla(ctx, 960, 660, t, 2, 50)
    vignette(ctx)
    if t < SEG[27]:
        pop_text(ctx, t, SEG[25], "KİM ARADI?", 540, 520, 90, "#ffffff")
    elif t < SEG[29]:
        pop_text(ctx, t, SEG[27], "AİLESİNİN YANINA!", 540, 520, 76, "#ffd23f")
    elif t < SEG[31]:
        pop_text(ctx, t, SEG[29], "EVDEKİLER DAHA BETER!", 540, 520, 66, "#ffffff")
    else:
        pop_text(ctx, t, SEG[31], "BUNUN ÇENESİ DAHA İYİ!", 540, 520, 64, "#ffd23f")


def s_final(ctx, t, ep):           # Cehennemlerden cehennem beğendin — inşallah evlenemezsiniz
    studyo3(ctx, t, 1.0, hl=t > SEG[33])
    if t < SEG[33]:
        pop_text(ctx, t, SEG[32], "CEHENNEMDEN CEHENNEM SEÇTİN!", 540, 440, 52, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[33], "İNŞALLAH EVLENEMEZSİNİZ!", 540, 440, 58, "#ffffff")
    if t > ep.end - 1.0:
        text(ctx, "Sizce tekrar evlensinler mi?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[12] - 0.05, s_sure), (SEG[15] - 0.05, s_cene), (SEG[19] - 0.05, s_gece),
          (SEG[25] - 0.05, s_aile), (SEG[32] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
