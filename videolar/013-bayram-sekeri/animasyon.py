import sys, math
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *

# kaynak: src.mp4 4.6-23.72, 31.8-35.45, 38.05-44.4, 51.55-55.6 (kes.py ile)
FIX = {"doğru": "", "ama": "", "Evet": "Evet!", "gitmiştik": "gitmiştik.", "kestiler": "kestiler.", "dediler": "dediler.",
       "Vermedik": "Vermedik.", "çekti": "çekti.", "bıraktık": "bıraktık.", "veriyor": "veriyor.",
       "evet": "", "vardı": "vardı.", "biz": "biz.", "etmiştik": "etmiştik."}
ep = Episode("/home/claude/aday2/C1/src_cut.mp4", "/home/claude/aday2/C1/tr_cut.json", 33.1, FIX)
for _w in ep.words:   # cümle sonları (konuşmacı değişimi)
    if 20.8 < _w[0] < 20.95 or 14.7 < _w[0] < 14.8:
        _w[2] = _w[2].rstrip(".") + "."
ep.chunks = caption_chunks(ep.words, 4, 1.6)
HOOK = ("Şeker için bıçak çekildi…", "kardeşleri NEREYE koştu?")
T = ep.wt

# Konuşmacılar: H = sunucu, geri kalan = Esra (anlatan)
H_IV = [(0.0, 1.27), (9.9, 10.62), (16.62, 18.3), (20.98, 24.75), (29.2, 33.2)]


def is_h(t):
    return any(a <= t <= b for a, b in H_IV)


def ME(t):
    return 0.0 if is_h(t) else ep.M(t)


def MH(t):
    return ep.M(t) if is_h(t) else 0.0


ESKIN = "#efc3a0"
HAIR = "#17110e"


def esra(ctx, x, y, s, t, m, look=(0, 0), smile=0.4, wide=1.0, mic=True):
    ell(ctx, x, y - 5 * s, 112 * s, 150 * s); ctx.set_source_rgb(*rgb(HAIR)); ctx.fill()
    body(ctx, x, y + 70 * s, s, "#1d1d22")
    head(ctx, x, y - 30 * s, s, ESKIN, m, look, blush=True, smile=smile, wide=wide)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.move_to(-96, 0); ctx.curve_to(-104, -140, 100, -140, 96, 0)
    ctx.curve_to(70, -90, -20, -95, -60, -60); ctx.curve_to(-80, -40, -90, -20, -96, 0)
    ctx.set_source_rgb(*rgb(HAIR)); ctx.fill()
    ctx.restore()
    if mic:
        ctx.save(); ctx.translate(x - 60 * s, y + 60 * s); ctx.scale(s, s); ctx.rotate(0.3)
        rrect(ctx, -12, -10, 24, 110, 8); fs(ctx, "#222222", 4); ell(ctx, 0, -20, 24, 28); fs(ctx, "#555555", 4)
        ctx.restore()


def host(ctx, x, y, s, t, m, look=(0, 0), smile=0.6, stand=False):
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
    if stand:   # anlatırken kollar iki yana
        for sg in (-1, 1):
            ctx.save(); ctx.translate(x + sg * 170 * s, y + 40 * s + math.sin(t * 9 + sg) * 20 * s); ctx.scale(s, s)
            ell(ctx, 0, 0, 30, 34); fs(ctx, "#e2a97f", 5); ctx.restore()


