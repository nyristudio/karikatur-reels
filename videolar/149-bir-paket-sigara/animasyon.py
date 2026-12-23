import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='yan', ust='#5a7a5a', kiyafet='gomlek', sakal='biyik'), usta=dict(stil='yan', ust='#8a5a3a', kiyafet='yelek', sac='#4a3a30', beden='zayif', bas='kasket', baskol='#6a5a44'), yon=dict(stil='kisa', sakal='sakal', gozluk=True, bas='sapka', baskol='#33333f', ust='#4a4a5a', kiyafet='mont'))
def duman(x, y, n=1):
    def f(c, t, d):
        for k in range(8 * n): ph = (t * .35 + k / (8 * n)) % 1; R = random.Random(k); fl(c, lambda: ell(c, x + R.uniform(-60, 60) * n + 40 * math.sin(t + k), y - 420 * ph, 30 + 60 * ph, 24 + 46 * ph), '#e8e6e2', .55 * (1 - ph))
    return f
def p_paket(c, t): kutu(c, -90, -200, 180, 200, '#f2efe6', 8); c.rectangle(-90, -200, 180, 70); src(c, '#c0392b'); c.fill(); [kutu(c, -76 + k * 27, -270 + (k % 3) * 16, 20, 80, '#fffaf0', 3, (3, 0), 4) for k in range(6)]; yaz(c, "20 ADET", 0, -60, 34, INKC, None)
P['paket'] = p_paket
SAH = [
    S(0, 'set', 'usta@290:anlat/normal+>; ben@790:dur/mutlu+<', 'ben'),
    S(2.5, 'set', 'usta@290:dur/uzgun+>; ben@790:anlat/uzgun+<', 'ben', yazi="KARŞILIKLI DERTLEŞME SAHNESİ"),
    S(5.0, 'mor', 'ben@540:iki_el/soku', 'ben', yazi="YAKIN PLAN? GENEL? HİÇ ANLAMIYORUM!", fx='soru'),
    S(8.8, 'set', 'usta@290:dur/normal+>; ben@790:bel/sinsi+<', 'ben', yazi="\"RAHAT OYUNCUYUM YA!\"", fx='yildiz@ben'),
    S(12.2, 'kirmizi', 'ben@540:ic/sinsi', 'ben', yazi="PROVADA YOKKEN SİGARA YAKTIM!", renk='#ffffff', ek=duman(600, 700), fx='flas'),
    S(16.8, 'set', 'usta@290:dur/yorgun+>; ben@790:anlat/mutlu+<', 'ben', yazi="BALLANDIRA BALLANDIRA…", ek=duman(790, 700)),
    S(21.3, 'set', 'yon@290:dur_sag/normal+>; ben@790:yukari/gulme+<', 'ben', balon=('yon', "Stop! Teşekkürler!")),
    S(24.5, 'set', 'usta@290:dur_sag/sinsi+>; ben@790:dur/mutlu+<', 'ben', balon=('usta', "Şimdi yandın oğlum!"), fx='unlem@ben'),
    S(26.8, 'sari', 'usta@290:isaret/gulme+>; ben@790:yuz/soku+<', 'ben', prop='paket@540,1440,1.2', yazi="YAKIN ÇEKİMDE BİR PAKET DAHA İÇECEKSİN!", renk='#ffffff'),
    S(30.5, 'set', 'ben@540:dur/agla+t', 'ben', prop='paket@860,1440,1.1', ek=duman(540, 640, 3), yazi="HAYATIMIN EN BÜYÜK DERSİ"),
]
kur('7692917841007283508', 32.1, KIS, SAH, ("Sahnede provasız sigara yaktı…", "KEMAL SUNAL: \"ŞİMDİ YANDIN!\""), "İşe yeni başlayınca ne hata yaptın?",
    dict(hesap='@24karee', anlatan='Zafer Algöz', izl='122 bin', tur='Kendi set anısı', juri=[9, 9, 9, 9, 9, 8], kapak=27.8, serit='USTADAN DERS',
         ozet="İlk rolünde rahat görünmek için doğaçlama sigara yakıyor. Aynı sahnenin yakın çekimleri olduğunu Kemal Sunal'dan öğreniyor.", etiket=['#kemalsunal', '#zaferalgöz', '#yeşilçam', '#komikanılar']),
    fix={'Sunal\'da': 'Sunal\'la', 'hocada': 'hoca da', 'Rahmet': 'Rahmetli', 'geçsinler': 'geçince', 'içecekler': 'içeceksin'})
