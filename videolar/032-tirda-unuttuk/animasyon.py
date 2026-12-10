import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7420586268872035590"
FIX = {"yazsın": "yatsın", "müslüme": "Müslüm'e", "dinliye": "dinleye", "mısınız": "mısınız"}
ep = Episode(D + "/src.mp4", D + "/tr.json", 45.5, FIX)
HOOK = ("Kardeşini tırda uyuttu…", "TIR SINIRA KADAR GİTTİ!")
T = ep.wt
HW = [(16.1, 16.7), (21.3, 22.35), (22.9, 25.1), (37.9, 38.65), (40.4, 42.6), (43.6, 45.5)]


def who(t):
    return "H" if any(a <= t <= b for a, b in HW) else "N"


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MN = lambda t: ep.M(t) if who(t) == "N" else 0.0


def abla(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#4f8a8b"); k.setdefault("hair", "#2b1d16"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, MN(t) if m is None else m, **k)


def baba(ctx, x, y, s, t, **k):
    legs(ctx, x, y + 300 * s, s, "#3c3a3f")
    body(ctx, x, y + 70 * s, s, "#7a6a55")
    head(ctx, x, y - 30 * s, s, "#d9976b", 0.0, k.get("look", (0, 0)), hair="bald", moustache=True,
         angry=k.get("angry", 0.0), smile=k.get("smile", 0.0), wide=k.get("wide", 1.0))


def truck(ctx, x, y, s, t, lump=False, music=False, shake=0.0, label=None):
    dx = shake * math.sin(t * 30) * 3
    ctx.save(); ctx.translate(x + dx, y); ctx.scale(s, s)
    rrect(ctx, -520, -420, 640, 380, 10); fs(ctx, "#f4f1ea", 7)                   # dorse
    rrect(ctx, 140, -470, 300, 430, 30); fs(ctx, "#f4f1ea", 7)                   # kabin
    rrect(ctx, 290, -440, 130, 140, 16); fs(ctx, "#9fc7d6", 5)                   # ön cam
    rrect(ctx, 160, -440, 110, 140, 16); fs(ctx, "#3a3f55", 5)                   # yatak bölümü penceresi (perde)
    for k in range(5):
        ctx.rectangle(165 + k * 22, -440, 8, 140); ctx.set_source_rgba(0.8, 0.3, 0.3, 0.7); ctx.fill()
    for wx in (-420, -250, 330):
        ell(ctx, wx, -20, 70, 70); fs(ctx, "#222222", 7); ell(ctx, wx, -20, 28, 28); fs(ctx, "#bdb6a8", 4)
    if label:
        text(ctx, label, -200, -220, 70, PAL["navy"], None)
    ctx.restore()
    if music:
        for k in range(5):
            ph = (t * 0.9 + k / 5) % 1
            text(ctx, "♪", x + (360 + 40 * k) * s, y - (480 + 300 * ph) * s, 70 * s + 20, "#e8433f", INK, 5)


def depot_bg(ctx, t, sign="NAKLİYAT"):
    bg_flat(ctx, "#cfd6b8"); hatch(ctx, 0, 0, W, H, 0.05)
    rrect(ctx, 330, 160, 420, 120, 14); fs(ctx, PAL["navy"], 6); text(ctx, sign, 540, 242, 58, "#ffffff", None)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb(PAL["road"])); ctx.fill()


def border_bg(ctx, t):
    bg_flat(ctx, "#bfd8d2"); hatch(ctx, 0, 0, W, H, 0.05)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb(PAL["road"])); ctx.fill()
    rrect(ctx, 600, 300, 420, 120, 14); fs(ctx, PAL["red"], 6); text(ctx, "SINIR KAPISI", 810, 382, 54, "#ffffff", None)
    ctx.rectangle(640, 420, 30, 830); ctx.set_source_rgb(*rgb("#d9d2c4")); ctx.fill()
    ctx.save(); ctx.translate(655, 900); ctx.rotate(-0.0)
    for k in range(6):
        ctx.rectangle(k * 70, -20, 70, 40); ctx.set_source_rgb(*rgb(PAL["red"] if k % 2 else "#ffffff")); ctx.fill()
    ctx.restore()


