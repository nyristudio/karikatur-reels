import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='yan', sakal='kirli', ust='#5b8f5b', kiyafet='kapusonlu', sort=False), ark=dict(stil='kivircik', sakal='top', ust='#8a6a4a', kiyafet='tisort', gozluk=True), k1=dict(kadin=True, stil='uzun', sac='#c98a3a', ust='#e07a9a'), k2=dict(kadin=True, stil='topuz', ust='#4b9fc7'), hoca=dict(kadin=True, stil='bob', gozluk=True, ust='#6a4a7a', kiyafet='takim', yasli=True), tem=dict(kadin=True, bas='basortu', baskol='#4b9fc7', ust='#7ac9a4', kiyafet='hirka', beden='sisman'))
def cop(n, y0=1330):
    def f(c, t, d):
        R = random.Random(5)
        for k in range(n):
            x, y = R.uniform(60, 1020), y0 + R.uniform(0, 240); q = k % 4; c.save(); c.translate(x, y); c.rotate(R.uniform(-.8, .8))
            if q == 0: kutu(c, -50, -36, 100, 40, '#d94f3d', 6, (4, 3), 5)
            elif q == 1: fl(c, lambda: ell(c, 0, 0, 54, 22), '#e8e4da', iw=5); fl(c, lambda: ell(c, 0, -2, 32, 12), '#8a7a4a', iw=4)
            elif q == 2: kutu(c, -22, -90, 44, 90, '#4f9f6a', 10, (4, 3), 5)
            else: fl(c, lambda: poly(c, [(-50, 0), (-20, -50), (30, -40), (54, 0)]), '#8a93b8', iw=5)
            c.restore()
    return f
def sinek(c, t, d):
    for k in range(7): x = 540 + 400 * math.sin(t * (1.3 + k * .2) + k * 2); y = 700 + 200 * math.cos(t * (1.7 + k * .13) + k); fl(c, lambda: ell(c, x, y, 9, 7), '#23202b', iw=2)
