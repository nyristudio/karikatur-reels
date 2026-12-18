"""093: 'Erkek adamın dostu da borçlu olacak' (erkeklerin hâli). Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7717953939601116434"
ep = Episode(D + "/src.mp4", D + "/tr.json", 46.6, {"buç": "güvercin", "kovacak": "atacak", "gözyaşa": "gözyaşı", "sinsin.": "döksün.",
                                                  "yıkılık": "yıkılıp", "gere": "gidip", "harda": "harlı"})
HOOK = ("Erkek adamın dostu da…", "BORÇLU OLACAK!")
ADAM = {"tip": "abi", "shirt": "#2f3640", "pants": "#26262c"}
YUMUSAK = {"tip": "erkek", "shirt": "#f4a7c4", "hair": "short", "pants": "#f4a7c4"}
ANNE = {"tip": "kadin", "shirt": "#7a4a6a", "hair_col": "#9a9a9a"}


def kart(c, x, y, s, t):
    c.save(); c.translate(x, y); c.rotate(t * 6); c.scale(s, s)
    rrect(c, -90, -56, 180, 112, 14); fs(c, "#3a6bc8", 6); rrect(c, -60, -20, 40, 30, 4); fs(c, "#e6c25c", 3); c.restore()


def banka_say(c, x, y, s, t):
    for k in range(5):
        xx = x - 340 * s + k * 170 * s
        c.move_to(xx - 70 * s, y); c.line_to(xx, y - 60 * s); c.line_to(xx + 70 * s, y); c.close_path(); fs(c, "#c9d6df", 5)
        rrect(c, xx - 60 * s, y, 120 * s, 110 * s, 4); fs(c, "#e8e2d0", 5)
        text(c, "₺", xx, y + 80 * s, 50 * s, "#1f4e8c", None)


P["kart"] = kart; P["banka_say"] = banka_say

V = [
    dict(t=0.0, bg="duz_lacivert", cast=[(540, 1.05, dict(ADAM, angry=0.3, kol="isaret"))], sp=0,
         yazi=("ERKEK ADAMIN DOSTU DA BORÇLUDUR", "#ffd23f"), yazi_y=600),
    dict(t=2.1, bg="sokak", cast=[(540, 0.95, dict(ADAM, smile=0.7))], prop=[("kart", 300, 700, 1.0), ("kart", 780, 650, 0.8)], sp=0,
         yazi=("KART TAKLA ATAR, GÜVERCİN GİBİ", "#ffffff")),
    dict(t=7.6, bg="sokak", cast=[(540, 0.95, dict(ADAM, smile=1.0, kol="yukari"))], sp=0, fx="yildiz", fx_xy=(540, 640),
         yazi=("HEP DÖRT AYAK ÜSTÜNE DÜŞER!", "#ffd23f")),
    dict(t=10.1, bg="oda", cast=[(380, 0.95, dict(YUMUSAK, smile=-0.4, sleepy=0.4)), (760, 0.9, dict(ANNE, look=(-0.8, 0), smile=0.6))], sp=None,
         yazi=("BORÇSUZ ADAM MI?", "#ffffff"), yazi2=(3.4, "PEMBE DON + HELLO KİTTY!", "#e8435f")),
    dict(t=18.2, bg="duz_kirmizi", cast=[(540, 1.05, dict(ADAM, kol="isaret", angry=0.4))], sp=0,
         yazi=("ROMA MIZRAĞI MİSALİ!", "#ffffff")),
    dict(t=21.6, bg="sokak", cast=[(540, 0.95, dict(ADAM, rot=-0.6, wide=1.3))], sp=0, shake=6, fx="yildiz", fx_xy=(540, 760),
         yazi=("UZUN ATLA, KISA VADEDE YIKIL", "#ffd23f")),
    dict(t=26.0, bg="ofis", cast=[(540, 0.95, dict(ADAM, smile=0.5))], prop=[("para", 300, 1060, 0.8), ("kart", 800, 760, 0.8)], sp=0,
         yazi=("KART, KREDİ, AVANS…", "#ffffff")),
    dict(t=28.4, bg="salon", cast=[(540, 0.95, dict(ADAM, sleepy=0.8, smile=0.5))], sp=0, fx="zz", fx_xy=(540, 700),
         yazi=("BORÇSUZ GECE? BOŞ SENEDE İMZA!", "#ffd23f")),
    dict(t=33.3, bg="salon", cast=[(540, 0.95, dict(ADAM, closed=True, smile=0.8))], sp=0, fx="zz", fx_xy=(540, 700),
         yazi=("KAFASI DENİZ, MIŞIL MIŞIL", "#9fd6ff")),
    dict(t=37.7, bg="duz_sari", cast=[(540, 1.0, dict(ADAM, smile=0.6, closed=True))], prop=[("banka_say", 540, 520, 1.0)], sp=0,
         yazi=("KOYUN DEĞİL, BANKA SAY!", "#e8433f"), yazi_y=380),
    dict(t=44.1, bg="duz_lacivert", cast=[(540, 1.05, dict(ADAM, angry=0.5, kol="isaret"))], sp=0,
         yazi=("BANKANIN SEVMEDİĞİNİ ANASI DA SEVMEZ", "#ffd23f")),
]
run(ep, bolum(ep, V, HOOK, "Siz kaç bankaya kadar sayıyorsunuz?"), sys.argv)
