"""105: Kanala düştü, korkuluk istiyor — 'kurbağa vak dedi'. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7714243407404682503"
ep = Episode(D + "/src.mp4", D + "/tr.json", 73.0, {"ertrapını": "etrafını", "çolluğumuz": "çoluğumuz", "çoluyumuz": "", "geçerkenek,": "geçerken,",
    "kurbalarımızdan": "kurbağalarımızdan", "vaktedem.": "vak dedi.", "Döldürü": "Düldülü", "amına": "a**na", "koyup.": "k*yim.", "iterledin,": "ittin,"})
HOOK = ("Kanala düştü…", "KURBAĞA \"VAK\" DEDİ!")
AMCA = {"tip": "yasli", "shirt": "#6b5a4a", "pants": "#3c3a3f"}

def kanal(ctx, t):
    sky_bg(ctx, 0.0)
    ctx.rectangle(0, 700, W, 300); ctx.set_source_rgb(*rgb("#8ab060")); ctx.fill()
    ctx.rectangle(0, 1000, W, 260); ctx.set_source_rgb(*rgb("#4a7a8a")); ctx.fill()
    for k in range(6):
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(5); x = (k * 200 + t * 50) % W
        ctx.move_to(x, 1080 + 20 * (k % 2)); ctx.line_to(x + 80, 1080 + 20 * (k % 2)); ctx.stroke()
    ctx.rectangle(0, 1260, W, 660); ctx.set_source_rgb(*rgb("#9a8a6a")); ctx.fill(); hatch(ctx, 0, 0, W, H, 0.04)

def kurbaga(c, x, y, s, t):
    yy = y - abs(30 * math.sin(t * 4)) * s
    ell(c, x, yy, 60 * s, 40 * s); fs(c, "#5aa05a", 5)
    for sg in (-1, 1):
        ell(c, x + sg * 26 * s, yy - 36 * s, 16 * s, 16 * s); fs(c, "#ffffff", 4); ell(c, x + sg * 26 * s, yy - 36 * s, 6 * s, 6 * s); c.set_source_rgb(0, 0, 0); c.fill()

def esek(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 0, 130, 60); fs(c, "#8a7a6a", 6); ell(c, 130, -50, 50, 40); fs(c, "#8a7a6a", 6)
    for sg in (110, 140): rrect(c, sg, -150, 18, 70, 8); fs(c, "#8a7a6a", 4)
    c.restore()

BG["kanal"] = kanal; P["kurbaga"] = kurbaga; P["esek"] = esek
V = [
    dict(t=0.0, bg="kanal", cast=[(540, 0.9, dict(AMCA, kol="telefon", y=640))], sp=0, yazi=("KANAL KENARI, TELEFONDAYIM", "#ffd23f"), yazi_y=480),
    dict(t=7.0, bg="kanal", cast=[(540, 0.9, dict(AMCA, wide=1.5, rot=-1.0, y=760))], sp=0, shake=10, fx="unlem", fx_xy=(560, 620), yazi=("ETRAFI ÇEVRİLMEMİŞ! DÜŞTÜM!", "#e8433f"), yazi_y=400),
    dict(t=18.0, bg="kanal", cast=[(540, 0.9, dict(AMCA, angry=0.5, kol="isaret", y=640))], sp=0, yazi=("ÇOLUK ÇOCUK DÜŞSE NE OLUR?", "#ffffff"), yazi_y=400),
    dict(t=34.0, bg="kanal", cast=[(540, 0.9, dict(AMCA, angry=0.8, kol="isaret", y=640))], sp=0, yazi=("BİR KORKULUK OLMAZ MI?!", "#ffd23f"), yazi_y=400),
    dict(t=48.0, bg="kanal", prop=[("kurbaga", 760, 1080, 1.0)], cast=[(380, 0.9, dict(AMCA, wide=1.4, y=640))], sp=0, yazi=("KURBAĞA \"VAK\" DEDİ!", "#ffd23f"), yazi_y=400),
    dict(t=56.0, bg="kanal", prop=[("esek", 640, 1100, 1.0)], cast=[(300, 0.9, dict(AMCA, angry=1.0, kol="yukari", y=640))], sp=0, fx="ofke", fx_xy=(300, 520),
         yazi=("DÜLDÜL HÂLÂ KANALDA!", "#e8433f"), yazi_y=400),
    dict(t=65.0, bg="duz_kirmizi", cast=[(540, 1.05, dict(AMCA, angry=1.0, kol="yukari"))], sp=0, shake=6, yazi=("YETER ARTIK, ÇEK!", "#ffffff")),
]
run(ep, bolum(ep, V, HOOK, "Belediye korkuluğu yapar mı dersiniz?"), sys.argv)
