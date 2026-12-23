import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(kadin=True, stil='uzun', sac='#c98a3a', ust='#7a1f3a', kiyafet='elbise'), koca=dict(kiyafet='takim', ust='#23232f', alt='#23232f', stil='dik', beden='iri'), model=dict(kadin=True, stil='atkuyrugu', sac='#4a2a1a', ust='#e8b94a', kiyafet='elbise', ten='bugday', beden='zayif'), k1=dict(kiyafet='takim', ust='#1a1a22', alt='#1a1a22', stil='kel', beden='sisman', ten='esmer', gozluk=True))
SAH = [
    S(0, 'sokak_gece', 'ben@300:isaret/kizgin+>; koca@790:dur/sinsi+>', 'ben'),
    S(2.6, 'sokak_gece', 'ben@300:bel/mutlu; koca@790:bel/mutlu', 'ben', yazi="JİLET GİBİ GİYİNMİŞİZ", fx='yildiz'),
    S(5.4, 'otel', 'model@540:bel/sinsi', 'ben', yazi="ÖNÜMÜZDE DÜNYACA ÜNLÜ MODEL!", fx=['flas', 'yildiz']),
    S(11.0, 'sokak_gece', 'ben@300:dur/mutlu+>; koca@790:dur/soku+>', 'ben', fx=['flas', 'alkis'], yazi="GAZETECİLER, MÜTHİŞ KALABALIK"),
    S(14.5, 'sokak_gece', 'ben@300:it/mutlu+>', 'ben', yazi="ELİNİ TUTUYORDUM…", fx='alkis'),
    S(17.1, 'kirmizi', 'ben@400:it/soku+>', 'ben', yazi="ELİM BOŞLUĞA GİTTİ! ADAM YOK!", renk='#ffffff', fx=['soru', 'flas'], shake=4),
    S(19.4, 'otel', 'model@250:dur/normal+<y; koca@740:it/mutlu+<y', 'ben', yazi="BİZİMKİ KAPTIRMIŞ GİDİYOR!", fx='kalp@koca'),
    S(26.0, 'otel', 'k1@280:bagli/kizgin; model@800:dur/sinsi', 'ben', yazi="HER BİRİ KULE GİBİ 2 KORUMA"),
    S(30.1, 'otel', 'k1@290:it/kizgin+>; koca@800:yukari/soku+>t', 'ben', yazi="KÜT DİYE DURDURDULAR!", shake=7, fx='unlem@koca', renk='#ff6a55'),
    S(37.0, 'otel', 'k1@290:bagli/kizgin+>; koca@790:isaret_sol/kizgin+<', 'ben', balon=('koca', "Don't touch me!")),
    S(41.4, 'mor', 'ben@540:yuz/kizgin', 'ben', yazi="\"SEN KİME DON'T TOUCH ME DİYORSUN?!\"", fx='ofke'),
    S(47.4, 'otel', 'model@290:dur/sinsi+>; koca@790:dur/soku+<', 'ben', yazi="MODEL DÖNDÜ, OZAN'A BAKTI…"),
    S(50.4, 'otel', 'model@290:selam/gulme+>; koca@790:dua/mutlu+<', 'ben', yazi="ÖPÜCÜK ATTI VE GİTTİ!", fx=['kalp@koca', 'kalp@model'], renk='#ff9ac0'),
    S(53.8, 'sari', 'koca@540:dua/kapali', 'ben', yazi="OZAN: MEST!", fx=['kalp', 'yildiz'], renk='#ffffff'),
    S(55.8, 'sokak_gece', 'ben@290:isaret/kizgin+>; koca@790:dur/mutlu+<', 'ben', balon=('ben', "İnsan karısını bırakır mı?!"), fx='ofke@ben'),
    S(61.4, 'sokak_gece', 'ben@290:bagli/kizgin+>; koca@790:iki_el/uzgun+<d', 'ben', balon=('koca', "Aşkım, seni oğlumuzla çekecektim!")),
    S(66.8, 'mavi', 'ben@540:iki_el/kizgin', 'ben', yazi="ÇOCUK OTELDE UYUYOR!", renk='#ffffff', fx='unlem'),
    S(73.6, 'otel', 'ben@290:yumruk/kizgin+>; koca@790:dua/kapali+<', 'ben', yazi="BEN BAĞIRIYORUM, O HÂLÂ MUTLU", fx=['ofke@ben', 'kalp@koca']),
    S(77.6, 'sari', 'koca@540:dua/gulme', 'ben', yazi="\"BANA DA ÜFLEDİ!\"", fx=['kalp', 'flas'], renk='#ffffff'),
]
kur('7510608099368111367', 80.0, KIS, SAH, ("Kocasının elini tutuyordu…", "ADAM MODELİN PEŞİNE TAKILDI!"), "Kocan yapsa ne yapardın?",
    dict(hesap='@komeditcom', anlatan='Ozan Tufan\'ın eşi', izl='717 bin', tur='Kendi anısı (eş, erkeklerin hâli)', juri=[10, 10, 10, 9, 10, 9], kapak=18.4, serit='İNSAN KARISINI BIRAKIR MI?',
         ozet="Otel kapısında dünyaca ünlü model yürüyor, kocası karısının elini bırakıp peşine takılıyor. Bahanesi ise bahane değil.", etiket=['#ozantufan', '#karıkoca', '#erkekler', '#komikanılar']),
    fix={'baktım@49': 'baktı', 'her@27': 'kocaman', 'gibi@28': 'gibi', 'Bellahadid\'in': 'Bella Hadid\'in', 'Bellahadid': 'Bella Hadid', 'kül': 'kule', 'kuyruk': 'koruma', 'kütlular': 'kütlettiler', 'olduğunda': 'Ozan\'a', 'baktım@51': 'baktı', 'Yaptı': 'Üfledi', 'Met': 'Mest', 'odana': 'Ozan\'a', 'Aren\'i': 'Aren\'le', 'diyor@34': 'diyor', 'kitli': 'kilitli'}, kes='oto:2.6-35.2,36.9-57.9,58.8-80')
