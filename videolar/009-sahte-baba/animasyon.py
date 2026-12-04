import sys, math
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *

SRC = "/home/claude/aday/K3/src.mp4"
FIX = {"Niki": "nick'i", "Niki'ye": "Nick'e", "Niki'ni": "nickini", "sikeceğim": "s*keceğim",
       "amına": "a*ına", "chatte": "chat'te", "Tesla'da": "Tesla'da"}
ep = Episode(SRC, "/home/claude/aday/K3/tr.json", 37.4, FIX)
HOOK = ("İzleyici, yayıncının", "BABASININ ADINI nick yaptı")
T = ep.wt
HOODIE = "#c9b38f"
HAIR = "#1d1714"


def hype(ctx, x, y, s, t, m, look=(0.15, 0), angry=0.0, wide=1.0, smile=0.0, sweat=False, tilt=0.0):
    body(ctx, x, y + 70 * s, s, HOODIE)
    head(ctx, x, y - 30 * s, s, "#ecc19d", m, look, angry=angry, wide=wide, smile=smile, tilt=tilt, beard=False)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s); ctx.rotate(tilt)
    # dalgalı koyu saç
    ctx.move_to(-95, -5); ctx.curve_to(-120, -150, 40, -175, 98, -60)
    ctx.curve_to(110, -40, 95, -10, 92, -5); ctx.curve_to(60, -80, -30, -60, -95, -5)
    fs(ctx, HAIR, 5)
    ell(ctx, 30, -105, 55, 35); ctx.set_source_rgb(*rgb(HAIR)); ctx.fill()
    # kulaklık
    ctx.set_line_width(22); ctx.set_source_rgb(*rgb("#1b1b1b"))
    ctx.arc(0, -10, 112, math.pi * 1.05, math.pi * 1.95); ctx.stroke()
    for sg in (-1, 1):
        rrect(ctx, sg * 112 - 28, -40, 56, 90, 22); fs(ctx, "#2a2a2a", 5)
    # sakal gölgesi
    ctx.set_source_rgba(0.2, 0.15, 0.12, 0.25)
    ctx.move_to(-80, 20); ctx.curve_to(-70, 110, 70, 110, 80, 20); ctx.curve_to(40, 60, -40, 60, -80, 20); ctx.fill()
    ctx.restore()
    if sweat:
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1
            ctx.set_source_rgba(0.5, 0.8, 1, 1 - ph)
            ell(ctx, x + 110 * s, y - 90 * s + ph * 120 * s + k * 10, 10 * s, 16 * s); ctx.fill()


def dad(ctx, x, y, s, t, typing=True, wag=False, stamp=0.0):
    """Nizamettin Ergin nickli 'sahte baba' izleyici: bıyıklı, gözlüklü, hırkalı."""
    body(ctx, x, y + 70 * s, s, "#7b5e43")
    head(ctx, x, y - 30 * s, s, "#e3b08c", 0.0, (0.3, 0.2), hair="bald", moustache=True, angry=0.3)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.set_line_width(7); ctx.set_source_rgb(*rgb(INK))
    for sg in (-1, 1):
        ctx.arc(sg * 38, -10, 30, 0, 2 * math.pi); ctx.stroke()
    ctx.move_to(-8, -10); ctx.line_to(8, -10); ctx.stroke()
    ctx.set_source_rgb(*rgb("#bdbdbd"))
    for sg in (-1, 1):
        ell(ctx, sg * 88, -40, 22, 30); ctx.fill()
    ctx.restore()
    if wag:
        a = math.sin(t * 14) * 0.35
        ctx.save(); ctx.translate(x + 120 * s, y - 60 * s); ctx.rotate(a)
        rrect(ctx, -14 * s, -90 * s, 28 * s, 90 * s, 14 * s); fs(ctx, "#e3b08c", 5)
        ctx.restore()
    if stamp > 0:
        u = back_out(min(1, stamp / 0.3))
        ctx.save(); ctx.translate(x, y + 60 * s); ctx.rotate(-0.25); ctx.scale(u, u)
        rrect(ctx, -230, -60, 460, 120, 20); ctx.set_source_rgba(0.9, 0.1, 0.1, 0.9); ctx.set_line_width(12); ctx.stroke()
        text(ctx, "SAHTE BABA", 0, 22, 70, "#e3261f", None)
        ctx.restore()


