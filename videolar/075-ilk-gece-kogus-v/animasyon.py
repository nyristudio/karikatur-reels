import sys, math
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import Episode, run
from vektor_kit import *

D = "/home/claude/aday11/7566759569364356359"
FIX = {"Etimeskut'ta": "Etimesgut'ta", "Tukan": "Komutan", "işeğini": "işeyin", "bimbemle": "bir şey"}
ep = Episode(D + "/src.mp4", D + "/tr.json", 80.45, FIX)
T = ep.wt
HOOK = ("Askerde ilk gece…", "BENİ KOĞUŞ SORUMLUSU YAPTILAR!")

ESO = dict(top='#22336b', bottom='#22336b', shoes='#f2f2f2')
BEN = dict(skin='bugday', hair='#1d1410', style='yan', beard='sakal', **ESO)
CAVUS = dict(skin='esmer', hair='#1d1410', style='kisa', beard='biyik', top='#556b2f', bottom='#4a5a2a', shoes='#2a2a1a', hat='#556b2f', phase=1.7)
SARI = dict(skin='acik', hair='#e9c46a', style='kisa', phase=0.9, **ESO)
ER = [dict(skin=s, hair=h, style=st, phase=p, **ESO) for s, h, st, p in
      (('acik', '#3a2418', 'kisa', 0.3), ('esmer', '#1d1410', 'kel', 1.1), ('bugday', '#5a3a22', 'kivircik', 2.0), ('acik', '#2a1a10', 'yan', 2.7))]

t_ayak = T("ayakkabılar"); t_kiv = T("Bak", 10); t_cip = T("Böyle", 14); t_ucak = T("Oturduk"); t_sor = T("Gecenin")
t_cav = T("Uzman"); t_mes = T("Senin"); t_end = T("Endüstriyel"); t_bu = T("Tamam", 35); t_tas = T("Tasarımcı")
t_kimse = T("Kimse"); t_ise = T("Komutan"); t_sari = T("o", 52); t_cig = T("Abi", 54); t_bir = T("Bırakın"); t_ter = T("Terörist")
t_eti = T("Etimesgut"); t_ruya = T("Nasıl", 63); t_uyan = T("Uyandırdık"); t_sakin = T("Tamam", 70); t_sura = T("Dedi", 72); t_kisa = T("Kısa")
QUOTES = [("cav", t_mes, t_end - 0.05), ("cav", t_bu, t_tas - 0.05), ("er", t_ise, T("Ya", 45) - 0.05), ("sari", t_bir, t_ter - 0.05),
          ("sari", t_sura, t_kisa - 2.0)]


def kim(t):
    for k, a, b in QUOTES:
        if a <= t < b:
            return k
    return "ben"


def M(n):
    return lambda t: ep.M(t) if kim(t) == n else 0.0


def s_esofman(c, t, ep):
    march = t >= t_cip
    c.save(); kamera(c, 1.0, 540, 980)
    bg_kogus(c, t)
    for i, p in enumerate(ER[:3] + [BEN]):
        x = 150 + i * 250 + (((t - t_cip) * 120) % 260 - 130 if march else 0)
        hop = abs(math.sin((t + i * 0.3) * 6)) * 18 if march else 0
        kisi(c, x, 1640 - hop, 0.85, t, M("ben")(t) if p is BEN else 0.0, pose='dur', expr='uzgun', face=0.2, **p)
    c.restore()
    etiket(c, t, T("yetmiş"), "70 KİŞİ, AYNI EŞOFMAN", 540, 420, 68, '#ffffff', box='#22336b', t1=t_ayak)
    etiket(c, t, t_kiv, "AYAKKABI KIVRILMIYOR!", 540, 420, 68, '#ffd166', t1=t_cip)
    etiket(c, t, t_cip, "ÇIPIDIK ÇIPIDIK", 540, 420, 84, '#ffffff')


def s_ucak(c, t, ep):
    c.save(); kamera(c, 1.0, 540, 960)
    bg_kisla(c, t)
    ucak_gecen(c, t, t_ucak)
    kisi(c, 540, 1660, 1.05, t, M("ben")(t), pose='dur', expr='uzgun', face=0.0, look=0.6, **BEN)
    c.restore()
    etiket(c, t, T("Ah"), "UÇAKTAKİLER ÖZGÜR…", 540, 520, 72, '#ffffff', box='#457b9d', t1=t_sor - 0.1)
    etiket(c, t, T("Birinci", 22), "DAHA BİRİNCİ GÜN!", 540, 680, 64, '#ffd166', rot=0.04)


