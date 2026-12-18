"""107: 'Mülk Allah'ındır' — iş çok para yok diyen abinin cipi. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7715464778306669831"
ep = Episode(D + "/src.mp4", D + "/tr.json", 56.0, {"drumi": "dürüst", "ABM'nin": "AVM'nin", "şip.": "cip.", "ranch": "Range", "Rusat'ı": "ruhsatı",
    "taşlar": "taşıtlar", "verilsin,": "vergisini,", "kimi": "kim", "kulum.": "kulun.", "güle": "ortak"})
HOOK = ("\"İş çok, para yok\" diyen abi…", "ALTINDA DEV CİP!")
ABI = {"tip": "abi", "shirt": "#2f3640"}
BEN = {"tip": "erkek", "shirt": "#c8553d", "hair": "short"}

def cip(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -300, -230, 600, 200, 30); fs(c, "#1d1d22", 7); rrect(c, -220, -320, 400, 110, 20); fs(c, "#1d1d22", 7)
    rrect(c, -200, -305, 170, 80, 8); fs(c, "#8fb3c4", 4); rrect(c, 0, -305, 160, 80, 8); fs(c, "#8fb3c4", 4)
    for wx in (-190, 190):
        ell(c, wx, -30, 80, 80); fs(c, "#2b2420", 6); ell(c, wx, -30, 34, 34); fs(c, "#bdbdbd", 3)
    c.restore()

def otopark(ctx, t):
    ctx.set_source_rgb(*rgb("#8e959b")); ctx.paint()
    for k in range(5):
        ctx.set_source_rgb(*rgb("#f2d06b")); ctx.rectangle(40 + k * 220, 1150, 14, 260); ctx.fill()
    ctx.rectangle(0, 0, W, 140); ctx.set_source_rgb(*rgb("#5a6066")); ctx.fill()
    for k in range(4):
        rrect(ctx, 80 + k * 260, 40, 160, 40, 6); fs(ctx, "#fff3b0", 3)
    hatch(ctx, 0, 0, W, H, 0.04)

P["cip"] = cip; BG["otopark"] = otopark
L = (260, 0.9); R = (820, 0.9)
V = [
    dict(t=0.0, bg="sokak", cast=[(L[0], L[1], dict(BEN, look=(0.8, 0))), (R[0], R[1], dict(ABI, look=(-0.8, 0), sleepy=0.4))], sp=0,
         balon=("İş çok, para yok.", 760, 560, (820, 740)), yazi=("MAHALLEDEKİ ABİ", "#ffd23f"), yazi_y=620),
    dict(t=6.0, bg="sokak", cast=[(L[0], L[1], dict(BEN, look=(0.8, 0))), (R[0], R[1], dict(ABI, look=(-0.8, 0), sleepy=0.5, smile=-0.3))], sp=0,
         balon=("Yaprak kımıldamıyor…", 740, 560, (820, 740))),
    dict(t=11.0, bg="sokak", cast=[(L[0], L[1], dict(BEN, look=(0.8, 0))), (R[0], R[1], dict(ABI, look=(-0.8, 0), smile=0.6))], sp=0,
         balon=("Gel seni eve bırakayım.", 720, 560, (820, 740))),
    dict(t=15.0, bg="otopark", arka=[("cip", 600, 1200, 1.2)], cast=[(180, 0.8, dict(BEN, wide=1.6, look=(1, 0)))], sp=0, fx="unlem", fx_xy=(200, 600),
         yazi=("BENDEN BÜYÜK CİP!", "#e8433f")),
    dict(t=20.0, bg="otopark", arka=[("cip", 600, 1200, 1.2)], cast=[(180, 0.8, dict(BEN, look=(1, 0), sleepy=0.3))], sp=0,
         yazi=("RANGE ROVER MI, ROLEX Mİ?", "#ffd23f")),
    dict(t=27.0, bg="otopark", arka=[("cip", 600, 1200, 1.0)], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0), kol="isaret")), (R[0], R[1], dict(ABI, look=(-0.8, 0), closed=True, smile=0.6))],
         sp=0, balon=("Abi bu araba senin mi?", 400, 560, (260, 740))),
    dict(t=28.0, bg="otopark", arka=[("cip", 600, 1200, 1.0)], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0))), (R[0], R[1], dict(ABI, look=(-0.8, 0), closed=True, smile=0.8, kol="yukari"))],
         sp=0, yazi=("MÜLK ALLAH'INDIR!", "#ffd23f")),
    dict(t=33.0, bg="otopark", arka=[("cip", 600, 1200, 1.0)], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0))), (R[0], R[1], dict(ABI, look=(-0.8, 0), closed=True))],
         sp=0, yazi=("RUHSAT? YERİN GÖĞÜN HEPSİ O'NUN!", "#ffffff")),
    dict(t=39.0, bg="otopark", arka=[("cip", 600, 1200, 1.0)], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0), smile=0.7, kol="isaret")), (R[0], R[1], dict(ABI, look=(-0.8, 0)))],
         sp=0, balon=("MTV'sini kim ödüyor peki?", 420, 560, (260, 740))),
    dict(t=46.0, bg="otopark", arka=[("cip", 600, 1200, 1.0)], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0))), (R[0], R[1], dict(ABI, look=(-0.8, 0), wide=1.4))],
         sp=0, balon=("Onu ben ödüyorum.", 740, 560, (820, 740))),
    dict(t=49.0, bg="duz_sari", cast=[(540, 1.1, dict(BEN, smile=1.0, kol="isaret"))], sp=0, fx="yildiz", fx_xy=(540, 600), yazi=("MÜLK ALLAH'IN, VERGİ KULUN!", "#e8433f")),
]
run(ep, bolum(ep, V, HOOK, "Sizin de böyle bir abiniz var mı?"), sys.argv)
