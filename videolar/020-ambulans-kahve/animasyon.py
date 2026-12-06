import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *

D = "/home/claude/aday/b20"
FIX = {"Hasta'nın": "Hastanın", "soldun": "sordun", "Burada": "Buraya"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 54.55, FIX)
HOOK = ("Acil doktoru ile 112'ci", "NASIL SEVGİLİ OLDU?")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
HOST = {0, 2, 4, 6, 8, 10, 13, 19, 27, 28, 29}
MAN = {9}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else ("M" if i in MAN else "W")) for i, s in enumerate(segs)]
SEG = [s["w"][0][0] for s in segs]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MW = lambda t: ep.M(t) if who(t) == "W" else 0.0
MM = lambda t: ep.M(t) if who(t) == "M" else 0.0
BLOND = "#c99a52"


# ------------------------------------------------------------------ karakterler
def host(ctx, x, y, s, t, m, look=(0, 0), smile=0.7, laugh=False, note=False):
    legs(ctx, x, y + 300 * s, s, "#2b2b30")
    body(ctx, x, y + 70 * s, s, "#f4f1ea")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.move_to(-12, 0); ctx.line_to(12, 0); ctx.line_to(20, 170); ctx.line_to(0, 195); ctx.line_to(-20, 170); ctx.close_path()
    ctx.set_source_rgb(*rgb("#1c1c1c")); ctx.fill(); ctx.restore()
    head(ctx, x, y - 30 * s, s, "#e2a97f", m, look, beard=True, smile=smile, closed=laugh)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s); ctx.set_source_rgb(*rgb("#1a1310"))
    for k in range(8):
        a = math.pi * (1.08 + k * 0.12); ell(ctx, math.cos(a) * 80, math.sin(a) * 90 - 16, 30, 30); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(x + 120 * s, y + 10 * s); ctx.scale(s, s); ctx.rotate(-0.35)
    rrect(ctx, -12, -10, 24, 110, 8); fs(ctx, "#222222", 4); ell(ctx, 0, -20, 24, 28); fs(ctx, "#555555", 4); ctx.restore()
    if note:   # not defteri + kalem
        ctx.save(); ctx.translate(x - 130 * s, y + 120 * s); ctx.scale(s, s); ctx.rotate(0.15)
        rrect(ctx, -70, -90, 140, 180, 10); fs(ctx, PAL["cream"], 5)
        for k in range(5):
            ctx.rectangle(-50, -60 + k * 30, 100 * (0.5 + 0.5 * ((k * 7) % 3) / 2), 6); ctx.set_source_rgba(0.2, 0.2, 0.4, 0.6); ctx.fill()
        ctx.rotate(-0.6 + 0.15 * math.sin(t * 14)); rrect(ctx, 10, -10, 120, 16, 6); fs(ctx, PAL["mustard"], 4)
        ctx.restore()


def doctor(ctx, x, y, s, t, m, look=(0, 0), smile=0.4, angry=0.0, coat=True, wink=False):
    ell(ctx, x, y - 5 * s, 120 * s, 165 * s); ctx.set_source_rgb(*rgb(BLOND)); ctx.fill()
    legs(ctx, x, y + 300 * s, s, "#33415c")
    body(ctx, x, y + 70 * s, s, "#f7f7f2" if coat else "#2a2a2e")
    if coat:
        ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
        ctx.move_to(-40, 0); ctx.line_to(0, 90); ctx.line_to(40, 0); ctx.close_path(); fs(ctx, "#7fb3b5", 4)   # forma
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(4)
        ctx.move_to(-60, 60); ctx.curve_to(-90, 140, -20, 170, -10, 110); ctx.stroke()                         # steteskop
        ell(ctx, -10, 112, 14, 14); fs(ctx, "#b8b8b8", 3)
        rrect(ctx, 50, 90, 50, 60, 6); fs(ctx, "#ffffff", 3); text(ctx, "DR", 75, 125, 22, PAL["red"], None)
        ctx.restore()
    head(ctx, x, y - 30 * s, s, "#f1c7a6", m, look, blush=True, angry=angry, smile=smile, closed=wink)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.move_to(-95, -10); ctx.curve_to(-100, -138, 100, -138, 95, -10); ctx.curve_to(40, -80, -40, -90, -95, -10)
    ctx.set_source_rgb(*rgb(BLOND)); ctx.fill(); ctx.restore()


