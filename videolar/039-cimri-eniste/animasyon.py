import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7633403832302718215"
FIX = {"Asancan": "Hasan Can", "kuzeyinde": "kuzenim de", "adımda": "adım", "işe": "iş", "Kuyumcu": "kuyumcu"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 54.95, FIX)
HOOK = ("Nişanda yüzüğü kesti…", "TEPSİYE 10 LİRA KOYDU!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
HOST = {2, 5, 6, 10, 14, 16, 18, 20}
ORH = {1, 3, 19, 22}


def tag(i):
    return "H" if i in HOST else ("O" if i in ORH else "E")


IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, tag(i)) for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
ME = lambda t: ep.M(t) if who(t) == "E" else 0.0
MO = lambda t: ep.M(t) if who(t) == "O" else 0.0


def ebru(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#5a3a2e"); k.setdefault("hair", "#a77a4a"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, ME(t) if m is None else m, **k)


def orhan(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#242428")
    groom(ctx, x, y, s, t, MO(t) if m is None else m, **k)


def eniste(ctx, x, y, s, t, m=0.0, **k):
    k.setdefault("shirt", "#8a8f96")
    groom(ctx, x, y, s, t, m, **k)
    ctx.save(); ctx.translate(x, y - 25 * s); ctx.scale(s, s)          # bıyık
    ctx.move_to(-45, 20); ctx.curve_to(-20, 0, 20, 0, 45, 20); ctx.curve_to(20, 12, -20, 12, -45, 20); fs(ctx, "#3a2a22", 4)
    ctx.restore()


def para(ctx, x, y, s, lab, rot=0.0, col="#8fc98a"):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -110, -55, 220, 110, 10); fs(ctx, col, 6)
    ell(ctx, 0, 0, 34, 34); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    text(ctx, lab, 0, 16, 46, INK, None)
    ctx.restore()


def tepsi(ctx, x, y, s, t, cut=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ell(ctx, 0, 0, 220, 60); fs(ctx, "#d8b24a", 7); ell(ctx, 0, -6, 180, 42); fs(ctx, "#e9c763", 4)
    ctx.set_source_rgb(*rgb("#d2232a")); ctx.set_line_width(10)
    if cut:
        ctx.move_to(-90, -40); ctx.curve_to(-60, -10, -30, -30, -12, -20); ctx.stroke()
        ctx.move_to(90, -40); ctx.curve_to(60, -10, 30, -30, 12, -20); ctx.stroke()
    else:
        ctx.move_to(-90, -40); ctx.curve_to(-40, 0, 40, -60, 90, -40); ctx.stroke()
    for sx in (-90, 90):
        ctx.arc(sx, -50, 26, 0, 2 * math.pi); ctx.set_line_width(12); ctx.set_source_rgb(*rgb(INK)); ctx.stroke_preserve()
        ctx.set_line_width(7); ctx.set_source_rgb(*rgb("#ffd23f")); ctx.stroke()
    ctx.restore()


def nisan_bg(ctx, t):
    hall_bg(ctx, t, banner="NİŞANIMIZA HOŞ GELDİNİZ", wall="#6a3b5c")


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):          # Nişanımızda Orhan'ın eniştesi yüzüklerimizi kesti — Orhan benim adım
    studio(ctx, t, 0.3)
    ebru(ctx, 300, 900, 0.95, t, look=(0.6, 0), smile=0.6)
    orhan(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.6)
    tepsi(ctx, 540, 640, 0.9, t)
    vignette(ctx)
    pop_text(ctx, t, 0.5, "YÜZÜKLERİ ENİŞTE KESTİ", 540, 430, 64, "#ffd23f")


def s_kuyumcu(ctx, t, ep):        # Ne iş yapıyorsun? Kuyumcuyum — Orhanlar Kayserili — emin misin Ebru? — hem Kayserili hem kuyumcu
    studio(ctx, t, 0.4 if t < SEG[6] else 0.9)
    host(ctx, 290, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.7, laugh=t > SEG[6] + 1.0)
    orhan(ctx, 610, 920, 0.85, t, look=(-0.5, 0), smile=0.6)
    ebru(ctx, 870, 930, 0.85, t, look=(-0.5, 0), smile=0.7)
    vignette(ctx)
    if t < SEG[3]:
        pop_text(ctx, t, SEG[2], "NE İŞ YAPIYORSUN?", 540, 420, 70, "#ffffff")
    elif t < SEG[4]:
        pop_text(ctx, t, SEG[3], "KUYUMCU!", 540, 420, 96, "#ffd23f")
    elif t < SEG[5]:
        pop_text(ctx, t, SEG[4], "ÜSTELİK KAYSERİLİ!", 540, 420, 72, "#ffd23f")
    elif t < SEG[6]:
        pop_text(ctx, t, SEG[5], "EMİN MİSİN EBRU?", 540, 420, 76, "#ffffff")
    else:
        pop_text(ctx, t, SEG[6], "HEM KAYSERİLİ HEM KUYUMCU!", 540, 420, 54, "#ffd23f")


def s_on_lira(ctx, t, ep):        # Makas kesmiyor — cebinden 10 lira çıkarıp tepsiye koydu — 10 lira mı? — biz Kayseriliyiz ya
    nisan_bg(ctx, t)
    ebru(ctx, 220, 960, 0.8, t, 0.0, look=(0.5, 0), smile=0.6 if t < SEG[9] else -0.3, wide=1.3 if t > SEG[9] else 1.0)
    orhan(ctx, 400, 960, 0.8, t, 0.0, look=(0.5, 0), smile=0.6 if t < SEG[9] else -0.3)
    eniste(ctx, 800, 960, 0.9, t, MO(t) * 0 + (ep.M(t) if SEG[13] <= t else 0.0), look=(-0.6, 0.2), smile=0.8)
    tepsi(ctx, 560, 1180, 0.8, t, cut=t > SEG[8] + 2.0)
    if t < SEG[9]:
        ctx.save(); ctx.translate(560, 1100); ctx.rotate(0.3 * math.sin(t * 12))      # makas
        for sg in (-1, 1):
            ctx.save(); ctx.rotate(sg * 0.25); rrect(ctx, -8, -120, 16, 120, 6); fs(ctx, "#c9cdd2", 5)
            ell(ctx, 0, 20, 26, 26); ctx.set_line_width(8); ctx.set_source_rgb(*rgb(INK)); ctx.stroke(); ctx.restore()
        ctx.restore()
    else:
        k = min(1, (t - SEG[9] - 1.0) / 0.8)
        if k > 0:
            para(ctx, 800 - 240 * ease(k), 760 + 400 * ease(k), 0.9, "10 ₺", rot=0.2)
    vignette(ctx)
    if t < SEG[9]:
        pop_text(ctx, t, SEG[8], "MAKAS KESMEYE GELDİ…", 540, 620, 64, "#ffffff")
    elif t < SEG[10]:
        pop_text(ctx, t, SEG[9], "CEBİNDEN ÇIKARDI…", 540, 620, 70, "#ffffff")
    elif t < SEG[13]:
        pop_text(ctx, t, SEG[10], "10 LİRA?!", 540, 620, 120, "#ffd23f")
    else:
        bubble(ctx, 600, 600, 820, 140, (790, 720))
        text(ctx, "BİZ KAYSERİLİYİZ YA!", 600, 620, 54, INK, None)


def s_studyo(ctx, t, ep):         # Ne zaman? Temmuz — bugünün parası 10 TL — enişte ne iş yapıyor? müteahhit — en cimri hikaye
    studio(ctx, t, 0.6 if t < SEG[19] else 1.0)
    host(ctx, 290, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.8, laugh=t > SEG[20])
    orhan(ctx, 610, 920, 0.85, t, look=(-0.5, 0), smile=0.7)
    ebru(ctx, 870, 930, 0.85, t, look=(-0.5, 0), smile=0.8)
    vignette(ctx)
    if t < SEG[16]:
        pop_text(ctx, t, SEG[14], "NİŞAN NE ZAMAN? TEMMUZ!", 540, 420, 60, "#ffffff")
    elif t < SEG[18]:
        para(ctx, 540, 560, 1.0, "10 ₺", rot=-0.08)
        pop_text(ctx, t, SEG[16], "BUGÜNÜN PARASI!", 540, 400, 76, "#ffd23f")
    elif t < SEG[19]:
        pop_text(ctx, t, SEG[18], "ENİŞTE NE İŞ YAPIYOR?", 540, 420, 64, "#ffffff")
    elif t < SEG[20]:
        ctx.save(); ctx.translate(540, 560); ctx.rotate(-0.15)
        rrect(ctx, -280, -80, 560, 160, 18); ctx.set_source_rgba(0.9, 0.2, 0.2, 0.15); ctx.fill_preserve()
        ctx.set_source_rgb(*rgb("#e8433f")); ctx.set_line_width(12); ctx.stroke()
        text(ctx, "MÜTEAHHİT!", 0, 28, 84, "#e8433f", None); ctx.restore()
    else:
        pop_text(ctx, t, SEG[20], "DUYDUĞUM EN CİMRİ HİKAYE", 540, 420, 56, "#ffd23f")


def s_deste(ctx, t, ep):          # Durumu kurtarmak için cebinden deste çıkardı — kamera kayıtları: 200 koyup desteyi geri cebine atıyor
    nisan_bg(ctx, t)
    cam = t > SEG[23]
    eniste(ctx, 700, 960, 1.0, t, 0.0, look=(-0.5, 0.2), smile=0.6)
    tepsi(ctx, 420, 1180, 0.8, t, cut=True)
    para(ctx, 380, 1150, 0.45, "10", rot=0.2)
    if t < SEG[23] + 2.0:
        for k in range(6):
            para(ctx, 440 + k * 8, 880 - k * 14, 1.0, "200", rot=-0.1, col="#e0a6c8")
    else:
        k = min(1, (t - SEG[23] - 2.0) / 0.6)
        para(ctx, 440, 880 + 280 * ease(k), 0.9, "200", rot=0.1, col="#e0a6c8")
        if t > SEG[23] + 3.0:
            j = min(1, (t - SEG[23] - 3.0) / 0.5)
            for kk in range(5):
                para(ctx, 440 + 400 * ease(j) + kk * 8, 880 + 160 * ease(j) - kk * 14, 1.0 * (1 - 0.6 * j), "200", rot=-0.1, col="#e0a6c8")
    if cam:
        ctx.set_source_rgba(0.1, 0.2, 0.1, 0.25); ctx.paint()
        ctx.set_source_rgba(1, 1, 1, 0.08)
        for y in range(0, H, 8):
            ctx.rectangle(0, y, W, 2); ctx.fill()
        if int(t * 2) % 2 == 0:
            ell(ctx, 120, 64, 22, 22); fs(ctx, "#e8433f", 3)
        text(ctx, "REC  KAMERA 3", 330, 80, 46, "#ffffff", INK, 5)
    vignette(ctx)
    if t < SEG[22]:
        pop_text(ctx, t, SEG[21], "BİR DESTE ÇIKARDI!", 540, 620, 70, "#ffd23f")
    elif not cam:
        pop_text(ctx, t, SEG[22], "GERÇEKTEN!", 540, 620, 76, "#ffffff")
    elif t > SEG[23] + 3.0:
        pop_text(ctx, t, SEG[23] + 3.0, "DESTE GERİ CEBE!", 540, 620, 76, "#ffd23f")


def s_final(ctx, t, ep):          # Kuzenim hala "makas kesmiyor" diyor — bizde beklerler — o zaman nişanlanmayın dedi
    studio(ctx, t, 1.0 if t > SEG[26] + 0.6 else 0.5)
    host(ctx, 290, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.9, laugh=t > SEG[26] + 0.8)
    orhan(ctx, 610, 920, 0.85, t, look=(-0.5, 0), smile=0.8)
    ebru(ctx, 870, 930, 0.85, t, look=(-0.5, 0), smile=0.8)
    vignette(ctx)
    if t < SEG[26]:
        pop_text(ctx, t, SEG[24], "MAKAS HÂLÂ KESMİYOR!", 540, 420, 66, "#ffffff")
    else:
        pop_text(ctx, t, SEG[26], "O ZAMAN NİŞANLANMAYIN!", 540, 420, 62, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Sizin nişanda ne takıldı?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[2] - 0.05, s_kuyumcu), (SEG[8] - 0.05, s_on_lira), (SEG[14] - 0.05, s_studyo),
          (SEG[21] - 0.05, s_deste), (SEG[24] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
