import sys, math
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import Episode, run
from vektor_kit import *

D = "/home/claude/aday11/7584201508472802567"
ep = Episode(D + "/src.mp4", D + "/tr.json", 43.3, {})
T = ep.wt
HOOK = ("Dönerciye dedi ki:", "ARTAN ETİ BU AYIYA KOY!")

KOR = dict(skin='acik', hair='#3a2418', style='yan', beard='kirli', top='#e76f51', bottom='#2f3a4f', phase=0.5)
HT = dict(skin='bugday', hair='#1d1410', style='kisa', beard='sakal', body='sisman', top='#2b2d42', bottom='#2f3a4f', glasses=True, phase=1.6)
DON = dict(skin='esmer', hair='#1d1410', style='kisa', beard='biyik', top='#ffffff', bottom='#3a3a46', hat='#ffffff', phase=2.3)

t_az = T("Abi", 7); t_gul = T("Dönerci", 12); t_sev = T("Ben", 13); t_peki = T("Peki"); t_ondan = T("Dönerciye", 20)
t_bak = T("abi", 26); t_red = T("Ben", 29); t_tas = T("Ama", 32); t_yol = T("Yolda"); t_cik = T("Yolda", 38); t_saka = T("Şakası"); t_yap = T("Yaptım")
SP = [("ht", t_red, t_saka - 0.05), ("ht", t_yap, 99)]


def kim(t):
    for k, a, b in SP:
        if a <= t < b:
            return k
    return "kor"


def M(n):
    return lambda t: ep.M(t) if kim(t) == n else 0.0


def doner(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-8, -420, 16, 460); src(c, '#9aa0a8'); c.fill()
    isik(c, 120, -200, 260, '#ff7b39', 0.45)
    blob(c, [(-90, -380), (90, -380), (110, -200), (80, -20), (-80, -20), (-110, -200)])
    c.set_source(lin(-110, 0, 110, 0, [(0, '#c7843f'), (0.5, '#f0b866'), (1, '#9a5a2a')])); c.fill()
    for k in range(9):
        c.new_path(); y0 = -360 + k * 38 + (t * 20) % 38
        c.move_to(-95, y0); c.curve_to(-30, y0 + 10, 30, y0 + 10, 95, y0); c.set_line_width(4); src(c, '#8a4a1e', .5); c.stroke()
    shade(c, lambda: rr(c, 110, -400, 40, 400, 10), '#c0392b', off=(4, 2))
    c.restore()


