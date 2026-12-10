import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7384302176383847685"
FIX = {"Erkek": "Eski", "işten": "sevgilinden", "aşıkmadın": "açmadın"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 40.85, FIX)
HOOK = ("Ayrılan çift aynı programda…", "MESAJLAR NEREDE?!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
WF = {1, 3, 5, 10, 14, 16, 17, 18, 20, 21, 22, 23}
MN = {7, 9, 11, 13, 24, 26, 28, 29}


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


def kiz(ctx, x, y, s, t, m=None, **k):
    bride(ctx, x, y, s, t, MW(t) if m is None else m, shirt="#e8ddd0", hair="#2a1d17", collar=False, **k)


def eski(ctx, x, y, s, t, m=None, **k):
    groom(ctx, x, y, s, t, MM(t) if m is None else m, shirt="#2a2a2a", **k)


def diger(ctx, x, y, s, t, **k):
    bride(ctx, x, y, s, t, 0.0, shirt="#e85d8a", hair="#d9b25a", collar=False, **k)


def studyo3(ctx, t, laugh=0.4, hl=False, kiz_ang=0.0, er_sm=0.5):
    studio(ctx, t, laugh)
    host(ctx, 540, 880, 0.95, t, MH(t), look=(0, 0), smile=0.8, laugh=hl)
    kiz(ctx, 220, 910, 0.85, t, look=(0.5, 0), smile=0.3, angry=kiz_ang)
    eski(ctx, 860, 900, 0.9, t, look=(-0.5, 0), smile=er_sm)
    vignette(ctx)


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):           # Eski sevgilinden ayrıldın — o benden ayrıldı — buraya geldiniz — nerede? şurada — niye ayrıldın — yoruyorduk — kavga — abartıyor
    studyo3(ctx, t, 0.4 if t < SEG[5] else 0.9, kiz_ang=0.5 if SEG[10] < t < SEG[11] else 0.0)
    if t < SEG[2]:
        pop_text(ctx, t, SEG[1], "O BENDEN AYRILDI!", 540, 440, 76, "#ffffff")
    elif t < SEG[5]:
        pop_text(ctx, t, SEG[2], "İKİSİ DE BURADA!", 540, 440, 80, "#ffd23f")
    elif t < SEG[8]:
        pop_text(ctx, t, SEG[6], "NİYE AYRILDINIZ?", 540, 440, 80, "#ffffff")
    elif t < SEG[10]:
        pop_text(ctx, t, SEG[8], "SÜREKLİ KAVGA!", 540, 440, 86, "#ffd23f")
    elif t < SEG[11]:
        pop_text(ctx, t, SEG[10], "ABARTIYOR!", 540, 440, 96, "#ffffff")
    else:
        pop_text(ctx, t, SEG[11], "HİÇ ABARTMIYOR!", 540, 440, 86, "#ffd23f")


def s_kiskanc(ctx, t, ep):         # En büyük 3 problem — kavga, kıskançlık — anlatsam alkış alırım
    studyo3(ctx, t, 0.6)
    if t < SEG[13]:
        pop_text(ctx, t, SEG[12], "EN BÜYÜK 3 PROBLEM?", 540, 440, 72, "#ffffff")
    elif t < SEG[14]:
        pop_text(ctx, t, SEG[13], "1. KAVGA  2. KISKANÇLIK", 540, 440, 60, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[14], "ANLATSAM ALKIŞ ALIRIM!", 540, 440, 64, "#ffffff")


