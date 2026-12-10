import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7396270310078582021"
FIX = {"anlatacağım": "anlatayım", "mı": "mı", "Veterinere": "Veterineri", "yaparız.": "yapardı."}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 49.05, FIX)
HOOK = ("İngilizce sınav sorusu…", "KERTENKELE ZIPLAR MI?!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
HOST = {1, 8, 15, 16, 23, 24}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "G") for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MG = lambda t: ep.M(t) if who(t) == "G" else 0.0


def kiz(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#5a9e8f"); k.setdefault("hair", "#6b3a1f"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, MG(t) if m is None else m, **k)


def teyze(ctx, x, y, s, t, **k):
    bride(ctx, x, y, s, t, 0.0, shirt="#b5523b", hair="#3a2418", collar=False, **k)


def hoca(ctx, x, y, s, t, **k):
    groom(ctx, x, y, s, t, 0.0, shirt="#6b6b8a", **k)


def kertenkele(ctx, x, y, s, t, jump=0.0, gozluk=False):
    hop = -abs(math.sin(t * 5)) * 160 * jump
    ctx.save(); ctx.translate(x, y + hop); ctx.scale(s, s)
    ctx.move_to(-120, 0); ctx.curve_to(-220, -10 + 10 * math.sin(t * 6), -300, 30, -330, 10)
    ctx.set_line_width(26); ctx.set_source_rgb(*rgb(INK)); ctx.stroke()
    ctx.move_to(-120, 0); ctx.curve_to(-220, -10 + 10 * math.sin(t * 6), -300, 30, -330, 10)
    ctx.set_line_width(16); ctx.set_source_rgb(*rgb("#6fbf4a")); ctx.stroke()
    for lx in (-80, 60):
        for sg in (-1, 1):
            ctx.move_to(lx, 10); ctx.line_to(lx + 30 * sg, 60); ctx.set_line_width(14); ctx.set_source_rgb(*rgb(INK)); ctx.stroke()
            ctx.move_to(lx, 10); ctx.line_to(lx + 30 * sg, 60); ctx.set_line_width(8); ctx.set_source_rgb(*rgb("#5aa83a")); ctx.stroke()
    ell(ctx, -20, 0, 130, 46); fs(ctx, "#6fbf4a", 6)
    for k in range(4):
        ell(ctx, -80 + k * 45, -10, 10, 7); fs(ctx, "#4a8f2e", 0)
    ell(ctx, 150, -10, 64, 44); fs(ctx, "#6fbf4a", 6)
    if gozluk:
        rrect(ctx, 130, -40, 80, 30, 8); fs(ctx, "#111111", 4)
    else:
        ell(ctx, 170, -26, 14, 14); fs(ctx, "#ffffff", 4); ell(ctx, 174, -26, 6, 6); fs(ctx, INK, 0)
    ctx.move_to(185, 0); ctx.curve_to(195, 8, 205, 8, 212, 0); ctx.set_line_width(5); ctx.set_source_rgb(*rgb(INK)); ctx.stroke()
    ctx.restore()


def kagit(ctx, x, y, s, t, isaret=None, kirmizi=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.03); ctx.scale(s, s)
    rrect(ctx, -320, -380, 640, 760, 10); fs(ctx, "#fdfaf2", 7)
    for k in range(10):
        ctx.rectangle(-290, -300 + k * 64, 580, 3); ctx.set_source_rgba(0.5, 0.6, 0.9, 0.4); ctx.fill()
    text(ctx, "ENGLISH EXAM", 0, -320, 46, INK, None)
    text(ctx, "Can lizards jump?", 0, -190, 50, INK, None)
    for i, lab in enumerate(("Yes, they can.", "No, they can't.")):
        rrect(ctx, -260, -90 + i * 110, 50, 50, 6); fs(ctx, "#ffffff", 5)
        text(ctx, lab, 40, -50 + i * 110, 44, INK, None)
    if isaret is not None:
        yy = -65 + isaret * 110
        ctx.move_to(-250, yy); ctx.line_to(-235, yy + 20); ctx.line_to(-200, yy - 25); ctx.set_line_width(10); ctx.set_source_rgb(*rgb("#2c5d9e")); ctx.stroke()
    if kirmizi:
        ctx.set_source_rgb(*rgb("#e8433f")); ctx.set_line_width(14)
        ctx.move_to(-280, 10); ctx.line_to(280, 110); ctx.move_to(-280, 110); ctx.line_to(280, 10); ctx.stroke()
        ctx.arc(-230, -60, 50, 0, 2 * math.pi); ctx.set_line_width(8); ctx.stroke()
        text(ctx, "ZIPLAR!", 120, 260, 80, "#e8433f", None)
    ctx.restore()


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):           # Anlatayım mı? — Sena'da kalıyorduk, ufak yeğeni var
    studio(ctx, t, 0.4)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.7)
    kiz(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.8)
    vignette(ctx)
    if t < SEG[3]:
        pop_text(ctx, t, 0.3, "BİR ŞEY ANLATAYIM MI?", 540, 440, 66, "#ffffff")
    else:
        pop_text(ctx, t, SEG[3], "ARKADAŞIN YEĞENİ…", 540, 440, 72, "#ffd23f")


