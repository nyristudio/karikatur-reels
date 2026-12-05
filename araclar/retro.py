"""Retro sıcak stil (referans: @cizgiseleniste). Sıcak, soluk palet; dokulu arka planlar;
tam boy, abartılı karakterler; şakayı taşıyan nesneler. motor.py ile birlikte kullanılır."""
import math
import cairo
from toon import *
import toon

PAL = {
    "paper": "#efe2c6", "cream": "#f6ecd6", "ink": "#2b2420", "sky": "#e9c99a", "sky2": "#f3dcb4",
    "road": "#8e877c", "road2": "#a39b8e", "grass": "#a7a265", "tree": "#7c8f52", "wall": "#d9c29a",
    "wall2": "#cfae7d", "red": "#c8553d", "mustard": "#d9a441", "teal": "#4f8a8b", "navy": "#33415c",
    "neon": "#d7e04a", "skin": "#e8b48c", "skin2": "#d9976b",
}


def hatch(ctx, x, y, w, h, alpha=0.07, step=14, seed=0):
    """Eski baskı dokusu: hafif çapraz tarama."""
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    ctx.set_source_rgba(0.2, 0.13, 0.08, alpha); ctx.set_line_width(2)
    for k in range(-int(h), int(w), step):
        ctx.move_to(x + k, y + h); ctx.line_to(x + k + h * 0.6, y); ctx.stroke()
    ctx.restore()


def vignette(ctx):
    g = cairo.RadialGradient(540, 900, 300, 540, 900, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.25, 0.12, 0.04, 0.45)
    ctx.set_source(g); ctx.paint()


def sky_bg(ctx, night=0.0):
    g = cairo.LinearGradient(0, 0, 0, 1100)
    day = (rgb(PAL["sky2"]), rgb(PAL["sky"]))
    nite = ((0.16, 0.2, 0.33), (0.29, 0.31, 0.45))
    c0 = [day[0][i] * (1 - night) + nite[0][i] * night for i in range(3)]
    c1 = [day[1][i] * (1 - night) + nite[1][i] * night for i in range(3)]
    g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *c1); ctx.set_source(g); ctx.rectangle(0, 0, W, 1100); ctx.fill()


