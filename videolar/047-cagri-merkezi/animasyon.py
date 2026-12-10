import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *
from sahne import *

D = "/home/claude/aday8/7330166066447977760"
FIX = {"oranımı": "oradan", "salsa...": "çözülmezse...", "gideriyorsun?": "gideriyorsun?", "hatırsız": "hayırsız", "aşırılanın": "araştırmasının", "doktorun": "doktorum"}
ep = Episode(D + "/src_cut.mp4", D + "/tr_cut.json", 53.4, FIX)
HOOK = ("İşini öyle anlattı ki…", "MEĞER ÇAĞRI MERKEZİ!")
T = ep.wt
segs = json.load(open(D + "/tr_cut.json"))
SEG = [s["w"][0][0] for s in segs]
AZ = {1, 3, 4, 6, 7, 12, 13, 14, 15, 19, 20, 21, 22, 24, 25, 26, 27, 30, 35}
SEY = {28}


def tag(i):
    return "A" if i in AZ else ("S" if i in SEY else "H")


IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.12, tag(i)) for i, s in enumerate(segs)]


def who(t):
    for a, b, h in IV:
        if a <= t <= b:
            return h
    return None


MH = lambda t: ep.M(t) if who(t) == "H" else 0.0
MA = lambda t: ep.M(t) if who(t) == "A" else 0.0


def aziz(ctx, x, y, s, t, m=None, kulaklik=False, pelerin=False, **k):
    if pelerin:
        ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
        ctx.move_to(-110, -20); ctx.curve_to(-220, 200 + 20 * math.sin(t * 6), 220, 200 + 20 * math.sin(t * 6 + 1), 110, -20); ctx.close_path(); fs(ctx, "#c0392b", 6)
        ctx.restore()
    k.setdefault("shirt", "#2b2f36")
    groom(ctx, x, y, s, t, MA(t) if m is None else m, **k)
    if kulaklik:
        ctx.save(); ctx.translate(x, y - 25 * s); ctx.scale(s, s)
        ctx.arc(0, -10, 105, math.pi * 1.05, math.pi * 1.95); ctx.set_line_width(14); ctx.set_source_rgb(*rgb("#222222")); ctx.stroke()
        for sg in (-1, 1):
            ell(ctx, sg * 100, 10, 22, 32); fs(ctx, "#222222", 4)
        ctx.move_to(-100, 30); ctx.curve_to(-90, 90, -40, 100, -10, 85); ctx.set_line_width(8); ctx.stroke()
        ell(ctx, -6, 85, 12, 10); fs(ctx, "#222222", 3)
        ctx.restore()


def monitor(ctx, x, y, s, lines, col="#1b2838"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -200, -140, 400, 260, 14); fs(ctx, "#2f3640", 7); rrect(ctx, -180, -120, 360, 220, 6); fs(ctx, col, 4)
    for i, (txt, c) in enumerate(lines):
        text(ctx, txt, 0, -60 + i * 56, 40, c, None)
    rrect(ctx, -30, 120, 60, 60, 4); fs(ctx, "#2f3640", 5); rrect(ctx, -110, 175, 220, 20, 8); fs(ctx, "#2f3640", 5)
    ctx.restore()


def server_bg(ctx, t):
    bg_flat(ctx, "#0f1830")
    for k in range(5):
        x = 40 + k * 210
        rrect(ctx, x, 300, 170, 820, 10); fs(ctx, "#1d2a44", 6)
        for j in range(10):
            col = "#3cf07a" if (int(t * 6) + j + k) % 3 else "#f0c23c"
            ell(ctx, x + 30, 340 + j * 76, 8, 8); fs(ctx, col, 0)
            rrect(ctx, x + 50, 330 + j * 76, 100, 20, 4); fs(ctx, "#2b3a5c", 0)
    ctx.rectangle(0, 1150, W, 770); ctx.set_source_rgb(*rgb("#141c30")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def ofis_bg(ctx, t):
    bg_flat(ctx, "#dfe3e8")
    for k in range(4):
        rrect(ctx, k * 280 - 20, 760, 240, 300, 6); fs(ctx, "#b8c0ca", 5)
    ctx.rectangle(0, 1150, W, 770); ctx.set_source_rgb(*rgb("#8a93a0")); ctx.fill()
    rrect(ctx, 200, 180, 680, 120, 14); fs(ctx, "#ffffff", 6); text(ctx, "ÇAĞRI MERKEZİ", 540, 262, 64, "#2c5d9e", None)
    hatch(ctx, 0, 0, W, H, 0.05)


# ------------------------------------------------------------------ sahneler
def s_giris(ctx, t, ep):           # Bilgisayar firmasında, yazılım teknik destek — yazılımcı mısın? yok
    studio(ctx, t, 0.4)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=0.7)
    aziz(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.8)
    vignette(ctx)
    if t < SEG[4]:
        pop_text(ctx, t, SEG[3], "BİLGİSAYAR FİRMASI", 540, 440, 72, "#ffffff")
    elif t < SEG[5]:
        pop_text(ctx, t, SEG[4], "YAZILIM TEKNİK DESTEK!", 540, 440, 64, "#ffd23f")
    elif t < SEG[6]:
        pop_text(ctx, t, SEG[5], "YAZILIMCI MISIN?", 540, 440, 76, "#ffffff")
    else:
        pop_text(ctx, t, SEG[6], "YOK, DEĞİLİM…", 540, 440, 80, "#ffd23f")


