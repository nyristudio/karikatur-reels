import sys, math
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import Episode, run
from vektor_kit import *

D = "/home/claude/aday11/7640234289111518472"
FIX = {"Lazon": "Lazon"}
ep = Episode(D + "/src.mp4", D + "/tr.json", 74.9, FIX)
T = ep.wt
HOOK = ("Ameliyatlı abiye refakat…", "HASTANEDE HAMBURGER PARTİSİ!")

BEN = dict(skin='bugday', hair='#1d1410', style='yan', beard='kirli', top='#2b2d42', bottom='#3a4a6a')
TUG = dict(skin='acik', hair='#3a2418', style='kisa', beard='sakal', top='#8fd3e8', bottom='#8fd3e8', shoes='#f2f2f2', phase=1.0)
OKAN = dict(skin='bugday', hair='#5a3a22', style='kivircik', top='#e76f51', bottom='#2f3a4f', phase=1.8)
BASAK = dict(skin='acik', hair='#7a4a2a', style='uzun', female=True, top='#f4a6b8', bottom='#4a5a7a', phase=2.5)
HEM = dict(skin='bugday', hair='#2a1a10', style='topuz', female=True, top='#2fa39a', bottom='#2fa39a', shoes='#f2f2f2', phase=0.4)

t_acik = T("İlk"); t_dis = T("Sonra", 5); t_ham = T("Ne", 11); t_yanlis = T("Bu", 14); t_dur = T("Ama", 21); t_fis = T("Tuğkan", 25)
t_tv = T("Ondan", 31); t_sofra = T("Sofrayı"); t_herkes = T("Okan", 41); t_kok = T("Gece", 46); t_hasta = T("Tuğkan", 52)
t_hem = T("Gece", 57); t_yuh = T("Şok"); t_gul = T("Biz", 66); t_geri = T("Sonra", 70); t_tak = T("Fişini", 72)
QUOTES = [("tug", t_dis, T("Dedik", 8)), ("hem", t_yuh + 0.8, t_gul - 0.05)]


def kim(t):
    for k, a, b in QUOTES:
        if a <= t < b:
            return k
    return "ben"


def M(n):
    return lambda t: ep.M(t) if kim(t) == n else 0.0


def s_ameliyat(c, t, ep):
    c.save(); kamera(c, 1.05, 540, 1000)
    bg_hasta_odasi(c, t, gece=False)
    serum(c, 900, 1380, 1.0)
    yatan(c, 540, 1350, 0.85, t, M("tug")(t), skin='acik', hair='#3a2418', gown='#8fd3e8')
    c.restore()
    etiket(c, t, 0.2, "TUĞKAN ABİ AMELİYAT OLDU", 540, 700, 60, '#ffffff', box='#2fa39a', t1=t_acik)
    etiket(c, t, t_acik, "İLK GECE ACIKTIK", 540, 700, 72, '#ffd166', t1=t_dis)
    if t >= t_dis:
        balon(c, t, t_dis, "HASTANE YEMEĞİ YEMEM!", 400, 760, (-60, 150), 50)


def s_karar(c, t, ep):
    c.save(); kamera(c, 1.0, 540, 1000)
    bg_hastane(c, t)
    kisi(c, 300, 1660, 1.0, t, M("ben")(t), pose='telefon' if t > t_ham else 'anlat', expr='sinsi', face=0.4, **BEN)
    kisi(c, 760, 1660, 0.95, t, 0.0, pose='bel', expr='gulme', face=-0.4, **OKAN)
    if t > t_ham + 0.5:
        hamburger(c, 540, 900, 1.6 * back((t - t_ham - 0.5) / 0.3))
    c.restore()
    etiket(c, t, T("Dedik", 8), "OLUR MU? OLMAZ MI?", 540, 430, 70, '#ffffff', box='#2b2d42', t1=t_ham)
    etiket(c, t, t_ham, "HAMBURGER İSTEYEK!", 540, 430, 76, '#ffd166', t1=t_yanlis)
    etiket(c, t, t_yanlis, "ÇOK YANLIŞ HA", 540, 430, 80, '#ffffff', box='#e63946', t1=t_dur)
    if T("Sırtında") <= t < t_dur:
        etiket(c, t, T("Sırtında"), "SIRTINDA DİKİŞ VAR!", 540, 600, 60, '#ffffff', box='#5a6b80', rot=0.05)
    etiket(c, t, t_dur, "AMA DURUR MUYUZ?", 540, 430, 78, '#ffd166')


