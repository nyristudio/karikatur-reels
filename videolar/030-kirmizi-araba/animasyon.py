import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7417504147190156549"
FIX = {"Sikortan": "Sigortan", "trolliyeceksin": "trolleyeceksin", "Riyal": "Rezil", "avara": "an", "taarru": "tarumar", "mar": "",
       "grup": "çizik", "Pavyon": "Pavyonda", "da": ""}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 46.5, FIX)
HOOK = ("Kırmızı arabayı sürttü…", "ARABA SUNUCUNUNMUŞ!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SON = {0, 1, 2, 3, 7, 8, 10, 11, 14, 15, 18, 20, 21, 24, 25}
HUS = {13}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "S" if i in SON else ("M" if i in HUS else "H")) for i, s in enumerate(segs)]
SEG = [s["w"][0][0] for s in segs]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


M_ = lambda k: (lambda t: ep.M(t) if who(t) == k else 0.0)
MH, MS, MM = M_("H"), M_("S"), M_("M")


def songul(ctx, x, y, s, t, m=None, look=(0, 0), smile=0.5, angry=0.0, wide=1.0):
    legs(ctx, x, y + 300 * s, s, "#33415c", shoes="#1b1b1b")
    body(ctx, x, y + 70 * s, s, "#b8c8dc")
    head(ctx, x, y - 30 * s, s, "#efc3a0", MS(t) if m is None else m, look, scarf="#5a6f9a", smile=smile, angry=angry, wide=wide, blush=True)


def husband(ctx, x, y, s, t, **k):
    k.setdefault("shirt", "#5a5f6a")
    groom(ctx, x, y, s, t, MM(t), **k)


def host_red(ctx, x, y, s, t, red=0.0, **k):
    host(ctx, x, y, s, t, MH(t), **k)
    if red > 0:
        ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
        ell(ctx, 0, 0, 92, 100); ctx.set_source_rgba(0.9, 0.15, 0.1, 0.45 * red); ctx.fill(); ctx.restore()


def redcar(ctx, x, y, s, t, scratch=0.0, label=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -330, -170, 660, 150, 40); fs(ctx, "#d63a2f", 7)
    ctx.move_to(-200, -170); ctx.curve_to(-160, -300, 140, -300, 200, -170); ctx.close_path(); fs(ctx, "#d63a2f", 7)
    ctx.move_to(-170, -175); ctx.curve_to(-140, -270, -10, -270, -10, -175); ctx.close_path(); fs(ctx, "#9fc7d6", 5)
    ctx.move_to(10, -175); ctx.line_to(10, -265); ctx.curve_to(120, -265, 160, -220, 175, -175); ctx.close_path(); fs(ctx, "#9fc7d6", 5)
    for wx in (-200, 200):
        ell(ctx, wx, -20, 70, 70); fs(ctx, "#222222", 7); ell(ctx, wx, -20, 28, 28); fs(ctx, "#bdb6a8", 4)
    if scratch > 0:
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(6)
        for k in range(3):
            ctx.move_to(-300, -120 + k * 14); ctx.line_to(-300 + 260 * scratch, -110 + k * 14); ctx.stroke()
    ctx.restore()
    if label:
        text(ctx, label, x, y - 330 * s, 40, "#ffffff", INK, 6)


def park_bg(ctx, t):
    bg_flat(ctx, "#cfc6b4")
    for k in range(6):
        ctx.rectangle(60 + k * 180, 1250, 10, 400); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgba(0.45, 0.43, 0.4, 0.6); ctx.fill()
    rrect(ctx, 340, 200, 400, 120, 14); fs(ctx, PAL["navy"], 6); text(ctx, "OTOPARK", 540, 282, 60, "#ffffff", None)
    hatch(ctx, 0, 0, W, H, 0.05)