def durum(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(0.3)
    shade(c, lambda: cap(c, (0, -80), (0, 80), 34), '#f2e6c8', off=(6, 4))
    flat(c, lambda: ell(c, 0, -86, 30, 12), '#8a4a1e')
    c.restore()


def s_dukkan(c, t, ep):
    c.save(); kamera(c, 1.0, 540, 1000)
    bg_dukkan(c, t)
    doner(c, 820, 1180, 1.0, t)
    kisi(c, 620, 1480, 0.85, t, 0.0, pose='dur', expr='gulme' if t > t_gul else 'normal', face=-0.3, **DON)
    shade(c, lambda: rr(c, -20, 1300, W + 40, 300, 16), '#e9e2d4', off=(0, 14), rim_col='#ffffff')
    kisi(c, 220, 1700, 0.9, t, M("kor")(t), pose='isaret' if t > t_az else 'anlat', expr='sinsi', face=0.4, **KOR)
    kisi(c, 480, 1720, 0.95, t, M("ht")(t), pose='kollar_yukari' if t > t_sev else 'dur', expr='gulme' if t > t_sev else 'soku' if t > t_az else 'normal', face=0.2, **HT)
    c.restore()
    etiket(c, t, T("adamı", 3), "DAHA 2.-3. GÖRÜŞME", 540, 430, 66, '#ffffff', box='#2b2d42', t1=t_az)
    if t_az <= t < t_gul:
        balon(c, t, t_az, "ARTAN ETİ BU AYIYA KOY!", 400, 600, (-120, 150), 50)
    etiket(c, t, t_gul, "DÖNERCİ GÜLDÜ", 540, 430, 72, '#ffd166', t1=t_sev)
    etiket(c, t, t_sev, "DAHA FAZLA ET!", 540, 430, 84, '#ffffff', box='#8a4a1e')


def s_karsi(c, t, ep):
    c.save(); kamera(c, 1.08, 480, 1050)
    bg_dukkan(c, t)
    doner(c, 860, 1180, 1.0, t)
    kisi(c, 680, 1480, 0.85, t, 0.0, pose='anlat', expr='gulme', face=-0.3, **DON)
    shade(c, lambda: rr(c, -20, 1300, W + 40, 300, 16), '#e9e2d4', off=(0, 14), rim_col='#ffffff')
    kisi(c, 200, 1700, 0.9, t, M("kor")(t), pose='bel', expr='kizgin' if t > t_ondan else 'normal', face=0.4, **KOR)
    kisi(c, 450, 1720, 0.95, t, M("ht")(t), pose='isaret' if t > t_ondan else 'dur', expr='sinsi', face=0.4, **HT)
    c.restore()
    etiket(c, t, t_peki, "MADEM AÇIK OYNUYORUZ…", 540, 430, 64, '#ffffff', box='#2b2d42', t1=t_ondan)
    if t_ondan <= t < t_bak:
        balon(c, t, t_ondan, "ONDAN ALDIĞIN ETİ BANA KOY!", 520, 600, (-80, 150), 46)
    if t >= t_bak:
        balon(c, t, t_bak, "İÇİNE BAKLAVA BİLE AT!", 520, 600, (-80, 150), 52)


def s_savun(c, t, ep):
    c.save(); kamera(c, 1.25, 540, 900)
    bg_dukkan(c, t)
    kisi(c, 540, 1700, 1.05, t, M("ht")(t), pose='anlat', expr='kizgin', face=0.0, **HT)
    c.restore()
    etiket(c, t, t_red, "ASLA REDDETMİYORUM!", 540, 430, 74, '#ffd166', t1=t_tas)
    etiket(c, t, t_tas, "TÜM TAŞLARI DÖKECEĞİZ", 540, 430, 66, '#ffffff', box='#e63946')


def s_yol(c, t, ep):
    c.save(); kamera(c, 1.0, 540, 1000)
    bg_sokak(c, t)
    k = (t - t_yol) * 40
    kisi(c, 300 + k * 0, 1660, 0.95, t, M("kor")(t), pose='anlat', expr='soku' if t > t_cik else 'normal', face=0.4, **KOR)
    kisi(c, 720, 1680, 1.0, t, M("ht")(t), pose='bel', expr='sinsi' if t < t_yap else 'gulme', face=-0.4, **HT)
    durum(c, 430, 1180, 1.0); durum(c, 600, 1200, 1.0)
    c.restore()
    etiket(c, t, t_yol, "YOLDA DÜRÜMLERLE…", 540, 430, 70, '#ffffff', box='#2b2d42', t1=t_cik)
    etiket(c, t, t_cik, "BENDEN ÇIKANLAR SANA GİRDİ", 540, 430, 58, '#ffd166', t1=t_saka)
    if t_saka <= t < t_yap:
        balon(c, t, t_saka, "ŞAKASI YAPTIN MI?", 320, 620, (-40, 150), 56)
    if t >= t_yap:
        balon(c, t, t_yap, "YAPTIM.", 720, 620, (40, 150), 80)


SCENES = [(0, s_dukkan), (t_peki - 0.05, s_karsi), (t_red - 0.05, s_savun), (t_yol - 0.05, s_yol)]
run(ep, sahne_kare(ep, SCENES, HOOK, punch_times=[t_az, t_bak, t_yap]), sys.argv)
