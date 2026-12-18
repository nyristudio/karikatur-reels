"""081: Akraba anısı — 'Kendi akrabalarına karşı babam' (Antalya tatili). Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday12/7663615308661345543"
ep = Episode(D + "/src.mp4", D + "/tr.json", 39.5, {"ayrımasa": "ayrı masada", "yaratı": "yara."})
HOOK = ("Babam: \"Tatil yok!\"", "SONRA AYNI OTELE GELDİ!")
BEN = {"tip": "erkek", "shirt": "#c8553d", "hair": "short"}
BABA = {"tip": "abi", "shirt": "#4f8a8b", "pants": "#33415c"}
HALA = {"tip": "kadin", "shirt": "#7a4a6a", "hair_col": "#2a1d17"}
TEYZE = {"tip": "kadin", "shirt": "#5aa05a", "hair_col": "#8a4a2a"}

V = [
    dict(t=0.0, bg="sahne", cast=[(540, 1.05, BEN)], prop=[("mikrofon", 720, 800, 1.0)], sp=0,
         yazi=("ANTALYA HİKÂYESİ", "#ffd23f"), yazi_y=560),
    dict(t=3.1, bg="sinif", cast=[(540, 1.0, dict(BEN, smile=0.8))], sp=0, yazi=("LİSE MEZUNİYETİ 🎓", "#ffffff")),
    dict(t=6.0, bg="oda", cast=[(330, 0.95, dict(TEYZE, smile=0.9)), (760, 0.95, dict(BEN, smile=0.9, look=(-0.6, 0)))], sp=0,
         balon=("Karne hediyesi: ANTALYA!", 420, 560, (330, 760))),
    dict(t=9.4, bg="oda", cast=[(540, 1.0, dict(BEN, kol="telefon", look=(0.5, 0)))], sp=0,
         yazi=("TATİL VAR MI?", "#ffffff"), yazi_y=520),
    dict(t=14.3, bg="duz_lacivert", cast=[(540, 1.0, dict(BABA, kol="telefon", look=(-0.5, 0)))], sp=0, zoom=1.2, cy=900,
         balon=("Yok.", 540, 520, (560, 700))),
    dict(t=15.0, bg="sokak", cast=[(300, 0.85, dict(TEYZE, smile=0.8)), (560, 0.85, dict(BEN, smile=0.8))],
         prop=[("bavul", 760, 1110, 0.8)], sp=None, yazi=("YOLA ÇIKTIK!", "#ffd23f")),
    dict(t=16.6, bg="sokak", cast=[(230, 0.8, dict(TEYZE, wide=1.5)), (430, 0.8, dict(BEN, wide=1.6)),
                                   (700, 0.8, dict(BABA, wide=1.5, look=(-0.8, 0))), (900, 0.8, dict(HALA, wide=1.4, look=(-0.8, 0)))],
         sp=None, fx="unlem", fx_xy=(540, 760), yazi=("BABAM + HALAM?!", "#e8433f")),
    dict(t=19.8, bg="sokak", cast=[(330, 0.9, dict(BEN, wide=1.3)), (760, 0.9, dict(BABA, smile=0.6, look=(-0.8, 0)))], sp=1,
         balon=("Bu sene tatil yok, keyfine bak!", 600, 560, (760, 760))),
    dict(t=23.3, bg="sokak", prop=[("otobus", 540, 1150, 1.2)], sp=None,
         yazi=("AYNI OTOBÜS…", "#ffffff")),
    dict(t=25.7, bg="sokak", prop=[("havuz", 540, 1250, 1.0)],
         cast=[(250, 0.8, dict(BEN, look=(1, 0))), (830, 0.8, dict(BABA, look=(-1, 0)))], sp=None,
         yazi=("AYNI OTEL, 1 HAFTA!", "#ffd23f")),
    dict(t=27.5, bg="restoran", cast=[(160, 0.75, dict(TEYZE)), (350, 0.75, dict(BEN, look=(1, 0))),
                                       (730, 0.75, dict(BABA, look=(-1, 0))), (920, 0.75, dict(HALA))],
         prop=[("masa", 255, 1160, 0.55), ("masa", 825, 1160, 0.55), ("yemek", 255, 1130, 0.7), ("yemek", 825, 1130, 0.7)], sp=None,
         yazi=("AYRI MASALARDA YEMEK", "#ffffff")),
    dict(t=32.4, bg="dugun", cast=[(160, 0.7, dict(TEYZE)), (340, 0.7, dict(BEN, look=(1, 0))),
                                    (740, 0.7, dict(BABA, look=(-1, 0))), (930, 0.7, dict(HALA))], sp=None,
         fx="notalar", fx_xy=(540, 700), yazi=("ANİMASYON BİLE AYRI!", "#ffd23f")),
    dict(t=34.3, bg="sokak", cast=[(380, 0.85, dict(TEYZE, dx_hiz=-90)), (620, 0.85, dict(BEN, dx_hiz=-90))],
         prop=[("bavul", 800, 1110, 0.8)], sp=None, yazi=("BİZ DAHA ÖNCE DÖNDÜK", "#ffffff")),
    dict(t=37.6, bg="sahne", cast=[(540, 1.05, dict(BEN, smile=-0.4))], prop=[("mikrofon", 720, 800, 1.0)], sp=0,
         fx="ter", fx_xy=(540, 700), yazi=("BENDE BÜYÜK YARA 💔", "#e8433f")),
]
run(ep, bolum(ep, V, HOOK, "Sizin akrabalar böyle mi?"), sys.argv)
