import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='yan', sac='#3a2a20', ust='#3f6fb0', kiyafet='gomlek', ten='bugday'), sp=dict(stil='tepekel', sac='#8a8580', kiyafet='takim', ust='#33415c', gozluk=True, yasli=True), a1=dict(stil='dik', ust='#ffd23f', kiyafet='forma'), a2=dict(stil='kivircik', ust='#ffd23f', kiyafet='forma', beden='sisman', sakal='biyik'), a3=dict(stil='yan', sakal='kirli', ust='#38a060', kiyafet='forma'), kiz=dict(kadin=True, stil='uzun', sac='#6b3a24', ust='#e07a9a', kiyafet='elbise'), mud=dict(stil='kisa', kiyafet='takim', ust='#5a5148', sakal='biyik'))
def eyfel(c, x=820, y=1160, k=1.0):
    c.save(); c.translate(x, y); c.scale(k, k); [cizgi(c, p, 16, '#6a5a4a') for p in ([(-130, 0), (-40, -260), (0, -640)], [(130, 0), (40, -260), (0, -640)], [(-84, -140), (84, -140)], [(-44, -260), (44, -260)], [(-22, -430), (22, -430)])]; c.restore()
def paris(c): m_sokak(c); eyfel(c, 800, 1190, 1.0)
def p_pankart(c, t): cizgi(c, [(-150, 0), (-150, -150)], 12, '#8a5a34'); cizgi(c, [(150, 0), (150, -150)], 12, '#8a5a34'); kutu(c, -200, -300, 400, 160, '#38a060', 8); fl(c, lambda: poly(c, [(-130, -220), (0, -282), (130, -220), (0, -158)]), '#ffd23f', iw=5); fl(c, lambda: ell(c, 0, -220, 38, 38), '#2f5fb0', iw=4)
def p_balon(c, t):
    for k, col in enumerate(('#e0331f', '#ffd23f', '#5a8fd0')): x = -70 + k * 70; y = -220 - (k % 2) * 50 + 8 * math.sin(t * 2 + k); cizgi(c, [(x, y + 50), (0, 0)], 4, '#6a6a74'); fl(c, lambda: ell(c, x, y, 44, 54), col)
P.update(pankart=p_pankart, balon=p_balon)
def canli(kisi_, yer, ad):
    def f(c, t, d):
        kutu(c, 0, 1240, 1080, 100, '#c0392b', 0, (0, 0)); yaz(c, "CANLI YAYIN: " + ad, 540, 1310, 56, '#ffffff', None)
    return f
