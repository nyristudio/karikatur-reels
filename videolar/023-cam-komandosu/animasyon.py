import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7609023345320791303"
FIX = {"***": "", "amcısın": "a**cısın", "canı": "canım"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 32.45, FIX)
HOOK = ("Aldatıldığını nereden öğrendi?", "KONUŞANLAR'DAN!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
HOST = {1, 4, 7, 9, 10, 11, 12, 14, 15}
CAM = {6, 8}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else ("C" if i in CAM else "G")) for i, s in enumerate(segs)]
SEG = [s["w"][0][0] for s in segs]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MG = lambda t: ep.M(t) if who(t) == "G" else 0.0
MC = lambda t: ep.M(t) if who(t) == "C" else 0.0


def girl(ctx, x, y, s, t, m=None, **k):
    """Anlatan: sarışın, gözlüklü, siyah bluz."""
    k.setdefault("shirt", "#1f1f22"); k.setdefault("hair", "#e3c27a"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, MG(t) if m is None else m, **k)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(5)
    for sg in (-1, 1):
        ell(ctx, sg * 34, 0, 30, 26); ctx.stroke()
    ctx.move_to(-6, 0); ctx.line_to(6, 0); ctx.stroke(); ctx.restore()


def camci(ctx, x, y, s, t, m=None, pane=False, kneel=False, ring=False, **k):
    """Camcı: ekose gömlek, sakal, kısa saç."""
    k.setdefault("shirt", "#c94b3a"); k.setdefault("plaid", "#7a2a20")
    yy = y + (120 * s if kneel else 0)
    groom(ctx, x, yy, s, t, MC(t) if m is None else m, **k)
    if pane:
        ctx.save(); ctx.translate(x + 170 * s, yy + 160 * s); ctx.scale(s, s); ctx.rotate(0.08)
        rrect(ctx, -90, -200, 180, 330, 8); ctx.set_source_rgba(0.75, 0.9, 0.95, 0.55); ctx.fill_preserve()
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(7); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(10)
        ctx.move_to(-50, -150); ctx.line_to(-10, -190); ctx.stroke(); ctx.move_to(-60, -100); ctx.line_to(30, -190); ctx.stroke()
        ctx.restore()
    if ring:
        rx, ry = x + 150 * s, yy + 120 * s
        rrect(ctx, rx - 50 * s, ry - 30 * s, 100 * s, 70 * s, 14 * s); fs(ctx, "#b0233a", 5)
        ell(ctx, rx, ry - 40 * s, 26 * s, 26 * s); ctx.set_source_rgb(*rgb("#e3c34a")); ctx.set_line_width(9 * s); ctx.stroke()
        for k2 in range(4):
            a = t * 3 + k2 * 1.57
            text(ctx, "✦", rx + math.cos(a) * 60 * s, ry - 60 * s + math.sin(a) * 40 * s, 30, "#fff3a0", None)


def newgf(ctx, x, y, s, t, **k):
    k.setdefault("shirt", "#2a2a2e"); k.setdefault("hair", "#6b4426"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, 0.0, **k)


def tv(ctx, x, y, s, t, label):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -330, -230, 660, 460, 50); fs(ctx, "#8a5a2b", 8)
    rrect(ctx, -280, -190, 480, 380, 40); fs(ctx, "#2c3e50", 6)
    for k in range(3):
        ell(ctx, 260, -120 + k * 90, 26, 26); fs(ctx, "#d9c29a", 4)
    rrect(ctx, -250, 110, 200, 50, 10); ctx.set_source_rgb(*rgb(PAL["red"])); ctx.fill()
    text(ctx, "CANLI", -150, 148, 30, "#ffffff", None)
    text(ctx, label, -40, -10, 56, "#ffd23f", INK, 6)
    ctx.restore()


def archive(ctx, t):
    """Eski bölüm görüntüsü hissi: köşede ARŞİV etiketi + tarama çizgileri."""
    for y in range(0, H, 8):
        ctx.rectangle(0, y, W, 2); ctx.set_source_rgba(0, 0, 0, 0.06); ctx.fill()
    rrect(ctx, 760, 40, 280, 80, 16); ctx.set_source_rgba(0.78, 0.2, 0.18, 0.95); ctx.fill()
    ell(ctx, 800, 80, 12, 12); ctx.set_source_rgba(1, 1, 1, 0.5 + 0.5 * math.sin(t * 8)); ctx.fill()
    text(ctx, "ESKİ BÖLÜM", 910, 94, 34, "#ffffff", None)


