import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7471413300304071957"
FIX = {"Güçlü": "", "bağımsız": "", "ayakları": "", "üzerine": "", "duran": "", "Oğruyu": "Uğuru"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 39.25, FIX)
HOOK = ("Düğüne 3 gün kala ayrıldı.", "SEBEP: ARABANIN ÖN KOLTUĞU!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
HOST = {1, 3, 5, 8, 11, 13, 14, 15}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "B") for i, s in enumerate(segs)]
SEG = [s["w"][0][0] for s in segs]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MB = lambda t: ep.M(t) if who(t) == "B" else 0.0


def beyza(ctx, x, y, s, t, m=None, look=(0, 0), smile=0.4, angry=0.0, wide=1.0, plan=False):
    legs(ctx, x, y + 300 * s, s, "#26262b", shoes="#1b1b1b")
    body(ctx, x, y + 70 * s, s, "#232326")
    head(ctx, x, y - 30 * s, s, "#efc3a0", MB(t) if m is None else m, look, scarf="#a8823a", smile=smile, angry=angry, wide=wide, blush=True)
    if plan:
        ctx.save(); ctx.translate(x + 150 * s, y + 160 * s); ctx.scale(s, s); ctx.rotate(0.1)
        rrect(ctx, -90, -120, 180, 240, 8); fs(ctx, "#3a6ea5", 5)
        ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(4)
        ctx.rectangle(-60, -90, 120, 80); ctx.stroke(); ctx.rectangle(-60, 0, 60, 80); ctx.stroke(); ctx.rectangle(10, 0, 50, 80); ctx.stroke()
        ctx.restore()


def ex(ctx, x, y, s, t, **k):
    k.setdefault("shirt", "#4f8a8b")
    groom(ctx, x, y, s, t, 0.0, **k)


def abla(ctx, x, y, s, t, **k):
    k.setdefault("shirt", "#c2477a"); k.setdefault("hair", "#6b4426"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, 0.0, **k)


def mil(ctx, x, y, s, t, lift=0.0, **k):
    """Kaynana: gri topuz, hırka."""
    k.setdefault("shirt", "#7d5fa8"); k.setdefault("hair", "#9a9a9a"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, 0.0, **k)
    ell(ctx, x, y - 150 * s, 50 * s, 40 * s); ctx.set_source_rgb(*rgb("#9a9a9a")); ctx.fill()


def car_inside(ctx, t, front=None):
    """Arabanın yandan görünüşü; ön koltukta biri."""
    bg_flat(ctx, "#e9c99a"); hatch(ctx, 0, 0, W, H, 0.05)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb(PAL["road"])); ctx.fill()
    ctx.save(); ctx.translate(540, 1250)
    rrect(ctx, -480, -420, 960, 380, 60); fs(ctx, "#c8553d", 8)
    ctx.move_to(-330, -420); ctx.curve_to(-280, -640, 260, -640, 330, -420); ctx.close_path(); fs(ctx, "#c8553d", 8)
    for x0, x1 in ((-300, -20), (20, 300)):
        ctx.move_to(x0, -425); ctx.line_to(x0 + 30, -590); ctx.line_to(x1 - 30, -590); ctx.line_to(x1, -425); ctx.close_path(); fs(ctx, "#bfe0e6", 6)
    for wx in (-300, 300):
        ell(ctx, wx, -40, 100, 100); fs(ctx, "#222222", 8); ell(ctx, wx, -40, 40, 40); fs(ctx, "#bdb6a8", 4)
    ctx.restore()


def car_front(ctx):
    ctx.save(); ctx.translate(540, 1250)
    rrect(ctx, -480, -420, 960, 380, 60); fs(ctx, "#c8553d", 8)
    rrect(ctx, 60, -400, 280, 110, 20); fs(ctx, PAL["cream"], 5)
    text(ctx, "ÖN KOLTUK", 200, -330, 40, PAL["red"], None)
    for wx in (-300, 300):
        ell(ctx, wx, -40, 100, 100); fs(ctx, "#222222", 8); ell(ctx, wx, -40, 40, 40); fs(ctx, "#bdb6a8", 4)
    ctx.restore()


def room(ctx, t):
    room_bg(ctx, t)


