import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7406061898568846598"
FIX = {"500T": "500T", "aşırıda": "açtığımda", "önce": "orada"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 49.9, FIX)
HOOK = ("Otobüste bayıldı…", "BÜTÜN OTOBÜS TEK YÜREK!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
HOST = {0, 2, 4, 5, 6, 11, 15}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "D") for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MD = lambda t: ep.M(t) if who(t) == "D" else 0.0


def dilara(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#3f6db3"); k.setdefault("hair", "#2a1d17"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, MD(t) if m is None else m, **k)


def teyze(ctx, x, y, s, t, **k):
    person(ctx, x, y, s, t, 0.0, shirt="#8c5a7a", **k)
    head(ctx, x, y - 230 * s, s * 0.95, "#e8b48f", 0.0, k.get("look", (0, 0)), scarf="#c74b6b", smile=0.5)


def bus_bg(ctx, t, shake=0.0):
    bg_flat(ctx, "#dfe6e9")
    ctx.save(); ctx.translate(0, shake * math.sin(t * 30))
    for k in range(3):
        x = 60 + k * 350
        rrect(ctx, x, 240, 300, 300, 20); fs(ctx, "#9fd3ec", 7)
        off = (t * 500 + k * 200) % 400
        ctx.save(); ctx.rectangle(x + 4, 244, 292, 292); ctx.clip()
        for j in range(3):
            ctx.set_source_rgb(*rgb("#6a9b5a")); ell(ctx, x + 340 - off - j * 140, 470, 60, 70); ctx.fill()
        ctx.restore()
    for x in (200, 540, 880):
        ctx.set_source_rgb(*rgb("#c9a227")); ctx.rectangle(x - 8, 0, 16, 1300); ctx.fill()
    ctx.rectangle(0, 1180, W, 740); ctx.set_source_rgb(*rgb("#6b7378")); ctx.fill()
    rrect(ctx, 380, 120, 320, 90, 14); fs(ctx, "#222222", 5); text(ctx, "500T", 540, 185, 60, "#ffb000", None)
    ctx.restore()
    hatch(ctx, 0, 0, W, H, 0.05)


def ders_bg(ctx, t):
    bg_flat(ctx, "#2a2f4a")
    rrect(ctx, 760, 220, 240, 260, 12); fs(ctx, "#121630", 7); ell(ctx, 880, 300, 34, 34); fs(ctx, "#fff3b0", 4)
    ctx.rectangle(0, 1100, W, 820); ctx.set_source_rgb(*rgb("#5a3d2b")); ctx.fill()
    g = cairo.RadialGradient(300, 700, 20, 300, 700, 600); g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.5); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
    ctx.set_source(g); ctx.paint()
    hatch(ctx, 0, 0, W, H, 0.05)


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):          # Adın ne? Dilara — İTÜ çevre mühendisliği — bu güzellikle — ne ocaklar sönmüştür
    studio(ctx, t, 0.4)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.8)
    dilara(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.7)
    vignette(ctx)
    if t < SEG[4]:
        pop_text(ctx, t, SEG[3], "İTÜ ÇEVRE MÜH.", 540, 440, 76, "#ffd23f")
    elif t < SEG[6]:
        pop_text(ctx, t, SEG[4], "BİR DE BU GÜZELLİKLE!", 540, 440, 62, "#ffffff")
        for k in range(4):
            heart(ctx, 620 + k * 90, 600 + 20 * math.sin(t * 4 + k), 24)
    else:
        pop_text(ctx, t, SEG[6], "ANLATACAĞIN BİR ŞEY?", 540, 440, 62, "#ffffff")


def s_ders(ctx, t, ep):           # Hidrolik dersi — sabaha kadar ders çalıştım — sabahlayarak okula gittim
    ders_bg(ctx, t)
    dilara(ctx, 540, 900, 1.0, t, look=(0, 0.4))
    rrect(ctx, 160, 1100, 760, 70, 10); fs(ctx, "#8a5a3c", 7)
    for k in range(4):
        rrect(ctx, 220 + k * 30, 1020 - k * 34, 220, 40, 6); fs(ctx, ("#c74b4b", "#4b7fc7", "#5aa05a", "#e0b040")[k], 5)
    text(ctx, "HİDROLİK", 330, 1004 - 3 * 34 + 30, 26, "#ffffff", None)
    hh = 1 + int((t - SEG[7]) * 1.2) % 6
    clock(ctx, 820, 760, 90, hh, 0)
    vignette(ctx)
    if t < SEG[8]:
        pop_text(ctx, t, SEG[7], "HİDROLİK DERSİ…", 540, 420, 76, "#ffffff")
    elif t < SEG[9]:
        pop_text(ctx, t, SEG[8], "SABAHA KADAR!", 540, 420, 80, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[9], "UYKUSUZ + AÇ", 540, 420, 80, "#9fd6ff")


def s_bayildi(ctx, t, ep):        # Aç ve uykusuz 500T'ye bindim ve bayılmışım — oha
    bus_bg(ctx, t, 3)
    tf = SEG[10] + 2.6
    k = min(1, max(0, (t - tf) / 0.5))
    ctx.save(); ctx.translate(540, 1180); ctx.rotate(-1.45 * ease(k)); ctx.translate(-540, -1180)
    dilara(ctx, 540, 900, 1.0, t, look=(0, 0), smile=-0.3)
    ctx.restore()
    if k >= 1:
        for a in range(4):
            aa = t * 4 + a * 1.57
            text(ctx, "*", 280 + math.cos(aa) * 80, 1000 + math.sin(aa) * 30, 50, "#ffd23f", INK, 4)
    vignette(ctx)
    if t < tf:
        pop_text(ctx, t, SEG[10], "500T'YE BİNDİ…", 540, 640, 76, "#ffffff")
    elif t < SEG[11]:
        pop_text(ctx, t, tf, "BAYILDI!", 540, 640, 110, PAL["red"])
    else:
        pop_text(ctx, t, SEG[11], "OHA!", 540, 640, 130, "#ffd23f")


