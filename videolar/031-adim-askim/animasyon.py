import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7533403981146508545"
FIX = {"Tuan'ı": "Tuana", "Bir": "Bir", "grup": "", "platonik": "platonik", "Çoğu": "Çok", "değindi": "değindin",
       "isim": "ismin", "işletmişler": "işlemişler", "Tayfa'ya": "tayfaya"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 33.3, FIX)
HOOK = ("Adı \"Aşkım\"…", "TELEFONDA SİPARİŞ VEREMİYOR!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
A = {1, 4, 7, 8, 9, 10, 11, 13, 14, 17, 18, 19, 20, 21}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "A" if i in A else "H") for i, s in enumerate(segs)]
SEG = [s["w"][0][0] for s in segs]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MA = lambda t: ep.M(t) if who(t) == "A" else 0.0


def askim(ctx, x, y, s, t, m=None, phone=False, **k):
    k.setdefault("shirt", "#e8a0b4"); k.setdefault("hair", "#6b4426"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, MA(t) if m is None else m, **k)
    if phone:
        phone_hand(ctx, x - 95 * s, y - 40 * s, s * 1.2, -1, "#2f3640", "#f0c6a4")


def kurye(ctx, x, y, s, t, m=0.0, angry=0.0, smile=0.0):
    legs(ctx, x, y + 300 * s, s, "#2b2b30")
    body(ctx, x, y + 70 * s, s, "#e8433f")
    head(ctx, x, y - 30 * s, s, "#e2a97f", m, (-0.4, 0), cap=False, moustache=True, angry=angry, smile=smile, hair="short")
    phone_hand(ctx, x + 95 * s, y - 40 * s, s * 1.2, 1, "#2f3640", "#e2a97f")
    ctx.save(); ctx.translate(x, y - 140 * s); ctx.scale(s, s)                 # kask
    ctx.move_to(-100, 0); ctx.curve_to(-100, -110, 100, -110, 100, 0); ctx.close_path(); fs(ctx, "#ffd23f", 6); ctx.restore()


def shop_bg(ctx, t):
    bg_flat(ctx, "#f3dcb4"); hatch(ctx, 0, 0, W, H, 0.05)
    rrect(ctx, 260, 180, 560, 120, 14); fs(ctx, PAL["red"], 6); text(ctx, "LAHMACUN • PİDE", 540, 262, 54, "#ffffff", None)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#8a5a2b")); ctx.fill()


def split(ctx, t, left, right):
    ctx.save(); ctx.rectangle(0, 0, 540, H); ctx.clip(); room_bg(ctx, t); ctx.translate(-270, 0); left(); ctx.restore()
    ctx.save(); ctx.rectangle(540, 0, 540, H); ctx.clip(); shop_bg(ctx, t); ctx.translate(270, 0); right(); ctx.restore()
    ctx.set_source_rgb(*rgb(INK)); ctx.rectangle(532, 0, 16, H); ctx.fill()
    vignette(ctx)


# ------------------------------------------------------------------ sahneler
def s_isim(ctx, t, ep):           # Adı ne? — Aşkım Tuana — Adını kim koymuş? — Bir platonik mi?
    studio(ctx, t, 0.6 if t > SEG[2] else 0.2)
    host(ctx, 290, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.8)
    askim(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.8)
    vignette(ctx)
    if t > SEG[1]:
        ctx.save(); ctx.translate(780, 520); rrect(ctx, -230, -60, 460, 120, 20); fs(ctx, PAL["cream"], 6)
        text(ctx, "Adı: AŞKIM", 0, 20, 54, PAL["red"], None); ctx.restore()
    if t > SEG[3]:
        heart(ctx, 290, 520, 50)
        pop_text(ctx, t, SEG[3], "PLATONİK Mİ KOYMUŞ?", 540, 380, 62, "#ffffff")


def s_siparis(ctx, t, ep):        # Hâlâ telefonda sipariş veremiyorum — niye? — bir kere sipariş veriyordum, kaçıncı kat ismin dedi — 4. kat Aşkım
    t4 = SEG[10]
    def L():
        askim(ctx, 540, 880, 0.95, t, phone=True, look=(0.4, 0), smile=0.6)
    def R():
        kurye(ctx, 540, 880, 0.95, t, m=ep.M(t) if SEG[8] <= t < t4 else 0.0, smile=0.3 if t < t4 else -0.4,
              angry=0.0 if t < t4 + 0.6 else 1.0)
    if t < SEG[7]:
        studio(ctx, t, 0.3)
        askim(ctx, 540, 880, 1.05, t, phone=True, smile=0.2)
        vignette(ctx)
        pop_text(ctx, t, SEG[4], "SİPARİŞ VEREMİYORUM!", 540, 420, 70, "#ffd23f")
    else:
        split(ctx, t, L, R)
        if t < t4:
            pop_text(ctx, t, SEG[9], "KAÇINCI KAT, İSMİN?", 810, 420, 46, "#ffffff")
        else:
            bubble(ctx, 270, 430, 460, 170, tail_to=(320, 620))
            text(ctx, "4. KAT, AŞKIM!", 270, 445, 46, PAL["red"], None)
            if t > t4 + 0.6:
                text(ctx, "?!#@", 810, 440, 90, "#e8433f", INK, 8)


