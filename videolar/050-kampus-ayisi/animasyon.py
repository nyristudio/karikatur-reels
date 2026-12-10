import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7534134305446972673"
FIX = {"kampüsle": "kampüste", "Kampüsle": "Kampüste", "Seçereklerin": "Seçeneklerin"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 47.5, FIX)
HOOK = ("Gece kampüste…", "AYI MI, DOMUZ MU?!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
HOST = {0, 2, 6, 8, 12, 15, 17, 19, 21, 23, 24}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "E") for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
ME = lambda t: ep.M(t) if who(t) == "E" else 0.0


def emine(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#d97a3b"); k.setdefault("hair", "#3a2418"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, ME(t) if m is None else m, **k)


def arkadas(ctx, x, y, s, t, **k):
    bride(ctx, x, y, s, t, 0.0, shirt="#4b7fc7", hair="#8a5a2a", collar=False, **k)


def ayi(ctx, x, y, s, t, run=0.0, silhouette=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    col = "#1a1410" if silhouette else "#6b4423"
    b = math.sin(t * 16) * 10 * run
    for k, lx in enumerate((-110, -50, 60, 120)):
        rrect(ctx, lx - 26, 20 + (b if k % 2 else -b), 52, 110, 20); fs(ctx, col, 6)
    ell(ctx, 0, 0, 170, 100); fs(ctx, col, 7)
    ell(ctx, 170, -60, 80, 72); fs(ctx, col, 7)
    for ex in (130, 205):
        ell(ctx, ex, -120, 22, 22); fs(ctx, col, 5)
    if silhouette:
        ell(ctx, 160, -70, 10, 8); fs(ctx, "#ffd23f", 0); ell(ctx, 200, -70, 10, 8); fs(ctx, "#ffd23f", 0)
    else:
        ell(ctx, 160, -70, 8, 8); fs(ctx, INK, 0); ell(ctx, 200, -70, 8, 8); fs(ctx, INK, 0)
        ell(ctx, 235, -45, 26, 20); fs(ctx, "#c9a07a", 4); ell(ctx, 248, -50, 9, 7); fs(ctx, INK, 0)
    ctx.restore()


def domuz(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for lx in (-90, -40, 50, 100):
        rrect(ctx, lx - 16, 20, 32, 70, 10); fs(ctx, "#5a4a3a", 5)
    ell(ctx, 0, 0, 150, 80); fs(ctx, "#7a6a5a", 7); ell(ctx, 150, -20, 60, 50); fs(ctx, "#7a6a5a", 6)
    ell(ctx, 205, -10, 22, 18); fs(ctx, "#a08a7a", 4); ctx.restore()


def leylek(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for lx in (-20, 20):
        ctx.move_to(lx, 0); ctx.line_to(lx, 160); ctx.set_line_width(8); ctx.set_source_rgb(*rgb("#e8433f")); ctx.stroke()
    ell(ctx, 0, -20, 90, 50); fs(ctx, "#ffffff", 6)
    ctx.move_to(60, -40); ctx.curve_to(90, -120, 70, -160, 80, -190); ctx.set_line_width(16); ctx.set_source_rgb(*rgb(INK)); ctx.stroke()
    ctx.move_to(60, -40); ctx.curve_to(90, -120, 70, -160, 80, -190); ctx.set_line_width(10); ctx.set_source_rgb(*rgb("#ffffff")); ctx.stroke()
    ell(ctx, 85, -200, 28, 24); fs(ctx, "#ffffff", 5)
    ctx.move_to(108, -205); ctx.line_to(190, -195); ctx.line_to(108, -188); ctx.close_path(); fs(ctx, "#e8433f", 4)
    ctx.restore()


def kampus_bg(ctx, t):
    bg_flat(ctx, "#121a33")
    for k in range(30):
        ell(ctx, (k * 137) % W, 80 + (k * 53) % 400, 3, 3); fs(ctx, "#ffffff", 0)
    ell(ctx, 880, 220, 60, 60); fs(ctx, "#f4efc8", 4)
    for (bx, lab) in ((60, "ERKEK YURDU"), (640, "KIZ YURDU")):
        rrect(ctx, bx, 500, 380, 620, 8); fs(ctx, "#2a3355", 6)
        for j in range(4):
            for i in range(3):
                lit = (i + j + int(bx / 100)) % 3 == 0
                rrect(ctx, bx + 40 + i * 110, 560 + j * 120, 70, 70, 4); fs(ctx, "#ffd27a" if lit else "#1a2140", 3)
        rrect(ctx, bx + 40, 430, 300, 60, 8); fs(ctx, "#e6e6e6", 4); text(ctx, lab, bx + 190, 472, 30, INK, None)
    ctx.rectangle(0, 1150, W, 770); ctx.set_source_rgb(*rgb("#1f2a20")); ctx.fill()
    for x in (480, 560):
        ctx.set_source_rgb(*rgb("#555555")); ctx.rectangle(x, 700, 10, 450); ctx.fill()
    g = cairo.RadialGradient(520, 720, 10, 520, 900, 400); g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.35); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
    ctx.set_source(g); ctx.paint()
    hatch(ctx, 0, 0, W, H, 0.05)


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):           # Ayıyla mı karşılaştın? Evet ayıydı
    studio(ctx, t, 0.5)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.7)
    emine(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.6)
    vignette(ctx)
    pop_text(ctx, t, 0.2, "AYIYLA MI KARŞILAŞTIN?!", 540, 440, 62, "#ffd23f")


def s_gece(ctx, t, ep):            # Geç saatte yurda dönüyorduk — karanlık tenha bir cisim — ne cismi? — iki senedir anlatıyorum, kimse inanmıyor
    kampus_bg(ctx, t)
    emine(ctx, 430, 960, 0.75, t, look=(0.6, 0), smile=0.3, wide=1.3 if t > SEG[5] else 1.0)
    arkadas(ctx, 280, 970, 0.7, t, look=(0.6, 0), smile=0.2)
    if t > SEG[5] + 2:
        ayi(ctx, 820, 1100, 0.8, t, silhouette=True)
    vignette(ctx)
    if t < SEG[5]:
        pop_text(ctx, t, SEG[4], "GECE, KAMPÜS…", 540, 330, 80, "#ffffff")
    elif t < SEG[6]:
        pop_text(ctx, t, SEG[5] + 1.5, "KARANLIK BİR CİSİM!", 540, 330, 70, "#ffd23f")
    elif t < SEG[7]:
        pop_text(ctx, t, SEG[6], "NE CİSMİ?", 540, 330, 90, "#ffffff")
    else:
        pop_text(ctx, t, SEG[7], "KİMSE İNANMIYOR!", 540, 330, 80, "#ffd23f")


def s_yurt(ctx, t, ep):            # Host: erkek yurdunu karıştırmış — seyirciden teori — karşımızda erkek yurdu vardı
    kampus_bg(ctx, t)
    ayi(ctx, 300, 1120, 0.85, t, silhouette=False)
    ctx.save(); ctx.translate(360, 820); ctx.rotate(-0.1)
    bubble(ctx, 0, 0, 380, 120, (-60, 130)); text(ctx, "ODA 204?", 0, 20, 46, INK, None)
    ctx.restore()
    vignette(ctx)
    if t < SEG[11]:
        pop_text(ctx, t, SEG[8], "ERKEK YURDUNU KARIŞTIRMIŞ!", 540, 330, 56, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[11], "KARŞIDA ERKEK YURDU…", 540, 330, 66, "#ffffff")


def s_kovala(ctx, t, ep):          # Ayı konuştu mu? — hayır kovaladı — numara istedi mi? — dört ayak üstünde mi?
    kampus_bg(ctx, t)
    ph = (t * 0.9) % 1
    emine(ctx, 1000 - 900 * ph, 960 + 10 * math.sin(t * 20), 0.7, t, 0.0, look=(-1, 0), smile=-0.5, wide=1.5)
    arkadas(ctx, 1150 - 900 * ph, 970 + 10 * math.sin(t * 20 + 1), 0.65, t, look=(-1, 0), smile=-0.5, wide=1.5)
    ayi(ctx, 1450 - 900 * ph, 1120, 0.8, t, run=1.0)
    vignette(ctx)
    if t < SEG[14]:
        pop_text(ctx, t, SEG[12], "AYI KONUŞTU MU?", 540, 330, 80, "#ffd23f")
    elif t < SEG[15]:
        pop_text(ctx, t, SEG[14], "KOVALADI!", 540, 330, 100, "#ffffff")
    elif t < SEG[19]:
        pop_text(ctx, t, SEG[15], "NUMARA İSTEDİ Mİ?", 540, 330, 76, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[19], "DÖRT AYAK ÜSTÜNDE Mİ?", 540, 330, 66, "#ffffff")


def s_final(ctx, t, ep):           # Köpek olabilir mi? — belki domuzdu — seçeneklerin benzerliği — belki de leylek
    studio(ctx, t, 0.6 if t < SEG[24] else 1.0)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.9, laugh=t > SEG[24] + 0.5)
    emine(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.7)
    if t > SEG[22] + 1.5:
        cand = [("AYI", lambda: ayi(ctx, 200, 640, 0.35, t)), ("DOMUZ", lambda: domuz(ctx, 520, 640, 0.45, t)),
                ("LEYLEK", lambda: leylek(ctx, 860, 620, 0.5, t))]
        for i, (lab, fn) in enumerate(cand):
            if i < 2 or t > SEG[24]:
                rrect(ctx, 80 + i * 330, 480, 260, 240, 18); fs(ctx, "#fff4d6", 6)
                fn()
                text(ctx, lab, 210 + i * 330, 710, 40, INK, None)
    vignette(ctx)
    if t < SEG[22]:
        pop_text(ctx, t, SEG[21], "KÖPEK OLMASIN?", 540, 330, 80, "#ffd23f")
    elif t < SEG[23]:
        pop_text(ctx, t, SEG[22] + 1.5, "BELKİ DE DOMUZDU!", 540, 330, 76, "#ffffff")
    elif t < SEG[24]:
        pop_text(ctx, t, SEG[23], "SEÇENEKLER BENZER Mİ?!", 540, 330, 64, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[24], "BELKİ DE LEYLEK!", 540, 330, 80, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Sizce ne gördü?", 540, 1700, 44, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[4] - 0.05, s_gece), (SEG[8] - 0.05, s_yurt), (SEG[12] - 0.05, s_kovala), (SEG[21] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
