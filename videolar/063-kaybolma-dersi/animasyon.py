import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

# Kaynak: TikTok @tuzbiberstandup 7685034955344317704 — "Anne Dayağı 🎤 İsa Çulun"
# src_cut.mp4 / tr_cut.json: kes.py ile kahkaha boşlukları kısaltılmış ses (41,7 sn)
D = "/tmp/claude-0/-home-claude-karikatur-reels/74684d85-e411-5ccc-a782-f0ccdc48abce/scratchpad/ep"
FIX = {"dövdüm": "dövdü"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 41.7, FIX)
HOOK = ("7 kardeşin en küçüğü…", "DAYAK SIRASI HEP ONDA!")
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
T = ep.wt

SIB = ["#4f8a8b", "#c8553d", "#33415c", "#d9a441", "#7c8f52", "#8c5a7a"]
KID = "#e0b040"


def kid(ctx, x, y, s, t, m=0.0, look=(0, 0), shirt=KID, cry=False, sit=False, bandage=False, **hk):
    """Küçük İsa: kısa gövde, iri kafa. y = boyun."""
    if not sit:
        legs(ctx, x, y + 300 * s, s, "#3c4a6b")
    body(ctx, x, y + 70 * s, s, shirt)
    if sit:
        for sg in (-1, 1):
            ctx.save(); ctx.translate(x, y + 300 * s); ctx.scale(s, s)
            rrect(ctx, -170 if sg < 0 else -20, -10, 190, 80, 34); fs(ctx, "#3c4a6b", 6)
            ell(ctx, sg * 175, 30, 36, 40); fs(ctx, "#2b2420", 5); ctx.restore()
    head(ctx, x, y - 50 * s, s * 1.3, PAL["skin"], m, look, hair="short", **hk)
    if bandage:
        ctx.save(); ctx.translate(x + 40 * s, y - 120 * s); ctx.scale(s, s); ctx.rotate(0.5)
        rrect(ctx, -50, -16, 100, 32, 8); fs(ctx, "#f6ecd6", 4)
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(3)
        ctx.move_to(-10, -16); ctx.line_to(-10, 16); ctx.move_to(10, -16); ctx.line_to(10, 16); ctx.stroke(); ctx.restore()
    if cry:
        for sg in (-1, 1):
            ph = (t * 2.2 + (sg + 1) * 0.3) % 1
            ell(ctx, x + sg * 50 * s * 1.3, y - 20 * s + ph * 90 * s, 9 * s, 14 * s)
            ctx.set_source_rgba(0.45, 0.7, 0.95, 1 - ph); ctx.fill()


def sibling(ctx, i, x, y, s, t, angry=0.6, look=(0.5, 0.2), slap=0.0):
    person(ctx, x, y, s, t, 0.0, look=look, shirt=SIB[i % 6], hair="short" if i % 2 == 0 else None,
           moustache=i in (0, 2), angry=angry, scarf="#b0574a" if i == 3 else None)
    if slap > 0:     # kaldırılmış el
        a = -1.2 + 1.4 * slap
        arm(ctx, x + 110 * s, y + 110 * s, x + 110 * s + math.cos(a) * 190 * s, y + 110 * s + math.sin(a) * 190 * s, s,
            sleeve=SIB[i % 6])


