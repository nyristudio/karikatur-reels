"""108: Belediyeyi arayıp cami önündeki köpekleri şikâyet eden amca. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7714026711142223112"
ep = Episode(D + "/src.mp4", D + "/tr.json", 74.5, {"davukatı": "Davutpaşa", "belediyesime.": "belediyesi mi?", "eğit": "gidiyoruz", "vaya.": "var.",
    "havlu": "havluyor", "Diniyorum.": "Dinliyorum.", "Değirileceğiniz": "Kısırlaştıracak", "yakını": "yakalayıp", "çikayeler": "şikâyet", "gelipten": "gelip"})
HOOK = ("Amca köpekleri şikâyet etti…", "DERDİ BAŞKAYMIŞ!")
AMCA = {"tip": "yasli", "shirt": "#6b5a4a", "cap": True, "kol": "telefon"}
MEM = {"tip": "erkek", "shirt": "#4b7fc7", "hair": "short", "kol": "telefon"}

def kopekler(c, x, y, s, t):
    for k in range(3):
        xx = x - 200 * s + k * 200 * s; yy = y + 6 * math.sin(t * 6 + k)
        ell(c, xx, yy, 70 * s, 40 * s); fs(c, ("#c9a26a", "#8a6a4a", "#e8d4a8")[k], 5)
        ell(c, xx + 60 * s, yy - 40 * s, 34 * s, 30 * s); fs(c, ("#c9a26a", "#8a6a4a", "#e8d4a8")[k], 5)
        for lx in (-40, 40): c.set_source_rgb(*rgb(INK)); c.rectangle(xx + lx * s - 5, yy + 30 * s, 10, 34 * s); c.fill()

def cami(ctx, t):
    sky_bg(ctx, 0.6)
    ctx.move_to(340, 700); ctx.curve_to(340, 420, 740, 420, 740, 700); ctx.close_path(); fs(ctx, "#c9ccd1", 7)
    rrect(ctx, 280, 700, 520, 400, 6); fs(ctx, "#e8e2d0", 7)
    for x in (180, 900):
        ctx.set_source_rgb(*rgb("#e8e2d0")); ctx.rectangle(x - 22, 260, 44, 840); ctx.fill()
        ctx.move_to(x - 30, 260); ctx.line_to(x, 170); ctx.line_to(x + 30, 260); ctx.close_path(); fs(ctx, "#5a6066", 5)
    ctx.rectangle(0, 1100, W, 820); ctx.set_source_rgb(*rgb("#9a9a8a")); ctx.fill(); hatch(ctx, 0, 0, W, H, 0.05)

P["kopekler"] = kopekler; BG["cami"] = cami
A = (300, 1.0); B = (780, 1.0)
def tel(sp, **k):
    return dict(bg="duz_lacivert", cast=[(A[0], A[1], dict(AMCA, look=(0.8, 0), **k.get("a", {}))), (B[0], B[1], dict(MEM, look=(-0.8, 0), **k.get("b", {})))], sp=sp)
V = [
    dict(tel(1), t=0.0, yazi=("BELEDİYE HATTI", "#ffd23f"), yazi_y=600),
    dict(tel(0, a=dict(smile=0.4)), t=8.0, balon=("Kusura bakmayın rahatsız ediyorum…", 420, 560, (300, 740))),
    dict(t=12.0, bg="cami", prop=[("kopekler", 540, 1200, 0.9)], sp=0, yazi=("SABAH NAMAZINA GİDERKEN…", "#ffffff")),
    dict(t=19.0, bg="cami", prop=[("kopekler", 540, 1200, 0.9)], cast=[(220, 0.8, dict(AMCA, kol=None, wide=1.4))], sp=0, fx="unlem", fx_xy=(240, 640),
         yazi=("BİR HAVLIYORLAR, KORKUYORUZ!", "#e8433f")),
    dict(tel(0, a=dict(angry=0.5)), t=34.0, balon=("Kısırlaştıracak mısınız, öldürecek misiniz?", 540, 560, (300, 740))),
    dict(tel(1, b=dict(smile=0.7)), t=42.0, yazi=("HEPSİ KISIRLAŞTIRILDI!", "#ffd23f")),
    dict(tel(1, b=dict(smile=0.8)), t=51.0, balon=("Korkulacak bir şey yok amcacığım.", 640, 560, (780, 740))),
    dict(tel(0, a=dict(angry=0.8, kol="telefon")), t=54.0, yazi=("SEN BENİ ANLAMIYORSUN!", "#e8433f")),
    dict(tel(0, a=dict(sleepy=0.5)), t=57.0, balon=("Namaza girerken korkuyoruz diyorum!", 540, 560, (300, 740))),
    dict(tel(1, b=dict(wide=1.3)), t=62.0, balon=("Belediyeye gelebilir misiniz?", 640, 560, (780, 740))),
    dict(t=70.0, bg="duz_sari", cast=[(540, 1.1, dict(AMCA, sleepy=0.6, smile=-0.3))], sp=0, yazi=("ANLATAMAYACAĞIM BEN DERDİMİ…", "#ffffff")),
]
run(ep, bolum(ep, V, HOOK, "Amcanın derdini siz anladınız mı?"), sys.argv)
