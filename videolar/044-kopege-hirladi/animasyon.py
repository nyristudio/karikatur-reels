import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7374449228992515333"
FIX = {"pek": "peki", "Hırlamasın": "Hırla", "küçük": "kardeşimle", "karşıma": "", "dikim": "dikip", "tırmamış": "tırmanmış"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 49.95, FIX)
HOOK = ("Köpek saldırınca…", "O DA KÖPEĞE HIRLADI!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
HOST = {1, 3, 5, 9, 11, 12, 19, 20, 21, 25, 26}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "A") for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MA = lambda t: ep.M(t) if who(t) == "A" else 0.0


def adam(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#3b6e8f")
    groom(ctx, x, y, s, t, MA(t) if m is None else m, **k)


def kardes(ctx, x, y, s, t, **k):
    groom(ctx, x, y, s, t, 0.0, shirt="#d9a03b", **k)


def kopek(ctx, x, y, s, t, run=0.0, bark=False, flip=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * flip, s)
    b = math.sin(t * 20) * 8 * run
    for k, lx in enumerate((-80, -40, 50, 90)):
        rrect(ctx, lx - 12, 20 + (b if k % 2 else -b), 24, 90, 10); fs(ctx, "#a8773f", 5)
    ell(ctx, 0, 0, 130, 60); fs(ctx, "#c48a4a", 7)
    ctx.move_to(-120, -10); ctx.curve_to(-170, -60 + b, -190, -40, -160, -90); ctx.set_line_width(14); ctx.set_source_rgb(*rgb(INK)); ctx.stroke()
    ell(ctx, 140, -50, 62, 52); fs(ctx, "#c48a4a", 7)
    for ex in (110, 170):
        ctx.move_to(ex - 22, -90); ctx.line_to(ex, -150); ctx.line_to(ex + 18, -88); ctx.close_path(); fs(ctx, "#8a5a2a", 5)
    ell(ctx, 160, -62, 9, 9); fs(ctx, INK, 0)
    ell(ctx, 200, -38, 14, 11); fs(ctx, INK, 0)
    if bark:
        ctx.move_to(150, -18); ctx.line_to(205, -22); ctx.line_to(185, 0); ctx.close_path(); fs(ctx, "#c0392b", 4)
    ctx.restore()


def sokak_bg(ctx, t):
    bg_flat(ctx, "#bfe0e6")
    for k in range(4):
        rrect(ctx, k * 280 - 20, 420 + (k % 2) * 80, 240, 760, 6); fs(ctx, ("#c9b8a3", "#d8c7a0", "#b8a993", "#cbb79a")[k], 6)
        for j in range(3):
            rrect(ctx, k * 280 + 30, 500 + (k % 2) * 80 + j * 180, 60, 90, 4); fs(ctx, "#7fb3d0", 4)
            rrect(ctx, k * 280 + 120, 500 + (k % 2) * 80 + j * 180, 60, 90, 4); fs(ctx, "#7fb3d0", 4)
    rrect(ctx, 700, 300, 340, 120, 14); fs(ctx, "#c0392b", 6); text(ctx, "M  METRO", 870, 380, 52, "#ffffff", None)
    ctx.rectangle(0, 1180, W, 740); ctx.set_source_rgb(*rgb("#8a8a8a")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def hav(ctx, x, y, t, t0, lab="HAV!", col="#ffffff"):
    if t < t0:
        return
    k = (t - t0) % 0.8
    if k < 0.5:
        text(ctx, lab, x, y - k * 40, 56 + k * 20, col, INK, 6)


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):           # Sürekli köpek saldırısı — korkmuyorum, hırlaşa havlaşa — sen de mi hırlıyorsun — hırla
    studio(ctx, t, 0.4 if t < SEG[6] else 1.0)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.8, laugh=t > SEG[5] + 1.2)
    adam(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.5, angry=0.8 if SEG[5] + 0.7 < t < SEG[7] else 0.0)
    vignette(ctx)
    if t < SEG[1]:
        pop_text(ctx, t, 0.3, "HEP KÖPEK SALDIRIYOR!", 540, 440, 64, "#ffd23f")
    elif t < SEG[3]:
        pop_text(ctx, t, T("hırlaşa", SEG[2], SEG[2] + 3), "HIRLAŞA HAVLAŞA!", 540, 440, 76, "#ffffff")
    elif t < SEG[5]:
        pop_text(ctx, t, SEG[3], "SEN DE Mİ HIRLIYORSUN?", 540, 440, 60, "#ffd23f")
    elif t < SEG[5] + 0.7:
        pop_text(ctx, t, SEG[5], "HIRLA BAKALIM!", 540, 440, 80, "#ffffff")
    else:
        sh = 6 * math.sin(t * 50)
        pop_text(ctx, t, SEG[5] + 0.7, "GRRRRR!", 540 + sh, 440, 120, "#ffd23f")


