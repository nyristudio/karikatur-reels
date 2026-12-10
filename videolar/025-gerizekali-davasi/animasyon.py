import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7487234264245865736"
FIX = {"boğulan": "", "aladım": "", "puladım": "parlattım", "araçta": "araçta", "hikayedir": "hikayeydi"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 43.0, FIX)
HOOK = ("Arabasını satmak istedi…", "BABASI 'GERİZEKALI' DAVASI AÇTI!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
HOST = {9, 11, 12, 13}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "N") for i, s in enumerate(segs)]
SEG = [s["w"][0][0] for s in segs]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MN = lambda t: ep.M(t) if who(t) == "N" else 0.0


def son(ctx, x, y, s, t, m=None, **k):
    """Anlatan genç: siyah ceket, beyaz tişört, yanları kısa saç."""
    k.setdefault("shirt", "#1f1f22")
    legs(ctx, x, y + 300 * s, s, "#33415c")
    body(ctx, x, y + 70 * s, s, k.pop("shirt"))
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.move_to(-40, 0); ctx.line_to(0, 120); ctx.line_to(40, 0); ctx.close_path(); fs(ctx, "#f4f1ea", 4)
    ctx.restore()
    head(ctx, x, y - 30 * s, s, "#d9a07a", MN(t) if m is None else m, k.pop("look", (0, 0)), hair="short", **k)


def dad(ctx, x, y, s, t, m=0.0, look=(0, 0), angry=0.0, smile=0.0, point=False, keys=False):
    legs(ctx, x, y + 300 * s, s, "#4a3f35")
    body(ctx, x, y + 70 * s, s, "#7a6a55")
    head(ctx, x, y - 30 * s, s, "#d9976b", m, look, hair="bald", moustache=True, angry=angry, smile=smile)
    if point:
        arm(ctx, x + 110 * s, y + 100 * s, x + 270 * s, y + 40 * s, s, "#7a6a55", "#d9976b")
    if keys:
        arm(ctx, x + 110 * s, y + 100 * s, x + 240 * s, y + 140 * s, s, "#7a6a55", "#d9976b")
        ctx.save(); ctx.translate(x + 270 * s, y + 150 * s); ctx.rotate(math.sin(t * 6) * 0.3)
        ell(ctx, 0, 0, 18 * s, 18 * s); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(5); ctx.stroke()
        rrect(ctx, -6 * s, 14 * s, 12 * s, 50 * s, 3); fs(ctx, "#d9a441", 3); ctx.restore()


def car(ctx, x, y, s, t, col="#c8553d", bubbles=False, sign=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -330, -170, 660, 150, 40); fs(ctx, col, 7)
    ctx.move_to(-200, -170); ctx.curve_to(-160, -300, 140, -300, 200, -170); ctx.close_path(); fs(ctx, col, 7)
    ctx.move_to(-170, -175); ctx.curve_to(-140, -270, -10, -270, -10, -175); ctx.close_path(); fs(ctx, "#9fc7d6", 5)
    ctx.move_to(10, -175); ctx.line_to(10, -265); ctx.curve_to(120, -265, 160, -220, 175, -175); ctx.close_path(); fs(ctx, "#9fc7d6", 5)
    for wx in (-200, 200):
        ell(ctx, wx, -20, 70, 70); fs(ctx, "#222222", 7); ell(ctx, wx, -20, 28, 28); fs(ctx, "#bdb6a8", 4)
    ell(ctx, 310, -120, 20, 16); fs(ctx, "#ffe08a", 4)
    if sign:
        ctx.save(); ctx.translate(-80, -215); ctx.rotate(-0.05)
        rrect(ctx, -70, -34, 140, 68, 6); fs(ctx, "#ffd23f", 4); text(ctx, sign, 0, 12, 30, PAL["red"], None); ctx.restore()
    ctx.restore()
    if bubbles:
        for k in range(14):
            ph = (t * 0.6 + k * 0.071) % 1
            bx = x + (-300 + (k * 53) % 600) * s; by = y - 100 * s - ph * 300 * s
            ell(ctx, bx, by, 18 * s, 18 * s); ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - ph)); ctx.fill_preserve()
            ctx.set_source_rgba(0.3, 0.5, 0.7, 0.6 * (1 - ph)); ctx.set_line_width(2); ctx.stroke()