def medic(ctx, x, y, s, t, m, look=(0, 0), smile=0.2, angry=0.0, wide=1.0, steam=0.0, hearts=0.0):
    legs(ctx, x, y + 300 * s, s, "#26324a")
    body(ctx, x, y + 70 * s, s, "#2f3d5c")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    for yy in (150, 200):
        ctx.rectangle(-128, yy, 256, 16); ctx.set_source_rgb(*rgb("#d7e04a")); ctx.fill()
    rrect(ctx, 30, 40, 80, 50, 8); fs(ctx, "#ffffff", 3); text(ctx, "112", 70, 74, 30, PAL["red"], None)
    ctx.restore()
    head(ctx, x, y - 30 * s, s, "#ecbd98", m, look, hair="short", smile=smile, angry=angry, wide=wide)
    if steam > 0:
        for k in range(3):
            ph = (t * 1.6 + k / 3) % 1
            ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - ph) * steam)
            ell(ctx, x + (k - 1) * 70 * s, y - 180 * s - ph * 140 * s, (30 + 30 * ph) * s, (22 + 20 * ph) * s); ctx.fill()
    if hearts > 0:
        for k in range(4):
            ph = (t * 0.9 + k / 4) % 1
            heart(ctx, x + (k - 1.5) * 80 * s + 20 * math.sin(t * 3 + k), y - 170 * s - ph * 260 * s, 26 * s * hearts, 1 - ph)


