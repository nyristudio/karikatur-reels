import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7560251421757639954"
FIX = {"İğlanda": "İlanda", "tesvalet": "tesadüf", "asancan": "Hasan Can", "Oza'yla": "Ozan'la", "kerdesin": "kârdasın", "dolu": "", "sayemde": "sayemde"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 48.7, FIX)
HOOK = ("Köy okuluna bağış yaptı…", "ARABASI BU SAYEDE SATILDI!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
HOST = {1, 20, 22, 25, 26}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "N") for i, s in enumerate(segs)]
SEG = [s["w"][0][0] for s in segs]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MN = lambda t: ep.M(t) if who(t) == "N" else 0.0


def adam(ctx, x, y, s, t, m=None, phone=False, **k):
    k.setdefault("shirt", "#2f4f6f")
    groom(ctx, x, y, s, t, MN(t) if m is None else m, **k)
    if phone:
        phone_hand(ctx, x - 95 * s, y - 40 * s, s * 1.2, -1, "#2f3640", "#e6b08a")


def alici(ctx, x, y, s, t, phone=False, **k):
    legs(ctx, x, y + 300 * s, s, "#3c3a3f")
    body(ctx, x, y + 70 * s, s, "#6b4a2b")
    head(ctx, x, y - 30 * s, s, "#c98f6a", 0.0, k.get("look", (0, 0)), moustache=True, cap=False, hair="short", smile=k.get("smile", 0.5), wide=k.get("wide", 1.0))
    if phone:
        phone_hand(ctx, x + 95 * s, y - 40 * s, s * 1.2, 1, "#2f3640", "#c98f6a")


def village_bg(ctx, t):
    bg_flat(ctx, "#e9d6b0")
    for k in range(3):
        ctx.move_to(-100 + k * 450, 900); ctx.line_to(150 + k * 450, 450); ctx.line_to(400 + k * 450, 900); ctx.close_path()
        ctx.set_source_rgb(*rgb("#a7a265")); ctx.fill()
    rrect(ctx, 320, 640, 440, 300, 10); fs(ctx, "#f6ecd6", 7)                     # köy okulu
    ctx.move_to(290, 640); ctx.line_to(540, 520); ctx.line_to(790, 640); ctx.close_path(); fs(ctx, PAL["red"], 6)
    rrect(ctx, 380, 680, 320, 60, 8); fs(ctx, PAL["navy"], 4); text(ctx, "KÖY OKULU", 540, 722, 34, "#ffffff", None)
    ctx.rectangle(0, 940, W, 980); ctx.set_source_rgb(*rgb("#b39b6a")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def sea_bg(ctx, t):
    bg_flat(ctx, "#bfe0e6")
    ctx.rectangle(0, 700, W, 300); ctx.set_source_rgb(*rgb("#4f9fc0")); ctx.fill()
    for k in range(4):
        ctx.rectangle(k * 280, 740 + k * 50, 160, 6); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    ctx.rectangle(0, 1000, W, 920); ctx.set_source_rgb(*rgb("#e9d6b0")); ctx.fill()
    for x in (120, 960):
        ctx.rectangle(x - 10, 500, 20, 500); ctx.set_source_rgb(*rgb("#8a5a2b")); ctx.fill()
        for a in range(5):
            ctx.save(); ctx.translate(x, 500); ctx.rotate(-1.4 + a * 0.7); ell(ctx, 90, 0, 100, 26); ctx.set_source_rgb(*rgb("#4c9a3a")); ctx.fill(); ctx.restore()
    hatch(ctx, 0, 0, W, H, 0.05)


def split(ctx, t, nk=None, ak=None):
    ctx.save(); ctx.rectangle(0, 0, 540, H); ctx.clip(); sea_bg(ctx, t); ctx.translate(-270, 0)
    adam(ctx, 540, 900, 0.95, t, phone=True, look=(0.4, 0), **(nk or {})); ctx.restore()
    rrect(ctx, 130, 560, 280, 64, 20); fs(ctx, PAL["cream"], 4); text(ctx, "ANTALYA", 270, 604, 36, PAL["navy"], None)
    ctx.save(); ctx.rectangle(540, 0, 540, H); ctx.clip(); village_bg(ctx, t); ctx.translate(270, 0)
    alici(ctx, 540, 960, 0.9, t, phone=True, look=(-0.4, 0), **(ak or {})); ctx.restore()
    rrect(ctx, 670, 160, 280, 64, 20); fs(ctx, PAL["cream"], 4); text(ctx, "ŞIRNAK", 810, 204, 36, PAL["navy"], None)
    ctx.set_source_rgb(*rgb(INK)); ctx.rectangle(532, 0, 16, H); ctx.fill()
    vignette(ctx)


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):          # Senin sayende arabamı sattım — nasıl? — Şırnak köy okuluna bağış yaptırdın ya
    studio(ctx, t, 0.4)
    host(ctx, 290, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.6)
    adam(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.8)
    vignette(ctx)
    if t > SEG[2]:
        ctx.save(); ctx.translate(540, 460); rrect(ctx, -330, -70, 660, 140, 20); fs(ctx, PAL["cream"], 6)
        text(ctx, "BAĞIŞ: ŞIRNAK KÖY OKULU", 0, 18, 42, PAL["navy"], None); ctx.restore()
    elif t > 3.0:
        pop_text(ctx, t, 3.0, "SENİN SAYENDE!", 540, 460, 84, "#ffd23f")