# ------------------------------------------------------------------ sahneler
def s_park(ctx, t, ep):           # Park ederken kırmızı araba gördüm, eşime göstereceğim derken arabayı sürttüm
    park_bg(ctx, t)
    ts = T("sürttüm", default=8.0)
    k = min(1, max(0, (t - SEG[3]) / (ts - SEG[3] + 0.01)))
    redcar(ctx, 760, 1350, 0.75, t, scratch=min(1, max(0, (t - ts) / 0.4)))
    ctx.save(); ctx.translate(-150 + 470 * ease(k) - (6 * math.sin(t * 40) if t > ts and t < ts + 0.6 else 0), 0)
    car(ctx, 0, 1350, 0.75, t) if False else None
    ctx.restore()
    # Songül'ün beyaz arabası
    ctx.save(); ctx.translate(-150 + 450 * ease(k), 1350); ctx.scale(0.75, 0.75)
    rrect(ctx, -330, -170, 660, 150, 40); fs(ctx, "#f4f1ea", 7)
    ctx.move_to(-200, -170); ctx.curve_to(-160, -300, 140, -300, 200, -170); ctx.close_path(); fs(ctx, "#f4f1ea", 7)
    for wx in (-200, 200):
        ell(ctx, wx, -20, 70, 70); fs(ctx, "#222222", 7)
    ctx.restore()
    songul(ctx, 300, 900, 0.6, t, look=(0.6, 0), smile=0.8 if t < ts else -0.4, wide=1.0 if t < ts else 1.4)
    vignette(ctx)
    if t < SEG[2]:
        pop_text(ctx, t, SEG[1], "KIPKIRMIZI, ÇOK GÜZEL!", 540, 450, 64, "#ffd23f")
    elif t < ts:
        pop_text(ctx, t, SEG[2], "EŞİME GÖSTERECEKTİM…", 540, 450, 62, "#ffffff")
    else:
        pop_text(ctx, t, ts, "SÜRTTÜM!", 540, 450, 100, "#e8433f")


def s_benim(ctx, t, ep):          # Ulan benim araba da kırmızı! — benimki değildir herhalde — çok sağlıklı mı? Evet — Ben o arabayı sürttüm — Nerede? Otoparkta
    studio(ctx, t, 0.9 if t > SEG[8] else 0.3)
    host_red(ctx, 300, 880, 1.0, t, look=(0.6, 0), smile=-0.3 if t > SEG[8] else 0.5, red=min(1, max(0, (t - SEG[8]) / 1.5)))
    songul(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.9)
    vignette(ctx)
    if t < SEG[8]:
        redcar(ctx, 300, 560, 0.4, t, label="HASAN'IN ARABASI?")
        pop_text(ctx, t, SEG[4], "BENİM ARABA DA KIRMIZI!", 540, 380, 62, "#ffffff")
    elif t < SEG[9]:
        pop_text(ctx, t, SEG[8], "O ARABAYI SÜRTTÜM!", 540, 420, 76, "#e8433f")
    else:
        park_bg(ctx, t) if False else None
        pop_text(ctx, t, SEG[10], "OTOPARKTA!", 540, 420, 90, "#ffd23f")


def s_foto(ctx, t, ep):           # Fotoğrafı var göstereyim mi? — Ne? — Sigortan yok değil mi? — Ne sigortası — Göster — Çok büyük çizik değil — Biraz çizildi ama…
    studio(ctx, t, 0.7)
    host_red(ctx, 260, 880, 0.95, t, look=(0.6, 0), smile=-0.4, red=1.0, wide=1.3) if False else host_red(ctx, 260, 880, 0.95, t, look=(0.6, 0), smile=-0.4, red=1.0)
    songul(ctx, 640, 900, 0.9, t, look=(-0.6, 0), smile=0.8)
    husband(ctx, 900, 920, 0.85, t, look=(-0.6, 0), smile=0.6)
    vignette(ctx)
    if t < SEG[13]:
        pop_text(ctx, t, SEG[11], "FOTOĞRAFI VAR!", 540, 400, 80, "#ffffff")
    elif t < SEG[15]:
        pop_text(ctx, t, SEG[13], "SİGORTA?!", 540, 400, 90, "#ffd23f")
    else:
        def scr(c):
            c.set_source_rgb(*rgb("#cfc6b4")); c.paint()
            redcar(c, 0, 120, 0.4, t, scratch=1.0)
            text(c, "?", 0, -150, 120, PAL["red"], INK, 6)
        phone_photo(ctx, 540, 520, 0.7, t, SEG[15], scr)
        if t > SEG[18]:
            pop_text(ctx, t, SEG[18], "BİRAZ ÇİZİLDİ AMA…", 540, 1250, 64, "#e8433f")


