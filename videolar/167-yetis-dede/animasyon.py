import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='yan', sakal='sakal', ust='#5a6fd0', kiyafet='kapusonlu'), dede=dict(stil='kel', bas='sarik', baskol='#f7f3e8', sakal='uzunsakal', kiyafet='cubbe', ust='#f2efe6', yasli=True, ten='bugday'), sal=dict(stil='dik', ust='#c0392b', kiyafet='mont', beden='iri', sakal='kirli'), orh=dict(stil='kivircik', ust='#e8a53a', kiyafet='gomlek'), ibo=dict(stil='yan', ust='#5a9a5a', beden='zayif', sakal='biyik', bas='bere', baskol='#8a3a5a'), sam=dict(stil='kisa', ust='#7a5a9a', kiyafet='tisort'))
def cami(c):
    m_koy(c, True); kutu(c, 560, 800, 380, 330, '#7a7488', 6); fl(c, lambda: (c.arc(750, 800, 150, math.pi, 2 * math.pi), c.close_path()), '#5f6a88'); kutu(c, 960, 520, 60, 610, '#8a8498', 6); fl(c, lambda: poly(c, [(950, 520), (1030, 520), (990, 380)]), '#5f6a88'); kutu(c, 700, 980, 100, 150, '#3a3448', 8); [kutu(c, 600 + k * 240, 880, 60, 80, '#4a4460', 20) for k in range(2)]
def tas(c, t): fl(c, lambda: poly(c, [(-260, 0), (-220, -150), (-60, -220), (120, -190), (250, -90), (280, 0)]), '#6a6478')
def nur(x, y, k=1.0):
    def f(c, t, d):
        g = cairo.RadialGradient(x, y, 40, x, y, 420 * k); g.add_color_stop_rgba(0, 1, .96, .7, .55); g.add_color_stop_rgba(1, 1, .96, .7, 0); c.set_source(g); c.rectangle(0, 0, 1080, 1920); c.fill()
        for q in range(10): a = q * math.pi / 5 + t * .4; cizgi(c, [(x + 230 * k * math.cos(a), y + 230 * k * math.sin(a)), (x + 330 * k * math.cos(a), y + 330 * k * math.sin(a))], 9, '#ffe9a0')
    return f
