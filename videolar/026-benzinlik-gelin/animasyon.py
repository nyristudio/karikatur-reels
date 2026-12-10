import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7421952730840698118"
FIX = {"dıdır": "dırdır", "benzinle": "benzinlikte", "benzinciyle": "benzinlikte", "Amaklı": "Tamam, haklı",
       "doblo": "Doblo", "Bindi": "", "sinirlerde": "", "özgür": "Özgür"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 72.5, FIX)
HOOK = ("Düğün günü gelini", "BENZİNLİKTE UNUTTU!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
HOST = {4, 5, 6, 12, 15, 16, 32, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43}
WIFE = {0, 1, 2, 8, 9, 13}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else ("W" if i in WIFE else "M")) for i, s in enumerate(segs)]
SEG = [s["w"][0][0] for s in segs]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MW = lambda t: ep.M(t) if who(t) == "W" else 0.0
MM = lambda t: ep.M(t) if who(t) == "M" else 0.0


def sema(ctx, x, y, s, t, m=None, dress=True, wet=False, cry=False, **k):
    k.setdefault("shirt", "#fbf8f2" if dress else "#2a2a2e"); k.setdefault("hair", "#3b2419"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, MW(t) if m is None else m, **k)
    if dress:
        ctx.save(); ctx.translate(x, y + 330 * s); ctx.scale(s, s)
        ctx.move_to(-170, 260); ctx.curve_to(-130, 50, -80, 0, 0, 0); ctx.curve_to(80, 0, 130, 50, 170, 260); ctx.close_path()
        fs(ctx, "#dfe9ee" if wet else "#fbf8f2", 6)
        if wet:
            for d in range(6):
                ph = (t * 1.2 + d / 6) % 1
                ell(ctx, -140 + d * 56, 270 + ph * 60, 8, 12); ctx.set_source_rgba(0.4, 0.6, 0.9, 1 - ph); ctx.fill()
        ctx.restore()
    if dress:
        ctx.save(); ctx.translate(x, y - 150 * s); ctx.scale(s, s)
        for i in range(5):
            ell(ctx, -40 + i * 20, -4, 8, 12); fs(ctx, "#e3c34a", 3)
        ctx.restore()
    if cry:
        for sg in (-1, 1):
            ph = (t * 2 + (0.5 if sg > 0 else 0)) % 1
            ell(ctx, x + sg * 34 * s, y - 10 * s + ph * 90 * s, 8 * s, 12 * s); ctx.set_source_rgba(0.4, 0.7, 1, 1 - ph); ctx.fill()


def ozgur(ctx, x, y, s, t, m=None, suit=False, **k):
    k.setdefault("shirt", "#22232a" if suit else "#1f1f22")
    groom(ctx, x, y, s, t, MM(t) if m is None else m, **k)
    if suit:
        ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
        ctx.move_to(-20, 0); ctx.line_to(0, 40); ctx.line_to(20, 0); ctx.close_path(); fs(ctx, "#ffffff", 3)
        ctx.restore()


def lake_bg(ctx, t):
    bg_flat(ctx, "#bfe0e6")
    for k in range(3):
        ell(ctx, 200 + k * 340, 760, 260, 160); ctx.set_source_rgb(*rgb(PAL["tree"])); ctx.fill()
    ctx.rectangle(0, 860, W, 1060); ctx.set_source_rgb(*rgb("#4f8fb0")); ctx.fill()
    for k in range(12):
        y = 900 + k * 80; ph = math.sin(t * 2 + k)
        ctx.rectangle(80 + 30 * ph, y, 200, 6); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
        ctx.rectangle(640 - 30 * ph, y + 30, 260, 6); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def station_bg(ctx, t):
    bg_flat(ctx, "#e9c99a")
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb(PAL["road"])); ctx.fill()
    rrect(ctx, 40, 240, 1000, 110, 20); fs(ctx, PAL["red"], 7)
    text(ctx, "BENZİNLİK", 540, 320, 70, "#ffffff", None)
    for x in (140, 940):
        ctx.rectangle(x - 20, 350, 40, 900); ctx.set_source_rgb(*rgb("#d9d2c4")); ctx.fill()
    rrect(ctx, 760, 820, 150, 300, 18); fs(ctx, PAL["mustard"], 6)          # pompa
    rrect(ctx, 785, 860, 100, 70, 8); fs(ctx, "#1f1f1f", 4)
    rrect(ctx, 600, 700, 160, 360, 8); fs(ctx, "#cfe3e8", 6)                # WC kapısı
    text(ctx, "WC", 680, 780, 46, PAL["navy"], None)
    hatch(ctx, 0, 0, W, H, 0.05)


