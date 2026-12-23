import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='yan', ust='#33415c', kiyafet='mont', gozluk=False), ort=dict(stil='tepekel', ust='#7a5a9a', kiyafet='gomlek', gozluk=True, beden='sisman'), yon=dict(kiyafet='takim', ust='#5a5a5a', stil='tepekel', yasli=True, sakal='biyik', gozluk=True), yon2=dict(kiyafet='takim', ust='#4a5a6a', stil='yan', kravat='#3f6fb0'))
def grafik(deger, k):
    def f(c, t, d):
        kutu(c, 150, 560, 780, 700, '#f7f2e8', 24); [cizgi(c, [(220, 1170 - j * 110), (870, 1170 - j * 110)], 4, '#d5cbb8') for j in range(5)]
        for j, (v, l, col) in enumerate((("1.5", "NORMAL", '#8a93a8'), (deger, "BİZ", '#e0331f'))):
            h = 440 * (float(v) / k) * ease(d / .8); x = 300 + j * 290; kutu(c, x, 1170 - h, 190, h + 2, col, 10, (16, 0)); yaz(c, v, x + 95, 1140 - h, 78, '#ffd23f'); yaz(c, l, x + 95, 1230, 46, INKC, None)
    return f
SAH = [
    S(0, 'studyo', 'yon@290:telefon/normal+>; ben@790:telefon/normal+<', 'ben'),
    S(4.3, 'studyo', 'yon@290:dua/mutlu+>; ben@790:dur/normal+<', 'ben', balon=('yon', "Sadece bu gecelik gelir misiniz?")),
    S(6.6, 'konser', 'ben@300:yukari/soku; ort@790:yukari/gulme', 'ben', yazi="ASIL SANATÇININ KASETİ YETİŞMEDİ!", fx='alkis'),
    S(10.7, 'konser', 'ben@300:iki_el/yorgun+d; ort@790:dur/yorgun+d', 'ben', yazi="45 DAKİKA OLDU 1 SAAT 45!", fx='alkis'),
    S(14.0, 'sari', 'ben@300:yukari/gulme; ort@790:yukari/gulme', 'ben', yazi="YILBAŞI REYTİNGİ: BİRİNCİYİZ!", fx=['yildiz@ben', 'yildiz@ort'], renk='#ffffff'),
    S(17.0, 'ofis', 'yon@230:anlat/mutlu+>; yon2@540:dur/normal+>; ben@870:bagli/sinsi+<', 'ben', balon=('yon', "Bu programı alacağız. Rakam?")),
    S(23.1, 'ofis', 'yon@290:dua/sinsi+>; ben@790:bagli/normal+<', 'ben', balon=('yon', "Pazarlık edelim…")),
    S(24.7, 'ofis', 'yon@290:dur/normal+>; ben@790:anlat/normal+<', 'ben', balon=('ben', "Etmeyelim, bu kıymetli bir iş!")),
    S(28.4, 'ofis', 'yon2@290:isaret/sinsi+>; ben@790:dusun/sinsi+<', 'ben', balon=('yon2', "Her 1,5 reytinge bir kat para! Var mısın?")),
    S(35.0, 'mor', 'ben@540:sus/sinsi', 'ben', yazi="GÜVENİYORSAN BUYUR…", fx='soru'),
    S(37.2, 'mavi', '', 'ben', ek=grafik("6", 9), yazi="3 REYTİNG = 2 KAT, 6 REYTİNG = 4 KAT", renk='#ffffff'),
    S(41.1, 'mavi', '', 'ben', ek=grafik("9", 9.4), yazi="9 REYTİNGLE BAŞLADIK! 6 KAT PARA!", renk='#ffd23f', fx=['flas', 'para']),
]
kur('7556986091195141396', 42.6, KIS, SAH, ("Kanal \"pazarlık edelim\" dedi…", "6 KAT FAZLA ÖDEDİLER!"), "Sen olsan o iddiaya girer miydin?",
    dict(hesap='@komeditcom', anlatan='Tolga Çevik ve Fırat Parlak', izl='942 bin', tur='Kendi iş anısı', juri=[9, 9, 10, 8, 9, 10], kapak=33, serit='EN PAHALI PAZARLIK',
         ozet="Bir gecelik çıkıp yılbaşı birincisi oluyorlar. Kanal fiyatı kırmak için reytinge bağlıyor; ilk bölüm 9 reyting alıyor.", etiket=['#tolgaçevik', '#reyting', '#pazarlık', '#komikanılar']),
    fix={'cizimiz': 'gecesi biz', 'ortalama@31': 'ortalama', 'da@32': '', 'başladım': 'başladık'})
