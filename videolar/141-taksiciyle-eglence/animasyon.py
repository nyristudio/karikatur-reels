import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(kiyafet='mont', ust='#33333f', stil='yan'), tak=dict(stil='dik', ust='#e8b94a', kiyafet='gomlek', ten='esmer', beden='zayif'), hanim=dict(kadin=True, stil='topuz', ust='#c0567a', kiyafet='hirka'), ark=dict(stil='kivircik', ust='#4f9a6a', sakal='kirli'))
TKS = 'torpido@540,1090'
def p_taksi(c, t): p_otomobil(c, t, '#f4c21e'); kutu(c, -60, -336, 110, 40, '#23232b', 8, (3, 3), 5); yaz(c, "TAKSİ", -5, -305, 28, '#ffd23f', None); [kutu(c, -250 + k * 44, -150, 22, 14, '#23232b', 1, (0, 0), 0) for k in range(12)]
P['taksi'] = p_taksi
SAH = [
    S(0, 'araba_gece', 'tak@300,1560:direksiyon/yorgun; ben@800,1560:dusun/uzgun+<', 'ben', prop=TKS),
    S(3.4, 'araba_gece', 'tak@300,1560:direksiyon/uzgun; ben@800,1560:dur/uzgun+<', 'ben', prop=TKS, yazi="BİZ EĞLENİYORUZ, O EKMEK PEŞİNDE"),
    S(8.4, 'araba_gece', 'tak@300,1560:direksiyon/soku+>; ben@800,1560:it/normal+<', 'ben', prop=TKS, balon=('ben', "Arkadaş, senin yaşın kaç?")),
    S(10.0, 'araba_gece', 'tak@300,1560:direksiyon/mutlu+>; ben@800,1560:dur/normal+<', 'ben', prop=TKS, balon=('tak', "20 abi.")),
    S(11.3, 'araba_gece', 'tak@300,1560:direksiyon/normal+>; ben@800,1560:anlat/normal+<', 'ben', prop=TKS, balon=('ben', "Sabaha kadar ne kazanacaksın?")),
    S(14.8, 'sari', 'ben@290:tut/mutlu+>; tak@790:yuz/soku+<', 'ben', prop='para@520,1010,1.0', yazi="\"AL KARDEŞİM, BU GECE BİZDENSİN!\"", fx='para', renk='#ffffff'),
    S(22.8, 'konser', 'ark@230:selam/mutlu+>; tak@540:dur/mutlu; ben@860:sus/sinsi+<', 'ben', yazi="TAKSİCİ OLDUĞUNU SÖYLEMEDİM"),
    S(27.7, 'konser', 'tak@540:ic/mutlu', 'ben', yazi="BİR İÇTİ…", fx=['nota', 'alkis']),
    S(30.0, 'konser', 'tak@540:ic/gulme+t', 'ben', yazi="BİR İÇTİ… BİR İÇTİ…", fx=['nota', 'alkis'], zoom=1.1, cy=800, shake=3),
    S(32.3, 'konser', 'tak@540:yukari/kapali+s>', 'ben', yazi="BÖYLE BİR İÇMEK YOK!", fx=['yildiz', 'alkis'], shake=5, renk='#ff6a55'),
    S(37.0, 'araba', 'ben@300,1560:direksiyon/yorgun; tak@790,1560:dur/kapali+s>', 'ben', prop=TKS, yazi="SABAH: TAKSİYİ BEN SÜRÜYORUM!", fx='zz@tak'),
    S(41.6, 'araba', 'ben@300,1560:direksiyon/normal+>; tak@790,1560:dur/kapali+s>', 'ben', prop=TKS, balon=('ben', "Nereye gideceksin abiciğim?"), fx='zz@tak'),
    S(51.1, 'araba', 'ben@300,1560:direksiyon/uzgun+>; tak@790,1560:isaret/kapali+s>', 'ben', prop=TKS, balon=('tak', "Bahçelievler…"), fx='zz@tak'),
    S(56.7, 'sokak', 'hanim@240:yuz/kizgin+>; tak@560:dur/kapali+s>; ben@870:it/yorgun+<', 'ben', yazi="HANIMINA TESLİM ETTİM", fx='ofke@hanim'),
    S(60.0, 'sokak', 'ben@870:selam/yorgun', 'ben', prop='taksi@440,1500,1.3', yazi="SONRA AYNI TAKSİYLE EVE DÖNDÜM"),
]
kur('7575673092949708050', 63.3, KIS, SAH, ("Taksiciyi eğlenceye götürdü…", "SABAH TAKSİYİ KENDİ SÜRDÜ!"), "Taksiciyle en garip anın ne?",
    dict(hesap='@swift.hoteltr', anlatan='Beyaz', izl='210 bin', tur='Kendi anısı (taksi)', juri=[10, 10, 10, 10, 9, 8], kapak=40, serit='TAKSİCİ ARKA KOLTUKTA',
         ozet="Gece 20 yaşında bir taksiciye üzülüp \"bu gece bizimlesin\" diyor. Sabah taksici arka koltukta, direksiyonda ise kendisi.", etiket=['#beyaz', '#taksici', '#geceanısı', '#komikanılar']),
    fix={'evvel': 'ara', 'Çocuğunu': 'Çocuğun', 'yedim': 'dedim', 'ölü': 'öyle', 'Taksicie': 'Taksiciye', 'Bahçeli': 'Bahçelievlermiş', 'evlermiş': '', 'tavifi': 'tarifeyi', 'açtık': 'açtı', 'her@59': 'bir', 'alamıyorum@52': 'öğreneceğim', 'Beyaz': 'Beyaz'}, kes='oto')
