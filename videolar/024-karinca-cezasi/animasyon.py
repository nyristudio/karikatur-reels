import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7430520823053700358"
FIX = {"çarşısında": "çarşı iznimizde", "askerini": "askerliğini", "içtim": "içtimaya", "aya": "", "Nebete": "Nöbete",
       "fecrini": "", "Bunlar": "Bu kadar", "Kumam": "Kuzenim", "komutanda": "komutanla", "demedim": "demedi"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 70.85, FIX)
HOOK = ("Askerde aldığı ceza:", "1 HAFTA KARINCA BAKICILIĞI!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
HOST = {15, 25, 37, 50}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, "H" if i in HOST else "N") for i, s in enumerate(segs)]
SEG = [s["w"][0][0] for s in segs]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MN = lambda t: ep.M(t) if who(t) == "N" else 0.0
CAMO = "#6b7a45"


def soldier(ctx, x, y, s, t, m=None, look=(0, 0), smile=0.3, wide=1.0, sweat=False, salute=False, ant=False, angry=0.0):
    legs(ctx, x, y + 300 * s, s, "#56633a", shoes="#1b1b1b")
    body(ctx, x, y + 70 * s, s, CAMO)
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    for k in range(7):   # kamuflaj lekeleri
        ell(ctx, -90 + (k * 53) % 180, 60 + (k * 71) % 170, 26, 16); ctx.set_source_rgba(0.25, 0.3, 0.15, 0.55); ctx.fill()
    ctx.restore()
    head(ctx, x, y - 30 * s, s, "#e6b08a", MN(t) if m is None else m, look, cap=True, smile=smile, wide=wide, angry=angry)
    if salute:
        arm(ctx, x + 110 * s, y + 100 * s, x + 80 * s, y - 70 * s, s, CAMO, "#e6b08a")
    if ant:
        draw_ant(ctx, x + 105 * s, y + 70 * s, 0.35 * s, t, -0.3)
    if sweat:
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1
            ctx.set_source_rgba(0.5, 0.8, 1, 1 - ph); ell(ctx, x + 100 * s, y - 80 * s + ph * 120 * s, 10 * s, 16 * s); ctx.fill()


def commander(ctx, x, y, s, t, m, look=(0, 0), angry=0.6, smile=-0.2, point=False):
    legs(ctx, x, y + 300 * s, s, "#56633a", shoes="#1b1b1b")
    body(ctx, x, y + 70 * s, s, "#5d6b3a")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    for sg in (-1, 1):
        rrect(ctx, sg * 95 - 30, 10, 60, 24, 6); fs(ctx, "#d9a441", 4)
    for k in range(3):
        ell(ctx, -60 + k * 22, 90, 9, 9); fs(ctx, PAL["red"], 2)
    ctx.restore()
    head(ctx, x, y - 30 * s, s, "#d9976b", m, look, cap=True, moustache=True, angry=angry, smile=smile)
    if point:
        arm(ctx, x - 110 * s, y + 100 * s, x - 260 * s, y + 40 * s, s, "#5d6b3a", "#d9976b")


