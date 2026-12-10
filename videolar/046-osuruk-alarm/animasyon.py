import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7374476030838394117"
FIX = {"endiriyorsun": "uyandırıyorsun", "Cihan": "Can", "çarpısın": "çarpısı"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 43.45, FIX)
HOOK = ("11 yıllık evlilik…", "KARISINI BÖYLE UYANDIRIYOR!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
HOST = {3, 10, 16, 17, 20, 22}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "A") for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MA = lambda t: ep.M(t) if who(t) == "A" else 0.0


def koca(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#f2f2f2")
    groom(ctx, x, y, s, t, MA(t) if m is None else m, **k)


def gaz(ctx, x, y, t, t0, big=1.0):
    if t < t0:
        return
    k = min(1.6, (t - t0))
    for j in range(5):
        a = j * 1.25 + t
        r = (40 + 30 * k) * big
        ctx.set_source_rgba(0.55, 0.75, 0.3, max(0, 0.55 - 0.25 * k))
        ell(ctx, x + math.cos(a) * 50 * k * big, y - 60 * k * big + math.sin(a) * 30, r, r * 0.8); ctx.fill()
    text(ctx, "PRRRT!", x, y - 120 * big, 64 * big, "#9bd35a", INK, 7)


def yatak_bg(ctx, t, gece=True):
    bg_flat(ctx, "#25305a" if gece else "#f1e2bf")
    rrect(ctx, 760, 240, 220, 260, 12); fs(ctx, "#0f1830" if gece else "#bfe3f2", 7)
    ell(ctx, 870, 330, 40, 40); fs(ctx, "#fff3b0" if gece else "#ffd23f", 4)
    rrect(ctx, 80, 1050, 920, 260, 30); fs(ctx, "#8a5a3c", 7)
    rrect(ctx, 110, 980, 860, 160, 40); fs(ctx, "#ffffff", 6)
    hatch(ctx, 0, 0, W, H, 0.05)


def yorgan(ctx):
    ctx.move_to(100, 1180); ctx.curve_to(300, 1080, 700, 1080, 980, 1180); ctx.line_to(980, 1300); ctx.line_to(100, 1300); ctx.close_path()
    fs(ctx, "#6d7fc4", 7)


def es_yatar(ctx, t, uyan=False):
    ell(ctx, 330, 950, 100, 105); fs(ctx, "#2a1d17", 6)
    head(ctx, 330, 960, 0.75, "#f2c29b", 0.0, (0.4, 0) if uyan else (0, 0), closed=not uyan, wide=1.5 if uyan else 1.0, angry=0.6 if uyan else 0.0)


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):           # 11 yıldır evliyim, tuvalete girdiğini görmedim — sıçmıyor desem yeridir
    studio(ctx, t, 0.4 if t < SEG[1] else 1.0)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.8, laugh=t > SEG[1] + 0.8)
    koca(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.6)
    vignette(ctx)
    if t < SEG[1]:
        pop_text(ctx, t, 0.4, "11 YILDIR EVLİ", 540, 440, 86, "#ffd23f")
    elif t < SEG[3]:
        pop_text(ctx, t, SEG[1], "TUVALETE GİTMİYOR!", 540, 440, 72, "#ffffff")
    else:
        pop_text(ctx, t, SEG[3], "SEN NASILSIN?", 540, 440, 86, "#ffd23f")


def s_salon(ctx, t, ep):           # Yanında asla — evlendik 3. gün — yataktan kalkıp salona — hallediyorum, geri dönüyorum
    yatak_bg(ctx, t)
    es_yatar(ctx, t)
    gidis = T("salona", SEG[6], SEG[6] + 2)
    if t < gidis:
        head(ctx, 700, 960, 0.75, "#e3a77d", 0.0, (0, 0), closed=True, hair="short")
    else:
        ph = ((t - gidis) / 2.2) % 1
        x = 700 + 400 * math.sin(ph * math.pi)
        koca(ctx, x, 880, 0.8, t, 0.0, look=(1 if ph < 0.5 else -1, 0), smile=0.6)
        if 0.35 < ph < 0.65:
            gaz(ctx, 1000, 900, t, t - (ph - 0.35) * 2.2, 0.7)
    yorgan(ctx)
    vignette(ctx)
    if t < SEG[5]:
        pop_text(ctx, t, SEG[4], "YANINDA ASLA!", 540, 260, 84, "#ffd23f")
    elif t < gidis:
        pop_text(ctx, t, SEG[5], "EVLİLİĞİN 3. GÜNÜ…", 540, 260, 70, "#ffffff")
    else:
        pop_text(ctx, t, gidis, "GİZLİCE SALONA!", 540, 260, 78, "#ffd23f")


