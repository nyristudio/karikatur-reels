"""092: Erzurumlu berbere gitti, 'susuz tıraş' dedi. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7720226765502811400"
ep = Episode(D + "/src.mp4", D + "/tr.json", 50.3, {"popladırmış": "pohpohlarsın", "halından": "halinden", "Dönün": "Dönüp", "ikit,": "yiğit,",
                                                  "şişir": "şişiyor", "trajit.": "tıraş!", "trajit,": "tıraş,", "ötürü": "oturuyor", "sabunir": "sabunlar",
                                                  "yanir": "yanıyor", "denir": "diyor"})
HOOK = ("Erzurumlu: \"Bana susuz tıraş!\"", "YARISINDA PİŞMAN OLDU")
ANL = {"tip": "erkek", "shirt": "#5a4a3a", "hair": "short", "moustache": True}
DADAS = {"tip": "abi", "shirt": "#2b2b33", "pants": "#26262c", "skin": "#d9976b"}
BERBER = {"tip": "erkek", "shirt": "#f2efe6", "hair": "short", "beard": True}


def berber(ctx, t):
    ctx.set_source_rgb(*rgb("#e9dfc7")); ctx.paint()
    rrect(ctx, 220, 200, 640, 520, 30); fs(ctx, "#cfe3ea", 9)
    ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(14); ctx.move_to(300, 300); ctx.line_to(420, 240); ctx.stroke()
    rrect(ctx, 920, 160, 60, 360, 30); fs(ctx, "#ffffff", 6)
    for k in range(5):
        ctx.set_source_rgb(*rgb("#d62b2b")); ctx.set_line_width(14)
        ctx.move_to(920, 200 + k * 70 + (t * 60) % 70); ctx.line_to(980, 170 + k * 70 + (t * 60) % 70); ctx.stroke()
    ctx.rectangle(0, 1180, W, 740); ctx.set_source_rgb(*rgb("#d8d2c0")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.04)


def koltuk(c, x, y, s, t):
    rrect(c, x - 170 * s, y - 40 * s, 340 * s, 80 * s, 20 * s); fs(c, "#8c2f3a", 6)
    rrect(c, x - 30 * s, y + 40 * s, 60 * s, 180 * s, 8 * s); fs(c, "#bdbdbd", 5)


def ustura(c, x, y, s, t):
    c.save(); c.translate(x, y); c.rotate(-0.5 + 0.25 * math.sin(t * 9)); c.scale(s, s)
    rrect(c, -20, -10, 140, 30, 6); fs(c, "#d9dde0", 5); rrect(c, -120, -12, 110, 34, 10); fs(c, "#3a2a20", 5); c.restore()


def tespih(c, x, y, s, t):
    for k in range(9):
        a = k * 0.5 + math.sin(t * 3) * 0.2
        ell(c, x + 40 * s * math.sin(a), y + 60 * s * math.cos(a * 0.6) + k * 6 * s, 12 * s, 12 * s); fs(c, "#8a2a2a", 3)


BG["berber"] = berber; P["koltuk"] = koltuk; P["ustura"] = ustura; P["tespih"] = tespih

V = [
    dict(t=0.0, bg="oda", cast=[(540, 1.05, ANL)], sp=0, yazi=("ERZURUMLULAR ÇABUK GAZA GELİR", "#ffd23f"), yazi_y=600),
    dict(t=5.6, bg="sokak", cast=[(540, 0.95, dict(DADAS, dx_hiz=-40, look=(-1, 0)))], prop=[("tespih", 650, 980, 1.0)], sp=0,
         yazi=("BİRİ İSTANBUL'A GELMİŞ", "#ffffff")),
    dict(t=8.6, bg="berber", arka=[("koltuk", 380, 1080, 1.0)], cast=[(380, 0.9, dict(DADAS, y=780)), (780, 0.95, dict(BERBER, look=(-0.8, 0)))],
         prop=[("tespih", 470, 960, 0.8)], sp=0, yazi=("HALİNDEN BELLİ: ERZURUMLU", "#ffd23f")),
    dict(t=14.7, bg="berber", arka=[("koltuk", 380, 1080, 1.0)], cast=[(380, 0.9, dict(DADAS, y=780, look=(0.8, 0))), (780, 0.95, dict(BERBER, look=(-0.8, 0), smile=0.8, kol="isaret"))],
         sp=0, balon=("Erzurumlular yiğit, aslan adamlar!", 600, 560, (780, 740))),
    dict(t=21.6, bg="berber", arka=[("koltuk", 380, 1080, 1.0)], cast=[(380, 0.95, dict(DADAS, y=780, smile=1.0, kol="yukari")), (780, 0.95, dict(BERBER, look=(-0.8, 0)))],
         sp=0, fx="yildiz", fx_xy=(380, 640), yazi=("BİZİMKİ ŞİŞİYOR!", "#ffffff")),
    dict(t=24.5, bg="berber", arka=[("koltuk", 380, 1080, 1.0)], cast=[(380, 0.9, dict(DADAS, y=780, look=(0.8, 0))), (780, 0.95, dict(BERBER, look=(-0.8, 0), smile=0.6))],
         sp=0, balon=("Bir Erzurumlu \"susuz tıraş\" demişti!", 600, 560, (780, 740))),
    dict(t=30.1, bg="berber", arka=[("koltuk", 380, 1080, 1.0)], cast=[(380, 0.9, dict(DADAS, y=780, look=(0.8, 0))), (780, 0.95, dict(BERBER, look=(-0.8, 0)))],
         sp=0, yazi=("BERBER SABUNA UZANIYOR…", "#ffffff")),
    dict(t=35.2, bg="berber", arka=[("koltuk", 380, 1080, 1.0)], cast=[(380, 0.95, dict(DADAS, y=780, angry=0.4, kol="isaret")), (780, 0.95, dict(BERBER, look=(-0.8, 0), wide=1.3))],
         sp=0, balon=("Bırak! Erzurumluyum, susuz tıraş!", 520, 560, (380, 740))),
    dict(t=40.1, bg="berber", arka=[("koltuk", 380, 1080, 1.0)], cast=[(380, 0.9, dict(DADAS, y=780, closed=True, angry=0.3)), (640, 0.95, dict(BERBER, look=(-0.8, 0)))],
         prop=[("ustura", 470, 760, 1.0)], sp=0, fx="ter", fx_xy=(380, 640), yazi=("SUSUZ… USTURA…", "#e8433f")),
    dict(t=43.3, bg="duz_kirmizi", cast=[(540, 1.1, dict(DADAS, closed=True, wide=1.3))], sp=0, shake=6, zoom=1.15, cy=900, fx="ter", fx_xy=(540, 700),
         yazi=("YANIYOR!!", "#ffffff")),
    dict(t=45.2, bg="berber", arka=[("koltuk", 380, 1080, 1.0)], cast=[(380, 0.9, dict(DADAS, y=780, smile=-0.6, look=(0.8, 0))), (780, 0.95, dict(BERBER, look=(-0.8, 0), wide=1.3))],
         sp=0, balon=("Abi kurban olayım, ben köylerindenim!", 520, 560, (380, 740))),
]
run(ep, bolum(ep, V, HOOK, "Erzurumlular bu hikâyeye ne der?"), sys.argv)
