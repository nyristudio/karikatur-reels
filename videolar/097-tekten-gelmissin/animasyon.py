"""097: 'Tekten gelmişsin' — askerde ilk hafta, içtimaya çayla geldi. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday11/7612033082610175239"
ep = Episode(D + "/src.mp4", D + "/tr.json", 81.6, {"İstima": "İçtima", "İstimaya": "İçtimaya", "kondak": "on dakika", "sakar": "sigara",
                                                  "asıl": "astsubayı", "ayet": "", "410": "400'de", "Araya": "Sigara", "Ciğer": "Sigara", "ayı": "",
                                                  "kullarımı": "kollarını", "Dillerini": "Dizlerinin", "yarağını": "y****ğını", "amına": "a**na",
                                                  "koyayım": "k*yayım", "koydum.": "k*ydum.", "kovardım": "korkardım", "döşendi": "dişlendi", "Ağz": "Ağzım"})
HOOK = ("399 asker içtimada…", "EKSİK OLAN BENİM!")
BEN = {"tip": "asker", "shirt": "#5d6b3a", "pants": "#4a5530"}
ASB = {"tip": "abi", "shirt": "#4a5530", "cap": True, "pants": "#3a4426"}
CAV = {"tip": "asker", "shirt": "#5d6b3a", "cap": True}


def bolukler(c, x, y, s, t):
    for r in range(3):
        for k in range(9):
            xx = x - 400 * s + k * 100 * s + (r % 2) * 50 * s
            yy = y + r * 60 * s
            ell(c, xx, yy - 60 * s, 26 * s, 28 * s); fs(c, "#e0b48a", 3)
            rrect(c, xx - 30 * s, yy - 35 * s, 60 * s, 80 * s, 14 * s); fs(c, "#5d6b3a", 3)


P["bolukler"] = bolukler

V = [
    dict(t=0.0, bg="kisla", cast=[(540, 1.0, dict(BEN, wide=1.3))], sp=0, yazi=("ASKERDE İLK HAFTA", "#ffd23f"), yazi_y=640),
    dict(t=5.0, bg="kogus", cast=[(540, 1.0, dict(BEN, sleepy=0.7))], prop=[("saat", 840, 420, 0.9)], sp=0, fx="zz", fx_xy=(540, 700),
         yazi=("İÇTİMA SABAH 5'TE", "#9fd6ff")),
    dict(t=11.0, bg="kantin", cast=[(540, 1.0, dict(BEN, smile=0.8))], prop=[("pogaca", 380, 1080, 1.0), ("cay", 720, 1080, 1.0)], sp=0,
         yazi=("2 POĞAÇA + ÇAY + SİGARA", "#ffffff")),
    dict(t=16.4, bg="kantin", cast=[(540, 1.0, dict(BEN, wide=1.5))], prop=[("saat", 860, 420, 1.0)], sp=0, fx="unlem", fx_xy=(560, 680),
         yazi=("SAAT GELMİŞ!", "#e8433f")),
    dict(t=20.4, bg="kisla", arka=[("bolukler", 540, 960, 0.9)], cast=[(220, 0.8, dict(CAV, kol="yukari", look=(1, 0))), (880, 0.8, dict(ASB, look=(-1, 0)))], sp=0,
         yazi=("ÇAVUŞ ARIYOR, ONBAŞI ARIYOR", "#ffffff")),
    dict(t=25.4, bg="kisla", arka=[("bolukler", 540, 960, 0.9)], cast=[(880, 0.85, dict(ASB, angry=0.8, look=(-1, 0)))], sp=0,
         yazi=("399 KİŞİ… 1 EKSİK", "#ffd23f"), yazi2=(3.3, "O DA SENSİN!", "#e8433f")),
    dict(t=31.1, bg="kisla", cast=[(540, 1.0, dict(BEN, smile=0.6, look=(0.6, 0)))], prop=[("cay", 680, 1000, 0.9)], sp=0,
         yazi=("AĞZIMDA SİGARA, ELİMDE ÇAY", "#ffffff")),
    dict(t=39.8, bg="kisla", arka=[("bolukler", 540, 960, 0.7)], cast=[(250, 0.85, dict(CAV, look=(1, 0))), (800, 0.85, dict(ASB, look=(-1, 0), angry=0.6))], sp=0,
         balon=("Gelen bu mu lan?", 760, 540, (800, 720))),
    dict(t=43.9, bg="kisla", cast=[(320, 0.95, dict(BEN, smile=0.7, look=(0.8, 0), dx_hiz=40)), (820, 0.95, dict(ASB, look=(-0.8, 0)))],
         prop=[("cay", 470, 1000, 0.8)], sp=0, yazi=("KABARA KABARA YÜRÜDÜM", "#ffd23f")),
    dict(t=50.4, bg="kisla", cast=[(320, 0.95, dict(BEN, look=(0.8, 0), wide=1.3)), (780, 0.85, dict(ASB, look=(-0.8, 0), y=1000, kol="yukari", smile=0.6))],
         sp=0, fx="yildiz", fx_xy=(780, 760), balon=("Tekten gelmişsin a**na k*yayım!", 520, 540, (780, 760))),
    dict(t=62.9, bg="duz_kirmizi", cast=[(540, 1.1, dict(ASB, kol="yukari", smile=0.7))], sp=0, zoom=1.1, cy=900,
         yazi=("SENİN GİBİ ASKER GÖRMEDİM!", "#ffffff")),
    dict(t=66.6, bg="kisla", cast=[(540, 1.0, dict(BEN, smile=-0.3, wide=1.3))], sp=0, fx="ter", fx_xy=(540, 700), yazi=("BEN KORKUYORDUM…", "#9fd6ff")),
    dict(t=74.3, bg="kisla", cast=[(320, 0.95, dict(BEN, look=(0.8, 0), wide=1.4)), (780, 0.95, dict(ASB, look=(-0.8, 0), angry=1.0, kol="isaret"))],
         sp=0, fx="ofke", fx_xy=(780, 620), balon=("Gel lan buraya!", 700, 540, (780, 720))),
    dict(t=79.2, bg="duz_sari", cast=[(540, 1.1, dict(BEN, closed=True, rot=-0.3))], sp=0, shake=10, fx="yildiz", fx_xy=(540, 640),
         yazi=("SONRASI… DAYAK!", "#e8433f")),
]
run(ep, bolum(ep, V, HOOK, "Sizin askerlik anınız var mı?"), sys.argv)
