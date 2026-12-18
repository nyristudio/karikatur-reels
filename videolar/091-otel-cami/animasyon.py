"""091: Otel odasının camı (Trabzon turnesi). Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7719825125079600402"
ep = Episode(D + "/src.mp4", D + "/tr.json", 46.6, {"Recepciyondaki": "Resepsiyondaki", "zamiye": "camı", "Zamiye": "Camı", "pervas": "pervaz", "Plom,": "Plop,"})
HOOK = ("Resepsiyon: \"Camı açma!\"", "TABİİ Kİ AÇTIM…")
BEN = {"tip": "erkek", "shirt": "#4f8a8b", "hair": "short", "beard": True}
ES = {"tip": "kadin", "shirt": "#c74b6b", "hair_col": "#3a2419"}
RES = {"tip": "abi", "shirt": "#2f3640"}


def otel(ctx, t):
    ctx.set_source_rgb(*rgb("#e8dcc4")); ctx.paint()
    sky = cairo.LinearGradient(0, 200, 0, 900); sky.add_color_stop_rgb(0, .55, .78, .95); sky.add_color_stop_rgb(1, .85, .93, 1)
    ctx.rectangle(560, 200, 420, 700); ctx.set_source(sky); ctx.fill()
    ctx.set_source_rgb(*rgb("#2f5a8a")); ctx.rectangle(560, 760, 420, 140); ctx.fill()
    rrect(ctx, 550, 190, 440, 720, 6); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(14); ctx.stroke()
    rrect(ctx, 60, 1000, 440, 140, 30); fs(ctx, "#f2efe6", 6); rrect(ctx, 60, 960, 120, 60, 20); fs(ctx, "#ffffff", 5)
    ctx.rectangle(0, 1180, W, 740); ctx.set_source_rgb(*rgb("#9a7a56")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.04)


def acik_cam(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 0); c.line_to(380, -120); c.line_to(380, 520); c.line_to(0, 700); c.close_path()
    c.set_source_rgba(0.75, 0.9, 1, 0.55); c.fill_preserve(); c.set_source_rgb(*rgb("#c9ccd1")); c.set_line_width(22); c.stroke()
    c.restore()


def sopa(c, x, y, s, t):
    c.save(); c.translate(x, y); c.rotate(-0.9); c.scale(s, s)
    rrect(c, -10, -260, 20, 520, 8); fs(c, "#a0642c", 5); c.restore()


BG["otel"] = otel; P["acik_cam"] = acik_cam; P["sopa"] = sopa

V = [
    dict(t=0.0, bg="sokak", cast=[(330, 0.9, dict(BEN, smile=0.7)), (720, 0.9, dict(ES, smile=0.8))], prop=[("bavul", 920, 1110, 0.8)], sp=0,
         yazi=("TRABZON TURNESİ", "#ffd23f"), yazi_y=600),
    dict(t=3.3, bg="otel", cast=[(330, 0.9, dict(BEN, smile=0.9, kol="yukari")), (760, 0.85, dict(ES, smile=0.9))], sp=0,
         yazi=("KOCA ODA, KIYAK!", "#ffffff")),
    dict(t=6.9, bg="ofis", cast=[(330, 0.9, dict(BEN, look=(0.8, 0))), (760, 0.9, dict(RES, look=(-0.8, 0), kol="isaret"))], sp=1,
         balon=("Camı açma!", 700, 560, (760, 740))),
    dict(t=12.0, bg="otel", cast=[(330, 0.95, dict(BEN, look=(0.8, -0.2), smile=0.6))], sp=0, fx="ter", fx_xy=(330, 700),
         yazi=("HAVA SICAK… AÇTIM", "#ffd23f")),
    dict(t=13.7, bg="otel", arka=[("acik_cam", 560, 200, 1.2)], cast=[(330, 0.95, dict(BEN, look=(0.8, -0.2), wide=1.5))], sp=0, shake=8,
         fx="unlem", fx_xy=(400, 700), yazi=("CAM DIŞARI GİTTİ!", "#e8433f")),
    dict(t=22.6, bg="otel", arka=[("acik_cam", 560, 200, 1.2)], cast=[(560, 0.95, dict(BEN, look=(0.8, -0.4), kol="yukari"))], sp=0,
         yazi=("ELİM YETİŞMİYOR!", "#ffffff")),
    dict(t=25.3, bg="otel", arka=[("acik_cam", 560, 200, 1.2)], cast=[(330, 0.95, dict(BEN, smile=-0.4, sleepy=0.5))], sp=0,
         fx="zz", fx_xy=(330, 700), yazi=("DÖNÜNCE ODA BUZ OLACAK", "#9fd6ff")),
    dict(t=28.9, bg="otel", arka=[("acik_cam", 560, 200, 1.2)], cast=[(330, 0.95, dict(BEN, kol="telefon", closed=True))], sp=0,
         yazi=("YÜZÜMÜ KARARTTIM, ARADIM", "#ffffff")),
    dict(t=31.1, bg="duz_lacivert", cast=[(540, 1.05, dict(RES, kol="telefon", angry=0.6))], sp=0, zoom=1.15, cy=900,
         balon=("Camı açtın, değil mi?", 540, 520, (560, 700))),
    dict(t=34.3, bg="otel", arka=[("acik_cam", 560, 200, 1.2)], cast=[(260, 0.9, dict(BEN, look=(0.8, 0))), (700, 0.95, dict(RES, look=(0.8, -0.4)))],
         prop=[("sopa", 860, 640, 1.0)], sp=0, yazi=("SOPAYLA KAPATTI", "#ffd23f")),
    dict(t=38.0, bg="otel", cast=[(330, 0.9, dict(BEN, look=(0.8, 0), sleepy=0.4)), (760, 0.95, dict(RES, look=(-0.8, 0), angry=0.5))],
         prop=[("sopa", 860, 760, 0.8)], sp=0, balon=("Camı açma!", 700, 560, (760, 740))),
    dict(t=43.2, bg="otel", cast=[(330, 0.95, dict(BEN, look=(0.8, 0), kol="isaret", smile=0.6)), (760, 0.95, dict(RES, look=(-0.8, 0)))], sp=0,
         balon=("Babacım, oraya bir tel koysana!", 480, 560, (330, 740))),
]
run(ep, bolum(ep, V, HOOK, "Sizin de otelde başınıza geldi mi?"), sys.argv)
