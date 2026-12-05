import sys, math
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *

ep = Episode("/home/claude/aday5/F2/src_cut.mp4", "/home/claude/aday5/F2/tr_cut.json", 33.4, {})
HOOK = ("Ön koltuk yüzünden", "DÜĞÜNE 3 GÜN KALA ayrıldı!")
T = ep.wt

# H = sunucu ("Niye?", "Sen mi ayrıldın…", "9 yaşında mısınız…", "Başka kavga olmadı mı…"); geri kalan Beyza
H_IV = [(4.5, 4.98), (7.1, 8.62), (10.6, 13.7), (23.8, 25.42)]


def is_h(t):
    return any(a <= t <= b for a, b in H_IV)


def MB(t):
    return 0.0 if is_h(t) else ep.M(t)


def MH(t):
    return ep.M(t) if is_h(t) else 0.0


def beyza(ctx, x, y, s, t, m, look=(0, 0), smile=0.3, angry=0.0, mic=True, point=False):
    ell(ctx, x, y - 30 * s, 120 * s, 138 * s); fs(ctx, "#6b4a2b", 6)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)   # desenli eşarp
    ctx.set_source_rgba(0.92, 0.75, 0.35, 0.9); ctx.set_line_width(7)
    for k in range(5):
        ctx.arc(-60 + k * 30, -90 + (k % 2) * 30, 18, 0, 2 * math.pi); ctx.stroke()
    ctx.restore()
    body(ctx, x, y + 70 * s, s, "#1e1e22")
    head(ctx, x, y - 20 * s, s * 0.86, "#efc39f", m, look, smile=smile, angry=angry, blush=True)
    if mic:
        ctx.save(); ctx.translate(x - 110 * s, y + 30 * s); ctx.scale(s, s); ctx.rotate(0.3)
        rrect(ctx, -12, -10, 24, 110, 8); fs(ctx, "#222222", 4); ell(ctx, 0, -20, 24, 28); fs(ctx, "#555555", 4)
        ctx.restore()
    if point:
        ctx.save(); ctx.translate(x + 140 * s, y - 20 * s); ctx.scale(s, s); ctx.rotate(math.sin(t * 10) * 0.25)
        rrect(ctx, -22, -30, 44, 60, 16); fs(ctx, "#efc39f", 5); rrect(ctx, -8, -90, 16, 64, 8); fs(ctx, "#efc39f", 4)
        ctx.restore()


def host(ctx, x, y, s, t, m, look=(0, 0), smile=0.7, angry=0.0):
    body(ctx, x, y + 70 * s, s, "#f4f4f4")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.move_to(-12, 0); ctx.line_to(12, 0); ctx.line_to(20, 170); ctx.line_to(0, 195); ctx.line_to(-20, 170); ctx.close_path()
    ctx.set_source_rgb(*rgb("#111111")); ctx.fill()
    ctx.restore()
    head(ctx, x, y - 30 * s, s, "#e2a97f", m, look, beard=True, smile=smile, angry=angry)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.set_source_rgb(*rgb("#1a1310"))
    for k in range(8):
        a = math.pi * (1.08 + k * 0.12)
        ell(ctx, math.cos(a) * 80, math.sin(a) * 90 - 16, 30, 30); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(x + 120 * s, y + 10 * s); ctx.scale(s, s); ctx.rotate(-0.35)
    rrect(ctx, -12, -10, 24, 110, 8); fs(ctx, "#222222", 4); ell(ctx, 0, -20, 24, 28); fs(ctx, "#555555", 4)
    ctx.restore()


def scarf_woman(ctx, x, y, s, t, col="#8e44ad", smile=0.5, angry=0.0):
    ell(ctx, x, y - 30 * s, 118 * s, 135 * s); fs(ctx, col, 6)
    body(ctx, x, y + 70 * s, s, col)
    head(ctx, x, y - 20 * s, s * 0.86, "#efc39f", 0.0, (0, 0.1), smile=smile, angry=angry, blush=True)


