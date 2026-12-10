import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7482539860335562000"
FIX = {"sup": "suyun", "arasında": "başında", "göz": "", "olmayıp": "bekleyip", "hollasın": "yıkasın", "anımı": "anımı"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 36.95, FIX)
HOOK = ("Otelde sıcak su yok…", "ESNAFIN ÇÖZÜMÜNE BAK!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
HOST = set(range(9, 17))
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "N") for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MN = lambda t: ep.M(t) if who(t) == "N" else 0.0


def kiz(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#f1f1ee"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, MN(t) if m is None else m, **k)


def arkadas(ctx, x, y, s, t, **k):
    k.setdefault("shirt", "#5d7fa3"); k.setdefault("hair", "#7a4a26"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, 0.0, **k)


def esnaf(ctx, x, y, s, t, m=0.0, **k):
    k.setdefault("shirt", "#7a5c3a")
    groom(ctx, x, y, s, t, m, **k)


def tiles(ctx):
    bg_flat(ctx, "#cfe3e6")
    ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(4)
    for x in range(0, W, 120):
        ctx.move_to(x, 0); ctx.line_to(x, H); ctx.stroke()
    for y in range(0, H, 120):
        ctx.move_to(0, y); ctx.line_to(W, y); ctx.stroke()


def dus(ctx, x, y, t, water=0.0, steam=False):
    ctx.set_source_rgb(*rgb("#8e959c")); ctx.rectangle(x - 8, y - 260, 16, 260); ctx.fill()
    ctx.move_to(x, y - 260); ctx.line_to(x + 120, y - 260); ctx.set_line_width(16); ctx.stroke()
    ell(ctx, x + 140, y - 240, 60, 28); fs(ctx, "#b8bec4", 6)
    if water > 0:
        for k in range(9):
            yy = (t * 900 + k * 97) % 300
            ctx.set_source_rgba(0.35, 0.6, 0.9, 0.8 * water)
            ctx.rectangle(x + 95 + k * 11, y - 210 + yy, 5, 30); ctx.fill()
    if steam:
        for k in range(3):
            ph = (t * 0.7 + k / 3) % 1
            ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - ph)); ell(ctx, x + 140 + math.sin(t * 3 + k) * 30, y - 260 - ph * 200, 40 + ph * 40, 30 + ph * 20); ctx.fill()


def caydanlik(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-90, 0); ctx.curve_to(-110, -120, 110, -120, 90, 0); ctx.close_path(); fs(ctx, "#c9cdd2", 7)
    ctx.move_to(85, -40); ctx.line_to(160, -100); ctx.set_line_width(22); ctx.set_source_rgb(*rgb(INK)); ctx.stroke()
    ctx.move_to(85, -40); ctx.line_to(158, -98); ctx.set_line_width(12); ctx.set_source_rgb(*rgb("#c9cdd2")); ctx.stroke()
    ctx.arc(0, -100, 60, math.pi * 1.1, math.pi * 1.9); ctx.set_line_width(10); ctx.set_source_rgb(*rgb(INK)); ctx.stroke()
    for k in range(3):
        ph = (t * 0.9 + k / 3) % 1
        ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - ph)); ell(ctx, 170 + ph * 30, -120 - ph * 160, 22 + ph * 30, 18 + ph * 20); ctx.fill()
    ctx.restore()


def otel_bg(ctx, t):
    room_bg(ctx, t)
    rrect(ctx, 300, 260, 480, 110, 16); fs(ctx, "#5a3b22", 6)
    text(ctx, "MARDİN OTEL", 540, 332, 52, "#ffd23f", None)


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):          # Mardin esnaflarıyla ilgili bir anım — ev arkadaşımla gittim — otelde kalıyoruz
    studio(ctx, t, 0.3)
    kiz(ctx, 300, 900, 0.95, t, look=(0.6, 0), smile=0.6)
    host(ctx, 790, 880, 1.0, t, MH(t), look=(-0.6, 0), smile=0.6)
    vignette(ctx)
    if t < SEG[1]:
        pop_text(ctx, t, 0.4, "MARDİN ESNAFI ANISI", 540, 450, 70, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[1], "EV ARKADAŞIYLA TATİL", 540, 450, 66, "#ffffff")


def s_dus(ctx, t, ep):            # Otelde duş alacağız, sıcak su gelmiyor — adam odaya geldi
    tiles(ctx)
    dus(ctx, 330, 1000, t, water=1.0)
    kiz(ctx, 700, 960, 0.9, t, look=(-0.5, 0), smile=-0.3, angry=0.4)
    arkadas(ctx, 900, 980, 0.8, t, look=(-0.5, 0), smile=-0.3, wide=1.2)
    for k in range(5):
        ctx.set_source_rgba(0.6, 0.85, 1, 0.9); text(ctx, "*", 380 + k * 60, 760 + (k % 2) * 40, 50, "#9fd6ff", None)
    vignette(ctx)
    if t < SEG[3]:
        sh = 6 * math.sin(t * 40)
        pop_text(ctx, t, SEG[2], "SICAK SU YOK! BRRR", 540 + sh, 380, 76, "#9fd6ff")
    else:
        pop_text(ctx, t, SEG[3], "OTELCİ GELDİ", 540, 380, 76, "#ffd23f")


