import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7526281867239181575"
FIX = {"Merve'li": "Merve'yle", "çakmağa": "çakmağı", "döktü": "döktün", "okulu": "saçı", "uzadı": "kısaldı"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 52.4, FIX)
HOOK = ("Ev arkadaşı onu", "ÖLDÜRMEYE ÇALIŞTI SANDI!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
HOST = {1, 7, 9, 16, 19, 24, 27, 28}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "N") for i, s in enumerate(segs)]
SEG = [s["w"][0][0] for s in segs]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MN = lambda t: ep.M(t) if who(t) == "N" else 0.0


def anlatan(ctx, x, y, s, t, m=None, lighter=False, **k):
    k.setdefault("shirt", "#1f1f22"); k.setdefault("hair", "#4a2a1e"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, MN(t) if m is None else m, **k)
    if lighter:
        lx, ly = x + 140 * s, y + 90 * s
        rrect(ctx, lx - 18 * s, ly - 40 * s, 36 * s, 70 * s, 8); fs(ctx, "#e8433f", 4)
        ell(ctx, lx + 20 * s, ly + 40 * s, 24 * s, 24 * s); fs(ctx, "#f0c6a4", 4)
        if int(t * 8) % 3 == 0:
            text(ctx, "✦", lx, ly - 60 * s, 30, "#ffd23f", None)


def merve(ctx, x, y, s, t, fire=0.0, short=False, **k):
    k.setdefault("shirt", "#c2477a"); k.setdefault("hair", "#d9b26a"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, 0.0, **k)
    if fire > 0:
        for j in range(5):
            ph = (t * 3 + j / 5) % 1
            fx = x + (60 + 20 * j) * s; fy = y - (40 + 60 * ph + 15 * j) * s
            ctx.save(); ctx.translate(fx, fy); ctx.scale(s * fire, s * fire)
            ctx.move_to(0, -60); ctx.curve_to(40, -10, 30, 40, 0, 40); ctx.curve_to(-30, 40, -40, -10, 0, -60)
            ctx.set_source_rgba(1, 0.55 + 0.3 * ph, 0.1, 0.9 - 0.6 * ph); ctx.fill(); ctx.restore()


def flat_bg(ctx, t):
    room_bg(ctx, t)
    rrect(ctx, 600, 980, 380, 200, 30); fs(ctx, "#6a4c93", 6)          # kanepe
    for k in range(3):   # sehpada çakmaklar
        rrect(ctx, 160 + k * 60, 1150, 30, 60, 6); fs(ctx, ["#e8433f", "#4a7bd1", "#ffd23f"][k], 3)


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):          # Merve, onu öldürmeye çalıştığımı düşünüyordu — Gerçekten? — Evet, şöyle oldu
    studio(ctx, t, 0.5)
    host(ctx, 260, 880, 0.95, t, MH(t), look=(0.6, 0), smile=0.6, laugh=False)
    anlatan(ctx, 620, 900, 0.9, t, look=(0.5, 0), smile=0.6)
    merve(ctx, 880, 920, 0.85, t, look=(-0.5, 0), smile=0.2)
    vignette(ctx)
    if t > 3.0:
        pop_text(ctx, t, 3.0, "\"BENİ ÖLDÜRMEYE Mİ ÇALIŞTIN?\"", 540, 420, 54, "#e8433f")


def s_cakmak(ctx, t, ep):         # Sigara içmiyoruz, gelen giden çok, çakmaklar kalıyor — elime bir çakmak aldım oynuyorum — Merve'nin dibine girdim
    flat_bg(ctx, t)
    tk = SEG[10]
    anlatan(ctx, 400 if t < tk else 470, 880, 0.9, t, lighter=t > SEG[6], look=(0.5, 0), smile=0.7)
    merve(ctx, 760, 900, 0.85, t, look=(-0.5, 0), smile=0.3)
    vignette(ctx)
    if t < SEG[6]:
        pop_text(ctx, t, SEG[5], "ORTADA ÇAKMAKLAR…", 540, 520, 72, "#ffffff")
    elif t < SEG[9]:
        pop_text(ctx, t, SEG[6], "ÇAKMAKLA OYNUYOR", 540, 520, 72, "#ffd23f")
    elif t < tk:
        pop_text(ctx, t, SEG[9], "MERVE HAKLI ÇIKIYOR!", 540, 520, 66, "#ffffff")
    else:
        pop_text(ctx, t, tk, "KULAĞININ DİBİNE…", 540, 520, 70, "#ffd23f")


def s_alev(ctx, t, ep):           # Birden alev aldı — Merve'nin saçı yanmaya başladı — çığlık — ne yapacağımı bilemedim
    flat_bg(ctx, t)
    fire = min(1.4, max(0, (t - SEG[12]) * 1.5))
    sh = 5 * math.sin(t * 40) if t > SEG[14] else 0
    anlatan(ctx, 470 + sh, 880, 0.9, t, lighter=True, look=(0.5, 0), smile=-0.5, wide=1.4)
    merve(ctx, 760 - sh, 900, 0.85, t, fire=fire, look=(-0.3, -0.2), smile=-0.7, wide=1.4, angry=0.3)
    vignette(ctx)
    if t < SEG[13]:
        pop_text(ctx, t, SEG[12], "ALEV ALDI!", 540, 470, 100, "#e8433f")
    elif t < SEG[14]:
        pop_text(ctx, t, SEG[13], "SAÇI YANIYOR!", 540, 470, 90, "#e8433f")
    else:
        pop_text(ctx, t, SEG[14], "AAAAAA!", 540, 470, 110, "#ffffff")