def doblo(ctx, x, y, s, t, empty_back=None, shake=0.0):
    dx = shake * math.sin(t * 30) * 4
    ctx.save(); ctx.translate(x + dx, y); ctx.scale(s, s)
    rrect(ctx, -380, -360, 700, 330, 50); fs(ctx, "#f4f1ea", 7)
    rrect(ctx, 280, -230, 150, 200, 40); fs(ctx, "#f4f1ea", 7)
    rrect(ctx, 290, -330, 110, 110, 20); fs(ctx, "#9fc7d6", 5)
    for i, wx in enumerate((-330, -140, 60)):
        rrect(ctx, wx, -320, 170, 130, 16); fs(ctx, "#9fc7d6", 5)
    ctx.rectangle(-380, -150, 810, 30); ctx.set_source_rgb(*rgb(PAL["teal"])); ctx.fill()
    for wx in (-240, 250):
        ell(ctx, wx, -20, 80, 80); fs(ctx, "#222222", 7); ell(ctx, wx, -20, 32, 32); fs(ctx, "#bdb6a8", 4)
    ctx.restore()


def studio_scene(ctx, t, laugh=0.4, ws=0.5, ms=0.5):
    studio(ctx, t, laugh)
    host(ctx, 210, 900, 0.85, t, MH(t), look=(0.6, 0), smile=0.8)
    ozgur(ctx, 560, 900, 0.85, t, look=(0.5, 0), smile=ms)
    sema(ctx, 860, 920, 0.8, t, dress=False, look=(-0.5, 0), smile=ws)


# ------------------------------------------------------------------ sahneler
def s_gol(ctx, t, ep):            # Beni gelinlikle göle soktu — gelinlik bir su çekti — inanamazsınız
    lake_bg(ctx, t)
    sema(ctx, 540, 820, 1.0, t, wet=t > SEG[1], look=(0, 0), smile=-0.4 if t > SEG[1] else 0.4)
    ctx.rectangle(0, 1180, W, 740); ctx.set_source_rgba(0.31, 0.56, 0.69, 0.85); ctx.fill()   # su seviyesi
    vignette(ctx)
    if t > 3.0:
        pop_text(ctx, t, 3.0, "GELİNLİK SU ÇEKTİ!", 540, 470, 80, "#ffffff")


def s_para(ctx, t, ep):           # Bir çuval para verdik ona
    bg_burst(ctx, "#f3dcb4", "#d9a441")
    ozgur(ctx, 380, 880, 1.0, t, look=(0.4, 0), smile=-0.3, angry=0.5)
    ctx.save(); ctx.translate(760, 1150)
    ell(ctx, 0, 0, 190, 220); fs(ctx, "#b08a52", 7)
    rrect(ctx, -60, -240, 120, 50, 14); fs(ctx, "#8a6a3a", 5)
    text(ctx, "₺", 0, 50, 180, "#2b5a2b", None); ctx.restore()
    vignette(ctx)
    pop_text(ctx, t, SEG[3] + 0.4, "BİR ÇUVAL PARA!", 540, 440, 90, "#ffd23f")


def s_dirdir(ctx, t, ep):         # Anlatmadığı kısma bak — sanki kadın durup dururken dırdır yaptı — gelinlikle göle sokmuşsun
    studio_scene(ctx, t, 0.8 if t > SEG[6] else 0.3, ws=-0.2, ms=0.6)
    vignette(ctx)
    if t < SEG[6]:
        pop_text(ctx, t, T("dırdır", default=8.6), "DIRDIR MI?!", 540, 440, 90, "#ffffff")
    else:
        pop_text(ctx, t, SEG[6], "GÖLE SOKMUŞSUN!", 540, 440, 84, "#ffd23f")


