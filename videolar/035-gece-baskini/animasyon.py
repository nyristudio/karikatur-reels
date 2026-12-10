import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/tmp/claude-0/e33"
FIX = {"çilingi": "çilingir", "storiesine": "storisine", "Barıştığınız": "Barıştınız", "hamile": "hâlâ",
       "içkiniz": "misiniz"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 52.97, FIX)
# "Barıştınız, şu anda hâlâ mi misiniz?" → tek kelime düzeltmesi: "mi" yalnız bu cümlede
for w in ep.words:
    if 47.0 <= w[0] <= 48.2 and w[2] == "mi":
        w[2] = "beraber"
ep.chunks = caption_chunks(ep.words, 4, 1.6)
HOOK = ("Sevgilisi bir kızı takip etti…", "GECE 12'DE KAPIYA DAYANDI!")
segs = json.load(open(D + "/tr_cut.json"))
HST = {0, 24, 25, 28, 29, 31, 32, 33}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HST else "K") for i, s in enumerate(segs)]
SEG = [s["w"][0][0] for s in segs]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MK = lambda t: ep.M(t) if who(t) == "K" else 0.0


# ------------------------------------------------------------------ karakterler
def elif_(ctx, x, y, s, t, m=None, phone=False, walk=0.0, **k):
    """Anlatan: uzun siyah saç, beyaz tüylü ceket, siyah tayt."""
    k.setdefault("shirt", "#f3efe6"); k.setdefault("hair", "#1d1513"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, MK(t) if m is None else m, **k)
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)               # tüylü yaka
    for i in range(9):
        a = math.pi * (0.95 + i * 0.14)
        ell(ctx, math.cos(a) * 130, 30 + math.sin(a) * 50 + 40, 34, 30); fs(ctx, "#fbf8f1", 3)
    ctx.restore()
    if phone:
        phone_hand(ctx, x + 95 * s, y - 40 * s, s * 1.2, 1, "#2f3640", "#f0c6a4")


def sevgili(ctx, x, y, s, t, look=(0, 0), smile=0.2, phone=False, pizza=False, **k):
    legs(ctx, x, y + 300 * s, s, "#2e3440")
    man(ctx, x, y, s, t, 0.0, look, shirt="#3d6fa8", hair="short", moustache=False, beard=True, smile=smile, **k)
    if phone:
        phone_hand(ctx, x - 95 * s, y - 40 * s, s * 1.2, -1, "#2f3640", "#e9b48f")
    if pizza:                                                                # elde pizza dilimi
        ctx.save(); ctx.translate(x + 150 * s, y + 90 * s + 8 * math.sin(t * 4) * s); ctx.scale(s, s); ctx.rotate(-0.5)
        ctx.move_to(-50, -60); ctx.line_to(50, -60); ctx.line_to(0, 90); ctx.close_path(); fs(ctx, "#f2c14e", 5)
        ctx.rectangle(-55, -75, 110, 22); fs(ctx, "#c98a3d", 4)
        for px, py in ((-15, -30), (15, -20), (0, 15)):
            ell(ctx, px, py, 11, 11); ctx.set_source_rgb(*rgb("#c8553d")); ctx.fill()
        ctx.restore()
        ell(ctx, x + 140 * s, y + 130 * s, 26 * s, 26 * s); fs(ctx, "#e9b48f", 5)


def steam(ctx, x, y, s, t, k=1.0):
    for i in range(6):
        ph = (t * 1.6 + i / 6) % 1
        ctx.set_source_rgba(0.95, 0.95, 0.95, 0.85 * (1 - ph) * k)
        sg = -1 if i % 2 else 1
        ell(ctx, x + sg * (90 + ph * 60) * s, y - ph * 200 * s, (24 + 30 * ph) * s, (20 + 24 * ph) * s); ctx.fill()


def red_face(ctx, x, y, s, a):
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ell(ctx, 0, 10, 100, 110); ctx.set_source_rgba(0.9, 0.2, 0.15, 0.35 * a); ctx.fill(); ctx.restore()


