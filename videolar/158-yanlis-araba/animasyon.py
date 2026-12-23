import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='yan', sakal='sakal', ust='#5b8f5b', kiyafet='gomlek'), sur=dict(stil='kisa', bas='kep', baskol='#c0392b', sakal='kirli', ust='#5a6fd0'), ark=dict(stil='kivircik', sakal='biyik', ust='#e8a53a'), kad=dict(kadin=True, stil='bob', sac='#c98a3a', ust='#c0567a', kiyafet='gomlek'), ex=dict(kadin=True, stil='uzun', sac='#6b2a24', ust='#7a5a9a', kiyafet='elbise'), yeni=dict(stil='dik', ust='#33415c', kiyafet='mont', beden='iri'))
def isik(renk):
    def f(c, t, d):
        kutu(c, 912, 700, 26, 860, '#4a4a55', 6); kutu(c, 850, 420, 150, 350, '#33333f', 24)
        for k, (r, on) in enumerate((('#ff3b2a', renk == 'k'), ('#ffb52a', False), ('#38d060', renk == 'y'))): fl(c, lambda: ell(c, 925, 485 + k * 108, 42, 42), r if on else '#55555f')
    return f
def p_canta(c, t): cizgi(c, [(-60, -110), (-40, -200), (40, -200), (60, -110)], 14, '#5a3a22'); kutu(c, -90, -120, 180, 120, '#8a5a34', 18); kutu(c, -90, -120, 180, 46, '#a8703f', 14, (4, 2)); kutu(c, -16, -90, 32, 26, '#e8c04a', 4)
def p_paket(c, t): [(c.save(), c.translate(-70 + k * 46, -k % 2 * 10), kutu(c, -20, -70, 40, 70, '#f2efe6', 5, (4, 2)), kutu(c, -20, -70, 40, 24, '#3f6fb0', 4, (4, 2)), c.restore()) for k in range(4)]
P.update(canta=p_canta, paket=p_paket)
AV = lambda c: m_avm(c)
SAH = [
    S(0, 'avm', 'ben@540:anlat/normal', 'ben'),
    S(8.8, 'sokak', 'ben@540:iki_el/mutlu', 'ben', yazi="BÜTÜN MALATYA ORADA TOPLANIR!"),
    S(16.1, 'sokak', 'ex@240:selam/mutlu; yeni@560:bagli/kizgin; ben@880:yuz/soku+<', 'ben', yazi="EŞ, DOST, EKS, NEKS, TRİPLEKS…", fx='unlem@ben'),
    S(25.7, 'sokak', 'sur@240:selam/mutlu; ben@540:dur/mutlu; ark@850:bel/mutlu', 'ben', prop='otomobil_beyaz@540,1560,.9'),
    S(37.5, 'araba', 'sur@290,1560:direksiyon/normal; ben@790,1560:dur/normal; ', 'ben', prop='torpido@540,1090', yazi="ÖNDE O, YANINDA BEN, ARKADA ÖBÜRÜ"),
    S(41.5, 'sokak', '', 'ben', ek=isik('k'), prop='otomobil_beyaz@460,1480,1.2', yazi="MÜEBBET YANAN KIRMIZI IŞIK!", renk='#ff6a55', fx='zz@460,900'),
    S(50.9, 'sokak', 'ben@300:selam/normal+>', 'ben', prop='otomobil_beyaz@700,1500,1.1', balon=('ben', "2 dakika, bakkala gidip geleyim!")),
    S(54.6, 'mavi', 'ben@540:tut/mutlu', 'ben', prop='canta@540,1140,1.2', yazi="ÇANTASIZ ASLA!", renk='#ffffff', fx='yildiz'),
    S(65.7, 'sokak', 'ben@340:dur/mutlu+>y', 'ben', prop='canta@480,1250,.8; otomobil_beyaz@860,1500,.9', fx='hiz'),
    S(68.1, 'araba', 'ben@790,1560:tut/normal', 'ben', prop='torpido@540,1090; canta@790,1080,.8; paket@790,980,.7', yazi="KAPIYI AÇTIM, OTURDUM"),
    S(74.7, 'sokak', '', 'ben', ek=isik('y'), prop='otomobil_mavi@460,1480,1.2', yazi="YEŞİL YANDI, GİTMİYOR!", renk='#7ee08a'),
    S(77.1, 'araba', 'ben@790,1560:iki_el/kizgin+<', 'ben', prop='torpido@540,1090', balon=('ben', "Yeşil yandı, görmüyor musun?!"), fx='ofke@ben'),
    S(83.3, 'araba', 'kad@290,1560:yuz/soku+>t; ben@790,1560:dur/soku+<', 'ben', prop='torpido@540,1090', yazi="YANIMDA BİR KADIN VAR!", renk='#ff6a55', fx=['flas', 'unlem@ben'], shake=5),
    S(87.7, 'araba', 'kad@290,1560:isaret/agla+>t; ben@790,1560:yuz/soku+<', 'ben', prop='torpido@540,1090', balon=('kad', "Hemen inmezseniz polisi çağıracağım!")),
    S(92.0, 'araba', 'kad@290,1560:yuz/soku+>; ben@790,1560:dua/uzgun+<', 'ben', prop='torpido@540,1090', balon=('ben', "Çok özür dilerim, arkadaşın arabası sandım!")),
    S(97.8, 'sokak', 'sur@330,1330,.8:yuz/gulme+t; ark@740,1330,.8:yukari/gulme+t', 'ben', prop='otomobil_beyaz@540,1520,1.3', yazi="BİZİMKİLER ÖNDEKİ ARABADA!", fx=['yildiz@sur', 'yildiz@ark']),
    S(104.0, 'sokak', 'ben@300:dur/uzgun+>y', 'ben', prop='canta@400,1300,.8; otomobil_mavi@860,1500,.9', yazi="REZİL BİR İNİŞ…", fx='su'),
    S(107.8, 'kirmizi', 'ben@540:yuz/agla', 'ben', yazi="ÇOK KÖTÜYDÜ, ÇOK!", renk='#ffffff'),
]
kur('7619465011898944788', 109.8, KIS, SAH, ("Arabaya bindi, sürücüye bağırdı…", "YANLIŞ ARABA!"), "Yanlış arabaya bindin mi hiç?",
    dict(hesap='@yolcubeg', anlatan='@yolcubeg', izl='550 bin', tur='Kendi başından geçen (halktan)', juri=[10, 10, 10, 10, 10, 10], kapak=84, serit='BU ARABA KİMİN?!',
         ozet="Kırmızı ışıkta bakkala koşuyor, dönüp ön koltuğa oturuyor. Yeşilde sürücüye bağırınca yanında tanımadığı bir kadın buluyor.", etiket=['#malatya', '#yanlışaraba', '#rezillik', '#komikanılar']),
    fix={'Listikleri': 'Linkleri', 'kısım': 'hısım', 'eks': 'eks', 'ABM\'ye': 'AVM\'ye', 'yakında': 'yakınında', '***@51': 's***ra', '***@67': 's***ra', 'bakkallan': 'bakkaldan', 'Dışığa': 'Işığa', 'gözü': 'gözüne', 'Çiğ': '', 'pişler': 'p*çler', 'vıra': 'kıra', 'Arabanın@102': 'Yarıla', 'yanına@102': 'yarıla'}, kes='oto:0-5.0,8.9-109.8')
