"""Small cartoon toolkit (pycairo) for story-clip reels."""
import math
import cairo

W, H = 1080, 1920

# "Canlılık" saati (ClaudeAnimationBase ilkeleri, MIT): motor her karede NOW'u ayarlar.
# Nefes alma (idle) ve titreyen el çizimi çizgisi (boil, saniyede 12 kez) buradan beslenir.
NOW = 0.0
BOIL_HZ = 12


def boil(seed=0):
    """Saniyede 12 kez değişen, -1..1 arası kararlı sahte rastgele sayı."""
    k = int(NOW * BOIL_HZ) * 7919 + seed * 104729
    return ((k * 2654435761) % 1000) / 500.0 - 1.0


def breath(x):
    """Karakterin konumuna göre fazı kaymış hafif nefes (ikizlenmeyi önler)."""
    return math.sin(NOW * 2 * math.pi * 0.45 + x * 0.013)
INK = "#231a17"


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def ease(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)


def back_out(x):
    x = min(1, max(0, x)); c = 1.9
    return max(0.01, 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2)


def fs(ctx, fill, lw=6, stroke=INK):
    lw = lw * (1 + 0.12 * boil(int(lw * 10)))   # el çizimi kalınlık titreşimi
    ctx.set_source_rgb(*rgb(fill)); ctx.fill_preserve()
    ctx.set_source_rgb(*rgb(stroke)); ctx.set_line_width(lw); ctx.stroke()


def ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(max(rx, 0.01), max(ry, 0.01)); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def text(ctx, s, x, y, size, color="#ffffff", stroke="#000000", lw=10, center=True, bold=True):
    ctx.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    ex = ctx.text_extents(s)
    if center:
        x -= ex.x_advance / 2
    ctx.move_to(x, y); ctx.text_path(s)
    if stroke:
        ctx.set_source_rgb(*rgb(stroke)); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgb(*rgb(color)); ctx.fill()
    return ex.x_advance


# ------------------------------------------------------------------ faces / people
def eyes(ctx, y, gap, r, look=(0, 0), closed=False, angry=0.0, sleepy=0.0, wide=1.0):
    for sg in (-1, 1):
        ex = sg * gap
        if closed:
            ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(5)
            ctx.move_to(ex - r, y); ctx.curve_to(ex - r / 2, y + r * 0.6, ex + r / 2, y + r * 0.6, ex + r, y); ctx.stroke()
            continue
        ell(ctx, ex, y, r * wide, r * 1.15 * wide); fs(ctx, "#ffffff", 4)
        ell(ctx, ex + look[0] * r * 0.4, y + look[1] * r * 0.4, r * 0.45, r * 0.55); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
        if sleepy > 0:
            ctx.save(); ell(ctx, ex, y, r * wide + 1, r * 1.15 * wide + 1); ctx.clip()
            ctx.rectangle(ex - r * 2, y - r * 2, r * 4, r * 2 * sleepy + r * 0.3); ctx.set_source_rgb(*rgb("#e9b48f")); ctx.fill(); ctx.restore()
        if angry:
            ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(7)
            ctx.move_to(ex - sg * r * 1.1, y - r * 1.5); ctx.line_to(ex + sg * r * 0.9, y - r * 1.5 + angry * r * 0.8); ctx.stroke()
        else:
            ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6)
            ctx.move_to(ex - r, y - r * 1.6); ctx.curve_to(ex - r / 3, y - r * 2, ex + r / 3, y - r * 2, ex + r, y - r * 1.6); ctx.stroke()


def mouth(ctx, x, y, w, m, smile=0.0):
    if m > 0.1:
        ell(ctx, x, y + 6 * m, w * (0.55 + 0.25 * m), 6 + 22 * m); fs(ctx, "#5b1f2a", 4)
        ell(ctx, x, y + 14 * m + 6, w * 0.3, 3 + 6 * m); ctx.set_source_rgb(*rgb("#ef8a9a")); ctx.fill()
    else:
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(5)
        ctx.move_to(x - w * 0.6, y); ctx.curve_to(x - w * 0.2, y + 14 * smile + 2, x + w * 0.2, y + 14 * smile + 2, x + w * 0.6, y); ctx.stroke()