# ------------------------------------------------------------------ arka planlar
def street_bg(ctx, t):
    sky_bg(ctx)
    for i, (bx, bw, bh, col) in enumerate(((-20, 300, 900, "#c98f6a"), (270, 280, 1000, "#d9b98a"),
                                            (540, 300, 880, "#b8826b"), (830, 290, 960, "#cfa77a"))):
        ctx.rectangle(bx, 1180 - bh, bw, bh); fs(ctx, col, 5)
        for r in range(int(bh / 130) - 1):
            for c in range(3):
                rrect(ctx, bx + 30 + c * (bw - 60) / 3, 1180 - bh + 50 + r * 130, (bw - 60) / 3 - 24, 80, 6)
                fs(ctx, "#8fb3c0" if (r + c + i) % 3 else "#f3dcb4", 3)
    for k, (sx, lab, col) in enumerate(((60, "BÜFE", "#c8553d"), (600, "KUAFÖR", "#33415c"))):
        rrect(ctx, sx, 1060, 380, 80, 10); fs(ctx, col, 5); text(ctx, lab, sx + 190, 1115, 44, "#ffffff", None)
    for px in (140, 940):                                                   # palmiyeler
        ctx.rectangle(px - 14, 760, 28, 460); fs(ctx, "#8a6a45", 4)
        for a in range(7):
            ang = -math.pi + a * math.pi / 6 + 0.05 * math.sin(t * 2 + a)
            ctx.move_to(px, 760); ctx.curve_to(px + math.cos(ang) * 90, 720 + math.sin(ang) * 60,
                                               px + math.cos(ang) * 170, 760 + math.sin(ang) * 40, px + math.cos(ang) * 210, 820)
            ctx.set_source_rgb(*rgb(PAL["tree"])); ctx.set_line_width(26); ctx.stroke()
    ctx.rectangle(0, 1180, W, 740); ctx.set_source_rgb(*rgb("#b9ad9a")); ctx.fill()
    for k in range(0, W, 120):
        ctx.rectangle(k, 1180, 4, 740); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def night_room(ctx, t):
    room_bg(ctx, t)
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.1, 0.1, 0.3, 0.35); ctx.fill()
    g = cairo.RadialGradient(540, 760, 50, 540, 760, 650)                    # telefon ışığı
    g.add_color_stop_rgba(0, 0.6, 0.8, 1, 0.35); g.add_color_stop_rgba(1, 0.6, 0.8, 1, 0)
    ctx.set_source(g); ctx.paint()


def corridor_bg(ctx, t, shake=0.0):
    ctx.set_source_rgb(*rgb("#8f8a6e")); ctx.paint()
    hatch(ctx, 0, 0, W, H, 0.08)
    dx = shake * math.sin(t * 50) * 6
    rrect(ctx, 290 + dx, 300, 500, 960, 10); fs(ctx, "#7b4a2a", 8)            # kapı
    for k in range(3):
        rrect(ctx, 340 + dx, 360 + k * 300, 400, 240, 10); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    ell(ctx, 720 + dx, 820, 22, 22); fs(ctx, "#e0b84a", 4)
    ell(ctx, 540 + dx, 520, 16, 16); fs(ctx, "#222222", 3)                    # dürbün
    rrect(ctx, 470 + dx, 400, 140, 70, 8); fs(ctx, "#e0b84a", 4); text(ctx, "7", 540 + dx, 450, 50, INK, None)
    ctx.rectangle(0, 1260, W, 660); ctx.set_source_rgb(*rgb("#6e6857")); ctx.fill()
    rrect(ctx, 330, 1260, 420, 60, 10); fs(ctx, "#a8553e", 4); text(ctx, "HOŞGELDİN", 540, 1302, 30, "#f6ecd6", None)
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.05, 0.05, 0.2, 0.30); ctx.fill()
    ell(ctx, 160, 220, 70, 70); ctx.set_source_rgb(*rgb("#2a2f4a")); ctx.fill()  # merdiven lambası
    g = cairo.RadialGradient(160, 220, 10, 160, 220, 420)
    g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.55); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    ctx.set_source(g); ctx.paint()


def pizza_bg(ctx, t):
    bg_flat(ctx, "#f3dcb4"); hatch(ctx, 0, 0, W, H, 0.05)
    rrect(ctx, 240, 170, 600, 130, 14); fs(ctx, PAL["red"], 6); text(ctx, "PİZZACI", 540, 258, 60, "#ffffff", None)
    for k in range(0, W, 80):                                               # kareli duvar şeridi
        ctx.rectangle(k, 1000, 40, 40); ctx.set_source_rgba(0.78, 0.33, 0.24, 0.6); ctx.fill()
    clock(ctx, 900, 1120, 60, 11.7, 41)
    ctx.rectangle(0, 1240, W, 680); ctx.set_source_rgb(*rgb("#8a5a2b")); ctx.fill()


