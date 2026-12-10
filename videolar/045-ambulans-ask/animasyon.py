import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7330532717785828641"
FIX = {"İnce": "İnci", "Burada": "Buraya"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 58.95, FIX)
HOOK = ("Acil doktoru, 112'ciye…", "'BİR DAHA GELME' DEDİ!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
HOST = {0, 2, 4, 6, 8, 10, 12, 14, 23, 32, 34, 36, 37}
MAN = {9, 24}


def tag(i):
    return "H" if i in HOST else ("M" if i in MAN else "D")


IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, tag(i)) for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MD = lambda t: ep.M(t) if who(t) == "D" else 0.0
MM = lambda t: ep.M(t) if who(t) == "M" else 0.0


def doktor(ctx, x, y, s, t, m=None, onluk=False, **k):
    k.setdefault("shirt", "#ffffff" if onluk else "#c0566b"); k.setdefault("hair", "#3a2418"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, MD(t) if m is None else m, **k)
    if onluk:
        ctx.save(); ctx.translate(x, y + 60 * s); ctx.scale(s, s)
        ctx.arc(-30, 0, 26, 0.2, 2.9); ctx.set_source_rgb(*rgb("#3a3a3a")); ctx.set_line_width(6); ctx.stroke()
        ell(ctx, -30, 30, 12, 12); fs(ctx, "#99aaaa", 3)
        ctx.restore()


def saglikci(ctx, x, y, s, t, m=None, **k):
    groom(ctx, x, y, s, t, MM(t) if m is None else m, shirt="#2c5d9e", **k)
    ctx.save(); ctx.translate(x, y + 80 * s); ctx.scale(s, s)
    rrect(ctx, -70, -10, 140, 34, 6); fs(ctx, "#f2c94c", 4); text(ctx, "112", 0, 18, 26, INK, None)
    ctx.restore()


def hasta(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -220, -20, 440, 40, 10); fs(ctx, "#e6e6e6", 6)
    for wx in (-170, 170):
        ell(ctx, wx, 60, 22, 22); fs(ctx, "#333333", 4)
        ctx.move_to(wx, 20); ctx.line_to(wx, 40); ctx.set_line_width(8); ctx.set_source_rgb(*rgb("#555555")); ctx.stroke()
    ctx.restore()
    head(ctx, x - 150 * s, y - 50 * s, s * 0.6, "#e3a77d", 0.0, (0, 0), closed=True, hair="bald", moustache=True)
    ctx.move_to(x - 100 * s, y - 40 * s); ctx.curve_to(x, y - 110 * s, x + 150 * s, y - 80 * s, x + 200 * s, y - 30 * s)
    ctx.line_to(x + 200 * s, y - 20 * s); ctx.line_to(x - 100 * s, y - 20 * s); ctx.close_path(); fs(ctx, "#b8d8f0", 5)


def acil_bg(ctx, t):
    bg_flat(ctx, "#d8eef0")
    rrect(ctx, 240, 180, 600, 140, 16); fs(ctx, "#c0392b", 7); text(ctx, "ACİL", 540, 280, 90, "#ffffff", None)
    ctx.rectangle(0, 1180, W, 740); ctx.set_source_rgb(*rgb("#9fb8b5")); ctx.fill()
    for k in range(6):
        ctx.rectangle(k * 200, 1180, 4, 740); ctx.set_source_rgba(1, 1, 1, 0.3); ctx.fill()
    if int(t * 3) % 2 == 0:
        ell(ctx, 120, 250, 40, 40); fs(ctx, "#4b9ff0", 4)
    else:
        ell(ctx, 960, 250, 40, 40); fs(ctx, "#e8433f", 4)
    hatch(ctx, 0, 0, W, H, 0.05)


def kahve(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-40, -50); ctx.line_to(40, -50); ctx.line_to(30, 50); ctx.line_to(-30, 50); ctx.close_path(); fs(ctx, "#f4f1ea", 5)
    rrect(ctx, -44, -64, 88, 20, 6); fs(ctx, "#6b4a33", 4)
    rrect(ctx, -38, -10, 76, 30, 4); fs(ctx, "#6b4a33", 0)
    ctx.restore()


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):           # Doktorum, acilde — sevgilimle geldim — 112'de çalışıyorum — orada mı tanıştınız
    studio(ctx, t, 0.4)
    host(ctx, 220, 880, 0.95, t, MH(t), look=(0.6, 0), smile=0.8)
    doktor(ctx, 560, 910, 0.9, t, look=(-0.4, 0), smile=0.8)
    saglikci(ctx, 860, 900, 0.9, t, look=(-0.5, 0), smile=0.7)
    vignette(ctx)
    if t < SEG[5]:
        pop_text(ctx, t, SEG[3], "DOKTOR!", 540, 440, 100, "#ffffff")
    elif t < SEG[7]:
        pop_text(ctx, t, SEG[5], "ACİLDE!", 540, 440, 100, "#ffd23f")
    elif t < SEG[9]:
        pop_text(ctx, t, SEG[7], "SEVGİLİSİYLE GELMİŞ", 540, 440, 66, "#ffffff")
    else:
        pop_text(ctx, t, SEG[9], "SEVGİLİ: 112 EKİBİ!", 540, 440, 68, "#ffd23f")


