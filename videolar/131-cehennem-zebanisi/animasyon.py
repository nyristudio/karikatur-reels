import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(kadin=True, stil='uzun', sac='#23232b', ust='#c0392b', kiyafet='mont'), anne=dict(kadin=True, stil='uzun', sac='#6b3a24', ust='#9ac8e0', kiyafet='elbise'), baba=dict(stil='yan', sakal='biyik', ust='#4f6a4a', kiyafet='gomlek'), hatun=dict(kadin=True, stil='topuz', ust='#c8a0d8', kiyafet='elbise', beden='sisman'), akraba=dict(kadin=True, bas='basortu', baskol='#c0567a', ust='#5a6a8a', kiyafet='hirka', yasli=True))
H = lambda c: m_hastane(c, "DOĞUMHANE")
def besik(c, t, xs):
    for i, x in enumerate(xs):
        c.save(); c.translate(x, 1440); kutu(c, -100, -150, 200, 90, '#f7f2e8', 20); [cizgi(c, [(q, -60), (q, 0)], 12, '#9aa4aa') for q in (-80, 80)]; sh(c, lambda: ell(c, 0, -160, 74, 34), ('#f6b0c4', '#b0d8f0', '#f6e0a0')[i % 3], off=(6, 5)); sh(c, lambda: ell(c, -60, -176, 34, 32), '#f7d0b0', off=(5, 4)); [cizgi(c, [(-60 + q - 6, -176), (-60 + q + 6, -176)], 4, INKC) for q in (-11, 11)]; c.restore()
SAH = [
    S(0, H, 'anne@320:dur/mutlu', 'ben', ek=lambda c, t, d: besik(c, t, [760])),
    S(3.0, 'mor', 'baba@290:isaret/mutlu; anne@790:bagli/tiksin', 'ben', balon=('baba', "Adı Cemre olsun!"), yazi_y=250),
    S(6.4, 'mor', 'baba@290:dur/soku+>; anne@790:isaret_sol/tiksin+<', 'ben', balon=('anne', "Cemre ne? Emre'nin karışımı mı?!")),
    S(10.0, H, 'baba@290:bel/kizgin+>; anne@700:dur/uzgun+<', 'ben', yazi="BABAM SİNİR İÇİNDE GELMİŞ", fx='ofke@baba', ek=lambda c, t, d: besik(c, t, [940])),
    S(15.1, H, 'anne@230:dur/yorgun+>; hatun@760:tut/yorgun', 'ben', yazi="YAN YATAKTA İKİZLER", ek=lambda c, t, d: besik(c, t, [500, 980])),
    S(20.4, H, 'baba@290:iki_el/kizgin+>; anne@790:yuz/uzgun+<', 'ben', balon=('baba', "Çocuğun hâlâ adı yok!"), fx='ofke@baba'),
    S(24.1, H, 'akraba@290:anlat/mutlu+>; hatun@790:dur/mutlu+<', 'ben', balon=('akraba', "Ay ne koydunuz adlarını?")),
    S(30.0, H, 'hatun@540:iki_el/mutlu', 'ben', balon=('hatun', "Didem ile İrem!"), fx='kalp', ek=lambda c, t, d: besik(c, t, [170, 910])),
    S(31.6, H, 'anne@290:isaret/soku+>; hatun@790:dur/mutlu+<', 'ben', balon=('anne', "İrem ne demek?"), fx='soru@anne'),
    S(33.9, 'sari', 'hatun@540:iki_el/gulme', 'ben', yazi="\"CENNET BAHÇESİ!\"", fx='yildiz', renk='#ffffff'),
    S(36.4, H, 'anne@290:anlat/mutlu+>; baba@790:dusun/normal+<', 'ben', balon=('anne', "Hulusi, İrem olsun mu?")),
    S(39.9, H, 'anne@290:yukari/gulme+>; baba@790:dur/mutlu+<', 'ben', balon=('baba', "Olsun!"), fx='kalp@anne'),
    S(41.0, 'kirmizi', 'ben@540:bel/sinsi', 'ben', yazi="SONUÇ: CEHENNEM ZEBANİSİ!", renk='#ffffff', arka='ates@200,1500,2.2; ates@880,1500,2.2; ates@540,1520,2.6', fx='flas', shake=3),
]
kur('7512895577655463176', 44.6, KIS, SAH, ("Adını \"cennet bahçesi\" diye koydular…", "SONUÇ BAŞKA ÇIKTI!"), "Senin adını kim, nasıl koymuş?",
    dict(hesap='@komeditcom', anlatan='İrem Derici', izl='1,1 milyon', tur='Kendi aile anısı (isim)', juri=[9, 9, 10, 10, 9, 10], kapak=43, serit='ADI NASIL KONDU?',
         ozet="Baba Cemre istiyor, anne beğenmiyor; bebek adsız kalıyor. Yan yataktaki ikizlerden birinin adını duyunca karar veriliyor: İrem.", etiket=['#iremderici', '#isim', '#annebaba', '#komikanılar']),
    fix={'emziyor': 'emiyor', 'Çocukla': 'Çocuğun', 'Dünüyor': 'Dönüyor', 'doğmuş@0': 'doğmuşum', 'Ayşe': 'ay'})
