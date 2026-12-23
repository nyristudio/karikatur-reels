import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(kadin=True, stil='atkuyrugu', sac='#5a3424', ust='#3f6f9f', kiyafet='kapusonlu'), a=dict(kadin=True, stil='bob', sac='#23232b', ust='#5a2f6a'), b=dict(kadin=True, stil='uzun', sac='#8a2a2a', ust='#33333f', kiyafet='mont'), mudur=dict(kiyafet='takim', ust='#5a5a4a', stil='tepekel', gozluk=True, sakal='biyik'), anne=dict(kadin=True, stil='topuz', sac='#4a2a1a', ust='#a8442f', kiyafet='hirka'))
SAH = [
    S(0, 'sinif', 'ben@540:iki_el/gulme', 'ben'),
    S(3.8, 'sinif', 'ben@540:yuz/soku', 'ben', yazi="10. GÜN: OKULDAN ATILDIM!", renk='#ff6a55', fx='unlem'),
    S(6.0, 'sokak', 'a@200:bel/sinsi; ben@540:dur/mutlu; b@880:bagli/kizgin', 'ben', yazi="YENİ ARKADAŞLARIM… MEĞER BELALIYMIŞ"),
    S(15.0, 'sokak', 'ben@300:dur/sinsi+>y; a@760:dur/gulme+>y', 'ben', yazi="OKULDAN KAÇIŞ!", fx='hiz'),
    S(19.0, 'sokak', 'mudur@290:isaret/kizgin+>; ben@790:yuz/soku+<', 'ben', balon=('mudur', "Ne yapıyorsunuz burada? Yürü, dön!"), fx='unlem@ben'),
    S(22.5, 'sokak', 'ben@300:selam/mutlu+>; mudur@790:dur/kizgin', 'ben', balon=('ben', "Tamam, dönüyorum!")),
    S(23.9, 'sokak', 'ben@560:dur/sinsi+<y', 'ben', prop='otomobil_siyah@850,1460,.9', yazi="O DÖNDÜ, BEN GERİ KAÇTIM"),
    S(27.3, 'sokak', 'ben@540:telefon/sinsi', 'ben', balon=('ben', "Anne kapat, dersteyim!")),
    S(29.4, 'ofis', 'anne@290:telefon/kizgin+>; mudur@790:bagli/kizgin+<', 'ben', balon=('anne', "Ben okuldayım, müdürün yanında!"), fx='ofke@anne'),
    S(32.5, 'sokak', 'ben@540:telefon/soku+td', 'ben', yazi="3 BUÇUK ATA ATA GİTTİM"),
    S(34.3, 'ofis', 'ben@540:tut/agla', 'ben', prop='kagit@540,1010,1.2', yazi="TASDİKNAME ELİMDE"),
    S(38.0, 'ofis', 'anne@290:isaret/sinsi+>; mudur@790:dur/soku+<', 'ben', yazi="MEĞER MÜDÜRDEN ANNEM İSTEMİŞ!", renk='#ff6a55', fx=['flas', 'unlem@mudur']),
    S(43.3, 'lokanta', 'ben@540:tut/yorgun', 'ben', prop='tepsi@540,1010,1.1', yazi="1 YIL ÇALIŞTIM"),
    S(49.0, 'sinif', 'anne@290:bel/sinsi+>; ben@790:selam/uzgun+<', 'ben', yazi="ANNENİN DİSİPLİNİ"),
]
kur('7676942035651185941', 53.2, KIS, SAH, ("Liseden 10. gün atıldı…", "ATTIRAN ANNESİYMİŞ!"), "Annen en ağır ne ceza verdi?",
    dict(hesap='@ikonvidyo', anlatan='Biran Damla Yılmaz', izl='208 bin (iki kopya)', tur='Kendi anısı (anne)', juri=[9, 9, 10, 9, 10, 9], kapak=39.5, serit='ANNE DİSİPLİNİ',
         ozet="Okuldan kaçarken müdüre yakalanıyor, annesine \"dersteyim\" diyor; anne ise müdürün odasında. Tasdikname de annenin fikriymiş.", etiket=['#annem', '#lise', '#okulanıları', '#komikanılar']),
    fix={'yediğin': 'yediğin', 'minliymiş': 'minnoş değilmiş', 'kaçıncıya': 'kaçıncı', 'biri': 'biri', 'tersteyim': 'dersteyim', 'atalata': 'ata ata', 'yazılım': 'yüzünden', 'Anneye': 'Anneme', 'annenindeki': 'annendeki', 'ben@51': 'bak', 'okulda@36': 'okuldan'})
