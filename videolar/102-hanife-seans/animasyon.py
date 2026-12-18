"""102: Hanife teyze seansa girdi, kuyudan paralı çıktı. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7715448174936280328"
ep = Episode(D + "/src.mp4", D + "/tr.json", 61.2, {"seyansı,": "seansa,", "seyansı.": "seansı.", "Gürşah.": "Gülşah.", "oldum": "olduğum", "oldun": "olduğun",
                                                  "Beyi": "Babayı", "Büzürü": "Bu mu", "bittim.": "bitti.", "Allah": "aldı"})
HOOK = ("Hanife teyze seansa girdi…", "KUYUDAN PARASIZ ÇIKTI!")
HAN = {"tip": "kadin", "shirt": "#7a4a6a", "hair_col": "#9a9a9a"}
GUL = {"tip": "kadin", "shirt": "#e0b040", "hair_col": "#3a2419"}
KOC = {"tip": "kadin", "shirt": "#5aa05a", "hair_col": "#c9a24a"}


def kuyu(c, x, y, s, t):
    ell(c, x, y, 220 * s, 60 * s); fs(c, "#8a8f94", 7); ell(c, x, y, 170 * s, 40 * s); c.set_source_rgb(0.05, 0.05, 0.08); c.fill()


P["kuyu"] = kuyu

V = [
    dict(t=0.5, bg="oda", cast=[(300, 0.95, dict(GUL, look=(0.8, 0), smile=0.8)), (760, 0.95, dict(HAN, look=(-0.8, 0)))], sp=0,
         balon=("Anlatsana!", 360, 560, (300, 740))),
    dict(t=3.4, bg="oda", cast=[(300, 0.95, dict(GUL, look=(0.8, 0))), (760, 0.95, dict(HAN, look=(-0.8, 0), smile=0.6, kol="isaret"))], sp=1,
         yazi=("SEANSA KATILDIM!", "#ffd23f")),
    dict(t=8.3, bg="duz_lacivert", cast=[(300, 0.95, dict(KOC, look=(0.8, 0), smile=0.7)), (760, 0.95, dict(HAN, closed=True))], sp=0,
         yazi=("4 KERE BURUNDAN AL, AĞIZDAN VER", "#ffffff")),
    dict(t=16.6, bg="duz_lacivert", prop=[("kuyu", 540, 1250, 1.2)], cast=[(540, 0.9, dict(HAN, closed=True, y=780))], sp=0,
         yazi=("DERİN KUYUYA İN…", "#9fd6ff")),
    dict(t=19.6, bg="duz_lacivert", prop=[("kuyu", 540, 1250, 1.2)], cast=[(540, 0.9, dict(HAN, closed=True, smile=0.8, y=780))], sp=0, fx="kalp",
         yazi=("EN MUTLU ANINI YAŞA", "#ffd23f")),
    dict(t=27.6, bg="duz_lacivert", prop=[("kuyu", 540, 1250, 1.2)], cast=[(540, 0.9, dict(HAN, wide=1.4, y=700, kol="yukari"))], sp=0, fx="unlem", fx_xy=(560, 600),
         yazi=("4 SANİYE DOLDU, ÇIK!", "#e8433f")),
    dict(t=33.3, bg="duz_lacivert", prop=[("kuyu", 540, 1250, 1.2)], cast=[(540, 0.9, dict(HAN, closed=True, smile=-0.6, y=780))], sp=0,
         yazi=("EN ÜZGÜN ANINI YAŞA", "#9fd6ff")),
    dict(t=40.4, bg="duz_lacivert", prop=[("kuyu", 540, 1250, 1.2)], cast=[(540, 0.9, dict(HAN, closed=True, angry=0.3, y=780))], sp=0, fx="ter", fx_xy=(560, 640),
         yazi=("HANGİSİNİ SEÇSEM…", "#ffffff")),
    dict(t=46.1, bg="duz_lacivert", prop=[("kuyu", 540, 1250, 1.2)], cast=[(540, 0.9, dict(HAN, wide=1.5, y=700))], sp=0, fx="unlem", fx_xy=(560, 600),
         yazi=("SEÇEMEDEN ÇIKTIM!", "#e8433f")),
    dict(t=49.9, bg="oda", cast=[(300, 0.95, dict(GUL, look=(0.8, 0), smile=0.9)), (760, 0.95, dict(HAN, look=(-0.8, 0), sleepy=0.5))], prop=[("para", 540, 1060, 0.7)], sp=1,
         yazi=("SEANS BİTTİ, PARA GİTTİ!", "#ffd23f")),
    dict(t=56.6, bg="oda", cast=[(300, 0.95, dict(GUL, look=(0.8, 0), smile=1.0)), (760, 0.95, dict(HAN, look=(-0.8, 0), kol="isaret"))], sp=1,
         balon=("Söyleme, aramızda kalsın!", 640, 560, (760, 740))),
]
run(ep, bolum(ep, V, HOOK, "Siz hiç böyle bir seansa girdiniz mi?"), sys.argv)
