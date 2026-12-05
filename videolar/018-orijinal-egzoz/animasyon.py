import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *

D = "/home/claude/aday7/7687574892530748693"
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 46.4, {})
HOOK = ("Polis: 'Hiçbir motorun", "EGZOZUNDAN SES ÇIKMAZ!'")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
COP_START = ("Olabilir", "Yıllardır", "Hiçbir", "gürültüsü", "Kesinlikle", "Lütfen", "Beyefendi")
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.15, s["w"][0][2].strip().rstrip(".,") in COP_START) for s in segs]


def who(t):
    for a, b, c in IV:
        if a <= t <= b:
            return "C" if c else "B"
    return None


MC = lambda t: ep.M(t) if who(t) == "C" else 0.0
MB = lambda t: ep.M(t) if who(t) == "B" else 0.0


def duo(ctx, t, cop_kw=None, bike_kw=None, shake=0.0, smoke=0.0):
    road_scene(ctx, t, sign="İZMİR 8 km")
    motorcycle(ctx, 930, 1480, 0.85, t, shake=shake, smoke=smoke)
    police(ctx, 290, 800, 1.35, t, MC(t), look=(0.6, 0), **(cop_kw or {}))
    biker(ctx, 790, 820, 1.3, t, MB(t), look=(-0.6, 0), **(bike_kw or {}))
    vignette(ctx)


def mute_icon(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, -30); ctx.line_to(-20, -30); ctx.line_to(30, -80); ctx.line_to(30, 80); ctx.line_to(-20, 30)
    ctx.line_to(-60, 30); ctx.close_path(); fs(ctx, PAL["cream"], 6)
    ctx.set_source_rgb(*rgb(PAL["red"])); ctx.set_line_width(16)
    ctx.move_to(-90, -90); ctx.line_to(90, 90); ctx.stroke()
    ctx.restore()


def steam(ctx, t, x, y, s):
    for k in range(3):
        ph = (t * 1.6 + k / 3) % 1
        ctx.set_source_rgba(1, 1, 1, 0.75 * (1 - ph))
        ell(ctx, x + (k - 1) * 90 * s, y - ph * 200 * s, (40 + 30 * ph) * s, (34 + 20 * ph) * s); ctx.fill()


def s1(ctx, t, ep):   # abi şaka mı yaptın? 1000'li, 1200 motor, sıralı 4 silindir
    duo(ctx, t, cop_kw=dict(smile=0.0), bike_kw=dict(wide=1.5))
    for i, (tok, lab) in enumerate((("1000", "1000'Lİ"), ("1200", "1200 MOTOR"), ("Sıralı", "4 SİLİNDİR"))):
        pop_text(ctx, t, T(tok), lab, 700, 380 + i * 100, 66, "#ffffff")


def s2(ctx, t, ep):   # olabilir. yıllardır geziyorum böyle. hiçbir motorun gürültüsü egzozdan çıkmaz.
    road_scene(ctx, t, sign="İZMİR 8 km")
    police(ctx, 540, 820, 1.5, t, MC(t), look=(0, 0), smile=0.0, point=0.6 if t > T("Hiçbir") else 0)
    if t > T("egzozdan") - 0.1:
        u = back_out(min(1, (t - T("egzozdan") + 0.1) / 0.3))
        ctx.save(); ctx.translate(540, 330); ctx.scale(u, u)
        rrect(ctx, -330, -150, 660, 300, 60); fs(ctx, PAL["cream"], 6)
        motorcycle(ctx, -60, 110, 0.38, t); mute_icon(ctx, 220, -10, 0.9)
        ctx.restore()
    vignette(ctx)


def s3(ctx, t, ep):   # abi orijinal ama — hiçbir motorun, kesinlikle — nasıl çıkmaz abi, vallahi bilmiyorsun
    duo(ctx, t, cop_kw=dict(point=1.0 if who(t) == "C" else 0, angry=0.3), bike_kw=dict(angry=0.5 if t > T("Nasıl") else 0, wide=1.3))
    pop_text(ctx, t, T("orijinal"), "ORİJİNAL!", 680, 230, 84, "#ffffff")
    if t > T("Kesinlikle"):
        pop_text(ctx, t, T("Kesinlikle"), "KESİNLİKLE.", 290, 360, 78, "#ffd23f")
    if t > T("bilmiyorsun"):
        pop_text(ctx, t, T("bilmiyorsun"), "BİLMİYORSUN ABİ!", 620, 360, 62, PAL["red"])


