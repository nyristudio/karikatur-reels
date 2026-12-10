import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday10/sb/7502450576895020295"
FIX = {"Pırsıt": "Pırt", "pırsıt": "pırt", "buşş": "puf", "devsin": "dersin", "Kafe": "Kahve", "kokluyor": "kokuyor", "İyiliklere": "İyiliğe", "inandırırsın": "inandırırsın", "muhabir": "muavin", "usurmayın": "osurmayın", "usurmayın,": "osurmayın,", "uyarlır": "uyarılır", "Konkorda": "Konkordato", "oğlu": "oğlum"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 73.2, FIX)
HOOK = ("Otobüste şalvarlı dayı…", "BÜTÜN YOLCULUK BOYUNCA!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
MUAV = {20, 29}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "V" if i in MUAV else "K") for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MK = lambda t: ep.M(t) if who(t) == "K" else 0.0
MV = lambda t: ep.M(t) if who(t) == "V" else 0.0


def komedyen(ctx, x, y, s, t, m=None, **k):
    groom(ctx, x, y, s, t, MK(t) if m is None else m, shirt="#6b2a2a", **k)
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


def otobus_ic(ctx, t):
    bg_flat(ctx, "#2a2f45")
    for k in range(3):
        rrect(ctx, 60 + k * 340, 260, 280, 220, 18); fs(ctx, "#0f1428", 6)
        for j in range(4):
            ell(ctx, 80 + k * 340 + ((t * 200 + j * 90) % 260), 300 + j * 40, 4, 4); fs(ctx, "#ffd27a", 0)
    ctx.rectangle(0, 1180, W, 740); ctx.set_source_rgb(*rgb("#3a3a48")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def koltuk(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -130, -260, 260, 300, 40); fs(ctx, "#2c5d9e", 7)
    rrect(ctx, -150, 20, 300, 90, 20); fs(ctx, "#244c82", 7)
    ctx.restore()


def dayi(ctx, x, y, s, t, uyku=True, wide=1.0):
    koltuk(ctx, x, y + 60 * s, s)
    ctx.save(); ctx.translate(x, y + 120 * s); ctx.scale(s, s)
    ctx.move_to(-130, 0); ctx.curve_to(-180, 120, -120, 180, -40, 170); ctx.curve_to(0, 130, 0, 130, 40, 170)
    ctx.curve_to(120, 180, 180, 120, 130, 0); ctx.close_path(); fs(ctx, "#3d3328", 7)
    ctx.restore()
    groom(ctx, x, y, s, t, 0.0, shirt="#7a6a5a", sleepy=0.9 if uyku else 0.0, wide=wide, smile=0.5)
    ctx.save(); ctx.translate(x, y - 85 * s); ctx.scale(s, s)
    rrect(ctx, -100, -60, 200, 60, 20); fs(ctx, "#2a2a2a", 5); ctx.restore()
    if uyku:
        zz(ctx, x + 100 * s, y - 180 * s, t)


def muavin(ctx, x, y, s, t, **k):
    groom(ctx, x, y, s, t, MV(t), shirt="#ffffff", **k)
    ctx.save(); ctx.translate(x, y + 60 * s); ctx.scale(s, s)
    ctx.move_to(0, -40); ctx.line_to(-20, 60); ctx.line_to(0, 80); ctx.line_to(20, 60); ctx.close_path(); fs(ctx, "#c0392b", 3)
    ctx.restore()


def gaz(ctx, x, y, t, k=1.0, lab=None):
    for j in range(6):
        ph = (t * 0.7 + j / 6) % 1
        ctx.set_source_rgba(0.55, 0.75, 0.3, 0.55 * (1 - ph) * k)
        ell(ctx, x + math.sin(t * 2 + j) * 60, y - ph * 260, 50 + 50 * ph, 40 + 30 * ph); ctx.fill()
    if lab:
        text(ctx, lab, x, y - 120, 64, "#9bd35a", INK, 7)


def hayalet(ctx, x, y, t):
    ctx.save(); ctx.translate(x, y + 20 * math.sin(t * 3))
    ctx.move_to(-90, 60); ctx.curve_to(-110, -140, 110, -140, 90, 60)
    for k in range(4):
        ctx.line_to(90 - k * 60 - 30, 30 + (20 if k % 2 == 0 else -10)); 
    ctx.close_path(); ctx.set_source_rgba(0.6, 0.8, 0.35, 0.85); ctx.fill_preserve(); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6); ctx.stroke()
    ell(ctx, -30, -40, 14, 18); fs(ctx, INK, 0); ell(ctx, 30, -40, 14, 18); fs(ctx, INK, 0)
    ctx.arc(0, 10, 24, 0.2, 2.9); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):           # Dönüş yolculuğu — önümde çaprazda bir dayı — şalvar giymiş — ikili koltukta tek — uyuyor
    if t < SEG[1]:
        sahne_bg(ctx, t)
        komedyen(ctx, 540, 940, 1.1, t, look=(0.2, 0), smile=0.6)
        vignette(ctx)
        pop_text(ctx, t, 0.3, "DÖNÜŞ YOLCULUĞU…", 540, 560, 80, "#ffd23f")
    else:
        otobus_ic(ctx, t)
        dayi(ctx, 540, 880, 1.0, t, uyku=t > SEG[3])
        vignette(ctx)
        if t < SEG[2]:
            pop_text(ctx, t, SEG[1], "ŞALVARLI DAYI", 540, 620, 84, "#ffd23f")
        elif t < SEG[3]:
            pop_text(ctx, t, SEG[2], "İKİLİ KOLTUKTA TEK", 540, 620, 74, "#ffffff")
        else:
            pop_text(ctx, t, SEG[3], "UYUYOR…", 540, 620, 90, "#ffffff")