def desk(ctx):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *rgb("#3b1352")); g.add_color_stop_rgb(1, *rgb("#a02a86"))
    ctx.set_source(g); ctx.paint()
    for k, (x, y) in enumerate([(120, 260), (300, 230), (820, 250), (960, 320)]):
        rrect(ctx, x - 60, y - 70, 120, 140, 10); fs(ctx, ["#5a2c6b", "#2c5a6b", "#6b2c3e", "#3e6b2c"][k], 5)
    ctx.rectangle(0, 1380, W, 540); ctx.set_source_rgb(*rgb("#2a1631")); ctx.fill()
    # RGB şerit
    ctx.set_source_rgba(1, 0.3, 0.9, 0.6); ctx.rectangle(0, 1372, W, 10); ctx.fill()


def chat_box(ctx, t, t0, x, y, w, nick, msg, t_msg_end=None, nick_hl=False):
    if t < t0:
        return
    u = back_out(min(1, (t - t0) / 0.3))
    ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
    rrect(ctx, -w / 2, -110, w, 260, 28); fs(ctx, "#18181b", 6)
    col = "#ffd23f" if nick_hl and int(t * 6) % 2 == 0 else "#9147ff"
    text(ctx, nick + ":", -w / 2 + 30, -50, 44, col, None, center=False)
    if t_msg_end:
        frac = min(1, max(0, (t - t0) / (t_msg_end - t0)))
        msg = msg[:int(len(msg) * frac)]
    lines, cur = [], ""
    for wd in msg.split():
        if len(cur) + len(wd) > 34:
            lines.append(cur); cur = wd
        else:
            cur = (cur + " " + wd).strip()
    lines.append(cur)
    for i, ln in enumerate(lines[:3]):
        text(ctx, ln, -w / 2 + 30, 10 + i * 50, 42, "#efeff1", None, center=False, bold=False)
    ctx.restore()


def car_screen(ctx, x, y, s):
    rrect(ctx, x - 230 * s, y - 140 * s, 460 * s, 280 * s, 24 * s); fs(ctx, "#111111", 6)
    ctx.rectangle(x - 200 * s, y - 110 * s, 400 * s, 220 * s); ctx.set_source_rgb(*rgb("#cfe6f5")); ctx.fill()
    ctx.set_line_width(26 * s); ctx.set_source_rgb(*rgb("#222222"))
    ctx.arc(x, y + 80 * s, 120 * s, math.pi * 1.1, math.pi * 1.9); ctx.stroke()
    text(ctx, "ÇİN MALI ARABA", x, y - 50 * s, int(36 * s), "#e3261f", INK, 5)


# ------------------------------------------------------------------ sahneler
def s_okuma(ctx, t, ep):   # 0 – 5.6 Hype chat mesajını okuyor
    desk(ctx)
    car_screen(ctx, 790, 560, 0.9)
    hype(ctx, 300, 1260, 1.25, t, ep.M(t), look=(0.5, -0.5))
    chat_box(ctx, t, 0.15, 540, 870, 960, "Nizamettin Ergin",
             "Fiyatı ucuz olması karşılığında her bilgini Çin hükümetine veriyorsun. Veri en değerli şey!",
             t_msg_end=T("dönemde"))


def s_nick(ctx, t, ep):   # 5.6 – 7.0 nick okunuyor
    bg_burst(ctx, "#ffe08a", "#ff7a3d")
    hype(ctx, 540, 1150, 1.6, t, ep.M(t), look=(0, 0.2), wide=1.5)
    t0 = T("Nizamettin")
    if card(ctx, t, t0 - 0.1, 540, 420, 880, 220, "#18181b"):
        u = back_out(min(1, (t - t0 + 0.1) / 0.3))
        ctx.save(); ctx.translate(540, 420); ctx.scale(u, u)
        text(ctx, "NİZAMETTİN ERGİN", 0, 22, 78, "#9147ff", "#ffffff", 6)
        ctx.restore()
        pop_text(ctx, t, T("Ergin"), "?!", 880, 620, 140, "#ffd23f")