def s_gun(ctx, t, ep):             # 1-2-3 sonra dedim: kaç defa, hayvan ol — günde kaç defa? — gün gün
    bg_burst(ctx, "#f5d36b", "#c98a2a")
    koca(ctx, 540, 940, 1.05, t, look=(0, 0), smile=-0.2 if t < SEG[9] else 0.9, angry=0.5 if SEG[9] < t < SEG[10] else 0.0)
    for j in range(3):
        tj = SEG[8] + j * 0.5
        if t > tj:
            ctx.save(); ctx.translate(200 + j * 340, 560); ctx.rotate(-0.08 + j * 0.08)
            rrect(ctx, -110, -110, 220, 220, 14); fs(ctx, "#ffffff", 6); rrect(ctx, -110, -110, 220, 60, 0); fs(ctx, "#e8433f", 0)
            text(ctx, "%d. GÜN" % (j + 1), 0, 50, 54, INK, None); ctx.restore()
    vignette(ctx)
    if t < SEG[9]:
        pop_text(ctx, t, SEG[8], "1… 2… 3…", 540, 300, 90, "#ffffff")
    elif t < SEG[10]:
        pop_text(ctx, t, SEG[9], "HAYVAN OL HAYVAN!", 540, 300, 80, "#e8433f")
    elif t < SEG[11]:
        pop_text(ctx, t, SEG[10], "GÜNDE KAÇ DEFA?!", 540, 300, 80, "#ffffff")
    else:
        pop_text(ctx, t, SEG[11], "HAYIR! GÜN GÜN!", 540, 300, 84, "#ffffff")


def s_alarm(ctx, t, ep):           # En son: olmayacak böyle, başlayalım — uykusundan uyandırıyorum
    yatak_bg(ctx, t, gece=False)
    tp = T("uyandırıyorum", SEG[14], SEG[14] + 2) - 0.3
    es_yatar(ctx, t, uyan=t > tp + 0.4)
    head(ctx, 700, 960, 0.75, "#e3a77d", 0.0, (-0.4, 0), hair="short", smile=0.9)
    yorgan(ctx)
    gaz(ctx, 760, 1000, t, tp, 1.7)
    vignette(ctx)
    if t < SEG[14]:
        pop_text(ctx, t, SEG[13], "OLMAYACAK BÖYLE…", 540, 260, 76, "#ffffff")
    elif t < tp:
        pop_text(ctx, t, SEG[14], "BAŞLAYALIM!", 540, 260, 96, "#ffd23f")
    else:
        pop_text(ctx, t, tp + 0.2, "SABAH ALARMI!", 540, 260, 88, "#9bd35a")


def s_final(ctx, t, ep):           # Kadın tuvalete gitmiyor, sen niye uyandırıyorsun — haber vermek için değil, osurarak — osurukla fısıldayan — ...osurarak atarsın
    studio(ctx, t, 0.6 if t < SEG[19] else 1.0)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.8, laugh=t > SEG[19] + 0.4)
    koca(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.8)
    vignette(ctx)
    if t < SEG[18]:
        pop_text(ctx, t, SEG[17], "NİYE UYANDIRIYORSUN?", 540, 440, 64, "#ffffff")
    elif t < SEG[19]:
        pop_text(ctx, t, SEG[18], "HABER VERMİYORUM…", 540, 440, 70, "#ffffff")
    elif t < SEG[20]:
        pop_text(ctx, t, SEG[19], "OSURARAK UYANDIRIYORUM!", 540, 440, 60, "#9bd35a")
    elif t < SEG[22]:
        pop_text(ctx, t, SEG[20], "OSURUKLA FISILDAYAN!", 540, 440, 66, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[22], "ONU DA OSURARAK ATARSIN!", 540, 440, 58, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Sizde böyle biri var mı?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[4] - 0.05, s_salon), (SEG[8] - 0.05, s_gun), (SEG[13] - 0.05, s_alarm), (SEG[16] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