def s_sinav(ctx, t, ep):           # İngilizce sınavı, çalıştırdık — ertesi gün sınav — teyzesi aradı: kertenkele zıplar mı? — sınavda sormuşlar
    bg_burst(ctx, "#bfe0e6", "#6fa3b8")
    if t < SEG[6]:
        kagit(ctx, 540, 960, 0.95, t)
        pop_text(ctx, t, SEG[4], "İNGİLİZCE SINAVI", 540, 330, 78, "#ffffff")
    elif t < SEG[9]:
        kiz(ctx, 540, 920, 1.0, t, 0.0, look=(0, 0), wide=1.4, smile=-0.2)
        phone_hand(ctx, 445, 860, 1.25, -1, "#2f3640", "#f2c29b")
        if t > SEG[7]:
            pop_text(ctx, t, SEG[7], "KERTENKELE ZIPLAR MI?!", 540, 330, 66, "#ffd23f")
            kertenkele(ctx, 760, 1230, 0.9, t, jump=0.6)
        else:
            pop_text(ctx, t, SEG[6], "TEYZESİ ARADI…", 540, 330, 78, "#ffffff")
    else:
        kagit(ctx, 540, 960, 0.95, t)
        pop_text(ctx, t, SEG[9], "SINAVDA SORMUŞLAR!", 540, 330, 74, "#ffd23f")
    vignette(ctx)


def s_cevap(ctx, t, ep):           # Kalıp olarak doğru ama zıplamaz demiş — hoca zıplar demiş — teyze hocayla kavga etmiş
    if t < SEG[12]:
        bg_burst(ctx, "#bfe0e6", "#6fa3b8")
        kagit(ctx, 540, 960, 0.95, t, isaret=1, kirmizi=t > SEG[11])
        vignette(ctx)
        if t < SEG[11]:
            pop_text(ctx, t, SEG[10], "CEVAP: ZIPLAMAZ", 540, 330, 80, "#ffffff")
        else:
            pop_text(ctx, t, SEG[11], "HOCA: YANLIŞ!", 540, 330, 86, "#e8433f")
    else:
        room_bg(ctx, t)
        rrect(ctx, 300, 300, 480, 180, 10); fs(ctx, "#2f5a3a", 8); text(ctx, "Can lizards jump?", 540, 400, 40, "#ffffff", None)
        teyze(ctx, 300, 940, 0.95, t, look=(0.6, 0), angry=0.9, smile=-0.5)
        hoca(ctx, 780, 930, 0.95, t, look=(-0.6, 0), angry=0.6, smile=-0.4)
        vignette(ctx)
        if t < SEG[13]:
            pop_text(ctx, t, SEG[12], "TEYZE HOCAYLA KAVGADA!", 540, 590, 62, "#ffd23f")
        elif t < SEG[14]:
            bubble(ctx, 340, 600, 560, 130, (300, 740)); text(ctx, "ŞEHİRDE YAŞIYORUZ!", 340, 620, 44, INK, None)
        else:
            pop_text(ctx, t, SEG[14], "BİZ DE BİLMİYORUZ!", 540, 590, 72, "#ffffff")


def s_host(ctx, t, ep):            # Kertenkeleye sorsaydınız — zıplayan var, zıplamayı tercih etmeyen var
    studio(ctx, t, 1.0)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.9, laugh=t > SEG[16] + 1.5)
    kiz(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.9)
    kertenkele(ctx, 560, 640, 0.85, t, jump=0.0, gozluk=t > SEG[16])
    vignette(ctx)
    if t < SEG[16]:
        pop_text(ctx, t, SEG[15], "KERTENKELEYE SORSAYDINIZ!", 540, 400, 58, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[16], "ZIPLAMAYI TERCİH ETMEYEN DE VAR", 540, 400, 48, "#ffffff")


def s_veteriner(ctx, t, ep):       # Veterineri aradım: evde bakmak istiyorum ama zıplıyor — evcil değildir, salın — zıplıyormuş
    room_bg(ctx, t)
    kiz(ctx, 360, 920, 1.0, t, look=(0.4, 0), smile=0.8)
    phone_hand(ctx, 265, 860, 1.25, -1, "#2f3640", "#f2c29b")
    kertenkele(ctx, 760, 1200, 1.0, t, jump=1.0 if t > SEG[19] else 0.0)
    vignette(ctx)
    if t < SEG[18]:
        pop_text(ctx, t, SEG[17], "VETERİNERİ ARADIM!", 540, 520, 74, "#ffffff")
    elif t < SEG[19]:
        bubble(ctx, 560, 560, 760, 130, (420, 700)); text(ctx, "EVDE BAKMAK İSTİYORUM…", 560, 580, 42, INK, None)
    elif t < SEG[20]:
        bubble(ctx, 560, 560, 600, 130, (420, 700)); text(ctx, "AMA BU ZIPLIYOR!", 560, 580, 48, INK, None)
    elif t < SEG[22]:
        pop_text(ctx, t, SEG[20], "EVCİL DEĞİL, SALIN!", 540, 520, 72, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[22], "ZIPLIYORMUŞ!", 540, 520, 96, "#ffd23f")


def s_final(ctx, t, ep):           # Keşke buradan zıplayarak uzaklaşsak
    studio(ctx, t, 1.0)
    host(ctx, 300, 880 - abs(math.sin(t * 5)) * 60, 1.0, t, MH(t), look=(0.6, 0), smile=1.0)
    kiz(ctx, 780, 900 - abs(math.sin(t * 5 + 1)) * 60, 0.95, t, look=(-0.6, 0), smile=1.0)
    kertenkele(ctx, 540, 1230, 0.85, t, jump=1.0)
    vignette(ctx)
    pop_text(ctx, t, SEG[24], "ZIPLAYARAK UZAKLAŞALIM!", 540, 440, 60, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Sizce kertenkele zıplar mı?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[4] - 0.05, s_sinav), (SEG[10] - 0.05, s_cevap), (SEG[15] - 0.05, s_host),
          (SEG[17] - 0.05, s_veteriner), (SEG[23] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
