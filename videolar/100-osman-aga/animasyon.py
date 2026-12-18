"""100: Düğünde 'Osman Ağa'yı çal' — damadın babası Osman, gelinin annesi Safiye. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7720593213236464904"
ep = Episode(D + "/src.mp4", D + "/tr.json", 87.2, {"Aga": "Ağa", "Aga'yı": "Ağa'yı", "amda": "anladın", "rağda": "sağda", "Ar": "Ah", "çığım": "çalıyorum",
                                                  "ortalıklı": "ortalıkta", "sütüm": "türkü", "encik": "ne bilelim", "Asretin": "Hasılı"})
HOOK = ("\"Osman Ağa\"yı çaldık…", "DAMADIN BABASI OSMAN!")
ANL = {"tip": "erkek", "shirt": "#2b2b33", "hair": "short", "moustache": True}
AMCA = {"tip": "yasli", "shirt": "#6b5a4a"}
OSMAN = {"tip": "abi", "shirt": "#33415c", "pants": "#26304a"}
SAFIYE = {"tip": "kadin", "shirt": "#7a4a6a", "hair_col": "#9a9a9a"}

V = [
    dict(t=0.0, bg="dugun", prop=[("davul", 860, 1000, 0.8)], cast=[(300, 0.9, dict(ANL, smile=0.7, kol="telefon"))], sp=0,
         yazi=("DÜĞÜNDE ÇALIYORUZ", "#ffd23f"), yazi_y=600, fx="notalar", fx_xy=(540, 700)),
    dict(t=2.2, bg="dugun", cast=[(300, 0.9, dict(ANL, look=(0.8, 0), kol="telefon")), (760, 0.9, dict(AMCA, look=(-0.8, 0), smile=0.8, kol="isaret"))], sp=1,
         balon=("Osman Ağa'yı çalar mısın?", 640, 560, (760, 740))),
    dict(t=9.2, bg="dugun", cast=[(300, 0.9, dict(ANL, look=(0.8, 0), smile=0.8, kol="telefon")), (760, 0.9, dict(AMCA, look=(-0.8, 0)))], sp=0,
         balon=("Tamam abi, çalarız!", 400, 560, (300, 740))),
    dict(t=15.9, bg="dugun", cast=[(300, 0.9, dict(ANL, look=(0.8, 0), kol="telefon")), (760, 0.9, dict(AMCA, look=(-0.8, 0), smile=1.0))], sp=0,
         yazi=("HANİ ŞU SAFİYE'Lİ OSMAN AĞA", "#ffffff")),
    dict(t=26.8, bg="dugun", prop=[("davul", 860, 1000, 0.8)], cast=[(300, 0.95, dict(ANL, smile=1.0, kol="telefon"))], sp=0, fx="notalar", fx_xy=(540, 700),
         yazi=("♪ AH GELİR OSMAN AĞA ♪", "#ffd23f")),
    dict(t=32.1, bg="dugun", cast=[(540, 0.95, dict(ANL, smile=0.9, kol="telefon"))], sp=0,
         yazi=("\"DAMADIN BABASINDAN BİR İSTEK!\"", "#ffffff")),
    dict(t=39.3, bg="dugun", prop=[("davul", 860, 1000, 0.8)], cast=[(300, 0.95, dict(ANL, smile=1.0, kol="telefon"))], sp=0, fx="notalar", fx_xy=(540, 700),
         yazi=("♪ SAFİYE'YE KARŞI YOL DAR GELİR ♪", "#ffd23f")),
    dict(t=42.1, bg="dugun", cast=[(300, 0.95, dict(ANL, wide=1.5, kol="telefon"))], sp=0, shake=8, fx="unlem", fx_xy=(320, 640),
         yazi=("BİR GÜRÜLTÜ, TOZ DUMAN!", "#e8433f")),
    dict(t=52.3, bg="dugun", cast=[(260, 0.9, dict(ANL, wide=1.4, kol="telefon", look=(0.8, 0))), (820, 0.95, dict(OSMAN, angry=1.0, look=(-1, 0), dx_hiz=-150))],
         sp=0, fx="ofke", fx_xy=(820, 620), yazi=("DAMADIN BABASI KOŞARAK GELİYOR!", "#ffffff")),
    dict(t=65.6, bg="duz_kirmizi", cast=[(540, 1.05, dict(ANL, closed=True, rot=-0.3))], sp=0, shake=12, fx="yildiz", fx_xy=(540, 620),
         yazi=("KAFAYA BİR TANE!", "#ffffff")),
    dict(t=70.2, bg="dugun", cast=[(300, 0.95, dict(SAFIYE, look=(0.8, 0), angry=0.6)), (760, 0.95, dict(OSMAN, look=(-0.8, 0), angry=0.8))], sp=0,
         yazi=("GELİNİN ANNESİ: SAFİYE", "#ffd23f"), yazi2=(2.5, "DAMADIN BABASI: OSMAN!", "#e8433f")),
    dict(t=77.7, bg="dugun", cast=[(300, 0.9, dict(ANL, angry=0.6, kol="yukari")), (760, 0.9, dict(OSMAN, angry=1.0, kol="yukari"))], sp=0, shake=8,
         fx="yildiz", fx_xy=(540, 620), yazi=("MİKROFON AYAĞIYLA KAVGA!", "#ffffff")),
    dict(t=83.5, bg="dugun", cast=[(540, 0.95, dict(ANL, closed=True, rot=-1.4, y=1000))], sp=0, fx="yildiz", fx_xy=(540, 880),
         yazi=("BÜTÜN KÖY ÜSTÜMÜZDEN GEÇTİ", "#e8433f")),
]
for v in V:
    v.setdefault("yazi_y", 500)
run(ep, bolum(ep, V, HOOK, "Düğünde hangi şarkıyı çalmasınlar?"), sys.argv)
