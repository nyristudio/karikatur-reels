import sys, math
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *

ep = Episode("/home/claude/aday3/D1/src_cut.mp4", "/home/claude/aday3/D1/tr_cut.json", 25.9, {})
HOOK = ("1 haftalık sevgilisi", "kahvaltıya çağırdı… kapıyı açtı!")
T = ep.wt

# H = sunucu (soru, "nikâh memuru yok bir tek", "kapıyı bir açar nanana"), G = anlatan genç
H_IV = [(0.0, 2.6), (16.85, 18.42), (22.6, 25.9)]


def is_h(t):
    return any(a <= t <= b for a, b in H_IV)


def MG(t):
    return 0.0 if is_h(t) else ep.M(t)


def MH(t):
    return ep.M(t) if is_h(t) else 0.0


SKG = "#f0c4a0"


def guy(ctx, x, y, s, t, m, look=(0, 0), wide=1.0, smile=0.3, sweat=False, flowers=False):
    body(ctx, x, y + 70 * s, s, "#26345a")
    head(ctx, x, y - 30 * s, s, SKG, m, look, hair="short", moustache=False, wide=wide, smile=smile)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.move_to(-92, -30); ctx.curve_to(-80, -130, 90, -135, 95, -30); ctx.curve_to(50, -85, -40, -80, -92, -30)
    fs(ctx, "#4a3426", 5)
    ctx.set_line_width(6); ctx.set_source_rgb(*rgb("#8a8f98"))
    for sg in (-1, 1):
        ctx.arc(sg * 38, -12, 30, 0, 2 * math.pi); ctx.stroke()
    ctx.move_to(-8, -12); ctx.line_to(8, -12); ctx.stroke()
    ctx.restore()
    if sweat:
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1
            ctx.set_source_rgba(0.5, 0.8, 1, 1 - ph)
            ell(ctx, x + 105 * s, y - 90 * s + ph * 120 * s + k * 10, 10 * s, 16 * s); ctx.fill()
    if flowers:
        ctx.save(); ctx.translate(x + 150 * s, y + 40 * s); ctx.scale(s, s)
        ctx.set_source_rgb(*rgb("#2e8b57")); ctx.set_line_width(8)
        for a in (-0.3, 0, 0.3):
            ctx.move_to(0, 60); ctx.line_to(math.sin(a) * 80, -40); ctx.stroke()
        for a, c in ((-0.3, "#e84393"), (0, "#fdcb6e"), (0.3, "#e17055")):
            ell(ctx, math.sin(a) * 80, -50, 26, 26); fs(ctx, c, 4)
        ctx.restore()


def host(ctx, x, y, s, t, m, look=(0, 0), smile=0.7):
    body(ctx, x, y + 70 * s, s, "#f4f4f4")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.move_to(-12, 0); ctx.line_to(12, 0); ctx.line_to(20, 170); ctx.line_to(0, 195); ctx.line_to(-20, 170); ctx.close_path()
    ctx.set_source_rgb(*rgb("#111111")); ctx.fill()
    ctx.restore()
    head(ctx, x, y - 30 * s, s, "#e2a97f", m, look, beard=True, smile=smile)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.set_source_rgb(*rgb("#1a1310"))
    for k in range(8):
        a = math.pi * (1.08 + k * 0.12)
        ell(ctx, math.cos(a) * 80, math.sin(a) * 90 - 16, 30, 30); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(x + 120 * s, y + 10 * s); ctx.scale(s, s); ctx.rotate(-0.35)
    rrect(ctx, -12, -10, 24, 110, 8); fs(ctx, "#222222", 4); ell(ctx, 0, -20, 24, 28); fs(ctx, "#555555", 4)
    ctx.restore()