def s_pirt(ctx, t, ep):            # Üstü açık mı kalmış — turşuyu fazla mı kaçırmış — pırt pırt bırakıyor
    otobus_ic(ctx, t)
    dayi(ctx, 540, 880, 1.0, t)
    if t > SEG[7]:
        gaz(ctx, 620, 1060, t, 1.0, "PIRT!" if int(t * 2) % 2 else "PIRT PIRT!")
    elif t > SEG[6]:
        ctx.save(); ctx.translate(860, 1080); rrect(ctx, -60, -120, 120, 180, 30); fs(ctx, "#bfe3c0", 6)
        rrect(ctx, -70, -150, 140, 40, 10); fs(ctx, "#c94f3b", 5); text(ctx, "TURŞU", 0, 0, 30, INK, None); ctx.restore()
    vignette(ctx)
    if t < SEG[6]:
        pop_text(ctx, t, SEG[5], "ÜŞÜTMÜŞ MÜ?", 540, 600, 80, "#ffffff")
    elif t < SEG[7]:
        pop_text(ctx, t, SEG[6], "TURŞUYU MU KAÇIRDI?", 540, 600, 70, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[7], "BIRAKIYOR!", 540, 600, 96, "#9bd35a")


def s_koku(ctx, t, ep):            # Otobüs yolculuğu — burnuna ekşi koku — mide bulanır, geri gider — geri döner — kötü bir ruh gibi dolaşıyor
    otobus_ic(ctx, t)
    for i, x in enumerate((220, 540, 860)):
        koltuk(ctx, x, 1000, 0.8)
        head(ctx, x, 820, 0.75, ("#f2c29b", "#e3a77d", "#d9a07a")[i], 0.0, (0, 0), wide=1.3 if t > SEG[10] else 1.0,
             smile=-0.7 if t > SEG[10] else 0.3, hair="short")
    if t > SEG[13]:
        hayalet(ctx, 200 + ((t - SEG[13]) * 160) % 700, 560, t)
    elif t > SEG[10]:
        gaz(ctx, 540, 760, t, 0.9)
    vignette(ctx)
    if t < SEG[10]:
        pop_text(ctx, t, SEG[8], "HEPİNİZ YAŞADINIZ…", 540, 300, 76, "#ffffff")
    elif t < SEG[11]:
        pop_text(ctx, t, SEG[10], "SICAK, EKŞİ KOKU!", 540, 300, 80, "#9bd35a")
    elif t < SEG[12]:
        pop_text(ctx, t, SEG[11], "GİTTİ…", 540, 300, 96, "#ffffff")
    elif t < SEG[13]:
        pop_text(ctx, t, SEG[12], "GERİ DÖNDÜ!", 540, 300, 96, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[13], "KÖTÜ RUH GİBİ DOLAŞIYOR!", 540, 300, 60, "#9bd35a")


def s_ikram(ctx, t, ep):           # İçecek servisi — üçü bir arada mı kokuyor — o mu geri döndü — kahve mis gibi — iyiliğe inandırırsın kendini
    otobus_ic(ctx, t)
    muavin(ctx, 700, 920, 0.95, t, look=(-0.4, 0), smile=0.8)
    rrect(ctx, 380, 940, 220, 30, 8); fs(ctx, "#c9c9c9", 5)
    for k in range(3):
        rrect(ctx, 400 + k * 65, 880, 50, 60, 8); fs(ctx, "#f4f1ea", 4)
    if t < SEG[17]:
        gaz(ctx, 300, 900, t, 0.6)
    else:
        for k in range(3):
            ph = (t * 0.7 + k / 3) % 1
            ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - ph)); ell(ctx, 470 + k * 40, 840 - ph * 140, 26, 20); ctx.fill()
    vignette(ctx)
    if t < SEG[15]:
        pop_text(ctx, t, SEG[14], "İÇECEK SERVİSİ!", 540, 400, 82, "#ffffff")
    elif t < SEG[16]:
        pop_text(ctx, t, SEG[15], "ÜÇÜ BİR ARADA MI?!", 540, 400, 78, "#9bd35a")
    elif t < SEG[17]:
        pop_text(ctx, t, SEG[16], "O MU DÖNDÜ?!", 540, 400, 90, "#ffd23f")
    elif t < SEG[19]:
        pop_text(ctx, t, SEG[18], "KAHVE MİS GİBİ…", 540, 400, 80, "#ffffff")
    else:
        pop_text(ctx, t, SEG[19], "İYİLİĞE İNANIRSIN", 540, 400, 74, "#ffd23f")


