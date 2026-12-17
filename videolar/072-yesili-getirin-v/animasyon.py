import sys, math
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import Episode, run
from vektor_kit import *

D = "/home/claude/aday11/7594595295258791176"
FIX = {"Docent": "Doçent", "file": "file"}
ep = Episode(D + "/src.mp4", D + "/tr.json", 46.9, FIX)
T = ep.wt
HOOK = ("Anestezi tutmadı…", "DOKTOR: YEŞİLİ GETİRİN!")

HASTA = dict(skin='bugday', hair='#2a1a10', gown='#f28f6b')
HEMSIRE = dict(skin='acik', hair='#6b3a22', style='topuz', female=True, top='#2fa39a', bottom='#2fa39a', shoes='#f2f2f2', phase=1.3)
HOCA = dict(skin='bugday', hair='#d9d9d9', style='kisa', glasses=True, beard='biyik', top='#f6f7f8', bottom='#3a4a5a', phase=2.1)

t_yasli = T("Sonra"); t_uyus = T("Ne", 14); t_kara = T("Adam", 19); t_yesil = T("Dolaptan"); t_emin = T("Yeşil", 25)
t_koydu = T("Yeşili", 32); t_felc = T("Ben", 35); t_gider = T("Adam", 36); t_fil = T("Bunu", 41); t_moral = T("Ya", 43)
QUOTE = [("hem", 0.0, t_yasli - 0.1), ("hem", t_uyus, t_kara - 0.1), ("hoca", t_yesil, t_emin - 0.1), ("hem", t_emin, t_koydu - 1.0),
         ("hoca", t_koydu - 1.0, t_koydu), ("hoca", t_gider + 1.5, t_moral - 0.05)]


def kim(t):
    for k, a, b in QUOTE:
        if a <= t < b:
            return k
    return "hasta"


def M(name):
    return lambda t: ep.M(t) if kim(t) == name else 0.0


def s1(c, t, ep):                 # iğne + bacak kaldırma (x2)
    c.save(); kamera(c, 1.05, 540, 980)
    bg_ameliyat(c, t)
    k1 = T("tak") ; k2 = T("tak", k1 + 0.5)
    up = max(0, 1 - abs(t - k1 - 0.25) / 0.45) + max(0, 1 - abs(t - k2 - 0.25) / 0.45)
    kisi(c, 150, 1600, 0.9, t, M("hem")(t), pose='anlat', expr='normal', face=0.5, **HEMSIRE)
    yatan(c, 470, 1330, 0.82, t, M("hasta")(t), leg_up=min(1, up), **HASTA)
    c.restore()
    etiket(c, t, T("iğne") , "İĞNE #1", 300, 640, 78, '#ffffff', box='#2fa39a', t1=T("Bir", 7.5))
    etiket(c, t, T("Bir", 7.5), "İĞNE #2", 300, 640, 78, '#ffffff', box='#2fa39a')
    etiket(c, t, k1, "TAK!", 760, 900, 96, '#ffd166', t1=k1 + 1.0)
    etiket(c, t, k2, "TAK!", 760, 900, 96, '#ffd166', t1=k2 + 1.0)


def s2(c, t, ep):                 # yaşlı doçent geliyor, "çocuk uyuşmuyor"
    c.save(); kamera(c, 1.0, 540, 960)
    bg_ameliyat(c, t)
    yatan(c, 470, 1330, 0.9, t, M("hasta")(t), **HASTA)
    x = 1300 - 430 * ease((t - t_yasli) / 1.0)
    kisi(c, x, 1600, 1.0, t, M("hoca")(t), pose='bel', expr='normal', face=-0.4, **HOCA)
    kisi(c, 180, 1640, 0.85, t, M("hem")(t), pose='anlat', face=0.5, **HEMSIRE)
    c.restore()
    etiket(c, t, T("Doçent"), "DOÇENT. ANESTEZİ UZMANI.", 540, 560, 58, '#ffffff', box='#3a4a5a', t1=t_uyus)
    if t >= t_uyus:
        balon(c, t, t_uyus, "HOCAM, UYUŞMUYOR!", 300, 700, (-60, 120), 54)


