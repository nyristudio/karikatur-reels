import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7410544379019988229"
FIX = {"yakabılar": "kutular", "sendesin": "sensin", "şakır": "sugar", "mami": "mommy", "dadi": "daddy", "içeri": "işler"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 34.95, FIX)
HOOK = ("Askerdeki sevgilisi…", "PARA KİMİNMİŞ?!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
HOST = {4, 6, 8, 9}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "K") for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MK = lambda t: ep.M(t) if who(t) == "K" else 0.0


def kiz(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#7a3b8c"); k.setdefault("hair", "#3a2418"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, MK(t) if m is None else m, **k)


def asker(ctx, x, y, s, t, **k):
    groom(ctx, x, y, s, t, 0.0, shirt="#5c6b3a", **k)
    ctx.save(); ctx.translate(x, y - 75 * s); ctx.scale(s, s)
    ctx.move_to(-100, 0); ctx.curve_to(-100, -90, 100, -90, 100, 0); ctx.close_path(); fs(ctx, "#4b5730", 6)
    ctx.restore()


def teyze(ctx, x, y, s, t, **k):
    bride(ctx, x, y, s, t, 0.0, shirt="#b5523b", hair="#bdbdbd", collar=False, **k)


def kutu(ctx, x, y, s, col, rib="#ffd23f"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -70, -60, 140, 120, 10); fs(ctx, col, 6)
    ctx.set_source_rgb(*rgb(rib)); ctx.rectangle(-10, -60, 20, 120); ctx.fill(); ctx.rectangle(-70, -10, 140, 20); ctx.fill()
    ell(ctx, -18, -70, 22, 14); fs(ctx, rib, 4); ell(ctx, 18, -70, 22, 14); fs(ctx, rib, 4)
    ctx.restore()


def para(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -90, -45, 180, 90, 8); fs(ctx, "#8fc98a", 5); text(ctx, "₺", 0, 16, 44, INK, None); ctx.restore()


# ------------------------------------------------------------------ sahneler
def s_hediye(ctx, t, ep):          # Askerde erkek arkadaşım, hiç buluşmadık — sürekli pahalı hediyeler
    room_bg(ctx, t)
    kiz(ctx, 330, 900, 1.0, t, look=(0.5, 0), smile=0.9)
    if t < SEG[1]:
        bubble(ctx, 780, 600, 360, 300, (520, 760), fill="#f4f0e4")
        ctx.save(); ctx.rectangle(605, 455, 350, 290); ctx.clip()
        asker(ctx, 780, 610, 0.6, t, smile=0.8); ctx.restore()
        pop_text(ctx, t, T("Askerde", 0, 1.5), "SEVGİLİ ASKERDE", 540, 340, 70, "#ffd23f")
    else:
        cols = ["#e8433f", "#4b7fc7", "#5aa05a", "#e0a6c8", "#e0b040"]
        for k in range(5):
            t0 = SEG[1] + k * 0.8
            if t > t0:
                u = min(1, (t - t0) / 0.4)
                kutu(ctx, 620 + (k % 3) * 170, 1100 - (k // 3) * 170 - 200 * (1 - ease(u)), 1.2, cols[k])
        pop_text(ctx, t, SEG[1], "HEDİYE YAĞMURU!", 540, 340, 80, "#ffd23f")
    vignette(ctx)


def s_mesaj(ctx, t, ep):           # Bir kadın mesaj attı: kuzenim misin — hayır, kız arkadaşıyım — kadın yüzük attı, 50 yaşında
    room_bg(ctx, t)
    def scr(c):
        c.set_source_rgb(*rgb("#f4f4f4")); c.paint()
        rrect(c, -190, -280, 340, 110, 24); fs(c, "#ffffff", 4)
        text(c, "KUZENİ MİSİN?", -20, -215, 30, INK, None)
        if t > T("Hayır", SEG[2], SEG[2] + 4) - 0.2:
            rrect(c, -150, -140, 340, 110, 24); fs(c, "#dcf8c6", 4)
            text(c, "SEVGİLİSİYİM!", 20, -75, 30, INK, None)
        if t > SEG[3]:
            rrect(c, -190, 0, 340, 200, 24); fs(c, "#ffffff", 4)
            ctx2 = c
            ctx2.arc(-40, 100, 50, 0, 2 * math.pi); ctx2.set_line_width(16); ctx2.set_source_rgb(*rgb(INK)); ctx2.stroke_preserve()
            ctx2.set_line_width(10); ctx2.set_source_rgb(*rgb("#ffd23f")); ctx2.stroke()
    phone_photo(ctx, 540, 900, 1.0, t, SEG[2], scr)
    vignette(ctx)
    if t > T("50", SEG[3], SEG[3] + 2):
        pop_text(ctx, t, T("50", SEG[3], SEG[3] + 2), "50 YAŞINDA KADIN!", 540, 300, 76, "#ffd23f")
    elif t > SEG[3]:
        pop_text(ctx, t, SEG[3], "YÜZÜK FOTOĞRAFI!", 540, 300, 76, "#ffffff")


def s_para(ctx, t, ep):            # Kadının bütün parasıyla hediye alıyormuş
    bg_burst(ctx, "#f5d36b", "#c98a2a")
    teyze(ctx, 300, 950, 0.95, t, look=(0.6, 0), smile=-0.3)
    asker(ctx, 780, 950, 0.95, t, smile=0.9)
    for k in range(6):
        ph = ((t - SEG[3]) * 0.8 + k / 6) % 1
        para(ctx, 380 + ph * 330, 700 - math.sin(ph * math.pi) * 200, 0.55, rot=ph * 4)
    vignette(ctx)
    pop_text(ctx, t, T("bütün", SEG[3], SEG[3] + 3), "HEDİYELER ONUN PARASIYLA!", 540, 340, 56, "#ffffff")


def s_studyo(ctx, t, ep):          # Host: aldatılan sensin — hayır ben aldatıldım — hediye alan sensin — çocuğum gibi seviyorum — git gide ilginçleşiyor — sugar mommy mi daddy mi
    studio(ctx, t, 0.5 if t < SEG[8] else 1.0)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.8, laugh=t > SEG[9] + 2.5)
    kiz(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.5, angry=0.5 if SEG[5] < t < SEG[6] else 0.0)
    vignette(ctx)
    if t < SEG[5]:
        pop_text(ctx, t, SEG[4], "ALDATILAN SENSİN!", 540, 440, 76, "#ffd23f")
    elif t < SEG[6]:
        pop_text(ctx, t, SEG[5], "HAYIR, BEN ALDATILDIM!", 540, 440, 62, "#ffffff")
    elif t < SEG[7]:
        pop_text(ctx, t, SEG[6], "HEDİYE ALAN SENSİN!", 540, 440, 70, "#ffd23f")
    elif t < SEG[8]:
        bubble(ctx, 540, 500, 760, 140, (600, 640)); text(ctx, "ÇOCUĞUM GİBİ SEVİYORUM!", 540, 520, 44, INK, None)
    elif t < SEG[9]:
        pop_text(ctx, t, SEG[8], "GİT GİDE İLGİNÇLEŞİYOR", 540, 440, 60, "#ffffff")
    else:
        pop_text(ctx, t, T("mami", SEG[9], SEG[9] + 2.5), "SUGAR MOMMY Mİ?", 540, 420, 70, "#ffd23f")
        if t > T("dadi", SEG[9], SEG[9] + 3.5):
            pop_text(ctx, t, T("dadi", SEG[9], SEG[9] + 3.5), "SUGAR DADDY Mİ?", 540, 540, 70, "#ffffff")
    if t > ep.end - 1.0:
        text(ctx, "Sizce kim kimi kandırmış?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_hediye), (SEG[2] - 0.05, s_mesaj), (T("bütün", SEG[3], SEG[3] + 3) - 0.3, s_para), (SEG[4] - 0.05, s_studyo)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
