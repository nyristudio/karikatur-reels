import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='yan', sakal='sakal', ust='#5b7f8f'), hanim=dict(kadin=True, stil='uzun', sac='#6b3a24', ust='#e07a9a', kiyafet='elbise'), b1=dict(stil='yan', sakal='top', ust='#5b7f8f'), b2=dict(stil='yan', sakal='pala', ust='#5b7f8f'), b3=dict(stil='yan', sakal='biyik', ust='#5b7f8f'), yok=dict(stil='yan', ust='#5b7f8f', beden='zayif'))
SAH = [
    S(0, 'banyo', 'ben@540:dusun/uzgun', 'ben'),
    S(4.0, 'banyo', 'ben@290:dua/uzgun+>; hanim@790:dur/mutlu+<', 'ben', balon=('ben', "Sakalsız da beni seversin, değil mi?"), fx='kalp@hanim'),
    S(8.4, 'banyo', 'ben@540:yuz/mutlu', 'ben', fx='kopuk@540,740', yazi="ONAY ALINDI, KÖPÜRT!"),
    S(12.4, 'banyo', 'ben@540:ic/soku', 'ben', yazi="EN SON LİSEDE KESMİŞTİM…"),
    S(15.4, 'banyo', 'b1@540:bel/sinsi', 'ben', yazi="FIRSAT BU FIRSAT: 1. STİL"),
    S(19.6, 'banyo', 'b1@290:dur/yorgun+>; hanim@790:yuz/gulme+<', 'ben', yazi="MADARA OLDUK!", fx='flas', shake=3),
    S(23.4, 'banyo', 'b2@290:selam/sinsi+>; hanim@790:yukari/gulme+<', 'ben', yazi="2. STİL: YAŞLI ROCKÇI AMCA", fx=['nota@b2', 'flas']),
    S(30.7, 'banyo', 'b3@290:bagli/kizgin+>; hanim@790:yuz/gulme+<', 'ben', yazi="3. STİL: SİYASİ GÖRÜŞLÜ BIYIK", fx='flas'),
    S(35.8, 'banyo', 'b3@540:ic/uzgun', 'ben', fx='kopuk@540,740', yazi="VE TAMAMEN VEDA…"),
    S(42.4, 'kirmizi', 'yok@540:yuz/soku', 'ben', yazi="BU KİM?!", renk='#ffffff', fx=['flas', 'soru'], shake=6),
    S(43.7, 'banyo', 'yok@290:dua/uzgun+>; hanim@790:sus/soku+<', 'ben', yazi="EN AZINDAN BENİ SEVEN BİR HANIM VAR…"),
    S(46.9, 'banyo', 'yok@290:dur/yorgun+>; hanim@820:dur/soku+>y', 'ben', yazi="(ÖYLE DÜŞÜNMEK LAZIM)"),
]
kur('7592635354428099858', 48.3, KIS, SAH, ("Askerlik için sakalını kesti…", "AYNADAKİ KİM?!"), "Eşin sakalını kesse tanır mısın?",
    dict(hesap='@midoburak', anlatan='Mido Burak', izl='4,7 milyon', tur='Kendi günlük hayatı (erkeklerin hâli)', juri=[9, 9, 9, 10, 10, 10], kapak=43, serit='SAKALA VEDA',
         ozet="Eşinden onay alıp sakalı köpürtüyor, keserken bıyık stillerini deniyor. Son kıl da gidince aynadaki adamı tanıyamıyor.", etiket=['#sakal', '#askerlik', '#karıkoca', '#komikanılar']))
