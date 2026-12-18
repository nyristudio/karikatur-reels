"""103: Covid'de kırmızı ışıkta gözünü açınca öldüm sandı. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7717356732980268296"
ep = Episode(D + "/src.mp4", D + "/tr.json", 61.5, {"diyen": "diye", "şereflerine.": "şereflerine,", "indirdi": "indirmiş", "yahsin.": "yasin.", "haklı": "hakikaten",
    "aştığım": "açtım", "eldum": "öldüm", "eldum.": "öldüm.", "cennettin,": "cennette", "in": "mi", "cennemdey.": "cehennemde mi?", "hayla": "La ilahe",
    "haylillah": "illallah", "durduyla": "durdurdular", "Ana": "Azrail", "amelek": "melek", "elini": "beni", "götürmeye": "götürmesin"})
HOOK = ("Yoğun bakımda uyandım…", "ÖLDÜM SANDIM!")
BEN = {"tip": "abi", "shirt": "#9fd3ec", "pants": "#9fd3ec"}
DOK = {"tip": "erkek", "shirt": "#f2efe6", "pants": "#f2efe6", "hair": "bald"}

def kirmizi(ctx, t):
    ctx.set_source_rgb(0.55, 0.05, 0.08); ctx.paint()
    g = cairo.RadialGradient(540, 600, 50, 540, 600, 900); g.add_color_stop_rgba(0, 1, 0.3, 0.3, 0.5); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(g); ctx.paint(); hatch(ctx, 0, 0, W, H, 0.05)

def hastane(ctx, t):
    ctx.set_source_rgb(*rgb("#dfe9ee")); ctx.paint()
    rrect(ctx, 60, 1000, 600, 120, 20); fs(ctx, "#f2efe6", 6); rrect(ctx, 60, 950, 140, 60, 20); fs(ctx, "#ffffff", 5)
    rrect(ctx, 780, 300, 200, 160, 12); fs(ctx, "#1d1d22", 6)
    ctx.set_source_rgb(0.2, 1, 0.4); ctx.set_line_width(5); ctx.move_to(800, 380)
    for k in range(9): ctx.line_to(800 + k * 20, 380 - (40 if k % 4 == 2 else 0))
    ctx.stroke(); ctx.rectangle(0, 1180, W, 740); ctx.set_source_rgb(*rgb("#b8c4c9")); ctx.fill(); hatch(ctx, 0, 0, W, H, 0.04)

BG["kirmizi"] = kirmizi; BG["hastane"] = hastane
V = [
    dict(t=0.0, bg="hastane", cast=[(360, 0.95, dict(BEN, rot=-1.45, y=820, closed=True))], sp=0, yazi=("COVID, YOĞUN BAKIM", "#ffd23f"), yazi_y=600),
    dict(t=8.0, bg="hastane", cast=[(300, 0.9, dict(BEN, sleepy=0.6)), (780, 0.9, dict(DOK, look=(-0.8, 0)))], sp=0, yazi=("HERKES BEYAZ ÖNLÜK, MASKE", "#ffffff")),
    dict(t=16.0, bg="hastane", prop=[("telefon", 700, 1000, 0.7)], cast=[(360, 0.95, dict(BEN, rot=-1.45, y=820, closed=True))], sp=0, fx="notalar", fx_xy=(700, 800),
         yazi=("YENGENİZ YASİN İNDİRMİŞ…", "#ffd23f")),
    dict(t=24.0, bg="kirmizi", cast=[(540, 1.05, dict(BEN, wide=1.6))], sp=0, shake=6, fx="unlem", fx_xy=(560, 620), yazi=("HER YER KIRMIZI!", "#ffffff")),
    dict(t=28.0, bg="kirmizi", cast=[(540, 1.05, dict(BEN, wide=1.6, kol="yukari"))], sp=0, yazi=("ÖLDÜM! CEHENNEMDE MİYİM?!", "#ffd23f")),
    dict(t=41.0, bg="kirmizi", cast=[(540, 1.0, dict(BEN, closed=True, smile=-0.4))], sp=0, fx="ter", fx_xy=(560, 640), yazi=("KABRE KADAR HER ŞEYİ GÖRÜRMÜŞSÜN…", "#ffffff")),
    dict(t=45.0, bg="hastane", cast=[(300, 0.95, dict(BEN, wide=1.4)), (780, 0.95, dict(DOK, look=(-0.8, 0), dx_hiz=-40))], sp=0, yazi=("KAPI AÇILDI: BEYAZLI BİRİ!", "#ffd23f")),
    dict(t=52.0, bg="duz_sari", cast=[(540, 1.1, dict(BEN, wide=1.6, kol="yukari"))], sp=0, shake=8, fx="yildiz", fx_xy=(540, 600), yazi=("MELEK GELDİ, GÖTÜRÜYOR!", "#e8433f")),
]
run(ep, bolum(ep, V, HOOK, "Siz olsanız ne düşünürdünüz?"), sys.argv)