def s3(c, t, ep):                 # kara kara düşündü → ezine peyniri gibi bembeyaz
    c.save(); kamera(c, 1.55, 560, 760)
    bg_ameliyat(c, t)
    wh = ease((t - T("Ezine")) / 0.6)
    kisi(c, 560, 1560, 1.0, t, 0.0, pose='bel', expr='uzgun', face=0.0, **dict(HOCA, skin=mixc(SKINS['bugday'], '#ffffff', 0.85 * wh)))
    c.restore()
    etiket(c, t, t_kara + 0.3, "KARA KARA DÜŞÜNDÜ…", 540, 420, 64, '#ffffff', t1=T("Ezine"))
    etiket(c, t, T("Ezine"), "EZİNE PEYNİRİ GİBİ!", 540, 420, 76, '#ffffff', box='#9aa7b8')


def s4(c, t, ep):                 # yeşili getirin / emin misiniz
    c.save(); kamera(c, 1.0 + 0.08 * ease((t - t_yesil) / 6), 540, 960)
    bg_ameliyat(c, t)
    ilac_dolabi(c, 250, 1250, 1.15, t, glow=ease((t - t_yesil - 0.6) / 0.5))
    kisi(c, 720, 1600, 1.0, t, M("hoca")(t), pose='isaret' if t < t_emin else 'bel', expr='sinsi', face=-0.6, **HOCA)
    kisi(c, 950, 1650, 0.85, t, M("hem")(t), pose='eller_yuzde' if t > t_emin else 'dur', expr='soku', face=-0.5, **HEMSIRE)
    c.restore()
    etiket(c, t, t_yesil + 0.4, "YEŞİLİ GETİRİN!", 540, 420, 84, '#3bd16f')
    if t >= t_emin:
        balon(c, t, t_emin + 0.1, "HOCAM EMİN MİSİNİZ?!", 640, 640, (150, 130), 52)
    if t >= T("Çocuk", 27):
        etiket(c, t, T("Çocuk", 27), "DAHA UFAK!", 300, 860, 72, '#ffffff', box='#e63946', rot=0.05)


def s5(c, t, ep):                 # yeşili koydu → bir anda felç
    c.save(); sh = 8 * math.sin(t * 70) * max(0, 1 - (t - t_felc) / 0.6) if t > t_felc else 0
    kamera(c, 1.12, 540, 1000, sh, 0)
    bg_ameliyat(c, t)
    fr = t >= t_felc
    yatan(c, 520, 1330, 1.05, t, 0.0, frozen=fr, **HASTA)
    if not fr:
        kisi(c, 880, 1580, 0.95, t, 0.0, pose='anlat', expr='sinsi', face=-0.5, **HOCA)
    c.restore()
    if fr:
        c.rectangle(0, 0, W, H); src(c, '#bcd4ff', 0.18); c.fill()
        etiket(c, t, t_felc, "BİR ANDA FELÇ!", 540, 560, 92, '#ffffff', box='#4895ef')
    else:
        etiket(c, t, t_koydu + 0.3, "VE… KOYDU.", 540, 560, 80, '#3bd16f')


def s6(c, t, ep):                 # ameliyata gidiyorum / file vursam fil devrilir / böyle mi moral verilir
    c.save(); kamera(c, 1.0, 540, 960)
    bg_ameliyat(c, t)
    yatan(c, 470, 1420, 0.8, t, M("hasta")(t), frozen=True, **HASTA)
    if t < t_fil:
        kisi(c, 820, 1600, 0.95, t, M("hoca")(t), pose='kollar_yukari' if t > T("Ölümle") else 'bel', expr='sinsi', face=-0.3, **HOCA)
    else:
        fil(c, 640, 1300, 0.6, t, fall=ease((t - t_fil - 1.0) / 0.7))
    c.restore()
    etiket(c, t, T("ameliyata"), "AMELİYATA GİDİYORUM HA!", 540, 430, 62, '#ffffff', t1=T("Ölümle"))
    etiket(c, t, T("Ölümle"), "ÖLÜMLE CEBELLEŞECEĞİM!", 540, 430, 64, '#ffd166', t1=t_fil)
    etiket(c, t, t_fil, "FİLE VURSAM FİL DEVRİLİR!", 540, 430, 62, '#ffffff', box='#5a6b80', t1=t_moral)
    if t >= t_moral:
        balon(c, t, t_moral, "BÖYLE Mİ MORAL VERİLİR?!", 470, 820, (-120, 140), 54)


SCENES = [(0, s1), (t_yasli - 0.05, s2), (t_kara - 0.05, s3), (t_yesil - 0.05, s4), (t_koydu - 0.05, s5), (t_gider - 0.05, s6)]
run(ep, sahne_kare(ep, SCENES, HOOK, punch_times=[T("tak"), t_felc, t_fil + 1.6]), sys.argv)