def terlik(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(rot)
    ell(ctx, 0, 0, 120, 52); fs(ctx, "#3b6fb0", 7)
    ctx.move_to(-30, -50); ctx.curve_to(-10, 10, 30, 10, 50, -48); ctx.set_source_rgb(*rgb("#d9a441")); ctx.set_line_width(22); ctx.stroke()
    ctx.restore()


def anne(ctx, x, y, s, t, m, raise_=1.0, angry=1.0):
    person(ctx, x, y, s, t, m, look=(-0.6, 0.2), shirt="#8c5a7a", scarf="#c74b6b", angry=angry)
    a = -2.2 + 0.4 * math.sin(t * 14) * raise_
    hx, hy = x - 120 * s + math.cos(a) * 200 * s, y + 100 * s + math.sin(a) * 200 * s
    arm(ctx, x - 110 * s, y + 110 * s, hx, hy, s, sleeve="#8c5a7a")
    terlik(ctx, hx - 10 * s, hy - 40 * s, 0.9 * s, -0.8 + 0.5 * math.sin(t * 14))


def isa(ctx, x, y, s, t, m, look=(0, 0), smile=0.6, helmet=False):
    """Bugünkü İsa: sakallı, kıvırcık, koyu gömlek."""
    legs(ctx, x, y + 300 * s, s, "#2b2b30")
    body(ctx, x, y + 70 * s, s, "#e9822f" if helmet else "#2f3640")
    if helmet:   # reflektörlü yelek şeritleri
        ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
        for yy in (110, 180):
            ctx.rectangle(-128, yy, 256, 18); ctx.set_source_rgb(*rgb("#f2f2d0")); ctx.fill()
        ctx.restore()
    head(ctx, x, y - 30 * s, s, "#e2a97f", m, look, beard=True, smile=smile)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s); ctx.set_source_rgb(*rgb("#1a1310"))
    for k in range(9):
        a = math.pi * (1.05 + k * 0.11); ell(ctx, math.cos(a) * 84, math.sin(a) * 92 - 16, 30, 30); ctx.fill()
    if helmet:
        ctx.move_to(-104, -40); ctx.curve_to(-104, -150, 104, -150, 104, -40); ctx.close_path(); fs(ctx, "#ffd23f", 6)
        ell(ctx, 0, -40, 122, 18); fs(ctx, "#e6b800", 6)
    ctx.restore()