def split(ctx, t, lbg, left, rbg, right):
    ctx.save(); ctx.rectangle(0, 0, 540, H); ctx.clip(); lbg(ctx, t); ctx.translate(-270, 0); left(); ctx.restore()
    ctx.save(); ctx.rectangle(540, 0, 540, H); ctx.clip(); rbg(ctx, t); ctx.translate(270, 0); right(); ctx.restore()
    ctx.set_source_rgb(*rgb(INK)); ctx.rectangle(532, 0, 16, H); ctx.fill()
    vignette(ctx)


def profile(c, name, col, follow=False, story=False):
    c.set_source_rgb(*rgb("#fafafa")); c.paint()
    ell(c, 0, -170, 70, 70); fs(c, col, 5)
    if story:
        ell(c, 0, -170, 82, 82); c.set_source_rgb(*rgb("#e1306c")); c.set_line_width(8); c.stroke()
    text(c, name, 0, -60, 40, INK, None)
    if follow:
        rrect(c, -125, -20, 250, 64, 30); fs(c, "#efefef", 3); text(c, "Takipleşiyor", 0, 22, 30, INK, None)


# ------------------------------------------------------------------ sahneler
def s_sokak(ctx, t, ep):            # Bize kimsenin bilmediği bir sır… — Eski bir sevgilim vardı.
    street_bg(ctx, t)
    z = 1.0 + 0.04 * min(1, t / 2.5)
    ctx.save(); ctx.translate(540, 1000); ctx.scale(z, z); ctx.translate(-540, -1000)
    host(ctx, 300, 900, 0.95, t, MH(t), look=(0.6, 0), smile=0.7)
    elif_(ctx, 770, 910, 0.95, t, look=(-0.5, 0), smile=0.5)
    ctx.restore(); vignette(ctx)
    if t > SEG[1]:
        pop_text(ctx, t, SEG[1], "ESKİ SEVGİLİM…", 540, 560, 76, "#ffd23f")
        heart(ctx, 770, 470, 40)


def s_kus(ctx, t, ep):              # 10 gün küs — kızları takip etmeye başladı — 20-30 kişi
    def L():
        elif_(ctx, 540, 880, 0.95, t, phone=True, look=(0.5, 0), smile=-0.4, angry=0.6)
    def R():
        sevgili(ctx, 540, 880, 0.95, t, look=(-0.3, 0.3), smile=0.5, phone=True)
    split(ctx, t, room_bg, L, room_bg, R)
    if t < SEG[3]:
        ctx.save(); ctx.translate(540, 420); rrect(ctx, -200, -90, 400, 180, 16); fs(ctx, PAL["cream"], 6)
        ctx.rectangle(-200, -90, 400, 50); ctx.set_source_rgb(*rgb(PAL["red"])); ctx.fill()
        n = min(10, 1 + int((t - SEG[2]) * 6))
        text(ctx, f"{n} GÜN KÜS", 0, 50, 60, INK, None); ctx.restore()
    else:
        n = 0 if t < SEG[4] else min(30, int((t - SEG[4]) * 22) + 1)
        for k in range(min(8, 1 + int((t - SEG[3]) * 4))):
            ph = ((t - SEG[3]) * 0.8 + k / 8) % 1
            rrect(ctx, 650 + (k % 3) * 120, 700 - ph * 500, 130, 46, 20); fs(ctx, "#3b82f6", 3)
            text(ctx, "+Takip", 715 + (k % 3) * 120, 733 - ph * 500, 26, "#ffffff", None)
        if t > SEG[4]:
            pop_text(ctx, t, SEG[4], f"{n} KIZ!", 810, 420, 80, "#e8433f")


