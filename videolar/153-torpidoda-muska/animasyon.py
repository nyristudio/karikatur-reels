import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='kisa', sakal='sakal', ust='#4f7a5a', kiyafet='kapusonlu', beden='iri'), murat=dict(stil='kel', sakal='pala', ust='#5a5a6a', kiyafet='mont', ten='esmer'), p1=dict(bas='polis', baskol='#2f4a7a', kiyafet='polis', ust='#2f4a7a'), amir=dict(bas='polis', baskol='#2f4a7a', kiyafet='polis', ust='#2f4a7a', beden='sisman', sakal='biyik', sac='#8a8580'), anne=dict(kadin=True, yasli=True, bas='basortu', baskol='#c0567a', ust='#6a4a7a', kiyafet='hirka'))
def p_bant(c, t): c.rotate(.1 * math.sin(t * 4)); kutu(c, -70, -110, 140, 110, '#c9a870', 20); [cizgi(c, [(-66, -90 + k * 26), (66, -76 + k * 26)], 6, '#a88650') for k in range(3)]
def p_beyaz(c, t): c.rotate(.1 * math.sin(t * 6)); kutu(c, -58, -92, 116, 92, '#fbfaf6', 18); [cizgi(c, [(-50, -72 + k * 22), (50, -62 + k * 22)], 4, '#d5d0c4') for k in range(3)]
def p_muska(c, t): c.rotate(.12 * math.sin(t * 3)); sh(c, lambda: poly(c, [(-100, 0), (100, 0), (0, -150)]), '#fbf4d8', off=(8, 4)); [cizgi(c, [(-50 + k * 12, -26 - k * 26), (50 - k * 12, -26 - k * 26)], 5, '#5a4a3a') for k in range(4)]; cizgi(c, [(0, -150), (-40, -230), (40, -230), (0, -150)], 5, '#a8362e')
P.update(bant=p_bant, beyaz=p_beyaz, muska=p_muska)
SAH = [
    S(0, 'sokak_gece', 'ben@300:bel/sinsi; murat@790:bagli/normal', 'ben'),
    S(4.4, 'sokak_gece', 'p1@290:dur_sag/normal+>; ben@790:dur/normal+<', 'ben', balon=('p1', "Araçtan inin, arama yapacağız!")),
    S(9.1, 'sokak_gece', 'ben@180,1440,.8:dur/normal+>; p1@880,1440,.8:it/normal+<', 'ben', prop='otomobil_siyah@540,1500,1.1', yazi="KOLTUK, BAGAJ… HER ŞEYİ BOŞALTTILAR"),
    S(22.2, 'sokak_gece', 'p1@290:selam/soku+>; amir@790:bel/normal+<', 'ben', balon=('p1', "Amirim, bir bakar mısınız?"), fx='unlem@amir'),
    S(26.9, 'sokak_gece', 'amir@290:tut/kizgin+>; ben@790:yuz/soku+<', 'ben', prop='bant@290,1040,1.0', yazi="TORPİDODA KOLİ BANTLI PAKET!", renk='#ff6a55'),
    S(32.5, 'kirmizi', 'ben@540:yuz/soku+d', 'ben', yazi="\"BEN BUNU FİLMLERDE GÖRDÜM!\"", renk='#ffffff', fx='flas'),
    S(38.2, 'sokak_gece', 'ben@300:tut/soku+td; amir@790:bagli/kizgin+<', 'ben', prop='bant@300,1040,.9', yazi="KATMANLARI SOYUYORUM…"),
    S(40.9, 'sokak_gece', 'ben@300:tut/soku+td; amir@790:dusun/kizgin+<', 'ben', prop='beyaz@300,1040,1.0', yazi="HER KATMANDA DAHA DA BEYAZ!", fx='unlem@ben'),
    S(44.5, 'sokak_gece', 'murat@540:iki_el/soku', 'ben', yazi="MURAT BU İŞİN KAÇAKÇISI…"),
    S(46.3, 'sokak_gece', 'ben@540:direksiyon/sinsi', 'ben', yazi="BEN DE TRAFİĞİ YÖNETİYORUM"),
    S(52.8, 'sokak_gece', 'p1@190:bagli/kizgin+>; ben@540:tut/agla+d; amir@880:isaret_sol/kizgin+<', 'ben', prop='beyaz@540,1060,.8', yazi="6 MEMUR TEPEMİZDE!"),
    S(60.7, 'mor', 'ben@540:dua/agla', 'ben', yazi="ALLAH'IM BANA GÜÇ VER… SON KATMAN!", fx='soru'),
    S(65.0, 'sari', '', 'ben', prop='muska@540,1160,3.2', yazi="MUSKA ÇIKTI!", renk='#ffffff', fx=['flas', 'yildiz@540,640'], shake=4),
    S(67.5, 'salon', 'anne@540:dua/mutlu', 'ben', prop='muska@540,1040,.6', yazi="ANNEM KOYMUŞ!", fx='kalp'),
    S(68.9, 'salon', 'ben@290:isaret/kizgin+>; anne@790:dur/mutlu+<', 'ben', balon=('ben', "Sen gençliğinde ne iş yapıyordun be kadın?!")),
    S(76.5, 'salon', 'ben@290:bagli/yorgun+>; anne@790:dua/mutlu+<', 'ben', balon=('anne', "Kötülükten, beladan korusun diye!"), fx='kalp@anne'),
    S(80.2, 'sokak_gece', 'ben@300:dur/yorgun; amir@790:yuz/gulme+<', 'ben', yazi="AYNEN… KORUDU!"),
]
kur('7583094766384975112', 82.9, KIS, SAH, ("Çevirmede torpidodan beyaz paket çıktı…", "İÇİNİ AÇINCA ŞOK!"), "Annen sana gizlice ne koydu?",
    dict(hesap='@swift.hoteltr', anlatan='Ömer Şanlı', izl='567 bin', tur='Kendi anısı (anne)', juri=[10, 10, 10, 10, 10, 8], kapak=28, serit='FİLMLERDE GÖRDÜM BUNU',
         ozet="Torpidoda koli bandıyla sarılı bir paket. Her katmanda daha da beyazlaşıyor, altı memur tepelerinde. Paketi koyan anneymiş.", etiket=['#annem', '#çevirme', '#ömerşanlı', '#komikanılar']),
    fix={'arabada': 'arabadan', 'kolubandan': 'koli bandına', 'sarılıp': 'sarılı', 'getirmiş@45': 'gibi', 'işin': 'işin', 'in@46': 'il', 'korusu': 'korusun', 'değilmiş@78': 'diyeymiş', 'Burası': 'Bari', 'sarı': 'sarma', 'ne@50': 'net', 'oldu@37': 'olduğu'}, kes='oto')