def girl(ctx, x, y, s, t, m=0.0, look=(0, 0), shirt="#e84c8b", hair="#3b2416", wide=1.0, smile=0.4,
         run=0.0, bag=None, angry=0.0, bandana=None, arms_out=0.0, kneel=False, closed=False):
    """Çizgi çocuk (y = boyun). run>0 koşma, bag = şeker torbası rengi."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ph = t * 18 * run
    if not kneel:
        for sg in (-1, 1):   # bacaklar
            a = math.sin(ph + (0 if sg < 0 else math.pi)) * 0.6 * run
            ctx.save(); ctx.translate(sg * 40, 250); ctx.rotate(a)
            rrect(ctx, -18, 0, 36, 120, 14); fs(ctx, "#2f3b5c", 5)
            ell(ctx, 10, 125, 34, 18); fs(ctx, "#222222", 4)
            ctx.restore()
    else:
        ell(ctx, 0, 270, 130, 40); fs(ctx, "#2f3b5c", 5)
    ctx.restore()
    ell(ctx, x, y - 20 * s, 112 * s, 130 * s); ctx.set_source_rgb(*rgb(hair)); ctx.fill()
    for sg in (-1, 1):   # örgüler
        ell(ctx, x + sg * 112 * s, y + 10 * s + math.sin(ph) * 6 * s, 30 * s, 50 * s); fs(ctx, hair, 4)
    body(ctx, x, y + 70 * s, s, shirt)
    head(ctx, x, y - 30 * s, s, "#f4c8a4", m, look, blush=True, smile=smile, wide=wide, angry=angry, closed=closed)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.move_to(-95, -10); ctx.curve_to(-100, -138, 100, -138, 95, -10)
    ctx.curve_to(40, -80, -40, -90, -95, -10); ctx.set_source_rgb(*rgb(hair)); ctx.fill()
    if bandana:
        ctx.move_to(-96, -40); ctx.curve_to(-60, -110, 60, -110, 96, -40); ctx.line_to(96, -60)
        ctx.curve_to(60, -125, -60, -125, -96, -60); ctx.close_path(); fs(ctx, bandana, 4)
        ell(ctx, 105, -45, 22, 14); fs(ctx, bandana, 4)
    ctx.restore()
    if bag:
        ctx.save(); ctx.translate(x + 120 * s, y + 200 * s + math.sin(ph) * 8 * s); ctx.scale(s, s)
        ctx.move_to(-45, -40); ctx.line_to(45, -40); ctx.line_to(55, 70); ctx.line_to(-55, 70); ctx.close_path(); fs(ctx, bag, 5)
        for k, c in enumerate(("#ffd23f", "#e3261f", "#3ba55d")):
            ell(ctx, -25 + k * 25, -48, 16, 10); fs(ctx, c, 3)
        ctx.restore()
    if arms_out > 0:
        for sg in (-1, 1):
            ctx.save(); ctx.translate(x + sg * (130 + 90 * arms_out) * s, y + 110 * s); ctx.scale(s, s)
            ell(ctx, 0, 0, 30, 30); fs(ctx, "#f4c8a4", 5); ctx.restore()
    if kneel:   # dua eden eller
        ctx.save(); ctx.translate(x, y + 150 * s); ctx.scale(s, s)
        for sg in (-1, 1):
            ell(ctx, sg * 40, 0, 36, 46); fs(ctx, "#f4c8a4", 5)
        ctx.restore()


def knife(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(rot)
    rrect(ctx, -14, 0, 28, 80, 8); fs(ctx, "#6b3e1f", 5)
    ctx.move_to(-16, 0); ctx.line_to(-16, -150); ctx.curve_to(-10, -175, 16, -160, 16, -120); ctx.line_to(16, 0); ctx.close_path()
    fs(ctx, "#dfe6ee", 5)
    ctx.restore()


def candy(ctx, x, y, s, col, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(rot)
    for sg in (-1, 1):
        ctx.move_to(sg * 30, 0); ctx.line_to(sg * 62, -22); ctx.line_to(sg * 62, 22); ctx.close_path(); fs(ctx, col, 4)
    ell(ctx, 0, 0, 36, 26); fs(ctx, col, 5)
    ctx.set_source_rgba(1, 1, 1, 0.6); ell(ctx, -10, -8, 10, 6); ctx.fill()
    ctx.restore()


def mosque(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -200, -160, 400, 160, 6); fs(ctx, "#f1ead8", 6)
    ctx.arc(0, -160, 130, math.pi, 2 * math.pi); ctx.close_path(); fs(ctx, "#7fb7d9", 6)
    ctx.move_to(0, -290); ctx.line_to(0, -330); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(0, -345, 14, 0.6, 2 * math.pi - 0.6); ctx.stroke()
    for mx in (-260, 260):
        rrect(ctx, mx - 22, -430, 44, 430, 6); fs(ctx, "#f1ead8", 6)
        ctx.move_to(mx - 26, -430); ctx.line_to(mx, -520); ctx.line_to(mx + 26, -430); ctx.close_path(); fs(ctx, "#7fb7d9", 5)
        ctx.rectangle(mx - 32, -300, 64, 16); fs(ctx, "#d8cdb1", 4)
    ctx.arc(0, -40, 50, math.pi, 2 * math.pi); ctx.line_to(50, 0); ctx.line_to(-50, 0); ctx.close_path(); fs(ctx, "#8b5a2b", 5)
    ctx.restore()


def house(ctx, x, y, s, col="#f0b37e"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-120, -160, 240, 160); fs(ctx, col, 6)
    ctx.move_to(-150, -160); ctx.line_to(0, -270); ctx.line_to(150, -160); ctx.close_path(); fs(ctx, "#c0392b", 6)
    ctx.rectangle(-30, -90, 60, 90); fs(ctx, "#8b5a2b", 5)
    ctx.restore()


# ------------------------------------------------------------------ arka planlar
def street(ctx, col="#ffd9a0"):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *rgb("#8fd3ff")); g.add_color_stop_rgb(0.55, *rgb(col))
    ctx.set_source(g); ctx.paint()
    for i, (hx, c) in enumerate(((140, "#f6c28b"), (420, "#e9a27a"), (700, "#f3d07c"), (980, "#d99870"))):
        ctx.rectangle(hx - 130, 620 - (i % 2) * 80, 260, 700); fs(ctx, c, 6)
        for wy in (720, 900):
            rrect(ctx, hx - 80, wy - (i % 2) * 80, 60, 80, 6); fs(ctx, "#bfe3f5", 4)
            rrect(ctx, hx + 20, wy - (i % 2) * 80, 60, 80, 6); fs(ctx, "#bfe3f5", 4)
    ctx.set_source_rgb(*rgb("#c9b79c")); ctx.rectangle(0, 1250, W, 670); ctx.fill()
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6); ctx.move_to(0, 1250); ctx.line_to(W, 1250); ctx.stroke()
    for k in range(6):   # bayram bayrakları
        x0 = k * 200
        ctx.move_to(x0, 560); ctx.line_to(x0 + 60, 620); ctx.line_to(x0 + 120, 560); ctx.close_path()
        fs(ctx, ("#e3261f", "#ffd23f", "#3ba55d")[k % 3], 4)
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(4); ctx.move_to(0, 560); ctx.line_to(W, 560); ctx.stroke()


def inset_esra(ctx, t):
    """Sol altta yuvarlak çerçevede anlatan Esra (bugünkü hâli)."""
    ctx.save(); ctx.arc(140, 700, 110, 0, 2 * math.pi); ctx.clip()
    ctx.set_source_rgb(*rgb("#2a1f4d")); ctx.paint()
    esra(ctx, 140, 715, 0.56, t, ME(t), look=(0.3, 0), mic=False)
    ctx.restore()
    ctx.arc(140, 700, 110, 0, 2 * math.pi); ctx.set_source_rgb(*rgb("#ffd23f")); ctx.set_line_width(10); ctx.stroke()


def shake(ctx, t, t0, amp=18, dur=0.4):
    if t0 <= t < t0 + dur:
        k = 1 - (t - t0) / dur
        ctx.translate(math.sin(t * 90) * amp * k, math.cos(t * 70) * amp * k)


# ------------------------------------------------------------------ sahneler
def s_soru(ctx, t, ep):          # sunucu: bize anlatmak istediğin bir şey var mı balım?
    bg_stage(ctx)
    z = 1.0 + 0.12 * ease(t / 1.3)
    ctx.save(); ctx.translate(540, 1000); ctx.scale(z, z); ctx.translate(-540, -1000)
    host(ctx, 330, 1060, 1.0, t, MH(t), look=(0.6, 0), smile=0.8)
    esra(ctx, 790, 1080, 1.0, t, ME(t), look=(-0.5, 0), smile=0.5)
    ctx.restore()


def s_bayram(ctx, t, ep):        # bayramlarda şeker toplamaya — iki ablam, ben, kuzenim
    street(ctx)
    pop_text(ctx, t, T("Bayramlarda"), "BAYRAM!", 540, 470, 120, "#e3261f")
    kids = [(190, "#7a5bd6", "ABLA", "ablam"), (430, "#3ba55d", "ABLA", "ablam"),
            (650, "#e84c8b", "BEN", "ben"), (880, "#f39c12", "KUZEN", "kuzenim")]
    t_in = T("Bayramlarda")
    for i, (kx, sh, lab, tok) in enumerate(kids):
        k = ease((t - t_in - i * 0.15) / 0.6)
        x = kx - (1 - k) * 700
        sc = 0.8 if lab == "ABLA" else 0.68
        yy = 960 if lab == "ABLA" else 1010
        girl(ctx, x, yy + abs(math.sin(t * 7 + i)) * -14, sc, t, look=(0.3, 0), shirt=sh, run=0.4,
             bag="#ffffff" if t > T("şeker") else None, smile=0.8)
        tl = T(tok, after=T("İki") - 0.1) if tok != "ablam" else T("ablam") + (0 if i == 0 else 0.15)
        pop_text(ctx, t, tl, lab, x, yy - 190 * sc - 40, 46, "#ffffff")
    if t > T("şeker"):
        for k in range(7):
            ph = (t * 0.8 + k / 7) % 1
            candy(ctx, 80 + k * 150, 680 + ph * 500, 0.8, ("#e3261f", "#ffd23f", "#3ba55d", "#7a5bd6")[k % 4], t * 3 + k)
    inset_esra(ctx, t)


def s_cete(ctx, t, ep):          # Antep'in çete gibi kızları yolumuzu kestiler — şekerlerinizi verin
    street(ctx, "#e8b98a")
    t0 = T("çete")
    ctx.save(); shake(ctx, t, T("kestiler"), 20)
    for i, kx in enumerate((110, 290, 460)):   # bizimkiler solda
        girl(ctx, kx, 1030, 0.66, t, look=(1, 0), shirt=("#7a5bd6", "#3ba55d", "#e84c8b")[i], bag="#ffffff",
             wide=1.0 + (0.5 if t > T("kestiler") else 0), smile=0.0)
    k = ease((t - t0 + 0.4) / 0.6)
    for i, kx in enumerate((700, 860, 1010)):  # çete sağdan
        x = kx + (1 - k) * 600
        speak = i == 1 and T("Şekerlerinizi") <= t < T("dediler")
        girl(ctx, x, 990 - (40 if i == 1 else 0), 0.72, t, m=ep.M(t) if speak else 0.0, look=(-1, 0), shirt="#2d2d2d",
             angry=0.9, smile=-0.6, bandana="#c0392b", hair="#1a1210")
    ctx.restore()
    pop_text(ctx, t, t0, "ANTEP ÇETESİ", 540, 450, 96, "#ffd23f")
    if t > T("kestiler"):
        ctx.save(); ctx.translate(585, 1180); ctx.rotate(-0.05)
        rrect(ctx, -60, -50, 120, 100, 14); fs(ctx, "#e3261f", 6); text(ctx, "DUR", 0, 18, 46, "#ffffff", None)
        ctx.restore()
    if t > T("Şekerlerinizi"):
        u = back_out((t - T("Şekerlerinizi")) / 0.3)
        ctx.save(); ctx.translate(700, 640); ctx.scale(u, u)
        bubble(ctx, 0, 0, 560, 150, tail_to=(120, 190))
        text(ctx, "ŞEKERLERİ VERİN!", 0, 18, 52, INK, None)
        ctx.restore()
    inset_esra(ctx, t)


def s_verdiniz(ctx, t, ep):      # sunucu: verdiniz mi? — Esra: vermedik
    tv = T("Vermedik")
    if t < tv:
        bg_stage(ctx)
        host(ctx, 540, 1060, 1.3, t, MH(t), look=(0.3, 0), smile=0.3)
        pop_text(ctx, t, T("Verdiniz"), "VERDİNİZ Mİ?", 540, 420, 100, "#ffd23f")
    else:
        bg_burst(ctx, "#ffe08a", "#e08a1e")
        esra(ctx, 540, 1060, 1.3, t, ME(t), look=(0, 0), smile=0.2)
        for k in range(3):   # kafa sallama hareketi gibi çizgiler
            ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(8)
            ctx.arc(540, 960, 230 + k * 30, math.pi * (1.15 + 0.05 * math.sin(t * 20)), math.pi * 1.3); ctx.stroke()
        pop_text(ctx, t, tv, "VERMEDİK!", 540, 420, 120, "#e3261f")


def s_bicak(ctx, t, ep):         # sonra birisi bıçak çekti
    tb = T("bıçak")
    bg_burst(ctx, "#ff9a7a", "#6e1010") if t > tb else street(ctx, "#e8b98a")
    ctx.save(); shake(ctx, t, tb, 30, 0.6)
    for i, kx in enumerate((120, 300, 480)):
        girl(ctx, kx, 1030, 0.66, t, look=(1, -0.2), shirt=("#7a5bd6", "#3ba55d", "#e84c8b")[i], bag="#ffffff",
             wide=1.6 if t > tb else 1.0, smile=-0.5)
    girl(ctx, 830, 940, 0.82, t, look=(-1, 0), shirt="#2d2d2d", angry=1.0, smile=-0.8, bandana="#c0392b", hair="#1a1210")
    if t > tb:
        u = back_out((t - tb) / 0.3)
        knife(ctx, 680, 1080 - 60 * u, 1.1 * u, -0.5)
        a = max(0, 1 - (t - tb - 0.2) / 0.6)
        ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(8)
        for k in range(8):
            ang = k * math.pi / 4
            ctx.move_to(620 + 40 * math.cos(ang), 900 + 40 * math.sin(ang)); ctx.line_to(620 + 110 * math.cos(ang), 900 + 110 * math.sin(ang)); ctx.stroke()
    ctx.restore()
    pop_text(ctx, t, tb, "BIÇAK!!!", 540, 450, 140, "#ffffff")
    inset_esra(ctx, t)


def s_abla(ctx, t, ep):          # ablam: koşun annemlere haber verin — biz üçümüz ablamı orada bıraktık
    tr_ = T("Biz", after=14.8)
    street(ctx, "#e8b98a")
    girl(ctx, 960, 960, 0.7, t, look=(-1, 0), shirt="#2d2d2d", angry=1.0, smile=-0.8, bandana="#c0392b", hair="#1a1210")
    knife(ctx, 860, 1050, 0.6, -0.4)
    speak = T("koşun") - 0.05 <= t < T("dedi", after=14.6) + 0.3
    girl(ctx, 650, 940, 0.85, t, m=ep.M(t) if speak else 0.0, look=(-0.6, 0), shirt="#7a5bd6", arms_out=1.0, smile=0.0, angry=0.3)
    if t > T("koşun"):
        u = back_out((t - T("koşun")) / 0.3)
        ctx.save(); ctx.translate(620, 640); ctx.scale(u, u)
        bubble(ctx, 0, 0, 560, 190, tail_to=(40, 210))
        text(ctx, "KOŞUN!", 0, -14, 62, "#e3261f", None)
        text(ctx, "ANNEME SÖYLEYİN!", 0, 52, 46, INK, None)
        ctx.restore()
    k = ease((t - tr_) / 1.0) if t > tr_ else 0.0
    for i in range(3):
        x = 400 - i * 150 - k * 1000
        girl(ctx, x, 1040, 0.62, t, look=(-1, 0), shirt=("#3ba55d", "#e84c8b", "#f39c12")[i], bag="#ffffff",
             run=1.0 if t > tr_ else 0.0, wide=1.3, smile=0.0)
        if t > tr_:
            for d in range(3):
                ctx.set_source_rgba(0.85, 0.8, 0.7, 0.8 - d * 0.25)
                ell(ctx, x + 70 + d * 50, 1430 + (d % 2) * 10, 40 - d * 8, 26 - d * 5); ctx.fill()
    if t > tr_:
        pop_text(ctx, t, T("üçümüz"), "3 KAÇTI, 1 KALDI", 540, 450, 84, "#ffd23f")
    inset_esra(ctx, t)


def s_sor(ctx, t, ep):           # sunucu: şeker için bıçaklanacak mıydınız? — Esra: evet!
    te = T("Evet")
    bg_stage(ctx)
    ctx.set_source_rgb(*rgb(INK)); ctx.rectangle(536, 0, 8, H); ctx.fill()
    ctx.save(); ctx.rectangle(0, 0, 536, H); ctx.clip()
    host(ctx, 270, 1060, 0.95, t, MH(t), look=(0.7, 0), smile=0.2, stand=t < te)
    ctx.restore()
    ctx.save(); ctx.rectangle(544, 0, 536, H); ctx.clip()
    esra(ctx, 810, 1060, 0.95, t, ME(t), look=(-0.7, 0), smile=0.6)
    ctx.restore()
    pop_text(ctx, t, T("Şeker", after=16.5), "ŞEKER İÇİN Mİ?!", 540, 420, 92, "#ffd23f")
    if t > te:
        candy(ctx, 540, 640, 1.6 * back_out((t - te) / 0.3), "#e3261f", math.sin(t * 6) * 0.2)
        pop_text(ctx, t, te, "EVET!", 810, 760, 110, "#3ba55d")


def s_kahraman(ctx, t, ep):      # önümüze geçti ablam siz kaçın dedi — sunucu: ablaya bak, şeker için canını veriyor
    ta = T("Ablaya")
    bg_burst(ctx, "#9ad0ff", "#2f5fb3")
    # pelerin
    ctx.save(); ctx.translate(540, 960)
    wv = math.sin(t * 8) * 30
    ctx.move_to(-90, 0); ctx.curve_to(-200, 200, -260 + wv, 420, -230 + wv, 520); ctx.line_to(230 + wv, 520)
    ctx.curve_to(260 + wv, 420, 200, 200, 90, 0); ctx.close_path(); fs(ctx, "#e3261f", 6)
    ctx.restore()
    speak = T("siz") - 0.05 <= t < T("dedi", after=20.5) + 0.3
    girl(ctx, 540, 930, 0.95, t, m=ep.M(t) if speak else 0.0, look=(0, 0), shirt="#7a5bd6", arms_out=1.0, smile=0.5)
    pop_text(ctx, t, T("Önümüze"), "SİZ KAÇIN!", 540, 420, 110, "#ffffff")
    if t > ta:
        u = back_out((t - ta) / 0.35)
        ctx.save(); ctx.translate(540, 600); ctx.scale(u, u); ctx.rotate(-0.06)
        rrect(ctx, -380, -70, 760, 140, 30); fs(ctx, "#ffd23f", 7)
        text(ctx, "KAHRAMAN ABLA", 0, 22, 62, INK, None)
        ctx.restore()
        ctx.save(); ctx.arc(900, 1330, 130, 0, 2 * math.pi); ctx.clip()
        bg_stage(ctx); host(ctx, 900, 1360, 0.66, t, MH(t), smile=1.0)
        ctx.restore()
        ctx.arc(900, 1330, 130, 0, 2 * math.pi); ctx.set_source_rgb(*rgb("#ffd23f")); ctx.set_line_width(10); ctx.stroke()


def s_yerim(ctx, t, ep):         # sunucu: yerim sizi, tatlısınız
    bg_stage(ctx)
    host(ctx, 540, 1060, 1.3, t, MH(t), look=(0, 0), smile=1.0)
    for k in range(7):
        ph = (t * 0.7 + k / 7) % 1
        x = 140 + k * 135
        y = 1250 - ph * 900
        ctx.save(); ctx.translate(x, y); s = 0.8 + 0.3 * math.sin(t * 4 + k); ctx.scale(s, s)
        ctx.move_to(0, 30); ctx.curve_to(-70, -20, -40, -70, 0, -35); ctx.curve_to(40, -70, 70, -20, 0, 30)
        ctx.set_source_rgba(0.95, 0.25, 0.4, 1 - ph); ctx.fill()
        ctx.restore()
    pop_text(ctx, t, T("tatlısınız"), "TATLISINIZ!", 540, 420, 110, "#ff8fb1")


def s_cami(ctx, t, ep):          # ev uzaktı, yakında cami vardı — biz de gidip dua etmiştik
    tc = T("Biz", after=26.5)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *rgb("#8fd3ff")); g.add_color_stop_rgb(0.6, *rgb("#d8f0c8"))
    ctx.set_source(g); ctx.paint()
    ctx.set_source_rgb(*rgb("#a8cf8a")); ctx.rectangle(0, 1250, W, 670); ctx.fill()
    if t < tc:
        # uzaktaki ev (minicik) ve yakındaki cami
        house(ctx, 920, 760, 0.35)
        if t > T("uzaktı"):
            ctx.save(); ctx.translate(800, 560); rrect(ctx, -170, -40, 340, 80, 14); fs(ctx, "#ffffff", 5)
            text(ctx, "EV: ÇOK UZAK", 0, 14, 40, "#e3261f", None); ctx.restore()
        if t > T("cami") - 0.1:
            u = back_out((t - T("cami") + 0.1) / 0.35)
            ctx.save(); ctx.translate(360, 1250); ctx.scale(u, u); mosque(ctx, 0, 0, 1.0); ctx.restore()
            pop_text(ctx, t, T("cami"), "CAMİ: HEMEN ŞURADA", 540, 420, 70, "#ffffff")
        for i in range(3):
            girl(ctx, 600 + i * 130, 1070, 0.5, t, look=(-1 if t > T("cami") else 1, 0),
                 shirt=("#3ba55d", "#e84c8b", "#f39c12")[i], run=0.8, wide=1.3, bag="#ffffff")
    else:
        mosque(ctx, 540, 1000, 1.05)
        for i in range(3):
            girl(ctx, 310 + i * 230, 1120, 0.52, t, look=(0, -1), shirt=("#3ba55d", "#e84c8b", "#f39c12")[i],
                 kneel=True, closed=t > T("Allah"), smile=0.0)
        if t > T("Allah"):
            u = back_out((t - T("Allah")) / 0.3)
            ctx.save(); ctx.translate(540, 440); ctx.scale(u, u)
            bubble(ctx, 0, 0, 900, 200, tail_to=(0, 260))
            text(ctx, "Allah'ım ablama", 0, -12, 58, INK, None)
            text(ctx, "bir şey olmasın!", 0, 60, 58, "#e3261f", None)
            ctx.restore()
    inset_esra(ctx, t)


def s_final(ctx, t, ep):         # sunucu: ablası yardım çağırıyor, koş diyor — camiye gidip dua ediyor
    tc = T("camiye")
    bg_stage(ctx)
    host(ctx, 540, 1060, 1.15, t, MH(t), look=(0, 0), smile=0.8, stand=True)
    # tabela: ANNE ← / → CAMİ
    ctx.save(); ctx.translate(540, 560)
    if t > T("koş", after=29):
        rrect(ctx, -440, -60, 380, 110, 18); fs(ctx, "#3ba55d", 6)
        text(ctx, "◀ ANNE", -250, 18, 58, "#ffffff", None)
    if t > tc:
        u = back_out((t - tc) / 0.3)
        ctx.save(); ctx.translate(250, 0); ctx.scale(u, u)
        rrect(ctx, -190, -60, 380, 110, 18); fs(ctx, "#ffd23f", 6)
        text(ctx, "CAMİ ▶", 0, 18, 58, INK, None)
        ctx.restore()
    ctx.restore()
    if t > T("koş", after=29) and t < tc:   # anne tabelası çarpı alıyor
        pass
    if t > tc + 0.3:
        ctx.set_source_rgb(*rgb("#e3261f")); ctx.set_line_width(16)
        ctx.move_to(130, 510); ctx.line_to(470, 610); ctx.move_to(130, 610); ctx.line_to(470, 510); ctx.stroke()
    if t > T("dua", after=31.5):
        pop_text(ctx, t, T("dua", after=31.5), "🙏" if False else "DUA EDİYOR!", 540, 400, 96, "#ffffff")


SCENES = [(0, s_soru), (1.27, s_bayram), (5.1, s_cete), (9.9, s_verdiniz), (11.25, s_bicak), (12.68, s_abla),
          (16.62, s_sor), (19.15, s_kahraman), (22.85, s_yerim), (24.82, s_cami), (29.2, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