def draw_ant(ctx, x, y, s, t, rot=0.0, scared=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(rot)
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(7)
    for i in range(3):
        for sg in (-1, 1):
            a = 0.3 * math.sin(t * 14 + i * 2 + (0 if sg > 0 else math.pi))
            ctx.move_to(-30 + i * 40, 0); ctx.line_to(-50 + i * 40 + 30 * a, sg * 70); ctx.stroke()
    ell(ctx, -90, 0, 60, 46); fs(ctx, "#5a2a1e", 6)
    ell(ctx, 0, 0, 40, 32); fs(ctx, "#5a2a1e", 6)
    ell(ctx, 75, -10, 42, 38); fs(ctx, "#5a2a1e", 6)
    for sg in (-1, 1):
        ctx.move_to(100, -35); ctx.curve_to(120, -80, 150 + sg * 10, -100, 170, -90 + sg * 20); ctx.set_source_rgb(*rgb(INK)); ctx.stroke()
    ell(ctx, 88, -18, 12, 12); fs(ctx, "#ffffff", 3); ell(ctx, 91, -18, 5, 5); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
    ctx.restore()


def barracks_bg(ctx, t, sign="KIŞLA"):
    bg_flat(ctx, "#d8c39a")
    for y in range(80, 1250, 90):
        ctx.rectangle(0, y, W, 4); ctx.set_source_rgba(0.45, 0.35, 0.2, 0.25); ctx.fill()
    rrect(ctx, 300, 170, 480, 120, 14); fs(ctx, "#5d6b3a", 6)
    text(ctx, sign, 540, 252, 60, "#f6ecd6", None)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#7c6a4f")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.06)


def office_bg(ctx, t):
    bg_flat(ctx, "#cfd6b8")
    rrect(ctx, 290, 190, 500, 110, 12); fs(ctx, "#5d6b3a", 6)
    text(ctx, "BÖLÜK KOMUTANI", 540, 265, 50, "#f6ecd6", None)
    rrect(ctx, 60, 1100, 960, 90, 10); fs(ctx, "#6b4a2b", 7)       # masa
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#8a7a5a")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def jar(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -110, -150, 220, 280, 40); ctx.set_source_rgba(0.8, 0.92, 0.95, 0.5); ctx.fill_preserve()
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(7); ctx.stroke()
    rrect(ctx, -90, -185, 180, 44, 10); fs(ctx, PAL["red"], 6)
    ctx.restore()
    draw_ant(ctx, x, y + 20 * s, 0.6 * s, t, 0.1 * math.sin(t * 2))


def butt(ctx, x, y, s, rot=0.0, face=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(rot)
    rrect(ctx, -60, -16, 80, 32, 8); fs(ctx, "#f4f1ea", 5)
    rrect(ctx, 20, -16, 50, 32, 8); fs(ctx, "#d9a441", 5)
    ctx.set_source_rgba(0.3, 0.3, 0.3, 0.8); ell(ctx, -60, 0, 10, 14); ctx.fill()
    if face:
        for ex in (-30, -8):
            ell(ctx, ex, -2, 5, 6); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(3); ctx.arc(-19, 12, 8, 3.6, 5.8); ctx.stroke()   # üzgün
    ctx.restore()


# ------------------------------------------------------------------ sahneler
def s_kibris(ctx, t, ep):         # 2017'de askerdeydim Kıbrıs'ta — çarşı izninde uygunsuz yerde yakalandık — bir olay yaptık
    tc = SEG[1]
    if t < tc:
        barracks_bg(ctx, t, "KIBRIS")
        soldier(ctx, 540, 880, 1.15, t, look=(0, 0), smile=0.6, salute=True)
        vignette(ctx)
        if t > 3.0:
            pop_text(ctx, t, 3.0, "2017 • KIBRIS", 540, 470, 90, "#ffd23f")
    else:
        bg_flat(ctx, "#2b2f45")
        for k in range(8):
            ctx.set_source_rgba(1, 0.8, 0.3, 0.3 + 0.2 * math.sin(t * 4 + k)); ell(ctx, 80 + k * 135, 380, 40, 40); ctx.fill()
        ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#3a3a40")); ctx.fill(); hatch(ctx, 0, 0, W, H, 0.05)
        sh = 4 * math.sin(t * 30)
        soldier(ctx, 400 + sh, 900, 0.95, t, look=(0.4, 0), smile=-0.2, wide=1.3, sweat=True)
        soldier(ctx, 700 - sh, 900, 0.95, t, m=0.0, look=(-0.4, 0), smile=-0.2, wide=1.3, sweat=True)
        g = cairo.RadialGradient(550, 700, 20, 550, 700, 420)   # el feneri
        g.add_color_stop_rgba(0, 1, 1, 0.8, 0.45); g.add_color_stop_rgba(1, 1, 1, 0.8, 0)
        ctx.set_source(g); ctx.paint()
        vignette(ctx)
        pop_text(ctx, t, tc + 0.3, "İLK ÇARŞI İZNİ…", 540, 560, 80, "#ffffff")
        if t > SEG[2]:
            pop_text(ctx, t, SEG[2], "YAKALANDIK!", 540, 700, 90, "#e8433f")


def s_komutan(ctx, t, ep):        # Komutan çağırdı — askerliğini uzatırım ama uzatmayacağım — mülayim çocuklar — ceza vereceğim
    office_bg(ctx, t)
    tm = T("mülayim", default=7.5)
    commander(ctx, 300, 880, 1.0, t, MN(t) if t > SEG[4] - 0.1 else 0.0, look=(0.5, 0), angry=0.9 if t < tm else 0.2, smile=-0.4 if t < tm else 0.4)
    soldier(ctx, 680, 920, 0.85, t, m=0.0, look=(-0.5, 0), smile=-0.1, salute=True, sweat=t < tm)
    soldier(ctx, 900, 920, 0.85, t, m=0.0, look=(-0.5, 0), smile=-0.1, salute=True, sweat=t < tm)
    vignette(ctx)
    if t < SEG[4]:
        pop_text(ctx, t, SEG[3], "KOMUTANIN ODASI", 540, 520, 76, "#ffffff")
    elif t < tm:
        pop_text(ctx, t, SEG[4], "ASKERLİĞİNİZİ UZATIRIM!", 540, 520, 66, "#e8433f")
    elif t < SEG[6]:
        pop_text(ctx, t, tm, "MÜLAYİM ÇOCUKLAR…", 540, 520, 74, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[6], "SİZE BİR CEZA…", 540, 520, 80, "#ffd23f")


def s_karinca(ctx, t, ep):        # Bir tane karınca verdi — atom karınca büyük — bir hafta zimmetliyorum
    office_bg(ctx, t)
    commander(ctx, 260, 880, 0.95, t, 0.0, look=(0.5, 0), angry=0.2, smile=0.3)
    soldier(ctx, 800, 920, 0.9, t, m=MN(t), look=(-0.5, 0), smile=0.0, wide=1.4)
    ta = T("atom", default=11.0)
    sc = 0.5 if t < ta else 0.5 + 0.5 * back_out(min(1, (t - ta) / 0.4))
    jar(ctx, 540, 760, sc, t)
    vignette(ctx)
    if t < ta:
        pop_text(ctx, t, SEG[7], "CEZA: 1 KARINCA", 540, 420, 84, "#ffd23f")
    elif t < SEG[9]:
        pop_text(ctx, t, ta, "ATOM KARINCA!", 540, 420, 90, "#e8433f")
    else:
        u = back_out(min(1, (t - SEG[9]) / 0.3))
        ctx.save(); ctx.translate(540, 420); ctx.scale(u, u); ctx.rotate(-0.05)
        rrect(ctx, -330, -110, 660, 220, 14); fs(ctx, PAL["cream"], 6)
        text(ctx, "ZİMMET FİŞİ", 0, -40, 50, PAL["red"], None)
        text(ctx, "1 adet karınca • 1 hafta", 0, 40, 40, INK, None)
        ctx.restore()


def s_google(ctx, t, ep):         # Google'dan bakıyoruz ne yer ne içer — çok güzel görev — kahvaltıya gidip reçel alıyordum
    tk = T("Ben", after=17.8, default=18.0)
    if t < tk:
        barracks_bg(ctx, t, "KOĞUŞ")
        soldier(ctx, 300, 920, 0.9, t, look=(0.5, 0.2), smile=0.5)
        jar(ctx, 300, 1150, 0.35, t)
        def scr(c):
            c.set_source_rgb(1, 1, 1); c.paint()
            rrect(c, -130, -250, 260, 56, 28); fs(c, "#f1f1f1", 3)
            text(c, "karınca ne yer?", 0, -212, 24, INK, None)
            for i in range(4):
                c.rectangle(-120, -150 + i * 80, 240 * (0.6 + 0.1 * i), 14); c.set_source_rgb(*rgb("#4a7bd1")); c.fill()
                c.rectangle(-120, -120 + i * 80, 200, 10); c.set_source_rgb(*rgb("#9a9a9a")); c.fill()
        phone_photo(ctx, 760, 700, 0.85, t, SEG[10], scr)
        vignette(ctx)
        if t > SEG[11]:
            pop_text(ctx, t, SEG[11], "ÇOK GÜZEL GÖREV!", 540, 330, 80, "#ffd23f")
    else:
        bg_flat(ctx, "#e9d6b0"); hatch(ctx, 0, 0, W, H, 0.05)
        rrect(ctx, 160, 1100, 760, 70, 10); fs(ctx, "#8a5a2b", 6)
        rrect(ctx, 420, 1010, 480, 100, 16); fs(ctx, "#c9c4bb", 5)          # tepsi
        ell(ctx, 560, 1050, 60, 30); fs(ctx, "#b0233a", 4)                    # reçel
        ell(ctx, 720, 1050, 50, 26); fs(ctx, "#f6ecd6", 4)
        jar(ctx, 760, 860, 0.45, t)
        soldier(ctx, 230, 860, 0.9, t, look=(0.6, 0.3), smile=0.8)
        clock(ctx, 880, 300, 90, 5, (t * 20) % 60)
        vignette(ctx)
        pop_text(ctx, t, T("reçel", default=21.5), "KARINCAYA REÇEL!", 540, 420, 80, "#ffd23f")
        if t > SEG[14]:
            pop_text(ctx, t, SEG[14], "SABAH 05:00", 540, 560, 64, "#ffffff")


def s_iki(ctx, t, ep):            # (sunucu) İki tane mi? — 2 bende 2 onda — niye dedim — onların da özel hayatı var
    tn = SEG[17]
    if t < tn:
        studio(ctx, t, 0.4)
        host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.7)
        soldier(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.6)
        vignette(ctx)
        if t > SEG[16]:
            for i in range(4):
                draw_ant(ctx, 200 + i * 230, 480, 0.4, t + i)
            pop_text(ctx, t, SEG[16], "2 + 2 KARINCA", 540, 640, 80, "#ffd23f")
        else:
            pop_text(ctx, t, SEG[15], "ADAM BAŞI KAÇ?", 540, 470, 80, "#ffffff")
    else:
        office_bg(ctx, t)
        commander(ctx, 330, 880, 1.0, t, MN(t) if t > SEG[18] else 0.0, look=(0.5, 0), angry=0.0, smile=0.6)
        soldier(ctx, 800, 920, 0.9, t, m=MN(t) if t < SEG[18] else 0.0, look=(-0.5, 0), smile=0.2, wide=1.3 if t > SEG[18] else 1.0)
        vignette(ctx)
        if t > SEG[18]:
            draw_ant(ctx, 470, 560, 0.45, t, 0.2); draw_ant(ctx, 640, 560, 0.45, t, -0.2)
            heart(ctx, 555, 470, 40)
            pop_text(ctx, t, SEG[18], "ONLARIN DA ÖZEL HAYATI VAR!", 540, 430, 54, "#ffd23f")


def s_her_yer(ctx, t, ep):        # İçtimaya, tuvalete, nöbete karıncayla gidiyorum — 3 sene babaanneme baktım, zorlanmadım
    places = [(SEG[19], "İÇTİMA", "#cfd6b8"), (SEG[20], "TUVALET", "#cfe0d8"), (SEG[21], "NÖBET", "#2b2f45"), (SEG[22], "", "#e9d6b0")]
    idx = 0
    for i, (st, _, _) in enumerate(places):
        if t >= st - 0.05:
            idx = i
    st, lab, col = places[idx]
    bg_flat(ctx, col); hatch(ctx, 0, 0, W, H, 0.06)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#7c6a4f")); ctx.fill()
    if idx < 3:
        walk = t * 9
        x = 200 + ((t - st) * 260) % 700
        soldier(ctx, x, 880, 0.95, t, look=(0.6, 0), smile=0.3, ant=True)
        if idx == 2:
            for k in range(30):
                ctx.set_source_rgba(1, 1, 0.85, 0.6); ell(ctx, (k * 137) % W, (k * 61) % 600, 3, 3); ctx.fill()
        pop_text(ctx, t, st, lab + " + KARINCA", 540, 420, 76, "#ffd23f" if idx != 2 else "#ffffff")
    else:
        room_bg(ctx, t)
        soldier(ctx, 540, 880, 1.0, t, look=(0, 0), smile=0.2, sweat=True, ant=True)
        pop_text(ctx, t, st, "BU KADAR ZORLANMADIM!", 540, 520, 62, "#ffffff")
    vignette(ctx)


def s_psiko(ctx, t, ep):          # Psikolojim bozuldu — Niye? — önceden basıyordum, şimdi basamıyorum — kuzenim gibi oldular
    bg_flat(ctx, "#bcd3c9"); hatch(ctx, 0, 0, W, H, 0.06)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#a7a265")); ctx.fill()
    tb = T("basamıyorum", default=41.2)
    tk = T("Kuzenim", default=42.0)
    lift = 0 if t < tb else 1
    soldier(ctx, 540, 860, 1.0, t, look=(0, 0.5), smile=-0.3 if t < tk else 0.8, wide=1.3, sweat=t > tb and t < tk)
    for i in range(5):
        x = 200 + i * 170 + 20 * math.sin(t * 2 + i)
        draw_ant(ctx, x, 1420, 0.35, t + i * 0.3)
        if t > tk:
            heart(ctx, x, 1330 - 20 * math.sin(t * 3 + i), 22)
    vignette(ctx)
    if t < SEG[26]:
        pop_text(ctx, t, SEG[24], "PSİKOLOJİM BOZULDU", 540, 400, 72, "#e8433f")
    elif t < tk:
        pop_text(ctx, t, tb, "ARTIK BASAMIYORUM!", 540, 400, 74, "#ffffff")
    else:
        pop_text(ctx, t, tk, "KUZENİM GİBİLER", 540, 400, 80, "#ffd23f")


def s_sigara(ctx, t, ep):         # Bir gün sigara içiyorum, son dumanı çektim attım — duvarın köşesinden komutan çıktı — buraya gel
    barracks_bg(ctx, t, "KIŞLA")
    ctx.rectangle(820, 300, 260, 950); ctx.set_source_rgb(*rgb("#bfae86")); ctx.fill()   # köşe duvar
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(7); ctx.move_to(820, 300); ctx.line_to(820, 1250); ctx.stroke()
    tat = T("attım", default=47.3)
    soldier(ctx, 380, 880, 1.0, t, look=(0.5, 0), smile=0.6 if t < SEG[31] else -0.3, wide=1.3 if t > SEG[31] else 1.0)
    if t < tat:
        ctx.save(); ctx.translate(470, 940)
        rrect(ctx, -6, -6, 70, 14, 5); fs(ctx, "#f4f1ea", 3)
        for k in range(3):
            ph = (t * 0.8 + k / 3) % 1
            ctx.set_source_rgba(0.85, 0.85, 0.85, 0.7 * (1 - ph)); ell(ctx, 70 + 20 * ph, -20 - 120 * ph, 20 + 20 * ph, 16 + 12 * ph); ctx.fill()
        ctx.restore()
    else:
        k = min(1, (t - tat) / 0.5)
        butt(ctx, 480 + 260 * k, 950 + 400 * k - 300 * k * (1 - k) * 2, 0.9, k * 6)
    if t > SEG[31]:
        k = min(1, (t - SEG[31]) / 0.6)
        commander(ctx, 1140 - 300 * ease(k), 880, 1.0, t, MN(t) if t > SEG[32] else 0.0, look=(-0.6, 0), angry=1.0, point=t > SEG[32])
    vignette(ctx)
    if t > SEG[32]:
        pop_text(ctx, t, SEG[32], "BURAYA GEL!", 540, 420, 96, "#e8433f")
    elif t < tat:
        pop_text(ctx, t, SEG[29] + 0.4, "SON NEFES…", 540, 420, 80, "#ffffff")


def s_ozur(ctx, t, ep):           # İzmariti al — çöpe at — atma! — izmaritten özür dile — Neyden? — incinmiş olabilir
    office_bg(ctx, t) if False else barracks_bg(ctx, t, "KIŞLA")
    commander(ctx, 300, 880, 1.0, t, MN(t) if who(t) == "N" and t > SEG[33] else 0.0, look=(0.5, 0), angry=0.9, point=True)
    soldier(ctx, 780, 900, 0.95, t, m=0.0, look=(-0.5, 0.2), smile=-0.2, wide=1.3, sweat=True)
    butt(ctx, 690, 1080, 1.0, -0.2, face=t > T("İncinmiş", default=57.5))
    vignette(ctx)
    lines = [(SEG[33], "İZMARİTİ AL!", "#ffffff"), (SEG[34], "ÇÖPE AT!", "#ffffff"), (SEG[35], "…ATMA!", "#e8433f"),
             (SEG[36], "İZMARİTTEN ÖZÜR DİLE!", "#ffd23f"), (SEG[37], "NEYDEN?!", "#ffffff"), (SEG[39], "NİYE KOMUTANIM?", "#ffffff"),
             (T("İncinmiş", default=57.5), "İNCİNMİŞ OLABİLİR!", "#ffd23f")]
    cur = None
    for st, s_, c in lines:
        if t >= st:
            cur = (st, s_, c)
    if cur:
        if cur[1] == "NEYDEN?!":
            ctx.save(); rrect(ctx, 600, 230, 440, 420, 30); ctx.clip(); studio_bg(ctx)
            host(ctx, 820, 440, 0.7, t, MH(t), look=(-0.4, 0), smile=0.9); ctx.restore()
            rrect(ctx, 600, 230, 440, 420, 30); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(10); ctx.stroke()
        pop_text(ctx, t, cur[0], cur[1], 540, 1250 if cur[1] == "NEYDEN?!" else 420, 64 if len(cur[1]) > 14 else 84, cur[2])


def s_kulak(ctx, t, ep):          # Özür diledim — Ne dedi? — Bir şey demedi ama demesi lazım — kulağıma tuttum — kabul et — Yok, biraz konuş
    bg_burst(ctx, "#e9d6b0", "#c8a46a")
    tk = T("Kulağıma", default=64.3)
    commander(ctx, 260, 900, 0.85, t, MN(t) if t > SEG[44] - 0.05 and t < SEG[46] or t > SEG[48] - 0.05 else 0.0, look=(0.5, 0), angry=0.5, smile=0.1)
    soldier(ctx, 720, 880, 1.05, t, m=MN(t) if (SEG[46] <= t < SEG[48]) or t < SEG[44] else 0.0, look=(0.3 if t < tk else -0.6, 0.3), smile=0.4, wide=1.2)
    bx, by = (640, 1030) if t < tk else (835, 845)
    butt(ctx, bx, by, 0.8, 0.0 if t < tk else -1.4, face=True)
    if t >= tk:
        ell(ctx, 835, 860, 26, 26); fs(ctx, "#e6b08a", 5)
    vignette(ctx)
    if t < SEG[44]:
        pop_text(ctx, t, SEG[43], "ÖZÜR DİLERİM…", 640, 420, 80, "#ffffff")
    elif t < tk:
        pop_text(ctx, t, SEG[45], "DEMESİ LAZIM!", 540, 420, 86, "#ffd23f")
    elif t < SEG[48]:
        bubble(ctx, 680, 430, 640, 170, tail_to=(760, 640))
        text(ctx, "ÖZRÜMÜ KABUL ET", 680, 445, 50, INK, None)
    else:
        pop_text(ctx, t, SEG[48], "YOK! BİRAZ KONUŞ!", 540, 420, 80, "#e8433f")


def s_final(ctx, t, ep):          # Bir alkışlayalım komutanı burada
    studio(ctx, t, 1.0)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=1.0, laugh=t > ep.end - 1.2)
    soldier(ctx, 780, 900, 0.95, t, m=0.0, look=(-0.6, 0), smile=0.9, ant=True)
    vignette(ctx)
    pop_text(ctx, t, SEG[50], "KOMUTANA ALKIŞ!", 540, 440, 80, "#ffd23f")
    if t > ep.end - 1.6:
        text(ctx, "Askerde aldığın en saçma ceza neydi?", 540, 1700, 40, "#ffd23f", INK, 7)


SCENES = [(0, s_kibris), (SEG[3] - 0.05, s_komutan), (SEG[7] - 0.05, s_karinca), (SEG[10] - 0.05, s_google),
          (SEG[15] - 0.05, s_iki), (SEG[19] - 0.05, s_her_yer), (SEG[24] - 0.05, s_psiko), (SEG[29] - 0.05, s_sigara),
          (SEG[33] - 0.05, s_ozur), (SEG[43] - 0.05, s_kulak), (SEG[50] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
