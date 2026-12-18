"""086: Caner Dağlı — 34 yaşında annemin fotoğrafıyla balık aldım. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday12/7434572442347130113"
ep = Episode(D + "/src.mp4", D + "/tr.json", 31.2, {"esnafı": "esnafa", "göstertmişim": "göstermişim"})
HOOK = ("34 yaşındayım…", "ANNEMİN FOTOSUYLA BALIK!")
CANER = {"tip": "erkek", "shirt": "#5aa05a", "hair": "short"}
ANNE = {"tip": "kadin", "shirt": "#7a4a6a", "hair_col": "#8a6a4a"}
BABA = {"tip": "yasli", "shirt": "#4f8a8b"}
BALIKCI = {"tip": "abi", "shirt": "#f2efe6", "cap": True}


def balikci(ctx, t):
    ctx.set_source_rgb(*rgb("#cfe3ea")); ctx.paint()
    rrect(ctx, 140, 160, 800, 140, 16); fs(ctx, "#33415c", 7); text(ctx, "BALIKÇI", 540, 260, 90, "#ffffff", INK, 8)
    rrect(ctx, 60, 980, 960, 200, 10); fs(ctx, "#e8e2d0", 7)
    for k in range(6):
        x = 150 + k * 150
        ctx.move_to(x - 55, 1010); ctx.curve_to(x - 20, 970, x + 30, 970, x + 50, 1010); ctx.curve_to(x + 30, 1050, x - 20, 1050, x - 55, 1010); fs(ctx, "#9fb3c0", 4)
        ctx.move_to(x + 50, 1010); ctx.line_to(x + 75, 990); ctx.line_to(x + 75, 1030); ctx.close_path(); fs(ctx, "#9fb3c0", 4)
    ctx.rectangle(0, 1180, W, 740); ctx.set_source_rgb(*rgb("#8e877c")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.04)


BG["balikci"] = balikci

V = [
    dict(t=0.0, bg="oda", cast=[(330, 0.95, dict(ANNE, look=(0.8, 0))), (760, 0.95, dict(BABA, look=(-0.8, 0)))], sp=0,
         balon=("Balık alsana, yiyelim!", 420, 640, (330, 760))),
    dict(t=2.8, bg="oda", cast=[(330, 0.95, dict(ANNE, look=(0.8, 0))), (760, 0.95, dict(BABA, look=(-0.8, 0)))], sp=1,
         balon=("Ben niye alıyorum? Caner alsın!", 600, 640, (760, 760))),
    dict(t=6.1, bg="oda", cast=[(330, 0.95, dict(ANNE, look=(0.8, 0), smile=-0.3)), (760, 0.95, dict(BABA, look=(-0.8, 0)))], sp=0,
         balon=("Caner balık almayı beceremez.", 480, 640, (330, 760))),
    dict(t=8.0, bg="sahne", cast=[(540, 1.05, dict(CANER, wide=1.4))], prop=[("mikrofon", 720, 800, 1.0)], sp=0,
         yazi=("34 YAŞINDAYIM!", "#e8433f")),
    dict(t=10.9, bg="oda", cast=[(330, 0.95, dict(ANNE, look=(0.8, 0), kol="isaret")), (760, 0.95, dict(CANER, look=(-0.8, 0)))], sp=0,
         balon=("Balıkçı seni tanımaz, iyi balık vermez.", 540, 640, (330, 760))),
    dict(t=16.8, bg="oda", cast=[(330, 0.95, dict(ANNE, look=(0.8, 0), smile=0.8)), (760, 0.95, dict(CANER, look=(-0.8, 0)))], sp=0,
         yazi=("\"BEN HATİCE'NİN OĞLUYUM\" DE!", "#ffd23f")),
    dict(t=18.6, bg="oda", cast=[(330, 0.95, dict(ANNE, look=(0.8, 0), smile=0.8)), (760, 0.95, dict(CANER, look=(-0.8, 0), wide=1.3))], sp=0,
         prop=[("telefon", 540, 1000, 0.9)], balon=("Tanımazsa fotoğrafımı göster!", 480, 640, (330, 760))),
    dict(t=22.1, bg="balikci", cast=[(330, 0.95, dict(CANER, kol="telefon", look=(0.8, 0))), (760, 0.95, dict(BALIKCI, look=(-0.8, 0), smile=0.8))],
         sp=0, prop=[("telefon", 470, 760, 0.6)], yazi=("ESNAFA ANNEMİN FOTOSU!", "#ffffff")),
    dict(t=27.9, bg="balikci", cast=[(330, 0.95, dict(CANER, look=(0.8, 0), smile=-0.3)), (760, 0.95, dict(BALIKCI, look=(-0.8, 0), smile=1.0, kol="yukari"))],
         sp=None, fx="kalp", balon=("Hatice Hanım'ın oğlu! Al en iyisi!", 640, 640, (760, 760))),
]
run(ep, bolum(ep, V, HOOK, "Sizin anneniz de böyle mi?"), sys.argv)
