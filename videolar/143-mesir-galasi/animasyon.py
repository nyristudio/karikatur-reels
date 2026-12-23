import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(kadin=True, stil='uzun', sac='#5a2f1f', ust='#8a2f5a', kiyafet='elbise'), emre=dict(stil='yan', ust='#4b7fc7', sakal='kirli'), efendi=dict(stil='yan', sakal='sakal', bas='sarik', kiyafet='cubbe', ust='#2f6b4a', alt='#2f6b4a'), sultan=dict(kadin=True, stil='uzun', sac='#5a2f1f', bas='basortu', baskol='#a81c2a', kiyafet='elbise', ust='#a81c2a'))
def kazan(c, t): sh(c, lambda: blob(c, [(-150, -190), (150, -190), (130, -30), (0, 6), (-130, -30)]), '#5a5f66', off=(16, 0)); fl(c, lambda: ell(c, 0, -190, 152, 32), '#2a2a30', iw=6); c.save(); c.translate(60 * math.sin(t * 4), -190); cizgi(c, [(0, 0), (40, -230)], 24, INKC); cizgi(c, [(0, 0), (40, -230)], 14, '#a8743f'); c.restore()
P['kazan'] = kazan
SAH = [
    S(0, 'set', 'emre@290:bel/mutlu; ben@790:iki_el/gulme', 'ben'),
    S(3.0, 'konser', 'ben@540:yuz/mutlu', 'ben', yazi="LONDRA'DA GALA DAVETİ!", fx='yildiz'),
    S(7.3, 'avm', 'ben@540:dusun/mutlu', 'ben', balon=('ben', "Ne giyeyim, ne yapayım?!"), fx='kalp'),
    S(10.8, 'set', 'emre@290:dur/normal+>; ben@790:telefon/normal+<', 'ben', balon=('ben', "Çok isterdim ama o tarihte…")),
    S(16.8, 'set', 'emre@290:anlat/normal+>; ben@790:dur/normal+<', 'ben', balon=('ben', "Manisa'dan aradılar, mesir şenliği.")),
    S(21.9, 'sari', 'emre@540:dua/soku', 'ben', yazi="GÖZLERİ PARLADI!", fx=['yildiz', 'flas'], renk='#ffffff', zoom=1.12, cy=800),
    S(23.7, 'set', 'emre@290:dua/mutlu+>; ben@790:iki_el/soku+<', 'ben', balon=('ben', "Saçmalama! Hafsa Sultan mı olacağım?")),
    S(26.5, 'set', 'emre@290:dua/uzgun+>; ben@790:isaret_sol/kizgin+<', 'ben', balon=('ben', "O tarihte Londra'da galam var!")),
    S(28.7, 'set', 'emre@290:dua/agla+>; ben@790:yuz/soku+<', 'ben', balon=('emre', "Deme… Benim çocukluk hayalim!")),
    S(35.6, 'mor', 'efendi@540:yukari/mutlu', 'ben', yazi="HAYALİ: MERKEZ EFENDİ OLMAK!", fx='yildiz'),
    S(41.5, 'mavi', 'ben@540:bel/yorgun', 'ben', yazi="E NE YAPAYIM…", renk='#ffffff'),
    S(43.6, 'koy', 'efendi@290:selam/gulme; sultan@790:bel/yorgun', 'ben', yazi="LONDRA YERİNE MANİSA!", fx='flas', renk='#ff6a55'),
    S(49.2, 'koy', 'efendi@230,1300,.7:yukari/gulme; sultan@850,1300,.7:selam/mutlu', 'ben', fx='alkis', yazi="ÖYLE BİR KALABALIK YOK!"),
    S(53.0, 'koy', 'efendi@600,1240,.85:direksiyon/soku+t', 'ben', prop='at@560,1460,1.25; kazan@190,1460,.9', yazi="AT KİŞNİYOR, KAZAN BOŞ, O KARIŞTIRIYOR!", shake=4),
    S(60.1, 'koy', 'efendi@290:yuz/gulme; sultan@790:yuz/gulme', 'ben', yazi="LONDRA'DA BU KADAR GÜLEMEZDİK!"),
]
kur('7570814404053241096', 64.3, KIS, SAH, ("Londra'daki galaya gidecekti…", "KENDİNİ MESİR ŞENLİĞİNDE BULDU!"), "Arkadaşının hayali için neyden vazgeçtin?",
    dict(hesap='@komeditcom', anlatan='Demet Evgar', izl='369 bin', tur='Kendi set anısı', juri=[9, 9, 9, 10, 9, 10], kapak=45, serit='LONDRA YERİNE MANİSA',
         ozet="Londra'da film galası var ama rol arkadaşının çocukluk hayali Manisa'da Merkez Efendi olmak. Gerisi at, kazan ve kahkaha.", etiket=['#demetevgar', '#mesirmacunu', '#manisa', '#komikanılar']),
    fix={'çendikleri': 'şenlikleri', 'Hafta': 'Hafsa', 'konuştu': 'konuştun', 'galan': 'galam', 'gülmüyor': 'gülmezdik', 'mesire': 'mesir', 'hayal@34': 'hayali', 'şey@8': ''}, kes='oto')
