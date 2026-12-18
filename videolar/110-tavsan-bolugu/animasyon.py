"""110: Astsubay izin karşılığında 2 yavru tavşan istedi, 3 anaç geldi — bölük tavşan doldu. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7716207751877201160"
ep = Episode(D + "/src.mp4", D + "/tr.json", 105.0, {"üstlüğüm": "üsteğmen", "asubayı": "astsubayı", "verizin": "izin ver", "kızanın": "kuzenin", "Tekirdan'dan": "Tekirdağ'dan",
    "izniyeter": "izni yeter", "vernek": "dernek", "sokmaz": "yoksa", "bisikoya": "disipline", "anaç": "anaç", "yavrulecek": "yavrulayacak", "yavrulecekmiş": "yavrulayacakmış",
    "karargabı": "karargâhın", "ciz": "seri", "ayvanlar": "hayvanlar", "çoğulu": "çoğaldı", "Az": "Astsubay", "subay": "", "komutum": "komutanım", "Tekirdan": "Tekirdağ"})
HOOK = ("2 yavru tavşan istedi…", "BÖLÜK TAVŞAN DOLDU!")
BEN = {"tip": "asker", "shirt": "#5d6b3a"}
ASB = {"tip": "abi", "shirt": "#4a5530", "cap": True, "pants": "#3a4426"}

def tavsanlar(c, x, y, s, t, n=3):
    for k in range(n):
        xx = x - (n - 1) * 60 * s + k * 120 * s + ((k * 37) % 50) * s
        yy = y - ((k * 53) % 90) * s - abs(20 * math.sin(t * 6 + k)) * s
        ell(c, xx, yy, 44 * s, 32 * s); fs(c, ("#f2efe6", "#c9a26a", "#8a8a8a")[k % 3], 4)
        ell(c, xx + 36 * s, yy - 26 * s, 22 * s, 20 * s); fs(c, ("#f2efe6", "#c9a26a", "#8a8a8a")[k % 3], 4)
        for e in (-8, 8): rrect(c, xx + (36 + e) * s - 5, yy - 82 * s, 10 * s, 44 * s, 5); fs(c, ("#f2efe6", "#c9a26a", "#8a8a8a")[k % 3], 3)

P["tavsan3"] = lambda c, x, y, s, t: tavsanlar(c, x, y, s, t, 3)
P["tavsan12"] = lambda c, x, y, s, t: tavsanlar(c, x, y, s, t, 9)
P["tavsan200"] = lambda c, x, y, s, t: [tavsanlar(c, x, y + r * 110 * s, s * 0.8, t + r, 9) for r in range(4)]
L = (300, 0.95); R = (780, 0.95)
V = [
    dict(t=0.0, bg="ofis", cast=[(L[0], L[1], dict(BEN, look=(0.8, 0))), (R[0], R[1], dict(ASB, look=(-0.8, 0)))], sp=0, yazi=("DÜĞÜN VAR, İZİN LAZIM", "#ffd23f"), yazi_y=600),
    dict(t=8.0, bg="ofis", cast=[(L[0], L[1], dict(BEN, look=(0.8, 0))), (R[0], R[1], dict(ASB, look=(-0.8, 0), smile=0.6, kol="isaret"))], sp=0,
         balon=("Olur ama bir şartım var!", 680, 560, (780, 740))),
    dict(t=11.0, bg="ofis", cast=[(L[0], L[1], dict(BEN, look=(0.8, 0))), (R[0], R[1], dict(ASB, look=(-0.8, 0), smile=0.9))], sp=0,
         yazi=("TEKİRDAĞ'DAN 2 YAVRU TAVŞAN!", "#ffffff")),
    dict(t=24.0, bg="sokak", cast=[(540, 0.95, dict(BEN, sleepy=0.6))], sp=0, fx="ter", fx_xy=(540, 700), yazi=("SON GÜN… TAVŞAN AKLIMDAN ÇIKMIŞ!", "#e8433f")),
    dict(t=37.0, bg="sokak", prop=[("tavsan3", 760, 1150, 1.0)], cast=[(300, 0.9, dict(BEN, look=(0.8, 0), wide=1.3))], sp=0, yazi=("YAVRU YOK: 3 ANAÇ TAVŞAN!", "#ffd23f")),
    dict(t=47.0, bg="sokak", prop=[("tavsan3", 760, 1150, 1.0)], cast=[(300, 0.9, dict(BEN, look=(0.8, 0), smile=0.6))], sp=0,
         balon=("Bir haftaya yavrularlar!", 420, 560, (300, 740))),
    dict(t=51.0, bg="ofis", prop=[("tavsan3", 540, 1150, 1.0)], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0))), (R[0], R[1], dict(ASB, look=(-0.8, 0), angry=0.6, wide=1.3))], sp=0,
         balon=("Ufak istedim, bunlar kocaman!", 680, 560, (780, 740))),
    dict(t=63.0, bg="ofis", prop=[("tavsan3", 540, 1150, 1.0)], cast=[(L[0], L[1], dict(BEN, look=(0.8, 0), smile=0.9, kol="isaret")), (R[0], R[1], dict(ASB, look=(-0.8, 0)))], sp=0,
         balon=("Komutanım, yavrularına daha rahat alışırsınız!", 540, 560, (300, 740))),
    dict(t=74.0, bg="kisla", prop=[("tavsan12", 540, 1180, 0.9)], sp=0, yazi=("2 HAFTADA 12 YAVRU!", "#ffd23f")),
    dict(t=82.0, bg="kisla", prop=[("tavsan200", 540, 1000, 0.9)], sp=0, shake=4, yazi=("2 AY SONRA: 200 TAVŞAN!", "#e8433f")),
    dict(t=91.0, bg="kisla", prop=[("tavsan200", 540, 1050, 0.8)], cast=[(540, 0.9, dict(ASB, wide=1.6, kol="yukari", y=760))], sp=0,
         balon=("Bunları ne yapacağız?!", 540, 520, (540, 640))),
    dict(t=101.0, bg="duz_sari", prop=[("tavsan200", 540, 1000, 0.9)], sp=0, yazi=("EN SON 500'E GİDİYORDU!", "#ffffff")),
]
run(ep, bolum(ep, V, HOOK, "Askerde böyle bir şey yaşadınız mı?"), sys.argv)
