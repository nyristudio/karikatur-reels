import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *

D = "/home/claude/aday6/7533224880981036308"
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 25.7, {"gerizekalı": "gerizekalı"})
HOOK = ("3 aylık sevgilisinin tarihini", "BİLEĞİNE DÖVME YAPTIRDI")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
HOST = {0, 3, 5, 7, 9, 10, 11}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.15, i in HOST) for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return "H" if h else "M"
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MM = lambda t: ep.M(t) if who(t) == "M" else 0.0


def host(ctx, x, y, s, t, m, look=(0, 0), smile=0.7, laugh=False):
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


def man(ctx, x, y, s, t, m, look=(0, 0), smile=0.3, wide=1.0, sweat=False):
    legs(ctx, x, y + 300 * s, s, "#3a3530")
    body(ctx, x, y + 70 * s, s, "#232327")
    head(ctx, x, y - 30 * s, s, "#efc4a0", m, look, hair="bald", beard=False, smile=smile, wide=wide)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.set_source_rgba(0.35, 0.25, 0.18, 0.35)
    ctx.move_to(-82, 20); ctx.curve_to(-72, 105, 72, 105, 82, 20); ctx.curve_to(40, 62, -40, 62, -82, 20); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(x - 115 * s, y + 40 * s); ctx.scale(s, s); ctx.rotate(0.3)
    rrect(ctx, -12, -10, 24, 110, 8); fs(ctx, "#222222", 4); ell(ctx, 0, -20, 24, 28); fs(ctx, "#555555", 4); ctx.restore()
    if sweat:
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1
            ctx.set_source_rgba(0.5, 0.8, 1, 1 - ph); ell(ctx, x + 105 * s, y - 90 * s + ph * 120 * s + k * 10, 10 * s, 16 * s); ctx.fill()


def wife(ctx, x, y, s, t, glare=0.0):
    ell(ctx, x, y - 10 * s, 118 * s, 160 * s); ctx.set_source_rgb(*rgb("#3b2519")); ctx.fill()
    legs(ctx, x, y + 300 * s, s, "#2e2a2a")
    body(ctx, x, y + 70 * s, s, "#c9a16b")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    for i in range(14):
        ell(ctx, -100 + (i * 53) % 200, 40 + (i * 37) % 200, 12, 9); ctx.set_source_rgba(0.25, 0.15, 0.08, 0.8); ctx.fill()
    ctx.restore()
    head(ctx, x, y - 30 * s, s, "#f1c7a6", 0.0, (-0.6, 0), blush=True, angry=glare, sleepy=0.5 * glare, smile=0.3 * (1 - glare))
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.move_to(-95, -10); ctx.curve_to(-100, -138, 100, -138, 95, -10); ctx.curve_to(40, -80, -40, -90, -95, -10)
    ctx.set_source_rgb(*rgb("#3b2519")); ctx.fill(); ctx.restore()


def audience(ctx, t, laugh=0.0):
    for i in range(7):
        x = 80 + i * 155; bob = laugh * abs(math.sin(t * 9 + i)) * 18
        ell(ctx, x, 1800 - bob, 70, 90); ctx.set_source_rgb(*rgb(["#3a2a22", "#2a2f3a", "#4a3022", "#2f2a2a"][i % 4])); ctx.fill()


def calendar(ctx, x, y, s, t, t0, label, big):
    u = back_out(min(1, max(0, (t - t0) / 0.3)))
    ctx.save(); ctx.translate(x, y); ctx.scale(s * u, s * u); ctx.rotate(-0.05)
    rrect(ctx, -170, -150, 340, 300, 20); fs(ctx, PAL["cream"], 6)
    ctx.rectangle(-170, -150, 340, 80); ctx.set_source_rgb(*rgb(PAL["red"])); ctx.fill()
    text(ctx, label, 0, -95, 40, "#ffffff", None)
    text(ctx, big, 0, 80, 110, INK, None)
    ctx.restore()


def couple(ctx, t, glare=0.0, mkw=None):
    studio_bg(ctx); audience(ctx, t)
    wife(ctx, 300, 900, 1.05, t, glare)
    man(ctx, 740, 880, 1.15, t, MM(t), look=(0, 0), **(mkw or {}))
    vignette(ctx)


def s_soru(ctx, t, ep):
    studio_bg(ctx); audience(ctx, t)
    host(ctx, 540, 860, 1.3, t, MH(t), smile=0.6); vignette(ctx)


def s_ayrildim(ctx, t, ep):        # eşimle tanışmadan 4 gün önce başka birinden ayrılmıştım
    couple(ctx, t, glare=min(1, max(0, (t - T("başka")) / 0.4)))
    calendar(ctx, t and 540, 330, 0.9, t, T("gün"), "TANIŞMADAN", "4 GÜN") if False else calendar(ctx, 540, 330, 0.9, t, T("gün"), "TANIŞMADAN", "4 GÜN")