def doctor(ctx, x, y, s, t, stamp=False, smile=0.3):
    legs(ctx, x, y + 300 * s, s, "#3c4a5c")
    body(ctx, x, y + 70 * s, s, "#f7f7f2")
    i = int(x) // 100
    head(ctx, x, y - 30 * s, s, ["#e2a97f", "#f1c7a6", "#c98f6a"][i % 3], 0.0, (0, 0), hair=["bald", "short"][i % 2], moustache=i % 2 == 0, beard=i % 3 == 1, smile=smile)
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(4); ctx.move_to(-60, 60); ctx.curve_to(-90, 140, -20, 170, -10, 110); ctx.stroke()
    ctx.restore()


def hospital_bg(ctx, t):
    bg_flat(ctx, "#cfe0d8")
    rrect(ctx, 210, 160, 660, 130, 14); fs(ctx, "#4a7bd1", 6)
    text(ctx, "DEVLET HASTANESİ", 540, 248, 56, "#ffffff", None)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#9fb0a8")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def court_bg(ctx, t, sign="ADLİYE"):
    bg_flat(ctx, "#7a5a3a")
    for k in range(0, W, 120):
        ctx.rectangle(k, 0, 60, 1250); ctx.set_source_rgba(0.35, 0.22, 0.12, 0.4); ctx.fill()
    rrect(ctx, 290, 170, 500, 120, 14); fs(ctx, PAL["cream"], 6)
    text(ctx, sign, 540, 252, 58, PAL["navy"], None)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#4a3424")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.06)


def certificate(ctx, x, y, s, t, t0, title, stamp, stamp_t, stamp_col="#c8553d"):
    u = back_out(min(1, max(0, (t - t0) / 0.3)))
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * u, s * u); ctx.rotate(-0.04)
    rrect(ctx, -300, -200, 600, 400, 14); fs(ctx, PAL["cream"], 7)
    rrect(ctx, -280, -180, 560, 360, 8); ctx.set_source_rgb(*rgb(PAL["mustard"])); ctx.set_line_width(5); ctx.stroke()
    text(ctx, title, 0, -100, 40, PAL["navy"], None)
    for k in range(3):
        ctx.rectangle(-220, -40 + k * 40, 440 - k * 80, 10); ctx.set_source_rgba(0.3, 0.3, 0.4, 0.5); ctx.fill()
    if t > stamp_t:
        k = back_out(min(1, (t - stamp_t) / 0.25))
        ctx.save(); ctx.translate(120, 110); ctx.rotate(-0.25); ctx.scale(2 - k, 2 - k)
        rrect(ctx, -170, -48, 340, 96, 12); ctx.set_source_rgb(*rgb(stamp_col)); ctx.set_line_width(9); ctx.stroke()
        text(ctx, stamp, 0, 16, 44, stamp_col, None); ctx.restore()
    ctx.restore()


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):          # Devlet hastanesine gittim, 15 doktora gerizekalı olmadığımı kanıtladım
    hospital_bg(ctx, t)
    for i in range(4):
        doctor(ctx, 130 + i * 270 + (60 if i > 1 else 0), 860, 0.75, t, smile=0.2)
    son(ctx, 540, 900, 1.0, t, look=(0, 0), smile=0.6)
    vignette(ctx)
    if t > 3.0:
        pop_text(ctx, t, 3.0, "15 DOKTOR ONAYLI!", 540, 480, 84, "#ffd23f")


def s_araba(ctx, t, ep):          # Babam 2019'da araba almıştı — satmak istedim — babam izin vermedi
    tn = SEG[3]
    bg_flat(ctx, "#e9c99a"); hatch(ctx, 0, 0, W, H, 0.05)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb(PAL["road"])); ctx.fill()
    car(ctx, 540, 1320, 1.0, t, sign="SATILIK" if SEG[2] < t else None)
    dad(ctx, 230, 830, 0.85, t, 0.0, look=(0.6, 0), angry=1.0 if t > tn else 0.0, smile=-0.5 if t > tn else 0.6, keys=t < SEG[2])
    son(ctx, 850, 830, 0.85, t, look=(-0.6, 0), smile=0.8 if t < tn else -0.3)
    vignette(ctx)
    if t < SEG[2]:
        pop_text(ctx, t, SEG[1], "2019: BABAMIN ARABASI", 540, 420, 70, "#ffffff")
    elif t < tn:
        pop_text(ctx, t, SEG[2], "SATACAĞIM!", 540, 420, 90, "#ffd23f")
    else:
        pop_text(ctx, t, tn, "BABA: OLMAZ!", 540, 420, 90, "#e8433f")