def road_scene(ctx, t, night=0.0, sign=None):
    sky_bg(ctx, night)
    # güneş / ay
    if night < 0.5:
        ell(ctx, 860, 230, 70, 70); ctx.set_source_rgba(1, 0.93, 0.7, 1 - night * 2); ctx.fill()
    else:
        ell(ctx, 860, 230, 60, 60); ctx.set_source_rgba(0.96, 0.95, 0.85, night * 2 - 1); ctx.fill()
        for i in range(12):
            ctx.set_source_rgba(1, 1, 0.9, (night * 2 - 1) * (0.5 + 0.5 * math.sin(t * 3 + i)))
            ell(ctx, (i * 173) % W, 80 + (i * 97) % 500, 4, 4); ctx.fill()
    # selviler ve direkler
    for i, x in enumerate((70, 200, 980)):
        ctx.move_to(x, 1000); ctx.curve_to(x - 40, 820, x - 10, 640, x, 560 + (i % 2) * 40)
        ctx.curve_to(x + 10, 640, x + 40, 820, x, 1000); fs(ctx, PAL["tree"], 4)
    for x in (380, 760):
        ctx.rectangle(x - 8, 520, 16, 500); fs(ctx, "#6b5a49", 3)
        ctx.rectangle(x - 60, 540, 120, 10); fs(ctx, "#6b5a49", 3)
    ctx.set_source_rgba(0.2, 0.16, 0.12, 0.6); ctx.set_line_width(2)
    ctx.move_to(0, 560); ctx.curve_to(200, 600, 300, 600, 380, 545); ctx.curve_to(520, 600, 650, 600, 760, 545)
    ctx.curve_to(880, 600, 980, 600, W, 560); ctx.stroke()
    if sign:
        rrect(ctx, 470, 560, 240, 90, 10); fs(ctx, "#2f5f9e", 5)
        text(ctx, sign, 590, 618, 36, "#ffffff", None)
        ctx.rectangle(582, 650, 16, 360); fs(ctx, "#7d7d7d", 4)
    # zemin
    ctx.rectangle(0, 1000, W, 920); ctx.set_source_rgb(*rgb(PAL["road"])); ctx.fill()
    if night > 0:
        ctx.rectangle(0, 1000, W, 920); ctx.set_source_rgba(0.1, 0.12, 0.25, 0.45 * night); ctx.fill()
    ctx.rectangle(0, 1000, W, 40); ctx.set_source_rgb(*rgb(PAL["grass"])); ctx.fill()
    for k in range(5):
        ctx.rectangle(60 + k * 240, 1420, 140, 18); ctx.set_source_rgba(0.95, 0.92, 0.82, 0.8); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def studio_bg(ctx):
    """Konuşanlar benzeri sahne: koyu kırmızı perde, sıcak spot."""
    ctx.set_source_rgb(*rgb("#4a1f1c")); ctx.paint()
    for k in range(0, W, 90):
        ctx.rectangle(k, 0, 45, 1300); ctx.set_source_rgba(0.45, 0.12, 0.1, 0.55); ctx.fill()
    g = cairo.RadialGradient(540, 700, 50, 540, 700, 700)
    g.add_color_stop_rgba(0, 1, 0.85, 0.6, 0.45); g.add_color_stop_rgba(1, 1, 0.85, 0.6, 0)
    ctx.set_source(g); ctx.paint()
    ctx.rectangle(0, 1300, W, 620); ctx.set_source_rgb(*rgb("#5c3a2a")); ctx.fill()
    for k in range(0, W, 160):
        ctx.rectangle(k, 1300, 4, 620); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def room_bg(ctx, t):
    """Türk evi: duvar kâğıdı, saat, tablo, kilim."""
    ctx.set_source_rgb(*rgb(PAL["wall"])); ctx.paint()
    for y in range(40, 1250, 110):
        for x in range(40 + (y // 110 % 2) * 60, W, 120):
            ell(ctx, x, y, 8, 12); ctx.set_source_rgba(0.6, 0.4, 0.25, 0.25); ctx.fill()
    rrect(ctx, 90, 260, 300, 210, 8); fs(ctx, "#8a5a2b", 10)
    ctx.move_to(110, 450); ctx.line_to(200, 330); ctx.line_to(260, 400); ctx.line_to(310, 350); ctx.line_to(370, 450)
    ctx.close_path(); fs(ctx, PAL["teal"], 3)
    clock(ctx, 860, 300, 80, (t / 60) % 12, (t * 2) % 60)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#a8553e")); ctx.fill()
    for k in range(6):
        ctx.rectangle(0, 1290 + k * 90, W, 20); ctx.set_source_rgba(0.95, 0.8, 0.5, 0.35); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def legs(ctx, x, y, s, pants="#3c3a3f", shoes="#2b2420", walk=0.0, stance=1.0):
    """Gövdenin altına bacak + ayakkabı; y = bel (gövde çizgisinin altı)."""
    for sg in (-1, 1):
        sw = math.sin(walk + (0 if sg < 0 else math.pi)) * 18
        ctx.save(); ctx.translate(x + sg * 52 * s * stance + sw * s, y); ctx.scale(s, s)
        rrect(ctx, -38, 0, 76, 250, 26); fs(ctx, pants, 6)
        ell(ctx, sg * 16, 258, 62, 28); fs(ctx, shoes, 5)
        ctx.restore()


def person(ctx, x, y, s, t, m, look=(0, 0), shirt="#4f8a8b", pants="#3c3a3f", skin=None, walk=0.0, **hk):
    """Tam boy kişi: y = boyun. body() gövdesi + bacaklar + kafa."""
    skin = skin or PAL["skin"]
    legs(ctx, x, y + 300 * s, s, pants, walk=walk)
    body(ctx, x, y + 70 * s, s, shirt)
    head(ctx, x, y - 30 * s, s, skin, m, look, **hk)


def arm(ctx, x0, y0, x1, y1, s, sleeve="#4f8a8b", skin=None, lw=46):
    """Omuzdan ele düz kol (kıvrımlı); el yuvarlak."""
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    mx, my = (x0 + x1) / 2 + 20 * s, (y0 + y1) / 2 + 30 * s
    ctx.move_to(x0, y0); ctx.curve_to(mx, my, mx, my, x1, y1)
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width((lw + 10) * s); ctx.stroke()
    ctx.move_to(x0, y0); ctx.curve_to(mx, my, mx, my, x1, y1)
    ctx.set_source_rgb(*rgb(sleeve)); ctx.set_line_width(lw * s); ctx.stroke()
    ell(ctx, x1, y1, 26 * s, 26 * s); fs(ctx, skin or PAL["skin"], 5)
    ctx.restore()


def police(ctx, x, y, s, t, m, look=(0, 0), angry=0.0, smile=0.0, tablet=True, writing=False, point=0.0):
    """Trafik polisi: fosforlu yelek + POLİS yazısı, şapka, tablet."""
    legs(ctx, x, y + 300 * s, s, "#2c3446", walk=0.0)
    body(ctx, x, y + 70 * s, s, PAL["neon"])
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    for k in (90, 170):   # yansıtıcı şerit
        ctx.rectangle(-132, k, 264, 18); ctx.set_source_rgba(0.85, 0.85, 0.85, 0.95); ctx.fill()
    text(ctx, "POLİS", 0, 75, 38, "#2c3446", None)
    ctx.restore()
    head(ctx, x, y - 30 * s, s, PAL["skin2"], m, look, moustache=True, angry=angry, smile=smile)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)   # şapka
    ctx.move_to(-105, -55); ctx.curve_to(-110, -150, 110, -150, 105, -55); ctx.close_path(); fs(ctx, "#f2f2ee", 6)
    rrect(ctx, -112, -70, 224, 30, 10); fs(ctx, "#2c3446", 5)
    ell(ctx, 0, -110, 16, 16); fs(ctx, PAL["mustard"], 3)
    ctx.restore()
    if tablet:
        ctx.save(); ctx.translate(x - 70 * s, y + 170 * s); ctx.rotate(-0.25); ctx.scale(s, s)
        rrect(ctx, -70, -95, 140, 190, 14); fs(ctx, "#1f1f22", 5)
        rrect(ctx, -58, -82, 116, 164, 6); fs(ctx, "#cfe3e8", 3)
        ctx.restore()
        if writing:
            wx = x - 70 * s + 30 * s * math.sin(t * 14); wy = y + 160 * s + 20 * s * math.sin(t * 9)
            arm(ctx, x + 110 * s, y + 90 * s, wx + 10 * s, wy, s, PAL["neon"], PAL["skin2"])
            ctx.save(); ctx.translate(wx + 10 * s, wy); ctx.rotate(0.6)
            rrect(ctx, -5 * s, -60 * s, 10 * s, 60 * s, 4 * s); fs(ctx, "#2b2b2b", 3); ctx.restore()
    if point > 0:
        a = -0.4 * point
        arm(ctx, x + 120 * s, y + 90 * s, x + (190 + 60 * point) * s, y + (40 - 90 * point) * s, s, PAL["neon"], PAL["skin2"])


def biker(ctx, x, y, s, t, m, look=(0, 0), angry=0.0, smile=0.0, wide=1.0, sweat=False, helmet_up=True, bare_knee=False):
    """Motorcu: siyah mont, kask (vizör açık), dizlikli pantolon."""
    legs(ctx, x, y + 300 * s, s, "#2a2d36", shoes="#1b1b1b")
    if bare_knee:
        for sg in (-1, 1):
            ell(ctx, x + sg * 52 * s, y + 420 * s, 30 * s, 26 * s); fs(ctx, PAL["skin"], 4)
    body(ctx, x, y + 70 * s, s, "#26282e")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.set_source_rgb(*rgb(PAL["red"])); ctx.rectangle(-132, 60, 264, 20); ctx.fill()
    ctx.restore()
    head(ctx, x, y - 30 * s, s, PAL["skin"], m, look, angry=angry, smile=smile, wide=wide)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)   # kask (yüz açık)
    ctx.move_to(-122, 60); ctx.curve_to(-140, -170, 140, -170, 122, 60)
    ctx.line_to(100, 60); ctx.curve_to(110, -110, -110, -110, -100, 60); ctx.close_path(); fs(ctx, PAL["red"], 6)
    if helmet_up:
        ctx.move_to(-105, -60); ctx.curve_to(-60, -150, 60, -150, 105, -60); ctx.curve_to(60, -110, -60, -110, -105, -60)
        ctx.set_source_rgba(0.2, 0.25, 0.3, 0.85); ctx.fill()
    ctx.restore()
    if sweat:
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1
            ctx.set_source_rgba(0.5, 0.8, 1, 1 - ph)
            ell(ctx, x + 125 * s, y - 90 * s + ph * 120 * s + k * 10, 10 * s, 16 * s); ctx.fill()