def sofa_bg(ctx, t):
    room_bg(ctx, t)
    rrect(ctx, 60, 1080, 960, 260, 60); fs(ctx, "#6a4c93", 7)
    rrect(ctx, 100, 980, 880, 160, 50); fs(ctx, "#7d5fa8", 6)


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):          # Ben aldatıldığımı sizin program sayesinde öğrendim — Nasıl?
    studio(ctx, t)
    host(ctx, 290, 900, 0.95, t, MH(t), look=(0.6, 0), smile=0.4)
    girl(ctx, 780, 910, 0.95, t, look=(-0.6, 0), smile=-0.2)
    vignette(ctx)
    if t > T("aldatıldığımı", default=0.4) + 0.2 and t > 3.0:
        pop_text(ctx, t, T("aldatıldığımı", default=0.4) + 0.2, "ALDATILDIM!", 780, 520, 90, "#e8433f")


def s_izle(ctx, t, ep):           # Konuşanları açıp izleyeyim, kendime geleyim — bir baktım çocuk teklif etmeye çıkmış
    sofa_bg(ctx, t)
    tb = T("baktım", default=6.9)
    def screen(c):
        pass
    ctx.save(); ctx.translate(540, 520); ctx.scale(0.9, 0.9)
    rrect(ctx, -380, -260, 760, 480, 30); fs(ctx, "#1a1a1a", 8)
    ctx.save(); rrect(ctx, -350, -230, 700, 420, 16); ctx.clip()
    ctx.translate(-540 * 0.42, -960 * 0.42 + 30); ctx.scale(0.42, 0.42)
    studio_bg(ctx)
    if t > tb:
        camci(ctx, 400, 800, 1.0, t, 0.0, kneel=True, ring=True, look=(0.6, -0.2), smile=0.9)
        newgf(ctx, 760, 800, 1.0, t, look=(-0.6, 0), smile=0.9)
    else:
        host(ctx, 540, 820, 1.2, t, 0.0, smile=0.8)
    ctx.restore(); ctx.restore()
    girl(ctx, 540, 1000, 1.0, t, look=(0, -0.4), smile=0.2 if t < tb else -0.5, wide=1.4 if t > tb else 1.0)
    if t < tb:   # mendil + kase
        rrect(ctx, 760, 1160, 120, 90, 14); fs(ctx, "#ffffff", 5)
        pop_text(ctx, t, T("kendime", default=5.0), "KENDİME GELEYİM…", 540, 900, 60, "#ffffff")
    else:
        pop_text(ctx, t, tb, "EVLENME TEKLİFİ?!", 540, 920, 80, "#ffd23f")
    vignette(ctx)


def s_hatay(ctx, t, ep):          # O Hatay'daki çocuk mu? — Evet, camcı.
    studio(ctx, t, 0.6 if t > SEG[5] else 0.0)
    host(ctx, 290, 900, 0.95, t, MH(t), look=(0.6, 0), smile=0.7)
    girl(ctx, 780, 910, 0.95, t, look=(-0.6, 0), smile=0.4)
    vignette(ctx)
    pop_text(ctx, t, T("Hatay", default=10.2), "HATAY'DAKİ ÇOCUK", 540, 460, 74, "#ffffff")
    if t > SEG[5]:
        u = back_out(min(1, (t - SEG[5]) / 0.3))
        ctx.save(); ctx.translate(780, 640); ctx.scale(u, u)
        rrect(ctx, -110, -90, 220, 180, 8); ctx.set_source_rgba(0.75, 0.9, 0.95, 0.7); ctx.fill_preserve()
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(7); ctx.stroke()
        text(ctx, "CAMCI", 0, 18, 50, PAL["navy"], None); ctx.restore()


def s_camci(ctx, t, ep):          # (eski bölüm) Cam işiyle uğraşıyorum — Camcı ha — Sülalemizin hepsi camcı
    studio(ctx, t)
    ts = T("Sülalemizin", default=15.0)
    if t < ts:
        host(ctx, 280, 900, 0.95, t, MH(t), look=(0.6, 0), smile=0.6)
        camci(ctx, 720, 900, 0.95, t, pane=True, look=(-0.6, 0), smile=0.7)
        pop_text(ctx, t, SEG[6], "CAM İŞİ", 720, 470, 80, "#ffd23f")
    else:
        for i in range(5):
            xx = 120 + i * 210; ph = math.sin(t * 5 + i) * 10
            camci(ctx, xx, 920 + ph, 0.55, t, MC(t) if i == 2 else 0.0, pane=True, look=(0, 0), smile=0.8)
        pop_text(ctx, t, ts, "SÜLALECEK CAMCI!", 540, 470, 80, "#ffd23f")
    vignette(ctx); archive(ctx, t)


def s_arada(ctx, t, ep):          # Sen a**cısın kardeşim arada
    studio(ctx, t, 1.0)
    host(ctx, 300, 880, 1.05, t, MH(t), look=(0.6, 0), smile=0.9, laugh=t > SEG[9] + 1.0)
    camci(ctx, 760, 900, 0.95, t, 0.0, pane=True, look=(-0.6, 0), smile=0.3, wide=1.3)
    vignette(ctx); archive(ctx, t)
    pop_text(ctx, t, SEG[9] + 0.3, "ARADA BİR KAÇAMAK!", 540, 460, 70, "#ffffff")


