import sys, math
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import Episode, run
from vektor_kit import *

D = "/home/claude/aday11/7564909081304042759"
FIX = {"sıkmasın": "sıkmasın", "buzuk": "bozuk"}
ep = Episode(D + "/src.mp4", D + "/tr.json", 102.3, FIX)
T = ep.wt
HOOK = ("Uçakta köfte bitti…", "YETKİLİ İSTEDİ, AŞÇI GELDİ!")

BEN = dict(skin='bugday', hair='#1d1410', style='kisa', body='sisman', beard='kirli', top='#4a6fa5', bottom='#2f3a4f')
CEM = dict(skin='acik', hair='#5a3a22', style='yan', beard='biyik', top='#2a9d8f', bottom='#2f3a4f', phase=0.7)
HOST = dict(skin='acik', hair='#2a1a10', style='topuz', female=True, top='#1d3557', bottom='#1d3557', phase=1.4)
HOST2 = dict(skin='bugday', hair='#8a8a8a', style='topuz', female=True, top='#1d3557', bottom='#1d3557', glasses=True, phase=2.0)
ASCI = dict(skin='esmer', hair='#2a1a10', style='kisa', beard='biyik', top='#f6f6f2', bottom='#3a3a46', hat='#ffffff', body='sisman', phase=2.6)

t_kofte = T("Diğerinde"); t_bel = T("Belli"); t_ser = T("Servis", 17); t_ayar = T("Bana", 22); t_8 = T("8", 28); t_on = T("Ön", 31)
t_ezik = T("Arkaya"); t_sira = T("Bana", 40); t_kalm = T("Eee"); t_dk = T("Bir", 44); t_hayir = T("Hayır"); t_bros = T("Ben", 49)
t_sun = T("Ama", 54); t_yard = T("Beyefendi"); t_sor = T("Dedim", 65); t_radyo = T("Baktım"); t_yetk = T("Dedim", 72)
t_yas = T("Tak"); t_siz = T("Ya", 77); t_asci = T("İçeriden"); t_kuk = T("Kafada"); t_bah = T("Ya", 87); t_ayarla = T("Sonra", 92)
t_pers = T("Beyefendi", 93); t_ulan = T("Ulan"); t_geldi = T("Personel", 99)
QUOTES = [("cem", t_ayar, t_ayar + 2.9), ("host", t_kalm, t_dk - 0.05), ("host", t_yard, t_sor - 0.05), ("host2", t_yas + 1.5, t_siz - 0.05),
          ("asci", t_pers, t_ulan - 0.05)]


def kim(t):
    for k, a, b in QUOTES:
        if a <= t < b:
            return k
    return "ben"


def M(n):
    return lambda t: ep.M(t) if kim(t) == n else 0.0


def menu_kart(c, t, x, y, sec=None):
    c.save(); c.translate(x, y); c.rotate(-0.04)
    shade(c, lambda: rr(c, -330, -300, 660, 600, 26), '#fffaf0', off=(10, 8))
    yazi(c, "MENÜ", 0, -200, 64, '#1d3557', shadow=False)
    for i, (s, col) in enumerate((("SALÇALI MAKARNA", '#e76f51'), ("KÖFTE", '#8a5a3a'))):
        y0 = -60 + i * 170
        shade(c, lambda y0=y0: rr(c, -270, y0, 70, 70, 12), '#ffffff', '#c9c4bb', off=(4, 4))
        if sec == i:
            c.new_path(); c.move_to(-258, y0 + 34); c.line_to(-238, y0 + 58); c.line_to(-206, y0 + 8); c.set_line_width(12); src(c, '#2a9d8f'); c.stroke()
        yazi(c, s, 60, y0 + 50, 52, col, shadow=False)
    c.restore()


