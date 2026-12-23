import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='yan', sakal='sakal', ust='#5b8f5b', kiyafet='gomlek'), kiz=dict(kadin=True, stil='uzun', sac='#6b3a24', ust='#7a5a9a', kiyafet='mont'), coc=dict(stil='dik', ust='#e8a53a', kiyafet='kapusonlu', gozluk=True, beden='zayif'), kap=dict(stil='tepekel', sakal='pala', ust='#8a6a4a', kiyafet='yelek', beden='sisman', bas='kasket', baskol='#5a5148'))
def p_agac(c, t): kutu(c, -36, -420, 72, 420, '#6b4a2a', 10); [sh(c, lambda x=x, y=y, r=r: ell(c, x, y, r, r * .86), '#3f7a45', off=(14, 12)) for x, y, r in ((-110, -480, 130), (110, -500, 140), (0, -620, 150))]
def p_minibus(c, t):
    b = 8 * abs(math.sin(t * 9)); c.translate(0, -b); kutu(c, -320, -280, 640, 230, '#f2efe6', 40); kutu(c, -320, -130, 640, 30, '#c0392b', 0, (0, 0), 4); [kutu(c, -280 + k * 140, -250, 112, 90, '#9ccbe8', 12, (4, 3), 5) for k in range(4)]; c.translate(0, b)
    for q in (-190, 190): fl(c, lambda: ell(c, q, -40, 54, 54), '#2b2b33'); fl(c, lambda: ell(c, q, -40, 22, 22), '#b9c2c9', iw=4)
