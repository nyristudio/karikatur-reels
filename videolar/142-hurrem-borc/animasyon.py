import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(kadin=True, stil='uzun', sac='#b8442a', ust='#2f7a6a', kiyafet='elbise', ten='acik'), tim=dict(kiyafet='mont', ust='#33415c', stil='yan', sakal='sakal', sac='#5a5450'), haciz=dict(kiyafet='takim', ust='#5a5a5a', stil='tepekel', gozluk=True, ten='acik'))
def deste(c, t): [kutu(c, -150 + (k % 2) * 160, -40 - (k // 2) * 34, 150, 60, '#8fc07a', 6, (5, 4), 5) for k in range(8)]; [yaz(c, "€", -75 + (k % 2) * 160, 8 - 3 * 34, 44, '#2f5a34', None) for k in range(2)]
P['deste'] = deste
OF = 'ofis'
SAH = [
    S(0, 'studyo', 'ben@540:iki_el/mutlu', 'ben'),
    S(5.2, OF, 'tim@290:anlat/normal+>; ben@790:dur/mutlu+<', 'ben', yazi="HÜRREM İÇİN SEÇMELER"),
    S(8.7, OF, 'tim@290:isaret/mutlu+>; ben@790:yuz/mutlu+<', 'ben', balon=('tim', "Hürrem sen olacaksın!"), fx='yildiz@ben'),
    S(10.8, OF, 'tim@290:iki_el/normal+>; ben@790:yuz/soku+<', 'ben', balon=('tim', "Belki 5 yıl burada yaşayacaksın!"), fx='unlem@ben'),
    S(13.0, 'mor', 'ben@540:dusun/soku', 'ben', yazi="BEN 5-6 HAFTALIK FİLM SANIYORUM!", fx='soru'),
    S(18.0, OF, 'tim@290:bel/mutlu+>; ben@790:iki_el/soku+<', 'ben', balon=('ben', "Haftaya mı?!"), shake=3),
    S(22.2, OF, 'tim@290:dusun/normal+>; ben@790:dua/uzgun+<', 'ben', balon=('ben', "Bir sıkıntım var… Borcum var.")),
    S(29.0, 'salon', 'haciz@260:tut/kizgin; ben@640:yuz/agla+>', 'ben', prop='tv@900,1440,.95; kagit@260,1010,.7', yazi="ALMANYA: ÖDEMEZSEN TV GİDER!", renk='#ff6a55'),
    S(37.6, OF, 'tim@290:anlat/normal+>; ben@790:dua/uzgun+<', 'ben', balon=('tim', "Ne kadar fazla olabilir ki?")),
    S(47.1, 'mavi', 'ben@540:yuz/uzgun', 'ben', yazi="10.000 EURO…", renk='#ffffff', fx='soru'),
    S(49.5, OF, 'tim@290:selam/normal+>y; ben@790:dua/agla+<', 'ben', balon=('tim', "5 dakika bekler misin?")),
    S(51.7, OF, 'ben@540:yuz/agla', 'ben', yazi="\"KESİN İPTAL EDECEK…\"", fx='soru'),
    S(55.1, OF, 'tim@270:it/mutlu+>; ben@820:yuz/soku+<', 'ben', prop='masa_uzun@540,1190,.62; deste@540,1190,1.0', yazi="MASAYA 10.000 EURO KOYDU!", fx=['flas', 'para'], renk='#8ff0a0', shake=4),
    S(61.0, 'sari', 'ben@400:yukari/gulme', 'ben', prop='tv@850,1440,1.0', yazi="\"NEREYE İMZA? TELEVİZYONU KURTARAYIM!\"", renk='#ffffff', fx='kalp@850,900'),
]
kur('7572677692013710599', 64.6, KIS, SAH, ("Hürrem rolü geldi ama haciz de geldi…", "MASAYA 10.000 € KOYDULAR!"), "Sen olsan imzayı atar mıydın?",
    dict(hesap='@komeditcom', anlatan='Meryem Uzerli', izl='436 bin', tur='Kendi anısı (hayatını değiştiren gün)', juri=[10, 9, 9, 9, 10, 10], kapak=56.5, serit='TELEVİZYONU KURTARAYIM',
         ozet="5-6 haftalık film sanıyor, 5 yıllık dizi çıkıyor. Almanya'daki borcunu söyleyince yapımcı beş dakika istiyor.", etiket=['#hürremsultan', '#meryemuzerli', '#muhteşemyüzyıl', '#hayathikayesi']),
    fix={'Hürem\'den': 'Hürrem\'den', 'Hürem': 'Hürrem', 'skintim': 'sıkıntım', 'Metrede': 'Getirdi', 'koydun': 'koydu', 'imzalıyım': 'imzalayayım', 'vermezdim': 'var dedi. Dedim', 'olacak@17': 'olacak', 'tane@51': 'saniye', 'bir@51': 'bir', 'talep': ''}, kes='oto')
