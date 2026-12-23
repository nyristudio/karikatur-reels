import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='yan', sakal='sakal', ust='#4b7fc7', beden='iri', kiyafet='kapusonlu'), sat=dict(stil='dik', ust='#e8b94a', kiyafet='gomlek'), tart=dict(stil='kisa', bas='bere', baskol='#a8362e', ust='#5a6a4a', kiyafet='hirka', yasli=True, sakal='biyik', ten='esmer'))
DK = lambda c: m_dukkan(c, "AYAKKABI")
def p_tarti(c, t): kutu(c, -110, -40, 220, 40, '#c9ced4', 12, (0, 6)); kutu(c, -12, -420, 24, 380, '#9aa4aa', 6, (5, 0)); sh(c, lambda: ell(c, 0, -470, 84, 84), '#fbf4e2', off=(8, 6)); a = -1.2 + .5 * math.sin(t * 6); cizgi(c, [(0, -470), (60 * math.cos(a), -470 + 60 * math.sin(a))], 7, '#d9241c')
P['tarti'] = p_tarti
SAH = [
    S(0, DK, 'ben@540:dur/mutlu+y', 'ben', prop='ayakkabi@880,1440,1.1'),
    S(2.1, DK, 'ben@290:selam/mutlu+>; sat@790:yukari/gulme+<', 'ben', balon=('sat', "Vay abi, hoş geldin!"), fx='yildiz@sat'),
    S(4.5, DK, 'ben@290:tut/mutlu+>; sat@790:dusun/normal+<', 'ben', prop='ayakkabi@290,1070,.9', balon=('sat', "Abi sen kaç yaşındasın?")),
    S(5.8, DK, 'ben@290:tut/normal+>; sat@790:dur/soku+<', 'ben', prop='ayakkabi@290,1070,.9', balon=('ben', "35 falan…")),
    S(6.9, DK, 'ben@290:tut/soku+>; sat@790:iki_el/uzgun+<', 'ben', prop='ayakkabi@290,1070,.9', balon=('sat', "Oyunculuk için geç kalmadın mı ya?"), fx=['flas', 'unlem@ben']),
    S(9.5, 'kirmizi', 'ben@540:iki_el/kizgin', 'ben', yazi="SANA NE?! BELKİ İÇİMDE CEVHER VAR!", renk='#ffffff', fx='ofke'),
    S(14.0, DK, 'ben@700:dur/kizgin+>y; sat@240:iki_el/soku+>', 'ben', prop='ayakkabi@460,1440,.9', yazi="ALMADIM AYAKKABIYI!"),
    S(16.4, 'sokak', 'ben@290:dur/kizgin+<y; tart@790:isaret_sol/mutlu+<', 'ben', prop='tarti@980,1440,.8', yazi="BU SEFER TARTICI…"),
    S(20.2, 'sokak', 'ben@290:dur/soku+>; tart@790:iki_el/uzgun+<', 'ben', prop='tarti@980,1440,.8', balon=('tart', "Seni yediler, yediler!")),
    S(22.4, 'sokak', 'ben@290:yuz/uzgun+>; tart@790:isaret_sol/normal+<', 'ben', prop='tarti@980,1440,.8', balon=('tart', "Bu saatten sonra çok zor senin!"), fx='unlem@ben', renk='#ff6a55'),
    S(26.2, 'salon_gece', 'ben@540:dur/agla+y', 'ben', yazi="EVE GİTTİM…"),
    S(29.0, 'salon_gece', 'ben@540:yuz/agla', 'ben', yazi="YIKILDIM, BÜTÜN GÜN OTURDUM"),
]
kur('7674181160074857735', 32.4, KIS, SAH, ("Ayakkabı almaya girdi…", "KARİYERİNİ BİTİRDİLER!"), "Esnaf sana en ağır ne dedi?",
    dict(hesap='@magazinvole', anlatan='Toygan Avanoğlu', izl='3 bin', tur='Kendi anısı (esnaf)', juri=[9, 9, 9, 9, 10, 10], kapak=8.6, serit='ESNAF YORUMU ACITIR',
         ozet="35 yaşında oyuncu, ayakkabı bakıyor. Satıcı \"geç kalmadın mı\" diyor, köşedeki tartıcı da son darbeyi vuruyor.", etiket=['#toyganavanoğlu', '#kadıköy', '#esnaf', '#komikanılar']),
    fix={'boş@2': 'hoş', 'geldim': 'geldin', 'Oyuncula': 'Oyunculuğa', 'bu@9': '', 'sana': 'sana', 'muhteşem': 'cevher var', 'Belki': 'Belki', 'benim@11': 'benim', 'arkadaşlarım': 'arkadaşlarla', 'mi@30': '', 'diyorsun': 'diyor', 'hani@10': 'hani'})