def s_saglik(ctx, t, ep):         # Sağlık olsun önemli değil — Hep sen mi trolleyeceksin? — Al, çizmedim hiçbir yerini!
    studio(ctx, t, 1.0 if t > SEG[21] else 0.4)
    host_red(ctx, 260, 880, 0.95, t, look=(0.6, 0), smile=0.2 if t < SEG[21] else -0.2, red=1.0)
    songul(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=1.0)
    vignette(ctx)
    if t < SEG[20]:
        pop_text(ctx, t, SEG[19], "SAĞLIK OLSUN…", 540, 400, 84, "#ffffff")
    elif t < SEG[21]:
        pop_text(ctx, t, SEG[20], "HEP SEN Mİ TROLLEYECEKSİN?", 540, 400, 56, "#ffd23f")
    else:
        def scr(c):
            c.set_source_rgb(*rgb("#cfc6b4")); c.paint()
            redcar(c, 0, 120, 0.4, t, scratch=0.0)
            text(c, "✓", 0, -150, 120, "#34a853", INK, 6)
        phone_photo(ctx, 540, 560, 0.7, t, SEG[21], scr)
        pop_text(ctx, t, SEG[21], "ÇİZİK YOK! ŞAKA!", 540, 1250, 76, "#ffd23f")


def s_kirmizi(ctx, t, ep):        # Bir şey dedim mi? — Rezil kız! — Şu an kıpkırmızı oldun, arabamla aynı renk — sağlık olsun dedim — içimden … olabilirim
    bg_burst(ctx, "#f6c3b5", "#d63a2f")
    host_red(ctx, 380, 860, 1.1, t, look=(0.4, 0), smile=0.3, red=1.0 + 0.3 * math.sin(t * 6))
    redcar(ctx, 760, 1350, 0.6, t)
    vignette(ctx)
    if t < SEG[24]:
        pop_text(ctx, t, SEG[22], "BİR ŞEY DEDİM Mİ?", 540, 400, 74, "#ffffff")
    elif t < SEG[26]:
        pop_text(ctx, t, SEG[24] + 0.4, "ARABAYLA AYNI RENK!", 540, 400, 74, "#ffd23f")
    elif t < SEG[27]:
        pop_text(ctx, t, SEG[26], "SAĞLIK OLSUN DEDİM!", 540, 400, 70, "#ffffff")
    else:
        pop_text(ctx, t, SEG[27], "İÇİMDEN…", 540, 400, 90, "#ffd23f")


def s_final(ctx, t, ep):          # Songül beni tarumar etti — pavyonda oynattı beni sonunda
    studio(ctx, t, 1.0)
    for k in range(10):   # disko ışıkları
        ctx.set_source_rgba(*rgb(["#e8433f", "#ffd23f", "#4a7bd1"][k % 3]), 0.25); ell(ctx, (k * 131 + t * 200) % W, 200 + (k * 97) % 600, 60, 60); ctx.fill()
    host_red(ctx, 320, 880 + 20 * abs(math.sin(t * 6)), 1.0, t, look=(0.6, 0), smile=0.8, red=0.6)
    songul(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=1.0)
    vignette(ctx)
    pop_text(ctx, t, SEG[28], "TARUMAR ETTİ!", 540, 400, 84, "#ffffff")
    if t > SEG[29]:
        pop_text(ctx, t, SEG[29], "PAVYONDA OYNATTI!", 540, 560, 70, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Sen olsan ne derdin?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_park), (SEG[4] - 0.05, s_benim), (SEG[11] - 0.05, s_foto), (SEG[19] - 0.05, s_saglik),
          (SEG[22] - 0.05, s_kirmizi), (SEG[28] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
