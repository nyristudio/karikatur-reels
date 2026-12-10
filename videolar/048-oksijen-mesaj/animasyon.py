import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7401272735957126406"
FIX = {"vav": "yağ", "sürdüm": "sürdün,", "boşuyorum": "boşanıyorum", "kokunç": "kokun", "yazlayınca": "kaydırınca", "takır": "takır"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 78.3, FIX)
HOOK = ("Kocasının mesajını buldu…", "'OKSİJENİ BİLMEM AMA…'")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
HOST = {0, 3, 8, 10, 12}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "K") for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MK = lambda t: ep.M(t) if who(t) == "K" else 0.0


def kadin(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#2f6f6a"); k.setdefault("hair", "#6b3a1f"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, MK(t) if m is None else m, **k)


def koca(ctx, x, y, s, t, **k):
    groom(ctx, x, y, s, t, 0.0, shirt="#5a4a8a", **k)


def calisan(ctx, x, y, s, t, **k):
    bride(ctx, x, y, s, t, 0.0, shirt="#e0a6c8", hair="#d9b25a", collar=False, **k)


def ofis_bg(ctx, t):
    bg_flat(ctx, "#e4e0d6")
    rrect(ctx, 260, 200, 560, 110, 14); fs(ctx, "#ffffff", 6); text(ctx, "İŞ YERİ", 540, 275, 60, INK, None)
    ctx.rectangle(0, 1150, W, 770); ctx.set_source_rgb(*rgb("#8d7a66")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def gece_bg(ctx, t, saat):
    bg_flat(ctx, "#1f2a4a")
    rrect(ctx, 80, 1050, 920, 260, 30); fs(ctx, "#8a5a3c", 7)
    rrect(ctx, 110, 980, 860, 160, 40); fs(ctx, "#e7e2ff", 6)
    rrect(ctx, 720, 220, 300, 140, 16); fs(ctx, "#111111", 6); text(ctx, saat, 870, 315, 80, "#e8433f", None)
    hatch(ctx, 0, 0, W, H, 0.05)


def yorgan(ctx):
    ctx.move_to(100, 1180); ctx.curve_to(300, 1080, 700, 1080, 980, 1180); ctx.line_to(980, 1300); ctx.line_to(100, 1300); ctx.close_path()
    fs(ctx, "#6d7fc4", 7)


def biyikli(c, x, y, r):
    ell(c, x, y, r, r); fs(c, "#e3b08a", 3)
    c.move_to(x - r * 0.6, y + r * 0.25); c.curve_to(x - r * 0.2, y, x + r * 0.2, y, x + r * 0.6, y + r * 0.25)
    c.set_line_width(r * 0.25); c.set_source_rgb(*rgb("#2a1d17")); c.stroke()


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):           # Kocan seni aldattı, nasıl yakaladın? — yanında çalışan bir kızdan şüphelendim, abi abi diyor
    if t < SEG[1]:
        studio(ctx, t, 0.4)
        host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.5)
        kadin(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.5)
        vignette(ctx)
        pop_text(ctx, t, 0.2, "NASIL YAKALADIN?", 540, 440, 80, "#ffd23f")
    else:
        ofis_bg(ctx, t)
        koca(ctx, 330, 930, 0.95, t, look=(0.5, 0), smile=0.8)
        calisan(ctx, 760, 940, 0.9, t, look=(-0.5, 0), smile=0.9)
        vignette(ctx)
        if t > T("abi", SEG[1], SEG[1] + 4):
            bubble(ctx, 760, 560, 300, 120, (760, 700)); text(ctx, "ABİ! ABİ!", 760, 580, 48, INK, None)
        pop_text(ctx, t, SEG[1], "ŞÜPHELENDİM…", 540, 400, 78, "#ffffff")


def s_guven(ctx, t, ep):           # Bir şey var mı? Saçmalama, kız kardeşim yaşında — vicdan azabı — bir çocuğum vardı, ikinciyi yaptım
    studio(ctx, t, 0.4 if t < SEG[3] else 1.0)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.8, laugh=t > SEG[3] + 0.5)
    kadin(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.2)
    vignette(ctx)
    tv = T("vicdan", SEG[2], SEG[2] + 7)
    if t < tv:
        bubble(ctx, 540, 450, 820, 150, (700, 600)); text(ctx, "KIZ KARDEŞİM YAŞINDA!", 540, 470, 50, INK, None)
    elif t < SEG[3]:
        pop_text(ctx, t, tv, "VİCDAN AZABI ÇEKTİM", 540, 440, 70, "#ffffff")
    else:
        pop_text(ctx, t, SEG[3], "ÜSTÜNE BİR ÇOCUK DAHA!", 540, 440, 64, "#ffd23f")


def s_gece(ctx, t, ep):            # 3 sene sonra gece 2 — telefon elinde — ne yapıyorsun — wifi ışınları zarar veriyor, telefon içeride dursun
    gece_bg(ctx, t, "02:00")
    ell(ctx, 330, 950, 100, 105); fs(ctx, "#6b3a1f", 6)
    head(ctx, 330, 960, 0.75, "#f2c29b", 0.0, (0.5, 0), wide=1.2)
    head(ctx, 700, 960, 0.75, "#e3a77d", 0.0, (0.3, 0.3), hair="short", smile=0.3)
    yorgan(ctx)
    if t < T("wifi", SEG[5], SEG[5] + 3):
        phone_hand(ctx, 800, 900, 1.0, 1, "#2f3640", "#e3a77d")
        ctx.set_source_rgba(0.6, 0.8, 1, 0.25); ell(ctx, 760, 900, 120, 120); ctx.fill()
    vignette(ctx)
    if t < T("ne", SEG[4] + 6, SEG[4] + 11):
        pop_text(ctx, t, SEG[4], "3 SENE SONRA, GECE 2", 540, 520, 68, "#ffffff")
    elif t < SEG[5]:
        pop_text(ctx, t, T("ne", SEG[4] + 6, SEG[4] + 11), "NE YAPIYORSUN SEN?", 540, 520, 70, "#ffd23f")
    else:
        pop_text(ctx, t, T("wifi", SEG[5], SEG[5] + 3), "WİFİ IŞINLARI ZARARLI!", 540, 520, 64, "#ffd23f")