P.update(agac=p_agac, minibus=p_minibus)
def fak(c): m_koy(c); kutu(c, 640, 760, 340, 400, '#d8cbb0', 6); [kutu(c, 676 + (k % 3) * 100, 800 + (k // 3) * 110, 64, 70, '#8fb8d0', 4, (0, 0), 4) for k in range(6)]; kutu(c, 770, 1050, 80, 110, '#5a4a3a', 4); tabela(c, "İLETİŞİM FAKÜLTESİ", 810, 700, 400, 80, '#33415c') if 'tabela' in globals() else None
SAH = [
    S(0, 'koy', 'ben@400:iki_el/normal', 'ben', prop='agac@880,1420,.8'),
    S(7.3, 'koy', 'ben@400:dusun/soku', 'ben', prop='agac@880,1420,.8', yazi="OKULU KUŞ UÇMAZ KERVAN GEÇMEZ YERE YAPMIŞLAR!", fx='soru@ben'),
    S(24.9, 'yatak', 'ben@540:yuz/yorgun', 'ben', yazi="GECE OYUNA DALMIŞIM…", fx='zz'),
    S(29.9, 'yatak_gun', 'ben@540:it/soku+t', 'ben', yazi="OTOBÜSE 15 DAKİKA!", fx='hiz', shake=3),
    S(38.2, 'sokak', 'ben@300:yukari/kizgin+>y', 'ben', prop='minibus@820,1520,.7', yazi="DUR! DUR! BURADAYIM!", fx='ofke@ben'),
    S(51.4, 'araba', 'kap@290,1560:direksiyon/mutlu; ben@790,1560:yuz/soku+d', 'ben', prop='torpido@540,1090', yazi="TARİHÎ TRANSİT, HER ZIPLAYIŞTA…", shake=7),
    S(61.8, 'kirmizi', 'ben@540:dua/agla+td', 'ben', yazi="ÇOK SIKIŞTIM!", renk='#ffffff', fx='su'),
    S(70.6, 'sokak_gece', 'kap@290:selam/mutlu+>; ben@790:dua/uzgun+<t', 'ben', balon=('ben', "Kaptan beni burada indir!")),
    S(72.4, 'koy_gece', 'ben@340:dur/sinsi+>', 'ben', prop='agac@760,1440,1.0', yazi="SAĞA BAK, SOLA BAK… ORTAM SAKİN", fx='soru@ben'),
    S(78.9, 'koy_gece', 'ben@760:dur/mutlu', 'ben', prop='agac@540,1500,1.5', yazi="AĞACIN DİBİNDE, 1. VİTESTE…", fx='yildiz@800,700'),
    S(85.7, 'sokak_gece', 'ben@540:bel/sinsi', 'ben', yazi="DERS BİTTİ, KAPIDA 150 KİŞİ"),
    S(94.7, 'sokak_gece', 'kiz@290:selam/mutlu+>; ben@790:bel/sinsi+<', 'ben', balon=('kiz', "Ben seni röportajdan tanıdım!"), fx='kalp@ben'),
    S(104.9, 'mor', 'ben@540:bel/mutlu', 'ben', yazi="KARİZMA: TAVAN!", fx='yildiz'),
    S(110.3, 'sokak_gece', 'kiz@200:dur/mutlu+>; ben@540:bel/sinsi+>; coc@880:isaret_sol/mutlu+<', 'ben', balon=('coc', "Abi ben seni tanıdım!")),
    S(115.9, 'sokak_gece', 'kiz@200:dur/mutlu+>; ben@540:anlat/sinsi+>; coc@880:dur/normal+<', 'ben', balon=('ben', "Röportajı diyorsun sanırım?"), fx='yildiz@ben'),
    S(118.5, 'kirmizi', 'coc@540:isaret/mutlu', 'ben', yazi="\"YOK ABİ, AĞACIN DİBİNE İŞİYORDUN!\"", renk='#ffffff', fx='flas', shake=6),
    S(121.1, 'sokak_gece', 'kiz@200:yuz/soku+>; ben@540:yuz/soku; coc@880:dur/mutlu+<', 'ben', yazi="GÖRDÜN, NİYE SÖYLÜYORSUN?!", fx='unlem@ben'),
    S(126.3, 'sokak_gece', 'kiz@290:bagli/tiksin+<; ben@790:dua/uzgun+<', 'ben', balon=('ben', "Karıştırdın, ben sabahtan beri okuldayım!")),
    S(131.3, 'mor', 'ben@540:yuz/agla', 'ben', yazi="REZİLLİK YEMİN EDİYORUM!", fx='su'),
]
kur('7622780466600414484', 135.1, KIS, SAH, ("Kız onu tanıdı, karizma tavandı…", "BİR ÇOCUK HER ŞEYİ BİTİRDİ!"), "En kötü anda kim foyanı çıkardı?",
    dict(hesap='@yolcubeg', anlatan='@yolcubeg', izl='76 bin', tur='Kendi başından geçen (halktan)', juri=[9, 10, 10, 10, 10, 8], kapak=119, serit='KARİZMA YERLE BİR',
         ozet="Okula yetişirken yolda çok sıkışıyor, bir ağaca sığınıyor. Ders çıkışı bir kızla konuşurken biri gelip gördüğünü söylüyor.", etiket=['#rezillik', '#üniversite', '#elazığ', '#komikanılar']),
    fix={'Mistoff': 'Kristof', 'Colombo': 'Kolomb', 'alanıyor': 'alanı yok', 'gömleğim': 'gömleğin', 'inikliyorum': 'ilikliyorum', 'İşim': 'Eşyam', 'ucucuna': 'ucu ucuna', 'Odama': 'Adama', 'yapacak': 'yapacak', 'şeyim': 'şey yok', 'yakalıyorum': 'yakalayayım', 'bak@51': 'bari', 'adıcılarısı': 'dışarısı', 'çakşadığında': 'savsadığında', 'iş': '', 'edip': '', 'ayacak': 'patlayacak', 'Ama@83.5': 'Ama gerçekten çok fena haldeydim.', 'de@36.2': 'da', 'Buraya': 'Durağa', 'çek': 'baktım', 'attım@73.5': '', 'attım@75': '', 'tutman': 'tutmam', 'vitesli': 'vitesle', 'Yer': 'Neyse', 'tüketiyor': 'tüketiyorum', 'Ardın': 'Yaktım', 'çakmaya': 'çakmağı', 'ay@98': 'ay', 'karizmi': 'karizma', 'ödeye': 'ödev', 'sala@115': '', 'anladın@117': 'anladım', 'mı@117': '', 'Ananı': 'A***ı', 'avradını': 'a***dını', 'Karbi': 'Harbi', 'uyumuş': 'uyumuşum', 'salıncakla': 'salıncakta'},
    kes='oto:0-11.75,24.85-45.85,48.0-53.1,54.55-135.1')