def s_dedektif(ctx, t, ep):         # profillere bakıyordum — takipleşmişler — storisine baktım, evine benzettim — tek başına
    night_room(ctx, t)
    elif_(ctx, 300, 980, 0.85, t, phone=True, look=(0.6, -0.2), smile=-0.2, wide=1.2 if t > SEG[7] else 1.0)
    if t < SEG[7]:
        def fn(c):
            profile(c, "@sevgili", "#3d6fa8", follow=t > SEG[5] + 0.6)
            c.translate(0, 300); c.scale(0.6, 0.6); ell(c, 0, -170, 70, 70); fs(c, "#c2477a", 5)
            text(c, "@gizemli.kız", 0, -60, 46, INK, None)
            if t > SEG[6]:
                text(c, "↕", 0, -380, 120, "#e8433f", None)
        phone_photo(ctx, 740, 780, 1.05, t, SEG[5], fn)
        if t > SEG[6]:
            pop_text(ctx, t, SEG[6], "KARŞILIKLI TAKİP!", 540, 330, 66, "#ffd23f")
    else:
        def fn(c):                                                          # storide ev fotoğrafı
            c.set_source_rgb(*rgb("#e6cfa8")); c.paint()
            rrect(c, -120, -40, 240, 200, 6); fs(c, "#a8553e", 4)
            c.move_to(-140, -40); c.line_to(0, -170); c.line_to(140, -40); c.close_path(); fs(c, "#7b4a2a", 4)
            rrect(c, -30, 60, 60, 100, 4); fs(c, "#5a3424", 3)
            rrect(c, -150, -270, 300, 10, 4); c.set_source_rgb(1, 1, 1); c.fill()
        phone_photo(ctx, 740, 780, 1.05, t, SEG[7] - 0.3, fn)
        a = (t - SEG[7]) * 2
        ctx.save(); ctx.translate(700 + 40 * math.cos(a), 760 + 30 * math.sin(a)); ctx.rotate(0.5)
        ell(ctx, 0, 0, 90, 90); ctx.set_source_rgba(0.8, 0.9, 1, 0.35); ctx.fill_preserve(); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(14); ctx.stroke()
        rrect(ctx, 80, -16, 160, 32, 14); fs(ctx, "#5a3424", 5); ctx.restore()
        pop_text(ctx, t, SEG[7] + 0.9, "BU ONUN EVİ!", 540, 330, 76, "#ffd23f")
        if t > SEG[8]:
            pop_text(ctx, t, SEG[8], "TEK BAŞINA YAŞIYOR!", 540, 1330, 62, "#e8433f")
    vignette(ctx)


def s_ofke(ctx, t, ep):             # şey oldum birden — 5-10 dk önce paylaşılmış — direkt baskına gittim
    if t < SEG[11]:
        bg_burst(ctx, "#f6c3b5", "#a8323a")
        a = min(1, (t - SEG[9]) / 1.0)
        sh = 6 * a * math.sin(t * 45)
        elif_(ctx, 540 + sh, 880, 1.15, t, look=(0, 0), smile=-0.6, angry=a, wide=1.3)
        red_face(ctx, 540 + sh, 880, 1.15, a)
        steam(ctx, 540, 700, 1.15, t, a)
        vignette(ctx)
        if t > SEG[10]:
            clock(ctx, 820, 420, 90, 11.5, 25)
            pop_text(ctx, t, SEG[10], "5 DK ÖNCE!", 300, 420, 72, "#ffd23f")
    else:
        road_scene(ctx, t, night=1.0)
        k = (t - SEG[11]) / 1.0
        elif_(ctx, -100 + 700 * min(1, k), 900, 0.9, t, walk=t * 14, look=(0.6, 0), smile=-0.5, angry=1.0)
        for i in range(6):
            ctx.rectangle(-100 + 700 * min(1, k) - 200 - i * 40, 800 + i * 50, 140, 10); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()
        vignette(ctx)
        pop_text(ctx, t, SEG[11], "BASKIN!", 540, 420, 120, "#e8433f")


