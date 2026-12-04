import sys, math, random
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *

ep = Episode("/home/claude/stok/s4/src.mp4", "/home/claude/stok/s4/tr.json", 85.6,
             fix={"kapıyı": "kafayı", "tepkime": "tepkim"})


def kofte(ctx, x, y, r=40):
    ell(ctx, x, y, r * 1.3, r * 0.8); fs(ctx, "#8a4b2a", 5)
    ctx.set_source_rgba(1, 1, 1, 0.25); ell(ctx, x - r * 0.4, y - r * 0.3, r * 0.4, r * 0.2); ctx.fill()


def plate(ctx, x, y, n, s=1.0, t=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ell(ctx, 0, 0, 300, 120); fs(ctx, "#ffffff", 8)
    ell(ctx, 0, 0, 230, 85); ctx.set_source_rgb(*rgb("#eeeeee")); ctx.fill()
    xs = {1: [0], 2: [-70, 70], 3: [-120, 0, 120], 4: [-150, -50, 50, 150], 5: [-160, -80, 0, 80, 160]}[n]
    for i, dx in enumerate(xs):
        kofte(ctx, dx, -10 + (i % 2) * 15, 42)
    # pickled pepper + tomato
    ell(ctx, 180, 50, 50, 16); fs(ctx, "#6fae3e", 4)
    ctx.restore()


def restaurant(ctx, t, sign=True):
    bg_flat(ctx, "#f3e1c4", "#c79a6b")
    if sign:
        rrect(ctx, 140, 120, 800, 190, 30); fs(ctx, "#b3261e", 8)
        text(ctx, "DÖRT KÖFTE", 540, 240, 100, "#ffd23f", INK, 10)
    rrect(ctx, -20, 1150, W + 40, 60, 10); fs(ctx, "#7a4a2a", 7)
    ctx.rectangle(0, 1210, W, H); ctx.set_source_rgb(*rgb("#5a3420")); ctx.fill()


def sc_stage(ctx, t, ep):
    bg_stage(ctx)
    narrator(ctx, 540, 860, 1.6, t, ep.M(t))
    pop_text(ctx, t, ep.wt("Bursa", 0, 0.2), "BURSA", 540, 300, 90, "#ffd23f")


def sc_concept(ctx, t, ep):
    restaurant(ctx, t)
    plate(ctx, 540, 900, 4, 1.4)
    if t > ep.wt("Doymazsan", 7):
        plate(ctx, 540, 1270, 4, 0.9)
        pop_text(ctx, t, ep.wt("Doymazsan", 7), "+4 KÖFTE", 860, 640, 64, "#2ecc71")


def sc_three(ctx, t, ep):
    restaurant(ctx, t)
    narrator(ctx, 540, 760, 1.2, t, ep.M(t), look=(0, 0.8))
    plate(ctx, 540, 1150, 3, 1.3)
    t3 = ep.wt("üç", 10)
    if t > t3 + 0.5:
        for i, dx in enumerate([-156, 0, 156]):
            pop_text(ctx, t, t3 + 0.5 + i * 0.35, str(i + 1), 540 + dx, 1020, 70, "#ffd23f")
        pop_text(ctx, t, t3 + 1.7, "?", 760, 1020, 90, "#e8433f")


def sc_wrong(ctx, t, ep):
    bg_flat(ctx, "#f3e1c4", "#c79a6b")
    # two signs side by side
    for i, (name, col) in enumerate([("DÖRT KÖFTE", "#b3261e"), ("ÜÇ KÖFTE", "#1e6bb3")]):
        rrect(ctx, 30 + i * 530, 200, 490, 160, 26); fs(ctx, col, 8)
        text(ctx, name, 275 + i * 530, 300, 54, "#ffffff", INK, 8)
    narrator(ctx, 540, 1000, 1.3, t, ep.M(t), look=(math.sin(t * 3), -0.6), )
    pop_text(ctx, t, ep.wt("Bursa", 20), "BURSA = KÖFTE ŞEHRİ", 540, 520, 60, "#b3261e")


def sc_tirad(ctx, t, ep):
    restaurant(ctx, t)
    s = 1.2 + 0.05 * math.sin(t * 8)
    narrator(ctx, 540, 820, s, t, ep.M(t), look=(0.6, 0))
    plate(ctx, 540, 1180, 3, 1.1)
    lines = [("SORGULARIM!", ep.wt("sorgularım", 36)), ("DÖRT KÖFTEDE DÖRT KÖFTE!", ep.wt("Çünkü", 39.5)),
             ("HAYAL KIRIKLIĞI", ep.wt("hayalini", 44))]
    shown = [l for l in lines if t >= l[1]]
    if shown:
        txt, t0 = shown[-1]
        pop_text(ctx, t, t0, txt, 540, 330, 64, "#b3261e")


def sc_five(ctx, t, ep):
    bg_burst(ctx, "#ffe8b0", "#c58a52")
    narrator(ctx, 540, 820, 1.2, t, ep.M(t), look=(0.6, 0.6))
    n = 5 if t > ep.wt("beş", 59) and t < ep.wt("Çünkü", 65.5) else 4
    plate(ctx, 540, 1200, n, 1.2)
    pop_text(ctx, t, ep.wt("beş", 59), "5 olsa da kızardım!", 540, 330, 62, "#b3261e")


def sc_rule(ctx, t, ep):
    restaurant(ctx, t)
    narrator(ctx, 540, 820, 1.25, t, ep.M(t), look=(0.3, -0.3))
    if card(ctx, t, ep.wt("Dört", 67.9, 68.6), 540, 560, 880, 200, "#ffffff"):
        text(ctx, "4 KÖFTEDE 4 KÖFTE YENİR", 540, 580, 50, INK, None)
    pop_text(ctx, t, ep.wt("kralını", 77, 78), "TİRADIN KRALI", 540, 1300, 80, "#ffd23f")


def sc_answer(ctx, t, ep):
    restaurant(ctx, t)
    man(ctx, 760, 900, 1.25, t, ep.M(t), look=(-0.8, 0), shirt="#ffffff", moustache=True, smile=0.8)
    ctx.save(); ctx.translate(760, 1000)  # apron
    rrect(ctx, -110, 0, 220, 240, 20); fs(ctx, "#b3261e", 6); ctx.restore()
    narrator(ctx, 280, 980, 1.0, t, 0, look=(0.9, 0))
    if t > ep.wt("Doymazsanız", 82.5, 83.2):
        bubble(ctx, 600, 380, 820, 210, (700, 560))
        text(ctx, "Doymazsanız üç köfte", 600, 365, 50, INK, None)
        text(ctx, "daha getiririz!", 600, 430, 50, "#b3261e", None)
        plate(ctx, 300, 1320, 3, 0.8)


SCENES = [(0, sc_stage), (4.5, sc_concept), (10.2, sc_three), (15.7, sc_wrong), (29.0, sc_tirad),
          (50.5, sc_five), (66.0, sc_rule), (80.0, sc_answer)]
frame = make_frame(ep, SCENES, ("Dört Köfte'de önüne", "3 köfte gelirse ne yaparsın?"))
run(ep, frame, sys.argv)
