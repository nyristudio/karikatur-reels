"""083: Seda Yüz — park etmeyi hep yanındaki erkeğe bırakır (erkeklerin hâli). Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday12/6974406021619993857"
ep = Episode(D + "/src.mp4", D + "/tr.json", 58.2, {"parke": "park et", "devriyaja": "debriyaja"})
HOOK = ("Parkı hep erkeğe bırakırım…", "İZLEMESİ ŞAHANE!")
SEDA = {"tip": "kadin", "shirt": "#c74b6b", "hair_col": "#2a1d17"}
ADAM = {"tip": "erkek", "shirt": "#4b7fc7", "hair": "short", "moustache": True}

V = [
    dict(t=0.0, bg="sahne", cast=[(540, 1.05, SEDA)], prop=[("mikrofon", 720, 800, 1.0)], sp=0,
         yazi=("ARABA? YAPAMIYORUZ.", "#ffd23f"), yazi_y=560),
    dict(t=2.1, bg="sokak", prop=[("otomobil", 540, 1140, 1.3)], cast=[(860, 0.8, dict(SEDA, wide=1.3, look=(-0.8, 0)))], sp=0,
         yazi=("PARK ETMEK? HİÇ!", "#e8433f")),
    dict(t=5.3, bg="sokak", prop=[("otomobil", 540, 1140, 1.3)],
         cast=[(220, 0.8, dict(SEDA, smile=0.9, look=(0.8, 0))), (860, 0.8, dict(ADAM, look=(-0.8, 0)))], sp=0,
         yazi=("YANIMDAKİ ERKEĞE BIRAKIRIM", "#ffffff")),
    dict(t=8.9, bg="sahne", cast=[(540, 1.05, dict(SEDA, smile=1.0))], prop=[("mikrofon", 720, 800, 1.0)], sp=0, fx="kalp",
         yazi=("İZLEMESİ İNANILMAZ KEYİF!", "#ffd23f")),
    dict(t=17.3, bg="sokak", prop=[("otomobil", 540, 1140, 1.3)],
         cast=[(220, 0.8, dict(SEDA, look=(0.8, 0))), (860, 0.8, dict(ADAM, look=(-0.8, 0)))], sp=0,
         balon=("Ben kullanamıyorum, sen kullan.", 520, 560, (220, 740))),
    dict(t=21.5, bg="sokak", prop=[("otomobil", 540, 1140, 1.3)],
         cast=[(220, 0.8, dict(SEDA, look=(0.8, 0), smile=-0.2)), (860, 0.8, dict(ADAM, look=(-0.8, 0), smile=0.6))], sp=0,
         balon=("Ben park edemiyorum…", 420, 560, (220, 740))),
    dict(t=23.7, bg="sokak", prop=[("otomobil", 540, 1140, 1.3)],
         cast=[(220, 0.8, dict(SEDA, look=(0.8, 0), smile=0.8)), (860, 0.85, dict(ADAM, look=(-0.8, 0), smile=1.0, kol="yukari"))], sp=0,
         balon=("Sen park et!", 560, 560, (220, 740))),
    dict(t=27.3, bg="duz_sari", cast=[(540, 1.1, dict(ADAM, wide=1.5, smile=1.0, kol="yukari"))], sp=None, zoom=1.15, cy=900,
         fx="yildiz", fx_xy=(540, 560), yazi=("AAAAAA! KAHRAMAN GELDİ", "#e8433f")),
    dict(t=28.3, bg="araba", prop=[("direksiyon", 540, 1200, 1.2)], cast=[(540, 1.0, dict(ADAM, y=830))], sp=None,
         yazi=("ŞİMDİ O ADAMI İZLE…", "#ffd23f")),
    dict(t=35.8, bg="araba", prop=[("direksiyon", 540, 1200, 1.2)], cast=[(540, 1.0, dict(ADAM, y=860, look=(0, 0.3)))], sp=None,
         zoom=1.1, yazi=("DEBRİYAJ… GERİ VİTES!", "#ffffff")),
    dict(t=42.2, bg="sahne", cast=[(540, 1.05, dict(SEDA, wide=1.4))], prop=[("mikrofon", 720, 800, 1.0)], sp=0,
         yazi=("HİÇBİR ŞEY ANLAMIYORUM", "#9fd6ff")),
    dict(t=45.3, bg="araba", prop=[("direksiyon", 540, 1200, 1.2)], cast=[(540, 1.0, dict(ADAM, y=860, look=(1, -0.2), tilt=0.3))], sp=None,
         shake=4, yazi=("SAĞA… SOLA…?!", "#ffffff")),
    dict(t=50.8, bg="sokak", prop=[("otomobil_mavi", 300, 1140, 1.0), ("otomobil", 760, 1140, 1.0)], sp=None,
         yazi=("ÖNDEKİNE PARALEL YAKLAŞ…", "#ffd23f")),
    dict(t=55.4, bg="sahne", cast=[(330, 0.95, dict(SEDA, smile=1.0, look=(0.8, 0))), (760, 0.95, dict(ADAM, smile=1.0, look=(-0.8, 0)))],
         sp=0, fx="kalp", balon=("Sen benim mucizemmişsin!", 540, 560, (330, 740))),
]
run(ep, bolum(ep, V, HOOK, "Erkekler park ederken siz ne yaparsınız?"), sys.argv)
