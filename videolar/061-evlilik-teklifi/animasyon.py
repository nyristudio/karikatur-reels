import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday10/sb/7699086074257083655"
FIX = {"evliliği": "evlilik", "Yata": "Yata", "Hayatımun": "Hayatında", "önce": "", "Sedat": "Seda", "alasın": "alasın"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 37.9, FIX)
HOOK = ("TikTok evlilik teklifi…", "ŞAŞIRACAĞIN AN BU MU?!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
M = lambda t: ep.M(t)


def komedyen(ctx, x, y, s, t, m=None, **k):
    groom(ctx, x, y, s, t, M(t) if m is None else m, shirt="#3a3d36", **k)
    ctx.save(); ctx.translate(x - 95 * s, y - 20 * s); ctx.rotate(0.3); ctx.scale(s, s)
    rrect(ctx, -10, 0, 20, 90, 6); fs(ctx, "#2a2a2a", 4); ell(ctx, 0, -10, 20, 26); fs(ctx, "#555555", 4)
    ctx.restore()


def sahne_bg(ctx, t):
    bg_flat(ctx, "#8a4a35")
    for r in range(22):
        for c in range(7):
            x = c * 170 - (85 if r % 2 else 0); y = r * 60
            rrect(ctx, x + 4, y + 4, 162, 52, 6); ctx.set_source_rgba(0.62 + 0.05 * ((r * c) % 3), 0.33, 0.24, 1); ctx.fill()
    g = cairo.RadialGradient(540, 700, 50, 540, 800, 800); g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.35); g.add_color_stop_rgba(1, 0, 0, 0, 0.55)
    ctx.set_source(g); ctx.paint()
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#1c1410")); ctx.fill()
    for k in range(7):
        ell(ctx, 80 + k * 160, 1700, 90, 110); fs(ctx, "#0d0a08", 0)
    hatch(ctx, 0, 0, W, H, 0.05)


def bogaz_bg(ctx, t, isik=False):
    g = cairo.LinearGradient(0, 0, 0, 1000); g.add_color_stop_rgb(0, 0.08, 0.1, 0.25); g.add_color_stop_rgb(1, 0.3, 0.2, 0.4)
    ctx.set_source(g); ctx.paint()
    for k in range(30):
        ell(ctx, (k * 137) % W, (k * 61) % 500, 3, 3); fs(ctx, "#ffffff", 0)
    ctx.set_line_width(14); ctx.set_source_rgb(*rgb("#c9c9d9"))
    for x in (180, 900):
        ctx.rectangle(x - 20, 300, 40, 600); ctx.fill()
    ctx.move_to(0, 640); ctx.curve_to(180, 320, 540, 700, 900, 320); ctx.curve_to(960, 420, 1040, 560, 1080, 640); ctx.stroke()
    rrect(ctx, 0, 640, W, 40, 0); fs(ctx, "#9a9aaa", 4)
    for k in range(14):
        ctx.set_source_rgb(*rgb(("#ff5fa2", "#5fd3ff", "#ffd23f")[k % 3])); ell(ctx, 40 + k * 76, 660, 8, 8); ctx.fill()
    if isik:
        rrect(ctx, 140, 520, 800, 110, 10); ctx.set_source_rgba(1, 0.3, 0.5, 0.85); ctx.fill()
        text(ctx, "BENİMLE EVLENİR MİSİN?", 540, 592, 54, "#ffffff", None)
    ctx.rectangle(0, 900, W, 1020); ctx.set_source_rgb(*rgb("#1f3c66")); ctx.fill()
    for k in range(8):
        ctx.rectangle((k * 170 + t * 60) % 1200 - 100, 960 + (k % 3) * 70, 120, 5); ctx.set_source_rgba(1, 1, 1, 0.3); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.04)


def yat(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-420, 0); ctx.line_to(420, 0); ctx.line_to(330, 120); ctx.line_to(-380, 120); ctx.close_path(); fs(ctx, "#f4f4f4", 8)
    rrect(ctx, -250, -110, 380, 110, 16); fs(ctx, "#e8e8ee", 6)
    for k in range(4):
        rrect(ctx, -220 + k * 85, -85, 60, 40, 6); fs(ctx, "#5fa0d0", 4)
    ctx.restore()


def kiz(ctx, x, y, s, t, m=0.0, **k):
    bride(ctx, x, y, s, t, m, shirt="#e85d8a", hair="#3a2418", collar=False, **k)


def cocuk(ctx, x, y, s, t, **k):
    groom(ctx, x, y, s, t, 0.0, shirt="#ffffff", **k)


def cember(ctx, x, y, r, t):
    for k in range(10):
        a = k * 0.628 + t * 3
        ph = (t * 4 + k) % 1
        ctx.set_source_rgba(1, 0.5 + 0.4 * ph, 0.1, 0.9)
        ell(ctx, x + math.cos(a) * r, y + math.sin(a) * r * 1.2, 26, 40); ctx.fill()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_line_width(14); ctx.set_source_rgb(*rgb("#ff8a3b")); ctx.stroke()


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):           # TikTok'taki evlilik teklifi videoları — İstanbul'da çekilmiş
    sahne_bg(ctx, t)
    komedyen(ctx, 540, 940, 1.1, t, look=(0.2, 0), smile=0.6)
    vignette(ctx)
    if t < SEG[1]:
        pop_text(ctx, t, 0.4, "TIKTOK EVLİLİK TEKLİFLERİ", 540, 420, 62, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[1], "İSTANBUL'DA ÇEKİLMİŞ…", 540, 420, 70, "#ffffff")


