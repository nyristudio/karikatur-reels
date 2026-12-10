import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7360351718443453701"
FIX = {"tersoyuz": "Tersoyuz", "Terso": "Tersoyuz", "kastılmazlı": "kaslı", "Takadınız": "Takıldınız", "öğretlendiler": "iddialaştılar"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 46.95, FIX)
HOOK = ("Duş için spor salonuna…", "ÇIKMA TEKLİFİ ALDI!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
HOST = {1, 15, 18, 20, 22}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "A") for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MA = lambda t: ep.M(t) if who(t) == "A" else 0.0


def adam(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#2b2b2e")
    groom(ctx, x, y, s, t, MA(t) if m is None else m, **k)


def sarisin(ctx, x, y, s, t, **k):
    bride(ctx, x, y, s, t, 0.0, shirt="#e85d8a", hair="#e8c15a", collar=False, **k)


def kasli(ctx, x, y, s, t):
    groom(ctx, x, y, s, t, 0.0, shirt="#d9d9d9", smile=0.8)
    for sg in (-1, 1):
        ell(ctx, x + sg * 120 * s, y + 20 * s, 50 * s, 60 * s); fs(ctx, "#e3a77d", 5)


def ev_bg(ctx, t):
    bg_flat(ctx, "#8fa3a8")
    for k in range(12):
        x = (k * 173) % W; y = 150 + (k * 97) % 900
        ell(ctx, x, y, 40 + (k % 3) * 20, 30 + (k % 2) * 20); ctx.set_source_rgba(0.25, 0.35, 0.25, 0.55); ctx.fill()
    ctx.rectangle(0, 1150, W, 770); ctx.set_source_rgb(*rgb("#5d5148")); ctx.fill()
    rrect(ctx, 700, 760, 260, 300, 10); fs(ctx, "#c9cdd2", 6)
    for k in range(6):
        ctx.move_to(720 + k * 40, 780); ctx.line_to(720 + k * 40, 1040); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(680, 760); ctx.line_to(980, 1060); ctx.move_to(980, 760); ctx.line_to(680, 1060)
    ctx.set_source_rgb(*rgb("#e8433f")); ctx.set_line_width(14); ctx.stroke()
    hatch(ctx, 0, 0, W, H, 0.06)


def gym_bg(ctx, t):
    bg_flat(ctx, "#e9edf0")
    rrect(ctx, 0, 180, W, 120, 0); fs(ctx, "#2a2f3a", 0)
    text(ctx, "SPOR SALONU", 540, 262, 64, "#ffd23f", None)
    for k in range(3):
        x = 140 + k * 400
        rrect(ctx, x - 20, 500, 40, 200, 6); fs(ctx, "#555555", 4)
    ctx.rectangle(0, 1150, W, 770); ctx.set_source_rgb(*rgb("#4a5560")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def kosu_bandi(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -200, 0, 400, 50, 16); fs(ctx, "#333333", 6)
    for k in range(6):
        xx = -180 + ((t * 300 + k * 70) % 360)
        ctx.rectangle(xx, 10, 6, 30); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.fill()
    rrect(ctx, 150, -300, 26, 300, 8); fs(ctx, "#555555", 5)
    rrect(ctx, 100, -330, 120, 50, 10); fs(ctx, "#2a2f3a", 5)
    ctx.restore()


def kos(ctx, t, x):
    return math.sin(t * 14) * 12


# ------------------------------------------------------------------ sahneler
def s_ev(ctx, t, ep):              # Doğal gaz yok — fakirsin — sabah küfleniyorum
    ev_bg(ctx, t)
    sh = 6 * math.sin(t * 40)
    adam(ctx, 360 + sh, 900, 1.0, t, look=(0.4, 0), smile=-0.4)
    vignette(ctx)
    if t < SEG[1]:
        pop_text(ctx, t, T("doğal", 0, 2.5), "DOĞALGAZ YOK!", 540, 420, 84, "#ffffff")
    elif t < SEG[3]:
        pop_text(ctx, t, SEG[1], "FAKİRSİN!", 540, 420, 100, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[3], "SABAH KÜFLENİYORUM", 540, 420, 68, "#9fe0a0")


def s_fikir(ctx, t, ep):           # Ne yapayım — 80 liralık spor salonu — duş işini hallederim, yalandan koşayım
    gym_bg(ctx, t)
    kosu_bandi(ctx, 520, 1265, 1.2, t)
    adam(ctx, 520, 880 + kos(ctx, t, 0), 0.95, t, look=(0.2, 0), smile=0.6)
    vignette(ctx)
    if t < SEG[7]:
        pop_text(ctx, t, SEG[6], "NE YAPAYIM?", 540, 420, 90, "#ffffff")
    elif t < SEG[8]:
        ctx.save(); ctx.translate(540, 470); ctx.rotate(-0.05); rrect(ctx, -260, -70, 520, 140, 16); fs(ctx, "#fff4d6", 7)
        text(ctx, "AYLIK 80 TL", 0, 24, 64, PAL["red"], None); ctx.restore()
    else:
        pop_text(ctx, t, SEG[8], "AMAÇ: SICAK DUŞ!", 540, 420, 80, "#ffd23f")
        for k in range(3):
            ph = (t * 0.7 + k / 3) % 1
            ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - ph)); ell(ctx, 300 + k * 240, 640 - ph * 120, 50, 40); ctx.fill()


