import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *

TR = "/home/claude/aday/K1/tr_cut.json"
FIX = {"gerken": "gerçekten", "içiyorum": "geçiyorum, yorum", "lan!": "lan!"}
ep = Episode("/home/claude/aday/K1/src_cut.mp4", TR, 33.4, FIX)
HOOK = ("Oyunda KENDİ HEYKELİNİ", "buldu… benzetemedi")
T = ep.wt

# konuşmacı: ses perdesi analizi + birinci tekil şahıs ipuçları ile (J = Jahrein, A = takım arkadaşı)
SPK = ["J", "A", "A", "J", "A", "A", "J", "A", "J", "J", "A", "J"]
SEGS = [(s["s"], s["e"] + 0.15) for s in json.load(open(TR))]


def who(t):
    for (a, b), k in zip(SEGS, SPK):
        if a - 0.05 <= t <= b:
            return k
    return None


def MJ(t):
    return ep.M(t) if who(t) == "J" else 0.0


def MA(t):
    return ep.M(t) if who(t) == "A" else 0.0


SKJ = "#e8b996"


def jahrein(ctx, x, y, s, t, m, look=(0, 0), wide=1.0, angry=0.0, smile=0.0, squint=0.0, stone=False, beret=False, zip_=False):
    skin = "#b9b9b9" if stone else SKJ
    shirt = "#9a9a9a" if stone else "#1b1b1f"
    body(ctx, x, y + 70 * s, s * 1.12, shirt)
    head(ctx, x, y - 30 * s, s * 1.08, skin, m, look, beard=True, wide=wide, angry=angry, smile=smile,
         sleepy=squint, closed=stone)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s * 1.08, s * 1.08)
    hc = "#8c8c8c" if stone else "#1a1410"
    ctx.move_to(-92, -20); ctx.curve_to(-95, -125, 95, -125, 92, -20); ctx.curve_to(50, -70, -50, -70, -92, -20)
    fs(ctx, hc, 5)
    # dolgun sakal
    ctx.move_to(-92, 0); ctx.curve_to(-95, 130, 95, 130, 92, 0); ctx.curve_to(60, 60, 30, 40, 0, 45)
    ctx.curve_to(-30, 40, -60, 60, -92, 0); ctx.set_source_rgb(*rgb(hc)); ctx.fill()
    if not stone:   # ağız sakalın üstünde görünsün
        mouth(ctx, 0, 52, 46, m, smile)
    ctx.set_line_width(6); ctx.set_source_rgb(*rgb("#222222"))
    for sg in (-1, 1):
        rrect(ctx, sg * 38 - 30, -32, 60, 42, 10); ctx.stroke()
    ctx.move_to(-8, -14); ctx.line_to(8, -14); ctx.stroke()
    if not stone:
        ctx.set_line_width(20); ctx.arc(0, -10, 110, math.pi * 1.05, math.pi * 1.95); ctx.stroke()
        for sg in (-1, 1):
            rrect(ctx, sg * 110 - 26, -40, 52, 84, 20); fs(ctx, "#2a2a2a", 5)
    if beret:
        ell(ctx, -10, -105, 95, 34); fs(ctx, "#c0392b", 5)
        ctx.set_source_rgb(*rgb(INK)); ctx.rectangle(-14, -150, 10, 16); ctx.fill()
    if zip_:
        rrect(ctx, -50, 38, 100, 26, 8); fs(ctx, "#cccccc", 4)
        ctx.set_source_rgb(*rgb(INK))
        for k in range(8):
            ctx.rectangle(-44 + k * 12, 44, 5, 14); ctx.fill()
    ctx.restore()


def statue(ctx, x, y, s, t, crack=0.0):
    rrect(ctx, x - 190 * s, y + 230 * s, 380 * s, 120 * s, 12 * s); fs(ctx, "#a8a29a", 6)
    jahrein(ctx, x, y, s, t, 0.0, stone=True)
    if crack > 0:
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6)
        pts = [(0, -150), (-30, -90), (15, -40), (-20, 20), (25, 90), (-10, 160)]
        n = int(len(pts) * min(1, crack))
        for i in range(1, n):
            ctx.move_to(x + pts[i - 1][0] * s, y + pts[i - 1][1] * s); ctx.line_to(x + pts[i][0] * s, y + pts[i][1] * s)
        ctx.stroke()


