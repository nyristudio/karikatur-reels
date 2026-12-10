import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7572506448127741192"
FIX = {"gitmemiştim": "gitmemiş", "dedim": ""}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 48.1, FIX)
HOOK = ("Kocasıyla tanıştığı yer…", "ADAMIN KENDİ DÜĞÜNÜ!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
HOST = {1, 2, 10, 12, 15, 16, 18, 19, 20, 21, 24, 25, 26}
MAN = {5}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else ("M" if i in MAN else "W")) for i, s in enumerate(segs)]
SEG = [s["w"][0][0] for s in segs]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MW = lambda t: ep.M(t) if who(t) == "W" else 0.0
MM = lambda t: ep.M(t) if who(t) == "M" else 0.0
HAIR = "#1d1512"


def wife(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#232326"); k.setdefault("hair", HAIR); k.setdefault("collar", False)
    bride(ctx, x, y, s, t, MW(t) if m is None else m, **k)


def husband(ctx, x, y, s, t, m=None, **k):
    k.setdefault("shirt", "#7a3b2e"); k.setdefault("plaid", "#4a2a24")
    groom(ctx, x, y, s, t, MM(t) if m is None else m, **k)


def gold(ctx, x, y, r, a=1.0):
    ctx.save(); ctx.translate(x, y)
    ell(ctx, 0, 0, r, r); ctx.set_source_rgba(0.95, 0.75, 0.2, a); ctx.fill_preserve()
    ctx.set_source_rgba(0.45, 0.3, 0.05, a); ctx.set_line_width(4); ctx.stroke()
    ell(ctx, 0, 0, r * 0.6, r * 0.6); ctx.stroke()
    ctx.restore()


def wed_couple(ctx, x, y, s, t, m_groom=0.0, look=(0, 0)):
    """Damat (koca) + gelin (ilk eş): beyaz gelinlik, siyah damatlık."""
    groom(ctx, x - 120 * s, y, s, t, m_groom, look=look, shirt="#22232a", smile=0.6)
    ctx.save(); ctx.translate(x - 120 * s, y + 70 * s); ctx.scale(s, s)
    ctx.move_to(-20, 0); ctx.line_to(0, 40); ctx.line_to(20, 0); ctx.close_path(); fs(ctx, "#ffffff", 3)
    ctx.restore()
    ell(ctx, x + 120 * s, y + 0 * s, 118 * s, 160 * s); ctx.set_source_rgb(*rgb("#8a5a2b")); ctx.fill()
    ctx.save(); ctx.translate(x + 120 * s, y + 330 * s); ctx.scale(s, s)
    ctx.move_to(-150, 250); ctx.curve_to(-120, 50, -80, 0, 0, 0); ctx.curve_to(80, 0, 120, 50, 150, 250); ctx.close_path(); fs(ctx, "#fbf8f2", 6)
    ctx.restore()
    bride(ctx, x + 120 * s, y, s, t, 0.0, look=(-0.4, 0), shirt="#fbf8f2", hair="#8a5a2b", collar=False, smile=0.7)
    ctx.save(); ctx.translate(x + 120 * s, y - 150 * s); ctx.scale(s, s)       # duvak + taç
    ctx.move_to(-60, 0); ctx.curve_to(-160, 120, -140, 300, -110, 380); ctx.line_to(110, 380); ctx.curve_to(140, 300, 160, 120, 60, 0)
    ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    for k in range(5):
        ell(ctx, -40 + k * 20, -4, 8, 12); fs(ctx, "#e3c34a", 3)
    ctx.restore()


def wedding_bg(ctx, t, lights=True):
    hall_bg(ctx, t, "DÜĞÜNÜMÜZE HOŞ GELDİNİZ", "#5a2a45")
    if lights:
        for k in range(12):
            x = 40 + k * 92; on = (int(t * 4) + k) % 3 == 0
            ell(ctx, x, 360 + 30 * math.sin(k), 14, 14); fs(ctx, "#ffe8a0" if on else "#b89a5a", 3)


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


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):          # Ben eşimle eşimin düğününde tanıştım — Yasak Elma dizisi değil mi bu?
    studio(ctx, t, 0.8 if t > 1.9 else 0.0)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.6, laugh=1.9 < t < 2.5)
    wife(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.8)
    vignette(ctx)
    if t < SEG[1] - 0.05:
        pop_text(ctx, t, T("düğününde", default=1.2), "EŞİMİN DÜĞÜNÜNDE!", 540, 640, 80, "#ffd23f")
    else:
        u = back_out(min(1, (t - SEG[1]) / 0.3))
        ctx.save(); ctx.translate(300, 470); ctx.scale(u, u)          # yasak elma
        ell(ctx, 0, 0, 110, 100); fs(ctx, PAL["red"], 7)
        rrect(ctx, -8, -140, 16, 60, 6); fs(ctx, "#5a3a22", 4)
        ell(ctx, 40, -110, 46, 22); fs(ctx, PAL["tree"], 4)
        ctx.restore()
        pop_text(ctx, t, T("Yasak", default=2.6), "YASAK ELMA?!", 640, 640, 86, "#ffffff")


