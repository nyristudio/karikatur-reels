"""094: Fizik tedavi (belim ağrıyor, ensemi yaktılar). Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7713510706167024914"
ep = Episode(D + "/src.mp4", D + "/tr.json", 69.0, {"belimi": "belim", "DT": "Devlet", "Rio": "Film", "ey": "eğ", "Kafam": "Kafamı", "iyiydim.": "eğdim.",
                                                  "UFO": "UFO'ya", "canı": "yanığı", "görevimi": "görevli"})
HOOK = ("Belim ağrıyor dedim…", "ENSEMİ YAKTILAR!")
BEN = {"tip": "kadin", "shirt": "#5aa05a", "hair_col": "#3a2419"}
GOR = {"tip": "kadin", "shirt": "#f2efe6", "hair_col": "#8a6a4a"}


def klinik(ctx, t):
    ctx.set_source_rgb(*rgb("#e6efe9")); ctx.paint()
    rrect(ctx, 140, 160, 800, 140, 16); fs(ctx, "#2f8a5a", 7); text(ctx, "FİZİK TEDAVİ", 540, 260, 76, "#ffffff", INK, 8)
    rrect(ctx, 60, 1000, 520, 110, 20); fs(ctx, "#8fb3c4", 6)
    ctx.rectangle(0, 1180, W, 740); ctx.set_source_rgb(*rgb("#c4cfc8")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.04)


def ufo(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*rgb(INK)); c.set_line_width(12); c.move_to(0, 0); c.line_to(0, 380); c.stroke()
    ell(c, 0, 0, 150, 60); fs(c, "#c9ccd1", 7)
    for k in range(4):
        g = 0.5 + 0.5 * math.sin(t * 10 + k)
        ell(c, -60 + k * 40, 10, 14, 14); c.set_source_rgba(1, 0.3 + 0.3 * g, 0.1, 1); c.fill()
    c.restore()


def duman(c, x, y, s, t):
    for k in range(4):
        yy = y - ((t * 90 + k * 50) % 220)
        ell(c, x + 20 * math.sin(t * 3 + k), yy, 30 * s, 22 * s); c.set_source_rgba(0.5, 0.5, 0.5, 0.5); c.fill()


BG["klinik"] = klinik; P["ufo"] = ufo; P["duman"] = duman

V = [
    dict(t=0.0, bg="oda", cast=[(540, 1.05, dict(BEN, angry=0.3))], sp=0, fx="ter", fx_xy=(540, 700), yazi=("BELİM AĞRIYOR…", "#ffd23f"), yazi_y=600),
    dict(t=3.6, bg="klinik", cast=[(540, 1.0, dict(BEN, smile=1.0, kol="yukari"))], sp=0, fx="yildiz", fx_xy=(540, 640),
         yazi=("FİZİK TEDAVİ: ÇOK HAVALI!", "#ffffff")),
    dict(t=9.3, bg="tv", cast=[(330, 0.9, dict(GOR, look=(0.8, 0))), (760, 0.9, {"tip": "erkek", "shirt": "#4b7fc7", "rot": -1.4, "y": 1000})], sp=0,
         yazi=("FİLMLERDEKİ GİBİ: ÇAT! RAHATLADIM!", "#ffd23f")),
    dict(t=18.4, bg="klinik", cast=[(540, 1.0, dict(BEN, smile=0.8))], sp=0, yazi=("BEN DE ÖYLE SANDIM", "#ffffff")),
    dict(t=21.6, bg="klinik", cast=[(330, 0.95, dict(BEN, y=860)), (760, 0.95, dict(GOR, look=(-0.8, 0)))], sp=0,
         yazi=("BELİMİ AÇTIM, OVALASINLAR", "#ffffff")),
    dict(t=27.9, bg="klinik", cast=[(330, 0.95, dict(BEN, y=860, wide=1.3)), (760, 0.95, dict(GOR, look=(-0.8, 0), kol="isaret"))], sp=0,
         balon=("Ablam, kafanı eğ!", 600, 560, (760, 740))),
    dict(t=33.5, bg="klinik", arka=[("ufo", 560, 560, 1.0)], cast=[(380, 0.95, dict(BEN, y=860, closed=True, tilt=0.3))], sp=0,
         yazi=("ENSEME UFO SOBASI!", "#e8433f")),
    dict(t=40.2, bg="klinik", arka=[("ufo", 560, 560, 1.0)], cast=[(380, 0.95, dict(BEN, y=860, closed=True, tilt=0.3)), (820, 0.9, dict(GOR, look=(-0.8, 0)))], sp=0,
         balon=("Böyle kal ablam.", 760, 420, (820, 740))),
    dict(t=45.6, bg="duz_kirmizi", arka=[("ufo", 600, 560, 1.0)], prop=[("duman", 420, 700, 1.2)], cast=[(420, 1.0, dict(BEN, y=860, closed=True, angry=0.5))],
         sp=0, shake=4, fx="ter", fx_xy=(420, 760), yazi=("ENSEM YANDI, SAÇ KOKUSU!", "#ffffff")),
    dict(t=49.3, bg="klinik", arka=[("ufo", 560, 560, 1.0)], cast=[(380, 0.95, dict(BEN, y=860, sleepy=0.6))], sp=0,
         yazi=("BELİMİ UNUTTURACAKLAR HERHALDE", "#ffd23f")),
    dict(t=56.2, bg="klinik", cast=[(330, 0.95, dict(BEN, angry=0.6, kol="isaret")), (760, 0.9, dict(GOR, look=(-0.8, 0), wide=1.3))], sp=0,
         balon=("Ensemi değil, BELİM ağrıyor!", 480, 560, (330, 740))),
    dict(t=63.6, bg="klinik", cast=[(330, 0.95, dict(BEN, wide=1.4)), (760, 0.9, dict(GOR, look=(-0.8, 0), smile=0.8))], sp=0,
         balon=("O zaman belini tutalım ablam!", 600, 560, (760, 740))),
]
run(ep, bolum(ep, V, HOOK, "Fizik tedaviniz nasıl geçti?"), sys.argv)
