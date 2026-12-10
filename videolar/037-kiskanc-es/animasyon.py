import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7551790651126402322"
FIX = {"tane": "iki", "sende": "sen de", "Rüyazda": "Rüyanda", "indin": "yedin", "yıraş": "viraj", "volümlü": "hacimli"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 56.3, FIX)
HOOK = ("Kocama 'sen de çık' dediler…", "KISKANÇ EŞİN TEPKİSİ!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
HOST = {9, 15, 17, 18}
HUS = {10, 11, 12, 13, 14}


def tag(i):
    return "H" if i in HOST else ("K" if i in HUS else "E")


IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, tag(i)) for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
ME = lambda t: ep.M(t) if who(t) == "E" else 0.0
MK = lambda t: ep.M(t) if who(t) == "K" else 0.0


def es(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#b8ab92"); k.setdefault("hair", "#2a1d17"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, ME(t) if m is None else m, **k)


def koca(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#2b2b2e")
    groom(ctx, x, y, s, t, MK(t) if m is None else m, **k)


def kizlar(ctx, t, x, y, s, wink=0.0):
    bride(ctx, x, y, s, t, 0.3 * (math.sin(t * 9) > 0) * wink, shirt="#d9668a", hair="#c9a35a", collar=False, smile=0.9, look=(0.5, 0))
    bride(ctx, x + 170 * s, y + 10, s, t, 0.0, shirt="#5fa0b8", hair="#5a3825", collar=False, smile=0.9, look=(0.5, 0))


def cafe_bg(ctx, t):
    bg_flat(ctx, "#3b2a3f")
    for k in range(7):
        x = 80 + k * 150
        ctx.set_source_rgb(*rgb("#ffd27a")); ell(ctx, x, 140 + 20 * math.sin(k), 16, 16); ctx.fill()
        ctx.set_source_rgba(1, 0.85, 0.4, 0.15); ell(ctx, x, 150, 60, 60); ctx.fill()
    ctx.rectangle(0, 1180, W, 740); ctx.set_source_rgb(*rgb("#6b4a33")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def mic(ctx, x, y):
    ctx.set_source_rgb(*rgb("#555555")); ctx.rectangle(x - 5, y, 10, 420); ctx.fill()
    ell(ctx, x, y, 22, 30); fs(ctx, "#333333", 5)


def nota(ctx, x, y, t, k):
    ph = (t * 0.6 + k * 0.3) % 1
    text(ctx, "♪", x + math.sin(t * 2 + k) * 40, y - ph * 300, 60, "#ffd23f", INK, 5)


def yatak_bg(ctx, t, night=True):
    bg_flat(ctx, "#1f2a4a" if night else "#f1e2bf")
    rrect(ctx, 760, 260, 220, 260, 12); fs(ctx, "#0f1830" if night else "#bfe3f2", 7)
    if night:
        ell(ctx, 870, 340, 40, 40); fs(ctx, "#fff3b0", 4)
    else:
        ell(ctx, 870, 360, 50, 50); fs(ctx, "#ffd23f", 4)
    rrect(ctx, 80, 1050, 920, 260, 30); fs(ctx, "#8a5a3c", 7)
    rrect(ctx, 110, 980, 860, 160, 40); fs(ctx, "#e7e2ff" if night else "#ffffff", 6)
    hatch(ctx, 0, 0, W, H, 0.05)


def yorgan(ctx, night=True):
    ctx.move_to(100, 1180); ctx.curve_to(300, 1080, 700, 1080, 980, 1180); ctx.line_to(980, 1300); ctx.line_to(100, 1300); ctx.close_path()
    fs(ctx, "#6d7fc4" if night else "#d9a35f", 7)


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):          # Eşimin sesi çok güzeldir, kafede çıkar söylerdi
    studio(ctx, t, 0.3)
    es(ctx, 300, 900, 0.95, t, look=(0.6, 0), smile=0.5)
    koca(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.9)
    vignette(ctx)
    pop_text(ctx, t, 0.3, "EŞİMİN SESİ ÇOK GÜZEL", 540, 450, 66, "#ffd23f")


def s_kafe(ctx, t, ep):           # Arkamda iki kız — sen de çık sen de çık diyorlarmış
    cafe_bg(ctx, t)
    rrect(ctx, 560, 1100, 460, 90, 10); fs(ctx, "#2a1b20", 6)
    mic(ctx, 690, 760)
    koca(ctx, 820, 900, 0.85, t, 0.25 + 0.25 * math.sin(t * 8), look=(-0.3, -0.2), smile=1.0, sleepy=0.5)
    for k in range(3):
        nota(ctx, 820, 640, t, k)
    kizlar(ctx, t, 90, 960, 0.78, wink=1.0 if t > SEG[2] else 0.0)
    es(ctx, 430, 1000, 0.85, t, 0.0, look=(0.6, 0), smile=0.6)
    rrect(ctx, 200, 1300, 400, 40, 10); fs(ctx, "#a0704a", 5)
    vignette(ctx)
    if t < SEG[2]:
        pop_text(ctx, t, SEG[1], "ARKAMDA İKİ KIZ…", 540, 420, 72, "#ffffff")
    else:
        bubble(ctx, 230, 600, 440, 130, (160, 720))
        text(ctx, "SEN DE ÇIK!", 230, 620, 52, PAL["red"], None)
        if t > SEG[3]:
            pop_text(ctx, t, SEG[3], "KAŞ GÖZ YAPIYORLAR!", 540, 420, 66, "#ffd23f")


def s_fisilti(ctx, t, ep):        # Kocası söylüyor — bana mı söylüyorsun? — hangi kız göster — korktu
    cafe_bg(ctx, t)
    angry = 0.0 if t < SEG[5] else 0.9
    es(ctx, 330, 960, 0.95, t, look=(0.6, 0), angry=angry, smile=-0.5 if angry else 0.3, glow=False)
    sc = t > SEG[7]
    koca(ctx, 780, 960, 0.95, t, 0.0 if who(t) != "E" or t < SEG[4] else 0.0, look=(-0.6, 0), smile=-0.6 if sc else 0.6, wide=1.4 if sc else 1.0)
    if t >= SEG[5]:
        for k in range(5):
            ph = (t * 1.5 + k / 5) % 1
            ctx.set_source_rgba(1, 0.4 + 0.3 * ph, 0.1, 0.9 * (1 - ph)); ell(ctx, 190 + k * 70, 620 - ph * 220, 40, 64); ctx.fill()
    if sc:
        for k in range(3):
            ctx.set_source_rgba(0.5, 0.8, 1, 0.9); ell(ctx, 900 + k * 25, 640 + ((t * 300 + k * 40) % 80), 9, 14); ctx.fill()
    vignette(ctx)
    if t < SEG[5]:
        bubble(ctx, 560, 440, 860, 230, (760, 620))
        text(ctx, "ARKADAKİ KIZLAR", 560, 420, 64, INK, None)
        text(ctx, "BANA KAŞ GÖZ YAPIYOR", 560, 500, 56, PAL["red"], None)
    elif t < SEG[6]:
        pop_text(ctx, t, SEG[5], "BUNU BANA MI SÖYLÜYORSUN?!", 540, 420, 56, "#ffffff")
    elif t < SEG[7]:
        pop_text(ctx, t, SEG[6], "HANGİ KIZ? GÖSTER!", 540, 420, 72, PAL["red"])
    else:
        pop_text(ctx, t, SEG[7], "DUR DUR! TAMAM!", 540, 420, 78, "#9fd6ff")


def s_studyo(ctx, t, ep):         # Ben çok kıskancım — en saçma neyi kıskandı?
    studio(ctx, t, 0.5)
    es(ctx, 240, 920, 0.85, t, look=(0.5, 0), smile=0.7)
    koca(ctx, 540, 920, 0.85, t, look=(0.5, 0), smile=0.8)
    host(ctx, 860, 880, 0.95, t, MH(t), look=(-0.6, 0), smile=0.6)
    vignette(ctx)
    if t < SEG[9]:
        pop_text(ctx, t, SEG[8], "BEN ÇOK KISKANCIM", 540, 440, 76, "#ffffff")
    else:
        pop_text(ctx, t, SEG[9], "EN SAÇMA NEYİ?", 540, 440, 76, "#ffd23f")


def s_ruya(ctx, t, ep):           # Gece rüya görmüş: rüyanda aldatıyorsun
    yatak_bg(ctx, t, True)
    ell(ctx, 380, 950, 100, 105); fs(ctx, "#2a1d17", 6)
    head(ctx, 380, 960, 0.75, "#f2c29b", 0.0, (0, 0), closed=True)
    head(ctx, 700, 960, 0.75, "#e3a77d", 0.0, (0, 0), closed=True, hair="short")
    yorgan(ctx, True)
    zz(ctx, 780, 840, t)
    bubble(ctx, 360, 520, 520, 330, (380, 860), fill="#f6f0ff")
    ctx.save(); ctx.rectangle(110, 370, 500, 300); ctx.clip()
    koca(ctx, 300, 600, 0.38, t, 0.0, smile=1.0)
    bride(ctx, 420, 600, 0.38, t, 0.0, shirt="#d9668a", hair="#c9a35a", collar=False, smile=0.9)
    heart(ctx, 360, 470, 26)
    ctx.restore()
    vignette(ctx)
    if t > SEG[11]:
        pop_text(ctx, t, SEG[11], "RÜYAMDA ALDATTIN!", 540, 230, 72, "#ffd23f")
    elif t > SEG[10]:
        pop_text(ctx, t, SEG[10], "ORTADA HİÇBİR ŞEY YOK", 540, 230, 60, "#ffffff")


def s_pat(ctx, t, ep):            # Ertesi gün geliyor, pat diye vuruyor — ne oldu? — sen böyle yaptın
    yatak_bg(ctx, t, False)
    k = (t - SEG[13] - 1.2)
    hit = 0 <= k < 0.6
    koca(ctx, 700, 960, 0.9, t, look=(-0.6, 0), smile=-0.5 if t > SEG[13] + 1.2 else 0.6, wide=1.5 if t > SEG[13] + 1.2 else 1.0)
    es(ctx, 300, 960, 0.9, t, look=(0.6, 0), angry=0.9, smile=-0.6)
    sw = min(1, max(0, (t - SEG[13] - 0.8) / 0.4))
    ctx.save(); ctx.translate(420, 760); ctx.rotate(-1.2 + 1.6 * ease(sw))
    rrect(ctx, 20, -60, 230, 120, 40); fs(ctx, "#ffffff", 7); ctx.restore()
    if t > SEG[13] + 1.2:
        for a in range(4):
            aa = t * 4 + a * 1.57
            text(ctx, "*", 700 + math.cos(aa) * 110, 640 + math.sin(aa) * 40, 50, "#ffd23f", INK, 4)
    vignette(ctx)
    if t < SEG[13] + 1.2:
        pop_text(ctx, t, SEG[13], "ERTESİ SABAH…", 540, 400, 72, "#ffffff")
    elif t < SEG[14]:
        pop_text(ctx, t, SEG[13] + 1.2, "PAT!", 540, 400, 120, PAL["red"])
    else:
        pop_text(ctx, t, SEG[14], "RÜYADA YAPTIN!", 540, 400, 76, "#ffd23f")


def s_final(ctx, t, ep):          # Host: kafayı mı yedin? — ses de hacimli — sen kimsin, viraj alıyor
    studio(ctx, t, 0.9)
    es(ctx, 240, 920, 0.85, t, look=(0.5, 0), smile=0.7)
    koca(ctx, 540, 920, 0.85, t, look=(0.5, 0), smile=0.9)
    host(ctx, 860, 880, 0.95, t, MH(t), look=(-0.6, 0), smile=0.8, laugh=t > SEG[18] + 2)
    vignette(ctx)
    if t < SEG[16]:
        pop_text(ctx, t, SEG[15], "KAFAYI MI YEDİN?!", 540, 440, 76, "#ffffff")
    elif t < SEG[17]:
        pop_text(ctx, t, SEG[16], "NİYE BANA SÖYLÜYORSUN?", 540, 440, 62, "#ffffff")
    elif t < SEG[18]:
        pop_text(ctx, t, SEG[17], "SES DE HACİMLİ!", 540, 440, 76, "#ffd23f")
        for k in range(3):
            nota(ctx, 540, 760, t, k)
    else:
        pop_text(ctx, t, SEG[18], "SEN KİMSİN?!", 540, 440, 86, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Sizin eşiniz de kıskanç mı?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[1] - 0.05, s_kafe), (SEG[4] - 0.05, s_fisilti), (SEG[8] - 0.05, s_studyo),
          (SEG[10] - 0.05, s_ruya), (SEG[13] - 0.05, s_pat), (SEG[15] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
