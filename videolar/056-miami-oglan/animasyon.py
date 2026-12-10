import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7629422779263175943"
FIX = {"bahsettiğinde": "bağışlasın", "yere": "eve", "karaklanıyor": "kaynaklanıyor", "göğüden": "gölden", "dalgın": "oğlan", "huzursuz": "huysuz"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 43.5, FIX)
HOOK = ("28 yaşında oğulları…", "HİÇBİR ŞEY YAPMIYOR!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
FA = {1, 3, 5, 7, 9, 14, 16, 17, 18, 21, 22, 25, 30, 32}
MO = {11, 23, 24, 27, 28, 29, 33}


def tag(i):
    return "F" if i in FA else ("M" if i in MO else "H")


IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, tag(i)) for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MF = lambda t: ep.M(t) if who(t) == "F" else 0.0
MM = lambda t: ep.M(t) if who(t) == "M" else 0.0


def baba(ctx, x, y, s, t, m=None, **k):
    groom(ctx, x, y, s, t, MF(t) if m is None else m, shirt="#222222", **k)
    ctx.save(); ctx.translate(x, y - 40 * s); ctx.scale(s, s)
    ctx.move_to(-92, -10); ctx.curve_to(-100, -140, 100, -140, 92, -10); ctx.curve_to(60, -55, -40, -70, -92, -10); fs(ctx, "#c9c9c9", 5)
    ctx.restore()


def anne(ctx, x, y, s, t, m=None, **k):
    bride(ctx, x, y, s, t, MM(t) if m is None else m, shirt="#f4f4f4", hair="#d9b25a", collar=False, **k)


def ogul(ctx, x, y, s, t, **k):
    groom(ctx, x, y, s, t, 0.0, shirt="#ff8fb1", **k)
    ctx.save(); ctx.translate(x, y - 25 * s); ctx.scale(s, s)
    rrect(ctx, -80, -30, 70, 34, 10); fs(ctx, "#111111", 4); rrect(ctx, 10, -30, 70, 34, 10); fs(ctx, "#111111", 4)
    ctx.move_to(-10, -14); ctx.line_to(10, -14); ctx.set_line_width(6); ctx.set_source_rgb(*rgb("#111111")); ctx.stroke()
    ctx.restore()


def studyo3(ctx, t, laugh=0.4, hl=False):
    studio(ctx, t, laugh)
    host(ctx, 200, 880, 0.95, t, MH(t), look=(0.6, 0), smile=0.8, laugh=hl)
    baba(ctx, 560, 900, 0.9, t, look=(-0.4, 0), smile=0.3)
    anne(ctx, 860, 910, 0.85, t, look=(-0.5, 0), smile=0.6)
    vignette(ctx)


def miami_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgb(0, 1, 0.55, 0.6); g.add_color_stop_rgb(1, 1, 0.8, 0.4)
    ctx.set_source(g); ctx.paint()
    ell(ctx, 540, 820, 200, 200); fs(ctx, "#ffd23f", 0)
    ctx.rectangle(0, 820, W, 200); ctx.set_source_rgb(*rgb("#2fa3b8")); ctx.fill()
    ctx.rectangle(0, 1020, W, 900); ctx.set_source_rgb(*rgb("#f2dca8")); ctx.fill()
    for x in (110, 970):
        ctx.set_source_rgb(*rgb("#5a3a20")); ctx.rectangle(x - 10, 520, 20, 500); ctx.fill()
        for a in range(5):
            ctx.save(); ctx.translate(x, 520); ctx.rotate(-1.4 + a * 0.7); ell(ctx, 90, 0, 100, 24); ctx.set_source_rgb(*rgb("#2f7a3a")); ctx.fill(); ctx.restore()
    rrect(ctx, 300, 160, 480, 130, 20); fs(ctx, "#ff5fa2", 7); text(ctx, "MIAMI", 540, 255, 84, "#ffffff", None)
    hatch(ctx, 0, 0, W, H, 0.04)


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):           # Çocuk var mı — bir tane, erkek — ne iş yapıyor? hiçbir şey — kaç yaşında? 28 — baba parası yiyor
    studyo3(ctx, t, 0.4 if t < SEG[7] else 1.0, hl=t > SEG[8])
    if t < SEG[5]:
        pop_text(ctx, t, SEG[4], "OĞLUN NE İŞ YAPIYOR?", 540, 440, 64, "#ffffff")
    elif t < SEG[7]:
        pop_text(ctx, t, SEG[5], "HİÇBİR ŞEY!", 540, 440, 100, "#ffd23f")
    elif t < SEG[8]:
        pop_text(ctx, t, SEG[7], "28 YAŞINDA!", 540, 440, 100, "#ffffff")
    else:
        pop_text(ctx, t, SEG[8], "BABA PARASI YİYOR!", 540, 440, 76, "#ffd23f")


