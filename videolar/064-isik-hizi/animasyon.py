import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

# Kaynak: TikTok @tuzbiberstandup 7626864406533639431 — "Işık Hızı 🎤 Oğuz Paşaoğlu"
# src_cut.mp4 / tr_cut.json: kes.py ile salon etkileşimi ve boşluklar kısaltılmış ses (57,2 sn)
D = "/tmp/claude-0/-home-claude-karikatur-reels/48e0e3c5-75a7-5157-aeba-495d952dc0f3/scratchpad/ep"
FIX = {}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 57.2, FIX)
HOOK = ("Öğrencisi Kenan'a göre…", "SES, IŞIKTAN HIZLI!")
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
T = ep.wt

KEN = "#d9a441"     # Kenan'ın kazağı
HOCA = "#4f8a8b"


# ------------------------------------------------------------------ karakterler
def kenan(ctx, x, y, s, t, look=(0, 0), smile=0.2, wide=1.0, shake=0.0, sit=False, back=False, **hk):
    """Kenan: iri kafa, kısa gövde, kâkül. y = boyun."""
    dx = shake * 6 * math.sin(t * 60)
    x += dx
    if not sit:
        legs(ctx, x, y + 300 * s, s, "#33415c")
    body(ctx, x, y + 70 * s, s, KEN)
    hy = y - 50 * s
    if back:
        ctx.save(); ctx.translate(x, hy); ctx.scale(s * 1.3, s * 1.3)
        for sg in (-1, 1):
            ell(ctx, sg * 92, 8, 18, 26); fs(ctx, PAL["skin"], 5)
        ell(ctx, 0, 0, 94, 102); fs(ctx, "#3a2a22", 6)
        ctx.set_source_rgba(1, 1, 1, 0.12); ell(ctx, -25, -40, 30, 18); ctx.fill()
        ctx.restore()
        return
    head(ctx, x, hy, s * 1.3, PAL["skin"], 0.0, look, smile=smile, wide=wide, **hk)
    # kâkül
    ctx.save(); ctx.translate(x, hy); ctx.scale(s * 1.3, s * 1.3)
    ctx.move_to(-94, -6); ctx.curve_to(-104, -140, 104, -140, 94, -6)
    ctx.curve_to(70, -60, 30, -40, 10, -70); ctx.curve_to(-20, -40, -60, -60, -94, -6); fs(ctx, "#3a2a22", 5)
    ctx.restore()


def hoca(ctx, x, y, s, t, m, look=(0, 0), smile=0.4, point=0.0, armband=False, shout=False, **hk):
    """Öğretmen (anlatıcı): gözlüklü, bıyıklı, ceketli. y = boyun."""
    legs(ctx, x, y + 300 * s, s, "#3c3a3f")
    body(ctx, x, y + 70 * s, s, "#7a5c3e")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)       # gömlek yakası + kravat
    ctx.move_to(-40, 0); ctx.line_to(0, 70); ctx.line_to(40, 0); ctx.close_path(); fs(ctx, "#f6ecd6", 4)
    ctx.move_to(-12, 20); ctx.line_to(12, 20); ctx.line_to(18, 150); ctx.line_to(0, 175); ctx.line_to(-18, 150); ctx.close_path()
    fs(ctx, PAL["red"], 4)
    if armband:
        rrect(ctx, 85, 90, 70, 60, 8); fs(ctx, PAL["red"], 4)
        text(ctx, "N", 120, 134, 34, "#ffffff", None)
    ctx.restore()
    if point:
        a = -0.9 + 0.12 * math.sin(t * 3)
        arm(ctx, x + 110 * s, y + 110 * s, x + 110 * s + math.cos(a) * 210 * s * point, y + 110 * s + math.sin(a) * 210 * s * point,
            s, sleeve="#7a5c3e")
    if shout:
        for sg in (-1, 1):
            arm(ctx, x + sg * 100 * s, y + 120 * s, x + sg * 80 * s, y - 30 * s, s, sleeve="#7a5c3e")
    head(ctx, x, y - 30 * s, s, "#e2a97f", m, look, moustache=True, hair="short", smile=smile, **hk)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)              # gözlük
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6)
    for sg in (-1, 1):
        ell(ctx, sg * 34 + look[0] * 4, 0, 30, 26); ctx.stroke()
    ctx.move_to(-4, 0); ctx.line_to(4, 0); ctx.stroke()
    ctx.restore()


