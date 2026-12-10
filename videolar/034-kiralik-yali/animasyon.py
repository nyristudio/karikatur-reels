import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7446814835666455830"
FIX = {"Sizilere": "Dizilere", "Şah'ın": "Şahı'nın"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 33.8, FIX)
HOOK = ("Ailesi yurt dışındayken", "EVİ DİZİ SETİNE KİRALADI!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
HOST = {2, 7, 9, 16, 18, 19, 20}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "N") for i, s in enumerate(segs)]
SEG = [s["w"][0][0] for s in segs]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MN = lambda t: ep.M(t) if who(t) == "N" else 0.0


def genc(ctx, x, y, s, t, m=None, phone=False, **k):
    k.setdefault("shirt", "#33415c")
    groom(ctx, x, y, s, t, MN(t) if m is None else m, **k)
    if phone:
        phone_hand(ctx, x - 95 * s, y - 40 * s, s * 1.2, -1, "#2f3640", "#e6b08a")


def anne(ctx, x, y, s, t, **k):
    k.setdefault("shirt", "#8c2f3a"); k.setdefault("hair", "#b08a52"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, 0.0, **k)
    ell(ctx, x, y - 150 * s, 50 * s, 40 * s); ctx.set_source_rgb(*rgb("#b08a52")); ctx.fill()


def yali_bg(ctx, t, crew=False):
    bg_flat(ctx, "#bfe0e6")
    ctx.rectangle(0, 1100, W, 820); ctx.set_source_rgb(*rgb("#4f8fb0")); ctx.fill()
    for k in range(10):
        ctx.rectangle((k * 140 + t * 40) % W, 1150 + k * 60, 120, 6); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.fill()
    ctx.save(); ctx.translate(540, 1100)
    rrect(ctx, -420, -620, 840, 620, 10); fs(ctx, "#f6ecd6", 8)                  # yalı
    ctx.move_to(-470, -620); ctx.line_to(0, -820); ctx.line_to(470, -620); ctx.close_path(); fs(ctx, "#8a5a2b", 8)
    for r in range(2):
        for c in range(5):
            rrect(ctx, -370 + c * 160, -560 + r * 260, 100, 180, 8); fs(ctx, "#9fc7d6", 5)
    ctx.restore()
    rrect(ctx, -20, 1090, 1120, 70, 6); fs(ctx, '#8a5a2b', 6)
    for k in range(0, W, 90):
        ctx.rectangle(k, 1160, 24, 160); ctx.set_source_rgb(*rgb('#6b4a2b')); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)
    if crew:
        ctx.save(); ctx.translate(200, 1050)                                     # kamera + klaket
        rrect(ctx, -90, -70, 180, 120, 14); fs(ctx, "#2b2b2b", 6); ell(ctx, 110, -10, 40, 40); fs(ctx, "#6a8aa8", 5)
        ctx.restore()
        ctx.save(); ctx.translate(880, 960); ctx.rotate(-0.2 - 0.3 * abs(math.sin(t * 3)))
        rrect(ctx, -90, -20, 180, 30, 4); fs(ctx, "#ffffff", 5); ctx.restore()
        rrect(ctx, 790, 960, 180, 120, 6); fs(ctx, "#2b2b2b", 5); text(ctx, "SET", 880, 1035, 40, "#ffffff", None)


# ------------------------------------------------------------------ sahneler
def s_araba(ctx, t, ep):          # 15-16 yaşındaydım, bir arabam vardı — vay… — dizilere kiralıyorum arabayı
    if t < SEG[3]:
        studio(ctx, t, 0.6 if t > SEG[2] else 0.2)
        host(ctx, 290, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.6, laugh=t > SEG[2])
        genc(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.6)
        vignette(ctx)
        if t > 3.0:
            pop_text(ctx, t, 3.0, "ARABAM VARDI!", 540, 420, 84, "#ffd23f")
    else:
        yali_bg(ctx, t, crew=True)
        car(ctx, 540, 1250, 0.8, t) if False else None
        ctx.save(); ctx.translate(540, 1300); ctx.scale(0.8, 0.8)
        rrect(ctx, -330, -170, 660, 150, 40); fs(ctx, "#1f1f22", 7)
        ctx.move_to(-200, -170); ctx.curve_to(-160, -300, 140, -300, 200, -170); ctx.close_path(); fs(ctx, "#1f1f22", 7)
        for wx in (-200, 200):
            ell(ctx, wx, -20, 70, 70); fs(ctx, "#555555", 7)
        ctx.restore()
        vignette(ctx)
        pop_text(ctx, t, SEG[3], "DİZİ SETİNE KİRALIK!", 540, 380, 74, "#ffffff")


def s_ev(ctx, t, ep):             # Bu işi ayarlayan çocukla konuştum: evi kiraya verelim — anne-baba İran'da — köşk yani? — Yalı. — Ne?
    yali_bg(ctx, t, crew=t > SEG[5])
    genc(ctx, 220, 760, 0.8, t, look=(0.6, 0), smile=0.9)
    vignette(ctx)
    if t < SEG[6]:
        pop_text(ctx, t, SEG[5], "EVİ DE KİRAYA VERELİM!", 540, 300, 66, "#ffd23f")
    elif t < SEG[7]:
        ctx.save(); ctx.translate(700, 360); rrect(ctx, -230, -60, 460, 120, 20); fs(ctx, PAL["cream"], 6)
        text(ctx, "✈ ANNE-BABA: İRAN", 0, 18, 40, PAL["navy"], None); ctx.restore()
    elif t < SEG[9]:
        pop_text(ctx, t, SEG[8], "YALI!", 540, 300, 120, "#ffffff")
    else:
        pop_text(ctx, t, SEG[9], "NE?!", 540, 300, 120, "#e8433f")