def s_kavga(ctx, t, ep):          # Girmeseymiş, ben mi gir dedim? — Evet sen dedin, girelim dedin
    bg_flat(ctx, "#c8553d"); ctx.rectangle(540, 0, 540, H); ctx.set_source_rgb(*rgb("#4f8a8b")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.06)
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(10); ctx.move_to(540, 0); ctx.line_to(540, H); ctx.stroke()
    ozgur(ctx, 270, 900, 0.95, t, look=(0.5, 0), angry=0.6, smile=-0.3)
    sema(ctx, 810, 920, 0.9, t, dress=False, look=(-0.5, 0), angry=0.8, smile=-0.3)
    vignette(ctx)
    if t < SEG[8]:
        pop_text(ctx, t, SEG[7], "BEN Mİ GİR DEDİM?", 280, 420, 48, "#ffffff")
    else:
        pop_text(ctx, t, SEG[8], "EVET SEN DEDİN!", 790, 420, 50, "#ffd23f")


def s_benzinlik(ctx, t, ep):      # Asıl mevzu: benzinlikte üstümüzü değiştireceğiz — kız gelinliğini mi? — evet
    station_bg(ctx, t)
    doblo(ctx, 760, 1330, 0.55, t)
    sema(ctx, 470, 800, 0.8, t, look=(-0.5, 0))
    ozgur(ctx, 200, 800, 0.8, t, suit=True, look=(0.6, 0), smile=0.4)
    vignette(ctx)
    if t < SEG[12]:
        pop_text(ctx, t, SEG[10] + 0.3, "ASIL MEVZU…", 540, 520, 84, "#ffffff")
    elif t < SEG[14]:
        pop_text(ctx, t, SEG[12], "GELİNLİK BENZİNLİKTE Mİ?!", 540, 520, 60, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[14], "DAMATLIK DA!", 540, 520, 84, "#ffd23f")


def s_onemli(ctx, t, ep):         # Kız için hayatın en önemli günü — Doblo ile dolaşıyorsunuz — rahat, ferah koca araba
    tdo = SEG[16]
    if t < tdo:
        studio_scene(ctx, t, 0.5, ws=-0.1, ms=0.5)
        vignette(ctx)
        pop_text(ctx, t, SEG[15] + 0.3, "HAYATININ EN ÖNEMLİ GÜNÜ…", 540, 440, 60, "#ffffff")
    else:
        bg_flat(ctx, "#e9c99a"); hatch(ctx, 0, 0, W, H, 0.05)
        ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb(PAL["road"])); ctx.fill()
        doblo(ctx, 520, 1330, 1.0, t)
        text(ctx, "♥ GELİN ARABASI ♥", 470, 1110, 40, PAL["red"], None)
        vignette(ctx)
        if t > SEG[17]:
            pop_text(ctx, t, SEG[17], "FERAH FERAH!", 540, 520, 90, "#ffd23f")
        else:
            pop_text(ctx, t, tdo, "DOBLO İLE!", 540, 520, 96, "#ffffff")


def s_gitti(ctx, t, ep):          # Yakıt aldım ödedim — bindim arabaya — bastım gittim
    station_bg(ctx, t)
    tb = T("bastım", default=34.0)
    if t < SEG[20]:
        doblo(ctx, 360, 1330, 0.8, t)
        ozgur(ctx, 820, 800, 0.8, t, suit=True, look=(-0.4, 0), smile=0.6)
        pop_text(ctx, t, SEG[18], "YAKIT ALINDI ✓", 540, 520, 76, "#ffffff")
    else:
        k = 0 if t < tb else min(1.6, (t - tb) / 0.8)
        doblo(ctx, 360 + 900 * k * k, 1330, 0.8, t, shake=1.0)
        for i in range(5):
            ph = (t * 2 + i / 5) % 1
            ctx.set_source_rgba(0.6, 0.58, 0.55, 0.6 * (1 - ph)); ell(ctx, 360 + 900 * k * k - 380 - ph * 200, 1290 - ph * 80, 30 + 40 * ph, 24 + 30 * ph); ctx.fill()
        if t > tb:
            pop_text(ctx, t, tb, "BASTIM GİTTİM!", 540, 520, 90, "#ffd23f")
    vignette(ctx)