# ------------------------------------------------------------------ sahneler
def s_tir(ctx, t, ep):            # Babam nakliyatçı — küçük kardeşim uykum geldi dedi — tırın yatak bölümüne yatırdım
    depot_bg(ctx, t)
    truck(ctx, 640, 1330, 0.85, t, label="TIR")
    abla(ctx, 220, 860, 0.85, t, look=(0.6, 0), smile=0.6)
    vignette(ctx)
    if t > T("yatırdım", default=8.6):
        pop_text(ctx, t, T("yatırdım", default=8.6), "YATAK BÖLÜMÜNE YATIRDIM", 540, 470, 58, "#ffd23f")
        u = back_out(min(1, (t - T("yatırdım", default=8.6)) / 0.4))
        zz(ctx, 830, 900 - 40 * u, t)
    elif t > T("uykum", default=5.1):
        pop_text(ctx, t, T("uykum", default=5.1), "\"UYKUM GELDİ\"", 540, 470, 74, "#ffffff")


def s_unuttuk(ctx, t, ep):        # Babam yatsın dedi, tırlar çıkmayacak — sonra çocuğu orada unuttuk — o gidiyor gidiyor, sınıra kadar
    tu = T("unuttuk", default=13.6)
    tg = T("gidiyor", default=14.4)
    if t < tg:
        depot_bg(ctx, t)
        truck(ctx, 640, 1330, 0.85, t)
        baba(ctx, 220, 860, 0.85, t, look=(0.6, 0), smile=0.5)
        zz(ctx, 830, 870, t)
        vignette(ctx)
        if t < tu:
            pop_text(ctx, t, T("çıkmayacak", default=11.7), "\"TIRLAR ÇIKMAYACAK\"", 540, 470, 64, "#ffffff")
        else:
            pop_text(ctx, t, tu, "UNUTTUK!", 540, 470, 100, "#e8433f")
    else:
        bg_flat(ctx, "#e9c99a"); hatch(ctx, 0, 0, W, H, 0.05)
        ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb(PAL["road"])); ctx.fill()
        for k in range(8):   # akan yol çizgileri
            x = (k * 200 - t * 900) % (W + 200) - 100
            ctx.rectangle(x, 1500, 110, 18); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        truck(ctx, 540, 1330, 0.85, t, shake=1.0)
        zz(ctx, 730, 870, t)
        tab = 1 if t > T("sınıra", default=15.3) else 0
        rrect(ctx, 250, 420, 580, 120, 16); fs(ctx, "#2b5a2b", 6)
        text(ctx, "SINIR  ↑" if tab else "YOL", 540, 502, 64, "#ffffff", None)
        vignette(ctx)


def s_nerede(ctx, t, ep):         # Oha — babam: çocuk nerede? — bilmiyorum, burada yatıyor — tırlara baktık, hepsi beyaz
    tb = T("tırlara", default=20.1)
    if t < tb:
        depot_bg(ctx, t)
        baba(ctx, 300, 860, 0.95, t, look=(0.6, 0), angry=0.8, smile=-0.4, wide=1.3)
        abla(ctx, 780, 880, 0.9, t, look=(-0.6, 0), smile=-0.2, wide=1.3)
        vignette(ctx)
        if t < T("bilmiyorum", default=18.6):
            pop_text(ctx, t, T("nerede", default=17.8), "ÇOCUK NEREDE?!", 540, 450, 84, "#e8433f")
        else:
            pop_text(ctx, t, T("bilmiyorum", default=18.6), "BURADA YATIYORDU…", 540, 450, 68, "#ffffff")
    else:
        depot_bg(ctx, t)
        for i in range(3):
            truck(ctx, 150 + i * 360, 900 + i * 180, 0.4, t)
        vignette(ctx)
        pop_text(ctx, t, T("beyaz", default=21.2), "HEPSİ BEYAZ!", 540, 450, 90, "#ffd23f")


def s_esya(ctx, t, ep):           # (sunucu) Çocuk senin kardeşin? — öyle anlatıyor ki eşyalardan biri: çocuk, konsol, bilgisayar yan yana
    studio(ctx, t, 1.0)
    host(ctx, 290, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.9)
    abla(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.7)
    vignette(ctx)
    tc = T("konsol", default=25.5)
    if t > T("eşyalardan", default=24.4):
        items = [("ÇOCUK", T("çocuk", after=25.0, default=25.2)), ("KONSOL", tc), ("PC", T("bilgisayar", default=26.0))]
        for i, (lab, tt) in enumerate(items):
            if t > tt:
                u = back_out(min(1, (t - tt) / 0.3))
                ctx.save(); ctx.translate(220 + i * 320, 420); ctx.scale(u, u)
                rrect(ctx, -130, -70, 260, 140, 14); fs(ctx, "#c9a56a", 6)
                text(ctx, lab, 0, 18, 50, INK, None); ctx.restore()
        text(ctx, "KOLİ LİSTESİ", 540, 280, 44, "#ffffff", INK, 6)
    else:
        pop_text(ctx, t, T("çocuk", after=21.0, default=21.5), "SENİN KARDEŞİN?!", 540, 420, 76, "#ffffff")