SAH = [
    S(0, paris, 'ben@340:anlat/mutlu', 'ben', prop='mikrofon@620,1440,.8'),
    S(5.8, 'mor', 'a1@290:telefon/mutlu+>; ben@790:telefon/soku+<', 'ben', balon=('a1', "Doğum günü sürprizi yapacağız, gelsene!"), fx='unlem@ben'),
    S(9.0, 'salon_gece', 'kiz@540:dur/mutlu', 'ben', prop='balon@850,1100,1.1', yazi="SÜRPRİZ SENSİN!", fx='kalp'),
    S(10.6, 'mor', 'ben@540:telefon/uzgun', 'ben', balon=('ben', "Ben Fransa'dayım, her gün bağlantım var!")),
    S(17.0, 'mavi', 'a1@540:telefon/sinsi', 'ben', yazi="\"TELEFONDA 'FRANSA'DA' MI YAZIYOR KARDEŞİM?\"", renk='#ffffff'),
    S(25.1, 'ucak', 'ben@540:bel/sinsi', 'ben', prop='bavul@860,1440,.8', yazi="ATLADIM GELDİM, GÜNÜBİRLİK!", fx='yildiz'),
    S(27.6, 'yesil', 'a3@290:yukari/gulme; a1@790:yukari/gulme', 'ben', yazi="AMA O GÜN BREZİLYA ÇEYREK FİNALDE!", renk='#ffd23f', fx='flas'),
    S(30.4, 'salon_gece', 'ben@290:telefon/soku; a2@790:sus/soku', 'ben', prop='balon@980,1000,.9', yazi="KANAL ARIYOR: PARTİDEYİM!", fx='unlem@ben'),
    S(36.3, 'mor', 'mud@290:telefon/kizgin+>; ben@790:telefon/soku+<d', 'ben', balon=('mud', "Şanzelize'ye in, Brezilyalıları bul!")),
    S(43.1, 'sokak_gece', 'ben@540:iki_el/soku+d', 'ben', yazi="NASIL İNEYİM? KADIKÖY'DEYİM!", renk='#ff6a55', fx='flas'),
    S(45.2, 'salon_gece', 'a1@240:isaret/sinsi; a2@540:bel/gulme; a3@850:bel/sinsi', 'ben', balon=('a2', "Merak etme, biz Brezilya diye bağırırız!")),
    S(49.1, 'salon_gece', 'ben@540:dua/uzgun+d', 'ben', balon=('ben', "Kovarlar beni, sakın çaktırmayın!"), fx='su'),
    S(57.2, 'studyo', 'sp@540:dur/normal', 'ben', ek=canli(None, None, "STÜDYO"), yazi="TÜRKİYE'NİN EN CİDDİ SPİKERİ"),
    S(68.8, 'studyo', 'sp@540:anlat/normal', 'ben', ek=canli(None, None, "STÜDYO"), balon=('sp', "Fransa'da bu durum nasıl karşılanıyor?")),
    S(72.8, 'salon_gece', 'ben@300:telefon/mutlu+d; a1@700:yukari/gulme; a2@910:yukari/gulme', 'ben', prop='pankart@760,1300,.8', ek=canli(None, None, "PARİS (!)"), yazi="\"PARİS'TEN İYİ AKŞAMLAR!\"", fx=['nota@a1', 'nota@a2']),
    S(79.2, 'salon_gece', 'ben@540:yuz/soku+d', 'ben', yazi="BENİ BİTİRDİNİZ!", fx='su', renk='#ff6a55'),
    S(84.9, 'yesil', 'a1@240:yukari/gulme+y; a2@540:iki_el/gulme+y; a3@850:yukari/gulme+y', 'ben', yazi="SAMBA YAPIYORLAR ABİ!", renk='#ffd23f', fx=['nota@a1', 'nota@a3'], shake=3),
    S(89.9, 'salon_gece', 'a1@290:dusun/uzgun+>; a2@790:iki_el/uzgun+<', 'ben', balon=('a1', "Sesimiz az çıkıyor, evi inletelim!")),
    S(96.4, 'kirmizi', 'a1@240:yukari/gulme+t; a2@540:yukari/gulme+t; a3@850:yukari/gulme+t', 'ben', prop='pankart@540,1500,1.0', yazi="EV İNLEMEYE BAŞLADI!", renk='#ffffff', fx=['nota@a1', 'nota@a2', 'nota@a3'], shake=6),
    S(103.7, 'salon_gece', 'ben@790:telefon/soku+>yd; a1@200:yukari/gulme+>y; a2@440:yukari/gulme+>y', 'ben', yazi="KORİDORDA KOVALAMACA!", fx='hiz', shake=3),
    S(109.5, 'mor', 'ben@540:telefon/agla+d', 'ben', ek=canli(None, None, "PARİS (!)"), yazi="\"TARAFTARLAR OLDUKÇA TAŞKIN!\"", fx='su'),
    S(116.4, 'banyo', 'ben@540:telefon/agla+td', 'ben', ek=canli(None, None, "PARİS (!)"), yazi="EN SON BANYOYA KAPANDIM!", fx='flas'),
]
kur('7615379758796377352', 123.9, KIS, SAH, ("Paris'ten canlı yayındaydı…", "ASLINDA KADIKÖY'DEYDİ!"), "Patrona söylediğin en büyük yalan?",
    dict(hesap='@swift.hoteltr', anlatan='Acun Ilıcalı', izl='1,5 milyon', tur='Kendi muhabirlik anısı', juri=[10, 10, 10, 10, 10, 9], kapak=43.8, serit="PARİS DEĞİL, KADIKÖY",
         ozet="1998'de sevgilisinin doğum günü için gizlice İstanbul'a geliyor. Kanal canlı yayına bağlanınca arkadaşları Brezilyalı taraftar oluyor.", etiket=['#acunılıcalı', '#canlıyayın', '#dünyakupası', '#komikanılar']),
    fix={'geliyim': 'geleyim', 'cep@15': 'cep', 'telefonunu@15': 'telefonuyla', 'telefonunu@20': 'telefonunda', 'üçer': 'uçağa', 'dinaldi': 'finaldi', 'şanslarize': 'Şanzelize\'ye', 'Brezilyalı@38': 'Brezilyalı', 'taraftarlar@38': 'taraftarları', 'dedim@24': 'dedi', 'mi@44': 'Moda\'dayım', 'odadayım': '', 'Üslük': '', 'Pekir': '', 'Ulucalı': 'Ilıcalı', 'finali@67': 'finale', 'galiba': 'galibiyet', 'kaldı@76': 'aldı', 'finali@78': 'finale', 'razı': 'şey', 'yüzöküle': 'yüz akıyla', 'şaşırıyor': 'çıksın', 'taraftanlar': 'taraftarlar', 'el': '', 'Karşı\'ta': 'Paris\'te', 'kızları@110': 'coşkusu', 'Şandalize\'de': 'Şanzelize\'de', 'durumlar': 'durumda', 'Brezilya\'ya': 'Brezilya diye', 'hareketi': 'hareketi', 'yattım': 'attım'},
    kes='oto')
