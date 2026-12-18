"""098: Salonda nişan — 150 kişinin önünde kahve içmek. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday11/7623908940614552839"
ep = Episode(D + "/src.mp4", D + "/tr.json", 99.2, {"avliyle": "kavliyle"})
HOOK = ("150 kişinin önünde nişan…", "KAHVEYİ İÇEMEDİK!")
MERT = {"tip": "erkek", "shirt": "#2f3640", "hair": "short"}
BASAK = {"tip": "kadin", "shirt": "#e8435f", "hair_col": "#3a2419"}
ABLA = {"tip": "kadin", "shirt": "#7a4a6a", "hair_col": "#c9a24a"}
BABA = {"tip": "yasli", "shirt": "#33415c"}
ANNE = {"tip": "kadin", "shirt": "#5aa05a", "hair_col": "#9a9a9a"}


def kalabalik(c, x, y, s, t):
    for r in range(2):
        for k in range(10):
            xx = x - 480 * s + k * 106 * s + (r % 2) * 50 * s
            yy = y + r * 70 * s
            ell(c, xx, yy - 60 * s, 28 * s, 30 * s); fs(c, ("#e0b48a", "#c98d5a", "#f0c8a0")[k % 3], 3)
            rrect(c, xx - 32 * s, yy - 35 * s, 64 * s, 80 * s, 16 * s); fs(c, ("#4b7fc7", "#c74b6b", "#5aa05a", "#e0b040", "#7a4a6a")[(k + r) % 5], 3)


def fincan(c, x, y, s, t):
    rrect(c, x - 30 * s, y - 40 * s, 60 * s, 50 * s, 10 * s); fs(c, "#ffffff", 5)
    ell(c, x, y - 40 * s, 30 * s, 8 * s); fs(c, "#5a3a20", 3)
    for k in range(2):
        yy = y - 60 * s - ((t * 70 + k * 30) % 90)
        ell(c, x + 8 * math.sin(t * 4 + k), yy, 8, 6); c.set_source_rgba(1, 1, 1, 0.6); c.fill()


P["kalabalik"] = kalabalik; P["fincan"] = fincan
Y = (330, 0.9); Z = (760, 0.9)

V = [
    dict(t=0.0, bg="dugun", prop=[("kalabalik", 540, 1250, 1.0)], sp=None, yazi=("İÇERİDE 150 KİŞİ!", "#ffd23f"), yazi_y=640),
    dict(t=3.6, bg="ofis", cast=[(Y[0], Y[1], dict(MERT, look=(0.8, 0), wide=1.3)), (Z[0], Z[1], dict(ABLA, look=(-0.8, 0), smile=0.8, kol="isaret"))], sp=0,
         balon=("Anons edeceğim, siz gireceksiniz!", 600, 560, (760, 740))),
    dict(t=10.1, bg="ofis", cast=[(Y[0], Y[1], dict(MERT, look=(0.8, 0))), (Z[0], Z[1], dict(BASAK, look=(-0.8, 0)))], sp=0,
         fx="ter", fx_xy=(330, 700), yazi=("BAŞAK'A BAKTIM, O BANA BAKTI", "#ffffff")),
    dict(t=18.1, bg="dugun", prop=[("kalabalik", 540, 1300, 1.0)], cast=[(420, 0.8, dict(MERT, y=820, dx_hiz=30)), (620, 0.8, dict(BASAK, y=820, dx_hiz=30))],
         sp=0, fx="kalp", yazi=("HERKES BİZE BAKIYOR, ALKIŞ!", "#ffd23f")),
    dict(t=29.1, bg="oda", cast=[(Y[0], Y[1], dict(MERT, wide=1.4)), (Z[0], Z[1], dict(BASAK, wide=1.3))], sp=0,
         yazi=("BİR KAPIDAN ÇIKTIK… NEREYE?!", "#ffffff")),
    dict(t=37.5, bg="oda", cast=[(Y[0], Y[1], dict(MERT, sleepy=0.4)), (Z[0], Z[1], dict(BASAK))], sp=0,
         yazi=("DÜĞÜN MÜ BU?!", "#e8433f")),
    dict(t=43.4, bg="dugun", prop=[("kalabalik", 540, 1300, 1.0)], cast=[(540, 0.9, dict(BABA, kol="telefon", smile=0.4, y=840))], sp=0,
         yazi=("BABAMA MİKROFON VERDİLER", "#ffd23f")),
    dict(t=57.1, bg="dugun", prop=[("kalabalik", 540, 1300, 1.0)], cast=[(540, 0.9, dict(BABA, kol="telefon", wide=1.3, y=840))], sp=0, fx="ter", fx_xy=(540, 700),
         yazi=("ALLAH'IN EMRİ, PEYGAMBERİN KAVLİYLE…", "#ffffff")),
    dict(t=63.9, bg="dugun", prop=[("kalabalik", 540, 1300, 1.0), ("fincan", 640, 980, 1.0)], cast=[(540, 0.9, dict(BASAK, smile=0.8, y=840))], sp=0,
         yazi=("BAŞAK KAHVE GETİRDİ", "#ffd23f")),
    dict(t=71.6, bg="dugun", prop=[("kalabalik", 540, 1340, 1.0)],
         cast=[(170, 0.7, dict(ANNE, y=840)), (380, 0.7, dict(BABA, y=840, kol="telefon")), (640, 0.7, dict(MERT, y=840)), (870, 0.7, dict(BASAK, y=840))], sp=0,
         yazi=("150 KİŞİNİN ORTASINDA KAHVE", "#ffffff")),
    dict(t=79.9, bg="dugun", prop=[("fincan", 420, 980, 1.0)], cast=[(Y[0], Y[1], dict(MERT, look=(0.8, 0), wide=1.3, y=840)), (Z[0], Z[1], dict(BABA, look=(-0.8, 0), angry=0.4, y=840))], sp=0,
         balon=("Hızlı iç baba!", 420, 560, (330, 740))),
    dict(t=81.8, bg="dugun", prop=[("fincan", 680, 980, 1.0)], cast=[(Y[0], Y[1], dict(MERT, look=(0.8, 0), y=840)), (Z[0], Z[1], dict(BABA, look=(-0.8, 0), angry=0.8, y=840))], sp=0,
         fx="ter", fx_xy=(760, 700), balon=("Oğlum sıcacık lan bu!", 680, 560, (760, 740))),
    dict(t=87.9, bg="dugun", prop=[("kalabalik", 540, 1340, 1.0)], cast=[(540, 0.95, dict(ANNE, y=840, smile=-0.2, sleepy=0.3))], sp=0,
         balon=("Herkes bakıyor, çikolatayı yiyemiyorum!", 540, 560, (540, 740))),
    dict(t=92.2, bg="duz_lacivert", cast=[(Y[0], Y[1], dict(MERT, closed=True)), (Z[0], Z[1], dict(BASAK, closed=True))], prop=[("fincan", 540, 1000, 1.0)], sp=0,
         yazi=("SAHNEDE GİBİYDİK!", "#ffd23f")),
]
for v in V:
    v.setdefault("yazi_y", 500)
run(ep, bolum(ep, V, HOOK, "Sizin nişanınız nasıldı?"), sys.argv)
