import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(stil='kivircik', sakal='kirli', ust='#5a9a7a', beden='sisman', gozluk=True), bah=dict(stil='kisa', bas='kasket', baskol='#8a7a4a', sakal='pala', kiyafet='yelek', ust='#5a6a3a', ten='esmer', yasli=True))
def kopek(x, y, s, ters=False, hiz=0):
    def f(c, t, d): c.save(); c.translate(x + hiz * d, y); c.scale(-s if ters else s, s); P['kopek'](c, t); c.restore()
    return f
def p_kazma(c, t): c.rotate(.5); cizgi(c, [(0, 0), (0, -420)], 20, INKC); cizgi(c, [(0, 0), (0, -420)], 12, '#a8743f'); sh(c, lambda: blob(c, [(-130, -400), (0, -440), (130, -400), (0, -412)]), '#9aa4aa', off=(3, 4))
def p_testi(c, t): sh(c, lambda: blob(c, [(-34, -150), (34, -150), (24, -120), (74, -60), (50, 0), (-50, 0), (-74, -60), (-24, -120)]), '#c8693f'); c.new_path(); c.arc(64, -104, 30, -1.6, 1.7); c.set_line_width(12); src(c, INKC); c.stroke()
def p_kuyu(c, t): kutu(c, -130, -160, 260, 160, '#9a9488', 20); [cizgi(c, [(q, -160), (q, -400)], 16, '#7a5232') for q in (-110, 110)]; sh(c, lambda: poly(c, [(-150, -390), (0, -480), (150, -390)]), '#b8502f', off=(8, 0)); fl(c, lambda: ell(c, 0, -160, 110, 24), '#23333f', iw=5)
P.update(kazma=p_kazma, testi=p_testi, kuyu=p_kuyu)
SAH = [
    S(0, 'koy', 'ben@300:anlat/normal+>', 'ben', ek=kopek(740, 1440, 1.25)),
    S(2.0, 'mavi', 'ben@300:isaret/normal+>', 'ben', yazi="ŞİFRE: \"SU GELİYOR!\"", ek=kopek(740, 1440, 1.25), renk='#ffffff', fx='su@760,800'),
    S(4.2, 'koy', 'ben@290:anlat/normal+>; bah@790:dur/yorgun+<', 'ben', prop='kazma@930,1440', balon=('ben', "Saldırırsa 'su geliyor' de!")),
    S(10.7, 'koy', 'ben@290:dur/normal+>; bah@790:bagli/sinsi+<', 'ben', prop='kazma@980,1440', balon=('bah', "Ben korkmam itlerden!")),
    S(15.1, 'koy', 'ben@250:dur/mutlu+>', 'ben', yazi="SALDIM… KÖPEK TERS TARAFA GİTTİ", ek=kopek(620, 1440, 1.1, False, 260), fx='toz@600,560'),
    S(18.9, 'koy', 'ben@200:yuz/soku+>', 'ben', yazi="170'LE BEYAZ BİR ŞEY GEÇTİ!", ek=kopek(1300, 1440, 1.2, True, -420), fx='hiz', shake=3),
    S(22.4, 'koy', 'bah@830:yukari/soku+<t', 'ben', yazi="HERİFİ DUVARA YAPIŞTIRMIŞ!", ek=kopek(420, 1440, 1.35), fx='unlem@bah', renk='#ff6a55'),
    S(26.1, 'koy', 'bah@830:it/soku+<td', 'ben', balon=('bah', "Gelme lan Miço! Gelme!"), ek=kopek(420, 1440, 1.35), shake=3),
    S(28.9, 'mor', 'bah@540:dusun/soku+t', 'ben', yazi="AKLINA \"SU\" GELDİ AMA…", fx='soru'),
    S(31.1, 'kirmizi', 'bah@540:iki_el/soku+t', 'bah', balon=('bah', "Testiyi doldururum kuyudan, boşaltırım kafana!"), prop='kuyu@170,1440; testi@900,1440,1.2', shake=4),
    S(34.6, 'koy', 'ben@290:isaret/kizgin+>; bah@790:dur/uzgun+<', 'ben', balon=('ben', "\"Su\" demedin!"), fx='ofke@ben'),
    S(36.8, 'koy', 'ben@290:iki_el/kizgin+>; bah@790:yuz/uzgun+<', 'ben', balon=('ben', "Niye gizli özne kullanıyorsun?!")),
    S(43.7, 'koy', '', 'ben', yazi="HAYVANA BİR DUR GELDİ", ek=kopek(480, 1440, 1.9), fx='soru@600,640'),
    S(45.6, 'koy', '', 'ben', yazi="TESTİ? KAFA? KUYU? SU DEMEDİ Kİ!", ek=kopek(480, 1440, 1.9), fx='soru@600,640', prop='testi@180,900,.9; kuyu@900,860,.6'),
]
kur('7587800042564554002', 48.6, KIS, SAH, ("Köpeği durduran tek kelime \"su\"ydu…", "BAHÇIVAN NE DEDİ BAK!"), "Köpeğin hangi kelimeden anlıyor?",
    dict(hesap='@o.anlatiyor', anlatan='Ata Demirer', izl='1,9 milyon', tur='Kendi evinden anı (köpek)', juri=[9, 10, 10, 10, 9, 9], kapak=24, serit='GİZLİ ÖZNEYLE KURTULMAK',
         ozet="Köpek \"su geliyor\" deyince duruyor. Bahçıvan sıkışınca \"testiyi kuyudan doldurup kafana boşaltırım\" diyor ama su kelimesini unutuyor.", etiket=['#atademirer', '#köpek', '#bahçıvan', '#komikanılar']),
    fix={'bahçı': 'bahçıvana', 'bana@5': '', 'E@13': 'Ee', 'deyiveririm': 'deyiveririm', 'desteği': 'testiyi', 'Boşacağım': 'Boşaltacağım', 'özne': 'özne', 'Destiği': 'Testiyi', 'Desti': 'Testi', 'ne@13': 'ne'})