def s_kiz(ctx, t, ep):             # Sarışın çok güzel bir kız — sürekli yanımda koşuyor — dalga geçiyorlar, kaslı adamlar var
    gym_bg(ctx, t)
    kosu_bandi(ctx, 320, 1250, 1.0, t)
    kosu_bandi(ctx, 750, 1255, 1.0, t)
    adam(ctx, 320, 900 + kos(ctx, t, 0), 0.85, t, look=(0.6, 0), smile=0.3)
    sarisin(ctx, 750, 910 + kos(ctx, t + 0.3, 0), 0.85, t, look=(-0.6, 0), smile=0.9)
    if t > SEG[12]:
        kasli(ctx, 120, 860, 0.7, t); kasli(ctx, 960, 860, 0.7, t)
    vignette(ctx)
    if t < SEG[10]:
        pop_text(ctx, t, SEG[9], "SARIŞIN, ÇOK GÜZEL", 540, 420, 72, "#ffd23f")
        for k in range(3):
            heart(ctx, 640 + k * 70, 600 + 20 * math.sin(t * 5 + k), 22)
    elif t < SEG[11]:
        pop_text(ctx, t, SEG[10], "HEP YANIMDA KOŞUYOR", 540, 420, 66, "#ffffff")
    elif t < SEG[12]:
        pop_text(ctx, t, SEG[11], "DALGA MI GEÇİYORLAR?", 540, 420, 64, "#ffffff")
    else:
        pop_text(ctx, t, SEG[12], "BURADA KASLILAR VAR!", 540, 420, 66, "#ffd23f")


def s_mesaj(ctx, t, ep):           # Facebook'tan yazışıyoruz — senden hoşlanıyorum — bir ay oldu, görüşelim
    room_bg(ctx, t)
    def scr(c):
        c.set_source_rgb(*rgb("#e9ebee")); c.paint()
        rrect(c, -270, -330, 540, 80, 0); fs(c, "#3b5998", 0); text(c, "MESAJLAR", 0, -280, 34, "#ffffff", None)
        if t > T("senden", SEG[13], SEG[13] + 3) - 0.3:
            rrect(c, -250, -200, 470, 150, 24); fs(c, "#ffffff", 4)
            text(c, "SENDEN", -15, -140, 40, INK, None); text(c, "HOŞLANIYORUM!", -15, -90, 40, PAL["red"], None)
        if t > SEG[14]:
            rrect(c, -250, -10, 470, 150, 24); fs(c, "#ffffff", 4)
            text(c, "BİR AY OLDU,", -15, 50, 38, INK, None); text(c, "GÖRÜŞELİM!", -15, 100, 38, INK, None)
    phone_photo(ctx, 540, 900, 1.0, t, SEG[13], scr)
    vignette(ctx)


def s_final(ctx, t, ep):           # Ne kadar nazikmiş — en ilginç çıkma teklifi — kabul ettin mi? tabi — 5 sene — 73 kiloya düştüm
    studio(ctx, t, 0.5 if t < SEG[21] else 1.0)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.8, laugh=t > SEG[23])
    adam(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.8)
    vignette(ctx)
    if t < SEG[17]:
        pop_text(ctx, t, SEG[15], "NE KADAR NAZİKMİŞ!", 540, 440, 72, "#ffffff")
    elif t < SEG[18]:
        pop_text(ctx, t, SEG[17], "EN İLGİNÇ TEKLİF", 540, 440, 76, "#ffd23f")
    elif t < SEG[19]:
        pop_text(ctx, t, SEG[18], "KABUL ETTİN Mİ?", 540, 440, 78, "#ffffff")
    elif t < SEG[20]:
        pop_text(ctx, t, SEG[19], "TABİ CANIM!", 540, 440, 90, "#ffd23f")
    elif t < SEG[23]:
        pop_text(ctx, t, SEG[21], "5 SENE!", 540, 440, 110, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[23], "73 KİLOYA DÜŞTÜM!", 540, 440, 78, "#ffffff")
    if t > ep.end - 1.0:
        text(ctx, "En ilginç çıkma teklifiniz?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_ev), (SEG[6] - 0.05, s_fikir), (SEG[9] - 0.05, s_kiz), (SEG[13] - 0.05, s_mesaj), (SEG[15] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