def s_miami(ctx, t, ep):           # Niye bir şey yapmıyor? Miami'de doğdu büyüdü — işi devralacak mı? belli değil, yapamaz
    miami_bg(ctx, t)
    ctx.save(); ctx.translate(540, 1180); ctx.rotate(-0.15 + 0.05 * math.sin(t)); ctx.translate(-540, -1180)
    ogul(ctx, 540, 960, 1.0, t, look=(0, -0.2), smile=1.0)
    ctx.restore()
    rrect(ctx, 300, 1180, 480, 30, 10); fs(ctx, "#e8433f", 6)
    vignette(ctx)
    if t < SEG[13]:
        pop_text(ctx, t, SEG[11], "MIAMI'DE DOĞDU BÜYÜDÜ!", 540, 420, 62, "#ffffff")
    elif t < SEG[15]:
        pop_text(ctx, t, SEG[13], "İŞİ DEVRALACAK MI?", 540, 420, 70, "#ffffff")
    else:
        pop_text(ctx, t, SEG[15], "YOK, YAPAMAZ!", 540, 420, 86, "#ffd23f")


def s_saat(ctx, t, ep):            # Ben sabah 6'da kalkıyorum — o 6'da eve geliyor — particilik — manitacılık
    split = 540
    ctx.save(); ctx.rectangle(0, 0, split, H); ctx.clip()
    bg_flat(ctx, "#ffe8a8"); ctx.translate(-270, 0)
    baba(ctx, 540, 960, 0.95, t, 0.0, look=(0.3, 0), smile=0.2, sleepy=0.5)
    clock(ctx, 540, 640, 100, 6, 0)
    ctx.restore()
    rrect(ctx, 100, 220, 340, 100, 16); fs(ctx, "#ffffff", 5); text(ctx, "BABA", 270, 290, 54, INK, None)
    ctx.save(); ctx.rectangle(split, 0, W - split, H); ctx.clip()
    bg_flat(ctx, "#1f1640"); ctx.translate(270, 0)
    for k in range(8):
        ell(ctx, 300 + k * 90, 300 + (k % 3) * 90, 20, 20); fs(ctx, ("#ff5fa2", "#5fd3ff", "#ffd23f")[k % 3], 0)
    ogul(ctx, 540, 960 + 10 * math.sin(t * 12), 0.95, t, look=(0, 0), smile=1.0)
    clock(ctx, 540, 640, 100, 6, 0)
    ctx.restore()
    rrect(ctx, 640, 220, 340, 100, 16); fs(ctx, "#ffffff", 5); text(ctx, "OĞUL", 810, 290, 54, INK, None)
    ctx.set_source_rgb(*rgb(INK)); ctx.rectangle(532, 0, 16, H); ctx.fill()
    vignette(ctx)
    if t < SEG[18]:
        pop_text(ctx, t, SEG[17], "BABA 6'DA KALKIYOR", 540, 450, 64, "#ffffff")
    elif t < SEG[20]:
        pop_text(ctx, t, SEG[18], "OĞUL 6'DA GELİYOR!", 540, 450, 64, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[20], "PARTİ + MANİTA!", 540, 450, 76, "#ffd23f")


def s_final(ctx, t, ep):           # İçinden gelmiyor — mutlu mu? çok — yapacak bir şey yok — şımarttınız — dünya tatlısı — ekmek elden su gölden — playboy — bir de huysuz mu olacak
    studyo3(ctx, t, 1.0, hl=t > SEG[35])
    if t < SEG[26]:
        pop_text(ctx, t, SEG[24], "İÇİNDEN GELMİYOR!", 540, 440, 76, "#ffffff")
    elif t < SEG[29]:
        pop_text(ctx, t, SEG[26], "AMA MUTLU! ÇOK!", 540, 440, 80, "#ffd23f")
    elif t < SEG[31]:
        pop_text(ctx, t, SEG[29], "YAPACAK BİR ŞEY YOK!", 540, 440, 70, "#ffffff")
    elif t < SEG[33]:
        pop_text(ctx, t, SEG[31], "ÇOK ŞIMARTTINIZ!", 540, 440, 78, "#ffd23f")
    elif t < SEG[35]:
        pop_text(ctx, t, SEG[33], "DÜNYA TATLISI!", 540, 440, 84, "#ffffff")
    elif t < SEG[36]:
        pop_text(ctx, t, SEG[35], "EKMEK ELDEN, SU GÖLDEN!", 540, 440, 62, "#ffd23f")
    elif t < SEG[37]:
        pop_text(ctx, t, SEG[36], "PLAYBOY HAYATI!", 540, 440, 80, "#ffffff")
    else:
        pop_text(ctx, t, SEG[37], "BİR DE HUYSUZ MU OLSUN?!", 540, 440, 62, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Sizce suç kimde?", 540, 1700, 44, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[10] - 0.05, s_miami), (SEG[17] - 0.05, s_saat), (SEG[24] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