def s_kapi(ctx, t, ep):             # saat 11.30-12 — evde yokmuş — kapıya vuruyorum… çilingir — kendi kendime — kız evde zannediyorum
    knock = SEG[14] <= t < SEG[15]
    corridor_bg(ctx, t, 1.0 if knock and int(t * 6) % 2 else 0.0)
    if t < SEG[13]:
        clock(ctx, 540, 1050, 120, 11.5, 30 + (t - SEG[12]) * 15)
        pop_text(ctx, t, SEG[12], "GECE 23.30!", 540, 230, 80, "#ffd23f")
    else:
        elif_(ctx, 840, 920, 0.95, t, look=(-0.7, 0), smile=-0.5, angry=1.0 if t < SEG[15] else 0.2)
        if knock:
            ctx.save(); ctx.translate(640, 760); ctx.rotate(0.3 * math.sin(t * 25))
            ell(ctx, 0, 0, 40, 40); fs(ctx, "#f0c6a4", 5); ctx.restore()
            for i in range(3):
                text(ctx, "TAK!", 420 + i * 70, 640 + i * 90, 48 + 8 * (int(t * 6 + i) % 2), "#ffffff", INK, 8)
            bubble(ctx, 760, 330, 520, 190, tail_to=(820, 640))
            if t < SEG[14] + 1.6:
                text(ctx, "AÇ KAPIYI!", 760, 350, 60, PAL["red"], None)
            else:
                text(ctx, "ÇİLİNGİR", 760, 320, 54, PAL["red"], None); text(ctx, "ÇAĞIRIRIM!", 760, 380, 54, PAL["red"], None)
        elif t >= SEG[15]:
            for i, s_ in enumerate(("cır", "cır")):                          # cırcır böceği sessizliği
                text(ctx, s_, 200 + i * 90, 1500 - 20 * math.sin(t * 6 + i), 36, "#d7e04a", None)
            pop_text(ctx, t, SEG[15], "KENDİ KENDİME KONUŞUYORUM", 540, 230, 50, "#ffffff")
            if t > SEG[16]:
                bubble(ctx, 360, 1420, 420, 120, tail_to=(760, 1100))
                text(ctx, "Kız içeride!", 360, 1440, 40, INK, None)
        else:
            pop_text(ctx, t, SEG[13], "EVDE YOKMUŞ…", 540, 230, 72, "#ffffff")
    vignette(ctx)


def s_donus(ctx, t, ep):            # baktım kimse yok — hiç çaktırmadım — döndüm
    corridor_bg(ctx, t)
    k = max(0, (t - SEG[18]) / 1.6)
    elif_(ctx, 820 + 500 * k, 920, 0.95, t, walk=t * 10 if k > 0 else 0, look=(0.6, 0.2), smile=0.4)
    if t > SEG[18]:
        for i in range(3):
            text(ctx, "♪", 700 + 500 * k + i * 50, 640 - i * 40 - 20 * math.sin(t * 5 + i), 50, "#ffd23f", INK, 6)
        pop_text(ctx, t, SEG[18], "HİÇ ÇAKTIRMADIM", 540, 230, 62, "#ffffff")
    else:
        pop_text(ctx, t, SEG[17], "KİMSE YOK!", 540, 230, 84, "#ffd23f")
    vignette(ctx)


def s_pizza(ctx, t, ep):            # barışınca kanıtladı — pizzacıdaymış — hesap hareketleri — kanıtladı yani
    pizza_bg(ctx, t)
    sevgili(ctx, 330, 900, 0.95, t, look=(0.4, 0), smile=0.9, pizza=True)
    if t < SEG[21]:
        heart(ctx, 540, 430, 60)
        pop_text(ctx, t, SEG[20] + 0.6, "2-3 GÜN SONRA BARIŞTIK", 540, 560, 54, "#ffffff")
    else:
        pop_text(ctx, t, SEG[21] + 0.3, "PİZZACIDAYMIŞ!", 540, 470, 84, "#e8433f")
    if t > SEG[22]:
        u = back_out(min(1, (t - SEG[22]) / 0.3))
        ctx.save(); ctx.translate(790, 1000); ctx.scale(0.85 * u, 0.85 * u); ctx.rotate(-0.04)
        rrect(ctx, -260, -300, 520, 600, 10); fs(ctx, PAL["cream"], 6)
        ctx.rectangle(-260, -300, 520, 90); ctx.set_source_rgb(*rgb("#33415c")); ctx.fill()
        text(ctx, "BANKA DEKONTU", 0, -240, 40, "#ffffff", None)
        for i, (lab, val, tv) in enumerate((("İŞLEM", "PİZZACI", 0.3), ("TARİH / SAAT", "O GECE 23.41", 0.9), ("TUTAR", "1 BÜYÜK PİZZA", 1.5))):
            yy = -150 + i * 140
            text(ctx, lab, -230, yy, 26, "#7a6a55", None, center=False, bold=False)
            if t > SEG[22] + tv:
                text(ctx, val, -230, yy + 56, 44, "#2a4d8f", None, center=False)
        ctx.restore()
        if t > SEG[23]:
            pop_text(ctx, t, SEG[23], "KANITLADI!", 790, 1450, 70, "#34a853")
    vignette(ctx)


