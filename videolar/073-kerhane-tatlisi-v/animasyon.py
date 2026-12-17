import sys, math
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import Episode, run
from vektor_kit import *

D = "/home/claude/aday11/7628730543894449426"
FIX = {"yemiyekmi": "yiyek mi"}
ep = Episode(D + "/src.mp4", D + "/tr.json", 25.1, FIX)
T = ep.wt
HOOK = ("Eşine şaka yaptı…", "KASAYA GİDİP SÖYLEDİ!")

BEN = dict(skin='bugday', hair='#1d1410', style='yan', beard='kirli', top='#2b2d42', bottom='#3a4a6a')
BASAK = dict(skin='acik', hair='#7a4a2a', style='uzun', female=True, top='#f4a6b8', bottom='#4a5a7a', phase=1.1)
ABLA = dict(skin='bugday', hair='#3a2418', style='topuz', female=True, top='#e63946', bottom='#3a3a46', phase=2.2)

t_cik = T("Ben", 5); t_ker = T("Valla"); t_kaz = T("Aklına"); t_al = T("Alsana"); t_gir = T("Abi", 16)
t_pardon = T("Pardon"); t_iki = T("İki"); t_gul = T("Abla", 23)


def M(on):
    return lambda t: ep.M(t) if on(t) else 0.0


Mben = M(lambda t: not (t_pardon - 0.05 <= t < t_gul))
Mbas = M(lambda t: t_pardon - 0.05 <= t < t_gul)


def tezgah(c):
    shade(c, lambda: rr(c, -20, 1300, W + 40, 300, 16), '#e9e2d4', off=(0, 14), rim_col='#ffffff')
    c.rectangle(-20, 1300, W + 40, 36); src(c, '#c94f4f'); c.fill()


def s1(c, t, ep):                 # alışveriş, kibar yenge
    c.save(); kamera(c, 1.05, 540, 980)
    bg_dukkan(c, t)
    kisi(c, 380, 1600, 1.0, t, Mben(t), pose='anlat', face=0.4, **BEN)
    kisi(c, 720, 1600, 0.95, t, 0.0, pose='dur', expr='normal', face=-0.3, **BASAK)
    c.restore()
    etiket(c, t, T("Başak'ı", 1), "YENGEMİZ BAŞAK", 540, 520, 76, '#ffffff', box='#e07a9a', t1=T("Böyle"))
    etiket(c, t, T("Böyle"), "ÇOK KİBAR KONUŞUR", 540, 520, 70, '#ffd166', t1=t_cik)


def s2(c, t, ep):                 # çıkışta takılma: kerhane tatlısı yiyek mi
    c.save(); kamera(c, 1.15, 540, 1000)
    bg_sokak(c, t)
    kisi(c, 380, 1600, 1.0, t, Mben(t), pose='kollar_yukari' if t > t_ker else 'anlat', expr='gulme' if t > t_ker else 'sinsi', face=0.4, **BEN)
    kisi(c, 740, 1600, 0.95, t, 0.0, pose='bel', expr='kizgin' if t > t_ker + 2 else 'normal', face=-0.4, **BASAK)
    c.restore()
    balon(c, t, t_ker + 0.2, "KERHANE TATLISI, YİYEK Mİ?", 470, 560, (-80, 130), 50, t1=T("Kerhane", 10) - 0.1)
    balon(c, t, T("Kerhane", 10), "YİYEK Mİ, YİYEK Mİ?!", 470, 560, (-80, 130), 56)


def s3(c, t, ep):                 # aklına kazındı + alsana aşkım
    c.save(); kamera(c, 1.25 if t < t_al else 1.05, 700 if t < t_al else 540, 900 if t < t_al else 980)
    bg_sokak(c, t)
    kisi(c, 740, 1600, 0.95, t, 0.0, pose='dur', expr='sinsi', face=-0.3, **BASAK)
    if t >= t_al:
        kisi(c, 340, 1600, 1.0, t, Mben(t), pose='dur', face=0.4, **BEN)
        for k in range(3):   # poşetler
            shade(c, lambda k=k: rr(c, 170 + k * 40, 1280 - k * 30, 110, 150, 18), ['#ffffff', '#f2e3c6', '#d6eadf'][k], off=(8, 6))
    c.restore()
    if t < t_al:
        balon(c, t, t_kaz + 0.2, "kerhane tatlısı… kerhane tatlısı…", 640, 520, (60, 130), 44)
        etiket(c, t, t_kaz, "AKLINA KAZINDI", 540, 300, 72, '#ffffff', box='#7b2ff7')
    else:
        etiket(c, t, t_al, "ALSANA AŞKIM, ELLERİM DOLU", 540, 470, 56, '#ffffff', box='#2b2d42')


def s4(c, t, ep):                 # kasada: pardon kolay gelsin, iki adet kerhane tatlısı
    c.save(); kamera(c, 1.0 + 0.12 * ease((t - t_iki) / 1.5), 540, 1000)
    bg_dukkan(c, t)
    kisi(c, 760, 1500, 0.9, t, 0.0, pose='dur', expr='normal' if t < t_iki + 1.2 else 'soku', face=-0.5, **ABLA)
    tezgah(c)
    kisi(c, 330, 1650, 1.0, t, Mbas(t), pose='anlat', expr='gulme', face=0.5, **BASAK)
    c.restore()
    balon(c, t, t_pardon, "PARDON, KOLAY GELSİN", 520, 520, (-150, 140), 52, t1=t_iki - 0.05)
    balon(c, t, t_iki, "İKİ ADET KERHANE TATLISI!", 520, 520, (-150, 140), 50)


def s5(c, t, ep):                 # abla gülüyor, ben kahroldum
    c.save(); sh = 6 * math.sin(t * 60)
    kamera(c, 1.08, 540, 1000, sh, 0)
    bg_dukkan(c, t)
    kisi(c, 760, 1500, 0.9, t, 0.0, pose='kollar_yukari', expr='gulme', face=-0.5, **ABLA)
    tezgah(c)
    kisi(c, 330, 1650, 1.0, t, 0.0, pose='eller_yuzde', expr='soku', face=0.5, **BEN)
    c.restore()
    etiket(c, t, t_gul, "ABLA KOPTU!", 540, 480, 96, '#ffd166')


SCENES = [(0, s1), (t_cik - 0.05, s2), (t_kaz - 0.05, s3), (t_gir - 0.05, s4), (t_gul - 0.05, s5)]
run(ep, sahne_kare(ep, SCENES, HOOK, punch_times=[t_ker, t_iki, t_gul]), sys.argv)