def s_sokak(ctx, t, ep):           # Alıştım — kardeşimle metronun kenarında — kulakları dikmiş koşa koşa geliyor — ceylan kovalıyor
    sokak_bg(ctx, t)
    adam(ctx, 380, 950, 0.85, t, look=(0.5, 0), smile=0.6 if t < SEG[8] else -0.4, wide=1.4 if t > SEG[8] else 1.0)
    kardes(ctx, 180, 970, 0.75, t, look=(0.5, 0), smile=0.4)
    if t > SEG[8]:
        k = min(1, (t - SEG[8]) / 8)
        kopek(ctx, 1250 - 400 * k, 1100, 1.1, t, run=1.0, flip=-1)
    vignette(ctx)
    if t < SEG[8]:
        pop_text(ctx, t, SEG[7], "METRONUN KENARINDA…", 540, 300, 66, "#ffffff")
    elif t < SEG[9]:
        pop_text(ctx, t, T("kulakları", SEG[8], SEG[8] + 2), "KULAKLAR DİK, KOŞA KOŞA!", 540, 300, 58, "#ffd23f")
    elif t < SEG[13]:
        pop_text(ctx, t, SEG[9], "KÖPEK Mİ? EVET KÖPEK", 540, 300, 62, "#ffffff")
    else:
        pop_text(ctx, t, SEG[13], "CEYLAN KOVALAR GİBİ!", 540, 300, 64, "#ffd23f")


def s_kapisma(ctx, t, ep):         # Kaçamayacağım — kardeşimi aldım yanıma — köpek havladı — ben hırladım — hırlıyorum o havlıyor
    sokak_bg(ctx, t)
    kardes(ctx, 200, 970, 0.75, t, look=(0.5, 0), smile=-0.3, wide=1.3)
    ang = t > SEG[18]
    adam(ctx, 420, 950, 0.9, t, look=(0.6, 0), angry=0.9 if ang else 0.2, smile=-0.6 if ang else -0.2)
    kopek(ctx, 850, 1100, 1.1, t, run=0.0, bark=t > SEG[17], flip=-1)
    hav(ctx, 840, 820, t, SEG[17])
    if ang:
        k = (t * 1.3) % 1
        if k < 0.6:
            text(ctx, "GRRR!", 420, 560 - k * 30, 60, PAL["red"], INK, 6)
    vignette(ctx)
    if t < SEG[16]:
        pop_text(ctx, t, SEG[15], "KAÇAMAYACAĞIM…", 540, 300, 72, "#ffffff")
    elif t < SEG[17]:
        pop_text(ctx, t, SEG[16], "KARDEŞİMİ ALDIM YANIMA", 540, 300, 60, "#ffd23f")
    elif t < SEG[18]:
        pop_text(ctx, t, SEG[17], "KÖPEK HAVLADI!", 540, 300, 76, "#ffffff")
    elif t < SEG[19]:
        pop_text(ctx, t, SEG[18], "BEN DE HIRLADIM!", 540, 300, 76, "#ffd23f")
    elif t < SEG[22]:
        pop_text(ctx, t, SEG[19], "SEN DAHA KORKUYORSUN!", 540, 300, 62, "#ffffff")
    else:
        pop_text(ctx, t, SEG[22], "BEN HIRLIYORUM, O HAVLIYOR", 540, 300, 52, "#ffffff")


def s_ihanet(ctx, t, ep):          # Kardeşime baktım — metronun başına tırmanmış beni izliyor — kardeşin seni sattı — senden korkmuş
    sokak_bg(ctx, t)
    tt = T("gitmiş", SEG[24], SEG[24] + 1)
    adam(ctx, 420, 950, 0.9, t, look=(0.5, -0.6) if t > SEG[24] else (-0.6, 0), angry=0.8, smile=-0.5)
    kopek(ctx, 830, 1100, 1.1, t, bark=True, flip=-1)
    hav(ctx, 830, 820, t, SEG[23])
    if t > tt - 0.3:
        kardes(ctx, 870, 300, 0.55, t, look=(-0.5, 0.4), smile=0.3)
    else:
        kardes(ctx, 200, 970, 0.75, t, look=(0.5, 0), smile=-0.3)
    vignette(ctx)
    if t < SEG[25]:
        pop_text(ctx, t, tt, "METRO TABELASINA TIRMANMIŞ!", 540, 560, 54, "#ffd23f")
    elif t < SEG[26]:
        pop_text(ctx, t, SEG[25], "KARDEŞİN SENİ SATTI!", 540, 560, 68, "#ffffff")
    else:
        pop_text(ctx, t, SEG[26], "SENDEN KORKMUŞ!", 540, 560, 84, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Siz köpekten korkar mısınız?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[7] - 0.05, s_sokak), (SEG[15] - 0.05, s_kapisma), (SEG[23] - 0.05, s_ihanet)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