def s_sir(ctx, t, ep):              # Söyleyeyim mi? Peki bir şey diyeceğim — kimse bilmiyor, tek ben biliyorum — şu an herkes bilecek
    street_bg(ctx, t)
    close = t >= SEG[28]
    if not close:
        host(ctx, 300, 900, 0.95, t, MH(t), look=(0.6, 0), smile=0.6)
        elif_(ctx, 770, 910, 0.95, t, look=(-0.5, 0.2), smile=0.3)
        vignette(ctx)
        if t > SEG[26]:
            ctx.save(); ctx.translate(770, 640); ctx.scale(0.95, 0.95)      # "şşş" eli
            rrect(ctx, -8, -60, 16, 70, 6); fs(ctx, "#f0c6a4", 4); ctx.restore()
            pop_text(ctx, t, SEG[26], "KİMSE BİLMİYOR…", 540, 380, 72, "#ffffff")
            pop_text(ctx, t, SEG[27], "TEK BEN BİLİYORUM!", 540, 500, 64, "#ffd23f")
    else:
        bg_burst(ctx, "#ffe7a8", "#d9a441")
        host(ctx, 540, 860, 1.2, t, MH(t), look=(0, 0.1), smile=1.0)
        ctx.save(); ctx.translate(540, 470); rrect(ctx, -330, -50, 660, 100, 50); fs(ctx, INK, 5)
        ell(ctx, -280, 0, 18, 18); ctx.set_source_rgb(1, 0.2, 0.2) if int(t * 3) % 2 else ctx.set_source_rgb(0.4, 0.1, 0.1); ctx.fill()
        n = int(566 * min(1, (t - SEG[28]) / 1.2))
        text(ctx, f"İZLENME: {n} BİN", 30, 18, 50, "#ffffff", None); ctx.restore()
        vignette(ctx)
        pop_text(ctx, t, SEG[28], "ŞU AN HERKES BİLECEK!", 540, 300, 66, "#e8433f")


def s_final(ctx, t, ep):            # Barıştınız, hâlâ beraber misiniz? Evet. Enişteye selamlar. — Takıntılı ama güzel — Kıskanıyorsun — Evet kıskanıyorum
    street_bg(ctx, t)
    host(ctx, 300, 900, 0.95, t, MH(t), look=(0.6, 0), smile=0.9, laugh=SEG[31] <= t < SEG[32])
    elif_(ctx, 770, 910, 0.95, t, look=(-0.5, 0), smile=0.9, hair="#1d1513")
    vignette(ctx)
    if t < SEG[30]:
        pop_text(ctx, t, SEG[29], "HÂLÂ BERABER MİSİNİZ?", 540, 380, 62, "#ffffff")
    elif t < SEG[31]:
        pop_text(ctx, t, SEG[30], "EVET!", 540, 380, 110, "#34a853")
        for k in range(4):
            heart(ctx, 700 + k * 40, 760 - ((t * 0.9 + k / 4) % 1) * 140, 28)
    elif t < SEG[33]:
        pop_text(ctx, t, SEG[31], "ENİŞTEYE SELAMLAR!", 540, 380, 62, "#ffd23f")
        if t > SEG[32]:
            pop_text(ctx, t, SEG[32], "TAKINTILI AMA GÜZEL", 540, 500, 52, "#ffffff")
    else:
        pop_text(ctx, t, SEG[33], "KISKANIYOR MUSUN?", 540, 380, 62, "#ffffff")
        if t > SEG[34]:
            pop_text(ctx, t, SEG[34], "EVET, KISKANIYORUM!", 540, 510, 58, "#e8433f")
            for k in range(5):
                heart(ctx, 640 + k * 50, 760 - ((t * 0.9 + k / 5) % 1) * 140, 26)
    if t > ep.end - 1.0:
        text(ctx, "Sen hiç baskına gittin mi?", 540, 1700, 38, "#ffd23f", INK, 7)


SCENES = [(0, s_sokak), (SEG[2] - 0.05, s_kus), (SEG[5] - 0.05, s_dedektif), (SEG[9] - 0.05, s_ofke),
          (SEG[12] - 0.05, s_kapi), (SEG[17] - 0.05, s_donus), (SEG[20] - 0.05, s_pizza),
          (SEG[24] - 0.05, s_sir), (SEG[29] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
