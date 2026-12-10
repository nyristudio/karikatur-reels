import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7411928869466344710"
FIX = {"Keşi": "Keşke", "kodlama": "kodlamasaydın", "senin": "", "Tanşak": "Taşak", "yeşilini": "mı", "düşünüyor": "geçiyorsun", "musun": ""}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 34.8, FIX)
HOOK = ("Adını söyleyemedi…", "HARF HARF KODLADI!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
SZ = {1, 3, 5, 6, 7, 9, 13, 14, 15, 18, 24, 26, 30, 31, 33}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "S" if i in SZ else "H") for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MS = lambda t: ep.M(t) if who(t) == "S" else 0.0


def sehr(ctx, x, y, s, t, m=None, **k):
    bride(ctx, x, y, s, t, MS(t) if m is None else m, shirt="#2f6f9e", hair="#3a2418", collar=False, **k)


def plaka(ctx, x, y, s, kod, sehir, t, t0):
    u = min(1, max(0.01, (t - t0) / 0.25))
    ctx.save(); ctx.translate(x, y); ctx.scale(s * ease(u), s * ease(u))
    rrect(ctx, -150, -60, 300, 120, 12); fs(ctx, "#ffffff", 6)
    rrect(ctx, -150, -60, 50, 120, 0); fs(ctx, "#2c5d9e", 0); text(ctx, "TR", -125, 10, 22, "#ffffff", None)
    text(ctx, kod, 30, 22, 64, INK, None)
    ctx.restore()
    if u >= 1:
        text(ctx, sehir, x, y + 105 * s, 46, "#ffffff", INK, 6)


def harf(ctx, x, y, ch, t, t0, col="#ffd23f"):
    u = min(1, max(0.01, (t - t0) / 0.2))
    ctx.save(); ctx.translate(x, y); ctx.scale(ease(u), ease(u))
    rrect(ctx, -70, -80, 140, 160, 18); fs(ctx, "#fff4d6", 7); text(ctx, ch, 0, 34, 110, col, INK, 6)
    ctx.restore()


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):           # Adın ne? Şehrzad — Şehr söz? — Şehrzad — harfleri kodla
    studio(ctx, t, 0.4)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.6)
    sehr(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.8)
    vignette(ctx)
    if t < SEG[2]:
        pop_text(ctx, t, SEG[1], "ŞEHRZAD!", 540, 440, 96, "#ffd23f")
    elif t < SEG[3]:
        pop_text(ctx, t, SEG[2], "ŞEHR… SÖZ?", 540, 440, 90, "#ffffff")
    elif t < SEG[4]:
        pop_text(ctx, t, SEG[3], "ŞEHRZAD!", 540, 440, 96, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[4], "HARFLERİ KODLA!", 540, 440, 84, "#ffffff")


def s_kod(ctx, t, ep):             # Samsun Hatay — Adana Hatay — Rize Zonguldak — keşke kodlamasaydın — Adana Diyarbakır sonunda
    bg_burst(ctx, "#bfe0e6", "#4f8aa8")
    items = [(SEG[5], "55", "SAMSUN"), (SEG[5] + 0.45, "31", "HATAY"), (SEG[6], "01", "ADANA"), (SEG[6] + 0.45, "31", "HATAY"),
             (SEG[7], "53", "RİZE"), (SEG[7] + 0.6, "67", "ZONGULDAK"), (SEG[9], "01", "ADANA"), (SEG[9] + 0.8, "21", "DİYARBAKIR")]
    for i, (t0, kod, sh) in enumerate(items):
        if t > t0:
            plaka(ctx, 280 + (i % 2) * 520, 520 + (i // 2) * 250, 1.05, kod, sh, t, t0)
    vignette(ctx)
    if SEG[8] < t < SEG[9]:
        pop_text(ctx, t, SEG[8], "KEŞKE KODLAMASAYDIN!", 540, 320, 68, "#ffd23f")
    elif t < SEG[8]:
        pop_text(ctx, t, SEG[5], "ŞEHİR ŞEHİR KODLUYOR", 540, 320, 66, "#ffffff")
    else:
        pop_text(ctx, t, SEG[9], "SONUNDA DİYARBAKIR!", 540, 320, 70, "#ffffff")


def s_e(ctx, t, ep):               # Yüksek sesle söyle — Şehrzad — sizler E diyemiyorsunuz — Türkçe'de E yok — E — Er — Şe-zal — öyle mi
    studio(ctx, t, 0.6 if t < SEG[16] else 1.0)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.7, laugh=t > SEG[17])
    sehr(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.8)
    vignette(ctx)
    if t < SEG[13]:
        pop_text(ctx, t, SEG[10], "YÜKSEK SESLE SÖYLE!", 540, 440, 72, "#ffffff")
    elif t < SEG[15]:
        pop_text(ctx, t, SEG[13], "SİZ 'Ä' DİYEMİYORSUNUZ!", 540, 440, 60, "#ffd23f")
    elif t < SEG[17]:
        harf(ctx, 540, 520, "Ä", t, SEG[15])
        pop_text(ctx, t, SEG[16], "ER?", 540, 340, 80, "#ffffff")
    else:
        pop_text(ctx, t, SEG[17], "ŞE-ZAL?!", 540, 440, 100, "#ffd23f")


def s_harf(ctx, t, ep):            # Altyazıcı adını yazsın — ben söyleyeyim: S H A — soyadımı da söyleyeyim mi — taşak mı geçiyorsun
    bg_flat(ctx, "#1d2b3a")
    if t > SEG[21]:
        for i, ch in enumerate("SHA"):
            if t > SEG[21 + i]:
                harf(ctx, 300 + i * 240, 760, ch, t, SEG[21 + i])
    vignette(ctx)
    if t < SEG[20]:
        pop_text(ctx, t, SEG[19], "ALTYAZICI YAZSIN!", 540, 420, 76, "#ffffff")
    elif t < SEG[24]:
        pop_text(ctx, t, SEG[20], "HARF HARF!", 540, 420, 90, "#ffd23f")
    elif t < SEG[27]:
        pop_text(ctx, t, SEG[24], "SOYADIMI DA SÖYLEYEYİM?", 540, 420, 60, "#ffffff")
    else:
        pop_text(ctx, t, SEG[27], "DALGA MI GEÇİYORSUN?!", 540, 420, 66, "#ffd23f")


def s_final(ctx, t, ep):           # Burada mı doğdun? — İran'da doğdum — dört yıl önce — on dakikada ismini söyleyemedim
    studio(ctx, t, 1.0)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.9, laugh=t > SEG[35])
    sehr(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.9)
    vignette(ctx)
    if t < SEG[30]:
        pop_text(ctx, t, SEG[28], "BURADA MI DOĞDUN?", 540, 440, 72, "#ffffff")
    elif t < SEG[32]:
        pop_text(ctx, t, SEG[31], "İRAN'DA DOĞDUM", 540, 440, 80, "#ffd23f")
    elif t < SEG[35]:
        pop_text(ctx, t, SEG[33], "4 YIL ÖNCE GELDİM", 540, 440, 76, "#ffffff")
    else:
        pop_text(ctx, t, SEG[35], "10 DAKİKADA SÖYLEYEMEDİM!", 540, 440, 58, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Siz doğru okuyabildiniz mi?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[5] - 0.05, s_kod), (SEG[10] - 0.05, s_e), (SEG[19] - 0.05, s_harf), (SEG[28] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