def sofa(ctx, x, y, s, col="#6a4c93"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -220, -60, 440, 160, 40); fs(ctx, col, 7); rrect(ctx, -200, -160, 400, 120, 40); fs(ctx, col, 6)
    ctx.restore()


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):          # Arabada öne binebilir miyim dedim diye düğüne 3 gün kala ayrıldık
    car_inside(ctx, t)
    beyza(ctx, 770, 760, 0.6, t, look=(0, 0), smile=0.5)
    ex(ctx, 330, 760, 0.6, t, look=(0.6, 0), smile=0.3)
    car_front(ctx)
    vignette(ctx)
    if t > 3.0:
        pop_text(ctx, t, 3.0, "DÜĞÜNE 3 GÜN KALA!", 540, 470, 80, "#e8433f")


def s_abla(ctx, t, ep):           # Niye? — Ablası binecekmiş
    car_inside(ctx, t)
    ex(ctx, 330, 760, 0.6, t, look=(0.6, 0), smile=0.5)
    abla(ctx, 770, 760, 0.6, t, look=(-0.4, 0), smile=0.9)
    car_front(ctx)
    beyza(ctx, 960, 1000, 0.8, t, look=(-0.6, -0.2), angry=1.0, smile=-0.5)
    vignette(ctx)
    if t > SEG[2]:
        pop_text(ctx, t, SEG[2], "ÖNE ABLASI BİNECEKMİŞ!", 540, 400, 64, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[1], "NİYE?", 540, 400, 100, "#ffffff")


def s_ayrildim(ctx, t, ep):       # Sen mi ayrıldın o mu? — Ben ayrıldım. — Arkadaşlar 9 yaşında mısınız
    t9 = SEG[5]
    studio(ctx, t, 1.0 if t > t9 else 0.3)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.8, laugh=t > t9 + 1.6)
    beyza(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.9)
    vignette(ctx)
    if t < SEG[4]:
        pop_text(ctx, t, SEG[3], "KİM AYRILDI?", 540, 440, 84, "#ffffff")
    elif t < t9:
        pop_text(ctx, t, SEG[4], "BEN AYRILDIM!", 540, 440, 90, "#ffd23f")
        u = min(1, (t - SEG[4]) / 0.7)
        ell(ctx, 900 + 200 * u, 700 - 300 * u + 400 * u * u, 26, 26); ctx.set_source_rgb(*rgb("#e3c34a")); ctx.set_line_width(10); ctx.stroke()
    else:
        pop_text(ctx, t, t9, "9 YAŞINDA MISINIZ?!", 540, 440, 76, "#ffffff")


def s_program(ctx, t, ep):        # 2,5 yıl geçti — bir programa çıkıp anlatacağım, bütün Türkiye duyacak
    tp = SEG[7]
    if t < tp:
        room(ctx, t)
        beyza(ctx, 540, 880, 1.0, t, look=(0.3, -0.4), smile=0.2)
        ctx.save(); ctx.translate(820, 640)
        rrect(ctx, -170, -200, 340, 400, 20); fs(ctx, "#ffffff", 6)
        ctx.rectangle(-170, -200, 340, 90); ctx.set_source_rgb(*rgb(PAL["red"])); ctx.fill()
        n = min(30, int((t - SEG[6]) * 9))
        text(ctx, f"{n} AY", 0, 60, 100, INK, None); ctx.restore()
        pop_text(ctx, t, SEG[6], "2,5 YIL GEÇTİ…", 540, 1200, 80, "#ffffff")
    else:
        bg_burst(ctx, "#f6c3b5", "#c8553d")
        beyza(ctx, 540, 880, 1.1, t, look=(0, 0), smile=1.0)
        for k in range(3):   # megafon ses dalgaları
            ph = (t * 1.5 + k / 3) % 1
            ctx.set_source_rgba(1, 1, 1, 1 - ph); ctx.set_line_width(10)
            ctx.arc(540, 720, 200 + 300 * ph, -2.5, -0.6); ctx.stroke()
        pop_text(ctx, t, tp + 0.4, "BÜTÜN TÜRKİYE DUYACAK!", 540, 380, 66, "#ffd23f")
    vignette(ctx)


