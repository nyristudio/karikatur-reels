import sys, math
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import Episode, run
from vektor_kit import *

D = "/home/claude/aday11/7563417004628004114"
FIX = {"garipçe": "Garipçe", "Üzücük": "Üstelik", "mutasip": "mutaassıp"}
ep = Episode(D + "/src.mp4", D + "/tr.json", 51.9, FIX)
T = ep.wt
HOOK = ("Babam navigasyonu dinledi…", "ÇAMURA SAPLANDIK!")

BEN = dict(skin='bugday', hair='#2a1a10', style='yan', beard='kirli', top='#e76f51', bottom='#2f3a4f')
BABA = dict(skin='bugday', hair='#9a9a9a', style='kisa', beard='biyik', top='#3d5a80', bottom='#3a3a46', body='sisman', phase=1.2)
YAP = dict(skin='acik', hair='#3a2418', style='kisa', beard='sakal', top='#2b2d42', bottom='#2b2d42', glasses=True, phase=2.4)

t_kay = T("Bir", 5); t_yol = T("Ya", 10); t_uyar = T("Baba", 16); t_boyle = T("Babam", 20); t_sap = T("4", 22); t_bag = T("O", 27)
t_camur = T("Çamur", 30); t_kimi = T("Sonra", 34); t_adam = T("Adam", 39); t_kufur = T("Küfürle"); t_binme = T("Araba", 45); t_son = T("Yahu")
QUOTES = [("baba", T("Amına", 21), t_sap - 0.05), ("baba", t_bag, t_kimi - 0.05), ("baba", t_son, 99)]


def kim(t):
    for k, a, b in QUOTES:
        if a <= t < b:
            return k
    return "ben"


def M(n):
    return lambda t: ep.M(t) if kim(t) == n else 0.0


def nokia(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-0.1)
    shade(c, lambda: rr(c, -70, -150, 140, 300, 40), '#34495e', off=(8, 6), rim_col='#7f9bb3')
    rr(c, -48, -110, 96, 80, 8); src(c, '#9fd38a'); c.fill()
    for r in range(4):
        for k in range(3):
            shade(c, lambda r=r, k=k: rr(c, -45 + k * 32, 0 + r * 30, 24, 20, 6), '#d7dde3', off=(2, 2))
    c.restore()


def s_kahpe(c, t, ep):
    c.save(); kamera(c, 1.05, 540, 1000)
    bg_ev(c, t)
    kisi(c, 380, 1640, 1.05, t, 0.0, pose='isaret', expr='kizgin', face=0.5, **BABA)
    nokia(c, 800, 980, 1.2, t)
    c.restore()
    etiket(c, t, T("Nokia"), "NOKIA 5110: KAHPE!", 540, 460, 68, '#ffffff', box='#34495e', t1=T("bir", 3.5))
    etiket(c, t, T("navigasyonun"), "NAVİGASYON SESİ: KAHPE!", 540, 460, 62, '#ffd166')


def s_yol(c, t, ep):
    c.save(); kamera(c, 1.0, 540, 1000)
    bg_koy(c, t)
    cip(c, 200 + 120 * ease((t - t_kay) / 4), 1420, 1.0, t)
    c.restore()
    etiket(c, t, t_kay + 0.3, "GARİPÇE KÖYÜ'NDE KAYBOLDUK", 540, 420, 58, '#ffffff', box='#2a6f4e', t1=t_yol)
    etiket(c, t, t_yol + 0.5, "NAVİGASYON: ÇAMUR YOLA GİR", 540, 420, 58, '#ffffff', box='#5a3f26')


def s_uyari(c, t, ep):
    c.save(); kamera(c, 1.05, 540, 1000)
    bg_koy(c, t)
    kisi(c, 330, 1640, 1.0, t, M("ben")(t), pose='isaret', expr='soku', face=0.5, **BEN)
    kisi(c, 760, 1640, 1.0, t, M("baba")(t), pose='bel' if t < t_boyle else 'anlat', expr='sinsi', face=-0.5, **BABA)
    c.restore()
    balon(c, t, t_uyar + 0.2, "BURADAN ARABA GEÇMEZ!", 360, 560, (-30, 140), 50, t1=t_boyle)
    if t >= t_boyle:
        etiket(c, t, t_boyle, "BABAM: BÖYLE YAPTI", 540, 430, 66, '#ffd166')


