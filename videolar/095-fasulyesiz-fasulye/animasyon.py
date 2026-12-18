"""095: Gülşah annesini kuru fasulyeye çağırdı, fasulyeyi unuttu (aile anısı). Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7714351156117441800"
ep = Episode(D + "/src.mp4", D + "/tr.json", 32.2, {"meksik": "eksik", "dil": "değil", "dışı": "değil", "tataların": "tahtaların", "Bizi": "Beni"})
HOOK = ("Annesini fasulyeye çağırdı…", "FASULYEYİ UNUTTU!")
GUL = {"tip": "kadin", "shirt": "#e0b040", "hair_col": "#3a2419"}
ANNE = {"tip": "kadin", "shirt": "#7a4a6a", "hair_col": "#9a9a9a"}


def duduklu(c, x, y, s, t):
    rrect(c, x - 110 * s, y - 120 * s, 220 * s, 140 * s, 30 * s); fs(c, "#bfc4c9", 7)
    rrect(c, x - 125 * s, y - 135 * s, 250 * s, 30 * s, 10 * s); fs(c, "#8a8f94", 5)
    rrect(c, x - 14 * s, y - 175 * s, 28 * s, 45 * s, 6 * s); fs(c, "#2b2b33", 4)
    for k in range(3):
        yy = y - 200 * s - ((t * 80 + k * 40) % 140)
        ell(c, x + 10 * math.sin(t * 4 + k), yy, 16, 12); c.set_source_rgba(1, 1, 1, 0.6); c.fill()


def bos_tabak(c, x, y, s, t):
    ell(c, x, y, 120 * s, 36 * s); fs(c, "#f2efe6", 5); ell(c, x, y - 4 * s, 90 * s, 22 * s); fs(c, "#e8c38a", 3)


P["duduklu"] = duduklu; P["bos_tabak"] = bos_tabak
L = (330, 0.95); R = (760, 0.95)

V = [
    dict(t=0.0, bg="mutfak", cast=[(L[0], L[1], dict(GUL, look=(0.8, 0), angry=0.4)), (R[0], R[1], dict(ANNE, look=(-0.8, 0), smile=0.6))], sp=0,
         balon=("Benim B12'm eksik değil!", 420, 560, (330, 740))),
    dict(t=2.7, bg="mutfak", cast=[(L[0], L[1], dict(GUL, look=(0.8, 0))), (R[0], R[1], dict(ANNE, look=(-0.8, 0), smile=0.8, kol="isaret"))], sp=1,
         balon=("Senin tahtaların eksik!", 640, 560, (760, 740))),
    dict(t=6.0, bg="mutfak", cast=[(L[0], L[1], dict(GUL, look=(0.8, 0), sleepy=0.4)), (R[0], R[1], dict(ANNE, look=(-0.8, 0), smile=0.9))], sp=1,
         yazi=("KARBONAT? YUMURTA? UNUTUR!", "#ffd23f")),
    dict(t=13.9, bg="mutfak", cast=[(L[0], L[1], dict(GUL, look=(0.8, 0))), (R[0], R[1], dict(ANNE, look=(-0.8, 0)))], sp=1,
         balon=("Kuru fasulyeyi hatırlıyor musun?", 600, 560, (760, 740))),
    dict(t=18.0, bg="mutfak", prop=[("duduklu", 540, 1000, 1.0), ("saat", 860, 420, 0.9)], cast=[(220, 0.9, dict(ANNE, smile=0.7)), (880, 0.9, dict(GUL, smile=0.8, look=(-1, 0)))], sp=1,
         yazi=("BİR SAAT BEKLEDİK…", "#ffffff")),
    dict(t=21.5, bg="restoran", prop=[("masa", 540, 1140, 0.9), ("duduklu", 540, 1080, 0.8)], cast=[(220, 0.9, dict(ANNE, look=(1, 0))), (860, 0.9, dict(GUL, look=(-1, 0), smile=0.8))], sp=1,
         yazi=("DÜDÜKLÜYÜ AÇTIK…", "#ffd23f")),
    dict(t=25.1, bg="duz_kirmizi", prop=[("bos_tabak", 540, 1080, 1.4)], cast=[(540, 1.1, dict(GUL, wide=1.5, y=820))], sp=1, fx="unlem", fx_xy=(540, 620),
         yazi=("FASULYEYİ UNUTMUŞ!", "#ffffff")),
    dict(t=28.6, bg="restoran", prop=[("masa", 540, 1140, 0.9), ("bardak", 420, 1110, 0.8), ("bardak", 660, 1110, 0.8)],
         cast=[(220, 0.9, dict(ANNE, smile=1.0)), (860, 0.9, dict(GUL, smile=0.6, sleepy=0.3))], sp=1, yazi=("SU İÇTİK, ÇORBA NİYETİNE!", "#ffd23f")),
]
run(ep, bolum(ep, V, HOOK, "Sizin evde de böyle biri var mı?"), sys.argv)