def s_sov(ctx, t, ep):             # Otobüsten iniyor — ateş çemberleri — yata biniyor — köprü altı — köprüye yazı
    if t < SEG[3] + 1.0:
        bg_flat(ctx, "#2a2a3a")
        rrect(ctx, -60, 820, 560, 320, 30); fs(ctx, "#2c7fb8", 7); text(ctx, "İETT", 220, 1000, 70, "#ffffff", None)
        if t > SEG[3]:
            cember(ctx, 680, 900, 180, t)
        x = 520 + max(0, t - SEG[2]) * 90
        kiz(ctx, min(x, 900), 960, 0.85, t, look=(0.6, 0), smile=0.6)
        vignette(ctx)
        if t < SEG[3]:
            pop_text(ctx, t, SEG[2], "OTOBÜSTEN İNİYOR…", 540, 420, 76, "#ffffff")
        else:
            pop_text(ctx, t, SEG[3], "ATEŞ ÇEMBERLERİ!", 540, 420, 80, "#ffd23f")
    else:
        bogaz_bg(ctx, t, isik=t > SEG[5])
        yat(ctx, 540, 1120, 1.0)
        kiz(ctx, 540, 960, 0.6, t, look=(0, -0.4), smile=0.7)
        vignette(ctx)
        if t < SEG[4]:
            pop_text(ctx, t, SEG[3] + 1.0, "YATA BİNİYOR!", 540, 240, 80, "#ffffff")
        elif t < SEG[5]:
            pop_text(ctx, t, SEG[4], "BOĞAZ KÖPRÜSÜ ALTI!", 540, 240, 72, "#ffd23f")
        else:
            pop_text(ctx, t, SEG[5], "KÖPRÜYE IŞIKLA YAZI!", 540, 240, 72, "#ffffff")


def s_diz(ctx, t, ep):             # Çocuk yatın gizli bölümünden — yüzükle diz çöküyor — kız: aaa! inanmıyorum gerizekalı! evet evet evet
    bogaz_bg(ctx, t, isik=True)
    yat(ctx, 540, 1180, 1.2)
    kiz(ctx, 680, 980, 0.8, t, ep.M(t) if t > SEG[9] else 0.0, look=(-0.5, 0), smile=1.0, wide=1.4 if t > SEG[9] else 1.0)
    kneel = min(1, max(0, (t - SEG[8]) / 0.6))
    cocuk(ctx, 360, 990 + 60 * kneel, 0.8, t, look=(0.5, -0.2 * kneel), smile=0.9)
    if t > T("Yüzüğü", SEG[9] - 0.5, SEG[9] + 1) - 0.1:
        ell(ctx, 470, 960, 26, 26); ctx.set_line_width(10); ctx.set_source_rgb(*rgb("#ffd23f")); ctx.stroke()
        for k in range(4):
            a = t * 3 + k * 1.57
            text(ctx, "*", 470 + math.cos(a) * 50, 960 + math.sin(a) * 50, 34, "#ffffff", None)
    if t > SEG[11]:
        for k in range(6):
            heart(ctx, 200 + k * 140, 800 + 20 * math.sin(t * 5 + k), 30)
    vignette(ctx)
    if t < SEG[8]:
        pop_text(ctx, t, SEG[7], "GİZLİ BÖLMEDEN ÇIKIYOR!", 540, 320, 62, "#ffffff")
    elif t < SEG[9]:
        pop_text(ctx, t, SEG[8], "DİZ ÇÖKTÜ!", 540, 320, 90, "#ffd23f")
    elif t < SEG[10]:
        pop_text(ctx, t, SEG[9], "AAAA!", 540, 320, 120, "#ffffff")
    elif t < SEG[11]:
        pop_text(ctx, t, SEG[10], "İNANMIYORUM!", 540, 320, 96, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[11], "EVET! EVET! EVET!", 540, 320, 90, "#ffffff")


def s_final(ctx, t, ep):           # Şaşırman gereken an burası değil — ilk defa ateş çemberinden geçtin, yata bindin — sürekli teklif mi alıyorsun
    sahne_bg(ctx, t)
    komedyen(ctx, 540, 940, 1.1, t, look=(0.2, 0), smile=0.3, angry=0.5 if t < SEG[13] else 0.2)
    vignette(ctx)
    if t < SEG[13]:
        pop_text(ctx, t, SEG[12], "ŞAŞIRMAN GEREKEN AN BU DEĞİL!", 540, 420, 52, "#ffd23f")
    elif t < SEG[14]:
        pop_text(ctx, t, SEG[13], "İLK KEZ ATEŞ ÇEMBERİ, YAT!", 540, 420, 56, "#ffffff")
    else:
        pop_text(ctx, t, SEG[14], "HER GÜN TEKLİF Mİ ALIYORSUN?", 540, 420, 54, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Siz en çok neye şaşırırdınız?", 540, 1640, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[2] - 0.05, s_sov), (SEG[7] - 0.05, s_diz), (SEG[12] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