def agac(c, t): kutu(c, -36, -420, 72, 420, '#4a3426', 10); [sh(c, lambda x=x, y=y, r=r: ell(c, x, y, r, r * .86), '#2f5a3a', off=(14, 12)) for x, y, r in ((-110, -480, 130), (110, -500, 140), (0, -620, 150))]
P.update(tas=tas, agac=agac)
UC = 'sal@220:%s; orh@540:%s; ibo@860:%s'
SAH = [
    S(0, 'sokak_gece', UC % ('bel/sinsi', 'dur/mutlu', 'selam/mutlu'), 'ben'),
    S(3.2, cami, 'ben@330:isaret/soku+>', 'ben', yazi="ESKİ CAMİNİN ALTINDA MI İÇECEKSİNİZ?!", fx='unlem@ben'),
    S(7.9, 'sokak_gece', 'ben@290:anlat/sinsi+>; sal@790:bagli/gulme+<', 'ben', balon=('ben', "Oğlum bak, Yetiş Dede var!")),
    S(10.7, 'mor', 'ben@290:sus/sinsi+>; sam@790:yuz/gulme+<', 'ben', yazi="PLAN: YETİŞ DEDE BEN OLACAĞIM!", fx='yildiz@ben'),
    S(18.2, 'sokak_gece', 'sal@540:yumruk/sinsi', 'ben', balon=('sal', "Biz ne dedeler gördük lan!")),
    S(24.6, 'banyo', 'dede@540:bel/sinsi', 'ben', yazi="SAKAL TAMAM, SARIK TAMAM!", fx=['flas', 'yildiz']),
    S(29.8, cami, 'dede@330:bagli/sinsi+>', 'ben', prop='tas@330,1500,1.0', yazi="TEPEDE BEKLİYORUM…"),
    S(46.6, 'koy_gece', UC % ('dur/normal', 'dusun/normal', 'dur/normal'), 'ben', yazi="YUKARI BAKAN YOK…"),
    S(50.1, 'mor', 'dede@540:yukari/kizgin', 'ben', ek=nur(540, 620, .9), yazi="\"İBLİSLEEER!\"", renk='#ffffff', fx='flas', shake=8),
    S(51.8, 'koy_gece', UC % ('yuz/soku+t', 'dur/soku+t', 'yuz/soku+t'), 'ben', yazi="FAR GÖRMÜŞ TAVŞAN GİBİ!", fx='unlem@orh'),
    S(56.6, 'koy_gece', 'sal@220:it/soku+>y; orh@540:yukari/soku+>y; ibo@860:it/soku+>y', 'ben', yazi="HERKES TOPUKLADI!", fx=['hiz', 'toz'], shake=4),
    S(64.5, 'sokak_gece', UC % ('dur/uzgun+t', 'yuz/soku', 'dua/soku+t'), 'ben', balon=('orh', "Gördüm ya, aklım gitti benim!")),
    S(73.1, 'sokak_gece', 'dede@330:it/sinsi+>; orh@770:dur/soku', 'ben', yazi="DUVARIN DİBİNDEN KOLUNU TUTTUM!", fx=['flas', 'unlem@orh'], shake=6),
    S(76.5, 'kirmizi', 'orh@540:yukari/agla+t', 'ben', yazi="ÇIĞLIK ÇIĞLIĞA!", renk='#ffffff', fx='su', shake=6),
    S(84.6, 'sokak_gece', 'sal@220:it/soku+>y; orh@540:yukari/agla+>y; ibo@860:it/soku+>y', 'ben', yazi="HEP BERABER AŞAĞI MAHALLEYE!", fx=['hiz', 'toz']),
    S(103.0, 'sokak_gece', 'ibo@290:anlat/soku+>; orh@790:dua/agla+<', 'ben', balon=('ibo', "Adamın yüzünden nur akıyordu ya!")),
    S(107.5, 'sokak_gece', 'ibo@290:yuz/soku+>; orh@790:isaret_sol/agla+<', 'ben', balon=('orh', "Nuru bırak, eve kaçalım!")),
    S(111.6, 'koy_gece', 'dede@330:bagli/sinsi+>', 'ben', prop='agac@760,1480,1.1; agac@120,1500,.8', yazi="ÇALILARIN ARASINDA PUSUDAYIM"),
    S(116.8, 'koy_gece', 'dede@250:yukari/kizgin+>; ibo@800:yuz/agla+<t', 'ben', ek=nur(250, 720, .5), balon=('ibo', "Hayır, olamaz!"), fx='flas', shake=4),
    S(120.8, 'mor', 'dede@540:isaret/kizgin', 'ben', ek=nur(540, 620, .9), yazi="\"HİÇBİR YERE KAÇMAYIN İBLİSLER!\"", renk='#ffffff', shake=5),
    S(125.4, 'koy_gece', 'dede@200:bel/kizgin+>; ibo@560:dua/agla+<t; orh@870:dua/agla+<t', 'ben', balon=('dede', "Beni yattığım yerde niye rahatsız ettiniz?")),
    S(130.4, 'koy_gece', 'dede@250:bagli/kizgin+>; ibo@790:dua/agla+<t', 'ben', balon=('ibo', "Hocam, cahillik ettim!"), fx='su@ibo'),
    S(134.3, 'koy_gece', 'dede@250:sus/gulme+>; orh@790:dua/uzgun+<', 'ben', balon=('orh', "Hocam benim dedem mollaydı, belki tanışırsınız!"), fx='flas'),
]
kur('7607215009977928968', 139.3, KIS, SAH, ("Arkadaşlarına \"evliya\" kılığında göründü…", "HEPSİ DUAYA DURDU!"), "Arkadaşlarına en büyük şakan neydi?",
    dict(hesap='@swift.hoteltr', anlatan='Güngör Cebeci', izl='3,6 milyon', tur='Kendi anısı (arkadaş şakası)', juri=[10, 10, 10, 10, 10, 8], kapak=122, serit='YETİŞ DEDE GELDİ',
         ozet="Gece gezen arkadaşlarını korkutmak için sakal ve sarık takıp tepeye oturuyor. Orhan'ın son savunması ise herkesi bitiriyor.", etiket=['#güngörcebeci', '#yetişdede', '#şaka', '#komikanılar']),
    fix={'tepehane': 'tepede', 'yetiş': 'Yetiş', 'dede@10': 'Dede', 'dede@15': 'Dede', 'fark': 'fark', 'ederim': 'etmez', 'kostümlerin': 'kostümcü', 'Kıyafette': 'Kıyafet de', 'herkesten': 'herkesle', 'Dedemin': 'Dedemin', 'kapıdığını': 'cübbesini', 'giydiniz': 'giydim', 'değil@29': '', 'mi@29.5': '', "Camil'in": 'Caminin', 'temel@30': 'tepesine', "nur'ya": '', 'Onu@79.5': 'Kolu', 'ben@79.7': 'bende', 'de@79.9': '', 'Tar': 'Far', 'tavşanlar': 'tavşan gibi', 'Açın': 'Kaçın', 'yakıştı': 'yakaladım', 'çığırı': 'çığlığı', 'yok@79': 'var', 'gideceğimiz': 'gidecekleri', 'toplanacak': 'toplanacaklar', 'dereden': 'dereden', 'Nuri': 'nuru', 'var@106': 'akıyor', 'çalların': 'çalıların', 'yaptım@126': 'yattığım', 'ya@126.8': 'yerde', 'da@127': '', 'rahatsızlanıyorum': 'rahatsız ettiniz', "Molla'yıydı": 'mollaydı', 'tanıştıyız': 'tanışırsınız', 'anlatıyor@103': 'anlatıyor', 'durmuştu': 'durmuşum'},
    kes='oto:0-31.95,46.65-68.95,70.85-72.85,73.2-88.0,103.05-139.3')