def s_kaynana(ctx, t, ep):        # Başka kavga? — Annesi evin bütün koltuklarını, halılarını, perdelerini değiştiriyordu
    room(ctx, t)
    tk = T("koltuklarını", default=22.5); th = T("halılarını", default=23.4); tpe = T("perdelerinin", default=24.3)
    for x, col in ((150, "#c8553d"), (930, "#c8553d")):   # perdeler
        ox = 60 * math.sin(t * 6) if t > tpe else 0
        ctx.rectangle(x - 90 + ox, 80, 180, 1150); ctx.set_source_rgba(*rgb(col), 0.85); ctx.fill()
    sx = 540 + (260 * math.sin((t - tk) * 3) if t > tk else 0)
    sofa(ctx, sx, 1180, 1.0)
    if t > th:
        ctx.save(); ctx.translate(540, 1330); ctx.rotate(0.3 * math.sin((t - th) * 4))
        rrect(ctx, -400, -60, 800, 120, 10); fs(ctx, "#a8553e", 6); ctx.restore()
    mil(ctx, sx - 300 if t > tk else 300, 880, 0.85, t, look=(0.6, 0), smile=0.6)
    vignette(ctx)
    if t < tk:
        pop_text(ctx, t, SEG[8], "BAŞKA KAVGA?", 540, 560, 84, "#ffffff")
    else:
        lab = "KOLTUKLAR!" if t < th else ("HALILAR!" if t < tpe else "PERDELER!")
        pop_text(ctx, t, tk if t < th else (th if t < tpe else tpe), lab, 540, 560, 90, "#ffd23f")


def s_nokta(ctx, t, ep):          # En son bu araba olayı son nokta oldu
    car_inside(ctx, t)
    abla(ctx, 770, 760, 0.6, t, look=(-0.4, 0), smile=0.9)
    ex(ctx, 330, 760, 0.6, t, look=(0.6, 0), smile=0.3)
    car_front(ctx)
    vignette(ctx)
    u = back_out(min(1, max(0, (t - T("nokta", default=28.0)) / 0.3)))
    if u > 0:
        ell(ctx, 540, 450, 120 * u, 120 * u); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
        pop_text(ctx, t, T("nokta", default=28.0), "SON NOKTA", 540, 640, 84, "#ffffff")


def s_mimar(ctx, t, ep):          # Ne iş yapıyorsun? — İç mimarım — kaynanan yerlerini değiştirsin bekliyorum — eski kaynanan pardon
    studio(ctx, t, 0.8 if t > SEG[14] else 0.2)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.9)
    beyza(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.7, plan=t > SEG[12])
    vignette(ctx)
    if t < SEG[14]:
        pop_text(ctx, t, SEG[12], "İÇ MİMAR!", 540, 440, 96, "#ffd23f")
    elif t < SEG[15]:
        pop_text(ctx, t, SEG[14] + 0.3, "KAYNANA YERLERİ DEĞİŞTİRSİN", 540, 440, 58, "#ffffff")
    else:
        pop_text(ctx, t, SEG[15], "ESKİ KAYNANA, PARDON!", 540, 440, 66, "#ffd23f")


def s_final(ctx, t, ep):          # Değiştirir kesin değiştirir — uğuru olmaz der — bir de ben mimarım
    room(ctx, t)
    sofa(ctx, 600 + 200 * math.sin(t * 3), 1180, 0.9)
    mil(ctx, 330 + 200 * math.sin(t * 3), 880, 0.8, t, look=(0.6, 0), smile=0.7)
    beyza(ctx, 860, 900, 0.9, t, look=(-0.6, 0), angry=0.9, smile=-0.4, plan=True)
    vignette(ctx)
    if t < SEG[17]:
        pop_text(ctx, t, SEG[16], "KESİN DEĞİŞTİRİR!", 540, 560, 80, "#ffffff")
    elif t < SEG[18]:
        pop_text(ctx, t, SEG[17], "\"UĞURU OLMAZ\"", 540, 560, 84, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[18], "BİR DE BEN MİMARIM!", 540, 560, 66, "#e8433f")
    if t > ep.end - 1.0:
        text(ctx, "Sen olsan ayrılır mıydın?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[1] - 0.05, s_abla), (SEG[3] - 0.05, s_ayrildim), (SEG[6] - 0.05, s_program),
          (SEG[8] - 0.05, s_kaynana), (SEG[10] - 0.05, s_nokta), (SEG[11] - 0.05, s_mimar), (SEG[16] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
