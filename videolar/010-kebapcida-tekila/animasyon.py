import sys, math
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *

FIX = {"Hacmen": "Hacmen", "Heee": "Heee", "Hmm": "Hmm"}
ep = Episode("/home/claude/aday/K2/src_cut.mp4", "/home/claude/aday/K2/tr_cut.json", 27.6, FIX)
HOOK = ("Kebapçıda TEKİLA çıktı", "…üstelik içine su katılmış")
T = ep.wt
HAIR = "#8a4b2a"
SK = "#efc6a3"


def bixi(ctx, x, y, s, t, m, look=(0, 0), wide=1.0, angry=0.0, smile=0.0, chin=False, swirl=False, tilt=0.0, shrug=0.0):
    body(ctx, x, y + 70 * s, s, "#1e2230")
    head(ctx, x, y - 30 * s, s, SK, m, look, angry=angry, wide=wide, smile=smile, moustache=True, tilt=tilt)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s); ctx.rotate(tilt)
    # kıvırcık saç
    ctx.set_source_rgb(*rgb(HAIR))
    for k in range(9):
        a = math.pi * (1.05 + k * 0.11)
        ell(ctx, math.cos(a) * 82, math.sin(a) * 92 - 18, 34, 34); ctx.fill()
    ell(ctx, 0, -100, 70, 30); ctx.fill()
    # gözlük
    ctx.set_line_width(6); ctx.set_source_rgb(*rgb("#5b6b8a"))
    for sg in (-1, 1):
        rrect(ctx, sg * 38 - 30, -32, 60, 44, 14); ctx.stroke()
    ctx.move_to(-8, -12); ctx.line_to(8, -12); ctx.stroke()
    if swirl:
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(4)
        for sg in (-1, 1):
            for r in range(3):
                ctx.arc(sg * 38, -10, 6 + r * 6, t * 8 + r, t * 8 + r + 4.5); ctx.stroke()
    ctx.restore()
    if chin:   # elini çenesine koymuş
        ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
        ctx.move_to(70, 120); ctx.curve_to(60, 40, 30, 30, 10, 0)
        ctx.set_line_width(46); ctx.set_source_rgb(*rgb("#1e2230")); ctx.stroke()
        ell(ctx, 10, -10, 32, 28); fs(ctx, SK, 5)
        ctx.restore()
    if shrug > 0:
        for sg in (-1, 1):
            ctx.save(); ctx.translate(x + sg * 150 * s, y + 40 * s - 40 * s * shrug); ctx.scale(s, s)
            ell(ctx, 0, 0, 34, 30); fs(ctx, SK, 5)
            ctx.restore()


def bottle(ctx, x, y, s, fill=1.0, label="TEKİLA", water=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -22, -190, 44, 70, 8); fs(ctx, "#d9c38a", 5)
    ctx.move_to(-22, -120); ctx.curve_to(-80, -90, -80, -60, -80, -30); ctx.line_to(-80, 120)
    ctx.line_to(80, 120); ctx.line_to(80, -30); ctx.curve_to(80, -60, 80, -90, 22, -120); ctx.close_path()
    ctx.set_source_rgba(0.85, 0.95, 1, 0.55); ctx.fill_preserve(); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6); ctx.stroke()
    lvl = 120 - 220 * fill
    ctx.rectangle(-74, lvl, 148, 114 - lvl); ctx.set_source_rgba(1, 0.78, 0.2, 0.85 * (1 - 0.6 * water)); ctx.fill()
    if water > 0:
        ctx.rectangle(-74, lvl, 148, (114 - lvl) * water * 0.5); ctx.set_source_rgba(0.4, 0.7, 1, 0.6); ctx.fill()
    rrect(ctx, -70, -10, 140, 70, 10); fs(ctx, "#fff7e0", 4)
    text(ctx, label, 0, 36, 34, "#c0392b", None)
    ctx.restore()


def doc(ctx, t, hl1=None, hl2=None, zoom=1.0):
    ctx.save(); ctx.translate(540, 560); ctx.scale(zoom, zoom); ctx.translate(-540, -560)
    rrect(ctx, 60, 150, 960, 820, 20); fs(ctx, "#fbfbf6", 6)
    ctx.rectangle(60, 150, 960, 120); ctx.set_source_rgb(*rgb("#c0392b")); ctx.fill()
    text(ctx, "GIDA İFŞA LİSTESİ", 540, 232, 58, "#ffffff", None)
    rows = [("TİC. LTD. ŞTİ.", "Çorbacı", "Pişmiş"), ("ANTALYA KUYU TANDIR", "KEBAP SALONU", "Şüpheli sıvı: TEKİLA"),
            ("ARIKCAN BİBERLERİ", "Biber", "Boya")]
    for i, (a, b, c) in enumerate(rows):
        y = 360 + i * 200
        on = (i == 1 and hl1 is not None and t > hl1)
        if on:
            ctx.rectangle(70, y - 70, 940, 180); ctx.set_source_rgba(1, 0.86, 0.2, 0.75); ctx.fill()
        text(ctx, a, 100, y, 42, INK, None, center=False)
        text(ctx, b, 100, y + 52, 36, "#555555", None, center=False, bold=False)
        col = "#c0392b" if (i == 1 and hl2 is not None and t > hl2) else "#555555"
        text(ctx, c, 590, y + 52, 34, col, None, center=False)
        ctx.set_source_rgb(0.8, 0.8, 0.8); ctx.rectangle(80, y + 105, 920, 3); ctx.fill()
    ctx.restore()


