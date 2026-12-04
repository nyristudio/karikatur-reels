import sys, math, random
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *

ep = Episode("/home/claude/stok/s6/src.mp4", "/home/claude/stok/s6/tr.json", 65.2,
             fix={"muzlur": "mozulur", "madı": "mazı"})


def duck(ctx, x, y, s, cooked=0.0, orange_on=False, t=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    col = "#ffffff" if cooked < 0.5 else "#c07a3a"
    ell(ctx, 0, 0, 170, 110); fs(ctx, col, 7)
    if cooked < 0.5:
        ell(ctx, 150, -110, 70, 65); fs(ctx, col, 7)
        ctx.move_to(205, -120); ctx.line_to(270, -100); ctx.line_to(205, -85); ctx.close_path(); fs(ctx, "#f5a623", 5)
        ctx.set_source_rgb(*rgb(INK)); ctx.arc(170, -125, 9, 0, 7); ctx.fill()
    else:
        for sx in (-1, 1):
            ell(ctx, sx * 150, 60, 50, 30); fs(ctx, "#a8652e", 6)
            ell(ctx, sx * 205, 70, 18, 16); fs(ctx, "#ffffff", 4)
    if orange_on:
        for k in range(4):
            orange(ctx, -110 + k * 75, -95, 34)
    ctx.restore()


def kitchen(ctx, rich=False):
    if rich:
        bg_flat(ctx, "#2b2340")
        for k in range(5):
            ctx.set_source_rgba(1, 0.85, 0.4, 0.12); ctx.arc(160 + k * 190, 160, 70, 0, 7); ctx.fill()
        rrect(ctx, -20, 1150, W + 40, 60, 10); fs(ctx, "#ffffff", 7)
        ctx.rectangle(0, 1210, W, H); ctx.set_source_rgb(*rgb("#8b1e3f")); ctx.fill()
    else:
        bg_flat(ctx, "#f6e7d8", "#d9b99a")
        rrect(ctx, 720, 560, 280, 240, 16); fs(ctx, "#bfe6ff", 8)
        rrect(ctx, -20, 1150, W + 40, 60, 10); fs(ctx, "#a07850", 7)
        ctx.rectangle(0, 1210, W, H); ctx.set_source_rgb(*rgb("#7a5a3a")); ctx.fill()


def pot(ctx, x, y, s=1.0, t=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -170, -150, 340, 190, 20); fs(ctx, "#8e9aa6", 7)
    ell(ctx, 0, -150, 175, 30); fs(ctx, "#cfd8dc", 6)
    for k in range(3):
        ph = (t * 0.8 + k / 3) % 1
        ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - ph)); ell(ctx, -60 + k * 60, -200 - ph * 160, 26, 36); ctx.fill()
    ctx.restore()


def poor_man(ctx, x, y, s, t, m, look=(0, 0), smile=0.0, wide=1.0):
    man(ctx, x, y, s, t, m, look=look, shirt="#9e9e9e", hair="short", moustache=True, smile=smile, wide=wide)
    ctx.save(); ctx.translate(x, y + 120 * s)
    ctx.set_source_rgba(0.3, 0.3, 0.3, 0.6); ctx.arc(-40 * s, 20 * s, 12 * s, 0, 7); ctx.fill()  # patch
    rrect(ctx, 30 * s, 40 * s, 50 * s, 40 * s, 6); fs(ctx, "#795548", 4)
    ctx.restore()


def sc_stage(ctx, t, ep):
    bg_stage(ctx)
    narrator(ctx, 540, 860, 1.6, t, ep.M(t))
    pop_text(ctx, t, ep.wt("mental", 0, 0.6), "FAKİRLİK = MENTAL", 540, 300, 70, "#ffd23f")


def sc_rich(ctx, t, ep):
    kitchen(ctx, True)
    rrect(ctx, 140, 1000, 800, 120, 60); fs(ctx, "#e0e0e0", 6)
    duck(ctx, 540, 960, 1.4, cooked=1.0, orange_on=True)
    pop_text(ctx, t, ep.wt("portakala", 5.4, 5.6), "PORTAKALLI ÖRDEK", 540, 330, 80, "#ffd23f")
    pop_text(ctx, t, ep.wt("zengin", 7.2, 7.4), "(zengin yemeği)", 540, 450, 50, "#ffffff")


def sc_money(ctx, t, ep):
    kitchen(ctx)
    poor_man(ctx, 540, 900, 1.3, t, 0, look=(0, 0.6))
    # empty wallet
    ctx.save(); ctx.translate(540, 1300)
    rrect(ctx, -150, -80, 300, 160, 20); fs(ctx, "#6d4c41", 7)
    ctx.restore()
    if t > ep.wt("yok", 13.3, 13.5):
        pop_text(ctx, t, ep.wt("yok", 13.3, 13.5), "PARA YOK?", 540, 330, 90, "#b3261e")
    if t > ep.wt("Hayır", 15.0, 15.1):
        pop_text(ctx, t, ep.wt("Hayır", 15.0, 15.1), "HAYIR!", 540, 470, 100, "#ffffff")