def heart(ctx, x, y, r, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(r / 20, r / 20)
    ctx.move_to(0, 18); ctx.curve_to(-30, -4, -18, -28, 0, -10); ctx.curve_to(18, -28, 30, -4, 0, 18)
    ctx.set_source_rgba(0.88, 0.25, 0.3, a); ctx.fill_preserve(); ctx.set_source_rgba(0.14, 0.1, 0.09, a); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def audience(ctx, t, laugh=0.0):
    for i in range(7):
        x = 80 + i * 155; bob = laugh * abs(math.sin(t * 9 + i)) * 18
        ell(ctx, x, 1800 - bob, 70, 90); ctx.set_source_rgb(*rgb(["#3a2a22", "#2a2f3a", "#4a3022", "#2f2a2a"][i % 4])); ctx.fill()


def ambulance(ctx, x, y, s, t, siren=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -300, -220, 420, 220, 20); fs(ctx, "#f6f3ea", 6)
    rrect(ctx, 110, -150, 180, 150, 30); fs(ctx, "#f6f3ea", 6)
    rrect(ctx, 150, -130, 110, 70, 12); fs(ctx, "#9fc7d6", 4)
    ctx.rectangle(-300, -90, 590, 34); ctx.set_source_rgb(*rgb(PAL["red"])); ctx.fill()
    text(ctx, "112", -100, -130, 70, PAL["red"], None)
    ctx.rectangle(-60, -175, 60, 20); ctx.set_source_rgb(*rgb(PAL["red"])); ctx.fill()
    ctx.rectangle(-40, -195, 20, 60); ctx.fill()
    if siren:
        on = int(t * 6) % 2
        rrect(ctx, -10, -250, 80, 32, 10); fs(ctx, "#e8433f" if on else "#4a7bd1", 4)
        ctx.set_source_rgba(1, 0.3, 0.2, 0.25 * on); ell(ctx, 30, -234, 130, 70); ctx.fill()
    for wx in (-180, 180):
        ell(ctx, wx, 0, 56, 56); fs(ctx, "#2b2420", 6); ell(ctx, wx, 0, 22, 22); fs(ctx, "#bdb6a8", 4)
    ctx.restore()


def stretcher(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -230, -40, 460, 50, 14); fs(ctx, "#dfe6ea", 5)
    ell(ctx, -150, -70, 60, 44); fs(ctx, "#f1c7a6", 5)                   # hasta başı
    rrect(ctx, -100, -90, 300, 60, 26); fs(ctx, "#9fc7d6", 5)            # battaniye
    for lx in (-180, 180):
        ctx.rectangle(lx - 6, 10, 12, 90); fs(ctx, "#8a8f95", 3); ell(ctx, lx, 110, 18, 18); fs(ctx, "#2b2420", 4)
    ctx.restore()


def er_bg(ctx, t):
    ctx.set_source_rgb(*rgb("#cfe0d8")); ctx.paint()
    ctx.rectangle(0, 0, W, 620); ctx.set_source_rgb(*rgb("#bcd3c9")); ctx.fill()
    rrect(ctx, 320, 160, 440, 140, 14); fs(ctx, PAL["red"], 6)
    text(ctx, "ACİL", 540, 250, 96, "#ffffff", None)
    for x in (110, 970):
        rrect(ctx, x - 70, 380, 140, 520, 10); fs(ctx, "#e6eee9", 5)       # kapılar
        ctx.rectangle(x - 50, 420, 100, 120); ctx.set_source_rgba(0.6, 0.75, 0.8, 0.7); ctx.fill()
    clock(ctx, 540, 470, 70, (t / 30) % 12, (t * 6) % 60)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#9fb0a8")); ctx.fill()
    for k in range(0, W, 120):
        ctx.rectangle(k, 1250, 4, 670); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def glucometer(ctx, x, y, s, t, t0, reading="?"):
    u = back_out(min(1, max(0, (t - t0) / 0.3)))
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * u, s * u); ctx.rotate(0.08)
    rrect(ctx, -110, -160, 220, 320, 40); fs(ctx, "#5a6a7a", 6)
    rrect(ctx, -80, -120, 160, 120, 14); fs(ctx, "#cfe8c8", 5)
    text(ctx, reading, 0, -40, 80, INK, None)
    text(ctx, "ŞEKER", 0, 70, 38, "#ffffff", None)
    ctx.restore()


def coffee(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(rot)
    ctx.move_to(-50, -60); ctx.line_to(50, -60); ctx.line_to(38, 60); ctx.line_to(-38, 60); ctx.close_path(); fs(ctx, "#f6ecd6", 5)
    ctx.rectangle(-46, -20, 92, 34); ctx.set_source_rgb(*rgb("#8a5a2b")); ctx.fill()
    rrect(ctx, -56, -80, 112, 24, 8); fs(ctx, "#6b4a2b", 4)
    ctx.restore()


def studio(ctx, t, laugh=0.0):
    studio_bg(ctx); audience(ctx, t, laugh)


# ------------------------------------------------------------------ sahneler
def s_soru(ctx, t, ep):           # Arkadaki hanımefendi konuş — Adım İnci — Doktorum — Acil'de
    studio(ctx, t)
    zoom = 1.0 + 0.05 * min(1, t / 3)
    ctx.save(); ctx.translate(540, 960); ctx.scale(zoom, zoom); ctx.translate(-540, -960)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.5)
    doctor(ctx, 790, 900, 1.0, t, MW(t), look=(-0.6, 0), coat=t > T("Doktorum"), smile=0.6)
    ctx.restore()
    vignette(ctx)
    if t > T("Acil'de", default=4.28) - 0.1:
        pop_text(ctx, t, T("Acil'de", default=4.28), "ACİL DOKTORU", 790, 470, 70, "#ffd23f")