def kir(n): return lambda c, t, d: (cop(n)(c, t, d), sinek(c, t, d) if n > 14 else None)
def p_kamera(c, t): kutu(c, -90, -130, 180, 110, '#3a3a44', 14); fl(c, lambda: ell(c, -110, -75, 34, 34), '#7fb8d8'); fl(c, lambda: ell(c, 60, -106, 12, 12), '#e0331f' if t % 1 < .5 else '#5a2020', iw=3)
P['kamera'] = p_kamera
SAH = [
    S(0, 'salon', 'ben@290:selam/mutlu; ark@790:bel/mutlu', 'ben', ek=cop(4)),
    S(7.2, 'salon', 'ben@290:bel/sinsi; ark@790:yuz/gulme', 'ben', ek=kir(12), yazi="HAYATINIZDA GÖRECEĞİNİZ EN PİS İKİLİ!"),
    S(11.2, 'mutfak', 'k1@290:tut/kizgin; k2@790:it/yorgun', 'ben', yazi="TEMİZLİĞİ, BULAŞIĞI KIZLAR YAPIYOR"),
    S(21.5, 'salon_gece', 'ark@290:dur/agla; ben@790:yuz/agla', 'ben', yazi="İKİMİZ DE AYRILDIK!", fx=['yildiz@ark', 'yildiz@ben'], ek=cop(6)),
    S(25.4, 'salon', 'ben@290:dur/yorgun; ark@790:dur/yorgun', 'ben', ek=lambda c, t, d: kir(int(8 + min(d, 4) * 7))(c, t, d), yazi="1 HAFTA… 2 HAFTA… 3 HAFTA…"),
    S(34.7, 'salon', 'ark@290:dua/sinsi+>; ben@790:bagli/yorgun+<', 'ark', ek=kir(36), balon=('ark', "Yarın temizleriz ya!")),
    S(39.7, 'kirmizi', 'ben@290:dusun/soku; ark@790:dusun/soku', 'ben', ek=kir(42), yazi="ARTIK BİZİM BOYUMUZU AŞTI!", renk='#ffffff', fx='flas'),
    S(45.6, 'salon', 'tem@540:yuz/soku', 'ben', ek=kir(40), yazi="TEMİZLİKÇİ GÖRSE 7 SÜLALEMİZE…", fx='ofke@tem'),
    S(51.7, 'sinif', 'hoca@540:anlat/normal', 'ben', yazi="ÖDEV: 30 DAKİKALIK TV PROGRAMI!"),
    S(60.7, 'studyo', 'ben@540:anlat/mutlu', 'ben', prop='kamera@860,1300,1.2', yazi="ÖĞRENCİ EVİ BASKINI PROGRAMI VARDI…"),
    S(66.8, 'mor', 'ben@290:sus/sinsi+>; ark@790:dur/soku+<', 'ben', yazi="BU EVİN TEK KURTULUŞ FORMÜLÜ…", fx='yildiz@ben'),
    S(70.9, 'sinif', 'ben@230:dua/sinsi+>; k1@590:dur/mutlu+<; k2@880:dusun/normal+<', 'ben', balon=('ben', "Baskın programı çekelim, süreli temizlik!")),
    S(83.0, 'sari', 'ben@540:sus/sinsi', 'ben', yazi="ÖDEV AYAĞINA EVİ TEMİZLETMEK!", renk='#ffffff', fx='yildiz'),
    S(86.7, 'salon', 'k1@290:tut/tiksin; k2@790:yuz/soku', 'ben', ek=kir(40), yazi="SAKALI ÇIKMIŞ TENCERE Mİ DERSİN…", fx='unlem@k2'),
    S(94.5, 'salon', 'k1@290:it/yorgun+t; k2@790:it/yorgun+t; ', 'ben', prop='kamera@540,1180,.8', ek=cop(5), fx='kopuk@540,1300'),
    S(96.6, 'salon', 'ben@290:yukari/gulme; ark@790:yukari/gulme', 'ben', yazi="EV PÜR PAK!", fx=['flas', 'yildiz@ben', 'yildiz@ark']),
    S(101.0, 'mavi', 'ben@540:yuz/sinsi', 'ben', yazi="BİRAZ ÇAKALLIK… EVET", renk='#ffffff'),
    S(105.0, 'sinif', 'ben@290:yukari/gulme; ark@790:bel/gulme', 'ben', yazi="ÖDEVDEN DE 100 ALDIK!", fx=['alkis', 'flas'], renk='#ffd23f'),
]
kur('7628989194529983765', 109.4, KIS, SAH, ("Evi temizlemek yerine…", "\"ÖDEV\" DİYE KIZLARA YAPTIRDI!"), "Öğrenci evinde en pis neydi?",
    dict(hesap='@yolcubeg', anlatan='@yolcubeg', izl='77 bin', tur='Kendi öğrenci evi anısı (erkeklerin hâli)', juri=[9, 9, 9, 10, 10, 10], kapak=41, serit='BİRAZ ÇAKALLIK VAR',
         ozet="İki erkek, haftalarca temizlenmeyen ev. Çözüm: ödev için \"öğrenci evi baskını\" programı çekmek. Ev pırıl, not yüz.", etiket=['#öğrencievi', '#kırşehir', '#erkekler', '#komikanılar']),
    fix={'hayatınızda': 'hayatınızda', 'sınır': 'sınıf', 'yaşıyor': 'yaşıyoruz', 'bulaşıyor': 'bulaşığı', 'çaplalar': 'yapan ablalar', 'verinler': 'verdiler', 'Uci': 'Abi', 'Sagalarımız': 'Çakallarımız', 'ayağını': 'ayağına', 'dersi': 'dersin', 'deden': 'dedi', 'puşluk': 'p**tluk', 'aldı@106': 'aldık', 'sakalları': 'sakalları', 'çöpe@93': 'çöp ev', 'çağırabilirsin': 'çağırabiliriz'},
    kes='oto:0-28.37,34.78-43.65,43.66-48.03,49.25-72.68,74.15-94.55,94.58-109.4')