def sc_given(ctx, t, ep):
    kitchen(ctx)
    poor_man(ctx, 330, 900, 1.15, t, 0, look=(0.9, 0), wide=1.2)
    duck(ctx, 780, 1080, 1.0, t=t)
    for k in range(3):
        orange(ctx, 680 + k * 90, 1250, 40)
    pop_text(ctx, t, ep.wt("Fakire", 21, 21.1), "AL, YAP BAKALIM!", 540, 330, 70, "#2e7d32")


def sc_eat_separate(ctx, t, ep):
    kitchen(ctx)
    poor_man(ctx, 540, 860, 1.3, t, 0, look=(0, 0.5), smile=0.9)
    t_or = ep.wt("portakalı", 30.8, 31.0)
    if t < t_or:
        duck(ctx, 540, 1250, 0.9, cooked=1.0)
        pop_text(ctx, t, ep.wt("kızartıp", 29.4, 29.5), "1) ÖRDEK", 540, 330, 80, "#c07a3a")
    else:
        for k in range(3):
            orange(ctx, 380 + k * 160, 1250, 60)
        pop_text(ctx, t, t_or, "2) PORTAKAL", 540, 330, 80, "#ff9a1f")
    if t > ep.wt("riske", 34.2, 34.9):
        pop_text(ctx, t, ep.wt("riske", 34.2, 34.9), "RİSK ALMAZ!", 540, 470, 80, "#b3261e")


def sc_no(ctx, t, ep):
    kitchen(ctx)
    poor_man(ctx, 540, 860, 1.3, t, ep.M(t), look=(math.sin(t * 6) * 0.8, 0), wide=1.2)
    duck(ctx, 300, 1280, 0.6, cooked=1.0)
    orange(ctx, 820, 1280, 70)
    ctx.set_source_rgb(*rgb("#b3261e")); ctx.set_line_width(14)
    ctx.move_to(450, 1200); ctx.line_to(650, 1350); ctx.move_to(650, 1200); ctx.line_to(450, 1350); ctx.stroke()
    pop_text(ctx, t, ep.wt("Bozulur", 45.3, 45.6), "TADI KAÇAR!", 540, 330, 90, "#ffffff")


def sc_cycle(ctx, t, ep):
    kitchen(ctx)
    steps = [("HAŞLA", ep.wt("haşlar", 51.8, 52.0)), ("PİLAV + ÇORBA", ep.wt("pilav", 54.0, 54.3)),
             ("KIZART", ep.wt("kızartır", 56.8, 57.5)), ("KEMİKLERİ ÖĞÜT", ep.wt("Kemiklerini", 59.0, 59.3))]
    cur = [s for s in steps if t >= s[1]]
    if not cur or cur[-1][0] == "HAŞLA" or cur[-1][0] == "PİLAV + ÇORBA":
        pot(ctx, 540, 1250, 1.2, t)
    else:
        duck(ctx, 540, 1230, 0.9, cooked=1.0)
    poor_man(ctx, 540, 820, 1.15, t, 0, look=(0, 0.7), smile=0.6)
    for i, (txt, t0) in enumerate(steps):
        if t >= t0:
            pop_text(ctx, t, t0, f"{i + 1}. {txt}", 540, 250 + i * 95, 56, "#2e7d32" if t0 != cur[-1][1] else "#b3261e", rot=0)


def sc_final(ctx, t, ep):
    bg_burst(ctx, "#ffe0b2", "#6d4c41")
    duck(ctx, 540, 900, 1.9, t=t)
    ctx.set_source_rgba(0.4, 0.7, 1, 0.9)
    for k in range(3):
        ph = (t * 1.2 + k / 3) % 1
        ell(ctx, 840, 600 + ph * 200 + k * 20, 12, 22); ctx.fill()
    pop_text(ctx, t, ep.wt("ördeği", 62.6, 62.8), "DOĞDUĞUNA PİŞMAN", 540, 330, 76, "#b3261e")


SCENES = [(0, sc_stage), (5.5, sc_rich), (11.3, sc_money), (20.9, sc_given), (25.2, sc_eat_separate),
          (36.0, sc_no), (50.9, sc_cycle), (62.5, sc_final)]
frame = make_frame(ep, SCENES, ("Fakire portakallı ördek versen", "ne yapar biliyor musun?"))
run(ep, frame, sys.argv)