def s_fis(c, t, ep):
    c.save(); kamera(c, 1.08, 540, 1000)
    bg_hasta_odasi(c, t)
    x = 540 + (180 * ease((t - t_tv) / 3) if t > t_tv else 0)
    yatan(c, x, 1350, 0.85, t, 0.0, skin='acik', hair='#3a2418', gown='#8fd3e8')
    kisi(c, 150, 1700, 0.85, t, M("ben")(t), pose='anlat', expr='sinsi', face=0.5, **BEN)
    pull = ease((t - t_fis - 0.8) / 0.4)
    c.new_path(); c.move_to(x - 300, 1380); c.curve_to(x - 360, 1500, 60, 1450 + 40 * pull, 40 - 60 * pull, 1300 - 80 * pull)
    c.set_line_width(10); src(c, '#2b2d33'); c.stroke()
    shade(c, lambda: rr(c, 20 - 60 * pull, 1270 - 80 * pull, 50, 60, 8), '#e8e8e8', off=(4, 4))
    c.restore()
    etiket(c, t, t_fis + 0.4, "YATAĞIN FİŞİNİ ÇEKTİK", 540, 700, 66, '#ffffff', box='#2b2d42', t1=T("Bak", 29))
    etiket(c, t, T("Bak", 29), "HEMŞİRELERİN HABERİ YOK", 540, 700, 62, '#ffd166', t1=t_tv)
    etiket(c, t, t_tv, "TV'NİN KARŞISINA!", 540, 700, 78, '#ffffff')


def s_parti(c, t, ep):
    c.save(); kamera(c, 1.0 + 0.06 * math.sin(t * 0.7), 540, 1000)
    bg_hasta_odasi(c, t)
    kisi(c, 150, 1500, 0.75, t, 0.0, pose='anlat', expr='gulme', face=0.5, **OKAN)
    kisi(c, 930, 1500, 0.75, t, 0.0, pose='bel', expr='gulme', face=-0.5, **BASAK)
    kisi(c, 540, 1560, 0.95, t, 0.0, pose='anlat', expr='gulme', face=0.0, **TUG)
    masa(c, 540, 1300, 760)
    for k, x in enumerate((300, 540, 780)):
        if t > t_sofra + 0.3 * k:
            hamburger(c, x, 1280, 0.8)
    if t > t_kok:
        patates(c, 200, 1290, 0.7); patates(c, 880, 1290, 0.7)
    kisi(c, 540, 2350, 1.4, t, M("ben")(t), pose='dur', expr='gulme', face=0.0, **BEN) if False else None
    c.restore()
    etiket(c, t, t_sofra, "SOFRAYI KURDUK", 540, 700, 76, '#ffd166', t1=t_herkes)
    etiket(c, t, t_herkes, "HERKES ÇÖKTÜ", 540, 700, 76, '#ffffff', box='#e76f51', t1=t_kok)
    etiket(c, t, t_kok, "ODA LEŞ GİBİ HAMBURGER KOKUYOR", 540, 700, 52, '#ffffff', box='#8a5a3a', t1=t_hasta)
    etiket(c, t, t_hasta, "DİKİŞLİ DİKİŞLİ HAMBURGER", 540, 700, 58, '#ffd166')


def s_hemsire(c, t, ep):
    sh = 6 * math.sin(t * 70) if t_yuh < t < t_yuh + 0.6 else 0
    c.save(); kamera(c, 1.0, 540, 1000, sh, 0)
    bg_hasta_odasi(c, t)
    kisi(c, 340, 1560, 0.9, t, 0.0, pose='dur', expr='gulme' if t > t_gul else 'soku', face=0.4, **TUG)
    masa(c, 340, 1300, 520)
    hamburger(c, 260, 1280, 0.8); patates(c, 440, 1290, 0.7)
    x = 1250 - 400 * ease((t - t_hem) / 0.9)
    kisi(c, x, 1680, 1.0, t, M("hem")(t), pose='eller_yuzde' if t > t_yuh else 'dur', expr='soku' if t > t_yuh else 'normal', face=-0.5, **HEM)
    c.restore()
    etiket(c, t, t_hem, "HEMŞİRE İĞNEYE GELDİ", 540, 700, 66, '#ffffff', box='#2fa39a', t1=t_yuh)
    if t_yuh <= t < t_gul:
        balon(c, t, t_yuh + 0.3, "YUH ARTIK! NE YAPMIŞSINIZ?!", 640, 620, (120, 150), 48)
    if t >= t_gul:
        etiket(c, t, t_gul, "GIRGIR ŞAMATA", 540, 700, 80, '#ffd166')


def s_geri(c, t, ep):
    c.save(); kamera(c, 1.05, 540, 1000)
    bg_hasta_odasi(c, t)
    serum(c, 900, 1380, 1.0)
    yatan(c, 540, 1350, 0.85, t, 0.0, skin='acik', hair='#3a2418', gown='#8fd3e8')
    c.restore()
    etiket(c, t, t_geri + 0.3, "ODASINA GERİ GÖTÜRDÜK", 540, 700, 62, '#ffffff', box='#2b2d42', t1=t_tak)
    etiket(c, t, t_tak, "FİŞİNİ TAKTIK, YATTIK", 540, 700, 70, '#ffd166')


SCENES = [(0, s_ameliyat), (T("Dedik", 8) - 0.05, s_karar), (t_fis - 0.05, s_fis), (t_sofra - 0.05, s_parti), (t_hem - 0.05, s_hemsire),
          (t_geri - 0.05, s_geri)]
run(ep, sahne_kare(ep, SCENES, HOOK, punch_times=[t_ham, t_fis + 0.8, t_yuh]), sys.argv)