def scarf_woman(ctx, x, y, s, t, col="#8e44ad", smile=0.8, wave=False):
    """Başörtülü teyze/anne."""
    ell(ctx, x, y - 30 * s, 118 * s, 135 * s); fs(ctx, col, 6)
    body(ctx, x, y + 70 * s, s, col)
    head(ctx, x, y - 20 * s, s * 0.86, "#efc39f", 0.0, (0, 0.1), smile=smile, blush=True)
    if wave:
        ctx.save(); ctx.translate(x + 150 * s, y - 40 * s); ctx.rotate(math.sin(t * 9) * 0.4)
        rrect(ctx, -26 * s, -40 * s, 52 * s, 70 * s, 18 * s); fs(ctx, "#efc39f", 5); ctx.restore()


def table(ctx, y, full=1.0):
    rrect(ctx, 40, y, 1000, 60, 14); fs(ctx, "#d35400", 6)
    items = [(140, "#f1c40f"), (260, "#e74c3c"), (380, "#27ae60"), (500, "#ecf0f1"), (620, "#e67e22"),
             (740, "#c0392b"), (860, "#f39c12"), (960, "#8e44ad")]
    for i, (x, c) in enumerate(items[:int(len(items) * full)]):
        ell(ctx, x, y - 10, 52, 22); fs(ctx, "#ffffff", 4)
        ell(ctx, x, y - 16, 34, 14); ctx.set_source_rgb(*rgb(c)); ctx.fill()
    for x in (200, 560, 900):   # çay bardakları
        ctx.move_to(x - 18, y - 80); ctx.line_to(x + 18, y - 80); ctx.line_to(x + 12, y - 30); ctx.line_to(x - 12, y - 30)
        ctx.close_path(); ctx.set_source_rgba(0.75, 0.25, 0.05, 0.9); ctx.fill_preserve(); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(4); ctx.stroke()


def door(ctx, x, y, open_=0.0):
    rrect(ctx, x - 190, y - 360, 380, 720, 10); fs(ctx, "#3a2a20", 8)
    w = 360 * (1 - open_)
    if w > 4:
        ctx.rectangle(x - 180, y - 350, w, 700); fs(ctx, "#a0522d", 6)
        ell(ctx, x - 180 + w - 40, y, 16, 16); fs(ctx, "#f1c40f", 4)


def stage(ctx):
    bg_stage(ctx)


# ------------------------------------------------------------------ sahneler
def s_soru(ctx, t, ep):
    stage(ctx)
    host(ctx, 540, 1080, 1.35, t, MH(t))


def s_olay(ctx, t, ep):          # saçma olay var bende de / bir haftalık sevgiliyiz
    stage(ctx)
    tw = T("haftalık")
    if t < tw:
        guy(ctx, 540, 1060, 1.35, t, MG(t), look=(0, 0.1), smile=0.4)
        pop_text(ctx, t, T("olay"), "SAÇMA OLAY!", 540, 400, 104, "#ffd23f")
    else:
        bg_flat(ctx, "#ffd9e6", "#ffc4d8")
        guy(ctx, 360, 1080, 1.1, t, MG(t), look=(0.5, 0), smile=0.8)
        woman(ctx, 760, 1080, 1.1, t, 0.0, look=(-0.5, 0), smile=0.8)
        k = back_out(min(1, (t - tw) / 0.3))
        ctx.save(); ctx.translate(560, 420); ctx.scale(k, k)
        rrect(ctx, -200, -150, 400, 300, 24); fs(ctx, "#ffffff", 6)
        ctx.rectangle(-200, -150, 400, 80); ctx.set_source_rgb(*rgb("#e84393")); ctx.fill()
        text(ctx, "SEVGİLİYİZ", 0, -95, 44, "#ffffff", None)
        text(ctx, "1 HAFTA", 0, 70, 96, INK, None)
        ctx.restore()


