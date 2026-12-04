import sys, math, random
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *

ep = Episode("/home/claude/stok/s5/src.mp4", "/home/claude/stok/s5/tr.json", 38.8,
             fix={"afedersiniz": "affedersiniz", "Akserle": "Aksel,", "tekte": "Tekte"})


def office(ctx):
    bg_flat(ctx, "#dfe9e4", "#9fb8ad")
    ctx.rectangle(700, 180, 280, 360); fs(ctx, "#bfe6ff", 8)
    ctx.rectangle(80, 200, 180, 240); fs(ctx, "#f3e1c4", 6)   # diploma
    text(ctx, "DİPLOMA", 170, 330, 30, INK, None)
    # plant
    ctx.set_source_rgb(*rgb("#4f9a52"))
    for a in (-0.5, 0, 0.5):
        ctx.save(); ctx.translate(980, 1150); ctx.rotate(a); ell(ctx, 0, -90, 30, 90); ctx.fill(); ctx.restore()
    rrect(ctx, 930, 1130, 100, 120, 14); fs(ctx, "#d8743f", 6)
    rrect(ctx, 0, 1250, W, 400, 0); ctx.set_source_rgb(*rgb("#b08a6a")); ctx.fill()


def couch(ctx, x, y):
    rrect(ctx, x - 260, y - 40, 520, 200, 50); fs(ctx, "#7a4ea0", 8)
    rrect(ctx, x - 290, y - 140, 80, 300, 30); fs(ctx, "#6a3f8f", 8)
    rrect(ctx, x + 210, y - 140, 80, 300, 30); fs(ctx, "#6a3f8f", 8)


def ezgi(ctx, x, y, s, t, m, look=(-0.8, 0), smile=0.2):
    woman(ctx, x, y, s, t, m, look=look, shirt="#ffffff", hair_col="#2b1a12", smile=smile)
    ctx.save(); ctx.translate(x - 80 * s, y + 130 * s); ctx.rotate(-0.2)
    rrect(ctx, -60, -80, 120, 160, 10); fs(ctx, "#f5d14a", 5)   # notepad
    ctx.restore()
    # glasses
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6)
    for sg in (-1, 1):
        ctx.arc(x + sg * 34 * s, y - 30 * s, 26 * s, 0, 7); ctx.stroke()


def sc_stage(ctx, t, ep):
    bg_stage(ctx)
    narrator(ctx, 540, 860, 1.6, t, ep.M(t))


def sc_think(ctx, t, ep):
    office(ctx)
    couch(ctx, 330, 1150)
    narrator(ctx, 330, 900, 1.15, t, ep.M(t), look=(0.6, -0.6))
    # list of problems
    items = ["Kaygı", "Uykusuzluk", "Aile meseleleri", "Kumar bağımlılığı"]
    t0 = ep.wt("Ben", 7.5, 7.7)
    if t > t0:
        rrect(ctx, 500, 330, 560, 420, 30); fs(ctx, "#ffffff", 6)
        text(ctx, "Hangisiyle başlasam?", 780, 390, 32, "#7a4ea0", None)
        for i, it in enumerate(items):
            col = "#2ecc71" if (i == 3 and t > ep.wt("kumar", 10.5, 11.5)) else INK
            text(ctx, ("✔ " if col != INK else "• ") + it, 530, 460 + i * 70, 38, col, None, center=False)
        if t > ep.wt("light", 8.5, 9.0):
            pop_text(ctx, t, ep.wt("light", 8.5, 9.0), "LIGHT", 790, 860, 80, "#2ecc71")


def sc_rich(ctx, t, ep):
    bg_burst(ctx, "#fff3a0", "#2e7d32")
    narrator(ctx, 540, 980, 1.3, t, ep.M(t), look=(0.3, -0.3))
    pop_text(ctx, t, ep.wt("zengin", 13.5, 14.0), "ZENGİN HASTALIĞI", 540, 330, 76, "#ffd23f")
    for k in range(8):
        ph = (t * 0.6 + k / 8) % 1
        x = 100 + k * 120; y = -100 + ph * 1700
        rrect(ctx, x - 50, y - 25, 100, 50, 6); fs(ctx, "#6fbf73", 4)
        text(ctx, "₺", x, y + 14, 34, "#1b5e20", None)


def sc_session(ctx, t, ep):
    office(ctx)
    couch(ctx, 300, 1150)
    narrator(ctx, 300, 900, 1.05, t, ep.M(t) if t < ep.wt("Ezgi", 22) else 0, look=(0.9, 0))
    talking = ep.wt("Ezgi", 22) <= t < ep.wt("Dedim", 26.4, 26.5)
    ezgi(ctx, 780, 880, 1.05, t, ep.M(t) if talking else 0, look=(-0.9, 0))
    pop_text(ctx, t, ep.wt("ilk", 18.3, 19.0), "1. SEANS", 540, 300, 70, "#7a4ea0")
    if talking:
        bubble(ctx, 700, 450, 620, 180, (760, 620))
        text(ctx, "Neden sence kumar", 700, 435, 44, INK, None)
        text(ctx, "bağımlısın?", 700, 495, 44, INK, None)


def sc_bet(ctx, t, ep):
    bg_burst(ctx, "#2e7d32", "#0b3d1f")
    # roulette-ish wheel
    ctx.save(); ctx.translate(540, 560); ctx.rotate(t * 3)
    for k in range(16):
        ctx.move_to(0, 0); ctx.arc(0, 0, 300, k * math.pi / 8, (k + 1) * math.pi / 8); ctx.close_path()
        ctx.set_source_rgb(*rgb("#b3261e" if k % 2 else "#1b1b1b")); ctx.fill()
    ctx.arc(0, 0, 300, 0, 7); ctx.set_source_rgb(*rgb("#d4a017")); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()
    narrator(ctx, 540, 1150, 1.1, t, ep.M(t), look=(0, -0.8))
    if card(ctx, t, ep.wt("tekte", 26.4, 26.6), 540, 230, 940, 220, "#ffffff"):
        text(ctx, "Tekte bilirsem", 540, 210, 58, INK, None)
        text(ctx, "seans BEDAVA mı?", 540, 280, 58, "#b3261e", None)


def sc_house(ctx, t, ep):
    office(ctx)
    couch(ctx, 300, 1150)
    narrator(ctx, 300, 900, 1.05, t, 0, look=(0.9, 0))
    ezgi(ctx, 780, 880, 1.05, t, ep.M(t), look=(-0.9, 0), smile=0.9)
    t0 = ep.wt("kasa", 33.5, 34.2)
    if t > t0:
        ctx.save(); ctx.translate(780, 400); s_ = back_out((t - t0) / 0.3); ctx.scale(s_, s_)
        rrect(ctx, -300, -90, 600, 180, 30); fs(ctx, "#1b1b1b", 8, "#d4a017")
        text(ctx, "KASA BENİM", 0, 25, 70, "#d4a017", None)
        ctx.restore()


SCENES = [(0, sc_stage), (4.9, sc_think), (13.6, sc_rich), (17.8, sc_session), (26.3, sc_bet),
          (32.9, sc_house)]
frame = make_frame(ep, SCENES, ("Psikoloğa 'kumarcıyım' dedi,", "cevabı efsane oldu!"))
run(ep, frame, sys.argv)