def motorcycle(ctx, x, y, s, t, shake=0.0, smoke=0.0, col="#4c9a3a"):
    """Yandan spor motosiklet; y = tekerlek altı."""
    dx = shake * math.sin(t * 40) * 4
    ctx.save(); ctx.translate(x + dx, y); ctx.scale(s, s)
    for wx in (-230, 230):
        ell(ctx, wx, -110, 110, 110); fs(ctx, "#222222", 8); ell(ctx, wx, -110, 55, 55); fs(ctx, "#9a9a9a", 5)
    ctx.move_to(-260, -170); ctx.line_to(-120, -300); ctx.line_to(120, -330); ctx.line_to(260, -250)
    ctx.line_to(200, -160); ctx.line_to(-60, -150); ctx.close_path(); fs(ctx, col, 7)
    rrect(ctx, -170, -340, 200, 40, 16); fs(ctx, "#1f1f1f", 5)   # sele
    ctx.move_to(170, -260); ctx.line_to(250, -420); ctx.set_line_width(14); ctx.set_source_rgb(*rgb(INK)); ctx.stroke()
    rrect(ctx, 210, -440, 110, 26, 10); fs(ctx, "#1f1f1f", 4)   # gidon
    rrect(ctx, -330, -210, 150, 44, 18); fs(ctx, "#b0b0b0", 5)  # egzoz
    ctx.restore()
    if smoke > 0:
        for k in range(5):
            ph = (t * 1.3 + k / 5) % 1
            ctx.set_source_rgba(0.6, 0.58, 0.55, 0.6 * smoke * (1 - ph))
            ell(ctx, x - 340 * s - ph * 160 * s, y - 190 * s - ph * 120 * s, (30 + 50 * ph) * s, (26 + 40 * ph) * s); ctx.fill()


