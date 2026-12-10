import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7333514262280719648"
FIX = {"aşkıyla": "arkadaşıyla", "baldızlı": "baldız"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 30.45, FIX)
HOOK = ("Baldızına seslendi…", "DİLİ SÜRÇTÜ!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
HOST = {0, 4, 7, 8, 12}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "A") for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MA = lambda t: ep.M(t) if who(t) == "A" else 0.0


def adam(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#3a3d42")
    groom(ctx, x, y, s, t, MA(t) if m is None else m, **k)


def bacanak(ctx, x, y, s, t, **k):
    k.setdefault("shirt", "#7fb0d6")
    groom(ctx, x, y, s, t, 0.0, **k)


def baldiz(ctx, x, y, s, t, **k):
    k.setdefault("shirt", "#9a3d5c"); k.setdefault("hair", "#4a2a1a"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, 0.0, **k)


def stamp(ctx, x, y, t, t0, lab, col):
    k = min(1, max(0, (t - t0) / 0.25))
    if k <= 0:
        return
    sc = 2.2 - 1.2 * ease(k)
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.2); ctx.scale(sc, sc)
    rrect(ctx, -220, -70, 440, 140, 18); ctx.set_source_rgba(*rgb(col), 0.15); ctx.fill_preserve()
    ctx.set_source_rgb(*rgb(col)); ctx.set_line_width(12); ctx.stroke()
    text(ctx, lab, 0, 22, 70, col, None)
    ctx.restore()


def kamera(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -110, -70, 220, 140, 20); fs(ctx, "#2f3238", 7)
    ell(ctx, 0, 0, 50, 50); fs(ctx, "#1a1c20", 6); ell(ctx, 0, 0, 24, 24); fs(ctx, "#4f7fbf", 4)
    ell(ctx, 80, -45, 10, 10); fs(ctx, "#e8433f", 3)
    ctx.restore()


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):          # Bir yakınına gerçek fikrini söyle, kameraya bakarak
    studio(ctx, t, 0.3)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.6)
    adam(ctx, 790, 900, 0.95, t, look=(-0.6, 0), smile=0.5)
    kamera(ctx, 540, 560, 0.9)
    vignette(ctx)
    pop_text(ctx, t, 1.0, "GERÇEK FİKRİNİ SÖYLE!", 540, 360, 70, "#ffd23f")


def s_baldiz(ctx, t, ep):         # Baldıza seslenmek istiyorum — melek gibi çocuğa izin vermiyor — Kıbrıs'a gidemiyoruz
    room_bg(ctx, t)
    if t < SEG[2]:
        adam(ctx, 540, 900, 1.1, t, look=(0, 0), smile=0.6)
        pop_text(ctx, t, SEG[1], "BALDIZA SESLENİYORUM", 540, 520, 66, "#ffffff")
    else:
        bacanak(ctx, 330, 920, 0.95, t, look=(0.6, 0), smile=0.8, hearts=0.0)
        ctx.save(); ctx.translate(330, 600); ctx.set_source_rgba(1, 0.95, 0.5, 0.8); ctx.set_line_width(8)
        ell(ctx, 0, -100, 80, 20); ctx.stroke(); ctx.restore()
        baldiz(ctx, 760, 920, 0.95, t, look=(-0.6, 0), angry=0.9, smile=-0.6)
        if t < SEG[3]:
            pop_text(ctx, t, SEG[2], "MELEK GİBİ ÇOCUK!", 540, 480, 70, "#ffd23f")
            stamp(ctx, 760, 640, t, SEG[2] + 1.2, "İZİN YOK!", "#e8433f")
        else:
            boarding(ctx, 540, 560, 1.0, t, SEG[3], "KIBRIS", "İPTAL", torn=min(1, max(0, (t - SEG[3] - 0.6) / 0.6)))
    vignette(ctx)


