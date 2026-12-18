"""113: 'Eşim dizi izleyeceğiz der' — hanımcı kocanın hazırlığı. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday15/7609063064075488519"
ep = Episode(D + "/src.mp4", D + "/tr.json", 36.7, {"jemalarımı": "pijamalarımı", "espirosa": "espresso", "kimize?": "kime?", "kuki": "kurabiye", "izler": "",
    "izlerimi": "kurabiyelerimi", "izimden": "kurabiyemden", "uyudumlarken,": "yudumlarken,", "kurdelayı": "kurdeleyi", "birkaçiyorum.": "bakıyorum."})
HOOK = ("Eşim \"dizi izleyelim\" der…", "BEN BÖYLE HAZIRLANIRIM!")
BEN = {"tip": "abi", "shirt": "#f4a7c4", "pants": "#f4a7c4"}
ES = {"tip": "kadin", "shirt": "#33415c", "hair_col": "#3a2419"}
V = [
    dict(t=0.0, bg="salon", cast=[(300, 0.9, dict(ES, look=(0.8, 0), smile=0.6)), (760, 0.9, dict(BEN, shirt="#33415c", pants="#26262c", smile=0.8, look=(-0.8, 0)))], sp=1,
         balon=("Dizi izleyeceğiz!", 360, 560, (300, 740))),
    dict(t=2.0, bg="oda", cast=[(540, 1.0, dict(BEN, smile=1.0, kol="yukari"))], sp=0, fx="kalp", yazi=("ÖNCE PİJAMALARIMI GİYERİM", "#ffd23f")),
    dict(t=6.0, bg="mutfak", prop=[("bardak", 400, 1000, 1.0), ("bardak", 520, 1000, 1.0)], cast=[(760, 0.95, dict(BEN, smile=1.0))], sp=0,
         yazi=("KARAMELLİ FRAPPUCCİNO!", "#ffffff")),
    dict(t=12.0, bg="mutfak", prop=[("pogaca", 420, 1000, 1.0)], cast=[(760, 0.95, dict(BEN, smile=1.0, closed=True))], sp=0, fx="yildiz", fx_xy=(760, 600),
         yazi=("KURABİYELER! VAY VAY VAY", "#ffd23f")),
    dict(t=15.0, bg="mutfak", prop=[("tepsi", 540, 1060, 1.0), ("kurdele", 760, 680, 1.4)], cast=[(760, 0.95, dict(BEN, smile=1.0))], sp=0,
         yazi=("KAFAMA KURDELE: HEDİYE PAKETİ!", "#e8435f")),
    dict(t=20.0, bg="salon", prop=[("tepsi", 540, 1060, 0.8), ("kurdele", 760, 700, 1.2)], cast=[(300, 0.9, dict(ES, smile=0.8)), (760, 0.9, dict(BEN, smile=1.0))], sp=0,
         yazi=("TEPSİMLE GELİRİM", "#ffffff")),
    dict(t=27.0, bg="salon", prop=[("tepsi", 540, 1060, 0.8), ("kurdele", 760, 700, 1.2)], cast=[(300, 0.9, dict(ES, smile=0.7)), (760, 0.9, dict(BEN, smile=1.0, closed=True))], sp=0,
         fx="kalp", yazi=("YUDUM YUDUM DİZİ!", "#ffd23f")),
    dict(t=31.0, bg="duz_sari", cast=[(540, 1.05, dict(BEN, smile=1.0, kol="isaret"))], prop=[("kurdele", 540, 640, 1.4)], sp=0,
         yazi=("O BEĞENİRSE: OLUMLU BAKARIM", "#e8433f"), yazi2=(3.0, "BEĞENMEZSE: OLUMSUZ!", "#ffffff")),
]
run(ep, bolum(ep, V, HOOK, "Evdeki hanımcı kim?"), sys.argv)