def theodolite(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(14)
    for dx in (-110, 0, 110):
        ctx.move_to(0, 0); ctx.line_to(dx, 420); ctx.stroke()
    ctx.set_source_rgb(*rgb("#d9a441")); ctx.set_line_width(8)
    for dx in (-110, 0, 110):
        ctx.move_to(0, 0); ctx.line_to(dx, 420); ctx.stroke()
    rrect(ctx, -70, -110, 140, 110, 14); fs(ctx, "#ffd23f", 6)
    ctx.rotate(0.1 * math.sin(t * 1.5)); rrect(ctx, -30, -190, 60, 90, 10); fs(ctx, "#33415c", 5)
    ell(ctx, 0, -145, 16, 16); fs(ctx, "#9fd3ec", 3)
    ctx.restore()


def lineup(ctx, t, s0=1.0, x0=80, last=None):
    """7 kardeş boy sırasıyla; en sağdaki = en küçük."""
    for i in range(6):
        s = s0 * (0.95 - i * 0.05)
        x = x0 + i * 140 * s0
        sibling(ctx, i, x, 1080 - (0.95 - s) * 400 - 120 * s0 + 120, s * 0.82, t, angry=0.5, look=(0.6, 0.1))
    if last:
        last()


# ------------------------------------------------------------------ sahneler
def s_aile(ctx, t, ep):           # 7 kardeşlik, en küçük ben — şiddet hiyerarşi yöntemiyle
    room_bg(ctx, t)
    z = 1.18 - 0.18 * ease(min(1, t / 2.5))       # açılış zoom'u
    ctx.save(); ctx.translate(540, 1100); ctx.scale(z, z); ctx.translate(-540, -1100)
    lineup(ctx, t, last=lambda: kid(ctx, 930, 1060, 0.55, t, look=(-0.5, -0.2), wide=1.2, smile=-0.2))
    if t > T("küçük") - 0.1:
        ctx.set_source_rgb(*rgb(PAL["red"])); ctx.set_line_width(12)
        yb = 720 + 10 * math.sin(t * 8)
        ctx.move_to(930, yb); ctx.line_to(930, yb + 110); ctx.stroke()
        ctx.move_to(895, yb + 70); ctx.line_to(930, yb + 115); ctx.line_to(965, yb + 70); ctx.stroke()
        text(ctx, "BEN", 930, yb - 20, 56, "#ffd23f", INK, 8)
    ctx.restore()
    vignette(ctx)
    if t < T("Bizde"):
        pop_text(ctx, t, T("yedi"), "7 KARDEŞ!", 540, 520, 96, "#ffffff")
    else:
        pop_text(ctx, t, T("şiddet"), "ŞİDDET HİYERARŞİSİ", 540, 520, 76, "#ffd23f")


def s_maslow(ctx, t, ep):         # Maslow'un ihtiyaçlar hiyerarşisi — en alt kısımda ben
    bg_flat(ctx, PAL["cream"]); hatch(ctx, 0, 0, W, H, 0.06)
    cols = ["#7c8f52", "#4f8a8b", "#d9a441", "#c8553d", "#8c5a7a"]
    top, base = 420, 1380
    for k in range(5):
        y0 = top + k * (base - top) / 5; y1 = y0 + (base - top) / 5
        hw0 = 60 + k * 90; hw1 = 60 + (k + 1) * 90
        ctx.move_to(540 - hw0, y0); ctx.line_to(540 + hw0, y0); ctx.line_to(540 + hw1, y1); ctx.line_to(540 - hw1, y1); ctx.close_path()
        fs(ctx, cols[4 - k], 6)
    # kardeşler basamaklarda (küçük, kafaları görünür)
    for i in range(6):
        k = i // 2 + (1 if i > 1 else 0)
        sx = 540 + (-60 if i % 2 == 0 else 60) * (1 + k * 0.6)
        sibling(ctx, i, sx, top + k * 192 - 60, 0.34, t, angry=0.3, look=(0, 0.5))
    # en alt: ezilen İsa
    sq = 0.75 + 0.05 * math.sin(t * 10)
    ctx.save(); ctx.translate(540, 1370); ctx.scale(1.15, sq); ctx.translate(-540, -1370)
    kid(ctx, 540, 1180, 0.42, t, look=(0, -0.6), wide=1.3, smile=-0.6, sleepy=0.3)
    ctx.restore()
    if t > T("fizyolojik", SEG[1]) - 0.1:
        rrect(ctx, 210, 1420, 660, 70, 14); fs(ctx, "#fff4d6", 5)
        text(ctx, "FİZYOLOJİK İHTİYAÇLAR", 540, 1468, 40, INK, None)
    if t < T("En", SEG[1]):
        pop_text(ctx, t, SEG[1] + 0.2, "MASLOW PİRAMİDİ", 540, 300, 78, "#ffffff")
    else:
        pop_text(ctx, t, T("En", SEG[1]), "EN ALTTA: BEN!", 540, 300, 88, "#ffd23f")


def s_sira(ctx, t, ep):           # kendini gerçekleştirmek için önce beni dövmesi — skala
    room_bg(ctx, t)
    t0 = T("dövmesi", SEG[2]) - 0.3
    n = 0 if t < t0 else min(6, 1 + int((t - t0) / 0.55))
    shake = 8 * math.sin(t * 40) if t > t0 and (t - t0) % 0.55 < 0.15 else 0
    ctx.save(); ctx.translate(shake, 0)
    for i in range(6):
        x = 120 + i * 120
        active = i == 5 - (n - 1) % 6 if n else False
        sl = 0.0
        if n and (t - t0) % 0.55 < 0.3 and active:
            sl = 1 - ((t - t0) % 0.55) / 0.3
        sibling(ctx, 5 - i, x, 920, 0.6, t, angry=0.8, look=(0.6, 0.2), slap=sl)
    kid(ctx, 930, 1040, 0.55, t, look=(-0.6, 0), wide=1.2, smile=-0.6, cry=n > 0)
    if n:
        for a in range(3):
            aa = t * 5 + a * 2.1
            text(ctx, "*", 930 + math.cos(aa) * 90, 880 + math.sin(aa) * 30, 54, "#ffd23f", INK, 4)
    ctx.restore()
    vignette(ctx)
    rrect(ctx, 260, 330, 560, 90, 14); fs(ctx, "#33415c", 6)
    text(ctx, "DAYAK SIRASI", 540, 392, 52, "#ffd23f", None)
    if n:
        pop_text(ctx, t, t0, f"{n}/6", 540, 560, 120, "#ffffff")
    else:
        pop_text(ctx, t, SEG[2] + 0.4, "KENDİNİ GERÇEKLEŞTİRME", 540, 560, 56, "#ffffff")


def s_kayip(ctx, t, ep):          # küçükken kayboldum — buldular eve getirdiler
    tb = T("buldular", SEG[3])
    if t < tb:
        road_scene(ctx, t, 0.3, sign="???")
        kid(ctx, 540 + 60 * math.sin(t * 2), 1080, 0.6, t, look=(math.sin(t * 3), -0.2), wide=1.3, smile=-0.5, cry=True)
        for k in range(4):
            text(ctx, "?", 240 + k * 200, 800 + 30 * math.sin(t * 4 + k), 90, "#ffffff", INK, 8)
        vignette(ctx)
        pop_text(ctx, t, T("kayboldum", SEG[3]), "KAYBOLDU!", 540, 400, 110, PAL["red"])
    else:
        room_bg(ctx, t)
        p = min(1, (t - tb) / 1.0)
        sibling(ctx, 0, 1150 - 500 * ease(p), 900, 0.85, t, angry=0.2, look=(-0.4, 0.2))
        kid(ctx, 1000 - 500 * ease(p), 1060, 0.55, t, look=(0.2, 0), smile=0.2)
        vignette(ctx)
        if t < T("İşte", SEG[3]):
            pop_text(ctx, t, tb, "BULUNDU!", 540, 400, 100, "#ffd23f")
        else:
            pop_text(ctx, t, T("İşte", SEG[3]), "ODASINDA OTURUYOR…", 540, 400, 66, "#ffffff")


def s_salon(ctx, t, ep):          # odamda derken salonda yerde oturuyorum
    room_bg(ctx, t)
    ell(ctx, 540, 1265, 420, 90); fs(ctx, "#8c2f3a", 6)
    ell(ctx, 540, 1265, 330, 60); fs(ctx, "#d9a441", 4)
    ell(ctx, 540, 1265, 220, 36); fs(ctx, "#8c2f3a", 4)
    kid(ctx, 540, 1060, 0.6, t, look=(0.3, -0.1), sit=True, smile=0.1)
    # "ODAM" tabelası üstü çizilir → SALON
    ctx.save(); ctx.translate(540, 560); ctx.rotate(-0.05)
    rrect(ctx, -230, -70, 460, 140, 16); fs(ctx, "#fff4d6", 7)
    text(ctx, "ODAM", 0, 28, 84, INK, None)
    tc = T("salonda", SEG[4]) - 0.1
    if t > tc:
        k = min(1, (t - tc) / 0.3)
        ctx.set_source_rgb(*rgb(PAL["red"])); ctx.set_line_width(16)
        ctx.move_to(-200, 10); ctx.line_to(-200 + 400 * k, 0); ctx.stroke()
    ctx.restore()
    vignette(ctx)
    if t > tc:
        pop_text(ctx, t, tc + 0.2, "SALONDA YER!", 600, 740, 80, "#ffd23f", 0.05)


def s_anne(ctx, t, ep):           # annem birden gelip niye kayboluyorsun diye beni dövdü
    tg = T("niye", SEG[5])
    sh = 10 * math.sin(t * 45) if t > T("dövdü", SEG[5]) else 0
    ctx.save(); ctx.translate(sh, 0)
    room_bg(ctx, t)
    # kapı
    rrect(ctx, 700, 480, 300, 780, 10); fs(ctx, "#5a3d2b", 8)
    kid(ctx, 330, 1060, 0.6, t, look=(0.7, 0), sit=True, wide=1.4, smile=-0.4)
    p = min(1, (t - SEG[5]) / 0.6)
    anne(ctx, 1150 - 330 * back_out(p), 880, 0.9, t, ep.M(t) if t > tg - 0.1 else 0.0)
    if t > T("dövdü", SEG[5]):
        for k in range(3):
            ph = (t * 1.8 + k / 3) % 1
            terlik(ctx, 700 - ph * 380, 700 + ph * 260 + 40 * k, 0.6, t * 12 + k)
    ctx.restore()
    vignette(ctx)
    if t < tg:
        pop_text(ctx, t, T("annem", SEG[5]), "ANNE GELDİ!", 540, 380, 96, PAL["red"])
    else:
        bubble(ctx, 540, 360, 820, 150, (760, 520))
        text(ctx, "NİYE KAYBOLUYORSUN?!", 540, 380, 56, PAL["red"], None)


def s_soru(ctx, t, ep):           # kaybolmak benim elimde değil ki — kaybolma kaybolma — bir daha hiç kaybolmadım
    tk = T("Böyle", SEG[6]); th = T("bir", tk)
    room_bg(ctx, t)
    if t < tk:
        kid(ctx, 540, 1040, 0.7, t, look=(0, -0.3), bandage=True, wide=1.3, smile=-0.3)
        for k in range(3):
            text(ctx, "?", 300 + k * 240, 720 + 25 * math.sin(t * 5 + k), 110, "#ffd23f", INK, 9)
        vignette(ctx)
        pop_text(ctx, t, T("elimde", SEG[6]), "ELİMDE Mİ?!", 540, 420, 100, "#ffffff")
    elif t < th:
        kid(ctx, 540, 1040, 0.7, t, look=(0, -0.6), bandage=True, wide=1.4, smile=-0.7, cry=True)
        for k in range(6):
            ph = (t * 1.3 + k / 6) % 1
            terlik(ctx, 120 + k * 170, -60 + ph * 900, 0.55, t * 6 + k)
        vignette(ctx)
        pop_text(ctx, t, tk, "KAYBOLMA! KAYBOLMA!", 540, 420, 70, PAL["red"])
    else:
        kid(ctx, 540, 1040, 0.7, t, look=(0.4, 0), bandage=True, smile=0.4)
        # pusula
        ctx.save(); ctx.translate(820, 720); ell(ctx, 0, 0, 90, 90); fs(ctx, "#fff4d6", 7)
        ctx.rotate(0.3 * math.sin(t * 6)); ctx.move_to(0, -70); ctx.line_to(18, 0); ctx.line_to(0, 70); ctx.line_to(-18, 0); ctx.close_path()
        fs(ctx, PAL["red"], 3); ctx.restore()
        vignette(ctx)
        pop_text(ctx, t, th, "BİR DAHA HİÇ", 540, 380, 84, "#ffffff")
        pop_text(ctx, t, th + 0.5, "KAYBOLMADI ✓", 540, 490, 84, "#ffd23f")


def s_final(ctx, t, ep):          # şu anda harita mühendisiyim — kaybolmamanın okulunu okudum
    room_bg(ctx, t)
    lineup(ctx, t, s0=0.85, x0=60)
    theodolite(ctx, 330, 1000, 0.9, t)
    isa(ctx, 800, 880, 0.95, t, ep.M(t), look=(-0.4, 0), smile=0.8, helmet=True)
    vignette(ctx)
    th = T("harita", SEG[7])
    if t < T("Kaybolmamanın", SEG[7]):
        pop_text(ctx, t, th, "HARİTA MÜHENDİSİ!", 540, 420, 86, "#ffd23f")
    else:
        ctx.save(); ctx.translate(540, 470); ctx.rotate(-0.06)
        u = back_out(min(1, (t - T("Kaybolmamanın", SEG[7])) / 0.3))
        ctx.scale(u, u)
        rrect(ctx, -380, -110, 760, 220, 18); fs(ctx, "#fff4d6", 8)
        text(ctx, "DİPLOMA", 0, -40, 48, PAL["red"], None)
        text(ctx, "KAYBOLMAMA BÖLÜMÜ", 0, 40, 52, INK, None)
        ctx.restore()
    if t > ep.end - 1.6:
        text(ctx, "Sizde dayak sırası kimdeydi?", 540, 1690, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_aile), (SEG[1] - 0.05, s_maslow), (SEG[2] - 0.05, s_sira), (SEG[3] - 0.05, s_kayip),
          (SEG[4] - 0.05, s_salon), (SEG[5] - 0.05, s_anne), (SEG[6] - 0.05, s_soru), (SEG[7] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
