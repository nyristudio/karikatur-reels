"""112: Kapıda pizzacı — yenge 'Kimsin sen?' diye bağırdı. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday15/7603125187269348626"
ep = Episode(D + "/src.mp4", D + "/tr.json", 37.3, {"istemek": "yemek", "seçenmiş": "sezmemiş", "espri": "espriyi", "başakla": "Başak", "Karşıta": "Karşıda", "pizzaçı.": "pizzacı.",
    "pizzaçı": "pizzacı", "asasörden": "asansörden", "korkutmedi.": "korkuttun.", "Sıkıntı": "Sıkıntı"})
HOOK = ("Kapıyı yenge açtı…", "\"KİMSİN SEN?!\"")
BEN = {"tip": "erkek", "shirt": "#2f3640", "hair": "short", "beard": True}
OKAN = {"tip": "erkek", "shirt": "#5aa05a", "hair": "short"}
YENGE = {"tip": "kadin", "shirt": "#c74b6b", "hair_col": "#3a2419"}
PIZ = {"tip": "erkek", "shirt": "#d62b2b", "cap": True}

def kapi(ctx, t):
    room_bg(ctx, t)
    rrect(ctx, 360, 220, 360, 900, 10); fs(ctx, "#8a5a3c", 8); ell(ctx, 680, 700, 18, 18); fs(ctx, "#e6c25c", 4)
    hatch(ctx, 0, 0, W, H, 0.03)

BG["kapi"] = kapi
V = [
    dict(t=0.0, bg="salon_gun", cast=[(300, 0.9, BEN), (760, 0.9, dict(OKAN, smile=0.8))], sp=0, yazi=("OKAN BİZE GELDİ", "#ffd23f"), yazi_y=600),
    dict(t=2.0, bg="salon_gun", prop=[("pizza", 760, 1060, 0.7)], cast=[(300, 0.9, BEN), (760, 0.9, dict(OKAN, smile=1.0))], sp=0, yazi=("PİZZA SİPARİŞ ETTİK", "#ffffff")),
    dict(t=8.0, bg="sokak", arka=[("otomobil", 640, 1130, 1.1)], cast=[(220, 0.85, dict(BEN, wide=1.2))], sp=0, yazi=("ETİ BAGAJDA UNUTMUŞUZ, İNDİM", "#ffffff")),
    dict(t=12.0, bg="kapi", prop=[("kutu", 840, 1000, 0.8)], cast=[(860, 0.9, dict(PIZ, smile=0.6))], sp=0, yazi=("O SIRADA PİZZACI GELMİŞ", "#ffd23f")),
    dict(t=15.0, bg="salon_gun", cast=[(300, 0.9, dict(OKAN, smile=0.9, kol="isaret")), (760, 0.9, dict(YENGE, look=(-0.8, 0)))], sp=0,
         balon=("Abla, kapıda biri var!", 420, 560, (300, 740))),
    dict(t=18.0, bg="kapi", cast=[(300, 0.95, dict(YENGE, angry=1.0, look=(0.8, 0))), (860, 0.9, dict(PIZ, look=(-0.8, 0), wide=1.5))], sp=0, shake=6,
         fx="ofke", fx_xy=(300, 600), balon=("KİMSİN SEN?!", 420, 560, (300, 740))),
    dict(t=25.0, bg="kapi", prop=[("kutu", 600, 1000, 0.8)], cast=[(300, 0.95, dict(YENGE, smile=-0.4, look=(0.8, 0))), (860, 0.9, dict(PIZ, look=(-0.8, 0), wide=1.4))], sp=0,
         yazi=("KARŞIDA PİZZACI…", "#ffd23f"), yazi2=(2.0, "UTANA UTANA PİZZAYI ALDILAR", "#ffffff")),
    dict(t=30.0, bg="kapi", cast=[(300, 0.9, dict(BEN, look=(0.8, 0))), (780, 0.9, dict(PIZ, look=(-0.8, 0), smile=1.0))], sp=0,
         balon=("Abi, yenge korkuttu vallahi!", 640, 560, (780, 740))),
    dict(t=35.0, bg="kapi", cast=[(300, 0.9, dict(BEN, look=(0.8, 0), smile=0.6)), (780, 0.9, dict(PIZ, look=(-0.8, 0), smile=1.0, kol="yukari"))], sp=0,
         yazi=("SIKINTI YOK KRAL!", "#ffd23f")),
]
run(ep, bolum(ep, V, HOOK, "Kapıyı açan siz olsanız ne derdiniz?"), sys.argv)
