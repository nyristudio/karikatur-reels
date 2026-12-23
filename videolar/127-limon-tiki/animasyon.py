import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(stil='kivircik', ust='#e8b94a', kiyafet='kapusonlu', beden='iri'), hoca=dict(kiyafet='gomlek', ust='#a8c4d8', stil='tepekel', gozluk=True, sakal='biyik'), a=dict(stil='yan', ust='#4f9a6a'), b=dict(kadin=True, stil='atkuyrugu', ust='#c0567a'))
SAH = [
    S(0, 'sinif', 'ben@540:bel/sinsi', 'ben'),
    S(4.6, 'sinif', 'hoca@290:anlat/normal+>; ben@790:dur/sinsi+<', 'ben', balon=('hoca', "…mesela limon…")),
    S(8.3, 'sari', 'ben@540:yukari/soku+t', 'ben', prop='limon@850,760,1.3', yazi="\"ALALALALA!\"", shake=9, renk='#ffffff'),
    S(12.2, 'sinif', 'a@230:yuz/gulme; hoca@540:yukari/gulme; b@860:yuz/gulme', 'ben', yazi="SINIF YERLERDE!", shake=3),
    S(13.9, 'mutfak', 'ben@540:ic/normal', 'ben', prop='limon@640,840,.9', yazi="LİMONU ELMA GİBİ YERİM, TİKİM YOK"),
    S(16.8, 'sinif', 'hoca@290:isaret/gulme+>; ben@790:yukari/soku+<t', 'ben', balon=('hoca', "Limon! Limon! Limon!"), prop='limon@470,620,.7'),
    S(26.0, 'sinif', 'hoca@290:yuz/gulme+>; ben@790:iki_el/tiksin+<t', 'ben', yazi="YILAN DİYOR: TSSSS!", shake=4),
    S(30.9, 'sinif', 'ben@540:bel/gulme', 'ben', yazi="2 DERS KAYNADI!", fx='yildiz'),
    S(33.5, 'sinif', 'hoca@290:anlat/sinsi+>; ben@790:dur/yorgun+>', 'ben', yazi="BİR HAFTA SONRA…"),
    S(35.4, 'sinif', 'hoca@290:dusun/sinsi+>; ben@790:dur/normal+>', 'ben', balon=('hoca', "Limon…"), prop='limon@470,620,.6'),
    S(38.0, 'sinif', 'hoca@290:bagli/sinsi+>; ben@790:dusun/yorgun+>', 'ben', yazi="BENDEN SES YOK… UNUTMUŞUM!"),
    S(44.8, 'sinif', 'hoca@290:anlat/kizgin+>; ben@790:dur/yorgun+>', 'ben', balon=('hoca', "Yılan!")),
    S(46.8, 'sinif', 'hoca@290:isaret/kizgin+>; ben@790:yuz/soku+<', 'ben', balon=('hoca', "Utanmıyor musun yalan söylemeye?!"), fx='ofke@hoca'),
    S(49.7, 'kirmizi', 'ben@540:yuz/uzgun+d', 'ben', yazi="YERİN DİBİNDEYİM!", renk='#ffffff'),
]
KIS['ben']['ten'] = 'bugday'
kur('7577153679954922759', 51.9, KIS, SAH, ("Dersi kaynatmak için tik uydurdu…", "HOCA 1 HAFTA SONRA YAKALADI!"), "Dersi kaynatmak için ne yaptın?",
    dict(hesap='@swift.hoteltr', anlatan='Htalks', izl='730 bin', tur='Kendi dershane anısı', juri=[9, 9, 10, 9, 10, 10], kapak=9.4, serit='LİMON DEYİNCE DELİREN ÖĞRENCİ',
         ozet="Hoca \"limon\" deyince tikli gibi bağırıyor, sınıf yerlerde. Bir hafta sonra hoca yine \"limon\" diyor; o ise numarayı çoktan unutmuş.", etiket=['#dershane', '#öğretmen', '#okulanıları', '#komikanılar']),
    fix={'diye': 'diye', 'yat@13': '', 'yüzden': 'ki ben', 'söyleme': 'söylemeye', 'almışım': 'dalmışım', 'şeye@37': 'şeye'})
