"""101: Askerde kovan eksik — biri cebine 4 kovan koymuş. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7720605104625290503"
ep = Episode(D + "/src.mp4", D + "/tr.json", 65.0, {"amına.": "a**na.", "Abını": "Birini", "abının": "birinin", "nazlı": "Nazlı", "nazlıya": "Nazlı'ya",
                                                  "azacak": "asacak", "yuhuldular": "yüklendiler", "kahruperişan": "perişan", "pezevenk,": "p*zevenk,"})
HOOK = ("Askerde kovan eksik çıktı…", "BİRİNİN CEBİNDEN 4 TANE!")
ANL = {"tip": "asker", "shirt": "#5d6b3a"}
SIGIR = {"tip": "asker", "shirt": "#5d6b3a", "beard": True}
KOM = {"tip": "abi", "shirt": "#4a5530", "cap": True, "pants": "#3a4426"}


def kovanlar(c, x, y, s, t):
    for k in range(14):
        xx = x - 300 * s + (k * 53) % 600 * s
        yy = y + (k * 37) % 80 * s
        c.save(); c.translate(xx, yy); c.rotate(k * 0.7)
        rrect(c, -10 * s, -26 * s, 20 * s, 52 * s, 6 * s); fs(c, "#d9a441", 3); c.restore()


def kolye(c, x, y, s, t):
    c.set_source_rgb(*rgb("#d9a441")); c.set_line_width(4); c.arc(x, y, 60 * s, 0.3, 2.8); c.stroke()
    rrect(c, x - 10 * s, y + 50 * s, 20 * s, 50 * s, 6 * s); fs(c, "#d9a441", 3)


P["kovanlar"] = kovanlar; P["kolye"] = kolye

V = [
    dict(t=0.0, bg="kisla", prop=[("kovanlar", 540, 1180, 1.0)], cast=[(540, 0.95, ANL)], sp=0, yazi=("ATIŞTAN SONRA KOVAN TOPLANIR", "#ffd23f"), yazi_y=600),
    dict(t=5.9, bg="kisla", prop=[("kovanlar", 540, 1180, 1.0)], cast=[(300, 0.9, dict(KOM, look=(0.8, 0))), (760, 0.9, dict(ANL, look=(-0.8, 0)))], sp=0,
         yazi=("SAYIYORLAR… KOVAN EKSİK!", "#e8433f")),
    dict(t=10.1, bg="kisla", cast=[(300, 0.95, dict(KOM, kol="isaret", angry=0.6, look=(0.8, 0)))], sp=0,
         balon=("Herkes tüfekleri çatsın, aranacak!", 420, 560, (300, 740))),
    dict(t=15.2, bg="duz_sari", cast=[(540, 1.05, dict(SIGIR, smile=0.4))], prop=[("kovanlar", 540, 1200, 0.5)], sp=0, fx="unlem", fx_xy=(560, 620),
         yazi=("KAYSERİLİNİN CEBİNDE 4 KOVAN!", "#e8433f")),
    dict(t=18.4, bg="kisla", cast=[(300, 0.95, dict(KOM, look=(0.8, 0), angry=0.8)), (760, 0.95, dict(SIGIR, look=(-0.8, 0)))], sp=0,
         balon=("Bu kovanları ne yapacaksın?", 420, 560, (300, 740))),
    dict(t=20.4, bg="kisla", cast=[(300, 0.95, dict(KOM, look=(0.8, 0), wide=1.3)), (760, 0.95, dict(SIGIR, look=(-0.8, 0), smile=0.8))], prop=[("kolye", 760, 760, 1.0)],
         sp=0, balon=("Birini Nazlı'ya, birini anama, birini babama…", 560, 560, (760, 740))),
    dict(t=28.6, bg="duz_kirmizi", cast=[(540, 1.1, dict(KOM, angry=1.0, kol="yukari"))], sp=0, zoom=1.1, cy=900, fx="ofke", fx_xy=(540, 620),
         yazi=("SABAHTAN BERİ NE ARIYORUZ?!", "#ffffff")),
    dict(t=33.5, bg="kisla", cast=[(300, 0.95, dict(KOM, look=(0.8, 0), angry=1.0)), (760, 0.95, dict(SIGIR, look=(-0.8, 0), smile=0.5))], sp=0,
         balon=("Kovan arıyorsunuz komutanım!", 600, 560, (760, 740))),
    dict(t=34.8, bg="kisla", cast=[(540, 0.95, dict(SIGIR, rot=-1.3, closed=True, y=1000))], sp=0, shake=10, fx="yildiz", fx_xy=(540, 860),
         yazi=("BİR YÜKLENDİLER, BİR YÜKLENDİLER!", "#e8433f")),
    dict(t=46.2, bg="kisla_gece", cast=[(540, 0.95, dict(ANL, sleepy=0.7))], prop=[("saat", 860, 420, 0.9)], sp=0, fx="zz", fx_xy=(540, 700),
         yazi=("SAAT 7, ÇIKIŞ 5'TE OLACAKTI", "#9fd6ff")),
    dict(t=55.3, bg="kisla_gece", prop=[("kovanlar", 540, 1180, 1.0)], cast=[(540, 0.95, dict(KOM, look=(0, 0.5), sleepy=0.5))], sp=0,
         yazi=("KOMUTAN DA KOVAN ARIYOR!", "#ffd23f")),
]
run(ep, bolum(ep, V, HOOK, "Sizin askerlikte neler kayboldu?"), sys.argv)
