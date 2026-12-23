import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(stil='dik', sac='#e8c84a', ust='#e0466a', kiyafet='gomlek', ten='acik'), hans=dict(stil='yan', sac='#d9b04a', ust='#5a7a5a', kiyafet='hirka', ten='acik', gozluk=True, beden='zayif'), helga=dict(kadin=True, stil='topuz', sac='#e0c060', ust='#5a7aa8', kiyafet='gomlek', ten='acik'), polis=dict(bas='polis', baskol='#3a5a3a', kiyafet='polis', ust='#3a5a3a', ten='acik', sac='#d9b04a', stil='kisa', sakal='biyik'), kom=dict(kadin=True, yasli=True, bas='basortu', baskol='#c0567a', kiyafet='hirka', ust='#6a4a7a'))
SAH = [
    S(0, 'salon', 'ben@540:iki_el/uzgun', 'ben'),
    S(2.6, 'salon_gece', 'ben@540:telefon/uzgun', 'ben', yazi="AKŞAM 7'DEN SONRA ARAMAK YASAK!", renk='#ff6a55'),
    S(7.0, 'salon', 'ben@290:dur/mutlu+>; kom@790:tut/gulme+<', 'ben', prop='cay@790,1040,.9', balon=('ben', "Çek pijamanı, gel, kahve yapalım!")),
    S(12.3, 'salon', 'ben@290:sus/sinsi+>; kom@790:yuz/soku+<', 'ben', balon=('ben', "Anlat, kim kimle ne yapmış?")),
    S(14.3, 'mavi', 'ben@540:dur/uzgun', 'ben', yazi="O DA YOK!", renk='#ffffff'),
    S(15.1, 'ofis', 'hans@540:telefon/normal', 'ben', balon=('hans', "Kaç köfte, kaç patates yersin?")),
    S(19.4, 'salon', 'ben@540:telefon/soku', 'ben', yazi="BEN Mİ YANLIŞ ANLIYORUM?!", fx='soru'),
    S(22.8, 'lokanta', 'hans@230:tut/gulme; ben@540:bel/yorgun; helga@870:tut/gulme', 'ben', prop='yemek@230,1060,.8; yemek@870,1060,.8', yazi="SENDEYSE ETLERİ LÜPLETİYORLAR!"),
    S(28.4, 'salon', 'hans@290:ic/mutlu; helga@790:dua/gulme', 'ben', prop='cay@380,810,.7', yazi="\"TÜRKİŞ KAFE… DELİŞIS!\"", fx='yildiz@helga'),
    S(30.8, 'salon', 'ben@290:tut/kizgin+>; hans@790:ic/gulme', 'ben', yazi="SANA GELİNCE ÜÇ KAŞIK KAHVE!"),
    S(34.0, 'kirmizi', 'ben@540:bagli/kizgin', 'ben', yazi="ASLA VE KATLA ÖZLEMİYORUM!", renk='#ffffff'),
    S(36.2, 'havaalani', 'polis@290:tut/normal+>; ben@790:dur/mutlu+<', 'ben', prop='kagit@290,1060,.8; bavul@960,1440,.9', balon=('polis', "Dönerseniz oturumunuz yanacak!")),
    S(44.1, 'havaalani', 'polis@290:dur/soku+>; ben@790:yukari/gulme+<', 'ben', prop='bavul@960,1440,.9', yazi="\"YANSIN CANIM, AL!\"", fx=['yildiz@ben', 'unlem@polis'], renk='#ffd23f'),
]
kur('7519241518150946056', 50.4, KIS, SAH, ("Almanya'da yemeğe çağırdılar…", "\"KAÇ KÖFTE YERSİN?\""), "Misafire \"kaç köfte yersin\" denir mi?",
    dict(hesap='@komeditcom', anlatan='Kuşum Aydın', izl='779 bin', tur='Kendi gurbet anısı', juri=[10, 9, 9, 9, 10, 9], kapak=17.5, serit='GURBETTE MİSAFİRLİK',
         ozet="Akşam 7'den sonra telefon yok, dedikodu yok, köfte sayıyla. Dönerken görevli \"oturumunuz yanar\" deyince verdiği cevap efsane.", etiket=['#almanya', '#gurbet', '#misafirlik', '#komikanılar']),
    fix={'pijamaları': 'pijamanı', 'geldiğime': 'geldi mi', 'TÜRKİŞ': 'Türkiş', 'ÇÜFÜ': 'kafe', 'DELİŞÜZ': 'delişıs', 'İngilizceye': 'İngilizceye', 'canımı': 'canım', 'dedikodu@7': 'dedikoduya'})