def s_dovme(ctx, t, ep):           # kolumda da tarih dövmesi vardı bileğimde
    studio_bg(ctx); vignette(ctx)
    # bilek yakın plan
    ctx.save(); ctx.translate(540, 820); ctx.rotate(-0.25)
    rrect(ctx, -620, -120, 860, 240, 60); fs(ctx, "#232327", 8)          # siyah kol yeni
    rrect(ctx, -330, -115, 560, 230, 70); fs(ctx, "#efc4a0", 8)           # ön kol + bilek
    rrect(ctx, 200, -140, 230, 260, 60); fs(ctx, "#efc4a0", 8)            # avuç
    for i in range(4):                                                    # parmaklar
        rrect(ctx, 400, -130 + i * 64, 150, 52, 26); fs(ctx, "#efc4a0", 6)
    rrect(ctx, 250, -230, 52, 130, 26); fs(ctx, "#efc4a0", 6)             # başparmak
    tt = T("tarih")
    if t > tt:
        k = min(1, (t - tt) / 0.8)
        s = "12.03.2019"[:max(1, int(10 * k))]
        text(ctx, s, -60, 30, 84, "#2b3a55", None)
        
    ctx.restore()
    pop_text(ctx, t, T("dövmesi"), "TARİH DÖVMESİ!", 540, 420, 90, "#ffd23f")


def s_aynen(ctx, t, ep):           # onunla sevgili olduğunuz tarih — aynen
    if t < T("Aynen") - 0.05:
        studio_bg(ctx); audience(ctx, t)
        host(ctx, 540, 860, 1.3, t, MH(t), smile=0.3); vignette(ctx)
        pop_text(ctx, t, T("sevgili"), "SEVGİLİ TARİHİ?", 540, 330, 88, "#ffffff")
    else:
        couple(ctx, t, glare=1.0, mkw=dict(smile=1.0))
        pop_text(ctx, t, T("Aynen"), "AYNEN!", 740, 330, 110, "#ffd23f")


def s_uzun(ctx, t, ep):            # oğlum sen uzun ilişki adamısın bayağı
    studio_bg(ctx); audience(ctx, t, 0.4)
    host(ctx, 540, 860, 1.3, t, MH(t), smile=0.9); vignette(ctx)
    pop_text(ctx, t, T("ilişki"), "UZUN İLİŞKİ ADAMI", 540, 330, 80, "#ffffff")


def s_ucay(ctx, t, ep):            # çok uzun sürmemişti, 3 ay sürmüştü (+ kahkaha)
    couple(ctx, t, glare=1.0, mkw=dict(smile=0.4, sweat=t > T("sürmüştü")))
    calendar(ctx, 540, 330, 0.9, t, T("ay") - 0.1, "TOPLAM", "3 AY")
    if t > 14.6:
        audience(ctx, t, 1.0)
        pop_text(ctx, t, 14.6, "HA HA HA", 540, 640, 90, "#ffffff")


def s_asker(ctx, t, ep):           # 3 ayda tarih dövmesi mi yaptın? — ki bir ayda askerdeydim
    if t < T("Ki") - 0.05:
        studio_bg(ctx); audience(ctx, t)
        host(ctx, 540, 860, 1.3, t, MH(t), smile=0.0); vignette(ctx)
        pop_text(ctx, t, T("dövmesi", after=16), "3 AYDA DÖVME?!", 540, 330, 92, "#ffd23f")
        return
    couple(ctx, t, glare=1.0, mkw=dict(smile=0.6))
    # 3 aylık şerit: 1'i asker
    for i, lab in enumerate(("1. AY", "2. AY", "ASKER")):
        u = back_out(min(1, max(0, (t - T("Ki") - i * 0.2) / 0.3)))
        ctx.save(); ctx.translate(230 + i * 310, 320); ctx.scale(u, u)
        rrect(ctx, -130, -110, 260, 220, 16); fs(ctx, PAL["cream"] if i < 2 else "#8a9a5b", 6)
        text(ctx, lab, 0, 20, 50, INK if i < 2 else "#ffffff", None)
        ctx.restore()


def s_gerizekali(ctx, t, ep):      # uzun zamandır bu kadar gerizekalı bir hareket görmemiştim
    studio_bg(ctx); audience(ctx, t, 1.0)
    host(ctx, 540, 860, 1.3, t, MH(t), smile=1.0, laugh=t > 21.0)
    vignette(ctx)
    pop_text(ctx, t, T("gerizekalı"), "BÖYLE HAREKET GÖRMEDİM!", 540, 330, 62, "#ffffff")


def s_alkis(ctx, t, ep):           # çok güzel cevap ama, bir alkış
    studio_bg(ctx); audience(ctx, t, 1.0)
    host(ctx, 300, 880, 1.0, t, MH(t), smile=1.0)
    man(ctx, 790, 900, 1.0, t, 0.0, smile=1.0)
    for k in range(6):
        ph = (t * 2 + k / 6) % 1
        ctx.save(); ctx.translate(120 + k * 170, 520 - 120 * ph); ctx.rotate(math.sin(t * 10 + k) * 0.3)
        gap = 10 + 10 * abs(math.sin(t * 14 + k))
        for sg in (-1, 1):
            ctx.save(); ctx.rotate(sg * 0.25); rrect(ctx, sg * gap - (40 if sg < 0 else 0), -50, 40, 90, 16); fs(ctx, "#f2c29b", 4); ctx.restore()
        ctx.restore()
    vignette(ctx)
    pop_text(ctx, t, T("alkış"), "BİR ALKIŞ!", 540, 300, 100, "#ffd23f")


SCENES = [(0, s_soru), (T("Eşimle") - 0.05, s_ayrildim), (T("Kolumda") - 0.05, s_dovme), (T("Onunla") - 0.05, s_aynen),
          (T("Oğlum") - 0.05, s_uzun), (T("Onunla", after=12) - 0.05, s_ucay), (T("3", after=15) - 0.05, s_asker),
          (T("Uzun", after=19) - 0.05, s_gerizekali), (T("Çok", after=22) - 0.05, s_alkis)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
