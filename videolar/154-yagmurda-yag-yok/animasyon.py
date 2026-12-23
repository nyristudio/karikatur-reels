import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='dik', sakal='kirli', ust='#5a6fd0', kiyafet='kapusonlu', beden='sisman', bas='kulaklik', baskol='#2b2b33'), oglan=dict(stil='dik', sakal='kirli', ust='#5a6fd0', kiyafet='tisort', beden='sisman'), kiz=dict(kadin=True, stil='uzun', sac='#8a4a2a', ust='#7ac9a4', kiyafet='elbise', beden='zayif'), anne=dict(kadin=True, bas='basortu', baskol='#c0567a', ust='#6a4a7a', kiyafet='hirka', beden='sisman'))
def p_kabak(c, t): fl(c, lambda: ell(c, 0, -20, 170, 34), '#f2efe6'); [kutu(c, -130 + k * 66, -92, 58, 66, '#f0861f', 12) for k in range(4)]; [fl(c, lambda k=k: ell(c, -100 + k * 66, -96, 22, 12), '#fffaf0', iw=4) for k in range(4)]
def p_borek(c, t): kutu(c, -180, -30, 360, 34, '#9aa4aa', 10); [kutu(c, -160 + k * 82, -86, 74, 58, '#e0a84a', 14) for k in range(4)]
P.update(kabak=p_kabak, borek=p_borek)
SAH = [
    S(0, 'studyo', 'ben@540:anlat/normal', 'ben', prop='mikrofon@860,1430,.8'),
    S(1.6, 'salon', 'kiz@290:dusun/uzgun+>; ben@790:dur/sinsi+<', 'ben', yazi="KIZ BUNLARI YEMİYOR, BİLİYORUM"),
    S(6.2, 'mutfak', 'anne@540:bel/mutlu', 'ben', prop='yemek@880,1440,1.0', yazi="ANNEM: SAĞLIKSIZ YEMEK PROFESÖRÜ", fx='yildiz'),
    S(11.0, 'sari', 'oglan@540:bel/sinsi', 'ben', yazi="VE ONUN ŞAHESERİ: BEN!", renk='#ffffff', fx='yildiz'),
    S(14.7, 'mutfak', 'anne@290:tut/mutlu+>; ben@790:yuz/soku+<', 'ben', prop='borek@290,1070,.7', yazi="BÖREK PATLATIR… TATLI PATLATIR… İFLAS!", fx='unlem@ben'),
    S(26.2, 'mutfak', 'ben@290:anlat/normal+>; anne@790:dur/mutlu+<', 'ben', balon=('ben', "Anne, Yağmur yağ, şeker, un yiyemiyor.")),
    S(30.6, 'mutfak', 'ben@290:dur/soku+>; anne@790:yuz/soku+<', 'ben', balon=('anne', "Aa! Bir hastalığı mı var?!"), fx=['flas', 'unlem@anne']),
    S(35.0, 'mutfak', 'ben@290:iki_el/yorgun+>; anne@790:bagli/kizgin+<', 'ben', balon=('anne', "Nasıl sağlıksız ya?!")),
    S(40.2, 'kirmizi', 'anne@540:yukari/mutlu', 'ben', prop='borek@860,1440,1.0', yazi="TATLI: KAN YAPAR, CAN YAPAR!", renk='#ffffff', fx='kalp'),
    S(44.5, 'mavi', 'kiz@290:dur/normal; oglan@790:bel/mutlu', 'ben', yazi="ZAYIF = SAĞLIKLI? KAFAYA OTURMADI!", renk='#ffffff', fx='soru'),
    S(53.6, 'mor', 'anne@540:dusun/sinsi', 'ben', yazi="\"YAĞMUR'DA YAĞ YOK… SIKINTILI!\"", fx='soru'),
    S(58.5, 'sari', 'oglan@290:bel/gulme; anne@790:isaret_sol/mutlu+<', 'ben', balon=('anne', "Benim oğlan topaç gibi. Demek ki iyi!"), fx='yildiz@oglan'),
    S(62.1, 'kirmizi', 'oglan@540:yumruk/sinsi', 'ben', yazi="1 SENELİK KITLIĞA HAZIR!", renk='#ffffff'),
    S(71.9, 'mavi', 'kiz@290:dur/uzgun+t; oglan@790:yumruk/mutlu', 'ben', yazi="KITLIĞI KALDIRIR MI? KALDIRAMAZ!", renk='#ffffff', fx='soru@kiz'),
    S(76.8, 'mutfak', 'ben@290:dua/normal+>; anne@790:selam/mutlu+<', 'ben', balon=('ben', "Anne, sebze yaparsan daha iyi olur.")),
    S(81.3, 'salon', 'ben@540:tut/normal', 'ben', prop='cay@540,1050,.8'),
    S(82.7, 'mutfak', 'anne@290:bel/mutlu+>; ben@790:yuz/soku+<', 'ben', prop='kabak@540,1440,1.3', yazi="KABAK TATLISI!", fx=['flas', 'unlem@ben'], shake=3),
    S(85.9, 'mutfak', 'anne@290:iki_el/mutlu+>; ben@790:yuz/agla+<', 'ben', prop='kabak@540,1440,1.3', balon=('anne', "Oğlum, Allah'ın sebzesi işte!"), fx='kalp@anne'),
]
kur('7644322112429247751', 91.4, KIS, SAH, ("Annesine \"sebze yap\" dedi…", "SOFRAYA NE GELDİ?!"), "Annenin \"sağlıklı\" dediği yemek ne?",
    dict(hesap='@swift.hoteltr', anlatan='Htalks', izl='608 bin', tur='Kendi anısı (anne)', juri=[9, 9, 10, 9, 10, 10], kapak=84, serit='ANNE USULÜ SAĞLIK',
         ozet="Kız arkadaşı yağ, şeker, un yemiyor. Anne \"hastalığı mı var\" diye panikliyor, sebze istenince de tatlı yapıyor.", etiket=['#htalks', '#annem', '#gelinkaynana', '#komikanılar']),
    fix={'Anneme': 'Annemlere', 'gelecek@0': 'gelip', 'sağlıksız@7': 'sağlıksız', 'şahesi': 'şaheseriyim', 'eriyim': '', 'yağmur@28': 'Yağmur', 'şeker@28': 'yağ, şeker', 'sağlıksızdırı': 'sağlıksızdır, onu', 'yağmur@54': 'Yağmur', 'yağmurda': "Yağmur'da", 'yağmur@56': 'Yağmur', 'yağmur@75': 'Yağmur', 'Tebze': 'Sebze', 'tatlısın': 'tatlısı', 'kaba@87': 'kabağın', 'annesi@87': 'nesi', 'sebzisi': 'sebzesi', 'biz': 'biz'}, kes='oto')
