"""106: Gece dağda altın ararken kara kedi ona sövdü. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7714400448735612168"
ep = Episode(D + "/src.mp4", D + "/tr.json", 64.5, {"oraslı": "o****u", "orospu": "o****u", "Eletini": "Feneri", "eletini": "feneri", "sıcadık": "sıcacık", "Siktir": "S*ktir",
    "yavaş": "yavaşça", "yolum": "yoluma", "sertimi": "sırtıma"})
HOOK = ("Gece dağda altın arıyordum…", "KEDİ BANA SÖVDÜ!")
DAYI = {"tip": "yasli", "shirt": "#4a4a3a", "cap": True}

def kedi(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 0, 70, 50); c.set_source_rgb(0.08, 0.08, 0.1); c.fill(); ell(c, 0, -70, 45, 40); c.fill()
    for sg in (-1, 1):
        c.move_to(sg * 20, -100); c.line_to(sg * 40, -140); c.line_to(sg * 44, -90); c.close_path(); c.fill()
        ell(c, sg * 16, -74, 9, 11); c.set_source_rgb(1, 0.9, 0.2); c.fill(); c.set_source_rgb(0.08, 0.08, 0.1)
    c.set_line_width(14); c.move_to(60, 10); c.curve_to(120, -20 + 20 * math.sin(t * 3), 110, -80, 90, -90); c.stroke(); c.restore()

def kaya(c, x, y, s, t):
    c.move_to(x - 200 * s, y); c.line_to(x - 140 * s, y - 120 * s); c.line_to(x + 60 * s, y - 150 * s); c.line_to(x + 200 * s, y); c.close_path(); fs(c, "#6b6f73", 7)

def fener(c, x, y, s, t):
    c.move_to(x, y); c.line_to(x + 500 * s, y - 220 * s); c.line_to(x + 500 * s, y + 60 * s); c.close_path(); c.set_source_rgba(1, 1, 0.7, 0.25); c.fill()

P["kedi"] = kedi; P["kaya"] = kaya; P["fener"] = fener
K = [("kaya", 780, 1150, 1.0), ("kedi", 800, 940, 0.9)]
V = [
    dict(t=0.0, bg="orman_gece", prop=K, cast=[(260, 0.9, dict(DAYI, wide=1.4))], sp=0, yazi=("\"ULAN O*****U ÇOCUĞU!\"", "#e8433f"), yazi_y=600),
    dict(t=5.0, bg="orman_gece", prop=K, cast=[(260, 0.9, dict(DAYI, look=(1, 0)))], sp=0, yazi=("KİM SÖYLÜYOR? KEDİ!", "#ffd23f")),
    dict(t=10.0, bg="orman_gece", prop=[("fener", 380, 860, 1.0)] + K, cast=[(260, 0.9, dict(DAYI, look=(1, 0), kol="isaret"))], sp=0, yazi=("FENERİ TUTTUM…", "#ffffff")),
    dict(t=13.0, bg="orman_gece", prop=[("fener", 380, 860, 1.0)] + K, cast=[(260, 0.9, dict(DAYI, look=(1, 0), wide=1.6))], sp=0, fx="unlem", fx_xy=(300, 600),
         balon=("Feneri gözüme tutma!", 700, 600, (800, 820))),
    dict(t=18.0, bg="duz_lacivert", cast=[(540, 1.1, dict(DAYI, wide=1.7))], sp=0, zoom=1.15, cy=900, fx="ter", fx_xy=(560, 640), yazi=("DONDUM KALDIM!", "#9fd6ff")),
    dict(t=31.0, bg="orman_gece", prop=K, cast=[(260, 0.9, dict(DAYI, look=(1, 0), sleepy=0.3))], sp=0,
         balon=("Herkes sıcak yatağında, sen dağda altın arıyorsun!", 600, 600, (800, 820))),
    dict(t=45.0, bg="orman_gece", prop=K, cast=[(260, 0.9, dict(DAYI, look=(1, 0), smile=-0.4))], sp=0, balon=("S*ktir git evine!", 680, 600, (800, 820))),
    dict(t=51.0, bg="orman_gece", cast=[(600, 0.9, dict(DAYI, look=(-1, 0), dx_hiz=-120))], prop=[("bavul", 760, 1110, 0.6)], sp=0, yazi=("ÇANTAMI ALDIM, EVE!", "#ffd23f")),
]
run(ep, bolum(ep, V, HOOK, "Siz olsanız ne yapardınız?"), sys.argv)