def head(ctx, x, y, s, skin="#f2c29b", m=0.0, look=(0, 0), closed=False, angry=0.0, sleepy=0.0,
         hair=None, cap=False, scarf=None, moustache=False, beard=False, blush=False, smile=0.0, wide=1.0, tilt=0.0):
    b = breath(x)
    ctx.save(); ctx.translate(x, y - 3 * s * b); ctx.scale(s, s); ctx.rotate(tilt + 0.012 * b)
    if scarf:
        ell(ctx, 0, 10, 118, 128); fs(ctx, scarf, 6)
    # ears
    if not scarf:
        for sg in (-1, 1):
            ell(ctx, sg * 92, 8, 18, 26); fs(ctx, skin, 5)
    ell(ctx, 0, 0, 92, 100); fs(ctx, skin, 6)
    if hair == "short":
        ctx.move_to(-92, -10); ctx.curve_to(-100, -138, 100, -138, 92, -10)
        ctx.curve_to(60, -55, -40, -70, -92, -10); fs(ctx, "#3a2a22", 5)
    if hair == "bald":
        ctx.set_source_rgba(1, 1, 1, 0.35); ell(ctx, -30, -60, 22, 12); ctx.fill()
        for sg in (-1, 1):
            ell(ctx, sg * 82, -15, 16, 30); ctx.set_source_rgb(*rgb("#5a4a44")); ctx.fill()
    if cap:
        ctx.move_to(-96, -30); ctx.curve_to(-96, -125, 96, -125, 96, -30); ctx.close_path(); fs(ctx, "#5d6b3a", 6)
        ell(ctx, 0, -32, 112, 18); fs(ctx, "#4b5730", 6)
        ctx.set_source_rgb(*rgb("#e3c34a")); ctx.arc(0, -78, 10, 0, 2 * math.pi); ctx.fill()
    if scarf:
        ctx.move_to(-95, -20); ctx.curve_to(-95, -120, 95, -120, 95, -20)
        ctx.curve_to(60, -70, -60, -70, -95, -20); fs(ctx, scarf, 5)
    eyes(ctx, 0, 34, 17, look, closed, angry, sleepy, wide)
    # nose
    ctx.set_source_rgb(*rgb("#d99a78")); ell(ctx, 0, 28, 13, 11); ctx.fill()
    if blush:
        ctx.set_source_rgba(*rgb("#ff7a7a"), 0.35)
        ell(ctx, -55, 40, 18, 10); ctx.fill(); ell(ctx, 55, 40, 18, 10); ctx.fill()
    if beard:
        ctx.move_to(-80, 20); ctx.curve_to(-80, 120, 80, 120, 80, 20); ctx.curve_to(50, 60, -50, 60, -80, 20)
        ctx.set_source_rgb(*rgb("#3a2a22")); ctx.fill()
    if moustache:
        ctx.move_to(-38, 48); ctx.curve_to(-20, 34, -4, 38, 0, 44); ctx.curve_to(4, 38, 20, 34, 38, 48)
        ctx.curve_to(20, 56, 4, 52, 0, 50); ctx.curve_to(-4, 52, -20, 56, -38, 48); ctx.set_source_rgb(*rgb("#3a2a22")); ctx.fill()
    mouth(ctx, 0, 62, 30, m, smile)
    ctx.restore()


def body(ctx, x, y, s, shirt, stripes=None, arm_up=0.0, phone_side=0, phone_col="#2f3640"):
    """Upper body; y = neck. phone_side: -1 left hand holds phone to ear, 1 right"""
    b = breath(x)
    ctx.save(); ctx.translate(x, y + 260 * s); ctx.scale(s * (1 - 0.006 * b), s * (1 + 0.014 * b)); ctx.translate(0, -260)
    ctx.move_to(-130, 260); ctx.curve_to(-140, 40, -90, 0, 0, 0); ctx.curve_to(90, 0, 140, 40, 130, 260); ctx.close_path()
    fs(ctx, shirt, 6)
    if stripes:
        ctx.save(); ctx.move_to(-130, 260); ctx.curve_to(-140, 40, -90, 0, 0, 0); ctx.curve_to(90, 0, 140, 40, 130, 260); ctx.close_path(); ctx.clip()
        ctx.set_source_rgb(*rgb(stripes))
        for k in range(-160, 160, 44):
            ctx.rectangle(k, 0, 18, 270); ctx.fill()
        ctx.restore()
    ctx.restore()