def s_ihbar(ctx, t, ep):           # Saat 5'te arkadaşım: Facebook'tan 101 tane bıyıklı adam eklemiş
    gece_bg(ctx, t, "05:00")
    def scr(c):
        c.set_source_rgb(*rgb("#e9ebee")); c.paint()
        rrect(c, -270, -330, 540, 80, 0); fs(c, "#3b5998", 0); text(c, "ARKADAŞ İSTEKLERİ", 0, -280, 30, "#ffffff", None)
        n = int(min(101, max(0, (t - T("101", SEG[6], SEG[6] + 6) + 0.5) * 60)))
        for i in range(min(n, 12)):
            biyikli(c, -150 + (i % 4) * 100, -170 + (i // 4) * 110, 40)
        text(c, "+%d" % n, 0, 230, 56, PAL["red"], None)
    phone_photo(ctx, 540, 960, 1.0, t, SEG[6], scr)
    vignette(ctx)
    if t > T("bıyıklı", SEG[6], SEG[6] + 8):
        pop_text(ctx, t, T("bıyıklı", SEG[6], SEG[6] + 8), "101 BIYIKLI ADAM!", 540, 470, 74, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[6], "TOK TOK TOK!", 540, 470, 80, "#ffffff")


def s_mesajlar(ctx, t, ep):        # Telefonunu aldım, instagram beyaz ekran — aşağı yukarı — 3 sene önceki mesajlar takır takır
    gece_bg(ctx, t, "05:10")
    gel = t > SEG[9]
    def scr(c):
        c.set_source_rgb(*rgb("#ffffff")); c.paint()
        rrect(c, -270, -330, 540, 80, 0); fs(c, "#c13584", 0); text(c, "MESAJLAR", 0, -280, 32, "#ffffff", None)
        if gel:
            k = (t - SEG[9]) * 3
            for i in range(8):
                yy = -200 + i * 70 - (k * 70) % 70
                rrect(c, -220 + (i % 2) * 60, yy, 380, 50, 16); fs(c, "#efefef" if i % 2 else "#dcf8c6", 3)
    phone_photo(ctx, 540, 960, 1.0, t, SEG[7], scr)
    vignette(ctx)
    if t < SEG[8]:
        pop_text(ctx, t, SEG[7], "TELEFONU ALDIM!", 540, 470, 80, "#ffffff")
    elif t < SEG[9]:
        pop_text(ctx, t, SEG[8], "BEN BİLMEM ÖYLE", 540, 470, 74, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[9], "TAKIR TAKIR TAKIR!", 540, 470, 80, "#ffd23f")


def s_oksijen(ctx, t, ep):         # Mesajlar ne? — Oksijeni bilmem ama kokun şart — etkileyici lan
    bg_burst(ctx, "#ff9ec4", "#b84a7a")
    if t < SEG[11]:
        pop_text(ctx, t, SEG[10], "MESAJLAR NE?", 540, 800, 100, "#ffffff")
    else:
        ctx.save(); ctx.translate(540, 820); ctx.rotate(-0.04)
        rrect(ctx, -440, -170, 880, 340, 50); fs(ctx, "#ffffff", 8)
        text(ctx, "OKSİJENİ BİLMEM", 0, -40, 74, INK, None); text(ctx, "AMA KOKUN ŞART!", 0, 70, 74, PAL["red"], None)
        ctx.restore()
        for k in range(6):
            heart(ctx, 160 + k * 150, 1150 + 30 * math.sin(t * 4 + k), 34)
        if t > SEG[12]:
            pop_text(ctx, t, SEG[12], "ETKİLEYİCİ LAN!", 540, 360, 90, "#ffd23f")
    vignette(ctx)


def s_final(ctx, t, ep):           # 12 senedir bana böyle şeyler yazmadın — beni dövmen lazım — ekmeğime yağ sürdün, boşanıyorum
    studio(ctx, t, 1.0)
    host(ctx, 300, 880, 1.0, t, 0.0, look=(0.6, 0), smile=1.0, laugh=True)
    kadin(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.6)
    vignette(ctx)
    if t < SEG[14]:
        pop_text(ctx, t, SEG[13], "12 SENEDİR BANA YAZMADIN!", 540, 440, 58, "#ffd23f")
    elif t < SEG[15]:
        pop_text(ctx, t, SEG[14], "GÜLÜYORUM…", 540, 440, 86, "#ffffff")
    else:
        pop_text(ctx, t, SEG[15], "EKMEĞİME YAĞ SÜRDÜN!", 540, 420, 66, "#ffd23f")
        if t > T("boşuyorum", SEG[15], SEG[15] + 3):
            pop_text(ctx, t, T("boşuyorum", SEG[15], SEG[15] + 3), "BOŞANIYORUM!", 540, 540, 80, "#ffffff")
    if t > ep.end - 1.0:
        text(ctx, "Siz olsanız ne yapardınız?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[2] - 0.05, s_guven), (SEG[4] - 0.05, s_gece), (SEG[6] - 0.05, s_ihbar),
          (SEG[7] - 0.05, s_mesajlar), (SEG[10] - 0.05, s_oksijen), (SEG[13] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