def s_muslum(ctx, t, ep):         # Tek tek aradık, perdeye bakın — adam son ses Müslüm açmış — kardeşim ağlıyor ağlıyor
    tm = T("müzik", default=32.0)
    if t < tm:
        bg_flat(ctx, "#3a3346"); hatch(ctx, 0, 0, W, H, 0.06)
        def scr(c):
            c.set_source_rgb(*rgb("#ece5dd")); c.paint()
            text(c, "📞 TIRCI", 0, -230, 34, INK, None)
            rrect(c, -130, -150, 260, 130, 18); fs(c, "#ffffff", 3)
            text(c, "Perdeye", 0, -100, 32, INK, None); text(c, "bakar mısın?", 0, -55, 32, INK, None)
        phone_photo(ctx, 540, 900, 0.95, t, T("aradık", default=28.7), scr)
        vignette(ctx)
        pop_text(ctx, t, T("aradık", default=28.7), "TEK TEK ARADIK!", 540, 380, 80, "#ffd23f")
    else:
        bg_flat(ctx, "#e9c99a"); hatch(ctx, 0, 0, W, H, 0.05)
        ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb(PAL["road"])); ctx.fill()
        truck(ctx, 540, 1330, 0.85, t, music=True, shake=1.0)
        if t > T("ağlıyor", default=34.3):
            for sg in (-1, 1):   # perdenin ardından ağlama sesi
                ph = (t * 2 + (0.5 if sg > 0 else 0)) % 1
                text(ctx, "Ağğ!", 690 + sg * 60, 930 - ph * 150, 40, "#ffffff", INK, 5)
        vignette(ctx)
        pop_text(ctx, t, T("Müslüm'e", default=33.0) - 0.4, "SON SES MÜSLÜM!", 540, 380, 80, "#ffffff")


def s_sinir(ctx, t, ep):          # Tekrar sınıra kadar gittik, onu aldım — (sunucu) Müslüm dinleye dinleye — evet
    border_bg(ctx, t)
    truck(ctx, 330, 1330, 0.7, t)
    abla(ctx, 820, 880, 0.8, t, look=(-0.6, 0), smile=0.6)
    for k in range(4):
        ph = (t * 0.9 + k / 4) % 1
        text(ctx, "♪", 420 + 40 * k, 900 - 260 * ph, 50, "#e8433f", INK, 4)
    vignette(ctx)
    if t < T("Müslüm", after=37.5, default=38.0):
        pop_text(ctx, t, T("sınıra", after=36.0, default=36.7), "SINIRDAN GERİ ALDIK!", 540, 560, 70, "#ffd23f")
    else:
        pop_text(ctx, t, T("Müslüm", after=37.5, default=38.0), "MÜSLÜM DİNLEYE DİNLEYE…", 540, 560, 60, "#ffffff")


def s_final(ctx, t, ep):          # Para verse yapmam dediğin şey? — Kardeşlerimi bırakmam — Yani bırakmışsın, sınıra göndermişsiniz!
    tb = T("bırakmışsın", default=44.2)
    studio(ctx, t, 1.0 if t > tb else 0.4)
    host(ctx, 290, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.9, laugh=t > tb + 0.6)
    abla(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.8 if t < tb else -0.2, wide=1.0 if t < tb else 1.3)
    vignette(ctx)
    if t < T("kardeşlerimi", default=42.6):
        pop_text(ctx, t, T("para", default=40.9), "PARA VERSELER DE YAPMAM?", 540, 420, 58, "#ffffff")
    elif t < tb:
        pop_text(ctx, t, T("kardeşlerimi", default=42.6), "\"KARDEŞLERİMİ BIRAKMAM!\"", 540, 420, 58, "#ffd23f")
    else:
        pop_text(ctx, t, tb, "SINIRA GÖNDERMİŞSİN!", 540, 420, 72, "#e8433f")
    if t > ep.end - 1.0:
        text(ctx, "Siz kimi nerede unuttunuz?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_tir), (T("babam", after=9.0, default=9.6) - 0.3, s_unuttuk), (16.1, s_nerede), (T("çocuk", after=21.0, default=21.5) - 0.2, s_esya),
          (27.6, s_muslum), (T("tekrardan", default=36.2) - 0.3, s_sinir), (40.4, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