def s_erkek(ctx, t, ep):          # Host: erkek arkadaşıyla bir yerlere gitmek istiyorsun — Kıbrıs'a gitmek istiyor bacanak — izin alamadık
    studio(ctx, t, 0.6)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.9)
    adam(ctx, 790, 900, 0.95, t, look=(-0.6, 0), smile=0.4)
    vignette(ctx)
    if t < SEG[5]:
        pop_text(ctx, t, SEG[4], "ERKEK ARKADAŞINLA MI?", 540, 420, 64, "#ffd23f")
        for k in range(4):
            heart(ctx, 620 + k * 90, 560 + 20 * math.sin(t * 4 + k), 26)
    elif t < SEG[6]:
        plane(ctx, -100 + ((t - SEG[5]) * 400) % 1300, 520, 0.8, 0.0, "KIBRIS")
        pop_text(ctx, t, SEG[5], "HER ŞEYİ AYARLARIM!", 540, 360, 66, "#ffffff")
    else:
        pop_text(ctx, t, SEG[6], "İZİN ALAMADIK…", 540, 420, 76, "#9fd6ff")


def s_kral(ctx, t, ep):           # Kral kameraya söyle — senden daha iyisini bekliyorum
    studio(ctx, t, 0.4)
    host(ctx, 540, 900, 1.15, t, MH(t), look=(0, 0), smile=0.5, note=True)
    kamera(ctx, 540, 1350, 0.8)
    vignette(ctx)
    if t < SEG[8]:
        pop_text(ctx, t, SEG[7], "KRAL, KAMERAYA SÖYLE!", 540, 380, 68, "#ffffff")
    else:
        pop_text(ctx, t, SEG[8], "DAHA İYİSİNİ BEKLİYORUM", 540, 380, 60, "#ffd23f")


def s_kayma(ctx, t, ep):          # Bacanak, baldızla... pardon! — bacanakla Kıbrıs'a gideceğiz — karıştı mı ya?
    if t < SEG[10]:
        bg_burst(ctx, "#f26b5b", "#a8282a") if t > SEG[9] + 0.9 else room_bg(ctx, t)
    else:
        room_bg(ctx, t)
    oops = SEG[9] + 0.9 < t < SEG[10]
    adam(ctx, 540, 920, 1.1, t, look=(0, 0), smile=-0.4 if oops else 0.7, wide=1.5 if oops else 1.0)
    if oops:
        for k in range(3):
            ctx.set_source_rgba(0.5, 0.8, 1, 0.9); ell(ctx, 700 + k * 28, 560 + ((t * 300 + k * 40) % 90), 10, 16); ctx.fill()
    vignette(ctx)
    if t < SEG[9] + 0.9:
        pop_text(ctx, t, SEG[9], "BACANAK, BALDIZLA…", 540, 520, 68, "#ffffff")
    elif t < SEG[10]:
        sh = 10 * math.sin(t * 50)
        pop_text(ctx, t, SEG[9] + 0.9, "PARDON!!", 540 + sh, 380, 120, "#ffd23f")
    elif t < SEG[11]:
        pop_text(ctx, t, SEG[10], "BACANAKLA! BACANAKLA!", 540, 520, 64, "#ffffff")
    else:
        pop_text(ctx, t, SEG[11], "KARIŞTI MI YA? 😅", 540, 520, 74, "#ffd23f")


def s_final(ctx, t, ep):          # Host: mesela o daha cazip geliyor kulağa
    studio(ctx, t, 1.0)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=1.0, laugh=t > ep.end - 1.2)
    adam(ctx, 790, 900, 0.95, t, look=(-0.6, 0), smile=0.9)
    vignette(ctx)
    pop_text(ctx, t, SEG[12], "O DAHA CAZİP GELİYOR!", 540, 420, 66, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Dil sürçmesi mi, değil mi?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[1] - 0.05, s_baldiz), (SEG[4] - 0.05, s_erkek), (SEG[7] - 0.05, s_kral),
          (SEG[9] - 0.05, s_kayma), (SEG[12] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