def s_yardim(ctx, t, ep):         # Bütün otobüs tek yürek — teyze elimi sıkıyordu — çantalarla bacağıma destek — erkekler: iyi olacaksın, dayan
    bus_bg(ctx, t, 2)
    ctx.save(); ctx.translate(540, 1180); ctx.rotate(-1.45); ctx.translate(-540, -1180)
    dilara(ctx, 540, 900, 1.0, t, 0.0, look=(0, 0), smile=-0.2)
    ctx.restore()
    if t > SEG[14]:
        for k in range(3):
            rrect(ctx, 720 + k * 70, 1080 - k * 10, 110, 120, 24); fs(ctx, ("#c74b4b", "#4b7fc7", "#5aa05a")[k], 6)
    if t > SEG[13] - 0.2:
        teyze(ctx, 220, 900, 0.85, t, look=(0.4, 0.4))
    if t > SEG[15]:
        groom(ctx, 640, 860, 0.8, t, 0.0, shirt="#5c6b4a", look=(0, 0.4), smile=0.4)
        groom(ctx, 880, 860, 0.8, t, 0.0, shirt="#7a5c3a", look=(-0.3, 0.4), smile=0.4)
    vignette(ctx)
    if t < SEG[13]:
        pop_text(ctx, t, SEG[12], "OTOBÜS TEK YÜREK!", 540, 640, 74, "#ffd23f")
        for k in range(5):
            heart(ctx, 200 + k * 170, 780 + 20 * math.sin(t * 5 + k), 30)
    elif t < SEG[14]:
        bubble(ctx, 260, 660, 420, 110, (240, 760)); text(ctx, "İYİ OLACAKSIN!", 260, 680, 40, INK, None)
    elif t < SEG[15]:
        pop_text(ctx, t, SEG[14], "ÇANTALARDAN DESTEK!", 540, 640, 66, "#ffffff")
    elif t < SEG[17]:
        pop_text(ctx, t, SEG[15], "ERKEKLER DE VAR MIYDI?", 540, 640, 58, "#ffffff")
    else:
        bubble(ctx, 760, 620, 460, 120, (700, 740)); text(ctx, "DAYAN KARDEŞİM!", 760, 640, 42, INK, None)


def s_kalca(ctx, t, ep):          # 2-3 gün sonra kalçam çatlamış — bir ay oturma simidi — dersten de kaldım
    bg_flat(ctx, "#1d2b3a")
    if t < SEG[20]:
        rrect(ctx, 240, 560, 600, 640, 20); fs(ctx, "#0b0f14", 8)
        ctx.set_source_rgba(0.8, 0.9, 1, 0.85); ctx.set_line_width(26)
        ctx.move_to(390, 760); ctx.curve_to(330, 900, 420, 1060, 540, 1080); ctx.curve_to(660, 1060, 750, 900, 690, 760); ctx.stroke()
        ell(ctx, 540, 1000, 50, 70); ctx.stroke()
        if t > SEG[19] + 1.5:
            ctx.set_source_rgb(*rgb("#e8433f")); ctx.set_line_width(10)
            ctx.move_to(450, 820); ctx.line_to(480, 870); ctx.line_to(455, 905); ctx.line_to(490, 960); ctx.stroke()
            ctx.arc(470, 890, 90, 0, 2 * math.pi); ctx.stroke()
        vignette(ctx)
        pop_text(ctx, t, SEG[19] + 1.5, "KALÇA ÇATLAMIŞ!", 540, 420, 80, "#ffd23f")
    else:
        room_bg(ctx, t)
        ell(ctx, 540, 1150, 220, 70); fs(ctx, "#ff9f43", 7); ell(ctx, 540, 1145, 80, 22); fs(ctx, "#c97a2a", 4)
        dilara(ctx, 540, 860, 1.0, t, 0.0, look=(0, 0), smile=-0.3)
        vignette(ctx)
        pop_text(ctx, t, SEG[20], "1 AY OTURMA SİMİDİ", 540, 520, 70, "#ffffff")
        if t > SEG[20] + 1.8:
            ctx.save(); ctx.translate(540, 700); ctx.rotate(-0.15)
            rrect(ctx, -300, -70, 600, 140, 16); ctx.set_source_rgba(0.9, 0.2, 0.2, 0.15); ctx.fill_preserve()
            ctx.set_source_rgb(*rgb("#e8433f")); ctx.set_line_width(12); ctx.stroke()
            text(ctx, "DERSTEN KALDI!", 0, 25, 72, "#e8433f", None); ctx.restore()


def s_final(ctx, t, ep):          # Arkadaşlarım: bu ders için nelerini verdin
    studio(ctx, t, 1.0)
    host(ctx, 300, 880, 1.0, t, 0.0, look=(0.6, 0), smile=1.0, laugh=t > SEG[21] + 2.5)
    dilara(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.9)
    vignette(ctx)
    pop_text(ctx, t, SEG[21] + 1.5, "BU DERS İÇİN NELER VERDİ!", 540, 440, 58, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Sizin en zor dersiniz hangisiydi?", 540, 1700, 38, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[7] - 0.05, s_ders), (SEG[10] - 0.05, s_bayildi), (SEG[12] - 0.05, s_yardim),
          (SEG[19] - 0.05, s_kalca), (SEG[21] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
