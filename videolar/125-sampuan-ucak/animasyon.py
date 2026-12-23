import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(kadin=True, stil='uzun', sac='#c98a3a', ust='#7a3f8a', kiyafet='elbise'), men=dict(kadin=True, stil='bob', gozluk=True, ust='#4f7a8a', kiyafet='gomlek'), pk=dict(kadin=True, stil='atkuyrugu', bas='polis', baskol='#2f4a7a', kiyafet='polis', ust='#2f4a7a'), pe=dict(bas='polis', baskol='#2f4a7a', kiyafet='polis', ust='#2f4a7a', beden='iri', sac='#c9963f', stil='kisa', ten='acik'))
SAH = [
    S(0, 'dukkan', 'ben@540:tut/mutlu', 'ben', prop='sampuan@540,1010,1.1', fx='kalp'),
    S(5.6, 'havaalani', 'ben@290:tut/mutlu; men@790:tut/normal', 'ben', prop='sampuan@290,1060,.7; sampuan@790,1060,.7', yazi="İKİ KUTU: BİRİ MENAJERİMDE"),
    S(9.4, 'havaalani', 'ben@540:dur/normal', 'ben', prop='bavul@800,1440,1.1', yazi="SIVI YASAĞI YENİ ÇIKMIŞ…"),
    S(12.8, 'havaalani', 'ben@290:dur/soku+>; pk@790:tut/kizgin+<', 'ben', prop='sampuan@790,1040,.8', yazi="KADIN POLİS ŞAMPUANI ALDI"),
    S(16.4, 'havaalani', 'ben@260:it/kizgin+>; pk@820:tut/kizgin+<', 'ben', prop='sampuan@560,1010,.9', yazi="O ÇEKİYOR, BEN ÇEKİYORUM!", shake=7, renk='#ff6a55'),
    S(22.0, 'havaalani', 'ben@290:tut/kizgin+>; pk@790:yuz/soku+<', 'ben', prop='sampuan@290,1040,.8', yazi="BİR ÇEKTİM, ALDIM ELİNDEN!", fx='yildiz@ben'),
    S(28.8, 'havaalani', 'ben@290:tut/soku+>; pe@790:bel/kizgin+<', 'ben', prop='sampuan@290,1040,.8', yazi="ERKEK POLİS GELDİ", fx='ofke@pe'),
    S(33.8, 'havaalani', 'ben@290:tut/kizgin+>; pe@790:isaret_sol/kizgin+<', 'ben', prop='sampuan@290,1040,.8', balon=('pe', "No! No! No!")),
    S(37.3, 'havaalani', 'ben@290:isaret/kizgin+>; pe@790:iki_el/soku+<', 'ben', balon=('ben', "Tercüman getirin! Alacağım bunu!")),
    S(42.7, 'havaalani', 'ben@290:tut/uzgun+>; men@790:bagli/sinsi+<', 'ben', prop='sampuan@290,1040,.8', yazi="MENAJERİNKİNE BAKMADILAR BİLE"),
    S(47.2, 'kirmizi', 'ben@540:isaret/kizgin', 'ben', yazi="\"SANA BU ŞAMPUANI VERMEYECEĞİM!\"", renk='#ffffff', fx='ofke'),
    S(49.4, 'havaalani', 'ben@290:yukari/gulme; pe@790:yuz/soku+<', 'ben', prop='sampuan@330,540,.7', fx=['su@ben', 'kopuk@ben'], yazi="HEPSİNİ SAÇIMA DÖKTÜM!", shake=3),
    S(54.6, 'havaalani', 'ben@290:it/sinsi+>; pe@790:dur/soku+<', 'ben', prop='sampuan@560,1010,.8', fx='kopuk@ben', yazi="BOŞ ŞİŞEYİ VERDİM"),
    S(59.6, 'ucak', 'ben@540,1560:iki_el/gulme', 'ben', prop='koltuklar@540,1330', fx=['kopuk'], yazi="UÇAKTA 3 GÜN KÖPÜRDÜM!"),
]
kur('7527354903727983880', 62.6, KIS, SAH, ("Şampuanına el koydular…", "HEPSİNİ SAÇINA DÖKTÜ!"), "Havaalanında neyine el koydular?",
    dict(hesap='@komeditcom', anlatan='Yıldız Tilbe', izl='2,5 milyon', tur='Kendi anısı (havaalanı)', juri=[10, 10, 10, 10, 10, 9], kapak=51, serit='3 GÜN KÖPÜRDÜ',
         ozet="Yurt dışından aldığı şampuana güvenlikte el koymak istiyorlar. \"Vermeyeceğim\" deyip bütün şişeyi orada saçına boşaltıyor.", etiket=['#yıldıztilbe', '#havaalanı', '#şampuan', '#komikanılar']),
    fix={'ülkeye': 'ülke', 'düşürdü': 'da uzun', 'uçağı': 'uçağa', 'almak': 'almak', 'binim': 'bindim', 'Of': 'Oh', 'bir@51': 'bir'})