def s_davet(ctx, t, ep):         # bize gel kahvaltı yapalım
    bg_flat(ctx, "#fff1d6", "#ffe4b8")
    ctx.set_source_rgb(*rgb("#ffffff")); ctx.rectangle(W / 2 - 5, 200, 10, 1300); ctx.fill()
    guy(ctx, 270, 1020, 0.95, t, MG(t), look=(0.5, 0), smile=0.6)
    phone_hand(ctx, 390, 950, 0.95)
    woman(ctx, 810, 1020, 0.95, t, 0.0, look=(-0.5, 0), smile=0.9)
    t0 = T("kahvaltı")
    if t > t0:
        u = back_out(min(1, (t - t0) / 0.35))
        ctx.save(); ctx.translate(540, 470); ctx.scale(u, u); ctx.translate(-540, -470)
        rrect(ctx, 140, 280, 800, 300, 60); fs(ctx, "#ffffff", 6)
        for i, (cx, cy, r) in enumerate(((760, 620, 26), (790, 680, 18), (810, 730, 11))):
            ell(ctx, cx, cy, r, r); fs(ctx, "#ffffff", 5)
        table(ctx, 500, full=min(1, (t - t0) / 1.2))
        ctx.restore()
    pop_text(ctx, t, T("hazırlayacağım"), "BEN HAZIRLARIM!", 540, 220, 80, "#e84393")


def s_yol(ctx, t, ep):           # yeni sevgilisin tabii, gidiyorsun
    bg_flat(ctx, "#bde0fe", "#a2d2ff")
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#95a5a6")); ctx.fill()
    rrect(ctx, 620, 280, 400, 970, 10); fs(ctx, "#f5cba7", 6)
    for r in range(4):
        for c in range(2):
            rrect(ctx, 670 + c * 170, 340 + r * 200, 120, 130, 8); fs(ctx, "#d6eaf8", 4)
    k = min(1, (t - T("Yani")) / 1.6)
    hop = abs(math.sin(t * 9)) * 25
    guy(ctx, 220 + 230 * k, 1080 - hop, 1.05, t, MG(t), look=(0.6, 0), smile=1.0, flowers=True)
    pop_text(ctx, t, T("gidiyorsun"), "GİDİYORSUN TABİİ!", 540, 220, 78, "#ffffff")


def s_kapi(ctx, t, ep):          # kapıyı çaldım
    bg_flat(ctx, "#e8dccb", "#dccdb8")
    door(ctx, 600, 900)
    guy(ctx, 230, 1120, 1.0, t, MG(t), look=(0.7, 0), smile=0.8, flowers=True)
    t0 = T("çaldım")
    for i, tk in enumerate((T("Kapıyı"), t0)):
        if t > tk:
            pop_text(ctx, t, tk, "TOK!", 760 + i * 120, 520 + i * 140, 90, "#ffffff")


def s_aile(ctx, t, ep):          # annesi, teyzesi, yeğenleri…
    bg_flat(ctx, "#fdebd0", "#f8d9b0")
    door(ctx, 540, 860, open_=1.0)
    ta, tt, ty = T("Annesi"), T("teyzesi"), T("yeğenleri")
    if t > ta:
        u = back_out(min(1, (t - ta) / 0.3)); ctx.save(); ctx.translate(540, 820); ctx.scale(u, u)
        scarf_woman(ctx, 0, 0, 0.95, t, "#8e44ad", wave=True); ctx.restore()
        pop_text(ctx, t, ta, "ANNESİ", 540, 340, 80, "#ffffff")
    if t > tt:
        u = back_out(min(1, (t - tt) / 0.3)); ctx.save(); ctx.translate(250, 870); ctx.scale(u, u)
        scarf_woman(ctx, 0, 0, 0.85, t, "#16a085"); ctx.restore()
        pop_text(ctx, t, tt, "TEYZESİ", 250, 470, 64, "#ffffff")
    if t > ty:
        for i, (x, c) in enumerate(((830, "#e67e22"), (960, "#2980b9"), (110, "#c0392b"), (700, "#27ae60"), (380, "#f1c40f"))):
            if t > ty + i * 0.18:
                u = back_out(min(1, (t - ty - i * 0.18) / 0.3))
                ctx.save(); ctx.translate(x, 1000 + (i % 2) * 40); ctx.scale(u, u)
                man(ctx, 0, 0, 0.62, t, 0.0, shirt=c, moustache=True, smile=0.8)
                ctx.restore()
        pop_text(ctx, t, ty, "YEĞENLERİ…", 540, 230, 96, "#ffd23f")
        table(ctx, 1190)
    guy(ctx, 540, 1440, 0.7, t, MG(t), look=(0, -0.6), wide=1.6, smile=0.0, sweat=t > ty, flowers=True)


