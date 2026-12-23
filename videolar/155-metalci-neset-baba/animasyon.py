import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='uzun', sac='#23202b', sakal='top', ust='#2b2b33', kiyafet='tisort', ten='acik'), sim=dict(stil='kisa', sakal='sakal', ust='#8a6a4a', kiyafet='yelek'), ark=dict(stil='yan', sakal='biyik', ust='#a8743f', kiyafet='gomlek', ten='esmer'), kiz=dict(kadin=True, stil='bob', sac='#c0392b', ust='#5a4a7a', kiyafet='elbise'), ozan=dict(stil='yan', sac='#b8b2aa', sakal='biyik', ust='#5a5148', kiyafet='takim', yasli=True))
def p_gitar(c, t): c.rotate(-.5 + .05 * math.sin(t * 9)); fl(c, lambda: poly(c, [(-90, 60), (-20, 0), (-70, -80), (0, -40), (70, -80), (20, 0), (90, 60), (0, 30)]), '#c0392b'); kutu(c, -14, -330, 28, 300, '#3a2a22', 6); kutu(c, -26, -380, 52, 60, '#2b2b33', 8)
def p_saz(c, t): c.rotate(.75 + .03 * math.sin(t * 6)); fl(c, lambda: ell(c, 0, 0, 66, 92), '#a8642a'); fl(c, lambda: ell(c, 0, -4, 16, 16), '#4a2a16', iw=4); kutu(c, -11, -390, 22, 320, '#6b3f1f', 6); [cizgi(c, [(-5 + k * 5, 60), (-5 + k * 5, -380)], 2, '#f0e4c8') for k in range(3)]
def p_sise(c, t): kutu(c, -34, -170, 68, 170, '#dfeef2', 14); kutu(c, -14, -230, 28, 70, '#dfeef2', 6); kutu(c, -34, -110, 68, 60, '#3f6fb0', 2, (4, 0), 4)
def p_plaka(c, t): rr(c, -330, -160, 660, 170, 20); src(c, '#6b4a2a', .9); c.fill()
P.update(gitar=p_gitar, saz=p_saz, sise=p_sise)
SAH = [
    S(0, 'sokak', 'ben@540:bel/sinsi+y', 'ben', prop='gitar@860,1100,.8'),
    S(3.0, 'mor', 'ben@540:yumruk/kizgin', 'ben', prop='gitar@860,1180,1.0', yazi="FULL HARDCORE METALCİ!", fx='nota@ben', shake=2),
    S(8.8, 'kirmizi', 'ben@540:yukari/kizgin', 'ben', prop='gitar@870,1240,1.1', yazi="SAÇ BELDE, KÜPE, PİERCING, SON SES!", renk='#ffffff', fx=['nota@ben', 'ofke'], shake=4),
    S(15.2, 'sokak', 'sim@290:isaret/soku+>; ben@790:dur/kizgin+<', 'ben', balon=('sim', "Manyak mısın oğlum sen?")),
    S(16.8, 'sokak_gece', 'kiz@240:dur_sag/kizgin+<y; ben@740:dua/agla+<', 'ben', yazi="KIZ ARKADAŞIMDAN AYRILDIM…", fx='yildiz@ben'),
    S(22.5, 'yatak', 'ben@540:dusun/agla', 'ben', yazi="MELANKOLİK TAKILIYORUM", fx='nota@ben'),
    S(35.0, 'salon_gece', 'ark@290:selam/mutlu+>; ben@790:dur/uzgun+<', 'ben', yazi="ARKADAŞIN ARKADAŞI GELDİ"),
    S(41.3, 'salon_gece', 'ark@290:dur/normal+>; ben@790:iki_el/uzgun+<', 'ben', balon=('ben', "Kızdan ayrıldım, canım sıkkın…")),
    S(45.0, 'salon_gece', 'ark@290:anlat/kizgin+>; ben@790:dur/soku+<', 'ben', balon=('ark', "Kardeş, aşk acısı böyle mi çekilir?"), fx='unlem@ben'),
    S(50.0, 'sokak_gece', 'ark@300:isaret/normal+>y; ben@790:dur/normal+y', 'ben', balon=('ark', "Gel benimle!")),
    S(58.0, 'salon_gece', 'ark@230,1500:anlat/normal+>; ben@850,1500:dusun/uzgun+<', 'ben', prop='masa@540,1500,.9; sise@540,1240,.8', yazi="KURUMUŞ PEYNİR, KURUMUŞ SALAM…"),
    S(67.8, 'salon_gece', 'ark@230,1500:telefon/sinsi+>; ben@850,1500:bagli/normal+<', 'ben', prop='masa@540,1500,.9; sise@540,1240,.8', balon=('ark', "Sana şimdi bir şarkı açacağım.")),
    S(75.3, 'koy_gece', 'ozan@540:tut/kapali', 'ben', prop='saz@560,1120,1.0', yazi="NEŞET BABA BİR GİRDİ…", fx='nota@ozan'),
    S(79.3, 'mor', 'ben@540:yuz/agla', 'ben', yazi="ŞARKIYA MI GİRDİ, BANA MI?!", fx=['flas', 'nota@ben']),
    S(82.2, 'salon_gece', 'ben@290:dua/agla+>; ark@790:bel/mutlu+<', 'ben', balon=('ark', "Neşet Ertaş. Bizim toprağın adamı!")),
    S(87.1, 'sari', 'ben@540:it/agla', 'ben', prop='gitar@880,1440,.9', yazi="O GÜN BENİM METALCİLİK BİTTİ!", renk='#ffffff', fx='flas'),
    S(91.8, 'koy_gece', 'ben@540:tut/mutlu', 'ben', prop='saz@560,1120,1.0', yazi="NEŞET BABA'YLA TANIŞANA KADARDI", fx='nota@ben'),
    S(97.7, 'koy', 'ben@540:dua/kapali', 'ben', yazi="NUR İÇİNDE YAT NEŞET ERTAŞ"),
]
kur('7589313787656752404', 106.4, KIS, SAH, ("Kırşehir'de sert metalciydi…", "TEK ŞARKIDA BİTTİ!"), "Seni hangi türkü bitirir?",
    dict(hesap='@yolcubeg', anlatan='@yolcubeg', izl='114 bin', tur='Kendi başından geçen (halktan)', juri=[9, 10, 9, 10, 10, 9], kapak=80, serit='METALCİLİK BURAYA KADAR',
         ozet="Uzun saç, küpe, son ses metal. Kız arkadaşından ayrılınca bir tanıdık ona Neşet Ertaş açıyor ve o gün her şey değişiyor.", etiket=['#neşetertaş', '#kırşehir', '#metalci', '#komikanılar']),
    fix={'aç@72': 'aşk', 'Aldığımız': 'Kaldığımız', 'Kulşehir\'deyim': 'Kırşehir\'deyim', 'Üniversite@1': 'Üniversite', 'okuyor': 'okuyorum', 'Kaçlar': 'Saçlar', 'Tel@7': 'Kel', 'Tel': 'Kel', 'Boya': 'Bele', 'Kaçta': 'Kaşta', 'pirsi': 'piercing', 'Kul': 'Full', 'Arçenemi': 'Arch Enemy', 'Dimi': 'Dimmu', 'elimi': 'elime', 'Metalika\'nın': 'Metallica\'nın', 'Aşkı': 'Yan', 'Küçüküm': 'Takıldım', 'ben@51': '', 'Kırakı': 'Rakı', 'kaca': 'acısı', 'söylemi': 'böyle mi', 'Artaş': 'Ertaş', 'İçeri': 'Kırşehir\'e', 'Fatih\'e': 'Fatiha', 'çekiyor@46': 'çekiliyor'}, kes='oto:0-29.5,34.9-106.4')