def s_bekle(ctx, t, ep):          # 15 dakika musluğun başında bekledi — gelmedi
    tiles(ctx)
    dus(ctx, 330, 1000, t, water=1.0)
    esnaf(ctx, 620, 960, 0.95, t, 0.0, look=(-0.7, 0.2), sleepy=min(1, (t - SEG[4]) / 3) * 0.6)
    kiz(ctx, 920, 1000, 0.7, t, look=(-0.6, 0), smile=-0.2)
    k = min(1, max(0, (t - SEG[4]) / 3.2))
    clock(ctx, 820, 520, 90, 3, int(15 * k) % 60)
    text(ctx, "%d DK" % int(1 + 14 * k), 820, 680, 48, "#ffffff", INK, 7)
    vignette(ctx)
    if t > SEG[5] - 0.3:
        pop_text(ctx, t, SEG[5] - 0.3, "GELMEDİ…", 540, 300, 80, "#9fd6ff")


def s_cozum(ctx, t, ep):          # Çözüm önerisi: ben size su kaynatıp getireyim — süper esnaflık
    otel_bg(ctx, t)
    esnaf(ctx, 380, 960, 1.0, t, 0.0, look=(0.5, 0), smile=0.9)
    caydanlik(ctx, 600, 1120, 1.4, t)
    kiz(ctx, 900, 980, 0.85, t, look=(-0.5, 0), smile=0.4 if t > SEG[8] else 0.0, wide=1.3)
    vignette(ctx)
    if t < SEG[7]:
        pop_text(ctx, t, SEG[6], "ÇÖZÜM ÖNERİSİ:", 540, 600, 70, "#ffffff")
    elif t < SEG[8]:
        pop_text(ctx, t, SEG[7], "SU KAYNATIP GETİREYİM!", 540, 600, 64, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[8], "SÜPER ESNAFLIK!", 540, 600, 80, "#ffffff")


def s_hayal(ctx, t, ep):          # Host: öyle anlattı ki dedim adam duşu açtı, kendisi yıkandı
    tiles(ctx)
    dus(ctx, 330, 1000, t, water=1.0, steam=True)
    esnaf(ctx, 470, 960, 0.95, t, 0.0, look=(0.3, -0.3), smile=1.0, sleepy=0.7)
    for k in range(6):
        a = t * 2 + k
        ell(ctx, 470 + math.cos(a) * 160, 700 + math.sin(a * 1.3) * 60, 20, 20); fs(ctx, "#ffffff", 4)
    kiz(ctx, 860, 1000, 0.75, t, 0.0, look=(-0.6, 0), angry=0.7)
    vignette(ctx)
    rrect(ctx, 140, 200, 800, 90, 20); fs(ctx, PAL["cream"], 5); text(ctx, "SUNUCUNUN HAYALİ", 540, 262, 46, PAL["navy"], None)
    if t > SEG[10]:
        pop_text(ctx, t, SEG[10], "KENDİSİ YIKANDI!", 540, 420, 80, "#ffd23f")


def s_final(ctx, t, ep):          # Neye şikayet ediyorsunuz? — 15 dk akıtmış, mahcup olmuş — su kaynatayım — daha ne yapsın, sizi yıkasın mı?
    studio(ctx, t, 0.8 if t > SEG[16] else 0.3)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.8, laugh=t > SEG[16] + 0.5)
    kiz(ctx, 790, 900, 0.95, t, look=(-0.6, 0), smile=0.9 if t > SEG[16] else 0.3)
    vignette(ctx)
    if t < SEG[13]:
        pop_text(ctx, t, SEG[11], "NEYE ŞİKAYET EDİYORSUNUZ?", 540, 440, 58, "#ffffff")
    elif t < SEG[15]:
        pop_text(ctx, t, SEG[13], "ADAM MAHCUP OLMUŞ!", 540, 440, 70, "#ffd23f")
    elif t < SEG[16]:
        caydanlik(ctx, 520, 620, 1.3, t); text(ctx, "SU KAYNATAYIM?", 540, 400, 64, "#ffd23f", INK, 8)
    else:
        pop_text(ctx, t, SEG[16], "DAHA NE YAPSIN?!", 540, 440, 80, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Siz olsanız ne yapardınız?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[2] - 0.05, s_dus), (SEG[4] - 0.05, s_bekle), (SEG[6] - 0.05, s_cozum),
          (SEG[9] - 0.05, s_hayal), (SEG[11] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
