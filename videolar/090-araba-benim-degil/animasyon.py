"""090: 'Araba benim değil ki' — park cezası anısı (kullanıcının gönderdiği link, @viralmasallar). Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/link2"
ep = Episode(D + "/src.mp4", D + "/tr.json", 57.4, {"film": "filmli", "can": "cam", "yazmazsak": "yazmazsan", "ektazı": "egzoz",
                                                  "yanmış": "yanlışmış"})
HOOK = ("Polis arabama ceza yazdı…", "AMA ARABA BENİM DEĞİL!")
BEN = {"tip": "erkek", "shirt": "#9aa0a6", "hair": "bald", "moustache": True, "pants": "#33415c"}
POL = {"tip": "erkek", "shirt": "#2b3a55", "cap": True, "pants": "#1f2a3d"}


def ceza(c, x, y, s, t):
    rrect(c, x - 80 * s, y - 50 * s, 160 * s, 100 * s, 6 * s); fs(c, "#fffbe6", 5)
    text(c, "CEZA", x, y + 14 * s, 38 * s, "#c8233f", None)


def servis(c, x, y, s, t):
    p_otobus(c, x, y, s, t)


P["ceza"] = ceza; P["servis"] = servis
CAR = ("otomobil", 540, 1130, 1.25)
L = (170, 0.9); R = (910, 0.9)

V = [
    dict(t=0.0, bg="sokak", arka=[CAR], cast=[(L[0], L[1], dict(BEN, smile=0.5)), (R[0], R[1], dict(POL, look=(-0.8, 0), dx_hiz=-40))], sp=0,
         yazi=("ARABAYA YASLANMIŞIM…", "#ffd23f"), yazi_y=640),
    dict(t=3.9, bg="sokak", arka=[CAR], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0))), (R[0], R[1], dict(POL, look=(-0.8, 0), angry=0.4))], sp=1,
         balon=("Park yeri yanlış, yazarım!", 660, 560, (910, 740))),
    dict(t=7.0, bg="sokak", arka=[CAR], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0), smile=0.6)), (R[0], R[1], dict(POL, look=(-0.8, 0)))], sp=0,
         balon=("Yaz.", 330, 560, (170, 740))),
    dict(t=8.5, bg="sokak", arka=[CAR], prop=[("ceza", 520, 975, 1.0)], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0))), (R[0], R[1], dict(POL, look=(-0.8, 0), kol="isaret"))], sp=0,
         yazi=("CEZA SİLECEKTE!", "#ffffff")),
    dict(t=10.4, bg="duz_lacivert", cast=[(330, 1.0, dict(BEN, look=(0.8, 0), sleepy=0.6)), (760, 1.0, dict(POL, look=(-0.8, 0), angry=0.8))], sp=0, zoom=1.1, cy=900,
         yazi=("TERS TERS BAKIŞMA", "#ffd23f")),
    dict(t=12.7, bg="sokak", arka=[CAR], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0), sleepy=0.5)), (R[0], R[1], dict(POL, look=(-0.8, 0), angry=0.8))], sp=0,
         balon=("Ne var, bakmak yasak mı?", 360, 560, (170, 740))),
    dict(t=16.2, bg="sokak", arka=[CAR], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0))), (R[0], R[1], dict(POL, look=(-0.8, 0), angry=1.0, kol="isaret"))], sp=1,
         fx="ofke", fx_xy=(910, 620), balon=("Bir şey daha buldurtma bana!", 640, 560, (910, 740))),
    dict(t=24.6, bg="sokak", arka=[CAR], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0), smile=0.7)), (R[0], R[1], dict(POL, look=(-0.8, 0), angry=0.6))], sp=1,
         yazi=("CAMLAR FİLMLİ Mİ? YAZIYORUM!", "#ffffff")),
    dict(t=26.7, bg="sokak", arka=[CAR], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0), smile=0.8, kol="isaret")), (R[0], R[1], dict(POL, look=(-0.8, 0)))], sp=0,
         balon=("Yazmazsan adam değilsin!", 380, 560, (170, 740))),
    dict(t=29.2, bg="sokak", arka=[CAR], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0), smile=0.9)), (R[0], R[1], dict(POL, look=(1, 0), dx_hiz=50))], sp=0,
         balon=("Memur bey!", 340, 560, (170, 740))),
    dict(t=33.0, bg="sokak", arka=[CAR], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0), smile=1.0, kol="isaret")), (R[0], R[1], dict(POL, look=(-0.8, 0), wide=1.4))], sp=0,
         yazi=("ABARTI EGZOZ DA VAR, ONU DA YAZ!", "#ffd23f")),
    dict(t=37.3, bg="duz_kirmizi", cast=[(330, 1.0, dict(BEN, smile=1.0, wide=1.3)), (760, 1.0, dict(POL, wide=1.5, look=(-0.8, 0)))], sp=0, fx="yildiz", fx_xy=(760, 560),
         balon=("Manyak mısın lan sen?", 700, 560, (760, 720)), yazi=("MANYAĞIM!", "#ffffff"), yazi_y=380),
    dict(t=40.0, bg="sokak", arka=[CAR], prop=[("ceza", 470, 975, 0.9), ("ceza", 620, 990, 0.9)], cast=[(L[0], L[1], dict(BEN, smile=0.8)), (R[0], R[1], dict(POL, look=(-0.8, 0), angry=0.7))],
         sp=0, yazi=("YAZDI DA YAZDI…", "#ffffff")),
    dict(t=41.9, bg="sokak", arka=[("servis", 600, 1150, 1.1)], cast=[(180, 0.8, dict(POL, look=(1, 0), wide=1.3))], sp=0,
         yazi=("ŞİRKET SERVİSİ GELDİ, BİNDİM!", "#ffd23f")),
    dict(t=46.4, bg="sokak", arka=[CAR], cast=[(L[0], L[1], dict(POL, look=(1, 0), angry=0.6, kol="isaret")), (R[0], R[1], dict(BEN, look=(-0.8, 0), smile=0.8))], sp=0,
         balon=("Nereye? Ya araba?!", 380, 560, (170, 740))),
    dict(t=49.4, bg="duz_sari", cast=[(540, 1.1, dict(BEN, smile=1.0))], sp=0, zoom=1.15, cy=900, fx="yildiz", fx_xy=(540, 560),
         yazi=("ARABA BENİM DEĞİL Kİ!", "#e8433f")),
    dict(t=52.2, bg="sokak", arka=[CAR], prop=[("ceza", 470, 975, 0.9), ("ceza", 620, 990, 0.9)], cast=[(R[0], R[1], dict(POL, wide=1.6, look=(-0.8, 0)))], sp=0,
         fx="ter", fx_xy=(910, 700), yazi=("MEMURLARA YARDIMCI OLMAK LAZIM", "#ffd23f")),
]
run(ep, bolum(ep, V, HOOK, "Siz olsanız ne yapardınız?"), sys.argv)
