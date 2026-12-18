"""114: Evde 3 klima var, babam hiç açtırmıyor — 'doğal klima, camı aç'. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday15/7671407391006526728"
ep = Episode(D + "/src.mp4", D + "/tr.json", 41.4, {"Ferişkeçilsin": "Felç geçirirsin", "eşyoğluşun": "eşşoğlu eşşeğin", "Eşyoğluşun": "Eşşoğlu eşşeğin", "dalanma": "dalağına", "vurdumu": "vurur mu",
    "felcede.": "felç eder.", "Felceder": "Felç eder", "yazdıktayız.": "yazdayız.", "Ebesinin": "Ebesinin"})
HOOK = ("Evde 3 klima var…", "BABAM BİR KERE AÇTIRMADI!")
BEN = {"tip": "kadin", "shirt": "#e0b040", "hair_col": "#3a2419"}
BABA = {"tip": "yasli", "shirt": "#f2efe6"}

def klima(c, x, y, s, t):
    rrect(c, x - 170 * s, y - 50 * s, 340 * s, 100 * s, 20 * s); fs(c, "#ffffff", 6)
    c.set_source_rgb(*rgb(INK)); c.set_line_width(4); c.move_to(x - 140 * s, y + 25 * s); c.line_to(x + 140 * s, y + 25 * s); c.stroke()

def isi(c, x, y, s, t):
    for k in range(5):
        xx = x - 200 + k * 100; c.set_source_rgba(1, 0.5, 0.2, 0.4); c.set_line_width(6); c.move_to(xx, y)
        for j in range(6): c.line_to(xx + 12 * math.sin(t * 6 + j + k), y - j * 40)
        c.stroke()

P["klima"] = klima; P["isi"] = isi
K = ("klima", 700, 380, 1.0)
L = (300, 0.95); R = (780, 0.95)
V = [
    dict(t=0.0, bg="oda", prop=[K], cast=[(540, 1.0, dict(BEN, angry=0.4))], sp=0, yazi=("3 KLİMA, 1 KERE BİLE ÇALIŞMADI", "#ffd23f"), yazi_y=640),
    dict(t=5.0, bg="oda", prop=[K], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0))), (R[0], R[1], dict(BABA, look=(-0.8, 0), angry=0.9, kol="isaret"))], sp=0,
         fx="ofke", fx_xy=(780, 600), balon=("Klima adamı felç eder!", 680, 560, (780, 740))),
    dict(t=9.0, bg="duz_kirmizi", prop=[("isi", 540, 1300, 1.0)], cast=[(540, 1.05, dict(BEN, wide=1.3))], sp=0, fx="ter", fx_xy=(540, 640),
         yazi=("BABA, YANIYORUZ!", "#ffffff")),
    dict(t=13.0, bg="oda", prop=[K], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0), kol="isaret")), (R[0], R[1], dict(BABA, look=(-0.8, 0), angry=0.6))], sp=0,
         balon=("Kullanmayacaksan niye aldın?!", 420, 560, (300, 740))),
    dict(t=17.0, bg="oda", prop=[K], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0))), (R[0], R[1], dict(BABA, look=(-0.8, 0), angry=0.8, kol="yukari"))], sp=0,
         yazi=("\"CAMI AÇ: DOĞAL KLİMA!\"", "#ffd23f")),
    dict(t=28.0, bg="salon", prop=[K], cast=[(540, 0.95, dict(BEN, smile=0.8, kol="isaret"))], sp=0, yazi=("GECE YARISI GİZLİCE AÇIYORUM…", "#9fd6ff")),
    dict(t=32.0, bg="salon", prop=[K], cast=[(300, 0.9, dict(BEN, closed=True, rot=-1.4, y=1000)), (780, 0.9, dict(BABA, sleepy=0.8, dx_hiz=-40))], sp=0,
         fx="zz", fx_xy=(300, 900), yazi=("1 SAAT SONRA: GELİP KAPATIYOR!", "#ffffff")),
    dict(t=36.0, bg="salon", prop=[K], cast=[(L[0], L[1], dict(BEN, wide=1.3, look=(0.8, 0))), (R[0], R[1], dict(BABA, look=(-0.8, 0), sleepy=0.5))], sp=0,
         balon=("Klimayı kim kapattı?!", 420, 560, (300, 740))),
    dict(t=40.0, bg="duz_sari", cast=[(540, 1.05, dict(BEN, sleepy=0.6, smile=-0.3))], sp=0, yazi=("TAMAM BABA… DOĞAL KLİMA.", "#e8433f")),
]
run(ep, bolum(ep, V, HOOK, "Sizin evde klimayı kim açtırmıyor?"), sys.argv)