def mate(ctx, x, y, r, t, m, smug=0.0):
    """Discord çerçevesinde takım arkadaşı (konuşunca yeşil halka)."""
    ctx.save(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.clip()
    ctx.set_source_rgb(*rgb("#5865f2")); ctx.paint()
    s = r / 190
    man(ctx, x, y + 70 * s, s, t, m, look=(0, 0.1), shirt="#f39c12", hair="short", moustache=False, smile=smug)
    ctx.restore()
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.set_source_rgb(*rgb("#3ba55d" if m > 0.05 else "#ffffff")); ctx.set_line_width(14 if m > 0.05 else 8); ctx.stroke()


def game_bg(ctx):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *rgb("#74c0fc")); g.add_color_stop_rgb(0.55, *rgb("#d0ebff"))
    g.add_color_stop_rgb(0.56, *rgb("#e9d8a6")); g.add_color_stop_rgb(1, *rgb("#c9b37e")); ctx.set_source(g); ctx.paint()
    ell(ctx, 880, 200, 80, 80); ctx.set_source_rgb(*rgb("#fff3a0")); ctx.fill()
    for hx, c in ((90, "#f6c6a8"), (260, "#ffe4a3"), (900, "#c8e6c9")):
        ctx.rectangle(hx - 90, 820, 180, 240); fs(ctx, c, 5)
        ctx.move_to(hx - 110, 820); ctx.line_to(hx, 720); ctx.line_to(hx + 110, 820); ctx.close_path(); fs(ctx, "#c0392b", 5)


def road(ctx, t, k):
    bg_flat(ctx, "#9fd17a", "#8bc165")
    ctx.move_to(420, 1500); ctx.line_to(660, 1500); ctx.line_to(560, 620); ctx.line_to(520, 620); ctx.close_path()
    ctx.set_source_rgb(*rgb("#7f8c8d")); ctx.fill()
    rrect(ctx, 610, 420, 400, 130, 14); fs(ctx, "#2e86de", 6)
    text(ctx, "İSTANBUL  ▶", 810, 505, 58, "#ffffff", None)
    ctx.rectangle(800, 550, 18, 200); ctx.set_source_rgb(*rgb("#555555")); ctx.fill()
    ctx.set_source_rgba(0.2, 0.2, 0.2, 0.6)
    for i in range(int(k * 8)):
        ell(ctx, 520 + (i % 2) * 40, 1320 - i * 90, 16, 26); ctx.fill()


# ------------------------------------------------------------------ sahneler
def s_bulus(ctx, t, ep):           # "Aaa abi harbi heykelim var lan!"
    game_bg(ctx)
    t0 = T("heykelim")
    if t > t0:
        u = back_out(min(1, (t - t0) / 0.35))
        ctx.save(); ctx.translate(720, 1000); ctx.scale(u, u); statue(ctx, 0, 0, 0.9, t); ctx.restore()
        for k in range(6):
            a = k * math.pi / 3 + t * 2
            ctx.set_source_rgba(1, 1, 0.6, 0.9); ell(ctx, 720 + math.cos(a) * 300, 850 + math.sin(a) * 300, 14, 14); ctx.fill()
    jahrein(ctx, 300, 1130, 1.0, t, MJ(t), look=(0.6, -0.1), wide=1.5, smile=0.3)
    pop_text(ctx, t, t0, "HEYKELİM VAR!", 540, 540, 100, "#ffd23f")


def s_istanbul(ctx, t, ep):        # arkadaş: nerede? İstanbul'a yürütür mü?
    t1 = T("İstanbul")
    if t < t1:
        game_bg(ctx)
        z = 1 + 0.3 * min(1, max(0, (t - T("Göstersene")) / 1.0))
        ctx.save(); ctx.translate(540, 1000); ctx.scale(z, z); statue(ctx, 0, 0, 1.0, t); ctx.restore()
    else:
        road(ctx, t, min(1, (t - T("yürütür")) / 1.2) if t > T("yürütür") else 0)
        statue(ctx, 300, 1050, 0.6, t)
        pop_text(ctx, t, T("yürütür"), "YÜRÜTÜR MÜ?", 540, 330, 96, "#ffd23f")
    mate(ctx, 860, 330, 170, t, MA(t)) if t < t1 else mate(ctx, 860, 1060, 150, t, MA(t))


def s_emin(ctx, t, ep):            # Jahrein: emin misin ben miyim o?
    game_bg(ctx)
    statue(ctx, 760, 1000, 0.95, t)
    jahrein(ctx, 300, 1040, 0.95, t, MJ(t), look=(0.7, 0), squint=0.6)
    pop_text(ctx, t, T("ben"), "BEN Mİ?", 300, 470, 100, "#ffffff")
    mate(ctx, 900, 260, 120, t, MA(t))


def s_benz(ctx, t, ep):            # arkadaş: bence benziyorsun, son kararını ver
    bg_flat(ctx, "#2b2d42", "#3c3f5c")
    ctx.set_source_rgb(*rgb("#ffffff")); ctx.rectangle(W / 2 - 5, 700, 10, 600); ctx.fill()
    jahrein(ctx, 270, 1020, 0.95, t, MJ(t), look=(0.4, 0))
    statue(ctx, 810, 990, 0.95, t)
    t0 = T("benziyorsun")
    if t > t0:
        k = min(1, (t - t0) / 0.6)
        text(ctx, f"BENZERLİK %{int(87 * k)}", 540, 620, 74, "#3ba55d", INK, 9)
    t1 = T("kararını")
    if t > t1:
        card(ctx, t, t1, 540, 1340, 860, 150, "#fff4d6")
        if t > t1 + 0.2:
            text(ctx, "SON KARAR:  EVET / HAYIR", 540, 1365, 54, INK, None)
    mate(ctx, 540, 330, 190, t, MA(t), smug=0.6)


