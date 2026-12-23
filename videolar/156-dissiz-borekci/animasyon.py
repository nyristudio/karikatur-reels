import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='yan', sakal='sakal', ust='#5a6fd0', kiyafet='kapusonlu', ten='bugday'), ali=dict(stil='tepekel', sakal='biyik', ust='#f2efe6', kiyafet='gomlek', bas='sef', yasli=True, ten='esmer'), sam=dict(stil='dik', sakal='kirli', ust='#c0392b', kiyafet='gomlek', beden='iri'))
def agiz(x, y, k=1.0):
    def f(c, t, d): a = abs(math.sin(t * 9)); c.save(); c.translate(x, y); c.scale(k, k); fl(c, lambda: ell(c, 0, 0, 150, 60 + 60 * a), '#5a1420'); fl(c, lambda: ell(c, 0, 34 + 30 * a, 86, 26 + 12 * a), '#e0697a', iw=4); [fl(c, lambda q=q: ell(c, q, -40 - 40 * a, 24, 14), '#f0a0a8', iw=4) for q in (-60, 0, 60)]; c.restore()
    return f
def p_borek(c, t): kutu(c, -180, -30, 360, 34, '#9aa4aa', 10); [kutu(c, -160 + k * 82, -86, 74, 58, '#e0a84a', 14) for k in range(4)]
P['borek'] = p_borek
DK = lambda c: m_dukkan(c, "BÖREKÇİ")
SAH = [
    S(0, DK, 'ali@540:bel/normal', 'ben', prop='borek@860,1440,1.0'),
    S(12.9, 'kirmizi', 'ali@540:yuz/agla', 'ben', yazi="BÜTÜN DİŞLERİNİ ÇEKTİRDİ!", renk='#ffffff', fx='yildiz'),
    S(19.6, DK, 'ali@540:yuz/uzgun', 'ben', yazi="AĞZININ İÇİ KOMPLE YARA", fx='yildiz@ali'),
    S(25.8, DK, 'sam@290:isaret/kizgin+>; ali@790:dur/uzgun+<', 'ben', prop='borek@540,1440,1.0', yazi="PATRON BÖREKÇİLERE CAZLADI!", fx='ofke@sam'),
    S(33.5, DK, 'sam@290:bel/kizgin+>; ali@790:yuz/agla+<', 'ben', yazi="ALİ ABİ DE ARADA KAYNADI"),
    S(41.6, 'mutfak', 'ben@290:tut/normal+>; ali@790:dusun/uzgun+<', 'ben', prop='cay@290,1050,.7', balon=('ben', "Ali abi ne oldu, hayırdır?")),
    S(50.3, 'mutfak', 'ali@290:anlat/uzgun+>; ben@790:sus/gulme+<', 'ben', yazi="GÜLMEMEK İÇİN KENDİMİ SIKIYORUM"),
    S(58.9, 'mor', 'ali@540:iki_el/uzgun', 'ali', yazi="ALTYAZI BİLE ANLAMADI", fx='soru', renk='#ffd23f'),
    S(66.0, 'kirmizi', '', 'ali', ek=agiz(540, 900, 2.0), yazi="DİŞSİZ ANLATIM: CANLI YAYIN", renk='#ffffff'),
    S(73.0, 'mutfak', 'ali@290:iki_el/kizgin+>; ben@790:yuz/gulme+<t', 'ali', yazi="(BÖREK DİYOR GALİBA)", fx='soru@ben'),
    S(85.4, 'mutfak', 'ali@290:isaret/kizgin+>; ben@790:sus/gulme+<t', 'ali', yazi="KİMSE BENİ ANLAMIYOR DİYOR!", fx='ofke@ali'),
    S(93.2, 'sari', 'ben@540:yukari/gulme+t', 'ali', yazi="BEN KOPTUM!", renk='#ffffff', fx='yildiz', shake=4),
    S(97.7, 'mutfak', 'ali@290:bel/kizgin+>; ben@790:yuz/gulme+<t', 'ali', balon=('ali', "Niye gülüyorsun ya? Çok mu komik?"), fx='ofke@ali'),
]
kur('7615326728184925447', 104.4, KIS, SAH, ("Dişlerini çektirdi, işe geldi…", "DERDİNİ KİMSE ANLAMADI!"), "Hiç gülmemen gereken yerde koptun mu?",
    dict(hesap='@gungorcebeci', anlatan='Güngör Cebeci', izl='169 bin', tur='Kendi iş yeri anısı', juri=[8, 9, 10, 10, 9, 10], kapak=94, serit='GÜLMEMEK İMKÂNSIZ',
         ozet="Bütün dişlerini çektiren börekçi patrondan azar yemiş, derdini anlatıyor. Karşısındaki gülmemek için kendini zor tutuyor.", etiket=['#güngörcebeci', '#börekçi', '#dişçi', '#komikanılar']),
    fix={'LİVAP': '', 'dükkanda': 'dükkânda', 'Hükarlı': 'Efkârlı', 'hükarlı': 'efkârlı', 'Samet': 'Samet', 'duruyor@58': 'duruyorum', 'gelmemiş@32': 'gelmemiş', 'anne@98': 'bu', 'SIL': [(58.7, 97.6)]}, kes='oto:6.8-28.2,33.5-55,56.6-68,73-104.4')