def s_bag(ctx, t, ep):            # Eşimin kardeşi benim çocukluk arkadaşımın eşi — kendi erkek arkadaşımla gitmiştim
    wedding_bg(ctx, t)
    tb = T("Oraya", default=8.9)
    wed_couple(ctx, 330, 860, 0.75, t, look=(0.4, 0))
    if t < tb:
        # akrabalık kartı
        ctx.save(); ctx.translate(780, 900)
        rrect(ctx, -250, -330, 500, 660, 30); fs(ctx, PAL["cream"], 6)
        rows = [("DAMAT", T("Eşimin", default=6.0)), ("↓ kardeşi", T("kardeşi", default=6.6)),
                ("↓ eşi", T("eşi", after=7.5, default=8.2)), ("ÇOCUKLUK", T("çocukluk", default=7.3)), ("ARKADAŞIM", T("arkadaşımın", default=7.7))]
        for i, (lab, tt) in enumerate(rows):
            if t > tt:
                text(ctx, lab, 0, -230 + i * 120, 52 if i in (0, 3, 4) else 40, PAL["red"] if i in (0, 4) else INK, None)
        ctx.restore()
    else:
        wife(ctx, 690, 960, 0.75, t, look=(-0.6, 0), smile=0.4)
        groom(ctx, 900, 960, 0.75, t, 0.0, look=(-0.5, 0), shirt="#4f8a8b", smile=0.5)     # o zamanki sevgilisi
        heart(ctx, 795, 700, 34)
        pop_text(ctx, t, T("erkek", default=10.4), "SEVGİLİSİYLE GELMİŞ!", 640, 560, 66, "#ffd23f")
    table(ctx, 1300, t, 6)
    vignette(ctx)


def s_taki(ctx, t, ep):           # (koca) Bana takı takmışlığı var ya — Neyse yabancıya gitmemiş
    tn = T("Neyse", default=14.8)
    if t < tn:
        wedding_bg(ctx, t)
        wed_couple(ctx, 380, 860, 0.85, t, look=(0.5, 0))
        wife(ctx, 820, 900, 0.85, t, m=0.0, look=(-0.6, 0), smile=0.6)
        k = min(1, max(0, (t - SEG[5] - 0.3) / 0.8))
        gold(ctx, 720 - 330 * ease(k), 980 - 40 * ease(k), 40)
        rrect(ctx, 210, 960, 120, 10, 4); ctx.set_source_rgb(*rgb(PAL["red"])); ctx.fill()     # kurdele
        vignette(ctx)
        # sağ üstte konuşan koca (seyircide)
        ctx.save(); rrect(ctx, 600, 260, 440, 420, 30); ctx.clip(); studio_bg(ctx)
        husband(ctx, 820, 470, 0.7, t, look=(-0.4, 0), smile=0.8); ctx.restore()
        rrect(ctx, 600, 260, 440, 420, 30); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(10); ctx.stroke()
        pop_text(ctx, t, T("takı", default=13.0), "BANA ALTIN TAKTI!", 420, 1180, 74, "#ffd23f")
    else:
        bg_burst(ctx, "#f3dcb4", "#d9a441")
        wife(ctx, 540, 880, 1.1, t, look=(0, 0), smile=1.0)
        k = min(1, (t - tn) / 1.0)
        for i in range(5):
            a = i * 1.25 + t * 2
            gold(ctx, 540 + math.cos(a) * 300 * (1 - k * 0.6), 700 + math.sin(a) * 160 * (1 - k * 0.6), 36)
        vignette(ctx)
        pop_text(ctx, t, tn, "ALTIN EVDE KALDI 😅", 540, 380, 74, "#ffffff")


