"""104: Sobaya torpil atmak isteyen arkadaş. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7719818908315733249"
ep = Episode(D + "/src.mp4", D + "/tr.json", 60.5, {"Zobay": "Sobayı", "güpürdü": "gürledi", "zobanın": "sobanın", "götürtü": "götürmeyin", "pürmüz": "pürmüz",
    "zobay": "soba", "anayı.": "yanıyor.", "Torpilü": "Torpili", "zobaya": "sobaya", "personuna": "personeline", "Obayı": "Sobayı", "zobayı": "sobayı",
    "makanın": "masanın", "gamm,": "kaçtı,", "guruldu.": "kuruldu.", "Dina": "Dinozorlar", "zorlar": "", "yalı": "kalktı"})
HOOK = ("Sobaya torpil atacaktı…", "PÜRMÜZÜ ATTI!")
MUS = {"tip": "erkek", "shirt": "#c8553d", "hair": "short"}
BEN = {"tip": "abi", "shirt": "#33415c"}
A2 = {"tip": "erkek", "shirt": "#5aa05a", "hair": "short", "beard": True}

def soba(c, x, y, s, t):
    rrect(c, x - 80 * s, y - 200 * s, 160 * s, 240 * s, 20 * s); fs(c, "#3a3a40", 7)
    c.set_source_rgb(*rgb("#3a3a40")); c.rectangle(x - 18 * s, y - 520 * s, 36 * s, 330 * s); c.fill()
    ell(c, x, y - 80 * s, 40 * s, 30 * s); c.set_source_rgba(1, 0.5 + 0.2 * math.sin(t * 9), 0.1, 1); c.fill()

def tup(c, x, y, s, t):
    rrect(c, x - 30 * s, y - 70 * s, 60 * s, 140 * s, 20 * s); fs(c, "#4b7fc7", 5); rrect(c, x - 10 * s, y - 100 * s, 20 * s, 34 * s, 4); fs(c, "#bdbdbd", 4)

def patlama(c, x, y, s, t):
    for k, col in enumerate(("#ff6b2b", "#ffb03b", "#fff3b0")):
        r = (260 - k * 70) * s * (1 + 0.1 * math.sin(t * 20))
        c.move_to(x + r, y)
        for a in range(1, 17):
            rr = r if a % 2 == 0 else r * 0.6
            c.line_to(x + rr * math.cos(a * math.pi / 8), y + rr * math.sin(a * math.pi / 8))
        c.close_path(); c.set_source_rgb(*rgb(col)); c.fill()

P["soba"] = soba; P["tup"] = tup; P["patlama"] = patlama
S = ("soba", 540, 1150, 1.0)
V = [
    dict(t=0.0, bg="oda", arka=[S], cast=[(220, 0.85, dict(BEN, look=(1, 0))), (860, 0.85, dict(MUS, look=(-1, 0), smile=0.8))], sp=0, yazi=("MUSTAFA GELDİ, 4-5 KİŞİYİZ", "#ffd23f"), yazi_y=600),
    dict(t=5.0, bg="oda", arka=[S], cast=[(220, 0.85, dict(BEN, look=(1, 0))), (860, 0.85, dict(MUS, look=(-1, 0), smile=1.0, kol="yukari"))], sp=0,
         yazi=("SOBAYA TORPİL ATACAĞIM!", "#e8433f")),
    dict(t=13.0, bg="oda", arka=[S], cast=[(220, 0.85, dict(BEN, wide=1.4)), (420, 0.8, dict(A2, wide=1.3)), (860, 0.85, dict(MUS, look=(-1, 0)))], sp=0,
         fx="ter", fx_xy=(220, 700), yazi=("İÇERİDE 4 KİŞİ, KAÇACAK YER YOK", "#ffffff")),
    dict(t=16.0, bg="oda", arka=[S], prop=[("tup", 760, 960, 1.0)], cast=[(860, 0.85, dict(MUS, look=(-1, 0), smile=0.8))], sp=0, yazi=("CEBİNDEN PÜRMÜZ ÇIKARDI", "#ffd23f")),
    dict(t=24.0, bg="duz_lacivert", cast=[(540, 1.1, dict(MUS, wide=1.6, smile=0.6))], sp=0, zoom=1.15, cy=900, yazi=("BÜYÜK DENEY!", "#ffffff")),
    dict(t=30.0, bg="oda", arka=[S], prop=[("tup", 540, 1000, 0.9)], cast=[(820, 0.85, dict(MUS, look=(-1, 0), wide=1.5))], sp=0, fx="unlem", fx_xy=(560, 700),
         yazi=("TORPİL YERİNE PÜRMÜZÜ ATTI!", "#e8433f")),
    dict(t=35.0, bg="oda", arka=[S], cast=[(200, 0.85, dict(BEN, rot=-0.5, wide=1.6)), (420, 0.8, dict(A2, wide=1.6, kol="yukari")), (860, 0.85, dict(MUS, wide=1.6, kol="yukari"))],
         sp=0, shake=10, yazi=("HERKES ASKER OLDU!", "#ffd23f")),
    dict(t=45.0, bg="duz_kirmizi", prop=[("patlama", 540, 900, 1.3)], sp=0, shake=18, yazi=("BİG BANG!", "#ffffff")),
    dict(t=52.0, bg="sokak", cast=[(220, 0.8, dict(BEN, closed=True)), (450, 0.8, dict(A2, closed=True)), (700, 0.8, dict(MUS, smile=0.5, closed=True))], sp=0,
         fx="zz", fx_xy=(540, 700), yazi=("30 DAKİKA KİMSE YAN YANA GELEMEDİ", "#9fd6ff")),
]
run(ep, bolum(ep, V, HOOK, "Sizin de böyle bir arkadaşınız var mı?"), sys.argv)