def s_sessiz(ctx, t, ep):         # Arabada bir sessizlik — Sema? ses yok — bir daha Sema — dikiz aynası — arkaya baktık: Sema yok
    bg_flat(ctx, "#3a3346"); hatch(ctx, 0, 0, W, H, 0.06)
    rrect(ctx, 60, 260, 960, 560, 40); fs(ctx, "#bfe0e6", 8)            # ön cam
    for k in range(5):
        ph = (t * 0.8 + k / 5) % 1
        ell(ctx, 540 + (k - 2) * 200, 500 + ph * 300, 30, 10); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.fill()
    rrect(ctx, 380, 300, 320, 110, 20); fs(ctx, "#2b2b2b", 6)            # dikiz aynası
    ctx.save(); rrect(ctx, 395, 312, 290, 86, 14); ctx.clip()
    ctx.set_source_rgb(*rgb("#cfc3a8")); ctx.paint()
    if t < SEG[27]:
        ell(ctx, 540, 380, 50, 50); ctx.set_source_rgba(0.9, 0.9, 0.9, 0.0); ctx.fill()
    ctx.restore()
    ta = T("arkaya", default=42.3)
    ozgur(ctx, 330, 1000, 0.9, t, suit=True, look=(0, -0.2) if t < ta else (-0.8, 0), smile=0.3, wide=1.4 if t > SEG[27] else 1.0)
    person(ctx, 770, 1000, 0.85, t, 0.0, look=(0, 0) if t < ta else (0.8, 0), shirt="#4f8a8b", hair="short", smile=0.2)   # fotoğrafçı
    ctx.save(); ctx.translate(840, 1120); rrect(ctx, -60, -40, 120, 80, 12); fs(ctx, "#2b2b2b", 5); ell(ctx, 0, 0, 26, 26); fs(ctx, "#6a8aa8", 4); ctx.restore()
    rrect(ctx, 0, 1280, W, 640, 0); ctx.set_source_rgb(*rgb("#2a2430")); ctx.fill()
    vignette(ctx)
    if t < SEG[23]:
        text(ctx, ". . .", 540, 600, 120, "#ffffff", INK, 8)
    elif t < SEG[25]:
        pop_text(ctx, t, SEG[23] if t < SEG[24] else SEG[24], "SEMA?" if t < SEG[24] else "SEMAAA?", 540, 600, 100, "#ffd23f")
    elif t < SEG[27]:
        pop_text(ctx, t, SEG[25], "DİKİZ AYNASI…", 540, 600, 80, "#ffffff")
    else:
        pop_text(ctx, t, SEG[27], "SEMA YOK!", 540, 600, 110, "#e8433f")


def s_don(ctx, t, ep):            # Sonra iyi kötü bulduk — kestirme yoldan geri döndük — Sema ağlıyor — haklı olabilir ama
    station_bg(ctx, t)
    tc = SEG[30]
    if t < tc:
        k = min(1, (t - SEG[28]) / 1.8)
        doblo(ctx, 1500 - 800 * ease(k), 1330, 0.6, t, shake=1.0)
        sema(ctx, 260, 820, 0.85, t, m=0.0, dress=False, look=(0.6, 0), angry=1.0, smile=-0.6)
        pop_text(ctx, t, SEG[28], "GERİ DÖNDÜK!", 540, 520, 84, "#ffffff")
    else:
        doblo(ctx, 300, 1330, 0.6, t)
        sema(ctx, 800, 820, 0.85, t, m=0.0, dress=False, look=(-0.5, 0), cry=True, smile=-0.6, angry=0.6)
        pop_text(ctx, t, tc, "SEMA AĞLIYOR", 540, 520, 84, "#ffffff")
        if t > SEG[31]:
            pop_text(ctx, t, SEG[31], "HAKLI OLABİLİR AMA…", 540, 660, 64, "#ffd23f")
    vignette(ctx)


