"""088: Caner Dağlı — Kadınlar beni erkek olarak görmüyor (kadınların hâli). Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday12/7442347226128469255"
ep = Episode(D + "/src.mp4", D + "/tr.json", 61.4, {"Kaysu'la": "Kayısıyla", "aklımı": "aklımı", "Dikilay": "İlayda",
                                                    "çıkarmışındır": "çıkarmışsındır", "sıçmadıkları": "s*çmadıkları"})
HOOK = ("Kızlar beni erkek saymıyor…", "VE KONUŞTUKLARI ŞEY…")
CANER = {"tip": "erkek", "shirt": "#5aa05a", "hair": "short"}
K1 = {"tip": "kadin", "shirt": "#c74b6b", "hair_col": "#2a1d17"}
K2 = {"tip": "kadin", "shirt": "#e0b040", "hair_col": "#8a4a2a"}
K3 = {"tip": "kadin", "shirt": "#4b7fc7", "hair_col": "#4a2a1a"}
ILAYDA = {"tip": "kadin", "shirt": "#9b5ac7", "hair_col": "#c9a24a"}


def kafe(ctx, t):
    bg_restoran(ctx, t)


BG["kafe"] = kafe
KIZLAR = [(150, 0.75, K1), (330, 0.75, K2), (750, 0.75, K3), (930, 0.75, dict(K1, shirt="#5aa05a"))]

V = [
    dict(t=0.0, bg="sahne", cast=[(540, 1.05, CANER)], prop=[("mikrofon", 720, 800, 1.0)], sp=0,
         yazi=("ERKEK SAYILMAYAN ADAM", "#ffd23f"), yazi_y=560),
    dict(t=10.3, bg="sokak", cast=[(200, 0.75, K1), (380, 0.75, K2), (560, 0.85, dict(CANER, smile=0.4)), (740, 0.75, K3)],
         prop=[("bavul", 950, 1110, 0.7)], sp=None, yazi=("\"BİZİM BURHAN\"", "#ffffff")),
    dict(t=13.6, bg="sokak", cast=[(240, 0.75, K1), (440, 0.75, K2), (760, 0.85, dict(CANER, sleepy=0.5, dx_hiz=0))],
         prop=[("bavul", 620, 1110, 0.6), ("bavul", 900, 1110, 0.7)], sp=0, yazi=("ALIŞVERİŞ HAMALI = BEN", "#ffd23f")),
    dict(t=18.6, bg="kafe", cast=KIZLAR[:2] + [(540, 0.85, dict(CANER))] + KIZLAR[2:], sp=None,
         yazi=("HER ŞEYİ BANA ANLATIYORLAR", "#ffffff")),
    dict(t=22.4, bg="kafe", cast=KIZLAR[:2] + [(540, 0.85, dict(CANER, wide=1.4))] + KIZLAR[2:], sp=None, fx="unlem", fx_xy=(540, 700),
         yazi=("KONU: TUVALET!", "#e8433f")),
    dict(t=30.0, bg="kafe", cast=KIZLAR[:2] + [(540, 0.85, dict(CANER, closed=True))] + KIZLAR[2:], sp=None,
         balon=("4 gündür çıkamıyorum!", 260, 560, (150, 720)), yazi=("5 GÜN!", "#ffd23f"), yazi_y=380),
    dict(t=32.6, bg="kafe", cast=KIZLAR[:2] + [(540, 0.85, dict(CANER, closed=True))] + KIZLAR[2:], sp=None,
         prop=[("pogaca", 480, 1150, 0.8)], balon=("Kayısı yedim, çıkarıyor!", 800, 560, (930, 720))),
    dict(t=39.1, bg="sahne", cast=[(540, 1.05, dict(CANER, smile=0.6))], prop=[("mikrofon", 720, 800, 1.0)], sp=0,
         yazi=("HERKES YAPIYOR, TAMAM!", "#ffffff")),
    dict(t=41.6, bg="kafe", cast=KIZLAR[:2] + [(540, 0.85, dict(CANER))] + KIZLAR[2:], sp=None, yazi=("KAFEDE 4 KIZ + BEN", "#ffd23f")),
    dict(t=44.5, bg="kafe", cast=KIZLAR[:2] + [(540, 0.85, dict(CANER)), (1000, 0.8, dict(ILAYDA, smile=1.0, look=(-1, 0), dx_hiz=-120))] + KIZLAR[2:3],
         sp=None, balon=("Bugün nihayet çıktım!", 560, 560, (820, 720))),
    dict(t=49.6, bg="kafe", cast=[(330, 0.95, dict(CANER, smile=0.9, look=(0.8, 0))), (760, 0.9, dict(ILAYDA, look=(-0.8, 0)))], sp=0,
         balon=("Komodo ejderi gibi çıkarmışsındır!", 540, 560, (330, 720))),
    dict(t=52.6, bg="kafe", cast=[(330, 0.95, dict(CANER, wide=1.4, look=(0.8, 0))), (760, 0.9, dict(ILAYDA, angry=0.9, look=(-0.8, 0), kol="isaret"))],
         sp=None, fx="ofke", fx_xy=(760, 620), balon=("Sen benimle nasıl konuşuyorsun?!", 600, 560, (760, 720))),
    dict(t=56.7, bg="sahne", cast=[(540, 1.05, dict(CANER, angry=0.6, kol="yukari"))], prop=[("mikrofon", 720, 800, 1.0)], sp=0,
         yazi=("5 KIZ VAR, AYIP OLAN BEN Mİ?!", "#e8433f")),
]
run(ep, bolum(ep, V, HOOK, "Arkadaş grubunuzun Burhan'ı kim?"), sys.argv)
