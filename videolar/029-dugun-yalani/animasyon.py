import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7564602088571915538"
FIX = {"mekafondan": "megafondan", "konuşuyom": "konuşayım", "Kimi": "Kimin", "yanımda": "yanımda", "Cankaya": "Can Kaya",
       "programında": "programından", "sen": "ben"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 35.0, FIX)
HOOK = ("Karısına 'düğündeyim' dedi…", "SUNUCU KARISINI ARADI!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
WIFE = {5, 6, 8, 10, 16, 18}
PR = {4, 7, 9}
FAT = {0, 1}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "W" if i in WIFE else ("P" if i in PR else ("F" if i in FAT else "H"))) for i, s in enumerate(segs)]
SEG = [s["w"][0][0] for s in segs]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


M_ = lambda k: (lambda t: ep.M(t) if who(t) == k else 0.0)
MH, MW, MP, MF = M_("H"), M_("W"), M_("P"), M_("F")


def fatih(ctx, x, y, s, t, suit=False, sweat=False, **k):
    k.setdefault("shirt", "#22232a" if suit else "#4f8a8b")
    groom(ctx, x, y, s, t, MF(t), **k)
    if sweat:
        for j in range(3):
            ph = (t * 1.5 + j / 3) % 1
            ctx.set_source_rgba(0.5, 0.8, 1, 1 - ph); ell(ctx, x + 100 * s, y - 80 * s + ph * 120 * s, 10 * s, 16 * s); ctx.fill()


def wife(ctx, x, y, s, t, **k):
    k.setdefault("shirt", "#c2477a"); k.setdefault("hair", "#3b2419"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, MW(t), **k)
    phone_hand(ctx, x - 95 * s, y - 40 * s, s * 1.2, -1, "#2f3640", "#f0c6a4")


def prank(ctx, x, y, s, t, **k):
    k.setdefault("shirt", "#d9a441"); k.setdefault("hair", "#c99a52"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, MP(t), **k)


def megaphone_phone(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.2)
    rrect(ctx, -60, -110, 120, 220, 18); fs(ctx, "#1c1c1e", 6); rrect(ctx, -48, -95, 96, 170, 8); fs(ctx, "#9fd3ff", 3)
    ctx.restore()
    for k in range(3):
        ph = (t * 1.5 + k / 3) % 1
        ctx.set_source_rgba(1, 1, 1, 1 - ph); ctx.set_line_width(6); ctx.arc(x, y, (80 + 140 * ph) * s, -1.2, 0.2); ctx.stroke()


def split(ctx, t, right, wife_kw=None):
    ctx.save(); ctx.rectangle(0, 0, 540, H); ctx.clip()
    room_bg(ctx, t); ctx.translate(-270, 0); wife(ctx, 540, 880, 0.95, t, look=(0.4, 0), **(wife_kw or {})); ctx.restore()
    ctx.save(); ctx.rectangle(540, 0, 540, H); ctx.clip(); studio_bg(ctx); ctx.translate(270, 0); right(); ctx.restore()
    ctx.set_source_rgb(*rgb(INK)); ctx.rectangle(532, 0, 16, H); ctx.fill()
    for x, lab in ((270, "EŞİ (EVDE)"), (810, "STÜDYO")):
        rrect(ctx, x - 140, 560, 280, 64, 20); fs(ctx, PAL["cream"], 4); text(ctx, lab, x, 604, 34, PAL["navy"], None)
    vignette(ctx)


def studio_right(ctx, t, prank_on=False, fs_=False):
    def f():
        fatih(ctx, 360, 900, 0.8, t, look=(0.4, 0), sweat=fs_, smile=-0.2 if fs_ else 0.4, wide=1.3 if fs_ else 1.0)
        if prank_on:
            prank(ctx, 640, 920, 0.7, t, look=(-0.5, 0), smile=0.9)
        megaphone_phone(ctx, 540, 1150, 0.7, t)
    return f


# ------------------------------------------------------------------ sahneler
def s_yalan(ctx, t, ep):          # Eşim beni düğüne geldim zannediyor — fotoğraf at diye mesaj atmış
    tf = SEG[1]
    if t < tf:
        hall_bg(ctx, t, "DÜĞÜN SALONU", "#5a2a45")
        fatih(ctx, 540, 860, 1.0, t, suit=True, smile=0.9)
        ctx.save(); ctx.translate(540, 620); rrect(ctx, -300, -70, 600, 140, 20); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
        text(ctx, "(SÖZDE) DÜĞÜNDE", 0, 22, 56, PAL["red"], None); ctx.restore()
        vignette(ctx)
    else:
        studio(ctx, t, 0.6)
        fatih(ctx, 540, 880, 1.05, t, look=(0, 0.3), smile=0.2, wide=1.2)
        def msg(c):
            c.set_source_rgb(*rgb("#ece5dd")); c.paint()
            rrect(c, -150, -290, 300, 70, 0); fs(c, "#075e54", 0); text(c, "Hanım", 0, -245, 32, "#ffffff", None)
            rrect(c, -130, -150, 260, 130, 18); fs(c, "#ffffff", 3)
            text(c, "Düğünden", 0, -100, 30, INK, None); text(c, "foto at!", 0, -55, 30, INK, None)
        phone_photo(ctx, 830, 560, 0.75, t, tf + 0.2, msg)
        vignette(ctx)
        pop_text(ctx, t, tf, "FOTOĞRAF AT!", 300, 420, 70, "#ffd23f")