def s_makara(ctx, t, ep):   # 7.0 – 11.3 "bak dostum ... makara"
    desk(ctx)
    lean = min(1, (t - T("Bak")) / 0.4)
    hype(ctx, 540, 1080 - 40 * lean, 1.6 + 0.35 * lean, t, ep.M(t), look=(0, 0.15), angry=0.8)
    pop_text(ctx, t, T("makara"), "MAKARA!", 540, 330, 130, "#ffd23f")


def s_cevap(ctx, t, ep):   # 11.3 – 13.7 "tam cevap veriyordum, nick'e bak"
    desk(ctx)
    hype(ctx, 300, 1100, 1.35, t, ep.M(t), look=(0.6, -0.2), angry=0.4)
    t1 = T("Nick'e")
    chat_box(ctx, t, 11.36, 650, 560, 760, "Nizamettin Ergin", "Veri en değerli şey!", nick_hl=t > t1)
    if t > t1:
        pop_text(ctx, t, t1, "NICK'E BAK!", 680, 300, 100, "#ffffff")


def s_tesla(ctx, t, ep):   # 13.7 – 16.0 "Tesla'da da veriyoruz"
    bg_flat(ctx, "#1d2b3a", "#2e4a63")
    car_screen(ctx, 300, 520, 0.8)
    rrect(ctx, 560, 380, 420, 280, 24); fs(ctx, "#e8e8e8", 6)
    text(ctx, "TESLA", 770, 540, 90, "#e3261f", INK, 8)
    # veri okları
    for k in range(4):
        ph = (t * 1.2 + k / 4) % 1
        ctx.set_source_rgba(0.3, 0.9, 1, 1 - ph)
        ell(ctx, 300 + ph * 0, 700 + ph * 300, 16, 16); ctx.fill()
        ell(ctx, 770, 700 + ph * 300, 16, 16); ctx.fill()
    text(ctx, "ÇİN", 300, 1080, 70, "#ffd23f", INK, 8)
    pop_text(ctx, t, T("Elon"), "ELON MUSK", 770, 1080, 70, "#ffd23f")
    hype(ctx, 540, 1330, 0.95, t, ep.M(t), look=(0, -0.4), smile=0.2)


def s_babam(ctx, t, ep):   # 16.1 – 21.6 babamın adı soyadını almış
    bg_flat(ctx, "#f4e3c1", "#d9c49a")
    # aile fotoğrafı çerçevesi
    rrect(ctx, 80, 190, 440, 520, 20); fs(ctx, "#8a5a2b", 10)
    rrect(ctx, 115, 225, 370, 400, 10); fs(ctx, "#cfe3f0", 4)
    head(ctx, 300, 430, 1.05, "#e3b08c", 0, (0, 0), hair="short", moustache=True, smile=0.5)
    text(ctx, "BABAM", 300, 675, 48, "#ffffff", INK, 7)
    # chat kullanıcısı
    t1 = T("babamın")
    chat_box(ctx, t, t1, 760, 450, 560, "Nizamettin E.", "Bilgi paylaşmayın")
    t2 = T("adı", after=17.5)
    if t > t2:
        u = back_out(min(1, (t - t2) / 0.3))
        ctx.save(); ctx.translate(540, 790); ctx.scale(u, u)
        ctx.set_source_rgb(*rgb("#e3261f")); ctx.set_line_width(14)
        ctx.move_to(-220, -20); ctx.line_to(220, -20); ctx.stroke()
        for sg in (-1, 1):
            ctx.move_to(sg * 220, -20); ctx.line_to(sg * 190, -50); ctx.move_to(sg * 220, -20); ctx.line_to(sg * 190, 10); ctx.stroke()
        ctx.restore()
        pop_text(ctx, t, t2, "AYNI İSİM!", 540, 880, 100, "#e3261f")
    shake = 8 * math.sin(t * 40) if t > T("Babamın", after=19.9) else 0
    hype(ctx, 540 + shake, 1180, 1.3, t, ep.M(t), look=(0, -0.3), wide=1.3, angry=0.5, sweat=t > 19.9)


