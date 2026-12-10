import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7366258654435151109"
FIX = {"IK": "İK", "güdüle": "Gölcük'e", "Başı": "Başka", "sokamam": "sokamaz"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 77.2, FIX)
HOOK = ("Diziye figüran oldu…", "ORMANDA UNUTULDU!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
HOST = {6}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "F") for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MF = lambda t: ep.M(t) if who(t) == "F" else 0.0


def fatih(ctx, x, y, s, t, m=None, kostum=False, **k):
    k.setdefault("shirt", "#2b2b2e" if kostum else "#c96f3b")
    groom(ctx, x, y, s, t, MF(t) if m is None else m, **k)
    if kostum:
        ctx.save(); ctx.translate(x, y - 95 * s); ctx.scale(s, s)
        rrect(ctx, -96, -40, 192, 34, 10); fs(ctx, "#4a4a4a", 5)
        ctx.restore()


def tufek(ctx, x, y, s, rot=0.3):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -160, -18, 260, 36, 8); fs(ctx, "#3b3b3b", 6)
    rrect(ctx, 80, -10, 120, 20, 4); fs(ctx, "#2a2a2a", 5)
    rrect(ctx, -190, -14, 60, 50, 8); fs(ctx, "#7a5230", 6)
    rrect(ctx, -40, 14, 30, 60, 6); fs(ctx, "#2a2a2a", 5)
    text(ctx, "SET", -60, 6, 22, "#ffd23f", None)
    ctx.restore()


def asker(ctx, x, y, s, t, kel=0.0):
    groom(ctx, x, y, s, t, 0.0, shirt="#5c6b3a", smile=0.2)
    if kel > 0:
        ctx.save(); ctx.translate(x, y - 105 * s); ctx.scale(s, s)
        ell(ctx, 0, -20, 92, 70); ctx.set_source_rgba(0.95, 0.76, 0.6, kel); ctx.fill(); ctx.restore()


