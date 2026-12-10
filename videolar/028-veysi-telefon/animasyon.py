import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7441298129984425234"
FIX = {"Nedim": "ne diyeyim", "görürüz": "geliriz", "Karın": "Kadın", "açıcaz": "inatçı", "buldu": "doldu",
       "hayatımla": "hayatında", "yarar": "", "görüşmenin": "", "Cankay": "Can Kaya"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 61.5, FIX)
HOOK = ("Sunucu eski karısını aradı…", "\"VEYSİ AĞLIYOR!\"")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SIBEL = {1, 6, 7, 8, 9, 12, 13, 16, 19, 23, 25, 28}
VEYSI = {17, 31, 32, 33, 35, 36}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "S" if i in SIBEL else ("V" if i in VEYSI else "H")) for i, s in enumerate(segs)]
SEG = [s["w"][0][0] for s in segs]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MS = lambda t: ep.M(t) if who(t) == "S" else 0.0
MV = lambda t: ep.M(t) if who(t) == "V" else 0.0


def veysi(ctx, x, y, s, t, m=None, cry=False, **k):
    k.setdefault("shirt", "#3c4a3a")
    groom(ctx, x, y, s, t, MV(t) if m is None else m, **k)
    if cry:
        for sg in (-1, 1):
            ph = (t * 2 + (0.5 if sg > 0 else 0)) % 1
            ell(ctx, x + sg * 34 * s, y - 10 * s + ph * 90 * s, 8 * s, 12 * s); ctx.set_source_rgba(0.4, 0.7, 1, 1 - ph); ctx.fill()


