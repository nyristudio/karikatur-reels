"""084: Çağla Alkan — babamı eczaneye tampon almaya gönderdik. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday12/6982507521860766978"
ep = Episode(D + "/src.mp4", D + "/tr.json", 59.0, {"Hala": "Alo", "Eczancı": "Eczacı", "Kalk": "Kendisine", "desene": "",
                                                    "Kona": "Bana", "Bir": "Gel", "daha": "gör", "gördüm": ""})
HOOK = ("Babamı eczaneye gönderdik…", "5 DAKİKA SONRA TELEFON!")
CAGLA = {"tip": "kadin", "shirt": "#4b7fc7", "hair_col": "#2a1d17"}
BABA = {"tip": "yasli", "shirt": "#8c5a3a", "pants": "#3c3a3f"}
ECZ = {"tip": "kadin", "shirt": "#f2efe6", "hair_col": "#6b4a2a"}


def eczane(ctx, t):
    ctx.set_source_rgb(*rgb("#e6efe9")); ctx.paint()
    rrect(ctx, 120, 160, 840, 150, 16); fs(ctx, "#2f8a5a", 7); text(ctx, "ECZANE", 540, 270, 96, "#ffffff", INK, 8)
    for r in range(3):
        rrect(ctx, 80, 420 + r * 170, 920, 20, 4); fs(ctx, "#b9875a", 4)
        for k in range(8):
            rrect(ctx, 110 + k * 112, 340 + r * 170, 80, 80, 8); fs(ctx, ("#e8435f", "#4b7fc7", "#f2c94c", "#5aa05a")[(k + r) % 4], 4)
    rrect(ctx, 0, 1060, W, 140, 0); fs(ctx, "#b9875a", 7)
    ctx.rectangle(0, 1200, W, 720); ctx.set_source_rgb(*rgb("#c4cfc8")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.04)


BG["eczane"] = eczane

V = [
    dict(t=0.0, bg="sahne", cast=[(540, 1.05, CAGLA)], prop=[("mikrofon", 720, 800, 1.0)], sp=0,
         yazi=("BABAMI ECZANEYE YOLLADIK", "#ffd23f"), yazi_y=560),
    dict(t=4.5, bg="duz_kirmizi", cast=[(540, 1.1, dict(BABA, smile=0.8, kol="yukari"))], sp=None, fx="yildiz", fx_xy=(540, 560),
         yazi=("68 KUŞAĞI, CESUR, GÖZÜ PEK!", "#ffffff")),
    dict(t=11.3, bg="oda", cast=[(330, 0.95, dict(CAGLA, smile=0.8, look=(0.8, 0))), (760, 0.95, dict(BABA, smile=0.8, look=(-0.8, 0)))],
         sp=0, yazi=("TAMPONU O ALIR, DEDİK", "#ffd23f")),
    dict(t=16.8, bg="oda", cast=[(540, 1.0, dict(CAGLA, look=(0.4, 0)))], prop=[("saat", 860, 400, 1.0)], sp=None,
         yazi=("5 DAKİKA SONRA…", "#9fd6ff")),
    dict(t=20.6, bg="oda", cast=[(540, 1.0, dict(CAGLA, kol="telefon", wide=1.3))], sp=None, shake=5, fx="unlem", fx_xy=(540, 760),
         yazi=("TELEFON ÇALDI!", "#e8433f")),
    dict(t=22.0, bg="eczane", cast=[(380, 1.0, dict(BABA, kol="telefon", look=(0.6, 0), wide=1.3)), (820, 0.9, dict(ECZ, look=(-0.8, 0)))],
         sp=0, balon=("Alo Çağla, ben babam.", 420, 560, (380, 740))),
    dict(t=25.1, bg="eczane", cast=[(380, 1.0, dict(BABA, kol="telefon", look=(0.6, 0), wide=1.3)), (820, 0.9, dict(ECZ, look=(-0.8, 0)))],
         sp=0, fx="ter", fx_xy=(380, 760), yazi=("BURADA BİR DURUM VAR!", "#ffd23f")),
    dict(t=31.4, bg="eczane", cast=[(380, 1.0, dict(BABA, kol="telefon", look=(0.6, 0), sleepy=0.3)), (820, 0.9, dict(ECZ, smile=0.6, look=(-0.8, 0)))],
         sp=0, balon=("Bana tampon boyunu sordu!", 540, 560, (380, 740))),
    dict(t=36.7, bg="duz_lacivert", cast=[(540, 1.1, dict(BABA, kol="telefon", angry=0.7, closed=True))], sp=0, zoom=1.15, cy=900,
         yazi=("SAKIN BANA SÖYLEME!", "#e8433f")),
    dict(t=42.6, bg="eczane", cast=[(380, 1.0, dict(BABA, kol="isaret", look=(0.8, 0))), (820, 0.9, dict(ECZ, look=(-0.8, 0), kol="telefon"))],
         sp=0, yazi=("TELEFONU ECZACIYA VERİYOR", "#ffffff")),
    dict(t=44.7, bg="eczane", cast=[(380, 1.0, dict(BABA, closed=True, look=(-0.8, 0))), (820, 0.9, dict(ECZ, look=(-0.8, 0), kol="telefon"))],
         sp=0, balon=("Kısık sesle! Bana duyurmadan!", 520, 560, (380, 740))),
    dict(t=51.6, bg="eczane", cast=[(380, 1.0, dict(BABA, closed=True, look=(-0.8, 0)))], sp=0,
         balon=("Sonra gel beni buradan al.", 440, 560, (380, 740))),
    dict(t=57.1, bg="duz_sari", cast=[(540, 1.1, dict(BABA, closed=True, smile=-0.3))], sp=0, zoom=1.2, cy=900,
         fx="ter", fx_xy=(540, 760), yazi=("GÖZLERİM BAĞLI ŞU AN!", "#e8433f")),
]
run(ep, bolum(ep, V, HOOK, "Sizin babanız ne yapardı?"), sys.argv)
