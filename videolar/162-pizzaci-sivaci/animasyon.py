import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='yan', sakal='sakal', ust='#5a6fd0', kiyafet='kapusonlu'), kom=dict(kiyafet='asker', ust='#7a8552', alt='#5f6a40', stil='asker', sakal='pala', bas='kep', baskol='#5a6a3f', beden='iri', yasli=True, ten='esmer'), as1=dict(kiyafet='asker', ust='#7a8552', alt='#5f6a40', stil='asker'), as2=dict(kiyafet='asker', ust='#7a8552', alt='#5f6a40', stil='asker', gozluk=True, ten='acik'), as3=dict(kiyafet='asker', ust='#7a8552', alt='#5f6a40', stil='asker', beden='sisman', ten='esmer'), oym=dict(kiyafet='asker', ust='#7a8552', alt='#5f6a40', stil='asker', beden='zayif', ten='koyu'), piz=dict(kiyafet='asker', ust='#7a8552', alt='#5f6a40', stil='asker', beden='zayif', ten='acik', sac='#a8642a'), uzm=dict(kiyafet='asker', ust='#7a8552', alt='#5f6a40', stil='asker', sakal='biyik', bas='kep', baskol='#5a6a3f'))
def p_pizza(c, t): fl(c, lambda: ell(c, 0, -60, 130, 130), '#d99a4a'); fl(c, lambda: ell(c, 0, -60, 106, 106), '#f0c44a', iw=4); [fl(c, lambda x=x, y=y: ell(c, x, y - 60, 22, 22), '#d0402a', iw=4) for x, y in ((-50, -30), (30, -56), (50, 26), (-20, 40))]
def p_mala(c, t): c.rotate(-.3 + .1 * math.sin(t * 7)); fl(c, lambda: poly(c, [(-80, -60), (80, -60), (0, 60)]), '#b9c2c9'); kutu(c, -14, -160, 28, 100, '#8a5a34', 10)
def p_kulube(c, t): kutu(c, -160, -260, 320, 260, '#c98a6a', 6); [cizgi(c, [(-156, -60 - k * 50), (156, -60 - k * 50)], 4, '#a86a4a') for k in range(4)]; fl(c, lambda: poly(c, [(-200, -250), (200, -250), (0, -380)]), '#8a4a3a'); kutu(c, -46, -150, 92, 150, '#5a3a2a', 4)
P.update(pizza=p_pizza, mala=p_mala, kulube=p_kulube)
SAH = [
    S(0, 'kisla', 'as1@240:dur/normal; as2@540:dur/normal; as3@850:dur/normal', 'ben', prop='bavul@540,1440,.7'),
    S(9.7, 'kisla', 'kom@290:bagli/kizgin+>; as1@790:dur/soku+<', 'ben', yazi="TABURA BİR ELEKTRİKÇİ LAZIM!"),
    S(23.0, 'kisla', 'kom@290:isaret/kizgin+>; as1@790:selam/normal+<', 'ben', balon=('as1', "Aşçıyım komutanım!")),
    S(25.9, 'kisla', 'kom@290:isaret/kizgin+>; as2@790:selam/normal+<', 'ben', balon=('as2', "Garsonum komutanım!")),
    S(28.3, 'kisla', 'kom@290:isaret/kizgin+>; as3@790:selam/normal+<', 'ben', balon=('as3', "Konfeksiyoncuyum komutanım!")),
    S(34.4, 'mavi', 'as1@240:selam/mutlu; as2@540:selam/mutlu; as3@850:selam/mutlu', 'ben', yazi="BERBER, BERBER, BERBER… ZİBİL GİBİ!", renk='#ffffff'),
    S(39.7, 'kisla', 'kom@540:yuz/yorgun', 'ben', yazi="BAŞKA MESLEĞİ OLAN YOK MU YA?!", fx='ofke'),
    S(49.9, 'kisla', 'oym@540:dur_sag/mutlu', 'ben', yazi="ARKADAN BİR EL KALKTI!", fx='yildiz'),
    S(53.7, 'kisla', 'kom@290:dur/mutlu+>; oym@790:selam/mutlu+<', 'ben', balon=('oym', "Oymacıyım komutanım!"), fx='unlem@kom'),
    S(57.6, 'kirmizi', 'kom@540:yumruk/kizgin', 'ben', yazi="\"TÜMENİN HEPSİ ZATEN OYMACI!\"", renk='#ffffff', fx=['flas', 'ofke'], shake=4),
    S(63.0, 'kisla', 'kom@290:iki_el/kizgin+>; oym@790:dur/uzgun+<', 'ben', balon=('kom', "Bize elektrikçi lazım!")),
    S(75.0, 'studyo', 'ben@540:anlat/mutlu', 'ben', yazi="BİZDE DE 2003, BİLECİK SÖĞÜT…"),
    S(82.3, 'kisla', 'uzm@290:anlat/normal+>; piz@790:dur/normal+<', 'ben', prop='kulube@540,1400,.6', balon=('uzm', "Kulübe sıvanacak, sıvacı var mı?")),
    S(93.0, 'kisla', 'as1@240:dur/normal+<; as2@540:dusun/normal+>; as3@850:dur/kapali', 'ben', yazi="300 KİŞİ… ÇIT YOK!", fx='soru@as2'),
    S(99.8, 'kisla', 'uzm@540:iki_el/kizgin', 'ben', yazi="ELİ TUTAN BİRİ OLSUN YETER!", fx='ofke'),
    S(111.4, 'kisla', 'uzm@290:isaret/kizgin+>; piz@790:dur/soku+<', 'ben', balon=('uzm', "Sen kalk bakayım, necisin?"), fx='unlem@piz'),
    S(115.0, 'kisla', 'uzm@290:dur/normal+>; piz@790:tut/mutlu+<', 'ben', prop='pizza@790,1130,.8', balon=('piz', "Pizzacıyım!")),
    S(116.3, 'sari', 'uzm@290:yukari/mutlu+>; piz@790:yuz/soku+<', 'ben', prop='mala@540,1200,1.2', yazi="\"HA, SIVACI!\"", renk='#ffffff', fx='flas', shake=4),
    S(118.6, 'kisla', 'uzm@290:it/mutlu+>y; piz@700:tut/agla+y', 'ben', prop='mala@700,1100,.8; kulube@960,1420,.6', yazi="ALDI GÖTÜRDÜ!"),
]
kur('7657101251288583431', 120.5, KIS, SAH, ("Komutan \"sıvacı var mı\" dedi…", "PİZZACIYI ALIP GÖTÜRDÜ!"), "Askerde sana hangi iş düştü?",
    dict(hesap='@gungorcebeci', anlatan='Güngör Cebeci', izl='140 bin', tur='Askerlik anısı', juri=[9, 9, 10, 10, 10, 10], kapak=116.8, serit='PİZZACI MI, SIVACI MI?',
         ozet="Komutan elektrikçi arıyor, oymacı çıkıyor. Sıvacı arayan uzman çavuş ise \"pizzacıyım\" diyeni yanlış duyuyor.", etiket=['#askerlikanısı', '#güngörcebeci', '#asker', '#komikanılar']),
    fix={'Aççıyım': 'Aşçıyım', 'karsonum': 'garsonum', 'Şehir': 'Bir', 'seçimine': 'seçimine', 'zibilden': 'zibil gibi', 'bu@42': 'bu', 'gudumun': 'g**ümün', 'Oğlanın': 'Oğlanın', 'bir@50': 'biri', 'bakın': 'bakayım', 'onun@59': 'oğlum', 'zıvacı': 'sıvacı', 'pizzaca': '', 'pizzacım': 'pizzacıyım', 'adamlar': 'adamsınız', 'çocuğun': 'Çocuğun', 'Yeminden': 'Yeminden'},
    kes='oto:0-65.5,74.9-120.5')