def s_canim(ctx, t, ep):          # Olur mu canım? — Kafa bırakmadı yani — Aynen ya, ağlayacak ne var canım burada?
    studio_scene(ctx, t, 1.0, ws=-0.3, ms=0.6)
    vignette(ctx)
    if t < SEG[34]:
        pop_text(ctx, t, SEG[32], "OLUR MU CANIM?", 540, 440, 84, "#ffffff")
    else:
        pop_text(ctx, t, SEG[35], "AĞLAYACAK NE VAR?!", 540, 440, 76, "#ffd23f")


def s_ozet(ctx, t, ep):           # (sunucu özeti) Evlendiği gün göle — Doblo — benzinlik — gelinliği benzinlikte — sinirle çıkıyor — kocası yok
    bg_flat(ctx, "#2b2530"); hatch(ctx, 0, 0, W, H, 0.06)
    panels = [(SEG[36], "1. GÖLE GİRDİ", lambda: (lake_bg(ctx, t), sema(ctx, 540, 820, 1.0, t, m=0.0, wet=True, smile=-0.4))), (SEG[37], "2. DOBLO", lambda: (bg_flat(ctx, "#e9c99a"), doblo(ctx, 540, 1300, 1.0, t))),
              (SEG[38], "3. BENZİNLİK", lambda: (station_bg(ctx, t), sema(ctx, 400, 820, 1.0, t, m=0.0, smile=-0.2))), (SEG[41], "4. KOCA YOK!", lambda: (station_bg(ctx, t), sema(ctx, 540, 820, 1.0, t, m=0.0, dress=False, angry=1.0, cry=True, smile=-0.6)))]
    for i, (st, lab, fn) in enumerate(panels):
        if t < st - 0.05:
            continue
        x0, y0 = 40 + (i % 2) * 520, 160 + (i // 2) * 640
        u = back_out(min(1, (t - st) / 0.3))
        ctx.save(); ctx.translate(x0 + 240, y0 + 300); ctx.scale(u, u); ctx.translate(-240, -300)
        rrect(ctx, 0, 0, 480, 600, 24); ctx.save(); ctx.clip(); ctx.scale(480 / W, 600 / 1500); ctx.translate(0, -250); fn(); ctx.restore()
        rrect(ctx, 0, 0, 480, 600, 24); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(10); ctx.stroke()
        rrect(ctx, 20, 520, 440, 60, 14); fs(ctx, PAL["cream"], 4); text(ctx, lab, 240, 562, 36, PAL["red"], None)
        ctx.restore()
    vignette(ctx)


def s_final(ctx, t, ep):          # Ya ne büyütüyorsun be
    studio(ctx, t, 1.0)
    host(ctx, 210, 900, 0.85, t, 0.0, look=(0.6, 0), smile=1.0, laugh=True)
    ozgur(ctx, 560, 900, 0.9, t, look=(0.5, 0), smile=0.2, angry=0.4)
    sema(ctx, 870, 920, 0.85, t, m=0.0, dress=False, look=(-0.5, 0), angry=1.0, smile=-0.6)
    vignette(ctx)
    pop_text(ctx, t, SEG[44], "NE BÜYÜTÜYORSUN BE!", 540, 440, 76, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Sen olsan affeder miydin?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_gol), (SEG[3] - 0.05, s_para), (SEG[4] - 0.05, s_dirdir), (SEG[7] - 0.05, s_kavga),
          (SEG[10] - 0.05, s_benzinlik), (SEG[15] - 0.05, s_onemli), (SEG[18] - 0.05, s_gitti), (SEG[22] - 0.05, s_sessiz),
          (SEG[28] - 0.05, s_don), (SEG[32] - 0.05, s_canim), (SEG[36] - 0.05, s_ozet), (SEG[44] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