def orman_bg(ctx, t, gece=False):
    bg_flat(ctx, "#f3c46b" if not gece else "#f0a860")
    ell(ctx, 860, 260, 110, 110); fs(ctx, "#ffdd55", 6)
    for k in range(8):
        a = t * 0.5 + k * 0.785
        ctx.move_to(860 + math.cos(a) * 130, 260 + math.sin(a) * 130); ctx.line_to(860 + math.cos(a) * 180, 260 + math.sin(a) * 180)
        ctx.set_source_rgb(*rgb("#ffdd55")); ctx.set_line_width(10); ctx.stroke()
    for k in range(6):
        x = 60 + k * 200
        rrect(ctx, x - 16, 700, 32, 460, 6); fs(ctx, "#6b4a2b", 5)
        ell(ctx, x, 660, 120, 170); fs(ctx, "#3f7a3a", 6)
    ctx.rectangle(0, 1150, W, 770); ctx.set_source_rgb(*rgb("#6e8a3c")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def heli(ctx, x, y, s, t, smoke=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.35); ctx.scale(s, s)
    ell(ctx, 0, 0, 160, 80); fs(ctx, "#5a6b4a", 7)
    rrect(ctx, 120, -16, 220, 32, 10); fs(ctx, "#5a6b4a", 6)
    ell(ctx, -60, -10, 60, 40); fs(ctx, "#9fd3ec", 5)
    ctx.save(); ctx.rotate(t * 2); rrect(ctx, -260, -100, 520, 14, 6); fs(ctx, "#333333", 4); ctx.restore()
    ctx.restore()
    if smoke:
        for k in range(5):
            ph = (t * 0.5 + k / 5) % 1
            ctx.set_source_rgba(0.3, 0.3, 0.3, 0.6 * (1 - ph)); ell(ctx, x + 40 + ph * 80, y - 60 - ph * 300, 60 + 60 * ph, 50 + 50 * ph); ctx.fill()


def dolmus(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -380, -300, 760, 340, 40); fs(ctx, "#f2d24b", 8)
    for k in range(3):
        rrect(ctx, -330 + k * 230, -250, 190, 140, 14); fs(ctx, "#bfe3f2", 6)
    rrect(ctx, -380, -40, 760, 30, 6); fs(ctx, "#222222", 4)
    for wx in (-230, 230):
        ell(ctx, wx, 50, 74, 74); fs(ctx, "#222222", 7); ell(ctx, wx, 50, 30, 30); fs(ctx, "#888888", 4)
    text(ctx, "DOLMUŞ", 0, -320, 44, INK, None)
    ctx.restore()


# ------------------------------------------------------------------ sahneler
def s_ilan(ctx, t, ep):            # Laptop açtım, ilan: yeni yüzler aranıyor
    room_bg(ctx, t)
    fatih(ctx, 360, 900, 1.0, t, look=(0.6, 0.2), smile=0.6)
    rrect(ctx, 600, 880, 380, 240, 14); fs(ctx, "#2f3640", 7); rrect(ctx, 620, 900, 340, 200, 8); fs(ctx, "#ffffff", 4)
    text(ctx, "YENİ YÜZLER", 790, 980, 38, PAL["red"], None); text(ctx, "ARANIYOR!", 790, 1030, 38, INK, None)
    rrect(ctx, 560, 1120, 460, 26, 8); fs(ctx, "#5a6270", 5)
    vignette(ctx)
    pop_text(ctx, t, T("ilan", 0, 2.5), "OYUNCU OLMAK İSTER MİSİN?", 540, 460, 56, "#ffd23f")


def s_arama(ctx, t, ep):           # Fox'ta Savaşçı dizisi — asker olacaksın
    room_bg(ctx, t)
    fatih(ctx, 540, 900, 1.05, t, look=(0, 0), smile=0.9)
    phone_hand(ctx, 445, 860, 1.25, -1, "#2f3640", "#f2c29b")
    vignette(ctx)
    if t < T("asker", SEG[2], SEG[2] + 3):
        pop_text(ctx, t, T("Fox'ta", SEG[1], SEG[1] + 3), "DİZİ: SAVAŞÇI!", 540, 460, 80, "#ffd23f")
    else:
        pop_text(ctx, t, T("asker", SEG[2], SEG[2] + 3), "ASKER OLACAKSIN!", 540, 460, 78, "#ffffff")


def s_set(ctx, t, ep):             # 17 saat uykusuz, Ağustos sıcağı, dağda helikopter düşüyor
    orman_bg(ctx, t)
    heli(ctx, 300, 600, 0.9, t)
    fatih(ctx, 760, 960, 0.9, t, look=(-0.4, 0), smile=-0.3)
    for k in range(3):
        ctx.set_source_rgba(0.5, 0.8, 1, 0.9); ell(ctx, 860 + k * 25, 690 + ((t * 300 + k * 40) % 80), 9, 14); ctx.fill()
    vignette(ctx)
    if t < T("Ağustos", SEG[3], SEG[3] + 2):
        pop_text(ctx, t, T("17", SEG[3], SEG[3] + 1), "17 SAAT UYKUSUZ", 540, 300, 72, "#ffffff")
    elif t < T("helikopter", SEG[3], SEG[3] + 4):
        pop_text(ctx, t, T("Ağustos", SEG[3], SEG[3] + 2), "AĞUSTOS SICAĞI!", 540, 300, 76, "#e8433f")
    else:
        pop_text(ctx, t, T("helikopter", SEG[3], SEG[3] + 4), "HELİKOPTER DÜŞÜYOR!", 540, 300, 66, "#ffd23f")


def s_makyaj(ctx, t, ep):          # Askerler makyaja — saçları kazıyor — ben kestirmem — tamam sen terörist ol — host: vatan bu kadar kolay satılır mı
    orman_bg(ctx, t)
    rrect(ctx, 80, 220, 400, 100, 16); fs(ctx, "#ffffff", 6); text(ctx, "MAKYAJ", 280, 290, 52, INK, None)
    t_red = T("kestirmeyeceğim", SEG[5], SEG[5] + 2)
    t_ter = T("terörist", SEG[5], SEG[5] + 4)
    for k in range(3):
        asker(ctx, 140 + k * 170, 980, 0.7, t, kel=min(1, max(0, (t - SEG[4] - 2 - k * 0.8) / 0.5)))
    fatih(ctx, 820, 940, 0.95, t, kostum=t > t_ter + 0.5, look=(-0.4, 0), angry=0.5 if t_red < t < t_ter else 0.0, smile=0.7 if t > t_ter else 0.2)
    vignette(ctx)
    if t < T("kazıyor", SEG[4], SEG[4] + 4):
        pop_text(ctx, t, T("makyaja", SEG[4], SEG[4] + 2), "ASKERLER MAKYAJA!", 540, 440, 72, "#ffffff")
    elif t < t_red:
        pop_text(ctx, t, T("kazıyor", SEG[4], SEG[4] + 4), "KASAP GİBİ KAZIYOR!", 540, 440, 70, "#ffd23f")
    elif t < t_ter:
        pop_text(ctx, t, t_red, "SAÇIMI KESTİRMEM!", 540, 440, 72, "#ffffff")
    elif t < SEG[6]:
        pop_text(ctx, t, t_ter, "O ZAMAN KÖTÜ ADAM OL!", 540, 440, 66, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[6], "BU KADAR KOLAY MI?!", 540, 440, 80, "#ffffff")


def s_uyku(ctx, t, ep):            # 3 saat ormanda — diğer askerlerin çekimi — ağacın arkasında uyudum
    orman_bg(ctx, t)
    t_uyu = T("ağacın", SEG[8], SEG[8] + 1)
    if t < t_uyu:
        x = 200 + ((t - SEG[7]) * 120) % 700
        fatih(ctx, x, 960, 0.9, t, kostum=True, look=(0.5, 0), smile=-0.4)
        tufek(ctx, x + 60, 980, 0.7)
        pop_text(ctx, t, SEG[7], "3 SAAT SICAKTA GİT-GEL", 540, 300, 60, "#ffffff")
    else:
        ctx.save(); ctx.translate(560, 1180); ctx.rotate(-0.25); ctx.translate(-560, -1180)
        fatih(ctx, 560, 960, 0.9, t, 0.0, kostum=True, look=(0, 0), smile=0.6)
        ctx.restore()
        tufek(ctx, 700, 1120, 0.7, 0.1)
        zz(ctx, 640, 640, t)
        pop_text(ctx, t, t_uyu, "GÖZÜMÜ DİNLENDİREYİM…", 540, 300, 62, "#ffffff")
    vignette(ctx)


def s_yalniz(ctx, t, ep):          # Bir uyandım kimse yok — elimde keleş
    orman_bg(ctx, t, gece=True)
    fatih(ctx, 540, 960, 1.0, t, kostum=True, look=(math.sin(t * 3) * 0.8, 0), wide=1.4, smile=-0.5)
    tufek(ctx, 660, 1000, 0.8)
    vignette(ctx)
    if t < SEG[10]:
        pop_text(ctx, t, SEG[9] + 0.6, "KİMSE YOK!", 540, 300, 110, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[10], "ELİMDE SİLAH (SET)", 540, 300, 70, "#ffffff")


def s_telefon(ctx, t, ep):         # Ajans 20 kere aramış — mesaj: setin kıyafetlerini götürüp ne yapacaksın — başka kıyafetim yok
    orman_bg(ctx, t, gece=True)
    def scr(c):
        c.set_source_rgb(*rgb("#f4f4f4")); c.paint()
        text(c, "20 CEVAPSIZ", 0, -200, 44, PAL["red"], None)
        text(c, "ARAMA", 0, -150, 44, PAL["red"], None)
        if t > T("mesaj", SEG[11], SEG[11] + 3):
            rrect(c, -230, -90, 460, 220, 24); fs(c, "#dcf8c6", 4)
            text(c, "SETİN KIYAFETLERİNİ", 0, -30, 30, INK, None)
            text(c, "GÖTÜRÜP NE", 0, 15, 30, INK, None)
            text(c, "YAPACAKSIN?", 0, 60, 30, INK, None)
    phone_photo(ctx, 540, 900, 1.0, t, SEG[11], scr)
    vignette(ctx)
    if t > SEG[12] and t < SEG[13]:
        pop_text(ctx, t, SEG[12], "BU KIYAFETLE SOKAĞA MI?!", 540, 380, 56, "#ffd23f")
    elif t >= SEG[13]:
        pop_text(ctx, t, SEG[13], "KIYAFETLER SET ARABASINDA!", 540, 380, 52, "#ffffff")


def s_final(ctx, t, ep):           # Aradım: niye bıraktınız — biz seni gitti sandık — bin dolmuşa gel — o kıyafetle mi?!
    if t < SEG[16]:
        orman_bg(ctx, t, gece=True)
        fatih(ctx, 540, 960, 1.0, t, kostum=True, look=(0, 0), angry=0.6, smile=-0.4)
        phone_hand(ctx, 445, 860, 1.25, -1, "#2f3640", "#f2c29b")
        vignette(ctx)
        if t < T("biz", SEG[14], SEG[14] + 3):
            pop_text(ctx, t, SEG[14], "NİYE BIRAKTINIZ?!", 540, 300, 76, "#ffffff")
        else:
            pop_text(ctx, t, T("biz", SEG[14], SEG[14] + 3), "GİTTİN SANDIK!", 540, 300, 84, "#ffd23f")
    else:
        bg_flat(ctx, "#bfe0e6")
        ctx.rectangle(0, 1150, W, 770); ctx.set_source_rgb(*rgb("#7a7a7a")); ctx.fill()
        dolmus(ctx, 540, 1100, 1.2)
        ctx.save(); ctx.rectangle(150, 700, 780, 170); ctx.clip()
        for k, xx in enumerate((240, 520, 800)):
            if k == 1:
                fatih(ctx, xx, 960, 0.75, t, 0.0, kostum=True, smile=0.3)
            else:
                person(ctx, xx, 900, 0.7, t, 0.0, shirt="#8c5a7a")
                head(ctx, xx, 735, 0.7, "#e8b48f", 0.0, (0.5 if k == 0 else -0.5, 0), wide=1.5, smile=-0.6)
        ctx.restore()
        hatch(ctx, 0, 0, W, H, 0.05)
        vignette(ctx)
        if t < SEG[17]:
            pop_text(ctx, t, SEG[16], "DOLMUŞA BİN GEL!", 540, 360, 80, "#ffd23f")
        else:
            pop_text(ctx, t, SEG[17], "BU KIYAFETLE Mİ?!", 540, 360, 84, PAL["red"])
        if t > ep.end - 1.0:
            text(ctx, "Siz olsanız ne yapardınız?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_ilan), (SEG[1] - 0.05, s_arama), (SEG[3] - 0.05, s_set), (SEG[4] - 0.05, s_makyaj),
          (SEG[7] - 0.05, s_uyku), (SEG[9] - 0.05, s_yalniz), (SEG[11] - 0.05, s_telefon), (SEG[14] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