def phone_hand(ctx, x, y, s, side=1, col="#2f3640", skin="#f2c29b"):
    """small flip phone held at ear; (x,y) = ear position"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * side, s)
    ctx.save(); ctx.rotate(0.25)
    rrect(ctx, -8, -40, 46, 92, 10); fs(ctx, col, 5)
    ctx.set_source_rgb(*rgb("#9fd3ff")); ctx.rectangle(0, -28, 30, 30); ctx.fill()
    ctx.restore()
    ell(ctx, 18, 50, 30, 26); fs(ctx, skin, 5)
    ctx.restore()


def zz(ctx, x, y, t):
    for k in range(3):
        ph = (t * 0.8 + k / 3) % 1
        a = 1 - ph
        ctx.set_source_rgba(1, 1, 1, a)
        text(ctx, "Z", x + 30 * ph + k * 6, y - 120 * ph, 40 + 20 * k * 0.5, "#ffffff", None)


def clock(ctx, x, y, r, hh, mm, color="#fdf6e3"):
    ctx.arc(x, y, r, 0, 2 * math.pi); fs(ctx, color, 7)
    for k in range(12):
        a = k * math.pi / 6
        ctx.set_source_rgb(*rgb(INK)); ctx.arc(x + math.sin(a) * r * 0.8, y - math.cos(a) * r * 0.8, 4, 0, 2 * math.pi); ctx.fill()
    ah = (hh % 12 + mm / 60) * math.pi / 6; am = mm * math.pi / 30
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_width(10); ctx.move_to(x, y); ctx.line_to(x + math.sin(ah) * r * 0.5, y - math.cos(ah) * r * 0.5); ctx.stroke()
    ctx.set_line_width(6); ctx.move_to(x, y); ctx.line_to(x + math.sin(am) * r * 0.75, y - math.cos(am) * r * 0.75); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)


def orange(ctx, x, y, r):
    ctx.arc(x, y, r, 0, 2 * math.pi); fs(ctx, "#ff9a1f", 4)
    ctx.set_source_rgba(1, 1, 1, 0.45); ell(ctx, x - r * 0.35, y - r * 0.35, r * 0.25, r * 0.18); ctx.fill()
    ctx.set_source_rgb(*rgb("#3d8b3d")); ell(ctx, x + r * 0.3, y - r * 0.9, r * 0.35, r * 0.18); ctx.fill()


def truck(ctx, x, y, s, t=0.0, load=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    bob = math.sin(t * 18) * 3
    ctx.translate(0, bob)
    # bed
    rrect(ctx, -330, -230, 440, 190, 12); fs(ctx, "#2f6fb0", 7)
    if load > 0:
        import random
        rnd = random.Random(4)
        for k in range(int(60 * load)):
            ox = rnd.uniform(-310, 90); oy = rnd.uniform(-330, -225)
            orange(ctx, ox, oy, 26)
    # cab
    ctx.move_to(110, -40); ctx.line_to(110, -230); ctx.line_to(230, -230); ctx.line_to(300, -140); ctx.line_to(300, -40); ctx.close_path()
    fs(ctx, "#e04a3a", 7)
    ctx.move_to(130, -210); ctx.line_to(220, -210); ctx.line_to(270, -145); ctx.line_to(130, -145); ctx.close_path(); fs(ctx, "#bfe6ff", 5)
    ctx.rectangle(-340, -50, 650, 22); fs(ctx, "#555555", 5)
    for wx in (-240, 0, 210):
        ctx.arc(wx, -20, 48, 0, 2 * math.pi); fs(ctx, "#2b2b2b", 6)
        ctx.arc(wx, -20, 18, 0, 2 * math.pi); fs(ctx, "#bbbbbb", 4)
    ctx.set_source_rgb(*rgb("#fff3a0")); ell(ctx, 300, -80, 10, 16); ctx.fill()
    ctx.restore()


def bubble(ctx, x, y, w, h, tail_to=None, fill="#ffffff"):
    rrect(ctx, x - w / 2, y - h / 2, w, h, 40)
    fs(ctx, fill, 6)
    if tail_to:
        tx, ty = tail_to
        for k, r in enumerate((22, 14, 8)):
            u = (k + 1) / 4
            ctx.arc(x + (tx - x) * u, y + h / 2 * (1 - u) + (ty - y) * u, r, 0, 2 * math.pi); fs(ctx, fill, 5)


def caption_chunks(words, max_words=4, max_dur=1.6):
    """words: list (start,end,word). -> list of (start,end,[(start,end,word)])"""
    chunks, cur = [], []
    for w in words:
        if cur and (len(cur) >= max_words or w[1] - cur[0][0] > max_dur or cur[-1][2].strip()[-1:] in ".?!,"):
            chunks.append(cur); cur = []
        cur.append(w)
    if cur:
        chunks.append(cur)
    out = []
    for i, c in enumerate(chunks):
        st = c[0][0]; en = c[-1][1]
        nxt = chunks[i + 1][0][0] if i + 1 < len(chunks) else en + 0.6
        out.append((st, min(nxt, en + 0.5), c))
    return out


def karaoke(ctx, t, chunk, y, size=66, hi="#ffd23f"):
    st, en, words = chunk
    ctx.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    toks = [w[2].strip() for w in words]
    # wrap into lines of max 900px
    lines, cur = [], []
    for i, tok in enumerate(toks):
        trial = " ".join(toks[j] for j in cur + [i])
        if cur and ctx.text_extents(trial).x_advance > 900:
            lines.append(cur); cur = [i]
        else:
            cur.append(i)
    lines.append(cur)
    pop = back_out((t - st) / 0.15)
    sp = ctx.text_extents(" ").x_advance + 18
    for li, idxs in enumerate(lines):
        widths = [ctx.text_extents(toks[i]).x_advance for i in idxs]
        total = sum(widths) + sp * (len(idxs) - 1)
        x = (W - total) / 2
        yy = y + li * (size + 18) - (len(lines) - 1) * (size + 18) / 2
        for i, wd in zip(idxs, widths):
            active = words[i][0] <= t < (words[i + 1][0] if i + 1 < len(words) else en)
            col = hi if active else "#ffffff"
            ctx.save()
            sc = (1.12 if active else 1.0) * (0.85 + 0.15 * pop)
            ctx.translate(x + wd / 2, yy - size * 0.35); ctx.scale(sc, sc); ctx.translate(-(x + wd / 2), -(yy - size * 0.35))
            ctx.move_to(x, yy); ctx.text_path(toks[i])
            ctx.set_source_rgb(0, 0, 0); ctx.set_line_width(13); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
            ctx.set_source_rgb(*rgb(col)); ctx.fill()
            ctx.restore()
            x += wd + sp