def s_opucuk(ctx, t, ep):          # Bir arkadaşı yanaklarını tutup boynundan öpmüştü — çok gıcık olduğum kız — onunla mesajlaştığını gördüm
    room_bg(ctx, t)
    if t < SEG[18]:
        kiz(ctx, 180, 930, 0.8, t, 0.0, look=(0.6, 0), angry=0.9, smile=-0.6)
        eski(ctx, 560, 920, 0.9, t, look=(0.3, 0), smile=-0.2, wide=1.3)
        diger(ctx, 790, 930, 0.85, t, look=(-0.6, 0), smile=1.0)
        if t > T("öpmüştü", SEG[16], SEG[16] + 6) - 0.2:
            heart(ctx, 660, 700, 40)
            text(ctx, "CUP!", 700, 640, 60, "#e85d8a", INK, 6)
        for k in range(4):
            ph = (t * 1.5 + k / 4) % 1
            ctx.set_source_rgba(1, 0.4 + 0.3 * ph, 0.1, 0.9 * (1 - ph)); ell(ctx, 120 + k * 50, 640 - ph * 180, 30, 50); ctx.fill()
        vignette(ctx)
        if t < SEG[17]:
            pop_text(ctx, t, SEG[16], "BOYNUNDAN ÖPTÜ!", 540, 540, 84, "#ffd23f")
        else:
            pop_text(ctx, t, SEG[17], "EN GICIK OLDUĞUM KIZ!", 540, 540, 68, "#ffffff")
    else:
        def scr(c):
            c.set_source_rgb(*rgb("#f4f4f4")); c.paint()
            rrect(c, -270, -330, 540, 80, 0); fs(c, "#2c5d9e", 0); text(c, "MESAJLAR", 0, -280, 32, "#ffffff", None)
            for i in range(4):
                rrect(c, -220 + (i % 2) * 60, -200 + i * 90, 380, 64, 18); fs(c, "#dcf8c6" if i % 2 else "#ffffff", 3)
            ctx2 = c
            rrect(ctx2, -160, -230, 320, 520, 20); ctx2.set_source_rgba(0.2, 0.2, 0.2, 0.55); ctx2.fill()
            text(c, "KİLİTLİ", 0, 40, 54, "#ffffff", None)
        phone_photo(ctx, 540, 960, 1.0, t, SEG[18], scr)
        vignette(ctx)
        pop_text(ctx, t, SEG[18], "MESAJLAŞIYORLAR!", 540, 420, 80, "#ffd23f")


def s_mesaj(ctx, t, ep):           # Ne yazmış? Açmadım — açayım mı dedim — açarsan ayrılırım dedi — gerçekten bir şey yoktu — niye açmadın
    studyo3(ctx, t, 0.7, kiz_ang=0.6 if t > SEG[22] else 0.0, er_sm=0.2)
    if t < SEG[20]:
        pop_text(ctx, t, SEG[19], "NE YAZMIŞ?", 540, 440, 96, "#ffffff")
    elif t < SEG[21]:
        pop_text(ctx, t, SEG[20], "AÇMADIM!", 540, 440, 100, "#ffd23f")
    elif t < SEG[22]:
        pop_text(ctx, t, SEG[21], "AÇAYIM MI?", 540, 440, 96, "#ffffff")
    elif t < SEG[24]:
        pop_text(ctx, t, SEG[22], "AÇARSAN AYRILIRIM!", 540, 440, 72, "#ffd23f")
    elif t < SEG[25]:
        pop_text(ctx, t, SEG[24], "GERÇEKTEN BİR ŞEY YOKTU!", 540, 440, 58, "#ffffff")
    else:
        pop_text(ctx, t, SEG[25], "NİYE AÇMADIN?", 540, 440, 90, "#ffd23f")


def s_final(ctx, t, ep):           # Onunla ilgili bir konu — ben bakayım mesajları — silmişimdir abi
    studyo3(ctx, t, 1.0, hl=t > SEG[28], er_sm=0.9 if t > SEG[28] else 0.2)
    if t < SEG[27]:
        pop_text(ctx, t, SEG[26], "ÖZEL BİR KONU…", 540, 440, 86, "#ffffff")
    elif t < SEG[28]:
        pop_text(ctx, t, SEG[27], "VER BAKAYIM MESAJLARA!", 540, 440, 64, "#ffd23f")
    else:
        sh = 6 * math.sin(t * 40)
        pop_text(ctx, t, SEG[28], "SİLMİŞİMDİR ABİ!", 540 + sh, 440, 90, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Sizce mesajlarda ne vardı?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[12] - 0.05, s_kiskanc), (SEG[16] - 0.05, s_opucuk), (SEG[19] - 0.05, s_mesaj), (SEG[26] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