def s4(ctx, t, ep):   # hiçbir motorun... — binlik makine — bilen birini çağırın bari
    duo(ctx, t, cop_kw=dict(point=1.0 if who(t) == "C" else 0), bike_kw=dict(angry=0.6, sweat=t > T("bilen")))
    pop_text(ctx, t, T("Binlik"), "BİNLİK MAKİNE!", 620, 230, 68, "#ffffff")
    if t > T("bilen"):
        pop_text(ctx, t, T("bilen"), "BİLEN BİRİ?", 540, 380, 96, "#ffd23f")


def s5(ctx, t, ep):   # lütfen beyefendi — abi geriliyorum valla — gerilmeyeceksin
    tg = T("geriliyorum")
    duo(ctx, t, cop_kw=dict(angry=0.4, point=0.7 if who(t) == "C" else 0), bike_kw=dict(angry=1.0 if t > tg else 0.4))
    if t > tg:
        steam(ctx, t, 790, 520, 1.2)
        pop_text(ctx, t, tg, "GERİLİYORUM!", 620, 260, 76, PAL["red"])
    if t > T("Gerilmeyeceksin"):
        pop_text(ctx, t, T("Gerilmeyeceksin"), "GERİLMEYECEKSİN.", 290, 380, 60, "#ffffff")


def s6(ctx, t, ep):   # orijinal abi, binlik makine — egzoz olsa kork kork kork ses çıkartır, ortalığı yıkar
    tk = [T("kork", after=36.0), T("kork", after=36.6), T("kork", after=36.9)]
    shake = 1.0 if tk[0] <= t < 38.6 else 0.0
    duo(ctx, t, cop_kw=dict(), bike_kw=dict(angry=0.5, smile=0.3 if t > tk[0] else 0), shake=shake, smoke=shake)
    for i, k in enumerate(tk):
        pop_text(ctx, t, k, "KORK!", 220 + i * 320, 250 + (i % 2) * 90, 100, "#ffd23f", rot=-0.1 + i * 0.1)
    ty = T("yıkar")
    if t > ty:   # ekran sarsıntısı + çatlak
        ctx.set_source_rgba(1, 1, 1, max(0, 0.5 - (t - ty)))
        ctx.paint()
        pop_text(ctx, t, ty, "ORTALIĞI YIKAR!", 540, 520, 84, PAL["red"])


def s7(ctx, t, ep):   # ya abi orijinal diyorum valla sinirleniyorum ya
    road_scene(ctx, t, sign="İZMİR 8 km")
    biker(ctx, 540, 880, 1.6, t, MB(t), look=(0, 0), angry=1.0, sweat=True)
    steam(ctx, t, 540, 560, 1.4)
    pop_text(ctx, t, T("sinirleniyorum"), "SİNİRLENİYORUM!", 540, 300, 86, PAL["red"])
    vignette(ctx)


def s8(ctx, t, ep):   # bak bu egzoz vardı daha önce, kendi eski fotoğrafı — lütfen bana şunu göstermeyin
    duo(ctx, t, cop_kw=dict(angry=0.5, tablet=True), bike_kw=dict(smile=0.4))
    def photo(c):
        c.save(); c.translate(0, 120); motorcycle(c, 0, 0, 0.45, t); c.restore()
        text(c, "ESKİ HALİ", 0, -200, 40, INK, None)
    phone_photo(ctx, t, 660, 560, 0.9, T("Bak", after=41)) if False else phone_photo(ctx, 560, 400, 0.6, t, T("Bak", after=41), photo)
    tl = T("Lütfen", after=44)
    if t > tl:   # polisin eli telefonu iter
        k = min(1, (t - tl) / 0.3)
        ell(ctx, 720 - 140 * k, 420, 60, 70); fs(ctx, PAL["skin2"], 6)
        pop_text(ctx, t, T("göstermeyin"), "GÖSTERMEYİN!", 540, 1080, 76, "#ffffff")


SCENES = [(0, s1), (T("Olabilir") - 0.05, s2), (T("Abi", after=13.3) - 0.05, s3), (T("Hiçbir", after=21) - 0.05, s4),
          (T("Lütfen") - 0.05, s5), (T("Orijinal", after=32) - 0.05, s6), (T("Ya", after=38.5) - 0.05, s7),
          (T("Bak", after=41) - 0.1, s8)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