def s_yika(ctx, t, ep):           # Ben de arabayı yıkadım, parlattım — ilana koydum, alıcıyla anlaştım
    bg_flat(ctx, "#bfd8d2"); hatch(ctx, 0, 0, W, H, 0.05)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb(PAL["road"])); ctx.fill()
    ti = T("İlanı", default=12.7)
    car(ctx, 540, 1320, 1.0, t, bubbles=t < ti, sign="SATILIK")
    son(ctx, 230, 830, 0.85, t, look=(0.6, 0), smile=0.9)
    if t > ti:
        person(ctx, 860, 830, 0.85, t, 0.0, look=(-0.6, 0), shirt="#33415c", hair="short", moustache=True, smile=0.7)
        if t > T("anlaştım", default=14.0):
            ell(ctx, 545, 980, 40, 32); fs(ctx, "#d9a07a", 5)
            pop_text(ctx, t, T("anlaştım", default=14.0), "ANLAŞTIK!", 540, 420, 80, "#ffd23f")
        else:
            pop_text(ctx, t, ti, "İLANA KOYDUM", 540, 420, 80, "#ffffff")
    else:
        for k in range(6):
            a = t * 5 + k
            text(ctx, "✦", 540 + math.cos(a) * 320, 1050 + math.sin(a) * 120, 40, "#ffffff", None)
        pop_text(ctx, t, SEG[4], "PIRIL PIRIL!", 540, 420, 90, "#ffffff")
    vignette(ctx)


def s_noter(ctx, t, ep):          # Notere gittik — aracın üstünde satılamaz koymuş mahkeme
    court_bg(ctx, t, "NOTER")
    rrect(ctx, 60, 1100, 960, 90, 10); fs(ctx, "#6b4a2b", 7)
    person(ctx, 300, 850, 0.9, t, 0.0, look=(0.5, 0), shirt="#4f8a8b", hair="short", smile=0.0)
    son(ctx, 760, 870, 0.9, t, look=(-0.5, 0), smile=0.6 if t < T("satılamaz", default=16.5) else -0.5, wide=1.0 if t < T("satılamaz", default=16.5) else 1.4)
    vignette(ctx)
    ts = T("satılamaz", default=16.5)
    if t > ts:
        u = back_out(min(1, (t - ts) / 0.25))
        ctx.save(); ctx.translate(540, 520); ctx.rotate(-0.12); ctx.scale(u, u)
        rrect(ctx, -380, -90, 760, 180, 16); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
        rrect(ctx, -380, -90, 760, 180, 16); ctx.set_source_rgb(*rgb(PAL["red"])); ctx.set_line_width(12); ctx.stroke()
        text(ctx, "SATILAMAZ!", 0, 30, 100, PAL["red"], None); ctx.restore()


def s_dava(ctx, t, ep):           # Babam aracı satmayayım diye gerizekalı diye dava açmış — o yüzden satılamaz var
    court_bg(ctx, t, "MAHKEME")
    rrect(ctx, 290, 560, 500, 200, 14); fs(ctx, "#5a3a22", 7)        # kürsü
    head(ctx, 540, 470, 0.7, "#e2a97f", 0.0, (0, 0.3), hair="bald", smile=-0.3)
    ctx.save(); ctx.translate(540, 560); ctx.scale(0.7, 0.7); body(ctx, 0, 0, 1, "#1f1f22"); ctx.restore()
    rrect(ctx, 290, 600, 500, 160, 14); fs(ctx, "#5a3a22", 7)
    tg = T("gerizekalı", after=19.0, default=21.0)
    if t > tg:   # tokmak
        a = -0.6 + 0.6 * abs(math.sin((t - tg) * 10)) if t < tg + 0.8 else 0
        ctx.save(); ctx.translate(700, 600); ctx.rotate(a); rrect(ctx, -10, -120, 20, 120, 6); fs(ctx, "#8a5a2b", 4)
        rrect(ctx, -50, -150, 100, 50, 12); fs(ctx, "#8a5a2b", 5); ctx.restore()
    dad(ctx, 230, 1000, 0.75, t, 0.0, look=(0.6, 0), angry=1.0, point=True)
    son(ctx, 840, 1000, 0.75, t, look=(-0.6, 0), smile=-0.4, wide=1.4)
    vignette(ctx)
    if t > tg:
        pop_text(ctx, t, tg, "DAVA: OĞLUM GERİZEKALI!", 540, 860, 62, "#e8433f")
    else:
        pop_text(ctx, t, SEG[7], "BABAM DAVA AÇMIŞ!", 540, 860, 74, "#ffffff")