def s_sevgilim(ctx, t, ep):       # İşinle mi geldin? — Yok, sevgilim. — ambulansta çalışıyorum 112'de
    studio(ctx, t)
    host(ctx, 240, 900, 0.9, t, MH(t), look=(0.6, 0), smile=0.8)
    doctor(ctx, 560, 900, 0.9, t, MW(t), look=(0.6, 0), smile=0.7)
    medic(ctx, 860, 890, 0.95, t, MM(t), look=(-0.5, 0), smile=0.5)
    vignette(ctx)
    tt = T("ambulansta", default=8.0)
    if t > tt:
        ambulance(ctx, -400 + min(1, (t - tt) / 0.7) * 900, 470, 0.8, t)
        pop_text(ctx, t, T("112'de", default=9.0), "112!", 860, 240, 110, "#e8433f")
    elif t > T("sevgilim", default=5.9):
        heart(ctx, 710, 520, 50)
        pop_text(ctx, t, T("sevgilim", default=5.9), "SEVGİLİM", 710, 380, 74, "#ffffff")


def s_tanisma(ctx, t, ep):        # Orada mı tanıştınız? — Bana hasta getirdi, öyle tanıştık
    er_bg(ctx, t)
    tt = T("hasta", default=11.3)
    k = min(1, max(0, (t - tt + 0.4) / 0.9))
    medic(ctx, -200 + 560 * k, 900, 0.95, t, 0.0, look=(0.6, 0), smile=0.1)
    stretcher(ctx, -10 + 560 * k, 1150, 0.85, t)
    doctor(ctx, 820, 900, 0.95, t, MW(t), look=(-0.6, 0), smile=0.3)
    vignette(ctx)
    pop_text(ctx, t, tt, "HASTA GETİRDİ", 540, 700, 72, "#ffffff")


def s_gicik(ctx, t, ep):          # İlk gördüğümde gıcık olmuş bana — Sen beğendin mi? — Öyle bakmamıştım
    er_bg(ctx, t)
    medic(ctx, 300, 900, 1.0, t, 0.0, look=(0.6, 0), angry=0.9, smile=-0.3, steam=1.0 if t > T("gıcık", default=13.6) else 0)
    stretcher(ctx, 320, 1200, 0.8, t)
    if t < T("Sen", after=14.9, default=15.0) - 0.05 or t > T("Öyle", default=16.07) - 0.05:
        doctor(ctx, 790, 900, 1.0, t, MW(t), look=(-0.6, 0), smile=0.0 if t < 15 else 0.4)
    else:   # sunucu araya girer (kesme)
        ctx.save(); rrect(ctx, 600, 560, 420, 560, 30); ctx.clip(); studio_bg(ctx)
        host(ctx, 810, 820, 0.9, t, MH(t), look=(-0.5, 0), smile=0.8); ctx.restore()
        rrect(ctx, 600, 560, 420, 560, 30); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(10); ctx.stroke()
    vignette(ctx)
    if t < T("bakmamıştım", default=16.5):
        pop_text(ctx, t, T("gıcık", default=13.6), "GICIK OLMUŞ!", 420, 720, 80, "#e8433f")
    if t > T("bakmamıştım", default=16.5):
        pop_text(ctx, t, T("bakmamıştım", default=16.5), "HİÇ BAKMAMIŞ", 700, 720, 66, "#ffffff")


def s_seker(ctx, t, ep):          # Normalde 112 geldi diye üzülüyoruz — kan şekerine baktın mı? — bakmadım
    er_bg(ctx, t)
    tq = T("kan", default=23.6)
    doctor(ctx, 760, 900, 1.05, t, MW(t), look=(-0.6, 0), smile=-0.2, angry=0.5 if t > tq else 0.0)
    medic(ctx, 280, 900, 1.0, t, 0.0, look=(0.6, 0), smile=0.0, wide=1.2 if t > tq else 1.0)
    stretcher(ctx, 300, 1200, 0.8, t)
    vignette(ctx)
    if t < tq - 0.1:
        pop_text(ctx, t, T("üzülüyoruz", default=19.5), "YİNE Mİ 112...", 540, 420, 80, "#ffffff")
    else:
        glucometer(ctx, 540, 400, 0.9, t, tq, "?" if t < T("bakmadım", default=25.8) else "---")
        if t > T("bakmadım", default=25.8):
            pop_text(ctx, t, T("bakmadım", default=25.8), "BAKMADIM!", 330, 720, 80, "#e8433f")