def s_ara(ctx, t, ep):            # Eşini arasana ben konuşayım — hadi ara, megafondan konuşun
    studio(ctx, t, 0.8)
    host(ctx, 280, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.9)
    fatih(ctx, 760, 900, 0.95, t, look=(-0.6, 0), smile=-0.3, wide=1.3, sweat=True)
    megaphone_phone(ctx, 540, 1180, 0.8, t)
    vignette(ctx)
    pop_text(ctx, t, SEG[2], "ARA BAKALIM!", 540, 420, 84, "#ffffff")


def s_sevgili(ctx, t, ep):        # Fatih benim yanımda — Kimin yanında? — Benim yanımda — Sen kimsin? — Sevgilisiyim ben — Yok artık
    split(ctx, t, studio_right(ctx, t, prank_on=True, fs_=True), {"angry": 0.9 if t > SEG[9] else 0.3, "smile": -0.6 if t > SEG[9] else 0.0,
                                                                     "wide": 1.3 if t > SEG[9] else 1.0})
    if t < SEG[9]:
        pop_text(ctx, t, SEG[4], "\"FATİH BENİM YANIMDA\"", 540, 420, 58, "#ffffff")
    elif t < SEG[10]:
        pop_text(ctx, t, SEG[9], "SEVGİLİSİYİM!", 810, 420, 64, "#e8433f")
    else:
        pop_text(ctx, t, SEG[10], "YOK ARTIK!", 270, 420, 70, "#ffd23f")


def s_kurtar(ctx, t, ep):         # Yenge merhaba, Konuşanlar'dan — özür diliyoruz, iş boka saracaktı, müdahale ettim
    split(ctx, t, studio_right(ctx, t, fs_=False), {"smile": 0.4})
    pop_text(ctx, t, SEG[11] + 0.3, "ŞAKAYDI YENGE!", 540, 420, 74, "#ffd23f")
    if t > SEG[12] + 1.0:
        pop_text(ctx, t, SEG[12] + 1.0, "MÜDAHALE ETTİM", 810, 760, 44, "#ffffff")


def s_bakmaz(ctx, t, ep):         # Fatih'e kimse bakmaz zaten — senden çok sevecek kadın bulamaz — alkış — doğru doğru bravo
    studio(ctx, t, 1.0)
    host(ctx, 260, 880, 0.95, t, MH(t), look=(0.6, 0), smile=0.9)
    fatih(ctx, 600, 900, 0.9, t, look=(-0.5, 0), smile=0.6 if t > SEG[14] else -0.3)
    ctx.save(); rrect(ctx, 700, 260, 340, 400, 30); ctx.clip(); room_bg(ctx, t)
    wife(ctx, 870, 470, 0.6, t, look=(-0.3, 0), smile=0.9); ctx.restore()
    rrect(ctx, 700, 260, 340, 400, 30); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(10); ctx.stroke()
    vignette(ctx)
    if t < SEG[14]:
        pop_text(ctx, t, SEG[13], "KİMSE BAKMAZ!", 400, 1250, 74, "#ffffff")
    elif t < SEG[16]:
        heart(ctx, 600, 560, 50)
        pop_text(ctx, t, SEG[14] + 0.5, "SENDEN İYİSİNİ BULAMAZ", 520, 1250, 56, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[16], "DOĞRU, BRAVO!", 870, 720, 50, "#ffd23f")


def s_vukuat(ctx, t, ep):         # Vukuatları var mı, şüpheleniyor musun? — Yoktur herhalde inşallah
    split(ctx, t, studio_right(ctx, t, fs_=True), {"smile": -0.2 if t < SEG[18] else 0.3})
    if t < SEG[18]:
        pop_text(ctx, t, SEG[17], "ŞÜPHE VAR MI?", 810, 420, 56, "#ffffff")
    else:
        pop_text(ctx, t, SEG[18], "YOKTUR… İNŞALLAH", 270, 420, 36, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Sen olsan inanır mıydın?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_yalan), (SEG[2] - 0.05, s_ara), (SEG[4] - 0.05, s_sevgili), (SEG[11] - 0.05, s_kurtar),
          (SEG[13] - 0.05, s_bakmaz), (SEG[17] - 0.05, s_vukuat)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