def s_tanisma(ctx, t, ep):         # Bana hasta getirdi — ilk gördüğünde gıcık olmuş — normalde 112 gelince üzülürüz
    acil_bg(ctx, t)
    hasta(ctx, 560, 1120, 0.9, t)
    saglikci(ctx, 880, 940, 0.9, t, look=(-0.5, 0), smile=0.4)
    doktor(ctx, 220, 940, 0.9, t, onluk=True, look=(0.5, 0), smile=-0.2 if t > SEG[16] else 0.4)
    vignette(ctx)
    if t < SEG[13]:
        pop_text(ctx, t, SEG[11], "HASTA GETİRDİ…", 540, 470, 76, "#ffffff")
    elif t < SEG[16]:
        pop_text(ctx, t, SEG[13], "İLK GÖRÜŞTE GICIK!", 540, 470, 72, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[16], "YİNE Mİ 112?!", 540, 470, 86, "#ffffff")


def s_seker(ctx, t, ep):           # Diyabet var — kan şekerine baktın mı? — bakmadım — sinirlenmiş — host: burcunu mu sordun
    acil_bg(ctx, t)
    hasta(ctx, 560, 1120, 0.9, t)
    doktor(ctx, 220, 940, 0.9, t, onluk=True, look=(0.5, 0), angry=0.8 if t > SEG[18] else 0.0, smile=-0.5)
    saglikci(ctx, 880, 940, 0.9, t, look=(-0.5, 0), angry=0.7 if t > SEG[20] else 0.0, smile=-0.4)
    vignette(ctx)
    if t < SEG[18]:
        pop_text(ctx, t, SEG[17], "HASTA ŞEKERLİ!", 540, 470, 80, "#ffffff")
    elif t < SEG[19]:
        bubble(ctx, 420, 640, 720, 140, (240, 780)); text(ctx, "KAN ŞEKERİNE BAKTIN MI?", 420, 660, 46, INK, None)
    elif t < SEG[20]:
        bubble(ctx, 760, 650, 360, 120, (860, 780)); text(ctx, "BAKMADIM!", 760, 670, 46, INK, None)
    elif t < SEG[23]:
        pop_text(ctx, t, SEG[20], "SİNİRLENMİŞ!", 540, 470, 90, "#e8433f")
    else:
        pop_text(ctx, t, SEG[23], "BURCUNU MU SORDUN?", 540, 470, 70, "#ffd23f")


def s_ikinci(ctx, t, ep):          # Aynı gün ikinci kez — yine mi sen geldin — buraya gelmeyin, dışarıda kahve içelim — ciddiye aldı
    acil_bg(ctx, t)
    hasta(ctx, 560, 1120, 0.9, t)
    doktor(ctx, 220, 940, 0.9, t, onluk=True, look=(0.5, 0), smile=0.6)
    saglikci(ctx, 880, 940, 0.9, t, look=(-0.5, 0), smile=0.9 if t > SEG[30] else 0.3, hearts=1.0 if t > SEG[30] else 0.0)
    if SEG[28] < t:
        kahve(ctx, 430, 760, 1.0); kahve(ctx, 650, 760, 1.0)
    if t > SEG[30]:
        for k in range(4):
            heart(ctx, 780 + k * 70, 560 + 20 * math.sin(t * 5 + k), 24)
    vignette(ctx)
    if t < SEG[26]:
        ctx.save(); ctx.translate(540, 470); ctx.rotate(-0.06)
        rrect(ctx, -300, -70, 600, 140, 16); fs(ctx, "#fff4d6", 7); text(ctx, "AYNI GÜN 2. KEZ!", 0, 24, 62, PAL["red"], None); ctx.restore()
    elif t < SEG[27]:
        pop_text(ctx, t, SEG[26], "YİNE Mİ SEN?!", 540, 470, 90, "#ffd23f")
    elif t < SEG[29]:
        pop_text(ctx, t, SEG[27], "DIŞARIDA KAHVE İÇELİM!", 540, 470, 62, "#ffffff")
    elif t < SEG[30]:
        pop_text(ctx, t, SEG[29], "HERKESE BÖYLE DERİM…", 540, 470, 66, "#ffffff")
    else:
        pop_text(ctx, t, SEG[30], "O CİDDİYE ALDI!", 540, 470, 80, "#ffd23f")


def s_final(ctx, t, ep):           # Ne zamandır? 9 ay — mutlu musunuz? mutluyuz — doktor yazıyorum seni — o daha şeker ölçmüyor
    studio(ctx, t, 0.6 if t < SEG[37] else 1.0)
    host(ctx, 220, 880, 0.95, t, MH(t), look=(0.6, 0), smile=0.8, laugh=t > SEG[37] + 1.0)
    doktor(ctx, 560, 910, 0.9, t, look=(-0.4, 0), smile=0.9)
    saglikci(ctx, 860, 900, 0.9, t, look=(-0.5, 0), smile=0.9)
    vignette(ctx)
    if t < SEG[34]:
        pop_text(ctx, t, SEG[33], "9 AY!", 540, 440, 110, "#ffd23f")
    elif t < SEG[36]:
        pop_text(ctx, t, SEG[35], "MUTLUYUZ!", 540, 440, 96, "#ffffff")
        for k in range(5):
            heart(ctx, 300 + k * 120, 580 + 20 * math.sin(t * 4 + k), 26)
    elif t < SEG[37]:
        pop_text(ctx, t, SEG[36], "DOKTOR YAZIYORUM SENİ!", 540, 440, 62, "#ffffff")
    else:
        pop_text(ctx, t, SEG[37], "O ŞEKER ÖLÇMÜYOR!", 540, 440, 76, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Siz eşinizle nasıl tanıştınız?", 540, 1700, 38, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[11] - 0.05, s_tanisma), (SEG[17] - 0.05, s_seker), (SEG[25] - 0.05, s_ikinci), (SEG[32] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