def s_kufur(ctx, t, ep):          # Küfür etti, kapattı — küfür mü etti? — evet — çok işlemişler — bizim tayfaya denk gelseydin — bu kaçıncı ya dedi kapattı
    tk = SEG[17]
    if t < SEG[12]:
        shop_bg(ctx, t)
        kurye(ctx, 540, 880, 1.05, t, m=0.0, angry=1.0, smile=-0.6)
        for k in range(5):
            a = t * 4 + k * 1.25
            text(ctx, ["#", "@", "!", "*", "%"][k], 540 + math.cos(a) * 230, 600 + math.sin(a) * 120, 70, "#e8433f", INK, 6)
        vignette(ctx)
        pop_text(ctx, t, SEG[11], "KÜFÜR + KAPATTI!", 540, 400, 76, "#ffffff")
    elif t < tk:
        studio(ctx, t, 1.0 if t > SEG[16] else 0.4)
        host(ctx, 290, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.8 if t > SEG[15] else -0.2)
        askim(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.6)
        vignette(ctx)
        if t < SEG[15]:
            pop_text(ctx, t, SEG[12], "KÜFÜR MÜ ETTİ?!", 540, 400, 80, "#e8433f")
        else:
            pop_text(ctx, t, SEG[16], "BİZİM TAYFAYA DENK GELSEYDİN!", 540, 400, 54, "#ffd23f")
    else:
        shop_bg(ctx, t)
        kurye(ctx, 540, 880, 1.05, t, m=MA(t) * 0.0 + ep.M(t), angry=1.0, smile=-0.6)
        vignette(ctx)
        pop_text(ctx, t, tk, "\"BU KAÇINCI YA!\"", 540, 400, 84, "#e8433f")
        text(ctx, "📵", 540, 600, 10, "#ffffff", None)


def s_geri(ctx, t, ep):           # Sonra geri aradım — abi özür dilerim, benim ismim Aşkım — 4. kata gelecek sipariş — çok utanmıştım — Tuana!
    def L():
        askim(ctx, 540, 880, 0.95, t, phone=True, look=(0.4, 0), smile=-0.2, wide=1.2)
    def R():
        kurye(ctx, 540, 880, 0.95, t, m=0.0, angry=0.6 if t < SEG[19] + 1 else 0.0, smile=-0.3 if t < SEG[20] else 0.6)
    if t < SEG[21]:
        split(ctx, t, L, R)
        if t < SEG[19]:
            pop_text(ctx, t, SEG[18], "GERİ ARADIM…", 540, 420, 70, "#ffffff")
        else:
            bubble(ctx, 270, 430, 480, 190, tail_to=(320, 620))
            text(ctx, "ABİ, İSMİM", 270, 420, 44, INK, None); text(ctx, "AŞKIM!", 270, 475, 54, PAL["red"], None)
    else:
        bg_burst(ctx, "#f6c3b5", "#c8553d")
        askim(ctx, 540, 860, 1.15, t, m=MA(t), look=(0, 0.2), smile=0.6, wide=1.0)
        ctx.save(); ctx.translate(540, 830 - 30 * 1.15); ctx.scale(1.15, 1.15)
        ell(ctx, -55, 40, 26, 14); ctx.set_source_rgba(1, 0.3, 0.3, 0.6); ctx.fill(); ell(ctx, 55, 40, 26, 14); ctx.fill(); ctx.restore()
        vignette(ctx)
        pop_text(ctx, t, SEG[21], "İLK KEZ İSMİMDEN UTANDIM", 540, 400, 58, "#ffffff")
        if t > SEG[22]:
            pop_text(ctx, t, SEG[22], "TUANA!", 540, 560, 100, "#ffd23f")
        if t > ep.end - 1.0:
            text(ctx, "Senin isminle başına ne geldi?", 540, 1700, 38, "#ffd23f", INK, 7)


SCENES = [(0, s_isim), (SEG[4] - 0.05, s_siparis), (SEG[11] - 0.05, s_kufur), (SEG[18] - 0.05, s_geri)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