def s_bagis(ctx, t, ep):          # Sizin ekipten aradılar, bağış yaptık, kapattım — tekrar telefon çaldı
    village_bg(ctx, t)
    def scr(c):
        c.set_source_rgb(*rgb("#f4f4f4")); c.paint()
        text(c, "BAĞIŞ", 0, -180, 50, PAL["navy"], None)
        rrect(c, -120, -80, 240, 120, 20); fs(c, "#34a853", 4); text(c, "✓ 20.000 ₺", 0, -5, 40, "#ffffff", None)
    phone_photo(ctx, 540, 1250, 0.7, t, SEG[3], scr)
    vignette(ctx)
    if t < SEG[5]:
        pop_text(ctx, t, SEG[4], "BAĞIŞ YAPILDI ✓", 540, 300, 76, "#ffd23f")
    else:
        sh = 8 * math.sin(t * 50)
        pop_text(ctx, t, SEG[5], "TRRRN! TEKRAR!", 540 + sh, 300, 80, "#e8433f")


def s_arama(ctx, t, ep):          # Şırnak'tan arıyorum — ilanda araban var — üst üste Şırnak! — ne görüşmesi? — köy okuluna bağış — hangi köy?
    split(ctx, t, {"smile": 0.3 if t < SEG[8] else -0.2, "wide": 1.3 if SEG[8] <= t < SEG[12] else 1.0}, {"smile": 0.6})
    if t < SEG[7]:
        pop_text(ctx, t, SEG[6], "ŞIRNAK'TAN ARIYORUM", 540, 380, 62, "#ffffff")
    elif t < SEG[8]:
        pop_text(ctx, t, SEG[7], "ARABANI ALACAĞIM!", 540, 380, 70, "#ffd23f")
    elif t < SEG[10]:
        pop_text(ctx, t, SEG[8], "ÜST ÜSTE ŞIRNAK?!", 540, 380, 70, "#ffffff")
    elif t < SEG[12]:
        pop_text(ctx, t, SEG[11], "KÖY OKULUNA BAĞIŞ…", 270, 380, 42, "#ffffff")
    else:
        pop_text(ctx, t, SEG[12], "HANGİ KÖY?", 810, 380, 56, "#ffd23f")


def s_koyum(ctx, t, ep):          # O benim köyümün okulu! — benim köyüme bağış mı yaptın? — evet — ben de senin arabanı alıyorum
    village_bg(ctx, t)
    alici(ctx, 540, 860, 1.1, t, look=(0, 0), smile=1.0, wide=1.2)
    for k in range(6):
        a = t * 2 + k
        heart(ctx, 540 + math.cos(a) * 300, 640 + math.sin(a) * 120, 30)
    vignette(ctx)
    if t < SEG[17]:
        pop_text(ctx, t, SEG[14], "O BENİM KÖYÜMÜN OKULU!", 540, 360, 62, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[17], "ARABANI ALIYORUM!", 540, 360, 80, "#ffffff")


def s_geldi(ctx, t, ep):          # Neredesin? — Geldi Antalya'ya, arabayı aldı gitti — normal fiyattan mı? — 925.000, hiç pazarlık yok
    sea_bg(ctx, t)
    k = min(1, max(0, (t - SEG[19]) / 1.5))
    ctx.save(); ctx.translate(-300 + 900 * ease(k), 1350); ctx.scale(0.75, 0.75)
    rrect(ctx, -330, -170, 660, 150, 40); fs(ctx, "#f4f1ea", 7)
    ctx.move_to(-200, -170); ctx.curve_to(-160, -300, 140, -300, 200, -170); ctx.close_path(); fs(ctx, "#f4f1ea", 7)
    for wx in (-200, 200):
        ell(ctx, wx, -20, 70, 70); fs(ctx, "#222222", 7)
    ctx.restore()
    adam(ctx, 200, 900, 0.8, t, look=(0.6, 0), smile=0.9)
    alici(ctx, 860, 900, 0.8, t, look=(-0.6, 0), smile=0.9)
    vignette(ctx)
    if t < SEG[20]:
        pop_text(ctx, t, SEG[19], "ŞIRNAK → ANTALYA!", 540, 380, 74, "#ffffff")
    elif t < SEG[21]:
        pop_text(ctx, t, SEG[20], "PAZARLIK?", 540, 380, 90, "#ffd23f")
    else:
        ctx.save(); ctx.translate(540, 470); ctx.rotate(-0.04); rrect(ctx, -330, -90, 660, 180, 16); fs(ctx, "#fff4d6", 7)
        text(ctx, "925.000 ₺", 0, 0, 80, PAL["red"], None); text(ctx, "PAZARLIK YOK!", 0, 65, 40, INK, None); ctx.restore()


def s_final(ctx, t, ep):          # Bağış ne yaptın? — 10, arkadaş adına 10 daha — hâlâ kârdasın — sana komisyon borcumuz var — alkış
    studio(ctx, t, 1.0)
    host(ctx, 290, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.9, laugh=t > SEG[26])
    adam(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.9)
    vignette(ctx)
    if t < SEG[25]:
        pop_text(ctx, t, SEG[23], "10 + 10 = 20 BİN BAĞIŞ", 540, 420, 66, "#ffd23f")
    elif t < SEG[26]:
        pop_text(ctx, t, SEG[25], "HÂLÂ KÂRDASIN!", 540, 420, 80, "#ffffff")
    else:
        pop_text(ctx, t, SEG[26], "KOMİSYONUMUZ NEREDE?", 540, 420, 66, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "İyilik yapan iyilik bulur mu?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[3] - 0.05, s_bagis), (SEG[6] - 0.05, s_arama), (SEG[14] - 0.05, s_koyum),
          (SEG[18] - 0.05, s_geldi), (SEG[22] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