def s_ogut(ctx, t, ep):   # 21.6 – 28.4 sahte baba chat'te öğüt veriyor (Hype taklit ediyor)
    bg_flat(ctx, "#2b2d42", "#3c3f5c")
    rrect(ctx, 40, 1120, 600, 70, 10); fs(ctx, "#555555", 5)   # klavye
    dad(ctx, 330, 980, 1.25, t, wag=True)
    msgs = [("verinizi", "Verinizi vermeyin!"), ("Kendinizi", "Kendinizi paylaşmayın!"), ("Bilgi", "Bilgi paylaşmayın!")]
    for i, (tok, m) in enumerate(msgs):
        t0 = T(tok, after=21.5)
        if t >= t0:
            u = back_out(min(1, (t - t0) / 0.25))
            ctx.save(); ctx.translate(540, 180 + i * 170); ctx.scale(u, u)
            rrect(ctx, -490, -70, 980, 145, 24); fs(ctx, "#18181b", 5)
            text(ctx, "Nizamettin Ergin:", -460, -15, 40, "#9147ff", None, center=False)
            text(ctx, m, -460, 45, 50, "#ffffff", None, center=False)
            ctx.restore()
    # köşede Hype (konuşan o)
    ctx.save(); ctx.arc(860, 1300, 190, 0, 2 * math.pi); ctx.clip()
    desk(ctx); hype(ctx, 860, 1330, 0.9, t, ep.M(t), look=(-0.5, -0.3), angry=0.6)
    ctx.restore()
    ctx.arc(860, 1300, 190, 0, 2 * math.pi); ctx.set_source_rgb(*rgb("#ffffff")); ctx.set_line_width(10); ctx.stroke()
    pop_text(ctx, t, T("yazar"), "YAZAR MI YA?", 700, 720, 80, "#ffd23f")


def s_sinir(ctx, t, ep):   # 28.4 – 32.4 babam gibi takılıyor, sinirleniyorum
    bg_burst(ctx, "#ff6a4d", "#7a0e0e")
    hype(ctx, 540, 1100, 1.75, t, ep.M(t), look=(0, 0.1), angry=1.0, sweat=True)
    if t > T("sinirleniyorum"):
        for k in range(2):
            ph = (t * 1.6 + k / 2) % 1
            ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - ph))
            ell(ctx, 330 + k * 420, 600 - ph * 220, 60 + 40 * ph, 50 + 30 * ph); ctx.fill()
    pop_text(ctx, t, T("Babam", after=28), "BABA GİBİ TAKILIYOR", 540, 330, 76, "#ffffff")


def s_final(ctx, t, ep):   # 32.4 – son: yüzleşme
    ctx.set_source_rgb(*rgb("#2b2d42")); ctx.paint()
    desk(ctx)
    ctx.save(); ctx.rectangle(W / 2, 0, W / 2, H); ctx.clip()
    bg_flat(ctx, "#4a3b2f", "#5d4a3a"); ctx.restore()
    ctx.set_source_rgb(*rgb("#ffffff")); ctx.rectangle(W / 2 - 6, 0, 12, 1480); ctx.fill()
    hype(ctx, 280, 1000, 1.05, t, ep.M(t), look=(0.6, 0), angry=0.9)
    dad(ctx, 800, 1000, 1.05, t, wag=t < T("niye"), stamp=max(0, t - T("babam", after=35.5)))
    pop_text(ctx, t, T("niye"), "NİYE BABAM OLUYORSUN?", 540, 330, 66, "#ffd23f")


SCENES = [(0, s_okuma), (5.55, s_nick), (6.95, s_makara), (11.3, s_cevap), (13.72, s_tesla),
          (16.05, s_babam), (21.58, s_ogut), (28.4, s_sinir), (32.3, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
