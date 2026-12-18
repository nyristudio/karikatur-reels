"""085: Aksel Gürel — Babam çok cimri (psikolog parası, gaz sancısı). Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday12/7455336706049412359"
ep = Episode(D + "/src.mp4", D + "/tr.json", 79.3, {"bütçemek": "bütçeme", "ayı": "parayı", "psikologe": "psikoloğu", "Gazmış": "Gazmış!",
                                                    "şaktırmıyorum": "çaktırmıyorum", "osurun": "osuruk", "zaatüre": "zatürre",
                                                    "farancit": "farenjit", "karşını": "karşılığını", "kala": "kalbe"})
HOOK = ("Psikolog parası istedim…", "BABAMIN CEVABI EFSANE!")
AKSEL = {"tip": "erkek", "shirt": "#2f3640", "hair": "short", "beard": True}
BABA = {"tip": "yasli", "shirt": "#6b5a4a", "pants": "#3c3a3f"}
DOKTOR = {"tip": "erkek", "shirt": "#f2efe6", "hair": "bald", "moustache": True}

V = [
    dict(t=0.0, bg="sahne", cast=[(540, 1.05, AKSEL)], prop=[("mikrofon", 720, 800, 1.0)], sp=0,
         yazi=("PSİKOLOG: 2500 + KDV", "#ffd23f"), yazi_y=560),
    dict(t=4.4, bg="oda", cast=[(330, 0.95, dict(AKSEL, look=(0.8, 0))), (760, 0.95, dict(BABA, look=(-0.8, 0)))], sp=0,
         prop=[("para", 540, 1180, 0.8)], yazi=("PARAYI BABAMDAN İSTEDİM", "#ffffff")),
    dict(t=12.1, bg="oda", cast=[(330, 0.95, dict(AKSEL, look=(0.8, 0))), (760, 0.95, dict(BABA, look=(-0.8, 0), angry=0.7))], sp=1,
         balon=("Niye psikoloğa gidiyorsun? Deli misin?", 540, 560, (760, 740))),
    dict(t=17.4, bg="oda", cast=[(330, 0.95, dict(AKSEL, look=(0.8, 0), kol="isaret")), (760, 0.95, dict(BABA, look=(-0.8, 0)))], sp=0,
         yazi=("PADİŞAHLIK GİBİ DÜŞÜN", "#ffd23f")),
    dict(t=22.1, bg="duz_kirmizi", cast=[(540, 1.1, dict(BABA, wide=1.5))], sp=None, zoom=1.15, cy=900,
         yazi=("BABADAN OĞULA GEÇİYOR!", "#ffffff"), yazi2=(2.3, "SEN DELİ, BEN GİDİYORUM", "#ffd23f")),
    dict(t=28.8, bg="sahne", cast=[(540, 1.05, dict(AKSEL, smile=-0.3))], prop=[("mikrofon", 720, 800, 1.0)], sp=0,
         yazi=("HİÇ ANLAMIYOR…", "#9fd6ff")),
    dict(t=37.4, bg="oda", cast=[(330, 0.95, dict(AKSEL, wide=1.4, look=(0.8, 0)))], sp=0, fx="ter", fx_xy=(330, 760),
         yazi=("DOKTORA BİLE PARA YOK!", "#e8433f")),
    dict(t=43.5, bg="duz_lacivert", cast=[(540, 1.1, dict(AKSEL, wide=1.5, closed=True))], sp=0, shake=6, zoom=1.15, cy=900,
         yazi=("KALBİM SIKIŞTI, ÖLÜYORUM!", "#e8433f")),
    dict(t=47.6, bg="ofis", cast=[(330, 0.95, dict(AKSEL, look=(0.8, 0))), (760, 0.95, dict(DOKTOR, look=(-0.8, 0)))], sp=0,
         yazi=("TESTLER, KAN, HER ŞEY…", "#ffffff")),
    dict(t=52.2, bg="ofis", cast=[(330, 0.95, dict(AKSEL, look=(0.8, 0), wide=1.4)), (760, 0.95, dict(DOKTOR, look=(-0.8, 0)))], sp=None,
         fx="yildiz", fx_xy=(330, 760), yazi=("…GAZMIŞ!", "#ffd23f")),
    dict(t=58.1, bg="ofis", cast=[(330, 0.95, dict(AKSEL, look=(0.8, 0), smile=0.5)), (760, 0.95, dict(DOKTOR, look=(-0.8, 0)))], sp=0,
         balon=("Bir de kalbe bakalım ya…", 420, 560, (330, 740))),
    dict(t=65.1, bg="oda", cast=[(330, 0.95, dict(AKSEL, look=(0.8, 0), smile=0.6)), (760, 0.95, dict(BABA, look=(-0.8, 0), angry=0.8))], sp=0,
         balon=("Baba, bir şeyim yokmuş!", 420, 560, (330, 740))),
    dict(t=69.1, bg="duz_kirmizi", cast=[(540, 1.1, dict(BABA, angry=0.9))], prop=[("para", 820, 1100, 0.8)], sp=None, fx="ofke", fx_xy=(540, 560),
         yazi=("PARAYI VERDİK, KANSER OL BARİ!", "#ffffff")),
    dict(t=78.0, bg="sahne", cast=[(540, 1.05, dict(AKSEL, smile=0.6))], prop=[("mikrofon", 720, 800, 1.0)], sp=0,
         yazi=("BABAM ÇOK CİMRİ.", "#ffd23f")),
]
run(ep, bolum(ep, V, HOOK, "Sizin babanız da cimri mi?"), sys.argv)