def s_sinir(ctx, t, ep):          # O zaman sinirlenmiş bana — Ben de niye bakmıyorsun dedim
    er_bg(ctx, t)
    sh = 6 * math.sin(t * 40) if t < T("sinirlenmiş", default=27.3) + 0.8 else 0
    ctx.save(); ctx.translate(sh, 0)
    medic(ctx, 290, 880, 1.15, t, 0.0, look=(0.6, 0), angry=1.0, smile=-0.6, steam=1.0)
    ctx.restore()
    doctor(ctx, 790, 900, 1.05, t, MW(t), look=(-0.6, 0), angry=0.8, smile=-0.3)
    vignette(ctx)
    pop_text(ctx, t, T("sinirlenmiş", default=27.3), "SİNİRLENMİŞ!", 400, 700, 80, "#e8433f")
    if t > T("niye", default=29.0):
        bubble(ctx, 720, 420, 520, 170, tail_to=(780, 580))
        text(ctx, "NİYE BAKMIYORSUN?", 720, 432, 40, INK, None)


def s_burc(ctx, t, ep):           # Bakacaksın tabii, ne yaptın burcunu mu sordun? — Evet
    studio(ctx, t, 1.0 if t > T("burcunu", default=32.2) + 0.4 else 0.0)
    host(ctx, 540, 860, 1.3, t, MH(t), smile=0.9, laugh=t > 33.4)
    vignette(ctx)
    tb = T("burcunu", default=32.2)
    if t > tb:
        u = back_out(min(1, (t - tb) / 0.3))
        for i, sym in enumerate(("KOÇ", "ASLAN", "AKREP", "BALIK")):
            a = t * 1.2 + i * math.pi / 2
            ctx.save(); ctx.translate(540 + math.cos(a) * 380 * u, 620 + math.sin(a) * 160 * u)
            rrect(ctx, -110, -45, 220, 90, 40); fs(ctx, PAL["cream"], 5); text(ctx, sym, 0, 15, 42, PAL["navy"], None); ctx.restore()
        pop_text(ctx, t, tb, "BURCUNU MU SORDUN?", 540, 330, 76, "#ffd23f")


def s_ikinci(ctx, t, ep):         # Aynı gün ikinci kez hasta getirdi — Yine mi sen geldin
    er_bg(ctx, t)
    t0 = T("Aynı", default=34.76)
    k = min(1, max(0, (t - t0) / 0.9))
    medic(ctx, -200 + 520 * k, 900, 0.95, t, 0.0, look=(0.6, 0), smile=0.6)
    stretcher(ctx, -10 + 520 * k, 1150, 0.85, t)
    ty = T("yine", default=37.2)
    doctor(ctx, 800, 900, 1.0, t, MW(t), look=(-0.6, 0), smile=0.5 if t > ty else 0.1)
    vignette(ctx)
    # günde 2 kez sayacı
    ctx.save(); ctx.translate(540, 660)
    rrect(ctx, -250, -80, 500, 160, 24); fs(ctx, PAL["cream"], 6)
    text(ctx, "BUGÜN: " + ("2." if t > T("ikinci", default=35.5) else "1.") + " HASTA", 0, 20, 56, INK, None)
    ctx.restore()
    if t > ty:
        pop_text(ctx, t, ty, "YİNE Mİ SEN?!", 640, 380, 90, "#ffd23f")


