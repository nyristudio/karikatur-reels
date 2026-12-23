import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='tepekel', sakal='biyik', ust='#7a5a3a', kiyafet='hirka', beden='sisman', yasli=True), sed=dict(stil='yan', ust='#e8a53a', kiyafet='forma', beden='iri'), sua=dict(stil='kivircik', ust='#c0392b', kiyafet='forma', sakal='kirli'), f3=dict(stil='kisa', ust='#e8a53a', kiyafet='forma', ten='esmer'), h1=dict(stil='yan', sac='#c9c5bf', kiyafet='takim', ust='#33415c', yasli=True), h2=dict(stil='tepekel', kiyafet='takim', ust='#5a5148', gozluk=True), hanim=dict(kadin=True, bas='basortu', baskol='#c0567a', ust='#6a4a7a', kiyafet='hirka'))
def tvek(acik, x=540, y=1180, k=1.0, zip_=False):
    def f(c, t, d):
        c.save(); c.translate(x, y); c.scale(k, k); kutu(c, -230, -330, 460, 330, '#33333f', 24); on_ = acik if isinstance(acik, bool) else (int(d * 1.3) % 2 == 0)
        rr(c, -196, -300, 392, 260, 14); c.set_source(lin(0, -300, 0, -40, (0, '#7fd0ff' if on_ else '#2a2a34'), (1, '#4a90d0' if on_ else '#15151c'))); c.fill()
        if on_: fl(c, lambda: ell(c, 0, -110, 190, 60), '#4fa85f', iw=0); fl(c, lambda: ell(c, 60 * math.sin(t * 3), -140, 24, 24), '#ffffff', iw=5)
        else: cizgi(c, [(-150, -260), (-60, -180)], 6, '#4a4a58')
        if zip_:
            for q in range(3): a = q * 2.1 + t * 3; cizgi(c, [(-300, -160 + q * 50), (-270, -190 + q * 50 + 12 * math.sin(a)), (-240, -150 + q * 50)], 9, '#ffe04a')
        c.restore()
    return f