def s_sikayet(ctx, t, ep):         # Muavin: sorun mu var abi — öndeki dayı salıyor — şalvara güveniyor — şalvarın kapasitesi var — kütle hacim dengesi
    otobus_ic(ctx, t)
    muavin(ctx, 800, 920, 0.95, t, look=(-0.5, 0), smile=0.3)
    dayi(ctx, 330, 900, 0.85, t)
    if t > SEG[23]:
        ctx.save(); ctx.translate(560, 540); ctx.rotate(-0.04)
        rrect(ctx, -330, -110, 660, 220, 20); fs(ctx, "#ffffff", 6)
        text(ctx, "ŞALVAR KAPASİTESİ", 0, -40, 42, INK, None)
        k = min(1, (t - SEG[23]) / 3)
        rrect(ctx, -270, 10, 540, 50, 12); fs(ctx, "#eeeeee", 4)
        rrect(ctx, -270, 10, 540 * k, 50, 12); fs(ctx, "#e8433f" if k > 0.8 else "#ffd23f", 0)
        text(ctx, "%d%%" % int(100 * k * 1.2), 0, 48, 36, INK, None)
        ctx.restore()
    vignette(ctx)
    if t < SEG[22]:
        pop_text(ctx, t, SEG[20], "SORUN MU VAR ABİ?", 540, 330, 76, "#ffffff")
    elif t < SEG[23]:
        pop_text(ctx, t, SEG[22], "ÖNDEKİ DAYI SALIYOR!", 540, 330, 70, "#ffd23f")
    elif t < SEG[26]:
        pop_text(ctx, t, SEG[23], "ŞALVARA GÜVENİYOR!", 540, 330, 72, "#ffffff")
    else:
        pop_text(ctx, t, SEG[26], "KÜTLE-HACİM DENGESİ!", 540, 330, 66, "#ffd23f")


def s_uyari(ctx, t, ep):           # Muavin gitti — uyuyan adamı omzundan dürterek uyandırdı — dayıcım lütfen osurmayın, beyefendi rahatsız oluyormuş
    otobus_ic(ctx, t)
    uyan = t > SEG[28] + 0.8
    dayi(ctx, 330, 900, 0.9, t, uyku=not uyan, wide=1.5 if uyan else 1.0)
    muavin(ctx, 720, 920, 0.95, t, look=(-0.6, 0), smile=0.6)
    if t > SEG[29]:
        komedyen(ctx, 980, 1000, 0.55, t, 0.0, look=(-0.6, 0), smile=-0.6, wide=1.5)
    vignette(ctx)
    if t < SEG[28]:
        pop_text(ctx, t, SEG[27], "MUAVİN GİTTİ…", 540, 330, 84, "#ffffff")
    elif t < SEG[29]:
        pop_text(ctx, t, SEG[28], "DÜRT DÜRT!", 540, 330, 96, "#ffd23f")
    else:
        bubble(ctx, 560, 560, 860, 200, (680, 720))
        text(ctx, "DAYICIM LÜTFEN OSURMAYIN,", 560, 545, 40, INK, None)
        text(ctx, "BEYEFENDİ RAHATSIZ OLUYOR!", 560, 600, 40, PAL["red"], None)


def s_final(ctx, t, ep):           # Lan oğlum — nezaketinize ne oldu — insan böyle mi uyarılır — lütfen diyorsan osurmayın diyemezsin
    sahne_bg(ctx, t)
    komedyen(ctx, 540, 940, 1.1, t, look=(0.2, 0), smile=0.3, angry=0.6)
    vignette(ctx)
    if t < SEG[32]:
        pop_text(ctx, t, SEG[30], "LAN OĞLUM!", 540, 420, 100, "#ffd23f")
    elif t < SEG[34]:
        pop_text(ctx, t, SEG[32], "NEZAKETE NE OLDU?!", 540, 420, 76, "#ffffff")
    elif t < SEG[35]:
        pop_text(ctx, t, SEG[34], "\"LÜTFEN\" + \"OSURMAYIN\"?!", 540, 420, 64, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[35], "İKİSİ BİR ARADA OLMAZ!", 540, 420, 66, "#ffffff")
    if t > ep.end - 1.0:
        text(ctx, "Otobüste başınıza geldi mi?", 540, 1640, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[5] - 0.05, s_pirt), (SEG[8] - 0.05, s_koku), (SEG[14] - 0.05, s_ikram),
          (SEG[20] - 0.05, s_sikayet), (SEG[27] - 0.05, s_uyari), (SEG[30] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
