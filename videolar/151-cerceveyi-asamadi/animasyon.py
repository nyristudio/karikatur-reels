import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='kivircik', sakal='biyik', ust='#4b7fc7', beden='zayif'), es=dict(kadin=True, stil='bob', sac='#23232b', ust='#d94f3d', kiyafet='tisort'), sun=dict(kiyafet='takim', ust='#33415c', stil='yan', gozluk=True))
def cerceve(x, y, r, s=1.0):
    def f(c, t, d): c.save(); c.translate(x, y); c.rotate(r + .02 * math.sin(t * 3)); c.scale(s, s); cizgi(c, [(-90, -140), (0, -210), (90, -140)], 5, '#5a4a3a'); kutu(c, -170, -140, 340, 280, '#d9a441', 8); rr(c, -140, -110, 280, 220, 2); c.set_source(lin(0, -110, 0, 110, (0, '#5a8fd0'), (1, '#f2a06a'))); c.fill(); fl(c, lambda: ell(c, 60, -40, 34, 34), '#ffe07a', iw=4); fl(c, lambda: poly(c, [(-140, 110), (-60, 0), (10, 110)]), '#3f6a4a', iw=4); fl(c, lambda: poly(c, [(-30, 110), (60, 20), (140, 110)]), '#5a8a5a', iw=4); c.restore()
    return f
def duvar(c): _duvar(c, 1230, '#c9dcd2', '#a9c4b8'); _zemin(c, 1230, '#b58a5a', '#8a6238'); _koltuk(c, 250, 1260, 580, '#d98a4a')
def p_cekic(c, t): c.rotate(-.5 + .4 * abs(math.sin(t * 8))); cizgi(c, [(0, 0), (0, -190)], 24, INKC); cizgi(c, [(0, 0), (0, -190)], 14, '#a8743f'); kutu(c, -60, -240, 120, 56, '#8a9098', 8)
P['cekic'] = p_cekic
SAH = [
    S(0, 'studyo', 'sun@290:tut/normal+>; es@790:dur/normal+<', 'sun', prop='kagit@290,1060,.7'),
    S(3.5, 'studyo', 'sun@290:dur/sinsi+>; es@790:dusun/sinsi+<', lambda t: 'es' if t < 6.5 else 'sun', balon=('es', "Tek mi?"), fx='yildiz@es'),
    S(12.0, 'mor', 'es@540:dusun/normal', 'es', yazi="AKLIMA GELMİYOR…", fx='soru'),
    S(16.2, 'kirmizi', 'es@540:iki_el/kizgin', 'es', yazi="ÇERÇEVE BİLE ASAMIYOR YA!", renk='#ffffff', fx='flas', shake=3),
    S(19.5, duvar, 'es@290:isaret/normal+>; ben@790:selam/mutlu+<', 'es', prop='cekic@960,860,.9', yazi="YENİ EVE TAŞINDIK: \"HADİ SEN AS!\""),
    S(27.2, duvar, 'es@250:dur/soku+>; ben@850:bel/sinsi+<', 'es', ek=cerceve(560, 640, .32), yazi="BÖYLE ASMIŞ!", fx='unlem@es', renk='#ff6a55'),
    S(31.3, duvar, 'es@540:yuz/kizgin', 'es', ek=cerceve(860, 560, .5, .8), yazi="HANİ DEKORATİF EĞRİ BİLE DEĞİL!"),
    S(35.2, duvar, 'es@250:iki_el/kizgin+>; ben@850:dusun/sinsi+<', 'es', ek=lambda c, t, d: cerceve(560, 640, .1 + .5 * math.sin(t * 2.4))(c, t, d), yazi="ŞÖYLE DEĞİL… BÖYLE!"),
    S(39.0, 'studyo', 'es@290:bagli/kizgin+>; ben@790:iki_el/uzgun+<', 'ben', balon=('ben', "Ama içindeki resmi ben yaptım!"), fx='flas'),
    S(42.0, 'sari', 'ben@540:bel/sinsi', 'ben', ek=cerceve(540, 1090, .25, .8), yazi="ONU SÖYLEMİYOR!", renk='#ffffff', fx='yildiz'),
]
kur('7712882486761491732', 44.6, KIS, SAH, ("Kocasına çerçeve astırdı…", "SONUCU GÖRÜNCE PİŞMAN OLDU!"), "Evde matkabı kim tutuyor?",
    dict(hesap='@ibrahimselim', anlatan='Can Bonomo ve eşi', izl='263 bin', tur='Karı koca anısı (erkeklerin hâli)', juri=[9, 9, 9, 10, 10, 10], kapak=29, serit='DEKORATİF BİLE DEĞİL',
         ozet="\"Bir çerçeve as\" diyor, sonuç yamuk. Adamın savunması hazır: \"Ama içindeki resmi ben yaptım, onu söylemiyor!\"", etiket=['#canbonomo', '#karıkoca', '#erkekler', '#komikanılar']),
    fix={'yarışsa': 'yarışsa', 'anladığım': 'anladım', 'İbrahim': 'İbrahim,', 'söylemiyorum': 'söylemiyor', 'Belki@19': ''}, kes='oto')