def s_memur(ctx, t, ep):         # sunucu: nikâh memuru yok bir tek değil mi? — evet, eksik
    if t < 18.42:
        stage(ctx)
        host(ctx, 540, 1080, 1.35, t, MH(t), smile=1.0)
        pop_text(ctx, t, T("memuru"), "NİKÂH MEMURU?", 540, 400, 96, "#ffd23f")
        return
    bg_flat(ctx, "#fdebd0", "#f8d9b0")
    # çiçekli nikâh kemeri
    ctx.set_line_width(26); ctx.set_source_rgb(*rgb("#ffffff"))
    ctx.arc(540, 900, 430, math.pi, 2 * math.pi); ctx.stroke()
    for k in range(9):
        a = math.pi + k * math.pi / 8
        ell(ctx, 540 + math.cos(a) * 430, 900 + math.sin(a) * 430, 30, 30); fs(ctx, ["#e84393", "#fdcb6e", "#fab1a0"][k % 3], 4)
    for x, c in ((120, "#8e44ad"), (300, "#16a085"), (780, "#e67e22"), (960, "#2980b9")):
        scarf_woman(ctx, x, 1060, 0.55, t, c) if c in ("#8e44ad", "#16a085") else man(ctx, x, 1060, 0.55, t, 0.0, shirt=c, moustache=False, smile=0.9)
    rrect(ctx, 400, 700, 280, 260, 20); fs(ctx, "#ffffff", 6)   # boş masa + tabela
    text(ctx, "NİKÂH", 540, 790, 52, "#c0392b", None)
    text(ctx, "MEMURU", 540, 850, 52, "#c0392b", None)
    text(ctx, "?", 540, 930, 70, INK, None)
    guy(ctx, 540, 1250, 0.8, t, MG(t), look=(0, 0), smile=0.5, sweat=True)
    pop_text(ctx, t, T("eksik"), "BİR O EKSİK!", 540, 340, 96, "#e84393")


def s_nanana(ctx, t, ep):        # sunucu: kapıyı bir açar, nanana…
    bg_burst(ctx, "#ffeaa7", "#e17055")
    door(ctx, 540, 820, open_=min(1, max(0, (t - T("açar")) / 0.5)))
    if t > T("açar"):
        for i, (x, c) in enumerate(((180, "#8e44ad"), (360, "#16a085"), (720, "#e67e22"), (900, "#2980b9"))):
            jump = abs(math.sin(t * 8 + i)) * 40
            ctx.save(); ctx.translate(x, 1020 - jump)
            if i < 2:
                scarf_woman(ctx, 0, 0, 0.6, t, c, wave=True)
            else:
                man(ctx, 0, 0, 0.6, t, 0.0, shirt=c, moustache=False, smile=1.0)
            ctx.restore()
        for k in range(5):   # müzik notaları
            ph = (t * 0.9 + k / 5) % 1
            x = 120 + k * 210
            ctx.set_source_rgba(0.1, 0.1, 0.1, 1 - ph)
            ell(ctx, x, 560 - ph * 260, 22, 16); ctx.fill(); ctx.rectangle(x + 16, 470 - ph * 260, 6, 90); ctx.fill()
    host(ctx, 540, 1330, 0.75, t, MH(t), smile=1.0)
    pop_text(ctx, t, T("naa"), "NA NA NAAA ♪", 540, 300, 100, "#ffffff")


SCENES = [(0, s_soru), (2.62, s_olay), (T("Dedi") - 0.05, s_davet), (T("Yani") - 0.05, s_yol),
          (T("Kapıyı") - 0.1, s_kapi), (T("Annesi") - 0.15, s_aile), (16.4, s_memur), (T("Kapıyı", after=20) - 0.1, s_nanana)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