def s_moral(ctx, t, ep):           # Sen ne yapıyorsun, moral mi veriyorsun? — yazarsın sen
    studio(ctx, t, 1.0)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=1.0, laugh=t > SEG[10])
    aziz(ctx, 780, 900, 0.95, t, look=(-0.6, 0), smile=0.3)
    vignette(ctx)
    if t < SEG[10]:
        pop_text(ctx, t, SEG[9], "MORAL Mİ VERİYORSUN?", 540, 440, 66, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[11], "YAZARSIN SEN!", 540, 440, 86, "#ffffff")


def s_anlatim(ctx, t, ep):         # Uzaktan — müşteri sorunları — arızayı giden benim — koordine değil — FPS düşük mesela
    server_bg(ctx, t)
    aziz(ctx, 300, 940, 1.0, t, pelerin=True, look=(0.5, -0.1), smile=1.0)
    if t < SEG[26]:
        monitor(ctx, 760, 760, 1.0, [("SİSTEM", "#3cf07a"), ("YAZILIM", "#3cf07a"), ("DESTEK", "#ffd23f")])
    else:
        monitor(ctx, 760, 760, 1.0, [("OYUN", "#ffffff"), ("FPS: 12", "#e8433f"), ("DÜŞÜK!", "#e8433f")])
    vignette(ctx)
    if t < SEG[17]:
        pop_text(ctx, t, SEG[12], "UZAKTAN ÇALIŞIYORUZ", 540, 300, 66, "#ffffff")
    elif t < SEG[19]:
        pop_text(ctx, t, SEG[17], "ARIZAYA SEN Mİ GİDİYORSUN?", 540, 300, 56, "#ffd23f")
    elif t < SEG[23]:
        pop_text(ctx, t, SEG[20], "ARIZAYI GİDEREN BENİM!", 540, 300, 62, "#ffffff")
    elif t < SEG[26]:
        pop_text(ctx, t, SEG[23], "YAZILIM BİLMEDEN?!", 540, 300, 72, "#ffd23f")
    else:
        pop_text(ctx, t, SEG[26], "MESELA FPS DÜŞÜK…", 540, 300, 70, "#ffffff")


def s_ifsa(ctx, t, ep):            # Seyirci: çağrı merkezinde çalışıyor — çağrı merkezi mi? — bir bilgisayar firmasının çağrı merkezi
    ofis_bg(ctx, t)
    aziz(ctx, 540, 940, 1.0, t, kulaklik=True, look=(0, 0), smile=-0.2 if t < SEG[30] else 0.5)
    rrect(ctx, 260, 1080, 560, 50, 10); fs(ctx, "#8a5a3c", 6)
    if t < SEG[29] + 0.3:
        bg_flash = max(0, 1 - (t - SEG[28]) * 2)
        ctx.set_source_rgba(1, 1, 1, 0.3 * bg_flash); ctx.paint()
    vignette(ctx)
    if t < SEG[29]:
        sh = 8 * math.sin(t * 50)
        pop_text(ctx, t, SEG[28], "ÇAĞRI MERKEZİNDE!", 540 + sh, 480, 80, PAL["red"])
    elif t < SEG[30]:
        pop_text(ctx, t, SEG[29], "ÇAĞRI MERKEZİ Mİ?!", 540, 480, 80, "#2c5d9e")
    else:
        bubble(ctx, 540, 500, 820, 150, (560, 640)); text(ctx, "SİZE NASIL YARDIMCI OLABİLİRİM?", 540, 520, 40, INK, None)


def s_final(ctx, t, ep):           # Covid araştırması sandım — nasıl hayırsız çıktın — böyle pazarlayan ilk defa — işimi anlatıyorum — ambulans için arasam doktorum mu diyeceksin
    studio(ctx, t, 1.0)
    host(ctx, 300, 880, 1.0, t, MH(t), look=(0.6, 0), smile=1.0, laugh=t > SEG[33])
    aziz(ctx, 780, 900, 0.95, t, kulaklik=True, look=(-0.6, 0), smile=0.4)
    vignette(ctx)
    if t < SEG[33]:
        pop_text(ctx, t, SEG[32], "COVID AŞISI BULACAK SANDIM", 540, 440, 54, "#ffffff")
    elif t < SEG[34]:
        pop_text(ctx, t, SEG[33], "NASIL HAYIRSIZ ÇIKTIN?!", 540, 440, 64, "#ffd23f")
    elif t < SEG[35]:
        pop_text(ctx, t, SEG[34], "BÖYLE PAZARLAYAN İLK!", 540, 440, 64, "#ffffff")
    elif t < SEG[36]:
        pop_text(ctx, t, SEG[35], "İŞİMİ ANLATIYORUM!", 540, 440, 70, "#ffffff")
    else:
        pop_text(ctx, t, SEG[36], "AMBULANS ÇAĞIRSAM…", 540, 440, 72, "#ffffff")
        if t > SEG[38]:
            pop_text(ctx, t, SEG[38], "DOKTORUM MU DİYECEKSİN?!", 540, 560, 60, "#ffd23f")
    if t > ep.end - 1.0:
        text(ctx, "Siz işinizi nasıl anlatırsınız?", 540, 1700, 38, "#ffd23f", INK, 7)


SCENES = [(0, s_giris), (SEG[8] - 0.05, s_moral), (SEG[12] - 0.05, s_anlatim), (SEG[28] - 0.05, s_ifsa), (SEG[31] - 0.05, s_final)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