# ------------------------------------------------------------------ sahneler
def s_liste(ctx, t, ep):          # liste okunuyor
    bg_flat(ctx, "#2a1a1f", "#3a2329")
    doc(ctx, t, hl1=0.0, hl2=T("Şüpheli"))
    bixi(ctx, 540, 1250, 1.15, t, ep.M(t), look=(0, -0.6), chin=True)


def s_alkol(ctx, t, ep):          # hacmen alkol düşüklüğü
    bg_flat(ctx, "#e9f1f5", "#d2e2ea")
    t0 = T("Alkol")
    k = min(1, max(0, (t - t0) / 1.2))
    bottle(ctx, 330, 640, 1.6, fill=0.85)
    # alkol ölçer
    rrect(ctx, 600, 380, 380, 520, 30); fs(ctx, "#ffffff", 6)
    text(ctx, "ALKOL %", 790, 450, 48, INK, None)
    lvl = 40 - 32 * k
    ctx.rectangle(740, 520, 100, 340); ctx.set_source_rgb(0.9, 0.9, 0.9); ctx.fill()
    ctx.rectangle(740, 860 - 340 * lvl / 40, 100, 340 * lvl / 40); ctx.set_source_rgb(*rgb("#e3261f")); ctx.fill()
    text(ctx, f"{lvl:.0f}", 790, 830 - 340 * lvl / 40, 54, "#e3261f", "#ffffff", 6)
    pop_text(ctx, t, T("Düşüklüğü"), "DÜŞÜK!", 790, 980, 90, "#e3261f")
    heee = T("Heee")
    big = t > heee
    bixi(ctx, 540, 1260 if not big else 1200, 1.0 if not big else 1.35, t, ep.M(t),
         look=(0.4, -0.3), wide=1.5 if big else 1.0, smile=0.2 if big else 0, chin=not big)


def s_su(ctx, t, ep):             # tekilaya su katmışlar
    bg_flat(ctx, "#fff0d8", "#f1dcb9")
    t0 = T("su")
    w = min(1, max(0, (t - t0) / 1.6))
    # musluk
    rrect(ctx, 380, 160, 320, 70, 20); fs(ctx, "#b8c2cc", 6)
    rrect(ctx, 620, 200, 60, 140, 16); fs(ctx, "#b8c2cc", 6)
    if t > t0:
        ctx.set_source_rgba(0.35, 0.65, 1, 0.85)
        ctx.rectangle(632, 340, 36, 200 + 30 * math.sin(t * 20)); ctx.fill()
    bottle(ctx, 650, 760, 1.5, fill=0.55 + 0.35 * w, water=w)
    pop_text(ctx, t, T("katmışlar"), "SU KATMIŞLAR!", 540, 1080, 96, "#2f7de1")
    bixi(ctx, 220, 1330, 0.85, t, ep.M(t), look=(0.6, -0.4), angry=0.6)


def s_kebap(ctx, t, ep):          # tandır kebap salonunda ne tekilası
    bg_flat(ctx, "#7a3b1d", "#8c4826")
    rrect(ctx, 60, 140, 960, 150, 24); fs(ctx, "#f6d36b", 6)
    text(ctx, "KUYU TANDIR KEBAP", 540, 240, 72, "#7a1f0f", None)
    # tandır kuyusu
    ell(ctx, 330, 720, 220, 70); fs(ctx, "#3a2a20", 6)
    ctx.rectangle(110, 720, 440, 260); ctx.set_source_rgb(*rgb("#6a4a36")); ctx.fill()
    ell(ctx, 330, 980, 220, 60); fs(ctx, "#6a4a36", 6)
    for k in range(3):
        ph = (t * 0.8 + k / 3) % 1
        ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - ph)); ell(ctx, 270 + k * 60, 660 - ph * 200, 40, 30); ctx.fill()
    ell(ctx, 330, 700, 120, 36); fs(ctx, "#a0522d", 5)
    t0 = T("tekilası")
    if t > T("Salonunda") - 0.1:
        u = back_out(min(1, (t - T("Salonunda") + 0.1) / 0.3))
        ctx.save(); ctx.translate(800, 800); ctx.scale(u, u); bottle(ctx, 0, 0, 1.1); ctx.restore()
    pop_text(ctx, t, t0, "?!", 820, 470, 170, "#ffd23f")
    bixi(ctx, 540, 1300, 0.95, t, ep.M(t), look=(0.5, -0.2), angry=0.3, tilt=0.12)


