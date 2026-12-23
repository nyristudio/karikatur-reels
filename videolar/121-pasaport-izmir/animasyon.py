import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(stil='kisa', ust='#e8b94a', ten='esmer', kiyafet='cizgili'), mah=dict(stil='yan', sakal='sakal', ust='#4f7a5a', kiyafet='mont', ten='esmer'), memur=dict(kiyafet='gomlek', ust='#a8c4d8', stil='tepekel', yasli=True, gozluk=True, sakal='biyik'), amir=dict(kiyafet='takim', ust='#33415c', stil='yan', sakal='biyik', beden='iri'))
SAH = [
    S(0, 'sokak', 'ben@300:anlat/mutlu+>; mah@790:dur/sinsi+<', 'ben'),
    S(3.1, 'sokak', 'ben@300:dur/mutlu+>; mah@790:anlat/sinsi+<', 'ben', balon=('mah', "Uçakla gideceğiz. Git, pasaport çıkar!")),
    S(8.4, 'sokak', 'ben@300:iki_el/normal+>; mah@790:isaret/sinsi+<', 'ben', balon=('mah', "Emniyetten veriyorlar!")),
    S(13.2, 'mor', 'mah@540:dusun/gulme', 'ben', yazi="BİRBİRLERİNİ DE TROLLÜYORLAR"),
    S(15.4, 'sokak', 'ben@300:dusun/normal+>; mah@790:selam/gulme+<', 'ben', balon=('ben', "Her emniyet çıkarıyor mu?"), fx='soru@ben'),
    S(19.0, 'sokak', 'ben@300:iki_el/normal+>; mah@790:yuz/gulme+<', 'ben', yazi="ADAM CİDDİ CİDDİ ARAŞTIRIYOR"),
    S(21.8, EMN := (lambda c: m_ofis(c, "EMNİYET MÜDÜRLÜĞÜ")), 'ben@290:anlat/mutlu+>; memur@790:tut/normal+<', 'ben', balon=('ben', "Ben İzmir'e gideceğim!"), prop='masa_uzun@800,1130,.62'),
    S(25.1, EMN, 'ben@290:dur/mutlu+>; memur@790:dusun/soku+<', 'ben', yazi="\"BURAYA NİYE GELDİN Kİ?\"", fx='soru@memur', prop='masa_uzun@800,1130,.62'),
    S(28.2, EMN, 'ben@290:isaret/normal+>; memur@790:dur/soku+<', 'ben', balon=('ben', "Pasaport lazım!"), prop='masa_uzun@800,1130,.62'),
    S(30.3, EMN, 'ben@200:dur/soku+>; memur@540:yuz/gulme+<; amir@880:dur/normal+<', 'ben', yazi="\"AMİRİM GELSENE!\"", shake=3),
    S(33.5, EMN, 'ben@290:anlat/normal+>; amir@790:bel/soku+<', 'ben', balon=('ben', "İzmir için pasaport…")),
    S(36.0, EMN, 'ben@200:dur/uzgun; memur@540:yukari/gulme; amir@880:yuz/gulme', 'ben', yazi="SIRAYLA GELİP GÜLDÜLER!", shake=4),
]
kur('7605910590137093394', 38.6, KIS, SAH, ("İzmir'e uçakla gidecekti…", "PASAPORT ALMAYA GİTTİ!"), "Seni kim böyle trollemişti?",
    dict(hesap='@o.anlatiyor', anlatan='Mehmet Kahraman', izl='635 bin', tur='Kendi anısı (arkadaş şakası)', juri=[10, 9, 10, 10, 10, 9], kapak=31.5, serit='EMNİYETTE KAHKAHA TUFANI',
         ozet="18 yaşında, ilk kez uçağa binecek. Arkadaşı \"git emniyetten pasaport çıkar\" diyor; o da gidiyor. İzmir için.", etiket=['#pasaport', '#izmir', '#arkadaş', '#komikanılar']),
    fix={'Masum': 'Mahsun', 'Mahan': 'abi', 'evlilerini': 'birbirlerini', 'giyesene': 'gelsene', 'Kahka': 'Kahkaha', 'kahka': 'kahkaha', 'Eee': '', 'inanalım': ''})