def ticket(ctx, x, y, s, t, t0, lines, amount=None, t_amount=None):
    """Trafik idari para cezası makbuzu; satırlar zamanla yazılır."""
    u = back_out(min(1, max(0, (t - t0) / 0.3)))
    ctx.save(); ctx.translate(x, y); ctx.scale(s * u, s * u); ctx.rotate(-0.04)
    rrect(ctx, -260, -330, 520, 660, 10); fs(ctx, PAL["cream"], 6)
    ctx.rectangle(-260, -330, 520, 90); ctx.set_source_rgb(*rgb(PAL["red"])); ctx.fill()
    text(ctx, "TRAFİK İDARİ", 0, -290, 30, "#ffffff", None)
    text(ctx, "PARA CEZASI", 0, -252, 30, "#ffffff", None)
    for i, (lab, val, tv) in enumerate(lines):
        yy = -170 + i * 110
        text(ctx, lab, -230, yy, 24, "#7a6a55", None, center=False, bold=False)
        ctx.set_source_rgba(0.4, 0.35, 0.3, 0.6); ctx.rectangle(-230, yy + 52, 460, 3); ctx.fill()
        if t >= tv:
            k = min(1, (t - tv) / 0.5)
            text(ctx, val[:max(1, int(len(val) * k))], -230, yy + 44, 36, "#2a4d8f", None, center=False)
    if amount and t >= t_amount:
        text(ctx, amount, 0, 270, 76, PAL["red"], None)
    ctx.restore()


def phone_photo(ctx, x, y, s, t, t0, draw_fn):
    u = back_out(min(1, max(0, (t - t0) / 0.3)))
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * u, s * u); ctx.rotate(0.06)
    rrect(ctx, -170, -320, 340, 640, 40); fs(ctx, "#1c1c1e", 8)
    ctx.save(); rrect(ctx, -150, -290, 300, 580, 20); ctx.clip()
    ctx.set_source_rgb(*rgb(PAL["sky2"])); ctx.paint(); draw_fn(ctx)
    ctx.restore(); ctx.restore()