def s_gecis(ctx, t, ep):           # Jahrein: görüp geçiyorum, yorum yapmayacağım
    game_bg(ctx)
    statue(ctx, 820, 1010, 0.8, t)
    t0 = T("Abi", after=16)
    k = min(1, max(0, (t - t0) / 2.6))
    tz = T("yapmayacağım") + 0.7
    jahrein(ctx, 160 + 380 * k, 1120, 0.95, t, MJ(t), look=(-0.6, 0), zip_=t > tz)
    pop_text(ctx, t, T("geçiyorum") + 0.3, "YORUM YOK!", 540, 430, 100, "#ffd23f")


def s_emin2(ctx, t, ep):           # arkadaş: emin misin?
    bg_burst(ctx, "#8ea2ff", "#2c2f8f")
    mate(ctx, 540, 860, 340, t, MA(t), smug=0.9)
    pop_text(ctx, t, T("Emin", after=19), "EMİN MİSİN?", 540, 330, 100, "#ffffff")


def s_sanat(ctx, t, ep):           # Jahrein: sanat sanat için midir, halk için midir?
    bg_flat(ctx, "#f3ead8", "#e4d6b8")
    rrect(ctx, 620, 230, 400, 560, 10); fs(ctx, "#c9a227", 14)
    ctx.save(); ctx.rectangle(640, 250, 360, 520); ctx.clip()
    ctx.set_source_rgb(*rgb("#fffdf5")); ctx.paint(); statue(ctx, 820, 520, 0.55, t); ctx.restore()
    # terazi: SANAT / HALK
    tilt = 0.25 * math.sin((t - 21) * 2.5)
    ctx.save(); ctx.translate(300, 380); ctx.rotate(tilt)
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(10); ctx.move_to(-200, 0); ctx.line_to(200, 0); ctx.stroke()
    if t > T("sanat"):
        text(ctx, "SANAT", -150, 80, 64, "#c0392b", "#ffffff", 6)
    if t > T("halk"):
        text(ctx, "HALK", 150, 80, 64, "#2e86de", "#ffffff", 6)
    ctx.restore()
    ctx.rectangle(292, 380, 16, 400); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
    jahrein(ctx, 330, 1140, 0.95, t, MJ(t), look=(0.3, -0.3), beret=t > T("sanat"), smile=0.2)


def s_kir(ctx, t, ep):             # Jahrein: bence gelmeden kırayım
    game_bg(ctx)
    tk = T("kırayım")
    statue(ctx, 760, 1000, 0.95, t, crack=max(0, (t - tk) / 0.6) if t > tk else 0)
    jahrein(ctx, 280, 1080, 0.95, t, MJ(t), look=(0.7, 0), angry=0.7)
    sw = math.sin(t * 10) * 0.6 if t > T("bence", after=24) else 0
    ctx.save(); ctx.translate(430, 1060); ctx.rotate(-0.6 + sw)
    ctx.rectangle(-10, -200, 20, 200); ctx.set_source_rgb(*rgb("#8b5a2b")); ctx.fill()
    rrect(ctx, -60, -250, 120, 60, 10); fs(ctx, "#7f8c8d", 5)
    ctx.restore()
    if t > tk:
        pop_text(ctx, t, tk, "KIRAYIM!", 540, 430, 120, "#e3261f")


def s_karar(ctx, t, ep):           # arkadaş: kararınızı verdiniz mi?
    bg_stage(ctx)
    mate(ctx, 540, 820, 300, t, MA(t), smug=0.5)
    pop_text(ctx, t, T("Kararınızı"), "KARARINIZ?", 540, 330, 110, "#ffd23f")


def s_yuru(ctx, t, ep):            # Jahrein: yürütür benim kararımı
    t0 = T("yürütür", after=30)
    road(ctx, t, min(1, max(0, (t - t0) / 2.2)))
    k = min(1, max(0, (t - t0) / 2.5))
    sc = 0.9 - 0.35 * k
    statue(ctx, 230, 1150, 0.55, t)
    jahrein(ctx, 600 - 30 * k, 1180 - 420 * k, sc, t, MJ(t), look=(0, -0.2), smile=0.6)
    pop_text(ctx, t, T("kararımı"), "KARAR: YÜRÜYOR!", 540, 320, 84, "#ffffff")


SCENES = [(0, s_bulus), (SEGS[1][0] - 0.1, s_istanbul), (SEGS[3][0] - 0.1, s_emin), (SEGS[4][0] - 0.1, s_benz),
          (SEGS[6][0] - 0.1, s_gecis), (SEGS[7][0] - 0.1, s_emin2), (SEGS[8][0] - 0.1, s_sanat),
          (SEGS[9][0] - 0.1, s_kir), (SEGS[10][0] - 0.1, s_karar), (SEGS[11][0] - 0.1, s_yuru)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