def sister(ctx, x, y, s, t):
    woman(ctx, x, y, s, t, 0.0, look=(0, 0), shirt="#e84393", hair_col="#2d1b12", smile=0.6)
    ctx.save(); ctx.translate(x, y - 40 * s); ctx.scale(s, s)   # güneş gözlüğü
    for sg in (-1, 1):
        rrect(ctx, sg * 38 - 34, -26, 68, 40, 12); fs(ctx, "#111111", 4)
    ctx.move_to(-6, -8); ctx.line_to(6, -8); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def car(ctx, x, y, s, t, front=None, driver=True):
    """Yandan araba; front: ön koltuğa oturan çizim fonksiyonu."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-420, 60); ctx.line_to(-400, -60); ctx.line_to(-250, -80); ctx.line_to(-170, -230); ctx.line_to(200, -230)
    ctx.line_to(300, -80); ctx.line_to(430, -60); ctx.line_to(440, 60); ctx.close_path(); fs(ctx, "#ecf0f1", 8)
    ctx.move_to(-150, -210); ctx.line_to(10, -210); ctx.line_to(10, -90); ctx.line_to(-220, -90); ctx.close_path()
    fs(ctx, "#bfe3f5", 5)
    ctx.move_to(30, -210); ctx.line_to(190, -210); ctx.line_to(270, -90); ctx.line_to(30, -90); ctx.close_path(); fs(ctx, "#bfe3f5", 5)
    ctx.restore()
    if driver:
        ctx.save(); ctx.rectangle(x + 30 * s, y - 210 * s, 240 * s, 120 * s); ctx.clip()
        man(ctx, x + 140 * s, y - 80 * s, 0.55 * s, t, 0.0, look=(0.5, 0), shirt="#34495e", moustache=True, smile=0.2)
        ctx.restore()
    if front:
        ctx.save(); ctx.rectangle(x - 220 * s, y - 210 * s, 230 * s, 120 * s); ctx.clip()
        front(ctx, x - 90 * s, y - 70 * s, 0.55 * s, t)
        ctx.restore()
    for wx in (-250, 270):
        ell(ctx, x + wx * s, y + 60 * s, 70 * s, 70 * s); fs(ctx, "#2d3436", 6)
        ell(ctx, x + wx * s, y + 60 * s, 30 * s, 30 * s); fs(ctx, "#b2bec3", 4)


def ring(ctx, x, y, s):
    ctx.set_line_width(14 * s); ctx.set_source_rgb(*rgb("#f1c40f"))
    ctx.arc(x, y, 36 * s, 0, 2 * math.pi); ctx.stroke()
    ctx.move_to(x - 16 * s, y - 40 * s); ctx.line_to(x, y - 70 * s); ctx.line_to(x + 16 * s, y - 40 * s); ctx.close_path()
    fs(ctx, "#dff9fb", 4)


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):          # arabada öne binebilir miyim dedim diye düğüne 3 gün kala ayrıldık
    tc = T("düğüne")
    if t < tc:
        bg_flat(ctx, "#cfe8ff", "#b6dcff")
        ctx.rectangle(0, 1240, W, 680); ctx.set_source_rgb(*rgb("#7f8c8d")); ctx.fill()
        car(ctx, 660, 1150, 0.85, t, driver=True)
        beyza(ctx, 150, 1060, 0.8, t, MB(t), look=(0.6, 0), mic=False, point=True)
        pop_text(ctx, t, T("öne"), "ÖNE BİNEBİLİR MİYİM?", 540, 520, 70, "#ffffff")
    else:
        bg_flat(ctx, "#ffe4ec", "#ffd0de")
        k = min(1, max(0, (t - T("ayrıldık")) / 0.4))
        for sg in (-1, 1):   # yırtılan davetiye
            ctx.save(); ctx.translate(540 + sg * 30 * k, 600); ctx.rotate(sg * 0.15 * k)
            ctx.rectangle(-260 if sg < 0 else 0, -170, 260, 340); fs(ctx, "#ffffff", 6)
            ctx.restore()
        text(ctx, "DÜĞÜN", 540 - 30 * k, 560, 76, "#c0392b", None)
        text(ctx, "DAVETİYESİ", 540 - 30 * k, 640, 50, "#c0392b", None)
        pop_text(ctx, t, T("kala"), "3 GÜN KALA!", 540, 300, 100, "#e84393")
        beyza(ctx, 540, 1160, 0.95, t, MB(t), look=(0, 0), smile=0.1)


def s_ablasi(ctx, t, ep):         # Niye? — Ablası binecekmiş
    if t < 4.98:
        bg_stage(ctx); host(ctx, 540, 1080, 1.35, t, MH(t), smile=0.2)
        pop_text(ctx, t, 4.52, "NİYE?", 540, 420, 130, "#ffd23f")
        return
    bg_flat(ctx, "#cfe8ff", "#b6dcff")
    ctx.rectangle(0, 1240, W, 680); ctx.set_source_rgb(*rgb("#7f8c8d")); ctx.fill()
    car(ctx, 660, 1150, 0.85, t, front=sister)
    beyza(ctx, 150, 1080, 0.8, t, MB(t), look=(0.6, 0), mic=False, angry=0.6, smile=0.0)
    pop_text(ctx, t, T("Ablası"), "ÖN KOLTUK ABLANIN!", 540, 520, 72, "#e84393")


def s_ayrildim(ctx, t, ep):       # Sen mi ayrıldın o mu? — Ben ayrıldım
    if t < 8.7:
        bg_stage(ctx); host(ctx, 540, 1080, 1.35, t, MH(t), smile=0.4)
        pop_text(ctx, t, T("Sen"), "SEN Mİ, O MU?", 540, 420, 100, "#ffffff")
        return
    bg_burst(ctx, "#ffd1dc", "#d6336c")
    beyza(ctx, 420, 1100, 1.25, t, MB(t), look=(0.3, 0), smile=0.7, mic=True)
    t0 = T("ayrıldım")
    k = min(1, max(0, (t - t0) / 0.9))
    ring(ctx, 600 + 380 * k, 900 - 500 * k + 600 * k * k, 1.4)
    pop_text(ctx, t, T("Ben"), "BEN AYRILDIM!", 540, 360, 104, "#ffffff")


def s_dokuz(ctx, t, ep):          # 9 yaşında mısınız, arabanın önünde mi?
    bg_stage(ctx)
    host(ctx, 540, 1080, 1.35, t, MH(t), smile=0.0, angry=0.6)
    pop_text(ctx, t, T("yaşında"), "9 YAŞINDA MISINIZ?", 540, 380, 84, "#ffd23f")
    if t > T("önünde"):
        pop_text(ctx, t, T("önünde"), "ÖN KOLTUK!", 540, 520, 90, "#ffffff")


def s_bekledim(ctx, t, ep):       # 2,5 yıl boyunca: programa çıkıp anlatacağım
    tp = T("programa")
    if t < tp:
        bg_flat(ctx, "#efe8d6", "#e0d6bd")
        yrs = min(2.5, max(0, (t - T("tam")) * 1.1))
        rrect(ctx, 340, 300, 400, 340, 24); fs(ctx, "#ffffff", 6)
        ctx.rectangle(340, 300, 400, 90); ctx.set_source_rgb(*rgb("#c0392b")); ctx.fill()
        text(ctx, "GEÇEN SÜRE", 540, 362, 44, "#ffffff", None)
        text(ctx, f"{yrs:.1f} YIL".replace(".", ","), 540, 540, 84, INK, None)
        beyza(ctx, 540, 1150, 1.0, t, MB(t), look=(0, -0.4), smile=0.1, mic=False)
        for k in range(3):
            ph = (t * 0.6 + k / 3) % 1
            text(ctx, "…", 760 + k * 40, 900 - ph * 120, 70, "#7f8c8d", None)
    else:
        bg_flat(ctx, "#2c3e50", "#34495e")
        rrect(ctx, 120, 260, 840, 560, 30); fs(ctx, "#111111", 10)   # televizyon
        ctx.save(); ctx.rectangle(150, 290, 780, 500); ctx.clip()
        bg_stage(ctx); beyza(ctx, 540, 700, 0.8, t, MB(t), look=(0, 0), smile=0.8)
        ctx.restore()
        rrect(ctx, 150, 300, 160, 60, 10); fs(ctx, "#e3261f", 3); text(ctx, "CANLI", 230, 345, 36, "#ffffff", None)
        tt = T("Türkiye")
        if t > tt:
            for i in range(6):
                u = back_out(min(1, max(0, (t - tt - i * 0.1) / 0.3)))
                ctx.save(); ctx.translate(110 + i * 172, 1180); ctx.scale(u, u)
                man(ctx, 0, 0, 0.45, t, 0.0, shirt=["#e67e22", "#27ae60", "#2980b9", "#8e44ad", "#c0392b", "#16a085"][i],
                    moustache=i % 2 == 0, wide=1.5, smile=0.0)
                ctx.restore()
            pop_text(ctx, t, tt, "BÜTÜN TÜRKİYE DUYACAK!", 540, 950, 66, "#ffd23f")


def s_baska(ctx, t, ep):          # sunucu: başka kavga olmadı mı aranızda?
    bg_stage(ctx)
    host(ctx, 540, 1080, 1.35, t, MH(t), smile=0.3)
    pop_text(ctx, t, T("kavga"), "BAŞKA KAVGA?", 540, 420, 104, "#ffffff")


def s_ev(ctx, t, ep):             # annesi evin bütün koltuklarını, halılarını, perdelerini, yerini değiştiriyordu
    bg_flat(ctx, "#f6e7d8", "#ecd8c3")
    ctx.rectangle(0, 1180, W, 740); ctx.set_source_rgb(*rgb("#c49a6c")); ctx.fill()
    keys = [T("koltuklarını"), T("halılarını"), T("perdelerini"), T("yerini")]
    n = sum(1 for k in keys if t > k)
    pals = ["#3498db", "#e67e22", "#2ecc71", "#9b59b6", "#e74c3c"]
    # perde
    pc = pals[(2 + (n >= 3) * 2) % 5]
    for px in (120, 800):
        ctx.rectangle(px, 200, 160, 620); fs(ctx, pc, 6)
    rrect(ctx, 300, 240, 480, 360, 10); fs(ctx, "#bfe3f5", 6)
    # halı
    ell(ctx, 540, 1380, 420, 90); fs(ctx, pals[(1 + (n >= 2) * 2) % 5], 6)
    # koltuk (yer değiştirince kayar)
    sx = 300 if n < 4 else 760
    kc = pals[(0 + (n >= 1) * 3) % 5]
    rrect(ctx, sx - 220, 960, 440, 220, 40); fs(ctx, kc, 6)
    rrect(ctx, sx - 240, 900, 80, 260, 30); fs(ctx, kc, 6); rrect(ctx, sx + 160, 900, 80, 260, 30); fs(ctx, kc, 6)
    labels = ["KOLTUK", "HALI", "PERDE", "YERİ"]
    for i, k in enumerate(keys):
        if t > k:
            pop_text(ctx, t, k, labels[i] + " ✓", 330 + (i % 2) * 420, 700 + (i // 2) * 100, 62, "#e3261f")
    shake = math.sin(t * 7) * 30
    scarf_woman(ctx, (760 if n < 4 else 300) + shake, 1100, 0.85, t, "#8e44ad", smile=0.9)


def s_son(ctx, t, ep):            # en son bu araba olayı son nokta oldu zaten
    bg_burst(ctx, "#ffeaa7", "#d35400")
    car(ctx, 540, 860, 0.8, t, front=sister)
    beyza(ctx, 540, 1250, 0.9, t, MB(t), look=(0, 0), smile=0.6, mic=True)
    tn = T("nokta")
    if t > tn:
        u = back_out(min(1, (t - tn) / 0.3))
        ctx.save(); ctx.translate(540, 420); ctx.scale(u, u)
        ell(ctx, 0, 0, 110, 110); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
        ctx.restore()
        pop_text(ctx, t, tn, "SON NOKTA.", 540, 620, 96, "#ffffff")


SCENES = [(0, s_giris), (4.48, s_ablasi), (7.05, s_ayrildim), (10.55, s_dokuz), (14.7, s_bekledim),
          (23.8, s_baska), (25.42, s_ev), (T("En") - 0.05, s_son)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