def s_sorumlu(c, t, ep):
    c.save(); kamera(c, 1.0 if t < t_end else 1.1, 540, 1000)
    bg_kogus(c, t)
    kisi(c, 820, 1640, 1.0, t, M("cav")(t), pose='isaret' if t < t_end else 'bel', expr='kizgin', face=-0.5, **CAVUS)
    for i, p in enumerate(ER[:2]):
        kisi(c, 90 + i * 170, 1680, 0.75, t, 0.0, pose='dur', face=0.3, **p)
    kisi(c, 440, 1660, 0.95, t, M("ben")(t), pose='eller_yuzde' if t > t_tas else 'dur', expr='soku' if t > t_bu else 'normal', face=0.4, **BEN)
    c.restore()
    etiket(c, t, t_sor, "GECE 4'TE…", 540, 420, 76, '#ffffff', t1=t_cav)
    etiket(c, t, T("Bela"), "BELA ÇEKER GİBİYİM", 540, 420, 64, '#ffd166', t1=t_cav)
    if t_mes <= t < t_end:
        balon(c, t, t_mes, "SENİN MESLEĞİN NE?", 760, 560, (60, 140), 52)
    elif t_end <= t < t_bu:
        balon(c, t, t_end, "ENDÜSTRİYEL TASARIM!", 420, 560, (-20, 140), 52)
    elif t_bu <= t < t_tas:
        etiket(c, t, t_bu, "BU GECENİN SORUMLUSU SENSİN!", 540, 430, 56, '#ffffff', box='#556b2f')
    elif t >= t_tas:
        etiket(c, t, t_tas, "TASARIMCI NİYE SORUMLU?!", 540, 430, 62, '#ffd166')


def s_gece(c, t, ep):
    c.save(); kamera(c, 1.0, 540, 980)
    bg_kogus(c, t, True)
    kisi(c, 760, 1640, 0.9, t, M("er")(t), pose='anlat', expr='uzgun', face=-0.5, **ER[2])
    kisi(c, 330, 1660, 0.95, t, M("ben")(t), pose='bel', expr='sinsi', face=0.4, **BEN)
    c.restore()
    etiket(c, t, t_kimse, "KİMSE HABERSİZ ÇIKMAYACAK", 540, 420, 58, '#ffffff', box='#22336b', t1=t_ise)
    if t >= t_ise:
        balon(c, t, t_ise, "KOMUTANIM, İŞEYECEĞİM!", 700, 580, (60, 140), 48, t1=T("Ya", 45))
        balon(c, t, T("Ya", 45), "GİDİN OĞLUM, HABERİM VAR", 400, 580, (-40, 140), 46)


def s_kabus(c, t, ep):
    sh = 10 * math.sin(t * 80) if t_cig < t < t_uyan else 0
    c.save(); kamera(c, 1.1, 540, 1000, sh, 0)
    bg_kogus(c, t, True)
    if t > t_cig:
        isik(c, 540, 900, 600, '#ff5a3c', 0.25 + 0.1 * math.sin(t * 12))
    kisi(c, 540, 1660, 1.05, t, M("sari")(t), pose='kollar_yukari' if t > t_cig else 'dur', expr='soku' if t > t_cig else 'normal', face=0.0, **SARI)
    c.restore()
    etiket(c, t, t_sari, "SARIŞIN ÇOCUK", 540, 420, 70, '#ffffff', box='#e9c46a', t1=t_cig)
    if t_bir <= t < t_eti:
        balon(c, t, t_bir, "BIRAKIN BENİ! ÖLDÜRMEYİN!", 540, 560, (0, 150), 50)
    if t >= t_eti:
        etiket(c, t, t_eti, "ETİMESGUT'TA!", 540, 430, 92, '#ffd166', t1=t_ruya)
        etiket(c, t, t_ruya, "RÜYADA SAVAŞIYOR", 540, 430, 72, '#ffffff', box='#e63946')


def s_uyan(c, t, ep):
    c.save(); kamera(c, 1.0, 540, 980)
    bg_kogus(c, t, True)
    kisi(c, 760, 1640, 0.95, t, M("sari")(t), pose='anlat' if t > t_sura else 'dur', expr='soku', face=-0.5, **SARI)
    kisi(c, 330, 1660, 0.95, t, M("ben")(t), pose='anlat', expr='normal', face=0.4, **BEN)
    c.restore()
    if t < t_sakin:
        etiket(c, t, t_uyan, "PANİK YAPMASIN DİYE…", 540, 420, 64, '#ffffff', box='#22336b')
    elif t < t_sura:
        balon(c, t, t_sakin, "SAKİN OĞLUM, BİZ BİZEYİZ", 400, 580, (-40, 140), 48)
    elif t < t_kisa:
        balon(c, t, t_sura, "ŞURADAN GİRDİLER!", 720, 580, (40, 140), 54)
    else:
        etiket(c, t, t_kisa, "KISA DÖNEM BUNLAR…", 540, 430, 72, '#ffd166')


SCENES = [(0, s_esofman), (t_ucak - 0.05, s_ucak), (t_sor - 0.05, s_sorumlu), (t_kimse - 0.05, s_gece), (t_sari - 0.3, s_kabus), (t_uyan - 0.05, s_uyan)]
run(ep, sahne_kare(ep, SCENES, HOOK, punch_times=[t_cip, t_bu, t_cig, t_eti]), sys.argv)
