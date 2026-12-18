"""087: İsmail Türküsev — Erkek berberi (erkeklerin hâli). Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday12/7239634893905399045"
ep = Episode(D + "/src.mp4", D + "/tr.json", 61.5, {"Tügülerle": "Tüylerle", "versiktir": "ver s*ktir"})
HOOK = ("Berber ağda yaptı…", "SONRA BANA GÖSTERDİ!")
ISMAIL = {"tip": "erkek", "shirt": "#4b7fc7", "hair": "short"}
BERBER = {"tip": "abi", "shirt": "#f2efe6", "beard": True}


def berber(ctx, t):
    ctx.set_source_rgb(*rgb("#e9dfc7")); ctx.paint()
    for x in range(0, W, 60):
        ctx.rectangle(x, 0, 30, 1100); ctx.set_source_rgba(0.75, 0.3, 0.25, 0.08); ctx.fill()
    rrect(ctx, 220, 200, 640, 520, 30); fs(ctx, "#cfe3ea", 9)
    ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(14); ctx.move_to(300, 300); ctx.line_to(420, 240); ctx.stroke()
    rrect(ctx, 920, 160, 60, 360, 30); fs(ctx, "#ffffff", 6)
    for k in range(5):
        ctx.set_source_rgb(*rgb("#d62b2b")); ctx.move_to(920, 200 + k * 70 + (t * 60) % 70); ctx.line_to(980, 170 + k * 70 + (t * 60) % 70)
        ctx.set_line_width(14); ctx.stroke()
    ctx.rectangle(0, 1180, W, 740); ctx.set_source_rgb(*rgb("#d8d2c0")); ctx.fill()
    for x in range(0, W, 120):
        for y in range(1180, H, 120):
            if (x // 120 + y // 120) % 2:
                ctx.rectangle(x, y, 120, 120); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.04)


def koltuk(c, x, y, s, t):
    rrect(c, x - 170 * s, y - 40 * s, 340 * s, 80 * s, 20 * s); fs(c, "#8c2f3a", 6)
    rrect(c, x - 30 * s, y + 40 * s, 60 * s, 180 * s, 8 * s); fs(c, "#bdbdbd", 5)


def ag(c, x, y, s, t):
    rrect(c, x - 90 * s, y - 40 * s, 180 * s, 80 * s, 14 * s); fs(c, "#e6b25c", 6)
    for k in range(9):
        c.set_source_rgb(*rgb(INK)); c.set_line_width(5); c.move_to(x - 70 * s + k * 18 * s, y - 20 * s); c.line_to(x - 66 * s + k * 18 * s, y + 20 * s); c.stroke()


BG["berber"] = berber; P["koltuk"] = koltuk; P["agda"] = ag

V = [
    dict(t=0.0, bg="sahne", cast=[(540, 1.05, ISMAIL)], prop=[("mikrofon", 720, 800, 1.0)], sp=0,
         yazi=("ERKEK BERBERİ…", "#ffd23f"), yazi_y=560),
    dict(t=4.2, bg="berber", arka=[("koltuk", 380, 1080, 1.0)], cast=[(380, 0.9, dict(ISMAIL, y=780)), (780, 0.95, dict(BERBER, look=(-0.8, 0)))],
         sp=0, yazi=("HİZMETLE YÜZLEŞTİRİYOR", "#ffffff")),
    dict(t=8.1, bg="sahne", cast=[(540, 1.05, dict(ISMAIL, angry=0.5))], prop=[("mikrofon", 720, 800, 1.0)], sp=0,
         yazi=("VER VE GİT ABİ!", "#e8433f")),
    dict(t=14.2, bg="berber", arka=[("koltuk", 380, 1080, 1.0)], cast=[(380, 0.9, dict(ISMAIL, y=780, closed=True)), (780, 0.95, dict(BERBER, look=(-0.8, 0), kol="isaret"))],
         sp=0, yazi=("YANAK, BURUN, KAŞ… AĞDA!", "#ffffff")),
    dict(t=17.9, bg="berber", arka=[("koltuk", 380, 1080, 1.0)], cast=[(380, 0.9, dict(ISMAIL, y=780, wide=1.4)), (780, 0.95, dict(BERBER, look=(-0.8, 0), smile=0.9))],
         sp=None, prop=[("agda", 600, 720, 1.2)], fx="unlem", fx_xy=(220, 900), yazi=("ÇIKANI GÖSTERİYOR!", "#e8433f")),
    dict(t=26.0, bg="berber", arka=[("koltuk", 380, 1080, 1.0)], cast=[(380, 0.9, dict(ISMAIL, y=780, smile=-0.4)), (780, 0.95, dict(BERBER, look=(-0.8, 0), smile=1.0, kol="yukari"))],
         sp=None, prop=[("agda", 600, 640, 1.4)], balon=("Çok çıkmış, çok!", 700, 500, (780, 640))),
    dict(t=31.4, bg="berber", arka=[("koltuk", 380, 1080, 1.0)], cast=[(380, 0.9, dict(ISMAIL, y=780, sleepy=0.6)), (780, 0.95, dict(BERBER, look=(-0.8, 0), angry=0.4, kol="isaret"))],
         sp=None, balon=("Tüylerle geziyorsun lan!", 640, 500, (780, 640))),
    dict(t=40.4, bg="duz_kirmizi", cast=[(540, 1.1, dict(BERBER, kol="yukari", smile=1.0))], sp=None, zoom=1.15, cy=900, fx="yildiz", fx_xy=(540, 560),
         yazi=("SENİ İNSANA ÇEVİRDİM!", "#ffffff")),
    dict(t=47.9, bg="berber", arka=[("koltuk", 380, 1080, 1.0)], cast=[(380, 0.9, dict(ISMAIL, y=780, wide=1.3)), (780, 0.95, dict(BERBER, look=(-0.8, 0), kol="isaret"))],
         sp=None, yazi=("PAMUĞU DA GÖSTERİYOR", "#ffd23f")),
    dict(t=52.9, bg="sahne", cast=[(540, 1.05, dict(ISMAIL, angry=0.8))], prop=[("mikrofon", 720, 800, 1.0)], sp=0, fx="ofke", fx_xy=(540, 700),
         yazi=("YÜZLEŞMEK İSTEMİYORUM!", "#e8433f")),
]
run(ep, bolum(ep, V, HOOK, "Berberiniz de böyle mi?"), sys.argv)
