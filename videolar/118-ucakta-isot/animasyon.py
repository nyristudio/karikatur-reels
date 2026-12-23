import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(kiyafet='gomlek', ust='#e0a23a', stil='yan', sakal='biyik'), abi=dict(kiyafet='takim', ust='#33415c', stil='kivircik', sakal='biyik', ten='esmer', beden='iri'), sul=dict(kiyafet='yelek', ust='#6b4a3a', stil='tepekel', sakal='pala', ten='bugday'))
UC = "ucakta"
SAH = [
    S(0, 'ucak', 'ben@300,1560:anlat/sinsi+>; abi@770,1560:dur/normal', 'ben', prop='koltuklar@540,1330'),
    S(3.1, 'ucak', 'ben@540,1600,1.2:tut/sinsi+0', 'ben', prop='biber@540,1080,1.5; koltuklar@540,1330', yazi="CEBİMDE BİBER VAR…"),
    S(4.6, 'ucak', 'ben@300,1560:dur/normal+>; abi@770,1560:tut/mutlu', 'ben', prop='yemek@770,1060,.9; koltuklar@540,1330', yazi="YEMEK GELDİ"),
    S(8.0, 'ucak', 'ben@300,1560:anlat/sinsi+>; abi@770,1560:dur/mutlu+<', 'ben', balon=('ben', "Şimdi bir isot olacaktı…"), prop='koltuklar@540,1330'),
    S(10.5, 'ucak', 'abi@320,1560:isaret/normal+>; sul@790,1560:dur/normal+<', 'ben', balon=('abi', "Süleyman, isot var mı?"), prop='koltuklar@540,1330'),
    S(14.5, 'ucak', 'abi@320,1560:dur/uzgun+>; sul@790,1560:iki_el/uzgun+<', 'ben', balon=('sul', "Abi yok!"), prop='koltuklar@540,1330'),
    S(15.4, 'ucak', 'ben@300,1560:yumruk/sinsi+>; abi@770,1560:dur/normal+<', 'ben', yazi="OLSA 100 MARK VERİRİM!", prop='koltuklar@540,1330'),
    S(17.0, 'ucak', 'ben@300,1560:dur/sinsi+>; abi@770,1560:yumruk/mutlu+<', 'ben', yazi="BEN 200 VERİRİM!", fx='para', renk='#8ff0a0', prop='koltuklar@540,1330'),
    S(20.0, 'ucak', 'ben@300,1560:dusun/sinsi+>; abi@770,1560:bel/normal+<', 'ben', balon=('ben', "200'ü nasıl vereceksin?"), prop='koltuklar@540,1330'),
    S(22.0, 'ucak', 'ben@300,1560:isaret/sinsi+>; abi@770,1560:selam/normal+<', 'ben', yazi="YEMİN ETTİRDİ…", prop='koltuklar@540,1330'),
    S(25.2, 'sari', 'ben@300:dur_sag/gulme+>; abi@790:yuz/soku+<', 'ben', prop='biber@475,770,1.4', fx=['flas', 'unlem@abi'], yazi="\"AL BAKALIM!\""),
    S(28.9, 'ucak', 'ben@300,1560:yukari/gulme+>; abi@770,1560:bel/tiksin+<', 'ben', fx='para', yazi="TUZAK KURDUK, DÜŞTÜ!", prop='koltuklar@540,1330'),
]
kur('7694012228793650452', 32.4, KIS, SAH, ("Uçakta cebinden biber çıkardı…", "200 MARKA SATTI!"), "Uçağa sen gizlice ne sokardın?",
    dict(hesap='@24karee', anlatan='İbo Show konuğu', izl='352 bin', tur='Kendi anısı (uçak)', juri=[9, 9, 9, 9, 9, 9], kapak=25.9, serit='GÖKYÜZÜNDE İSOT PAZARLIĞI',
         ozet="Cebinde biberle uçağa bindi, yemek gelince \"isot olsa 200 veririm\" lafını duydu. Yemin ettirip cebinden çıkardı.", etiket=['#isot', '#urfa', '#uçak', '#komikanılar']),
    fix={'test': 'Tatlıses\'e', 'etsek': '', 'marka': 'marka', 'Urfat': 'Ufak', 'isak': 'dedim', 'vla': 'valla', 'bula': 'buna', 'söyle': '', 'ula': 'valla', 'vurduk': 'kurduk', 'düşündüm': 'düştü', 'namusyanın': 'Namussuzum', 'namusun': 'al', 'var@25': 'dedim', 'tuzağa@29': 'tuzak', 'tabii': 'Tabii'})
