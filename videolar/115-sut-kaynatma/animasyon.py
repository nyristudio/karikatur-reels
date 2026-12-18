"""115: 'Ben salak mıyım, sütü kaynatamaz mıyım?' — mutfak yangını. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday15/7677715479024110856"
ep = Episode(D + "/src.mp4", D + "/tr.json", 48.8, {"kaynatamıyım?": "kaynatamayayım?", "köpü": "köpüğü", "Biz": "Bir", "Akıma": "Aklıma", "kötük.": "köpük.",
    "Temizemeye": "Temizlemeye", "Ket": "Kâğıt", "aşığım.": "açtım.", "lavabusa": "lavabosu", "kaynamı�": "kaynattım", "İzlem": "Gizem"})
HOOK = ("\"Sütü kaynatabilir misin?\"", "MUTFAK ALEV ALDI!")
OMER = {"tip": "erkek", "shirt": "#2f3640", "hair": "short", "beard": True}
GIZEM = {"tip": "kadin", "shirt": "#c74b6b", "hair_col": "#3a2419"}

def tencere(c, x, y, s, t, kopuk=0.0):
    rrect(c, x - 110 * s, y - 90 * s, 220 * s, 110 * s, 20 * s); fs(c, "#8a8f94", 6)
    if kopuk:
        for k in range(7):
            ell(c, x - 100 * s + k * 34 * s, y - 100 * s - 40 * kopuk * s * (1 + 0.3 * math.sin(t * 8 + k)), 34 * s, 30 * s); fs(c, "#fffbe6", 3)

P["tencere"] = lambda c, x, y, s, t: tencere(c, x, y, s, t)
P["tencere_kopuk"] = lambda c, x, y, s, t: tencere(c, x, y, s, t, 1.0)
L = (300, 0.95); R = (780, 0.95)
V = [
    dict(t=0.0, bg="oda", cast=[(L[0], L[1], dict(OMER, look=(0.8, 0))), (R[0], R[1], dict(GIZEM, look=(-0.8, 0), smile=0.6, kol="telefon"))], sp=1,
         balon=("Sütü kaynatabilir misin?", 660, 560, (780, 740))),
    dict(t=4.0, bg="oda", cast=[(L[0], L[1], dict(OMER, look=(0.8, 0), angry=0.5, kol="isaret")), (R[0], R[1], dict(GIZEM, look=(-0.8, 0)))], sp=0,
         balon=("Ben salak mıyım?!", 380, 560, (300, 740))),
    dict(t=6.0, bg="mutfak", prop=[("tencere", 540, 980, 1.0)], cast=[(820, 0.9, dict(OMER, look=(-0.8, 0.3), smile=0.6))], sp=0, yazi=("TENCERE, SÜT, ALTINI AÇTIM", "#ffffff")),
    dict(t=10.0, bg="mutfak", prop=[("tencere", 540, 980, 1.0)], cast=[(820, 0.9, dict(OMER, look=(-0.8, 0.3)))], sp=0, yazi=("\"KAYNARSA ÜFLE!\"", "#ffd23f")),
    dict(t=14.0, bg="mutfak", prop=[("tencere_kopuk", 540, 980, 1.0)], cast=[(820, 0.9, dict(OMER, wide=1.6, look=(-0.8, 0.3)))], sp=0, fx="unlem", fx_xy=(820, 600),
         yazi=("DÖNDÜM… KÖPÜRÜYOR!", "#e8433f")),
    dict(t=20.0, bg="mutfak", prop=[("tencere_kopuk", 540, 980, 1.0)], cast=[(760, 0.9, dict(OMER, closed=True, look=(-0.8, 0.3)))], sp=0, shake=4,
         yazi=("ÜFLEDİM: HER YER KÖPÜK!", "#ffffff")),
    dict(t=22.0, bg="mutfak", prop=[("tencere", 540, 980, 1.0), ("ates", 820, 1000, 0.6)], cast=[(760, 0.9, dict(OMER, wide=1.3))], sp=0,
         yazi=("PEÇETENİN UCU YANDI…", "#ffd23f")),
    dict(t=29.0, bg="mutfak", prop=[("ates", 540, 1100, 1.2)], cast=[(820, 0.9, dict(OMER, wide=1.7, kol="yukari"))], sp=0, shake=8, fx="unlem", fx_xy=(820, 600),
         yazi=("ÇÖPÜ AÇTIM: ALEV!", "#e8433f")),
    dict(t=35.0, bg="mutfak", prop=[("ates", 540, 1100, 0.6)], cast=[(760, 0.9, dict(OMER, angry=0.6, kol="isaret"))], sp=0, fx="ter", fx_xy=(760, 640),
         yazi=("ELLE SU ATIP SÖNDÜRDÜM", "#ffffff")),
    dict(t=42.0, bg="oda", cast=[(L[0], L[1], dict(OMER, sleepy=0.6)), (R[0], R[1], dict(GIZEM, look=(-0.8, 0), wide=1.3))], sp=0,
         balon=("Ben bu işi yapamıyorum…", 420, 560, (300, 740))),
    dict(t=47.0, bg="duz_sari", cast=[(540, 1.05, dict(OMER, angry=0.5, kol="isaret"))], sp=0, yazi=("BEN SALAK MIYIM YA?!", "#e8433f")),
]
run(ep, bolum(ep, V, HOOK, "Mutfakta sizin rekorunuz ne?"), sys.argv)