def s_kahve(ctx, t, ep):          # Buraya gelmeyin, dışarıda kahve içelim de hasta getirmeyin
    bg_flat(ctx, "#e9c99a")
    rrect(ctx, 0, 1150, W, 770, 0); ctx.set_source_rgb(*rgb("#8a5a2b")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)
    tk = T("kahve", default=40.3)
    doctor(ctx, 780, 880, 1.0, t, MW(t), look=(-0.6, 0), smile=0.9)
    medic(ctx, 300, 880, 1.0, t, 0.0, look=(0.6, 0), smile=0.9 if t > tk else 0.3, wide=1.2 if t > tk else 1.0,
          hearts=1.0 if t > tk + 0.3 else 0.0)
    vignette(ctx)
    if t > tk:
        u = back_out(min(1, (t - tk) / 0.3))
        coffee(ctx, 420, 1180, 0.9 * u, -0.1); coffee(ctx, 660, 1180, 0.9 * u, 0.1)
        pop_text(ctx, t, tk, "KAHVE İÇELİM", 540, 360, 90, "#ffffff")
    else:
        pop_text(ctx, t, T("gelmeyin", default=39.3), "BURAYA GELMEYİN", 540, 360, 72, "#ffffff")


def s_herkese(ctx, t, ep):        # Genelde 112'deki kızlara böyle konuşuyorum — O da ciddiye aldı — ona özel sandı
    tc = T("ciddiye", default=47.5)
    if t < tc - 0.1:
        er_bg(ctx, t)
        doctor(ctx, 760, 900, 1.0, t, MW(t), look=(-0.7, 0), smile=0.8, wink=int(t * 2) % 3 == 0)
        for i in range(3):
            x = 130 + i * 190
            medic(ctx, x, 980, 0.6, t, 0.0, look=(0.6, 0), smile=0.9)
            coffee(ctx, x + 70, 1150, 0.5)
        vignette(ctx)
        pop_text(ctx, t, T("Genelde", default=42.6), "HERKESE AYNI CÜMLE", 540, 700, 74, "#ffd23f")
    else:
        bg_burst(ctx, "#f6c3b5", "#c8553d")
        medic(ctx, 540, 860, 1.3, t, 0.0, look=(0, 0), smile=1.0, wide=1.2, hearts=1.2)
        vignette(ctx)
        pop_text(ctx, t, tc, "CİDDİYE ALDI", 540, 300, 90, "#ffffff")
        if t > T("özel", default=48.6):
            pop_text(ctx, t, T("özel", default=48.6), "ONA ÖZEL SANDI!", 540, 1350, 84, "#ffd23f")


def s_final(ctx, t, ep):          # Doktor, yazıyorum seni — Ona ne bakıyorsun? — O daha şeker ölçmüyor
    tn = T("ne", after=52.5, default=52.7)
    studio(ctx, t, 1.0 if t > 53.6 else 0.3)
    host(ctx, 290, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.8, note=t < tn)
    doctor(ctx, 600, 920, 0.85, t, 0.0, look=(0.6, 0) if t > tn else (-0.6, 0), smile=0.9)
    medic(ctx, 880, 920, 0.85, t, 0.0, look=(-0.6, 0), smile=-0.1 if t > tn else 0.4)
    vignette(ctx)
    if t < tn:
        pop_text(ctx, t, T("yazıyorum", default=50.4), "NUMARAN BENDE", 460, 380, 76, "#ffffff")
    else:
        glucometer(ctx, 880, 400, 0.7, t, T("şeker", after=53, default=53.9), "0")
        pop_text(ctx, t, T("şeker", after=53, default=53.9), "ŞEKER BİLE ÖLÇMÜYOR", 520, 640, 66, "#ffd23f")
    if t > ep.end - 1.6:
        text(ctx, "Sen olsan ciddiye alır mıydın?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_soru), (SEG[6] - 0.05, s_sevgilim), (SEG[10] - 0.05, s_tanisma), (SEG[12] - 0.05, s_gicik),
          (SEG[15] - 0.05, s_seker), (SEG[17] - 0.05, s_sinir), (SEG[19] - 0.05, s_burc), (SEG[21] - 0.05, s_ikinci),
          (SEG[23] - 0.05, s_kahve), (SEG[24] - 0.05, s_herkese), (SEG[27] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
