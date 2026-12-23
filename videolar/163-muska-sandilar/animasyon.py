import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='yan', sakal='sakal', ust='#5a6fd0', kiyafet='kapusonlu'), sam=dict(stil='dik', sakal='kirli', ust='#c0392b', kiyafet='gomlek', beden='iri'), isa=dict(stil='kisa', sakal='biyik', ust='#5a7a5a', kiyafet='yelek', ten='esmer'), mah=dict(stil='kivircik', ust='#e8a53a', kiyafet='gomlek', beden='sisman'), hoca=dict(stil='kel', sakal='uzunsakal', bas='sarik', baskol='#f2efe6', kiyafet='cubbe', ust='#3a3a4a', gozluk=True, yasli=True), usta=dict(stil='yan', sakal='kirli', ust='#8a6a4a', kiyafet='tisort', bas='kep', baskol='#3f6fb0', ten='esmer'))
def p_olcu(c, t): kutu(c, -130, -330, 260, 330, '#f3e6c0', 4); kutu(c, -76, -250, 152, 150, '#e0c890', 2, (0, 0), 6); cizgi(c, [(0, -250), (0, -100)], 5, INKC); cizgi(c, [(-76, -280), (76, -280)], 4, '#c0392b'); cizgi(c, [(104, -250), (104, -100)], 4, '#c0392b'); yaz(c, "210", 0, -290, 34, '#c0392b', None); yaz(c, "95", 100, -60, 34, '#c0392b', None); [cizgi(c, [(-100 + k * 34, -50 + 8 * math.sin(k * 2)), (-84 + k * 34, -36), (-74 + k * 34, -54)], 5, '#3a3a4a') for k in range(5)]; cizgi(c, [(-130, -165), (130, -165)], 2, '#cdb98a')
def p_dolap(c, t): kutu(c, -150, -420, 300, 420, '#a8703f', 8); cizgi(c, [(0, -414), (0, -6)], 6, INKC); [fl(c, lambda q=q: ell(c, q, -210, 10, 16), '#e8c04a', iw=4) for q in (-26, 26)]
def p_lift(c, t): kutu(c, -230, -30, 460, 30, '#c0392b', 6); kutu(c, -30, -260, 60, 230, '#8a9098', 6); kutu(c, -250, -290, 500, 36, '#c0392b', 6)
P.update(olcu=p_olcu, dolap=p_dolap, lift=p_lift)
DK = lambda c: m_dukkan(c, "OTO TAMİR")
SAH = [
    S(0, DK, 'sam@540:dur/normal+y', 'ben'),
    S(17.1, DK, 'sam@540:tut/soku', 'ben', prop='olcu@540,1130,.7', yazi="DÜKKÂNIN ÖNÜNDE BİR KÂĞIT!", fx='unlem'),
    S(23.8, 'mor', '', 'ben', prop='olcu@540,1250,2.0', yazi="ARAPÇA YAZILAR, RAKAMLAR…", fx='soru@540,640'),
    S(30.0, DK, 'ben@290:yuz/soku+>; isa@790:tut/soku+<', 'ben', prop='olcu@790,1130,.6', balon=('ben', "Sana muska yazmışlar!"), fx='unlem@isa'),
    S(35.8, 'kirmizi', 'isa@540:yuz/soku', 'ben', yazi="\"BİLİYORDUM! İŞLERİM HEP TERS!\"", renk='#ffffff', fx='flas'),
    S(41.2, DK, 'isa@290:isaret/soku+>; sam@790:tut/soku+<', 'ben', prop='olcu@790,1130,.6', balon=('isa', "Bak, lifti bile çizmişler!")),
    S(45.7, DK, 'isa@300:yuz/agla', 'ben', prop='lift@740,1440,1.0; otomobil_ters@740,1130,.7', yazi="GEÇEN LİFTTEN ARABA DÜŞTÜYDÜ!", fx='toz', shake=3),
    S(52.3, 'kahve', 'isa@240:dusun/uzgun; ben@540:anlat/normal; sam@850:dusun/soku', 'ben', yazi="BİLEN BİRİNİ BULMAK LAZIM!"),
    S(60.8, 'kahve', 'mah@540:telefon/mutlu', 'ben', balon=('mah', "Buldum! Arapçası da kuvvetli!")),
    S(67.8, 'araba', 'ben@290,1560:direksiyon/soku; isa@790,1560:dua/agla', 'ben', prop='torpido@540,1090', yazi="TELAŞLA HOCAYA GİTTİK", shake=2),
    S(75.6, 'salon', 'hoca@290:dur/normal+>; ben@590:anlat/uzgun+<; isa@880:dua/agla+<', 'ben', balon=('ben', "Hocam, dükkânın kapısında bulduk…")),
    S(86.7, 'salon', 'hoca@540:tut/normal', 'ben', prop='olcu@540,1130,.7', yazi="HOCA AÇTI, OKUDU…"),
    S(90.8, 'salon', 'hoca@290:tut/yorgun+>; ben@590:dur/soku+<; isa@880:dur/soku+<', 'ben', prop='olcu@290,1130,.55', balon=('hoca', "Bu muska değil oğlum!"), fx='flas'),
    S(94.7, 'sari', 'usta@290:tut/mutlu', 'ben', prop='olcu@290,1130,.6; dolap@780,1440,1.2', yazi="MOBİLYA USTASI ÖLÇÜ ALMIŞ!", renk='#ffffff', fx=['flas', 'yildiz@usta'], shake=4),
    S(108.0, 'salon', 'ben@290:yuz/gulme+>; isa@790:yuz/soku+<', 'ben', yazi="BİZ DE MUSKA DİYE TRİBE GİRDİK"),
    S(112.0, 'sokak', 'ben@240:dur/yorgun+y; isa@560:dur/yorgun+y; sam@860:dur/yorgun+y', 'ben', yazi="OCAK OCAK GEZDİK…"),
    S(114.6, 'sokak', 'ben@290:iki_el/gulme; isa@790:bagli/yorgun', 'ben', prop='olcu@540,1440,.7', yazi="DOLAP ÖLÇÜSÜYMÜŞ!"),
]
kur('7469401970738990343', 116.9, KIS, SAH, ("Dükkânın önünde \"muska\" buldular…", "HOCA AÇTI, BAKIN NEYMİŞ!"), "Hiç boş yere tribe girdin mi?",
    dict(hesap='@gungorcebeci', anlatan='Güngör Cebeci', izl='109 bin', tur='Kendi başından geçen', juri=[9, 9, 10, 10, 9, 9], kapak=33, serit='MUSKA MI, ÖLÇÜ MÜ?',
         ozet="İşleri ters giden esnaf kapıda Arapça yazılı kâğıt buluyor. Hocaya koşuyorlar; hoca okuyunca gerçek ortaya çıkıyor.", etiket=['#güngörcebeci', '#esnaf', '#muska', '#komikanılar']),
    fix={'araları': 'okları', 'racon': '', 'birini@62': 'birini', 'bir@78': 'bir', 'mobilya': 'mobilya'}, kes='oto:13.2-97.4,107.7-116.9')
