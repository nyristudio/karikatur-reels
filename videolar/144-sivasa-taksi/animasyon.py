import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(kiyafet='mont', ust='#7a3f5a', stil='uzun', sakal='sakal', sac='#3a2a24', gozluk=False), tak=dict(stil='kisa', ust='#5a7a9a', kiyafet='gomlek', bas='kasket', baskol='#4a4a56', sakal='biyik'), ark=dict(stil='yan', ust='#4f9a6a', sakal='kirli'))
TKS = 'torpido@540,1090'
def p_taksi(c, t): p_otomobil(c, t, '#f4c21e'); kutu(c, -60, -336, 110, 40, '#23232b', 8, (3, 3), 5); yaz(c, "TAKSİ", -5, -305, 28, '#ffd23f', None); [kutu(c, -250 + k * 44, -150, 22, 14, '#23232b', 1, (0, 0), 0) for k in range(12)]
P['taksi'] = p_taksi
def tabela(c, t, d):
    cizgi(c, [(250, 1300), (250, 760)], 18, '#5a5f66'); kutu(c, 60, 640, 420, 170, '#1f6a3f', 14); yaz(c, "BOLU", 270, 710, 64, '#ffffff', None); yaz(c, "SİVAS 690 →", 270, 780, 44, '#ffffff', None)
SAH = [
    S(0, 'salon_gece', 'ben@540:yuz/yorgun', 'ben', fx='zz'),
    S(2.9, 'studyo', 'ark@290:selam/gulme+>; ben@790:dur/yorgun+<', 'ben', yazi="GECE 3'E KADAR TUTTULAR"),
    S(8.0, 'studyo', 'ben@540:bel/kizgin', 'ben', yazi="KENDİME KIZIYORUM", fx='ofke'),
    S(13.4, 'sokak_gece', 'ben@860:dur/kizgin+<', 'ben', prop='taksi@430,1500,1.3', yazi="TAKSİYE BİNDİM"),
    S(16.1, 'araba_gece', 'tak@300,1560:direksiyon/normal+>; ben@790,1560:bagli/kizgin+<', 'ben', prop=TKS, balon=('tak', "Abi, nereye gideceğiz?")),
    S(18.8, 'araba_gece', 'tak@300,1560:direksiyon/soku+>; ben@790,1560:isaret/kizgin+<', 'ben', prop=TKS, yazi="\"SİVAS!\"", renk='#ff6a55', fx=['flas', 'unlem@tak'], shake=4),
    S(20.8, 'araba_gece', 'ben@540,1560:sus/sinsi', 'ben', yazi="2 DAKİKA SONRA ŞAKA DİYECEKTİM…", prop='torpido@240,1090'),
    S(26.4, 'araba_gece', 'tak@300,1560:direksiyon/normal; ben@790,1560:dur/kapali+s>', 'ben', prop=TKS, yazi="3 DAKİKADA UYUMUŞUM!", fx='zz@ben'),
    S(30.6, 'koy', 'tak@830:tut/mutlu+<', 'ben', prop='taksi@400,1480,1.2', yazi="BAKIM, SU, BENZİN… YOLA DEVAM!", fx='hiz'),
    S(37.6, 'koy', 'tak@820:dusun/normal', 'ben', prop='taksi@520,1500,1.1', ek=tabela, yazi="BOLU'YA GELDİK!"),
    S(41.9, 'araba', 'tak@300,1560:direksiyon/mutlu+>; ben@790,1560:dur/kapali+s>', 'ben', prop=TKS, balon=('tak', "Acıktım… Mustafa abi de acıkmıştır!"), fx='zz@ben'),
    S(51.0, 'araba', 'tak@300,1560:it/mutlu+>; ben@790,1560:dur/soku+<', 'ben', prop=TKS, yazi="BİR DÜRTTÜ BENİ"),
    S(53.4, 'koy', 'ben@540:iki_el/soku', 'ben', yazi="HER YER YEŞİL… ÖLDÜM, CENNETTEYİM!", fx='yildiz'),
    S(58.6, 'koy', 'tak@290:iki_el/mutlu+>; ben@790:yuz/soku+<', 'ben', balon=('ben', "Oğlum burası neresi?!")),
    S(60.9, 'koy', 'tak@290:isaret/gulme+>; ben@790:yuz/soku+<', 'ben', balon=('tak', "Yolu yarıladık abi! Kahvaltı?")),
    S(65.4, 'kirmizi', 'ben@540:yuz/soku', 'ben', yazi="NE KAHVALTISI?! BURASI BOLU!", shake=6, renk='#ffffff', fx='flas'),
    S(69.8, 'koy', 'ben@290:isaret/kizgin+>; tak@790:dur/uzgun+<', 'ben', balon=('ben', "Oğlum sen ciddi mi anladın?!"), fx='ofke@ben'),
    S(72.0, 'koy', 'ben@290:yuz/agla+>; tak@790:dua/mutlu+<', 'ben', balon=('tak', "Uyuyunca kıyamadım, uyandırmadım…"), fx='kalp@tak'),
]
kur('7588180809035615509', 75.8, KIS, SAH, ("Taksiciye kızgınlıkla \"Sivas\" dedi…", "BOLU'DA UYANDI!"), "Taksici seni en uzağa nereye götürdü?",
    dict(hesap='@o.anlatiyor', anlatan='Mustafa Topaloğlu', izl='329 bin', tur='Kendi anısı (taksi)', juri=[10, 10, 10, 10, 10, 10], kapak=66.5, serit='YOLU YARILADIK ABİ',
         ozet="İki gün uykusuz, takside şaka yapacak: \"Sivas'a çek.\" Üç dakikada uyuyor. Gözünü açtığında her yer yeşil: Bolu.", etiket=['#mustafatopaloğlu', '#taksici', '#sivas', '#komikanılar']),
    fix={'üçü': 'üç', 'Dediden': 'Dedim,', 'arabaya': 'arabanın', 'şey@34': '', 'benzinli': 'benzini', 'Kahfaltı': 'Kahvaltı', 'kahfaltısı': 'kahvaltısı', 'kahfaltı': 'kahvaltı', 'soru@44': 'sonra', 'arada@44': 'de', 'cennetliyim': 'cennetteyim', 'kahpaltı': 'kahvaltı', 'kahpaltısı': 'kahvaltısı', 'yarıladık': 'yarıladık'}, kes='oto')