def s_heyecan(ctx, t, ep):        # Zaten heyecanlısın — Kaçıncı bu artık ne heyecanı — Her sene evleniyorsun
    th = T("Her", default=21.1)
    studio(ctx, t, 1.0 if t > th + 0.6 else 0.3)
    camci(ctx, 560, 900, 0.95, t, 0.0, kneel=True, ring=True, look=(0.3, 0), smile=0.8)
    if t < th:
        host(ctx, 230, 880, 0.9, t, MH(t), look=(0.6, 0), smile=0.8)
        pop_text(ctx, t, T("Kaçıncı", default=19.6), "KAÇINCI BU?!", 560, 440, 90, "#ffd23f")
    else:
        # takvim: her yıl bir yüzük
        for i, yr in enumerate(("2023", "2024", "2025")):
            u = back_out(min(1, max(0, (t - th - i * 0.35) / 0.3)))
            if u <= 0:
                continue
            ctx.save(); ctx.translate(200 + i * 340, 400); ctx.scale(u, u)
            rrect(ctx, -140, -120, 280, 240, 18); fs(ctx, "#ffffff", 6)
            ctx.rectangle(-140, -120, 280, 66); ctx.set_source_rgb(*rgb(PAL["red"])); ctx.fill()
            text(ctx, yr, 0, -72, 40, "#ffffff", None)
            ell(ctx, 0, 40, 40, 40); ctx.set_source_rgb(*rgb("#e3c34a")); ctx.set_line_width(12); ctx.stroke()
            ctx.restore()
        pop_text(ctx, t, th + 0.5, "HER SENE TEKLİF!", 540, 650, 84, "#ffffff")
    vignette(ctx); archive(ctx, t)


def s_mesaj(ctx, t, ep):          # Bir de bana diyor ki: evin önüne geldiğimde 10 dakika in yeter
    bg_flat(ctx, "#20263b")
    for k in range(40):
        ctx.set_source_rgba(1, 1, 0.85, 0.5 + 0.5 * math.sin(t * 3 + k)); ell(ctx, (k * 137) % W, (k * 71) % 700, 3, 3); ctx.fill()
    rrect(ctx, 520, 300, 520, 1000, 10); fs(ctx, "#8a6a52", 7)               # apartman
    for r in range(4):
        for c in range(2):
            on = (r + c) % 2 == 0
            rrect(ctx, 580 + c * 230, 360 + r * 220, 170, 150, 8); fs(ctx, "#ffe08a" if on else "#3a3f55", 5)
    ctx.rectangle(0, 1300, W, 620); ctx.set_source_rgb(*rgb("#3c3a3f")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)
    camci(ctx, 280, 980, 0.9, t, 0.0, look=(0.5, -0.6), smile=0.9, pane=True)
    vignette(ctx)
    t10 = T("10", default=27.5)
    def msg(c):
        c.set_source_rgb(*rgb("#ece5dd")); c.paint()
        rrect(c, -150, -290, 300, 70, 0); fs(c, "#075e54", 0)
        text(c, "Camcı", 0, -245, 30, "#ffffff", None)
        rrect(c, -130, -150, 260, 120, 18); fs(c, "#ffffff", 3)
        text(c, "Evin önündeyim", 0, -100, 26, INK, None)
        if t > t10 - 0.3:
            rrect(c, -130, 0, 260, 130, 18); fs(c, "#dcf8c6", 3)
            text(c, "10 dk in", 0, 50, 34, INK, None); text(c, "yeter!", 0, 100, 34, INK, None)
    phone_photo(ctx, 800, 640, 0.85, t, SEG[13] + 0.4, msg)
    if t > T("istemiyorum", default=26.0):
        pop_text(ctx, t, T("istemiyorum", default=26.0), "ÇOK ŞEY İSTEMİYOR!", 540, 1250, 72, "#ffd23f")


def s_final(ctx, t, ep):          # Çok şey istemiyorum senden — Çok şey istemiyor, kırma canım
    studio(ctx, t, 1.0)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=1.0, laugh=t > ep.end - 1.4)
    girl(ctx, 780, 910, 0.95, t, m=0.0, look=(-0.6, 0), smile=0.9)
    vignette(ctx)
    pop_text(ctx, t, T("kırma", default=31.0), "KIRMA CANIM 😅", 540, 460, 86, "#ffd23f")
    if t > ep.end - 1.6:
        text(ctx, "Sen olsan inip konuşur muydun?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[2] - 0.05, s_izle), (SEG[4] - 0.05, s_hatay), (SEG[6] - 0.05, s_camci),
          (SEG[9] - 0.05, s_arada), (SEG[10] - 0.05, s_heyecan), (SEG[13] - 0.05, s_mesaj), (SEG[15] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