# ------------------------------------------------------------------ nesneler
def bolt(ctx, x, y, s, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(10, -120); ctx.line_to(-40, 10); ctx.line_to(0, 10); ctx.line_to(-20, 120); ctx.line_to(50, -20)
    ctx.line_to(10, -20); ctx.line_to(30, -120); ctx.close_path()
    ctx.set_source_rgba(1, 0.86, 0.25, a); ctx.fill_preserve(); ctx.set_source_rgba(0.17, 0.14, 0.12, a); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def window(ctx, x, y, w, h, t, flash=0.0):
    rrect(ctx, x, y, w, h, 8); fs(ctx, "#33415c", 10)
    ctx.rectangle(x + 10, y + 10, w - 20, h - 20)
    ctx.set_source_rgb(0.25 + 0.7 * flash, 0.3 + 0.65 * flash, 0.45 + 0.5 * flash); ctx.fill()
    for k in range(3):
        ell(ctx, x + 50 + k * 70, y + 60 + 10 * k, 60, 26); ctx.set_source_rgba(0.55, 0.58, 0.68, 0.9); ctx.fill()
    if flash > 0.05:
        bolt(ctx, x + w * 0.55, y + h * 0.55, 0.9, flash)
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(8)
    ctx.move_to(x + w / 2, y); ctx.line_to(x + w / 2, y + h); ctx.move_to(x, y + h / 2); ctx.line_to(x + w, y + h / 2); ctx.stroke()


def class_bg(ctx, t, flash=0.0, board=True):
    ctx.set_source_rgb(*rgb("#cfd9b8")); ctx.paint()
    ctx.rectangle(0, 0, W, 120); ctx.set_source_rgb(*rgb("#e8e0c2")); ctx.fill()
    if board:
        rrect(ctx, 60, 330, 640, 420, 10); fs(ctx, "#8a5a2b", 14)
        ctx.rectangle(80, 350, 600, 380); ctx.set_source_rgb(*rgb("#2f4f3a")); ctx.fill()
        ctx.rectangle(80, 732, 600, 16); fs(ctx, "#8a5a2b", 4)
    window(ctx, 760, 330, 270, 380, t, flash)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#b07a4f")); ctx.fill()
    for k in range(8):
        ctx.rectangle(0, 1270 + k * 85, W, 6); ctx.set_source_rgba(0.35, 0.2, 0.1, 0.35); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def chalk(ctx, s, x, y, size, t, t0, col="#f6f3e6"):
    if t < t0:
        return
    k = min(1, (t - t0) / 0.35)
    ctx.save(); ctx.rectangle(x - 400, y - size, 800 * k, size * 1.6); ctx.clip()
    text(ctx, s, x, y, size, col, None); ctx.restore()


def desk(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -230, 0, 460, 50, 8); fs(ctx, "#a0703f", 6)
    for sg in (-1, 1):
        ctx.rectangle(sg * 190 - 12, 50, 24, 230); fs(ctx, "#5a4a44", 4)
    ctx.restore()


def laptop(ctx, x, y, s, on=0.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-170, 0); ctx.line_to(170, 0); ctx.line_to(200, 30); ctx.line_to(-200, 30); ctx.close_path(); fs(ctx, "#9aa3ad", 5)
    rrect(ctx, -160, -230, 320, 226, 12); fs(ctx, "#2f3640", 6)
    ctx.rectangle(-140, -212, 280, 190)
    g = 0.15 + 0.75 * on
    ctx.set_source_rgb(0.12 + 0.2 * on, 0.2 + 0.4 * on, 0.3 + 0.6 * g); ctx.fill()
    if on > 0.5:
        ell(ctx, 0, -120, 46 + 6 * math.sin(t * 6), 46 + 6 * math.sin(t * 6)); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
    ctx.restore()


def plug(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(rot)
    rrect(ctx, -30, -40, 60, 80, 14); fs(ctx, "#f6ecd6", 5)
    for sg in (-1, 1):
        ctx.rectangle(sg * 14 - 5, -70, 10, 32); fs(ctx, "#c9c9c9", 3)
    ctx.restore()


def socket(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -60, -60, 120, 120, 18); fs(ctx, "#f6ecd6", 6)
    for sg in (-1, 1):
        ell(ctx, sg * 22, 0, 9, 9); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
    ctx.restore()


def loading(ctx, t, t0, x, y, label="GÖRÜNTÜ YÜKLENİYOR…"):
    if t < t0:
        return
    u = back_out(min(1, (t - t0) / 0.3))
    ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
    rrect(ctx, -330, -70, 660, 140, 22); fs(ctx, "#fff4d6", 7)
    text(ctx, label, 0, -14, 38, INK, None)
    rrect(ctx, -280, 14, 560, 34, 12); fs(ctx, "#e0d4b4", 4)
    p = min(0.97, 0.12 + 0.3 * (t - t0))
    rrect(ctx, -276, 18, 552 * p, 26, 10); ctx.set_source_rgb(*rgb("#4c9a3a")); ctx.fill()
    ctx.restore()


def waves(ctx, x0, y0, t, t0, speed=40, n=4):
    """Yavaşça ilerleyen ses dalgaları (yarım daireler)."""
    if t < t0:
        return
    ctx.set_line_width(10)
    for k in range(n):
        r = 60 + (t - t0) * speed - k * 70
        if r < 20:
            continue
        ctx.set_source_rgba(0.85, 0.33, 0.24, max(0, 1 - r / 700))
        ctx.arc(x0, y0, r, -0.6, 0.6); ctx.stroke()


# ------------------------------------------------------------------ sahneler
def s_soru(ctx, t, ep):           # yıldırım düşünce ses mi önce gelir görüntü mü — ışık hızı daha fazla
    fl = max(0, 1 - abs(t - 0.6) / 0.4) + max(0, 1 - abs(t - 3.4) / 0.4)
    z = 1.15 - 0.15 * ease(min(1, t / 2.5))
    ctx.save(); ctx.translate(540, 1000); ctx.scale(z, z); ctx.translate(-540, -1000)
    class_bg(ctx, t, min(1, fl))
    bolt(ctx, 230, 480, 0.6)
    chalk(ctx, "SES?", 470, 470, 60, t, T("ses") - 0.05)
    chalk(ctx, "GÖRÜNTÜ?", 380, 570, 60, t, T("görüntü") - 0.05)
    if t > SEG[1]:
        chalk(ctx, "IŞIK > SES ✓", 380, 690, 64, t, SEG[1] + 0.3, "#ffd23f")
    hoca(ctx, 820, 950, 0.95, t, ep.M(t), look=(-0.6, -0.2), point=1.0)
    ctx.restore()
    vignette(ctx)


def s_kenan(ctx, t, ep):          # geçen sene Kenan diye bir öğrencim vardı — aklında yanlış kalmış — benden aldı
    class_bg(ctx, t)
    chalk(ctx, "IŞIK > SES", 380, 520, 64, t, -1)
    for k, xx in enumerate((150, 930)):
        desk(ctx, xx, 1230, 0.55)
    desk(ctx, 540, 1180, 0.8)
    kenan(ctx, 540, 960, 0.62, t, look=(0, -0.3), smile=0.5 if t < SEG[3] else 0.1, sit=True)
    rrect(ctx, 430, 1196, 220, 56, 10); fs(ctx, "#fff4d6", 4)
    text(ctx, "KENAN", 540, 1236, 34, INK, None)
    tb = SEG[3] - 0.1
    if t > tb:   # düşünce balonu: salyangoz ışık, roket ses
        u = back_out(min(1, (t - tb) / 0.3))
        ctx.save(); ctx.translate(540, 560); ctx.scale(u, u)
        for r, (bx, by) in ((16, (-40, 260)), (24, (-10, 210))):
            ell(ctx, bx, by, r, r); fs(ctx, "#ffffff", 5)
        ell(ctx, 0, 0, 380, 170); fs(ctx, "#ffffff", 6)
        text(ctx, "SES > IŞIK", 0, -40, 72, PAL["red"], None)
        text(ctx, "(Kenan fiziği)", 0, 50, 40, INK, None)
        ctx.restore()
    if t > SEG[5] - 0.1:
        hoca(ctx, 960, 1000, 0.62, t, ep.M(t), look=(-0.5, 0.2), smile=-0.2, blush=True)
        pop_text(ctx, t, SEG[5], "BENDEN ALDI…", 540, 300, 80, "#ffd23f")
    else:
        pop_text(ctx, t, T("Kenan", SEG[2]) - 0.1, "KENAN", 540, 300, 100, "#ffffff")
    vignette(ctx)


def stairs_bg(ctx, t):
    ctx.set_source_rgb(*rgb("#d9c29a")); ctx.paint()
    for k in range(9):
        x = 40 + k * 120; y = 600 + k * 110
        ctx.rectangle(x, y, W - x + 40, 110); fs(ctx, "#b5925f" if k % 2 else "#c4a06b", 5)
    ctx.set_source_rgb(*rgb("#5a3d2b")); ctx.set_line_width(18)
    ctx.move_to(60, 460); ctx.line_to(1080, 1480); ctx.stroke()
    ctx.set_line_width(10)
    for k in range(10):
        ctx.move_to(60 + k * 110, 460 + k * 110); ctx.line_to(60 + k * 110, 600 + k * 110 + 30); ctx.stroke()
    hatch(ctx, 0, 0, W, H, 0.05)


def s_merdiven(ctx, t, ep):       # merdivenlere korkuyla tutunmuş — çat diye ses duydum — ben düşmüş olabilirim
    stairs_bg(ctx, t)
    kx, ky = 560, 880
    scared = t > SEG[7] - 0.2
    kenan(ctx, kx, ky, 0.6, t, look=(0.3, -0.4), smile=-0.7, wide=1.4 if scared else 1.0, shake=1.0 if scared else 0.0)
    arm(ctx, kx - 80, ky + 110, 540, 1000 - 30, 0.6, sleeve=KEN)
    arm(ctx, kx + 80, ky + 110, 640, 1040, 0.6, sleeve=KEN)
    if t > SEG[8] - 0.1:
        hoca(ctx, 230, 560, 0.62, t, ep.M(t) if t < SEG[9] - 0.1 else 0.0, look=(0.6, 0.4), smile=0.0)
    vignette(ctx)
    if t < SEG[8]:
        pop_text(ctx, t, SEG[6] + 0.8, "MERDİVENE YAPIŞMIŞ!", 540, 320, 70, "#ffffff")
    elif t < SEG[9]:
        bubble(ctx, 540, 330, 640, 130, (300, 440))
        text(ctx, "Ne yapıyorsun?", 540, 350, 56, INK, None)
    elif t < SEG[10]:
        bubble(ctx, 540, 330, 880, 150, (560, 600))
        text(ctx, "\"ÇAT!\" diye ses duydum!", 540, 350, 54, PAL["red"], None)
        pop_text(ctx, t, T("çat", SEG[9]), "ÇAT!", 860, 640, 110, "#ffd23f", 0.2)
    else:
        bubble(ctx, 540, 330, 980, 150, (560, 600))
        text(ctx, "BEN DÜŞMÜŞ OLABİLİRİM!", 540, 350, 54, PAL["red"], None)


def s_gormemis(ctx, t, ep):       # çocuk düştü ve daha görmemiş — ve bu devam etti
    stairs_bg(ctx, t)
    kenan(ctx, 560, 880, 0.62, t, look=(0, -0.2), smile=-0.4, wide=1.3, shake=0.6)
    # yıldızlar ve "?" — ses gelmiş, görüntü yolda
    for k in range(3):
        aa = t * 5 + k * 2.1
        text(ctx, "*", 560 + math.cos(aa) * 110, 690 + math.sin(aa) * 30, 60, "#ffd23f", INK, 4)
    vignette(ctx)
    loading(ctx, t, SEG[11] + 0.2, 540, 1340)
    if t < SEG[12]:
        pop_text(ctx, t, SEG[11] + 0.1, "SES GELDİ,", 540, 300, 84, "#ffffff")
        pop_text(ctx, t, T("görmemiş", SEG[11]), "GÖRÜNTÜ YOLDA!", 540, 410, 84, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[12], "…VE DEVAM ETTİ", 540, 360, 84, "#ffffff")


def s_laptop(ctx, t, ep):         # bilgisayarı getirdim — Kenan fişi prize tak — ben bilgisayarı açtım
    class_bg(ctx, t, board=True)
    chalk(ctx, "FİLM GÜNÜ", 380, 540, 70, t, -1, "#ffd23f")
    desk(ctx, 330, 1150, 0.9)
    on = 0.0
    tg = T("açtım", SEG[16])
    if t > tg:
        on = min(1, (t - tg) / 0.4)
    laptop(ctx, 330, 1150, 0.8, on, t)
    hoca(ctx, 140, 960, 0.6, t, ep.M(t), look=(0.6, 0.1))
    socket(ctx, 1010, 1160, 0.6)
    tw = T("Bu", SEG[16])
    p = 0.0 if t < tw else min(1, (t - tw) / 3.2)
    kx = 640 + 230 * p
    kenan(ctx, kx, 940, 0.55, t, look=(0.7, 0), smile=0.4, **({} if p == 0 else {}))
    # kablo laptoptan Kenan'ın eline
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(8)
    ctx.move_to(500, 1170); ctx.curve_to(560, 1300, kx, 1300, kx + 80, 1080); ctx.stroke()
    plug(ctx, kx + 90, 1050, 0.8, 1.5)
    vignette(ctx)
    if t < SEG[14]:
        pop_text(ctx, t, SEG[13] + 0.3, "BİLGİSAYARI GETİRDİ", 540, 300, 70, "#ffffff")
    elif t < SEG[16]:
        bubble(ctx, 540, 300, 760, 140, (300, 440))
        text(ctx, "Kenan, fişi prize tak!", 540, 320, 54, INK, None)
    else:
        pop_text(ctx, t, tg, "BİLGİSAYARI AÇTI!", 540, 300, 76, "#ffd23f")


def s_windows(ctx, t, ep):        # açılma sesini duydu, elinde fiş bana dönmüş — fiş taktı mı sanıyor
    class_bg(ctx, t, board=False)
    desk(ctx, 330, 1150, 0.9)
    laptop(ctx, 330, 1150, 0.8, 1.0, t)
    for k in range(4):           # açılış melodisi notaları laptoptan Kenan'a uçuyor
        ph = (t * 0.6 + k / 4) % 1
        text(ctx, "♪", 420 + ph * 420, 860 - 140 * math.sin(ph * math.pi) + k * 10, 70, "#ffd23f", INK, 6)
    socket(ctx, 1010, 1160, 0.6)
    kenan(ctx, 820, 940, 0.55, t, look=(-0.7, -0.1), smile=0.7, wide=1.2)
    plug(ctx, 930, 1050, 0.8, 1.5 + 0.2 * math.sin(t * 4))
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(8)
    ctx.move_to(500, 1170); ctx.curve_to(560, 1300, 820, 1300, 900, 1080); ctx.stroke()
    vignette(ctx)
    if t < SEG[18]:
        pop_text(ctx, t, T("açılma", SEG[17]), "♪ TA-DAAA ♪", 540, 330, 90, "#ffffff")
    elif t < SEG[19]:
        bubble(ctx, 600, 340, 700, 140, (800, 600))
        text(ctx, "Hocam, taktım mı?!", 600, 360, 58, INK, None)
    else:
        pop_text(ctx, t, SEG[19] + 0.1, "FİŞ HÂLÂ ELİNDE!", 540, 300, 80, PAL["red"])
        loading(ctx, t, T("görmemiş", SEG[19]), 540, 1340)


def s_ders(ctx, t, ep):           # ses hızıyla ışık hızını karıştırıyor — doğrusunu anlattım
    class_bg(ctx, t)
    chalk(ctx, "IŞIK: 300.000 km/sn", 380, 470, 50, t, SEG[21] + 0.3)
    chalk(ctx, "SES: 0,34 km/sn", 380, 580, 50, t, SEG[21] + 1.8)
    hoca(ctx, 800, 950, 0.85, t, ep.M(t), look=(-0.7, -0.2), point=1.0 if t > SEG[21] else 0.0, smile=0.6)
    kenan(ctx, 300, 1050, 0.5, t, look=(0.6, -0.4), smile=0.6 if t > SEG[21] + 2 else 0.0)
    vignette(ctx)
    if t < SEG[21]:
        pop_text(ctx, t, T("karıştırıyor", SEG[20]), "KARIŞTIRIYOR!", 540, 300, 90, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[21] + 0.2, "DOĞRUSUNU ANLATTI ✓", 540, 300, 74, "#ffffff")


def corridor_bg(ctx, t, flash=0.0):
    ctx.set_source_rgb(*rgb("#d8cfa8")); ctx.paint()
    ctx.move_to(0, 1250); ctx.line_to(W, 1250); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgb(*rgb("#9c8e74")); ctx.fill()
    for k in range(7):            # dolaplar
        rrect(ctx, 40 + k * 150, 640, 130, 600, 6); fs(ctx, "#4f8a8b" if k % 2 else "#5f9a9b", 5)
        ctx.set_source_rgb(*rgb(INK))
        for j in range(3):
            ctx.rectangle(70 + k * 150, 680 + j * 18, 70, 6); ctx.fill()
    window(ctx, 380, 230, 320, 340, t, flash)
    rrect(ctx, 760, 260, 260, 90, 10); fs(ctx, "#fff4d6", 5)
    text(ctx, "SESSİZ OLUN", 890, 318, 34, INK, None)
    hatch(ctx, 0, 0, W, H, 0.05)


def s_koridor(ctx, t, ep):        # koridorda nöbetçiyim — Kenan diye bağırıyorum dönmüyor — çoktan gittim sanıyor
    fl = max(0, 1 - abs(t - (ep.end - 0.5)) / 0.4)          # döngü: sondaki şimşek açılıştaki şimşeğe bağlanır
    corridor_bg(ctx, t, fl)
    tb = T("bağırıyorum", SEG[22])
    shout = t > tb - 0.1
    hoca(ctx, 210, 900, 0.75, t, ep.M(t), look=(0.6, 0), smile=-0.3 if shout else 0.3, armband=True, shout=shout,
         angry=0.4 if shout else 0.0)
    walk = (t - SEG[22]) * 6
    kx = 800 + 40 * min(1, max(0, t - tb) / 6)
    legs_y = 940 + 300 * 0.55
    kenan(ctx, kx, 940, 0.55, t, back=True)
    waves(ctx, 330, 800, t, tb, speed=55)
    vignette(ctx)
    if t < T("Sırtı", SEG[22]):
        pop_text(ctx, t, SEG[22] + 0.2, "NÖBETÇİ ÖĞRETMEN", 540, 300 + 0 * walk + 0 * legs_y, 72, "#ffffff")
    elif t < SEG[23]:
        pop_text(ctx, t, tb, "KENAAAN!", 540, 300, 110, PAL["red"])
    else:
        u = back_out(min(1, (t - SEG[23]) / 0.3))
        ctx.save(); ctx.translate(700, 470); ctx.scale(u, u)
        for r, (bx, by) in ((14, (-10, 210)), (22, (10, 160))):
            ell(ctx, bx, by, r, r); fs(ctx, "#ffffff", 5)
        ell(ctx, 0, 0, 300, 120); fs(ctx, "#ffffff", 6)
        text(ctx, "Hoca çoktan", 0, -14, 50, INK, None)
        text(ctx, "gitmiştir…", 0, 50, 50, INK, None)
        ctx.restore()
        pop_text(ctx, t, T("yakalamasına", SEG[23]), "YAKALAMASINA İMKÂN YOK!", 540, 250, 62, "#ffd23f")
    if t > ep.end - 2.2:
        text(ctx, "Sınıfınızın Kenan'ı kimdi?", 540, 1690, 50, "#ffd23f", INK, 7)


SCENES = [(0, s_soru), (SEG[2] - 0.05, s_kenan), (SEG[6] - 0.05, s_merdiven), (SEG[11] - 0.05, s_gormemis),
          (SEG[13] - 0.05, s_laptop), (SEG[17] - 0.05, s_windows), (SEG[20] - 0.05, s_ders), (SEG[22] - 0.05, s_koridor)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