def s_tv(ctx, t, ep):             # Bir gün telefonum çaldı, annem aradı: televizyonda bizim ev vardı
    ta = SEG[11]
    ctx.save(); ctx.rectangle(0, 0, 540, H); ctx.clip(); room_bg(ctx, t); ctx.translate(-270, 0)
    genc(ctx, 540, 880, 0.95, t, phone=True, look=(0.4, 0), smile=0.3 if t < SEG[12] else -0.5, wide=1.0 if t < SEG[12] else 1.4); ctx.restore()
    ctx.save(); ctx.rectangle(540, 0, 540, H); ctx.clip(); bg_flat(ctx, "#e9c99a"); hatch(ctx, 0, 0, W, H, 0.05); ctx.translate(270, 0)
    anne(ctx, 540, 880, 0.95, t, look=(-0.4, 0), smile=-0.2, wide=1.3)
    phone_hand(ctx, 540 - 95 * 0.95, 880 - 40 * 0.95, 0.95 * 1.2, -1, "#2f3640", "#f0c6a4")
    ctx.restore()
    ctx.set_source_rgb(*rgb(INK)); ctx.rectangle(532, 0, 16, H); ctx.fill()
    if t > SEG[12]:   # anne tarafında TV
        ctx.save(); ctx.translate(810, 420); ctx.scale(0.55, 0.55)
        rrect(ctx, -330, -230, 660, 460, 50); fs(ctx, "#8a5a2b", 8)
        ctx.save(); rrect(ctx, -280, -190, 560, 380, 30); ctx.clip(); ctx.translate(-280, -190); ctx.scale(560 / W, 380 / 1300)
        yali_bg(ctx, t, crew=False); ctx.restore(); ctx.restore()
    vignette(ctx)
    if t < SEG[12]:
        pop_text(ctx, t, ta, "ANNEM ARIYOR", 270, 400, 60, "#ffffff")
    else:
        pop_text(ctx, t, SEG[12], "TV'DE BİZİM EV!", 540, 1250, 76, "#e8433f")


def s_para(ctx, t, ep):           # Annemle anlaştık: bütün parayı bana vereceksiniz — babama söyleriz deseydin — öyle bir şey diyemezdik
    room_bg(ctx, t)
    genc(ctx, 300, 900, 0.9, t, look=(0.6, 0), smile=-0.2)
    anne(ctx, 760, 900, 0.9, t, look=(-0.6, 0), smile=0.9)
    if t > SEG[15]:
        k = min(1, (t - SEG[15]) / 0.8)
        for i in range(5):
            x = 330 + (760 - 330) * ease(min(1, k * 1.2 - i * 0.1)) if k * 1.2 - i * 0.1 > 0 else 330
            rrect(ctx, x - 50 + i * 8, 1050 - i * 14, 100, 50, 6); fs(ctx, "#7fb37f", 4); text(ctx, "₺", x + i * 8, 1088 - i * 14, 30, "#2b5a2b", None)
    vignette(ctx)
    if t < SEG[16]:
        pop_text(ctx, t, SEG[15], "\"BÜTÜN PARA BANA!\"", 540, 420, 74, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[16], "BABAYA SÖYLERİZ DESEYDİN?", 540, 420, 58, "#ffffff")


def s_final(ctx, t, ep):          # Oğlum sen İran Şahı'nın oğlu musun? — babandan korkmuyor musun? — çocukken korkuyordum
    studio(ctx, t, 1.0)
    host(ctx, 290, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.9, laugh=t > SEG[18] + 1.0)
    genc(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.7)
    if SEG[18] <= t < SEG[19]:   # taç
        ctx.save(); ctx.translate(780, 900 - 175 * 0.95)
        ctx.move_to(-70, 0); ctx.line_to(-70, -60); ctx.line_to(-35, -25); ctx.line_to(0, -70); ctx.line_to(35, -25); ctx.line_to(70, -60); ctx.line_to(70, 0); ctx.close_path()
        fs(ctx, "#e3c34a", 5); ctx.restore()
    vignette(ctx)
    if t < SEG[19]:
        pop_text(ctx, t, SEG[18], "İRAN ŞAHININ OĞLU MU?!", 540, 420, 64, "#ffd23f")
    elif t < SEG[21]:
        pop_text(ctx, t, SEG[20], "BABANDAN KORKMUYOR MUSUN?", 540, 420, 56, "#ffffff")
    else:
        pop_text(ctx, t, SEG[21], "ÇOCUKKEN KORKUYORDUM", 540, 420, 62, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Siz evde yokken neler oluyor?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_araba), (SEG[4] - 0.05, s_ev), (SEG[10] - 0.05, s_tv), (SEG[13] - 0.05, s_para), (SEG[18] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
