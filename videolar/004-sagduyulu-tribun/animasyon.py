import sys, math, random
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *

ep = Episode("/home/claude/stok/s1/src.mp4", "/home/claude/stok/s1/tr.json", 58.6,
             fix={"siktir": "s*ktir", "gücü": "Gücü"})


def seat(ctx, x, y, s, col="#ffd23f"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -70, -120, 140, 110, 30); fs(ctx, col, 6)
    rrect(ctx, -75, -20, 150, 45, 18); fs(ctx, col, 6)
    ctx.restore()


def stands(ctx, t, wave=0.0, chant=False):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *rgb("#0d1a3a")); g.add_color_stop_rgb(1, *rgb("#1c2f66"))
    ctx.set_source(g); ctx.paint()
    for k in range(4):  # floodlights
        ctx.set_source_rgba(1, 1, 0.85, 0.12)
        ctx.move_to(150 + k * 260, 0); ctx.line_to(80 + k * 260, 700); ctx.line_to(260 + k * 260, 700); ctx.close_path(); ctx.fill()
    rnd = random.Random(5)
    for row in range(7):
        y = 360 + row * 120
        ctx.set_source_rgb(*rgb("#24366e" if row % 2 else "#1d2c5c")); ctx.rectangle(0, y + 40, W, 120); ctx.fill()
        for i in range(10):
            x = 40 + i * 110 + (row % 2) * 50
            up = math.sin(t * 8 + i + row) * 12 * wave
            col = rnd.choice(["#ffd23f", "#1b2a6b", "#ffd23f", "#ffffff"])
            ctx.set_source_rgb(*rgb(col)); ell(ctx, x, y + 60 + up, 34, 40); ctx.fill()
            ctx.set_source_rgb(*rgb(rnd.choice(["#e9b48f", "#d9a37e", "#f2c29b"]))); ctx.arc(x, y + 10 + up, 24, 0, 7); ctx.fill()
            if chant:
                ctx.set_source_rgb(*rgb("#e9b48f")); ctx.set_line_width(10)
                ctx.move_to(x - 20, y + 30 + up); ctx.line_to(x - 35, y - 25 + up); ctx.stroke()
                ctx.move_to(x + 20, y + 30 + up); ctx.line_to(x + 35, y - 25 + up); ctx.stroke()


def sc_stage(ctx, t, ep):
    bg_stage(ctx)
    narrator(ctx, 540, 860, 1.6, t, ep.M(t))


def sc_news(ctx, t, ep):
    bg_burst(ctx, "#ffd23f", "#1b2a6b")
    narrator(ctx, 540, 1000, 1.25, t, ep.M(t), look=(-0.3, -0.4))
    if card(ctx, t, ep.wt("Geçen", 8), 540, 380, 900, 300, "#ffffff"):
        text(ctx, "SON DAKİKA", 540, 330, 56, "#e8433f", None)
        text(ctx, "Başkan hakeme", 540, 405, 60, INK, None)
        text(ctx, "yumruk attı!", 540, 470, 60, INK, None)


def sc_love(ctx, t, ep):
    stands(ctx, t, wave=0.3)
    narrator(ctx, 540, 1000, 1.25, t, ep.M(t), look=(0.3, -0.3))
    pop_text(ctx, t, ep.wt("futbolu", 13), "FUTBOL AŞIĞI", 540, 260, 70, "#ffd23f")


def sc_seat_taken(ctx, t, ep):
    stands(ctx, t)
    seat(ctx, 700, 1240, 1.3)
    man(ctx, 700, 1000, 1.3, t, ep.M(t) if t > ep.wt("Adam", 24) else 0, look=(-0.8, 0), shirt="#ffd23f",
        hair=None, cap=True, moustache=True, angry=0.7, skin="#d9a37e")
    narrator(ctx, 260, 1050, 1.1, t, ep.M(t) if t < ep.wt("Adam", 24) else 0, look=(0.9, 0))
    # ticket
    ctx.save(); ctx.translate(390, 900); ctx.rotate(-0.25)
    rrect(ctx, -70, -40, 140, 80, 10); fs(ctx, "#ffffff", 5); text(ctx, "BİLET", 0, 15, 30, "#e8433f", None)
    text(ctx, "C-14", 0, 50, 20, INK, None)
    ctx.restore()


def sc_rip(ctx, t, ep):
    stands(ctx, t, wave=0.5)
    t_rip = ep.wt("söktüler", 30.5, 31.5)
    lift = ease((t - t_rip) / 0.6)
    man(ctx, 680, 1050, 1.3, t, ep.M(t), look=(-0.8, 0), shirt="#ffd23f", hair=None, cap=True,
        moustache=True, skin="#d9a37e", smile=0.8 if t > t_rip else 0)
    seat(ctx, 680 + 0, 1260 - 560 * lift, 1.3 + 0.2 * lift)
    narrator(ctx, 250, 1050, 1.1, t, 0, look=(0.9, -0.5 * lift))
    if t > t_rip:
        pop_text(ctx, t, t_rip, "KRAK!", 760, 420, 120, "#ff5a4f")


def sc_walk(ctx, t, ep):
    stands(ctx, t)
    x = 540 + math.sin(t * 3) * 30
    narrator(ctx, x, 980, 1.3, t, ep.M(t), look=(0, 0))
    seat(ctx, x + 10, 1260, 1.1)
    pop_text(ctx, t, ep.wt("teşekkür", 37), "Çok sağ olun!", 540, 330, 80, "#ffd23f")


def sc_chant(ctx, t, ep):
    stands(ctx, t, wave=1.0, chant=True)
    for k, tok in enumerate(["Ambulans", "Ambulans"]):
        t0 = ep.wt(tok, 48 + k * 1.0, 48.2 + k * 1.2)
        pop_text(ctx, t, t0, "AMBULANS!", 540, 300 + k * 160, 110, "#ffffff" if k else "#ff5a4f")
    if t > 51.5:
        ctx.save(); ctx.translate(-200 + (t - 51.5) * 400, 1400)
        rrect(ctx, 0, -160, 380, 160, 20); fs(ctx, "#ffffff", 6)
        ctx.rectangle(150, -130, 80, 25); ctx.set_source_rgb(*rgb("#e8433f")); ctx.fill()
        ctx.rectangle(177, -157, 25, 80); ctx.fill()
        for wx in (70, 310):
            ctx.arc(wx, 0, 35, 0, 7); fs(ctx, "#2b2b2b", 5)
        ctx.restore()


def sc_end(ctx, t, ep):
    bg_stage(ctx)
    narrator(ctx, 540, 860, 1.6, t, ep.M(t), look=(0, 0))
    pop_text(ctx, t, ep.wt("ahlakını", 54), "AHLAKSIZ İLAN EDİLDİ", 540, 260, 64, "#ffd23f")


SCENES = [(0, sc_stage), (8.9, sc_news), (13.0, sc_love), (17.8, sc_seat_taken), (26.9, sc_rip),
          (33.8, sc_walk), (40.8, sc_chant), (54.5, sc_end)]
frame = make_frame(ep, SCENES, ("Stadyumda koltuğunu isteyen", "adama ne yaptılar?"))
run(ep, frame, sys.argv)