def p_saat(c, t): kutu(c, -34, -250, 68, 210, '#5a3a22', 10); fl(c, lambda: ell(c, 0, -140, 84, 84), '#e8c04a'); fl(c, lambda: ell(c, 0, -140, 64, 64), '#22252e', iw=4); [kutu(c, -34 + (k % 3) * 26, -176 + (k // 3) * 24, 18, 14, '#c8ccd4', 3, (0, 0), 3) for k in range(9)]
def p_sarj(c, t): kutu(c, -150, -80, 300, 80, '#f2efe6', 14); n = int(t * 2) % 5; [kutu(c, -138 + k * 56, -68, 48, 56, '#38d060', 6, (0, 0), 3) for k in range(n)]
P.update(saat=p_saat, sarj=p_sarj)
SAH = [
    S(0, 'salon_gece', 'ben@540:dur/mutlu', 'ben'),
    S(5.0, 'salon_gece', 'sed@240:bel/mutlu; sua@560:bagli/sinsi; f3@870:dur/gulme', 'ben', yazi="FUTBOLCULARIN ODASINDA TOPLANDIK"),
    S(11.5, 'mor', '', 'ben', ek=tvek('yan', 540, 1240, 1.5), yazi="TELEVİZYON KENDİ KENDİNE AÇILIP KAPANIYOR!", fx='soru@540,640'),
    S(17.0, 'salon_gece', 'sed@290:bel/sinsi+>; ben@790:dur/soku+<', 'ben', balon=('sed', "Bunu ben yapıyorum abi. Elektrik oldu!"), fx='yildiz@sed'),
    S(26.0, 'salon_gece', 'sed@330:tut/sinsi+>; ben@740:tut/normal+<t', 'ben', prop='sarj@540,1480,1.1', balon=('sed', "Elimi tut, 5-10 dakika dur!"), fx='flas'),
    S(35.8, 'kirmizi', 'ben@300:isaret/sinsi+>', 'ben', ek=tvek(True, 790, 1240, .95, True), yazi="\"SES!\" DEDİM, AÇILDI!", renk='#ffffff', fx='flas'),
    S(39.6, 'mor', 'ben@300:isaret/kizgin+>', 'ben', ek=tvek(False, 790, 1240, .95, True), yazi="\"KAPAN!\" KAPANDI!", fx='flas'),
    S(45.3, 'mavi', 'ben@300:yukari/gulme+>', 'ben', ek=tvek('yan', 790, 1240, .95, True), yazi="BENDE DE ELEKTRİK VAR!", renk='#ffffff', fx='yildiz@ben'),
    S(49.3, 'sari', 'ben@540:bel/sinsi', 'ben', yazi="BUNU HOCALARA GÖSTERMELİYİM!", renk='#ffffff', fx='yildiz'),
    S(60.9, 'otel', 'ben@290:selam/mutlu+>; h1@620:dur/normal+<; h2@880:dur/normal+<', 'ben', balon=('ben', "Size marifetlerimi sergiliyorum!")),
    S(69.0, 'otel', 'ben@250:isaret/kizgin+>', 'ben', ek=tvek(True, 780, 1280, .95), yazi="KAPAN! KAPAN! KAPAN!", shake=3, fx='su'),
    S(74.5, 'otel', 'h1@290:dusun/soku+<; h2@620:yuz/soku+>', 'ben', balon=('h1', "Bu adama ne olmuş?!"), fx='soru@h2'),
    S(78.1, 'otel', 'ben@290:iki_el/uzgun+>; h1@790:dusun/uzgun+<', 'ben', balon=('h1', "Sana bir şey mi ettiler abi?")),
    S(83.0, 'mor', 'ben@540:dusun/sinsi', 'ben', yazi="\"TELEVİZYON ESKİ, ONDAN OLMUYOR!\"", fx='soru'),
    S(90.2, 'salon', 'ben@290:bel/sinsi+>; hanim@790:dur/normal+<', 'ben', balon=('ben', "Hanım, izle, marifetlerimi gösteriyorum!")),
    S(95.6, 'salon', 'ben@250:isaret/sinsi+>', 'ben', ek=tvek(True, 780, 1280, .9), yazi="KAPAN! AÇIL! SES!", shake=2),
    S(98.6, 'kirmizi', 'hanim@540:yuz/soku', 'ben', yazi="\"ÇOCUKLAR, BABANIZA BİR ŞEY OLDU!\"", renk='#ffffff', fx=['flas', 'unlem'], shake=5),
    S(105.1, 'sokak', 'sed@240:yuz/gulme+t; sua@560:yukari/gulme+t; f3@870:yuz/gulme+t', 'ben', yazi="SABAH HEPSİ KAPIDA BEKLİYOR!", fx=['yildiz@sed', 'yildiz@f3']),
    S(111.6, 'sokak', 'ben@290:iki_el/kizgin+>; sed@790:yuz/gulme+<t', 'ben', balon=('ben', "Rezil oldum! Evde de rezil oldum!"), fx='ofke@ben'),
    S(116.4, 'yesil', 'sua@300:dur_sag/sinsi', 'ben', prop='saat@760,1300,2.2', yazi="SUAT'IN SAATİ KUMANDAYMIŞ!", renk='#ffffff', fx=['flas', 'yildiz@760,700']),
]
kur('7638752482750909704', 125.6, KIS, SAH, ("Televizyonu \"elektriğiyle\" yönetti…", "EVDE HERKESİ KORKUTTU!"), "En çok neye inandırdılar seni?",
    dict(hesap='@swift.hoteltr', anlatan='Galatasaray kampının ağabeyi', izl='312 bin', tur='Kendi başından geçen (şaka kurbanı)', juri=[9, 10, 10, 9, 10, 10], kapak=46, serit='KAPAN DEDİM, KAPANDI!',
         ozet="Futbolcular onu televizyonu elektriğiyle yönettiğine inandırıyor. Önce hocalara, sonra evde hanımına gösteriyor ama televizyon kıpırdamıyor.", etiket=['#galatasaray', '#şaka', '#futbol', '#komikanılar']),
    fix={'Daltsaray\'da': 'Galatasaray\'da', 'Soat': 'Suat', 'çenirken': 'kendi kendine', 'yine@14': '', 'çiliyor': 'açılıyor', 'Afo': '', 'Apa': '', 'hafı': '', 'Çık@23': '', 'ucuzduma': 'Vücudumda', 'dolanacak': 'olacak', 'ak@33': 'bak', 'altta': 'alta', 'teröviz': 'televizyon', 'terövizyon': 'televizyon', 'metkiselinin': 'hepsinin eli', 'kaldırmış': 'havada', 'pata': 'pat', 'Saftin': 'Saftig', 'hozalara': 'hocalara', 'fazaların': 'hocaların', 'serciliyorum': 'sergiliyorum', 'kapılmaz': 'kapanmaz', 'iç': '', 'çıktı': '', 'gireriniz': 'girerim', 'olucularını': '', 'gülüyorlar': 'gülüyorlar', 'eski@84': 'eski', 'der': 'ler', 'etti': 'etti', 'diyor@85': '', 'peşime': 'tesise', 'suat': 'Suat', 'at': 'at', 'elime': 'elimi', 'ama@44': ''}, kes='oto')
