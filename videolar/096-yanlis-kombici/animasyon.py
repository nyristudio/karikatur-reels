"""096: İneğini sattı, kombiciye para verdi; aradığı adam kombici değil. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7717320025744411912"
ep = Episode(D + "/src.mp4", D + "/tr.json", 36.6, {"kulağınla": "kulağımla", "çivileri": "çiviledin", "iniye": "ineği", "kombiç": "kombici",
                                                  "amına": "a**na", "kum": "k*yim", "gitse": "gittin", "ney": "ne", "Genlik": "Gemlik", "genlik?": "Gemlik?",
                                                  "belediyesin": "belediyesindeyim", "murşu": "Muş'u", "pezenek": "Pazarcık", "Ananın": "A*anın"})
HOOK = ("İneği sattı, parayı verdi…", "ADAM KOMBİCİ DEĞİL!")
MUS = {"tip": "yasli", "shirt": "#6b5a4a", "kol": "telefon"}
YAB = {"tip": "abi", "shirt": "#33415c", "kol": "telefon"}


def ev_kis(ctx, t):
    bg_kisla(ctx, t, 0.0) if False else None
    ctx.set_source_rgb(*rgb("#cfd8dc")); ctx.paint()
    for k in range(40):
        x = (k * 97 + t * 40) % W; y = (k * 211 + t * 120) % 1200
        ell(ctx, x, y, 6, 6); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    rrect(ctx, 620, 380, 300, 420, 14); fs(ctx, "#f2efe6", 7); rrect(ctx, 680, 700, 180, 40, 6); fs(ctx, "#4b7fc7", 4)
    text(ctx, "KOMBİ", 770, 560, 54, "#2f3640", None)
    ctx.rectangle(0, 1180, W, 740); ctx.set_source_rgb(*rgb("#8e7f66")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.04)


def inek(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -150, -90, 300, 170, 60); fs(c, "#f2efe6", 6)
    for (a, b) in ((-80, -40), (40, 10), (-10, 40)):
        ell(c, a, b, 36, 26); c.set_source_rgb(*rgb(INK)); c.fill()
    ell(c, 170, -60, 60, 50); fs(c, "#f2efe6", 6); ell(c, 200, -40, 30, 20); fs(c, "#f4a7c4", 4)
    for lx in (-110, -60, 60, 110):
        c.set_source_rgb(*rgb(INK)); c.rectangle(lx - 10, 70, 20, 90); c.fill()
    c.restore()


BG["ev_kis"] = ev_kis; P["inek"] = inek
A = (300, 1.0); B = (780, 1.0)


def cift(sp, **kw):
    return dict(bg="duz_lacivert", cast=[(A[0], A[1], dict(MUS, look=(0.8, 0), angry=kw.get("a_angry", 0.8))),
                                          (B[0], B[1], dict(YAB, look=(-0.8, 0), angry=kw.get("b_angry", 0.6), wide=kw.get("b_wide", 1.0)))], sp=sp)


V = [
    dict(t=0.0, bg="ev_kis", cast=[(330, 1.0, dict(MUS, angry=0.9))], sp=0, fx="ofke", fx_xy=(330, 640),
         yazi=("KOMBİ HÂLÂ BUZ GİBİ!", "#9fd6ff"), yazi_y=900),
    dict(cift(1, b_wide=1.3), t=3.4, balon=("Sen kimi çiviliyorsun?!", 780, 560, (780, 740))),
    dict(t=5.4, bg="sokak", prop=[("inek", 700, 1000, 0.9), ("para", 300, 1060, 0.8)], cast=[(180, 0.85, dict(MUS, kol=None, smile=-0.3))], sp=0,
         yazi=("İNEĞİ SATIP 2500 VERDİM!", "#ffd23f")),
    dict(cift(0), t=8.2, balon=("Kim yapacak bu kombiyi?!", 300, 560, (300, 740))),
    dict(cift(1, b_wide=1.4), t=10.4, balon=("Ben kombici miyim, manyak herif?!", 640, 560, (780, 740))),
    dict(cift(0), t=14.0, yazi=("PARAYI ALIP YEMEĞE GİTTİN!", "#e8433f")),
    dict(cift(0, b_angry=0.2), t=17.7, balon=("Mustafa değil mi senin adın?", 380, 560, (300, 740))),
    dict(cift(1, b_angry=1.0), t=21.1, fx="ofke", fx_xy=(780, 620), balon=("Ne Mustafa'sı?!", 780, 560, (780, 740))),
    dict(cift(0), t=22.3, yazi=("ADINI DA DEĞİŞTİRDİN!", "#ffd23f")),
    dict(cift(0), t=26.2, balon=("Neredesin lan sen?", 320, 560, (300, 740))),
    dict(t=26.8, bg="harita", cast=[(780, 0.9, dict(YAB, look=(-0.8, 0)))], sp=1, yazi=("GEMLİK BELEDİYESİ…", "#ffffff")),
    dict(t=28.1, bg="duz_kirmizi", cast=[(540, 1.1, dict(MUS, wide=1.5))], sp=0, zoom=1.1, cy=900, fx="unlem", fx_xy=(560, 620),
         yazi=("GEMLİK NERESİ?! MUŞ'TA MI?", "#ffffff")),
    dict(cift(0, a_angry=0.4, b_angry=0.9), t=32.5, yazi=("BURASI PAZARCIK!", "#ffd23f")),
    dict(t=34.6, bg="duz_sari", cast=[(540, 1.1, dict(MUS, angry=1.0))], prop=[("inek", 820, 1050, 0.6)], sp=0, shake=6, fx="ofke", fx_xy=(540, 640),
         yazi=("PARAYI KİME VERDİK?!", "#e8433f")),
]
run(ep, bolum(ep, V, HOOK, "Sizin de yanlış numaranız oldu mu?"), sys.argv)
