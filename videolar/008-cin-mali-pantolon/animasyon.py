import sys, math, random
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *

ep = Episode("/home/claude/stok/s7/src.mp4", "/home/claude/stok/s7/tr.json", 51.6,
             fix={"rengi": "renk", "Oyuna": "Oyuna", "incesi": "incesi"})


def trousers(ctx, x, y, s, col="#5d6b8a", alpha=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-120, 0); ctx.line_to(120, 0); ctx.line_to(130, 420); ctx.line_to(20, 420); ctx.line_to(0, 120)
    ctx.line_to(-20, 420); ctx.line_to(-130, 420); ctx.close_path()
    r, g, b = rgb(col)
    ctx.set_source_rgba(r, g, b, alpha); ctx.fill_preserve()
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(-120, 0, 240, 30); ctx.set_source_rgba(0.2, 0.2, 0.2, alpha); ctx.fill()
    ctx.restore()


def boxers(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -120, 20, 240, 150, 30); fs(ctx, "#ff6fa8", 5)
    for k in range(6):
        ctx.set_source_rgb(1, 1, 1); ctx.arc(-80 + (k % 3) * 80, 60 + (k // 3) * 60, 14, 0, 7); ctx.fill()
    ctx.restore()


def person_full(ctx, x, y, s, t, m, trans=0.0, look=(0, 0), wide=1.0):
    # legs + trousers (transparent by trans), then body/head
    boxers(ctx, x, y + 210 * s, s)
    trousers(ctx, x, y + 210 * s, s, alpha=1.0 - 0.85 * trans)
    narrator(ctx, x, y, s, t, m, look=look)


def sc_stage(ctx, t, ep):
    bg_stage(ctx)
    narrator(ctx, 540, 860, 1.6, t, ep.M(t))
    pop_text(ctx, t, ep.wt("ucuz", 1.0, 1.4), "UCUZ MAL HASTASI", 540, 300, 76, "#ffd23f")


def sc_shop(ctx, t, ep):
    bg_burst(ctx, "#fff3a0", "#e65100")
    rrect(ctx, 200, 260, 680, 200, 30); fs(ctx, "#e8433f", 8)
    text(ctx, "SADECE 5 TL!", 540, 390, 96, "#ffffff", INK, 10)
    cols = ["#5d6b8a", "#8d6e63", "#2e7d32", "#6a1b9a", "#37474f"]
    for i, c in enumerate(cols):
        sw = math.sin(t * 3 + i) * 0.05
        ctx.save(); ctx.translate(140 + i * 200, 620); ctx.rotate(sw)
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(5); ctx.move_to(0, -40); ctx.line_to(0, 0); ctx.stroke()
        trousers(ctx, 0, 0, 0.6, c)
        ctx.restore()
    pop_text(ctx, t, ep.wt("güzel", 10.5, 11.0), "O KADAR GÜZEL Kİ!", 540, 1350, 70, "#ffffff")


def sc_china(ctx, t, ep):
    bg_flat(ctx, "#b3261e")
    rrect(ctx, 140, 300, 800, 180, 30); fs(ctx, "#ffd23f", 8)
    text(ctx, "MADE IN CHINA", 540, 420, 90, "#b3261e", None)
    narrator(ctx, 540, 1000, 1.3, t, ep.M(t), look=(0, -0.5))


def sc_lights(ctx, t, ep):
    bg_stage(ctx)
    t_on = ep.wt("Işıklar", 17.0, 17.5)
    on = ease((t - t_on) / 0.2) if t > t_on else 0
    if on:
        ctx.set_source_rgba(1, 1, 0.85, 0.35 * on); ctx.move_to(540, 0); ctx.line_to(140, H); ctx.line_to(940, H); ctx.close_path(); ctx.fill()
    person_full(ctx, 540, 640, 1.25, t, ep.M(t), trans=on, look=(0, 0.6 * on), wide=1.0 + 0.3 * on)
    if t > t_on:
        pop_text(ctx, t, t_on, "IŞIKLAR YANDI!", 540, 230, 80, "#ffd23f")
    if t > ep.wt("Şeffafmış", 22.5, 23.4):
        pop_text(ctx, t, ep.wt("Şeffafmış", 22.5, 23.4), "TRANSPARAN!", 540, 360, 90, "#ff6fa8")


def sc_factory(ctx, t, ep):
    bg_flat(ctx, "#cfd8dc", "#90a4ae")
    # conveyor
    rrect(ctx, 0, 1000, W, 60, 10); fs(ctx, "#455a64", 6)
    off = (t * 200) % 300
    for k in range(5):
        x = -150 + k * 300 + off
        ctx.save(); ctx.translate(x, 960); ctx.scale(0.5, 0.5)
        r, g, b = rgb("#90caf9"); ctx.set_source_rgba(r, g, b, 0.25); rrect(ctx, -150, -150, 300, 150, 10); ctx.fill_preserve()
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6); ctx.stroke(); ctx.restore()
    man(ctx, 540, 640, 1.1, t, ep.M(t), look=(-0.4, 0.4), shirt="#1565c0", hair="short", moustache=False, smile=0.8)
    if t > ep.wt("Çin'de", 26.3, 26.5):
        bubble(ctx, 540, 280, 760, 170, (560, 450))
        text(ctx, "Abi bu kumaş oldu, bırak!", 540, 300, 46, INK, None)


def sc_philo(ctx, t, ep):
    bg_burst(ctx, "#ede7f6", "#4527a0")
    # line between existence and nothingness
    ctx.set_source_rgb(*rgb("#ffffff")); ctx.set_line_width(6); ctx.move_to(540, 220); ctx.line_to(540, 900); ctx.stroke()
    text(ctx, "VARLIK", 300, 500, 64, "#ffd23f", INK, 8)
    text(ctx, "YOKLUK", 780, 500, 64, "#90a4ae", INK, 8)
    trousers(ctx, 780, 560, 0.55, alpha=0.15)
    narrator(ctx, 540, 1150, 1.0, t, ep.M(t), look=(0.6, -0.6))


def sc_where(ctx, t, ep):
    bg_flat(ctx, "#fff8e1", "#ffe082")
    narrator(ctx, 300, 950, 1.05, t, ep.M(t), look=(0.8, 0))
    man(ctx, 780, 950, 1.05, t, 0, look=(-0.8, 0), shirt="#d32f2f", hair="short", moustache=True, smile=0.6)
    if t > ep.wt("Var", 42.3, 42.6):
        pop_text(ctx, t, ep.wt("Var", 42.3, 42.6), "VAR!", 780, 420, 90, "#2e7d32")
    if t > ep.wt("Yok", 43.6, 43.9):
        pop_text(ctx, t, ep.wt("Yok", 43.6, 43.9), "...YOK.", 780, 560, 90, "#b3261e")


def sc_end(ctx, t, ep):
    bg_stage(ctx)
    person_full(ctx, 540, 640, 1.25, t, ep.M(t), trans=1.0, look=(0, 0))
    pop_text(ctx, t, ep.wt("ilk", 47.5, 48.5), "TÜRKİYE'DE İLK!", 540, 250, 86, "#ffd23f")


SCENES = [(0, sc_stage), (4.4, sc_shop), (14.3, sc_china), (16.6, sc_lights), (26.2, sc_factory),
          (35.8, sc_philo), (40.9, sc_where), (46.5, sc_end)]
frame = make_frame(ep, SCENES, ("5 liralık Çin malı pantolonla", "sahneye çıkarsan ne olur?"))
run(ep, frame, sys.argv)