def s_tasdik(ctx, t, ep):         # Oha yani sen kanunen, hukuken, tasdikli gerizekalısın
    studio(ctx, t, 1.0)
    host(ctx, 300, 900, 0.95, t, MH(t), look=(0.6, 0), smile=0.9)
    son(ctx, 780, 920, 0.9, t, m=0.0, look=(-0.6, 0), smile=0.7)
    certificate(ctx, 540, 450, 0.9, t, SEG[9] + 0.3, "RESMİ BELGE", "TASDİKLİ", T("tasdikli", default=28.0))
    vignette(ctx)


def s_kanit(ctx, t, ep):          # Devlet hastanesine gittim, 15 doktora gerizekalı olmadığımı kanıtladım
    hospital_bg(ctx, t)
    n = min(15, int((t - SEG[10]) * 4) + 1)
    for i in range(4):
        doctor(ctx, 130 + i * 270 + (60 if i > 1 else 0), 860, 0.75, t, smile=0.6)
    son(ctx, 540, 900, 1.0, t, smile=1.0)
    certificate(ctx, 540, 430, 0.8, t, SEG[10], "SAĞLIK RAPORU", "GERİZEKALI DEĞİL", T("kanıtladım", after=33.0, default=34.0), "#34a853")
    rrect(ctx, 760, 620, 260, 90, 20); fs(ctx, INK, 4, "#ffd23f")
    text(ctx, f"{n}/15 ✓", 890, 680, 46, "#ffd23f", None)
    vignette(ctx)


def s_carpi(ctx, t, ep):          # Çok güzel hikayeydi, 1,5 çarpı — yarımşar 3 kişiye paylaştır — ya da zekan yetmeyeceği için…
    studio(ctx, t, 1.0 if t > SEG[13] + 0.8 else 0.3)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.9, laugh=t > ep.end - 1.2)
    son(ctx, 790, 920, 0.9, t, m=0.0, look=(-0.6, 0), smile=0.8 if t < SEG[13] else -0.2, wide=1.0 if t < SEG[13] else 1.3)
    ty = SEG[12]
    if t < ty:
        u = back_out(min(1, (t - T("1,5", default=36.8)) / 0.3)) if t > T("1,5", default=36.8) else 0
        u = max(u, 0.01)
        ctx.save(); ctx.translate(540, 470); ctx.scale(u, u)
        rrect(ctx, -200, -120, 400, 240, 30); fs(ctx, "#ffd23f", 7); text(ctx, "1,5 ✕", 0, 30, 110, INK, None); ctx.restore()
    else:
        for i in range(3):
            k = min(1, (t - ty) / 0.5)
            ctx.save(); ctx.translate(540 + (i - 1) * 300 * k, 470)
            rrect(ctx, -120, -90, 240, 180, 24); fs(ctx, "#ffd23f", 6); text(ctx, "0,5 ✕", 0, 24, 66, INK, None); ctx.restore()
        if t > SEG[13]:
            pop_text(ctx, t, SEG[13], "ZEKAN YETMEZ AMA…", 540, 680, 74, "#ffffff")
    vignette(ctx)
    if t > ep.end - 1.6:
        text(ctx, "Baban seni hiç mahkemeye verdi mi?", 540, 1700, 38, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[1] - 0.05, s_araba), (SEG[4] - 0.05, s_yika), (SEG[6] - 0.05, s_noter),
          (SEG[7] - 0.05, s_dava), (SEG[9] - 0.05, s_tasdik), (SEG[10] - 0.05, s_kanit), (SEG[11] - 0.05, s_carpi)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
