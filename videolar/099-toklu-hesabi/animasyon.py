"""099: Ağanın toklu hesabı (köy hikâyesi). Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7717962804195560722"
ep = Episode(D + "/src.mp4", D + "/tr.json", 67.5, {"oyun": "koyun", "kovalogurt": "kova yoğurt", "Begümeş": "Ağam", "Sorma.": "sorma.",
                                                  "uçtuğu": "uçtu", "ödüç": "toklu", "verine": "verdi", "kel": "kel", "aklını": "akıyla"})
HOOK = ("Ağa 100 toklu verdi…", "HESABI BİR TÜRLÜ TUTMADI!")
AGA = {"tip": "abi", "shirt": "#5a3a2a", "pants": "#3c3a3f"}
KOY = {"tip": "yasli", "shirt": "#6b8a4a", "cap": True}


def koyunlar(c, x, y, s, t, n=7):
    for k in range(n):
        xx = x - 300 * s + (k % 4) * 180 * s + (k // 4) * 90 * s
        yy = y + (k // 4) * 80 * s + 6 * math.sin(t * 5 + k)
        ell(c, xx, yy, 70 * s, 48 * s); fs(c, "#f2efe6", 5)
        ell(c, xx + 60 * s, yy - 20 * s, 26 * s, 22 * s); fs(c, "#3a3a3a", 4)
        for lx in (-35, 35):
            c.set_source_rgb(*rgb(INK)); c.rectangle(xx + lx * s - 5, yy + 40 * s, 10, 34 * s); c.fill()


def kova(c, x, y, s, t):
    c.move_to(x - 70 * s, y - 90 * s); c.line_to(x + 70 * s, y - 90 * s); c.line_to(x + 50 * s, y + 40 * s); c.line_to(x - 50 * s, y + 40 * s); c.close_path(); fs(c, "#c9ccd1", 6)
    ell(c, x, y - 90 * s, 70 * s, 16 * s); fs(c, "#fbfbf6", 4)


def kurt(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 0, 110, 55); fs(c, "#7a7a80", 6); ell(c, 110, -40, 50, 40); fs(c, "#7a7a80", 6)
    c.move_to(95, -75); c.line_to(105, -115); c.line_to(125, -78); c.close_path(); fs(c, "#7a7a80", 4)
    ell(c, 125, -48, 7, 7); c.set_source_rgb(1, 0.9, 0.2); c.fill(); c.restore()


P["koyunlar"] = koyunlar; P["kova"] = kova; P["kurt"] = kurt
L = (300, 0.95); R = (780, 0.95)

V = [
    dict(t=1.0, bg="sokak", prop=[("koyunlar", 540, 1200, 1.0)], cast=[(L[0], L[1], AGA), (R[0], R[1], dict(KOY, look=(-0.8, 0)))], sp=0,
         yazi=("AĞA KÖYLÜYE 100 TOKLU VERDİ", "#ffd23f"), yazi_y=600),
    dict(t=10.6, bg="sokak", prop=[("kova", 640, 1060, 0.8)], cast=[(L[0], L[1], dict(AGA, look=(0.8, 0))), (R[0], R[1], dict(KOY, look=(-0.8, 0), smile=0.7))], sp=0,
         yazi=("KÖYLÜ BİR KOVA YOĞURTLA GELDİ", "#ffffff")),
    dict(t=17.9, bg="sokak", cast=[(L[0], L[1], dict(AGA, look=(0.8, 0), smile=0.6)), (R[0], R[1], dict(KOY, look=(-0.8, 0)))], sp=0,
         balon=("Bizim toklular nasıl?", 380, 560, (300, 740))),
    dict(t=22.7, bg="sokak", cast=[(L[0], L[1], dict(AGA, look=(0.8, 0))), (R[0], R[1], dict(KOY, look=(-0.8, 0), sleepy=0.5))], sp=0,
         balon=("Ağam, sorma…", 760, 560, (780, 740))),
    dict(t=24.6, bg="orman", prop=[("koyunlar", 540, 1150, 0.8)], sp=None, shake=4, yazi=("BAŞ TOKLU KAYADAN UÇTU, 5'İ PEŞİNDEN!", "#e8433f")),
    dict(t=31.9, bg="orman_gece", prop=[("koyunlar", 540, 1150, 0.8)], sp=None, fx="yildiz", fx_xy=(540, 600), shake=10,
         yazi=("ŞİMŞEK PATLADI: 90 TOKLU ATLADI!", "#ffd23f")),
    dict(t=39.4, bg="sokak", cast=[(L[0], L[1], dict(AGA, look=(0.8, 0), wide=1.3)), (R[0], R[1], dict(KOY, look=(-0.8, 0), kol="isaret"))], sp=0,
         yazi=("BİRİNİ KASABA SATTIK…", "#ffffff"), yazi2=(5.0, "BİRİNİ KELOĞLAN ALDI", "#ffd23f")),
    dict(t=48.6, bg="orman", prop=[("kurt", 540, 1100, 1.0)], sp=None, yazi=("BİRİNİ KURT YEDİ, BİRİNİ DE…", "#ffffff")),
    dict(t=54.2, bg="duz_kirmizi", prop=[("kova", 540, 600, 1.0)], cast=[(540, 1.05, dict(AGA, angry=1.0))], sp=0, shake=8, fx="ofke", fx_xy=(540, 700),
         yazi=("YOĞURDU BAŞINDAN DÖKTÜ!", "#ffffff"), yazi_y=380),
    dict(t=60.0, bg="sokak", cast=[(540, 1.0, dict(KOY, smile=1.0, kol="yukari"))], sp=0, fx="yildiz", fx_xy=(540, 620),
         yazi=("YÜZÜMÜZÜN AKIYLA HESABI VERDİK!", "#ffd23f")),
]
run(ep, bolum(ep, V, HOOK, "Köylü haklı mı, ağa mı?"), sys.argv)