def sibel(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#c2477a"); k.setdefault("hair", "#8a4a2b"); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, MS(t) if m is None else m, **k)
    phone_hand(ctx, x - 95 * s, y - 40 * s, s * 1.2, -1, "#2f3640", "#f0c6a4")


def host_phone(ctx, x, y, s, t, **k):
    host(ctx, x, y, s, t, MH(t), **k)
    phone_hand(ctx, x - 95 * s, y - 40 * s, s * 1.2, -1, "#2f3640", "#e2a97f")


def split(ctx, t, left, right, label_l="SİBEL", label_r="STÜDYO"):
    """Telefon konuşması: sol yarı Sibel (ev), sağ yarı stüdyo."""
    ctx.save(); ctx.rectangle(0, 0, 540, H); ctx.clip()
    room_bg(ctx, t); ctx.translate(-270, 0); left(); ctx.restore()
    ctx.save(); ctx.rectangle(540, 0, 540, H); ctx.clip()
    studio_bg(ctx); ctx.translate(270, 0); right(); ctx.restore()
    ctx.set_source_rgb(*rgb(INK)); ctx.rectangle(532, 0, 16, H); ctx.fill()
    for x, lab in ((270, label_l), (810, label_r)):
        rrect(ctx, x - 130, 560, 260, 64, 20); fs(ctx, PAL["cream"], 4); text(ctx, lab, x, 604, 36, PAL["navy"], None)
    vignette(ctx)


def L_sibel(ctx, t, **k):
    return lambda: sibel(ctx, 540, 880, 0.95, t, look=(0.4, 0), **k)


def R_host(ctx, t, cry=True, vs=0.0, **k):
    def f():
        veysi(ctx, 650, 960, 0.75, t, cry=cry, look=(-0.4, 0), smile=vs)
        host_phone(ctx, 370, 880, 0.9, t, look=(0.3, 0), **k)
    return f


# ------------------------------------------------------------------ sahneler
def s_ara(ctx, t, ep):            # Alo Sibel Hanım — Buyurun — Veysi ağlıyor, eşimi çok seviyorum, yanlış anlaşılma — 15 gündür
    split(ctx, t, L_sibel(ctx, t, smile=0.2), R_host(ctx, t, smile=0.6))
    if t > SEG[2]:
        pop_text(ctx, t, SEG[2], "VEYSİ AĞLIYOR!", 810, 760, 54, "#ffffff")
    if t > SEG[3] + 0.5:
        pop_text(ctx, t, SEG[3] + 0.5, "\"EŞİMİ ÇOK SEVİYORUM\"", 540, 400, 62, "#ffd23f")


def s_bitti(ctx, t, ep):          # 5 yıl bitti çok şükür — ilişki de bitti hamdolsun — Veysi Bey'e mutluluklar, yeni hayatında
    split(ctx, t, L_sibel(ctx, t, smile=0.9), R_host(ctx, t, smile=-0.2, laugh=False))
    if t < SEG[8]:
        pop_text(ctx, t, T("şükür", default=12.6), "ÇOK ŞÜKÜR BİTTİ!", 540, 400, 76, "#ffd23f")
    else:
        pop_text(ctx, t, T("mutluluklar", default=16.5), "MUTLULUKLAR VEYSİ BEY!", 540, 400, 64, "#ffffff")


def s_oyun(ctx, t, ep):           # Gözleri doldu bak — mahcup etmesin — Güzel oynuyor — bu kadar iyi oynayan aktör yok
    if t < SEG[12]:
        split(ctx, t, L_sibel(ctx, t, smile=0.2), R_host(ctx, t, smile=0.4))
        pop_text(ctx, t, T("gözleri", default=19.8), "GÖZLERİ DOLDU!", 810, 760, 50, "#ffffff")
    else:
        bg_burst(ctx, "#f3dcb4", "#d9a441")
        veysi(ctx, 540, 860, 1.1, t, m=0.0, cry=True, look=(0, 0), smile=-0.3)
        for k in range(6):   # sahne ışığı + yıldızlar
            a = t * 2 + k
            text(ctx, "★", 540 + math.cos(a) * 380, 700 + math.sin(a) * 200, 50, "#ffd23f", INK, 5)
        vignette(ctx)
        ctx.save(); ctx.translate(540, 380); ctx.rotate(-0.04)
        rrect(ctx, -330, -80, 660, 160, 20); fs(ctx, PAL["cream"], 7)
        text(ctx, "EN İYİ AKTÖR", 0, 25, 70, PAL["red"], None); ctx.restore()
        if t > SEG[13]:
            pop_text(ctx, t, SEG[13] + 0.3, "\"GÜZEL OYNUYOR\"", 540, 1250, 70, "#ffffff")


def s_hediye(ctx, t, ep):         # Sizde kalsın o zaman — hediye gönderelim? — yok — bilet ver geliriz — gelir misiniz? — yok
    split(ctx, t, L_sibel(ctx, t, smile=0.3, angry=0.3), R_host(ctx, t, cry=False, smile=0.5))
    lines = [(SEG[15], "HEDİYE?", "#ffffff"), (SEG[16], "YOK, TEŞEKKÜRLER", "#e8433f"), (SEG[18], "BİLET?", "#ffffff"), (SEG[19], "YOK, SAĞ OLUN", "#e8433f")]
    cur = None
    for st, s_, c in lines:
        if t >= st:
            cur = (st, s_, c)
    if cur:
        x = 270 if cur[2] == "#e8433f" else 810
        pop_text(ctx, t, cur[0], cur[1], x, 400, 38 if len(cur[1]) > 10 else 62, cur[2])
    if SEG[17] <= t < SEG[18]:
        bubble(ctx, 810, 1180, 460, 130, tail_to=(920, 1000)); text(ctx, "BİLET VER, GELİRİZ!", 810, 1195, 34, INK, None)


def s_turkiye(ctx, t, ep):        # Bütün Türkiye benim biletimi arıyor Sibel! — en azından yemek yiyin — yok — affetme — 5 sene oldu
    if t < SEG[22]:
        studio(ctx, t, 1.0)
        host_phone(ctx, 540, 860, 1.15, t, look=(0, 0), smile=-0.2)
        for k in range(10):
            ph = (t * 0.8 + k * 0.1) % 1
            ctx.save(); ctx.translate(80 + (k * 113) % 920, 200 + ph * 900); ctx.rotate(0.3 * math.sin(k))
            rrect(ctx, -60, -30, 120, 60, 8); fs(ctx, "#ffd23f", 4); text(ctx, "BİLET", 0, 12, 26, INK, None); ctx.restore()
        vignette(ctx)
        pop_text(ctx, t, SEG[20], "BÜTÜN TÜRKİYE BİLET ARIYOR!", 540, 360, 56, "#ffffff")
    else:
        split(ctx, t, L_sibel(ctx, t, smile=0.2, angry=0.5), R_host(ctx, t, cry=True, smile=0.2))
        if t < SEG[23]:
            pop_text(ctx, t, SEG[22], "BARİ YEMEK?", 810, 400, 60, "#ffffff")
        elif t < SEG[24]:
            pop_text(ctx, t, SEG[23], "YOK!", 270, 400, 90, "#e8433f")
        elif t < SEG[25]:
            pop_text(ctx, t, SEG[24], "AFFETME!", 810, 400, 70, "#ffd23f")
        else:
            pop_text(ctx, t, SEG[25], "5 SENE OLDU!", 270, 400, 44, "#e8433f")


def s_vukuat(ctx, t, ep):         # Veysi ne yedin bize anlatmadın — daha önce vukuatları oldu mu? — Ohohoho — kadın uzun hava okudu
    to = SEG[28]
    if t < to:
        studio(ctx, t, 0.6)
        host_phone(ctx, 320, 880, 1.0, t, look=(0.6, 0), smile=0.3)
        veysi(ctx, 780, 920, 0.9, t, m=0.0, look=(-0.6, 0), smile=-0.4, wide=1.3)
        vignette(ctx)
        pop_text(ctx, t, SEG[27], "VUKUATI VAR MI?", 540, 420, 76, "#ffffff")
    else:
        split(ctx, t, L_sibel(ctx, t, smile=0.6), R_host(ctx, t, cry=False, smile=0.9, laugh=t > SEG[30]))
        u = back_out(min(1, (t - to) / 0.3))
        ctx.save(); ctx.translate(270, 400); ctx.scale(u, u)
        text(ctx, "OHOHOHOO…", 0, 0, 48, "#ffd23f", INK, 8); ctx.restore()
        for k in range(4):   # nota (uzun hava)
            ph = (t * 0.7 + k / 4) % 1
            text(ctx, "♪", 120 + k * 100, 800 - ph * 300, 60, "#ffffff", INK, 5)
        if t > SEG[30]:
            pop_text(ctx, t, SEG[30], "UZUN HAVA OKUDU!", 810, 760, 48, "#ffffff")


def s_veysi(ctx, t, ep):          # Kadın inatçı — Niye aradın? Daha kötü oldu — Ben melek gibi adamım — kanatsız melek — Hani oğlum?
    tm = SEG[35]
    studio(ctx, t, 1.0 if t > SEG[37] else 0.4)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.9, laugh=t > SEG[37] + 0.3)
    veysi(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=-0.3 if t < tm else 0.8, angry=0.6 if t < tm else 0.0)
    if t > tm:   # kanatlar + hale
        ctx.save(); ctx.translate(780, 900)
        for sg in (-1, 1):
            ctx.save(); ctx.scale(sg, 1); ctx.rotate(0.15 * math.sin(t * 4))
            ctx.move_to(100, 120); ctx.curve_to(260, 0, 320, 160, 260, 300); ctx.curve_to(200, 260, 150, 220, 100, 200); ctx.close_path()
            fs(ctx, "#ffffff", 6); ctx.restore()
        ell(ctx, 0, -175, 80, 20); ctx.set_source_rgb(*rgb("#ffd23f")); ctx.set_line_width(10); ctx.stroke()
        ctx.restore()
        veysi(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.8)
    vignette(ctx)
    if t < SEG[32]:
        pop_text(ctx, t, SEG[31], "KADIN İNATÇI!", 540, 420, 80, "#ffffff")
    elif t < tm:
        pop_text(ctx, t, SEG[32], "NİYE ARADIN?!", 540, 420, 84, "#e8433f")
    elif t < SEG[37]:
        pop_text(ctx, t, T("kanatsız", default=59.0), "KANATSIZ MELEK", 540, 420, 80, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[37], "HANİ OĞLUM?", 540, 420, 90, "#ffffff")
    if t > ep.end - 1.0:
        text(ctx, "Sibel affetmeli miydi?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_ara), (SEG[6] - 0.05, s_bitti), (SEG[10] - 0.05, s_oyun), (SEG[14] - 0.05, s_hediye),
          (SEG[20] - 0.05, s_turkiye), (SEG[26] - 0.05, s_vukuat), (SEG[31] - 0.05, s_veysi)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
