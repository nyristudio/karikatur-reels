"""089: Erzurum Airlines — bankada 'İşCep kullanıyor musun?' (kullanıcının gönderdiği link). Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/link1L"
ep = Episode(D + "/src.mp4", D + "/tr.json", 57.1, {"şüphesine": "şubesine", "Mayış": "Maaş", "Ondan": "Onunla", "İmzamı": "İmzaları",
                                                   "yaşayabiliyor": "yaşanmış", "gibi": "dedi"})
HOOK = ("\"İşCep kullanıyor musun?\"", "ANLADIĞI ŞEY EFSANE!")
NUR = {"tip": "abi", "shirt": "#8c2f3a", "pants": "#26262c", "skin": "#d9976b"}
ABLA = {"tip": "kadin", "shirt": "#33415c", "hair_col": "#6b3a2a"}


def banka(ctx, t):
    ctx.set_source_rgb(*rgb("#dfe6e9")); ctx.paint()
    rrect(ctx, 140, 150, 800, 140, 16); fs(ctx, "#1f4e8c", 7); text(ctx, "BANKA", 540, 250, 92, "#ffffff", INK, 8)
    for k in range(3):
        rrect(ctx, 100 + k * 300, 380, 240, 300, 10); fs(ctx, "#c9d6df", 5)
        text(ctx, str(k + 1), 220 + k * 300, 560, 120, "#1f4e8c", None)
    rrect(ctx, 40, 1000, 1000, 160, 10); fs(ctx, "#b9875a", 7)
    ctx.rectangle(0, 1160, W, 760); ctx.set_source_rgb(*rgb("#9aa5ab")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.04)


def evrak(c, x, y, s, t):
    rrect(c, x - 70 * s, y - 95 * s, 140 * s, 190 * s, 6 * s); fs(c, "#fffbe6", 5)
    for k in range(5):
        c.set_source_rgba(0, 0, 0, 0.4); c.set_line_width(5); c.move_to(x - 45 * s, y - 60 * s + k * 28 * s); c.line_to(x + 45 * s, y - 60 * s + k * 28 * s); c.stroke()


def yirtik_cep(c, x, y, s, t):
    rrect(c, x - 110 * s, y - 80 * s, 220 * s, 170 * s, 20 * s); fs(c, "#5a1f28", 7)
    c.set_source_rgb(*rgb("#f6ecd6")); c.move_to(x - 40 * s, y + 90 * s); c.line_to(x - 10 * s, y + 40 * s); c.line_to(x + 20 * s, y + 80 * s)
    c.line_to(x + 50 * s, y + 30 * s); c.line_to(x + 70 * s, y + 90 * s); c.close_path(); c.fill()


BG["banka"] = banka; P["evrak"] = evrak; P["yirtik_cep"] = yirtik_cep
L = (330, 0.95); R = (760, 0.95)

V = [
    dict(t=0.0, bg="oda", cast=[(540, 1.05, NUR)], sp=0, yazi=("BİR GÜN BANKAYA GİTTİM…", "#ffd23f"), yazi_y=560),
    dict(t=4.5, bg="banka", cast=[(L[0], L[1], dict(NUR, look=(0.8, 0))), (R[0], R[1], dict(ABLA, look=(-0.8, 0), smile=0.7))], sp=0,
         yazi=("SERPİL Mİ, SEVDA MI BİR ABLA", "#ffffff")),
    dict(t=7.4, bg="banka", cast=[(L[0], L[1], dict(NUR, look=(0.8, 0))), (R[0], R[1], dict(ABLA, look=(-0.8, 0), smile=0.7))], sp=0,
         balon=("Abla, bir hesap açar mısın?", 420, 560, (330, 740))),
    dict(t=10.5, bg="sokak", prop=[("kamyon", 540, 1150, 1.1)], cast=[(880, 0.8, dict(NUR, look=(-0.8, 0), smile=0.6))], sp=0,
         yazi=("ERDAL ABİ'YLE ŞOFÖRLÜĞE!", "#ffd23f")),
    dict(t=14.3, bg="banka", cast=[(L[0], L[1], dict(NUR, look=(0.8, 0))), (R[0], R[1], dict(ABLA, look=(-0.8, 0), smile=0.8))], sp=1,
         prop=[("evrak", 560, 1010, 0.7)], yazi=("MAAŞ HESABI AÇILIYOR", "#ffffff")),
    dict(t=21.7, bg="banka", cast=[(L[0], L[1], dict(NUR, look=(0.8, 0.2))), (R[0], R[1], dict(ABLA, look=(-0.8, 0.2)))], sp=0,
         prop=[("saat", 540, 520, 1.0), ("evrak", 560, 1010, 0.7)], yazi=("2-3 DAKİKA, İMZALAR TAMAM", "#ffffff")),
    dict(t=25.4, bg="banka", cast=[(L[0], L[1], dict(NUR, look=(0.8, 0))), (R[0], R[1], dict(ABLA, look=(-0.8, 0), smile=0.9, kol="telefon"))], sp=0,
         yazi=("MOBİL BANKACILIĞA YÖNLENDİRİYOR", "#ffd23f")),
    dict(t=32.0, bg="banka", cast=[(L[0], L[1], dict(NUR, look=(0.8, 0))), (R[0], R[1], dict(ABLA, look=(-0.8, 0), smile=1.0, kol="telefon"))], sp=1,
         balon=("İşCep kullanıyor musun Nurullah Bey?", 600, 560, (760, 740))),
    dict(t=35.7, bg="duz_lacivert", cast=[(540, 1.1, dict(NUR, look=(0, -0.3), sleepy=0.3))], sp=0, zoom=1.15, cy=900,
         prop=[("evrak", 820, 760, 0.8)], yazi=("MÜHİM EVRAK VERECEK HERHALDE…", "#ffd23f")),
    dict(t=40.3, bg="banka", cast=[(L[0], L[1], dict(NUR, look=(0.8, 0), kol="isaret")), (R[0], R[1], dict(ABLA, look=(-0.8, 0), wide=1.3))], sp=0,
         balon=("Abla, iç cebi kullanacaksın da…", 480, 560, (330, 740))),
    dict(t=43.0, bg="duz_kirmizi", cast=[(540, 1.1, dict(NUR, smile=0.6))], prop=[("yirtik_cep", 540, 1050, 1.2)], sp=0, fx="unlem", fx_xy=(540, 700),
         yazi=("İÇ CEP YIRTIK!", "#ffffff")),
    dict(t=46.5, bg="banka", cast=[(L[0], L[1], dict(NUR, look=(0.8, 0), wide=1.3)), (R[0], R[1], dict(ABLA, look=(-0.8, 0), angry=0.6, smile=0.8))], sp=1,
         balon=("Deli misin sen? Ben onu sormuyorum!", 560, 560, (760, 740))),
    dict(t=52.0, bg="banka", cast=[(L[0], L[1], dict(NUR, look=(0.8, 0), wide=1.4)), (R[0], R[1], dict(ABLA, look=(-0.8, 0), smile=1.0, kol="telefon"))], sp=1,
         yazi=("İŞCEP = MOBİL BANKACILIK!", "#ffd23f")),
    dict(t=55.3, bg="oda", cast=[(540, 1.05, dict(NUR, smile=1.0))], sp=0, fx="yildiz", fx_xy=(540, 560), yazi=("HEPSİ YAŞANMIŞ!", "#ffd23f")),
]
run(ep, bolum(ep, V, HOOK, "Siz olsanız ne anlardınız?"), sys.argv)