def tepsi(c, x, y, s, kofte=True, glow=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow:
        isik(c, 0, 0, 260, '#ffd166', 0.6 * glow)
    shade(c, lambda: rr(c, -150, -40, 300, 80, 16), '#c9c4bb', off=(6, 6))
    shade(c, lambda: ell(c, -30, -20, 110, 40), '#ffffff', off=(4, 4))
    if kofte:
        for k in range(4):
            shade(c, lambda k=k: ell(c, -80 + k * 36, -34 - (k % 2) * 8, 26, 20), '#8a4a2a', off=(6, 4))
    else:
        for k in range(6):
            c.new_path(); c.arc(-30 + (k - 3) * 14, -30, 30, 3.5 + k * 0.2, 5.5 + k * 0.2); c.set_line_width(7); src(c, '#e9a33a'); c.stroke()
        flat(c, lambda: ell(c, -30, -34, 40, 14), '#d1495b', .8)
    c.restore()


def s_menu(c, t, ep):
    c.save(); kamera(c, 1.0, 540, 960)
    bg_ucak(c, t)
    c.restore()
    menu_kart(c, t, 540, 860, sec=None)
    etiket(c, t, T("2"), "İKİSİNDEN BİRİNİ SEÇİN", 540, 420, 62, '#ffffff', box='#1d3557')


def s_tahmin(c, t, ep):
    c.save(); kamera(c, 1.05, 540, 1000)
    bg_ucak(c, t)
    kisi(c, 360, 1640, 1.0, t, M("ben")(t), pose='isaret' if t < t_ayar else 'anlat', expr='kizgin' if t > t_ser else 'sinsi', face=0.4, **BEN)
    kisi(c, 780, 1640, 0.95, t, M("cem")(t), pose='bel', face=-0.4, **CEM)
    c.restore()
    etiket(c, t, t_bel, "HERKES KÖFTEYE ABANACAK", 540, 430, 60, '#ffffff', box='#8a5a3a', t1=T("Biz", 15))
    etiket(c, t, T("Biz", 15), "BİZ 9. SIRADAYIZ…", 540, 430, 70, '#ffd166', t1=t_ayar)
    if t >= t_ayar:
        balon(c, t, t_ayar + 0.2, "SAYISINI AYARLAMIŞLARDIR", 700, 560, (60, 140), 46, t1=T("Ben", 25.5))
        balon(c, t, T("Ben", 25.5), "AYARLAMAMIŞLARDIR!", 380, 560, (-40, 140), 54)


def s_on(c, t, ep):
    c.save(); kamera(c, 1.0 + 0.1 * ease((t - t_8) / 8), 540, 1000)
    bg_ucak(c, t)
    for i, x in enumerate((180, 540, 900)):
        kisi(c, x, 1660, 0.8, t, 0.0, pose='dur', expr='gulme', face=0.2 * (i - 1), phase=i,
             **dict(skin=['acik', 'bugday', 'esmer'][i], hair=['#3a2418', '#1d1410', '#6b4a2a'][i], style=['kisa', 'uzun', 'kel'][i],
                    female=(i == 1), top=['#e76f51', '#9b5de5', '#457b9d'][i]))
        tepsi(c, x, 1260, 0.9, True)
    c.restore()
    etiket(c, t, t_8, "8. SIRA: YİNE KÖFTE", 540, 420, 66, '#ffffff', box='#8a5a3a', t1=t_on)
    etiket(c, t, t_on, "ÖN TARAF FULL KÖFTE!", 540, 420, 72, '#ffd166', t1=t_ezik)
    if t >= t_ezik:
        c.save(); c.translate(0, 0)
        kisi(c, 540, 2350, 1.6, t, 0.0, pose='dur', expr='uzgun', face=0.0, **BEN)
        c.restore()
        etiket(c, t, t_ezik, "EZİK BİR GÜLÜMSEME", 540, 420, 66, '#ffffff', box='#5a6b80')


def s_kalmadi(c, t, ep):
    c.save(); kamera(c, 1.05, 540, 1000)
    bg_ucak(c, t)
    shade(c, lambda: rr(c, 620, 1180, 240, 300, 16), '#c9ccd2', off=(10, 8), rim_col='#ffffff')      # servis arabası
    kisi(c, 760, 1640, 0.95, t, M("host")(t), pose='anlat', expr='normal', face=-0.5, **HOST)
    kisi(c, 320, 1660, 1.0, t, M("ben")(t), pose='isaret' if t > t_dk else 'dur', expr='kizgin' if t > t_dk else 'normal', face=0.5, **BEN)
    c.restore()
    if t < t_dk:
        balon(c, t, t_kalm, "KÖFTEM KALMADI, MAKARNA?", 680, 560, (60, 140), 48)
    else:
        etiket(c, t, t_dk, "BİR DAKİKA!", 540, 460, 96, '#ffd166', t1=t_hayir)
        etiket(c, t, t_hayir, "HAYIR. HANIMEFENDİ.", 540, 460, 76, '#ffffff', box='#1d3557')


def s_nutuk(c, t, ep):
    c.save(); kamera(c, 1.12 if t < t_yard else 1.0, 420 if t < t_yard else 540, 960)
    bg_ucak(c, t)
    kisi(c, 760, 1640, 0.95, t, M("host")(t), pose='bel' if t > t_radyo else 'anlat', expr='uzgun' if t > t_radyo else 'normal', face=-0.5, **HOST)
    kisi(c, 320, 1660, 1.0, t, M("ben")(t), pose='anlat', expr='kizgin', face=0.5, **BEN)
    c.restore()
    if t < t_sun:
        menu_kart(c, t, 330, 760, sec=None) if t > t_bros else None
        etiket(c, t, t_bros + 1.0, "NAMUSUMLA MAKARNA YERDİM", 540, 420, 58, '#ffffff', box='#2b2d42')
    elif t < t_yard:
        menu_kart(c, t, 540, 760, sec=1)
        etiket(c, t, T("ben", 60), "BEN KÖFTE YİYECEĞİM!", 540, 420, 72, '#ffd166')
    elif t < t_sor:
        balon(c, t, t_yard, "YARDIMCI OLAMIYORUM…", 700, 560, (40, 140), 50)
    elif t < t_radyo:
        etiket(c, t, t_sor, "BUNLAR SİZİN SORUNLARINIZ", 540, 430, 58, '#ffffff', box='#e63946')
    else:
        etiket(c, t, t_radyo + 0.4, "BOZUK RADYO MODU", 540, 430, 70, '#ffffff', box='#5a6b80')
        for k in range(5):
            c.new_path(); c.arc(820, 900, 40 + k * 28 + (t * 60) % 28, -0.6, 0.6); c.set_line_width(6); src(c, '#ffd166', .7); c.stroke()


def s_yetkili(c, t, ep):
    c.save(); kamera(c, 1.0, 540, 960)
    bg_ucak(c, t)
    x2 = 1300 - 500 * ease((t - t_yas) / 0.8)
    kisi(c, x2, 1640, 0.95, t, M("host2")(t), pose='bel', expr='normal', face=-0.5, **HOST2)
    kisi(c, 320, 1660, 1.0, t, M("ben")(t), pose='isaret', expr='kizgin' if t < t_siz else 'soku', face=0.5, **BEN)
    c.restore()
    etiket(c, t, t_yetk, "YETKİLİ BİRİNİ ÇAĞIRIN!", 540, 430, 64, '#ffffff', box='#e63946', t1=t_yas)
    etiket(c, t, t_yas + 0.4, "5 YAŞ BÜYÜK BİRİ GELDİ", 540, 430, 62, '#ffd166', t1=t_siz)
    if t >= t_siz:
        balon(c, t, t_siz, "SİZ SADECE YAŞLISINIZ!", 380, 600, (-40, 140), 50)


def s_asci(c, t, ep):
    c.save(); kamera(c, 1.0 + 0.15 * ease((t - t_kuk) / 1.5) * (t < t_bah), 760, 900)
    bg_ucak(c, t)
    kisi(c, 760, 1660, 1.0, t, M("asci")(t), pose='bel', expr='normal', face=-0.5, **ASCI)
    kisi(c, 280, 1680, 0.95, t, M("ben")(t), pose='eller_yuzde' if t < t_ayarla else 'anlat', expr='soku' if t < t_ayarla else 'gulme', face=0.5, **BEN)
    c.restore()
    etiket(c, t, t_asci, "İÇERİDEN AŞÇI GELDİ", 540, 430, 66, '#ffffff', box='#2b2d42', t1=t_kuk)
    if t_kuk <= t < t_bah:
        etiket(c, t, t_kuk + 0.8, "BAHATTİN", 760, 1240, 56, '#1d3557', box='#ffffff', rot=0)
    etiket(c, t, t_bah, "BAHATTİN ABİ…", 540, 430, 72, '#ffd166', t1=t_ayarla)
    etiket(c, t, t_ayarla, "KÖFTE AYARLA!", 540, 430, 84, '#ffffff', box='#8a5a3a')


def s_final(c, t, ep):
    c.save(); kamera(c, 1.0, 540, 960)
    bg_ucak(c, t)
    kisi(c, 760, 1660, 1.0, t, M("asci")(t), pose='anlat', face=-0.5, **ASCI)
    kisi(c, 300, 1680, 0.95, t, M("ben")(t), pose='kollar_yukari' if t > t_geldi else 'isaret', expr='gulme' if t > t_geldi else 'kizgin', face=0.5, **BEN)
    c.restore()
    if t < t_ulan:
        balon(c, t, t_pers, "PERSONEL YEMEĞİNDEN VEREYİM", 700, 560, (60, 140), 44)
    elif t < t_geldi:
        etiket(c, t, t_ulan, "VARSA NİYE GETİRMİYORSUNUZ?!", 540, 430, 56, '#ffffff', box='#e63946')
    else:
        tepsi(c, 540, 1000, 1.8, True, glow=1.0)
        etiket(c, t, t_geldi + 0.3, "PERSONEL KÖFTESİ GELDİ!", 540, 430, 68, '#ffd166')


SCENES = [(0, s_menu), (T("Şimdi") - 0.05, s_tahmin), (t_8 - 0.05, s_on), (t_sira - 0.05, s_kalmadi), (t_bros - 0.05, s_nutuk),
          (t_yetk - 0.05, s_yetkili), (t_asci - 0.05, s_asci), (t_pers - 0.05, s_final)]
run(ep, sahne_kare(ep, SCENES, HOOK, punch_times=[t_dk, t_yetk, t_ayarla, t_geldi]), sys.argv)