def s_karisik(ctx, t, ep):        # her şey çok karışık / bir dakika
    bg_burst(ctx, "#b06ab3", "#3a1450")
    stop = T("Bir")
    spin = t < stop
    ctx.save(); ctx.translate(540, 1000)
    if spin:
        ctx.rotate(math.sin(t * 9) * 0.08)
    ctx.translate(-540, -1000)
    bixi(ctx, 540, 1050, 1.5, t, ep.M(t), swirl=spin, wide=1.3)
    ctx.restore()
    if spin:
        for k, w in enumerate(["KEBAP", "TEKİLA", "SU", "ANTALYA"]):
            a = t * 2.2 + k * math.pi / 2
            text(ctx, w, 540 + math.cos(a) * 380, 560 + math.sin(a) * 160, 56, "#ffffff", INK, 7)
    else:
        pop_text(ctx, t, stop, "BİR DAKİKA…", 540, 380, 100, "#ffd23f")
        ctx.save(); ctx.translate(780, 880)
        rrect(ctx, -34, -120, 68, 150, 30); fs(ctx, SK, 5); ctx.restore()


def s_tekrar(ctx, t, ep):         # yeniden okuyor, hmm
    bg_flat(ctx, "#2a1a1f", "#3a2329")
    z = 1.0 + 0.08 * min(1, max(0, (t - T("Antalya", after=17)) / 4))
    doc(ctx, t, hl1=0.0, hl2=T("Tekila", after=19), zoom=z)
    # büyüteç
    mx = 380 + 200 * math.sin(t * 1.3)
    ctx.set_line_width(16); ctx.set_source_rgb(*rgb("#333333"))
    ctx.arc(mx, 600, 120, 0, 2 * math.pi); ctx.stroke()
    ctx.move_to(mx + 85, 685); ctx.line_to(mx + 190, 790); ctx.set_line_width(30); ctx.stroke()
    ctx.set_source_rgba(0.8, 0.95, 1, 0.18); ctx.arc(mx, 600, 112, 0, 2 * math.pi); ctx.fill()
    hm = T("Hmm")
    bixi(ctx, 540, 1250, 1.15, t, ep.M(t), look=(0, -0.6), chin=t > hm, angry=0.3 if t > hm else 0)
    if t > hm:
        pop_text(ctx, t, hm, "HMMM…", 850, 1090, 70, "#ffffff")


def s_antalya(ctx, t, ep):        # Antalya'nın kebapçısı da böyle işte
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *rgb("#ffb347")); g.add_color_stop_rgb(0.6, *rgb("#ff6f61"))
    g.add_color_stop_rgb(0.61, *rgb("#2e86c1")); g.add_color_stop_rgb(1, *rgb("#1b4f72")); ctx.set_source(g); ctx.paint()
    ell(ctx, 540, 1150, 220, 220); ctx.set_source_rgba(1, 0.95, 0.5, 0.9); ctx.fill()
    for px in (120, 960):   # palmiye
        ctx.rectangle(px - 14, 700, 28, 460); ctx.set_source_rgb(*rgb("#6b4226")); ctx.fill()
        for a in range(5):
            ctx.save(); ctx.translate(px, 700); ctx.rotate(-1.2 + a * 0.6)
            ell(ctx, 90, 0, 100, 26); fs(ctx, "#2e8b57", 4); ctx.restore()
    text(ctx, "ANTALYA", 540, 250, 110, "#ffffff", INK, 12)
    # sombrerolu kebapçı
    man(ctx, 360, 820, 1.0, t, 0.0, look=(0.3, 0), shirt="#ffffff", moustache=True, smile=0.8)
    ctx.save(); ctx.translate(360, 700)
    ell(ctx, 0, 0, 200, 40); fs(ctx, "#e8b84a", 6)
    ctx.move_to(-80, 0); ctx.curve_to(-70, -150, 70, -150, 80, 0); ctx.close_path(); fs(ctx, "#e8b84a", 6)
    ctx.restore()
    bottle(ctx, 560, 900, 0.7)
    sh = min(1, max(0, (t - T("böyle")) / 0.3))
    bixi(ctx, 790, 1180, 1.05, t, ep.M(t), look=(-0.4, 0), smile=0.6, shrug=sh)
    pop_text(ctx, t, T("böyle"), "BÖYLE İŞTE", 540, 440, 84, "#ffd23f")


SCENES = [(0, s_liste), (T("Hacmen") - 0.05, s_alkol), (T("Tekilaya") - 0.1, s_su), (T("Ama") - 0.1, s_kebap),
          (T("Oğlum") - 0.1, s_karisik), (T("Antalya", after=17) - 0.1, s_tekrar),
          (T("Antalya'nın", after=22) - 0.1, s_antalya)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