def s_sondur(ctx, t, ep):         # Bana bir güç geldi — Kolonya döktün? — Kafasına vurmaya başladım — vurdura vurdura söndürdüm — saçı kısaldı
    if SEG[16] <= t < SEG[17]:
        studio(ctx, t, 1.0)
        host(ctx, 540, 860, 1.2, t, MH(t), smile=0.9)
        ctx.save(); ctx.translate(820, 560); rrect(ctx, -60, -110, 120, 220, 20); fs(ctx, "#bfe0e6", 6)
        text(ctx, "KOLONYA", 0, 10, 30, PAL["navy"], None); ctx.restore()
        vignette(ctx)
        pop_text(ctx, t, SEG[16], "KOLONYA MI DÖKTÜN?!", 540, 380, 70, "#ffd23f")
        return
    if t >= SEG[19]:
        studio(ctx, t, 1.0)
        host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.9, laugh=True)
        merve(ctx, 780, 920, 0.9, t, look=(-0.6, 0), smile=-0.2)
        ctx.save(); ctx.translate(780, 920 - 150 * 0.9); ell(ctx, 60, -10, 40, 30); ctx.set_source_rgb(*rgb("#2b2420")); ctx.fill(); ctx.restore()
        vignette(ctx)
        pop_text(ctx, t, SEG[19], "SAÇI KISALDI!", 540, 420, 84, "#ffd23f")
        return
    flat_bg(ctx, t)
    fire = max(0, 1.4 - max(0, t - SEG[17]) * 0.5)
    hit = abs(math.sin(t * 12)) if t > SEG[17] else 0
    anlatan(ctx, 520, 880 - 20 * hit, 0.95, t, look=(0.5, -0.2), angry=1.0, smile=-0.2)
    arm(ctx, 620, 960, 690, 780 + 40 * hit, 0.95, "#1f1f22", "#f0c6a4")
    merve(ctx, 780, 900, 0.85, t, fire=fire, look=(-0.3, 0), smile=-0.6, wide=1.3)
    if hit > 0.8:
        text(ctx, "PAT!", 860, 640, 70, "#ffffff", INK, 8)
    vignette(ctx)
    if t < SEG[17]:
        pop_text(ctx, t, SEG[15], "BİR GÜÇ GELDİ!", 540, 420, 84, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[18], "SÖNDÜRDÜM!", 540, 420, 90, "#ffffff")


def s_kast(ctx, t, ep):           # Merve: canıma kastın mı var? — ağlıyor zırlıyor — saçmalama — şok etkisiyle normal değil mi? — mantıklı soru
    flat_bg(ctx, t)
    anlatan(ctx, 400, 880, 0.9, t, look=(0.5, 0), smile=0.2)
    merve(ctx, 760, 900, 0.85, t, look=(-0.6, 0), smile=-0.6, angry=0.8)
    for sg in (-1, 1):
        ph = (t * 2 + (0.5 if sg > 0 else 0)) % 1
        ell(ctx, 760 + sg * 30, 870 - 30 * 0.85 + ph * 80, 8, 12); ctx.set_source_rgba(0.4, 0.7, 1, 1 - ph); ctx.fill()
    vignette(ctx)
    if t < SEG[22]:
        bubble(ctx, 760, 430, 600, 170, tail_to=(760, 640))
        text(ctx, "CANIMA KASTIN MI VAR?!", 760, 445, 42, INK, None)
    elif t < SEG[24]:
        pop_text(ctx, t, SEG[22], "SAÇMALAMA!", 400, 430, 76, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[24], "BENCE MANTIKLI SORU!", 540, 430, 64, "#ffffff")


def s_final(ctx, t, ep):          # Yarım saat sonra ortamı yumuşattım, su verdim — Ya çok tatlısın — Ya inanılmaz ya
    if t < SEG[27]:
        flat_bg(ctx, t)
        anlatan(ctx, 420, 880, 0.9, t, look=(0.5, 0), smile=0.9)
        merve(ctx, 760, 900, 0.85, t, look=(-0.6, 0), smile=0.0)
        rrect(ctx, 560, 960, 50, 80, 8); ctx.set_source_rgba(0.7, 0.9, 1, 0.8); ctx.fill_preserve(); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(5); ctx.stroke()
        vignette(ctx)
        pop_text(ctx, t, SEG[26], "SU VERDİM, YUMUŞATTIM", 540, 480, 64, "#ffffff")
    else:
        studio(ctx, t, 1.0)
        host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=1.0, laugh=t > SEG[28])
        anlatan(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.9)
        vignette(ctx)
        pop_text(ctx, t, SEG[27], "ÇOK TATLISIN (!)", 540, 420, 80, "#ffd23f")
        if t > ep.end - 1.0:
            text(ctx, "Ev arkadaşına yaptığın en büyük kaza?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[3] - 0.05, s_cakmak), (SEG[12] - 0.05, s_alev), (SEG[15] - 0.05, s_sondur),
          (SEG[20] - 0.05, s_kast), (SEG[25] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
