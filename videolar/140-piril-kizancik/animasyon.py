import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(kiyafet='takim', ust='#5a5a4a', stil='kisa', yasli=True, sakal='biyik', kravat='#7a2f3a'), usta=dict(kiyafet='onluk', ust='#4f7a5a', stil='kisa', sakal='pala', beden='sisman', bas='kasket', baskol='#6a5a44', ten='kizarik'), genc=dict(kiyafet='gomlek', ust='#f2efe6', stil='kivircik', sakal='biyik'))
SAH = [
    S(0, 'lokanta', 'ben@540:dur/mutlu+y', 'ben'),
    S(4.0, 'lokanta', 'ben@290:tut/normal; usta@820,1380,.85:dusun/soku+<', 'ben', prop='yemek@290,1060,.9', yazi="USTA UZAKTAN BANA BAKIYOR…"),
    S(8.7, 'lokanta', 'ben@290:dur/soku+>; usta@790:bagli/normal+<', 'ben', balon=('ben', "Ne bakıyorsun be ya?"), fx='soru@ben'),
    S(12.2, 'lokanta', 'ben@290:selam/mutlu+>; usta@790:isaret_sol/soku+<', 'ben', balon=('usta', "Sen Ahmet Özhan değil misin be ya?!")),
    S(14.4, 'lokanta', 'ben@290:dur/soku+>; usta@790:iki_el/uzgun+<', 'ben', balon=('usta', "Ne hâle gelmişsin sen be ya!"), fx='unlem@ben'),
    S(18.0, 'kirmizi', 'usta@540:yuz/uzgun', 'ben', yazi="\"PÖRSÜMÜŞSÜN SEN BE YA!\"", renk='#ffffff', fx='flas', shake=3),
    S(20.8, 'lokanta', 'ben@290:iki_el/kizgin+>; usta@790:bel/normal+<', 'ben', balon=('ben', "Nereden çıkardın onu?!")),
    S(23.1, 'sari', 'genc@540:selam/mutlu', 'ben', yazi="\"FİLMDE PIR PIR KIZANCIKTIN!\"", fx='yildiz', renk='#ffffff'),
    S(26.4, 'lokanta', 'ben@290:yuz/uzgun+>; usta@790:iki_el/uzgun+<', 'ben', yazi="NE HÂLE GELMİŞSİN…"),
    S(28.2, 'salon', 'usta@290:isaret/mutlu+>', 'ben', prop='tv@790,1440,1.5', yazi="30 YIL ÖNCEKİ FİLMİ DÜN İZLEMİŞ!", renk='#ff6a55'),
]
kur('7651998247791217941', 31.3, KIS, SAH, ("Lokantacı ünlüyü tanıdı…", "\"PÖRSÜMÜŞSÜN SEN BE YA!\""), "Trakyalılar, hepiniz bu kadar dürüst müsünüz?",
    dict(hesap='@ikonvidyo', anlatan='Ahmet Özhan', izl='13 bin', tur='Kendi anısı (Trakya)', juri=[10, 9, 10, 9, 9, 10], kapak=19, serit='TRAKYALI DÜRÜSTLÜĞÜ',
         ozet="Saray'da lokantaya giriyor, usta uzun uzun bakıyor. Dün akşam 30 yıl önceki filmini izlemiş; gördüğüne inanamıyor.", etiket=['#ahmetözhan', '#trakya', '#lokanta', '#komikanılar']),
    fix={'lokanta@6': 'lokantacı', 'söyle': 'şöyle', 'meğer': 'be ya', 'Oğuzhan': 'Özhan', 'Veya': 'Be ya', 'gittin@23': 'dün', 'filmini': 'filmini', 'seyret': 'seyrettim', 'bilmeniz': 'görmüş', 'demiş@28': '', 'görünce': 'görünce', 'saray': 'Saray'})
