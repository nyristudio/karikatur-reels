"""111: Kız arkadaşının ailesiyle tanıştığı gün taharet musluğu bozuldu. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday15/7588653498464554247"
ep = Episode(D + "/src.mp4", D + "/tr.json", 71.1, {"çalışım": "anım", "lavoya": "lavaboya", "meyze": "işim", "sonuna": "bitti", "azalmıyor.": "kapanmıyor.",
    "sona": "sonra", "köp": "kalkmış,", "götünü": "g*tümü", "Darmaya": "Bağırmaya", "ilmenli.": "işte.", "feedbackini": "yorumunu"})
HOOK = ("Kızın ailesiyle ilk yemek…", "TAHARET MUSLUĞU KAPANMADI!")
BEN = {"tip": "erkek", "shirt": "#4b7fc7", "hair": "short"}
KIZ = {"tip": "kadin", "shirt": "#e8435f", "hair_col": "#3a2419"}
ANNE = {"tip": "kadin", "shirt": "#7a4a6a", "hair_col": "#9a9a9a"}
BABA = {"tip": "yasli", "shirt": "#33415c"}

def wc(ctx, t):
    ctx.set_source_rgb(*rgb("#dfe9ee")); ctx.paint()
    for y in range(0, 1200, 80):
        for x in range(0, W, 80):
            ctx.rectangle(x + 2, y + 2, 76, 76); ctx.set_source_rgba(1, 1, 1, 0.5 if (x // 80 + y // 80) % 2 else 0.2); ctx.fill()
    rrect(ctx, 380, 980, 320, 140, 50); fs(ctx, "#ffffff", 7); rrect(ctx, 400, 820, 280, 180, 30); fs(ctx, "#f2efe6", 6)
    ctx.rectangle(0, 1180, W, 740); ctx.set_source_rgb(*rgb("#9aa5ab")); ctx.fill(); hatch(ctx, 0, 0, W, H, 0.04)

def fiskiye(c, x, y, s, t):
    for k in range(14):
        a = -1.2 + k * 0.17; L = (200 + 40 * math.sin(t * 20 + k)) * s
        c.set_source_rgba(0.45, 0.75, 1, 0.8); c.set_line_width(8); c.move_to(x, y); c.line_to(x + L * math.cos(a), y - L * abs(math.sin(a)) - 60); c.stroke()

BG["wc"] = wc; P["fiskiye"] = fiskiye
V = [
    dict(t=0.0, bg="restoran", prop=[("masa", 540, 1150, 1.0), ("yemek", 540, 1120, 1.0)],
         cast=[(160, 0.75, dict(ANNE, y=860)), (380, 0.75, dict(BABA, y=860)), (700, 0.75, dict(BEN, y=860, smile=0.6)), (920, 0.75, dict(KIZ, y=860, smile=0.8))], sp=2,
         yazi=("KIZIN AİLESİYLE İLK YEMEK", "#ffd23f"), yazi_y=600),
    dict(t=5.0, bg="wc", cast=[(800, 0.9, dict(BEN, smile=0.8))], sp=0, yazi=("YEMEKTEN SONRA LAVABOYA…", "#ffffff")),
    dict(t=9.0, bg="wc", cast=[(800, 0.9, dict(BEN, wide=1.3, kol="isaret"))], sp=0, fx="ter", fx_xy=(800, 700), yazi=("MUSLUK KAPANMIYOR!", "#e8433f")),
    dict(t=15.0, bg="wc", prop=[("fiskiye", 540, 1000, 1.0)], cast=[(820, 0.9, dict(BEN, wide=1.5, kol="yukari"))], sp=0, shake=6,
         yazi=("VİDASI GEVŞEMİŞ!", "#ffd23f")),
    dict(t=24.0, bg="wc", prop=[("fiskiye", 540, 1000, 1.3)], cast=[(820, 0.9, dict(BEN, wide=1.6, rot=-0.3))], sp=0, shake=10, fx="unlem", fx_xy=(820, 600),
         yazi=("SU TAVANA, BEN KAPIYA!", "#e8433f")),
    dict(t=29.0, bg="wc", prop=[("fiskiye", 540, 1000, 1.0)], cast=[(820, 0.9, dict(BEN, sleepy=0.5))], sp=0, yazi=("TELEFON İÇERİDE ŞARJDA…", "#9fd6ff")),
    dict(t=33.0, bg="duz_lacivert", cast=[(540, 1.1, dict(BEN, wide=1.6, kol="yukari"))], sp=0, zoom=1.15, cy=900, yazi=("HEY! YARDIM EDİN!", "#e8433f")),
    dict(t=43.0, bg="restoran", prop=[("masa", 540, 1150, 1.0)], cast=[(200, 0.8, dict(ANNE, y=860, smile=0.9)), (500, 0.8, dict(BABA, y=860, smile=0.6)), (830, 0.8, dict(KIZ, y=860, smile=1.0))], sp=0,
         balon=("Sessiz, sakin bir çocuk, çok beğendim!", 540, 560, (200, 740))),
    dict(t=62.0, bg="restoran", prop=[("masa", 540, 1150, 1.0)], cast=[(300, 0.85, dict(KIZ, y=860, smile=1.0, kol="isaret")), (760, 0.85, dict(ANNE, y=860, smile=0.9))], sp=0,
         yazi=("\"İKİSİNİ DE AYARLADIM!\"", "#ffd23f")),
    dict(t=68.5, bg="duz_kirmizi", cast=[(540, 1.1, dict(BEN, wide=1.6, kol="yukari"))], sp=0, shake=10, fx="yildiz", fx_xy=(540, 600), yazi=("TAM O AN: YARDIM EDİİİN!", "#ffffff")),
]
run(ep, bolum(ep, V, HOOK, "Sizin ilk tanışma nasıldı?"), sys.argv)