def s_bekle(ctx, t, ep):          # orada bir şey olmadı — 1-2 yıl bekledim ayrılmasını — bir yıla kalmaz ayrılır
    room_bg(ctx, t)
    tb = T("bekledim", default=21.8)
    wife(ctx, 360, 900, 1.0, t, look=(0.5, -0.1), smile=0.4 if t < tb else 0.9)
    # takvim
    ctx.save(); ctx.translate(800, 640)
    rrect(ctx, -170, -200, 340, 400, 20); fs(ctx, "#ffffff", 6)
    ctx.rectangle(-170, -200, 340, 90); ctx.set_source_rgb(*rgb(PAL["red"])); ctx.fill()
    n = 0 if t < tb else int((t - tb) * 4)
    months = ["OCAK", "ŞUBAT", "MART", "NİSAN", "MAYIS", "HAZİRAN", "TEMMUZ", "AĞUSTOS", "EYLÜL", "EKİM", "KASIM", "ARALIK"]
    text(ctx, months[n % 12], 0, -140, 46, "#ffffff", None)
    text(ctx, str(2019 + n // 12), 0, 60, 110, INK, None)
    ctx.restore()
    vignette(ctx)
    if t < tb:
        pop_text(ctx, t, SEG[7], "O GÜN BİR ŞEY OLMADI…", 540, 560, 66, "#ffffff")
    elif t < SEG[9]:
        pop_text(ctx, t, tb, "BEKLEDİ…", 540, 560, 90, "#ffd23f")
    else:
        bubble(ctx, 540, 480, 920, 170, tail_to=(380, 700))
        text(ctx, "BİR YILA KALMAZ AYRILIRLAR!", 540, 495, 48, INK, None)


def s_neden(ctx, t, ep):          # Neden? — Kızın annesi bayıldı — takılar diğer tarafta kaldı — standart muhabbetler
    wedding_bg(ctx, t)
    ta = T("bayıldı", default=27.2)
    # bayılan gelin annesi
    ctx.save(); ctx.translate(380, 1150); ctx.rotate(-1.25 if t > ta else 0.0); ctx.translate(-380, -1150)
    bride(ctx, 380, 870, 0.8, t, 0.0, look=(0, -0.3), shirt="#6a4c93", hair="#9a9a9a", collar=False, smile=-0.4)
    ctx.restore()
    if t > ta:
        for k in range(4):
            a = t * 4 + k * 1.6
            text(ctx, "★", 330 + math.cos(a) * 80, 950 + math.sin(a) * 30, 40, "#ffd23f", INK, 4)
    tk = T("takılar", default=28.3)
    if t > tk:   # iki aile altını çekiştiriyor
        k = math.sin(t * 6) * 40
        groom(ctx, 640 + k * 0.3, 900, 0.7, t, 0.0, look=(0.5, 0), angry=1.0, shirt="#33415c")
        bride(ctx, 920 + k * 0.3, 900, 0.7, t, 0.0, look=(-0.5, 0), angry=1.0, shirt="#c2477a", collar=False)
        for i in range(3):
            gold(ctx, 780 + k + i * 30, 1020 + 10 * math.sin(t * 9 + i), 30)
        pop_text(ctx, t, tk, "TAKI KAVGASI!", 780, 560, 80, "#e8433f")
    vignette(ctx)
    if t < tk:
        pop_text(ctx, t, ta, "GELİNİN ANNESİ BAYILDI!", 540, 560, 74, "#ffffff")


def s_muge(ctx, t, ep):           # Özür dileyerek — Müge Anlı gibi olmuş
    studio(ctx, t, 1.0)
    tv(ctx, 540, 560, 1.0, t, "AİLE KAVGASI")
    host(ctx, 300, 1000, 0.85, t, MH(t), look=(0.6, -0.3), smile=0.9, laugh=int(t * 3) % 2 == 0)
    wife(ctx, 780, 1010, 0.8, t, look=(-0.6, 0), smile=0.8)
    vignette(ctx)


def s_ayrildi(ctx, t, ep):        # Bir yıl sonra ayrıldılar — Haberi geldi sana — Oley dedin
    to = T("Oley", default=35.9)
    if t < to:
        bg_flat(ctx, "#3a3346"); hatch(ctx, 0, 0, W, H, 0.06)
        k = min(1, max(0, (t - SEG[17] - 0.3) / 0.5))
        for sg in (-1, 1):
            ctx.save(); ctx.translate(540 + sg * 70 * k, 760); ctx.rotate(sg * 0.2 * k)
            ctx.move_to(0, -200); ctx.line_to(-30, -80); ctx.line_to(30, 20); ctx.line_to(-20, 140); ctx.line_to(0, 260)
            ctx.line_to(sg * 600, 260); ctx.line_to(sg * 600, -400); ctx.close_path(); ctx.clip()
            heart(ctx, 0, 0, 300); ctx.restore()
        vignette(ctx)
        pop_text(ctx, t, SEG[17], "1 YIL SONRA: AYRILDILAR", 540, 380, 70, "#ffffff")
    else:
        bg_burst(ctx, "#ffe08a", "#d9a441")
        for k in range(30):
            ph = (t * 0.7 + k * 0.137) % 1
            ctx.set_source_rgb(*rgb(["#e8433f", "#4a7bd1", "#34a853", "#ffffff"][k % 4]))
            ctx.rectangle((k * 97) % W, ph * H, 18, 30); ctx.fill()
        wife(ctx, 540, 860, 1.15, t, m=0.0, look=(0, -0.2), smile=1.0, wide=1.2)
        vignette(ctx)
        pop_text(ctx, t, to, "OLEEEY!", 540, 400, 120, "#e8433f")


def s_misafir(ctx, t, ep):        # Sizin düğününüze gelenlere yenge iyi baksaydı — sıradaki eşin oradan gelebilirdi
    wedding_bg(ctx, t)
    groom(ctx, 540, 860, 0.85, t, 0.0, look=(0, 0), shirt="#22232a", smile=0.5, wide=1.2)
    for i, (xx, col, hc) in enumerate(((170, "#c2477a", "#c99a52"), (910, "#4f8a8b", "#3b2419"))):
        bride(ctx, xx, 960, 0.7, t, 0.0, look=(0.6 if xx < 540 else -0.6, 0), shirt=col, hair=hc, collar=False, smile=0.9)
        heart(ctx, xx, 700 + 20 * math.sin(t * 4 + i), 30)
    table(ctx, 1300, t, 6)
    vignette(ctx)
    pop_text(ctx, t, SEG[20], "MİSAFİRLERE DİKKAT!", 540, 540, 74, "#ffffff")
    if t > T("sonraki", default=41.0):
        pop_text(ctx, t, T("sonraki", default=41.0), "SIRADAKİ EŞ ORADA!", 540, 1180, 74, "#ffd23f")


def s_nikah(ctx, t, ep):          # Düğün yapmadık. Nikahtı. — O yüzden nikah yaptın, akıllıca — Ben korktum ona
    bg_flat(ctx, "#cfe0d8")
    rrect(ctx, 290, 200, 500, 120, 14); fs(ctx, PAL["navy"], 6)
    text(ctx, "NİKAH SALONU", 540, 280, 54, "#ffffff", None)
    rrect(ctx, 140, 1150, 800, 70, 10); fs(ctx, "#8a5a2b", 6)
    ctx.rectangle(0, 1300, W, 620); ctx.set_source_rgb(*rgb("#9fb0a8")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)
    husband(ctx, 360, 860, 0.85, t, m=0.0, look=(0.5, 0), smile=0.7, shirt="#22232a", plaid=None)
    wife(ctx, 720, 880, 0.85, t, look=(-0.5, 0), smile=0.8, shirt="#fbf8f2")
    text(ctx, "DAVETLİ: 0", 540, 1205, 44, "#ffffff", None)
    vignette(ctx)
    tk = T("korktum", default=47.3)
    if t < SEG[24]:
        pop_text(ctx, t, SEG[22], "DÜĞÜN YOK, SADECE NİKAH!", 540, 470, 64, "#ffd23f")
    elif t < tk - 0.2:
        pop_text(ctx, t, T("akıllıca", default=46.8), "AKILLICA!", 540, 470, 90, "#ffffff")
    else:
        pop_text(ctx, t, tk - 0.2, "BEN KORKTUM!", 540, 470, 100, "#e8433f")
    if t > ep.end - 1.6:
        text(ctx, "Sen olsan düğün yapar mıydın?", 540, 1700, 38, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[2] - 0.05, s_bag), (SEG[5] - 0.05, s_taki), (SEG[7] - 0.05, s_bekle),
          (SEG[10] - 0.05, s_neden), (SEG[15] - 0.05, s_muge), (SEG[17] - 0.05, s_ayrildi), (SEG[20] - 0.05, s_misafir),
          (SEG[22] - 0.05, s_nikah)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