def s_sap(c, t, ep):
    sh = 8 * math.sin(t * 60) * max(0, 1 - (t - t_sap - 1.5) / 0.6) if t > t_sap + 1.4 else 0
    c.save(); kamera(c, 1.05, 540, 1100, sh, 0)
    bg_koy(c, t)
    g = ease((t - t_sap - 1.3) / 0.5)
    cip(c, 560, 1400, 1.0, t, tilt=-0.06 * g, gom=g, sallan=g < 1)
    if t > t_bag:
        kisi(c, 860, 1700, 0.8, t, M("baba")(t), pose='isaret', expr='kizgin', face=-0.4, **BABA)
        kisi(c, 230, 1720, 0.75, t, 0.0, pose='eller_yuzde', expr='soku', face=0.4, **BEN)
    c.restore()
    etiket(c, t, t_sap + 0.2, "4 SANİYE SONRA…", 540, 430, 70, '#ffffff', t1=t_sap + 1.4)
    etiket(c, t, t_sap + 1.4, "SAPLANDIK!", 540, 430, 100, '#ffd166', t1=t_bag)
    if t_bag <= t < t_camur:
        balon(c, t, t_bag, "O KAHPEYİ KONUŞTURMA!", 600, 560, (200, 140), 52)
    elif t >= t_camur:
        balon(c, t, t_camur, "ÇAMURDAN GEÇER Mİ?!", 600, 560, (200, 140), 54)


def s_yapimci(c, t, ep):
    c.save(); kamera(c, 1.0, 540, 1000)
    bg_koy(c, t, camur=False)
    x = 1300 - 450 * ease((t - t_kimi) / 1.4)
    if t < t_adam:
        cip(c, x, 1450, 0.8, t)
    kisi(c, 250, 1660, 0.9, t, M("ben")(t), pose='anlat' if t < t_adam else 'dur', face=0.5, **BEN)
    kisi(c, 430, 1660, 0.95, t, 0.0, pose='kollar_yukari' if t < t_adam else 'dur', expr='normal', face=0.4, **BABA)
    if t >= t_adam:
        kisi(c, 820, 1660, 1.0, t, 0.0, pose='bel', expr='gulme', face=-0.5, **YAP)
    c.restore()
    etiket(c, t, T("dizimizin"), "DİZİNİN YAPIMCISI!", 540, 430, 72, '#ffffff', box='#2b2d42', t1=t_adam)
    etiket(c, t, t_adam + 0.4, "ÇOK DÜZGÜN BİR ADAM", 540, 430, 68, '#ffd166', t1=t_kufur)
    etiket(c, t, t_kufur, "KÜFÜRLE HİÇ ALAKASI YOK", 540, 430, 62, '#ffffff', box='#2a9d8f')


def s_son(c, t, ep):
    c.save(); kamera(c, 1.1, 540, 900)
    bg_araba(c, t)
    kisi(c, 300, 1700, 1.0, t, M("baba")(t), pose='anlat', expr='kizgin', face=0.5, **BABA)
    kisi(c, 800, 1700, 1.0, t, 0.0, pose='eller_yuzde' if t > t_son + 1.5 else 'dur', expr='soku', face=-0.5, **YAP)
    c.restore()
    etiket(c, t, t_binme + 0.5, "BABAM ARABAYA BİNDİ…", 540, 430, 66, '#ffffff', box='#3d5a80', t1=t_son)
    if t >= t_son:
        balon(c, t, t_son, "BU NASIL BİR YER, A***A BULA!", 420, 560, (-80, 150), 46)
        etiket(c, t, t_son + 1.8, "YAPIMCI ŞOKTA", 760, 860, 60, '#ffd166', rot=0.06)


SCENES = [(0, s_kahpe), (t_kay - 0.05, s_yol), (t_uyar - 0.05, s_uyari), (t_sap - 0.05, s_sap), (t_kimi - 0.05, s_yapimci), (t_binme - 0.05, s_son)]
run(ep, sahne_kare(ep, SCENES, HOOK, punch_times=[t_sap + 1.4, t_bag, t_son]), sys.argv)
