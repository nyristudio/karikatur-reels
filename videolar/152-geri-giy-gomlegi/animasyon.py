import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='yan', sac='#7a5232', ust='#e8e2d4', kiyafet='gomlek', beden='zayif', ten='acik'), sun=dict(kiyafet='takim', ust='#33415c', stil='yan', gozluk=True), yon=dict(stil='kisa', bas='sapka', baskol='#33333f', sakal='sakal', ust='#5a6a4a', kiyafet='mont'), ciplak=dict(stil='yan', sac='#7a5232', ust='#f7d0b0', kiyafet='atlet', beden='zayif', ten='acik'), yarim=dict(stil='yan', sac='#7a5232', ust='#e8e2d4', kiyafet='hirka', beden='zayif', ten='acik'))
def govde(x, y, k):
    def f(c, t, d): c.save(); c.translate(x, y); c.scale(k, k); [cizgi(c, [(-34 + q, -520 + j * 30), (-8 + q, -514 + j * 30)], 5, '#d9a07a') for q in (0, 44) for j in range(4)]; fl(c, lambda: ell(c, 0, -380, 6, 8), '#c98a6a'); c.restore()
    return f
SAH = [
    S(0, 'studyo', 'sun@290:anlat/normal+>; ben@790:dur/normal+<', 'sun'),
    S(3.0, 'studyo', 'sun@290:dur/soku+>; ben@790:iki_el/uzgun+<', 'ben', balon=('ben', "Ben vücudumu beğenmiyorum abi.")),
    S(14.1, 'studyo', 'sun@290:dur/gulme+>; ben@790:dua/sinsi+<', 'ben', balon=('ben', "Bunu yansıtan editörlere teşekkürler!")),
    S(19.7, 'mavi', 'ben@540:bel/uzgun', 'ben', yazi="HİÇBİR ZAMAN İYİ BİR VÜCUDUM OLMADI", renk='#ffffff'),
    S(24.7, 'set', 'ben@540:bagli/sinsi', 'ben', yazi="DENEDİM: TÜRKİYE'DE JÖN OLMAYI!", fx='yildiz'),
    S(36.2, 'mor', 'yon@540:tut/normal', 'ben', prop='kagit@540,1010,1.2', yazi="SENARYO: \"GÖMLEĞİNİ ÇIKARIR…\""),
    S(44.0, 'set', 'ciplak@290:bel/sinsi+>; yon@790:dur/soku+<', 'ben', yazi="VE ÇIKARDIM!", ek=govde(290, 1440, 1.0), fx=['flas', 'yildiz@ciplak']),
    S(46.7, 'set', 'ciplak@290:bel/normal+>; yon@790:dusun/uzgun+<', 'ben', ek=govde(290, 1440, 1.0), yazi="YÖNETMEN BAKTI… BAKTI…", fx='soru@yon'),
    S(48.3, 'kirmizi', 'yon@540:it/uzgun', 'ben', yazi="\"İSTERSEN GERİ GİY YA!\"", renk='#ffffff', fx='flas', shake=4),
    S(50.3, 'set', 'yon@290:dusun/normal+>; yarim@790:dur/agla+<', 'ben', balon=('yon', "Ne yaparız? Gömleğin önünü açık tutarız!")),
]
kur('7636031036308147464', 58.4, KIS, SAH, ("Dizide gömleğini çıkardı…", "YÖNETMEN: \"GERİ GİY YA!\""), "En çok nerede \"giy sen onu\" dendi?",
    dict(hesap='@ibrahimselim', anlatan='Boran Kuzum', izl='955 bin', tur='Kendi set anısı', juri=[10, 9, 10, 9, 9, 9], kapak=47.6, serit='JÖNLÜK DENEMESİ',
         ozet="Senaryoda \"gömleğini çıkarır\" yazıyor. O da jön olmayı deniyor. Yönetmen uzun uzun bakıp nazik bir çözüm buluyor.", etiket=['#borankuzum', '#dizi', '#set', '#komikanılar']),
    fix={'kısa@10': 'soruya', 'ki@10': '', 'kısa': '', 'yansıtları': 'yansıttıkları'}, kes='oto')
