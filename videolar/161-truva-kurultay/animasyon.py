import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='yan', sakal='sakal', ust='#5a6fd0', kiyafet='kapusonlu'), dede=dict(stil='tepekel', yasli=True, sakal='pala', bas='takke', baskol='#f2efe6', ust='#7a6a52', kiyafet='yelek', gozluk=True), baba=dict(stil='kisa', sakal='biyik', ust='#4a7a6a', kiyafet='gomlek', gozluk=False), nine=dict(kadin=True, yasli=True, bas='basortu', baskol='#e8e2d4', ust='#8a5a7a', kiyafet='hirka'), asker=dict(stil='uzun', sac='#c98a3a', ust='#a8743f', kiyafet='yelek', ten='bugday'), kiz=dict(kadin=True, stil='uzun', sac='#e0b050', ust='#f2efe6', kiyafet='elbise'), vek=dict(stil='yan', kiyafet='takim', ust='#33415c'), vek2=dict(stil='tepekel', kiyafet='takim', ust='#5a5148', beden='sisman', sakal='biyik'))
def ekran(ic):
    def f(c, t, d):
        kutu(c, 60, 520, 960, 780, '#2b2b33', 30); rr(c, 100, 560, 880, 690, 12); c.save(); c.clip(); c.save(); c.translate(100, 560); c.scale(880 / 1080, 880 / 1080); c.translate(0, -560); ic(c, t, d); c.restore(); c.restore(); cizgi(c, [(400, 1360), (680, 1360)], 24, '#2b2b33')
    return f
def atli(c, t, d):
    BG['koy'](c); [(c.save(), c.translate((230 + k * 420 + 60 * math.sin(t * 2)), 1330 + 14 * abs(math.sin(t * 7 + k))), c.scale(1.0, 1.0), P['at'](c, t), c.restore()) for k in range(2)]; [(c.save(), c.translate(180 + k * 420, 960), c.rotate(.3 * math.sin(t * 6 + k)), P['kilic'](c, t), c.restore()) for k in range(2)]
def p_kumanda(c, t): kutu(c, -34, -170, 68, 170, '#3a3a44', 14); [fl(c, lambda j=j, q=q: ell(c, q, -36 - j * 32, 9, 9), '#e0331f' if j == 3 and q == 0 else '#c8ccd4', iw=2) for j in range(4) for q in (-16, 0, 16)]
P['kumanda'] = p_kumanda
SAH = [
    S(0, 'salon', 'ben@540:anlat/normal', 'ben', prop='tv@850,1440,.9'),
    S(7.3, 'salon', 'dede@540,1480:bagli/normal; ', 'ben', prop='kumanda@800,1440,1.0', yazi="DEDEM HABERLERE KİLİTLENMİŞ"),
    S(9.1, 'ofis', 'vek@290:yumruk/kizgin+>; vek2@790:yumruk/kizgin+<', 'ben', yazi="KURULTAYDA BÜYÜK KAVGA!", fx=['ofke@vek', 'ofke@vek2'], shake=4),
    S(14.7, 'salon', 'ben@290:dusun/uzgun+>; dede@790:bagli/kizgin+<', 'ben', prop='kumanda@960,1440,.8', yazi="KUMANDA DEDEDE, FİLM DVD'DE…"),
    S(24.5, 'mor', '', 'ben', ek=ekran(atli), yazi="2. CD DİREKT SAVAŞLA BAŞLIYOR!"),
    S(28.2, 'kirmizi', 'ben@540:sus/sinsi', 'ben', prop='kumanda@800,1040,1.0', yazi="ÇAKTIRMADAN AV TUŞU… YUTARSA!", renk='#ffffff', fx='yildiz'),
    S(40.0, 'salon', 'ben@290:sus/sinsi+>; dede@790:dur/normal+<', 'ben', prop='kumanda@400,1040,.6', yazi="TIK!", fx='flas'),
    S(44.6, 'salon', 'dede@290:yuz/soku+>; ben@790:dur/sinsi+<', 'ben', balon=('dede', "Ulan ne oldu?!"), fx='unlem@dede'),
    S(48.2, 'salon', 'dede@290:dur/soku+>; ben@790:isaret_sol/sinsi+<', 'ben', balon=('ben', "Dede ortalık karıştı, atlılar girdi!")),
    S(51.9, 'mor', '', 'ben', ek=ekran(atli), yazi="\"BUNLARIN KILICI VAR ULAN!\"", shake=3, fx='flas'),
    S(57.0, 'mor', '', 'ben', ek=ekran(lambda c, t, d: (BG['koy'](c), ciz_iki(c, t))), yazi="KIZI KAÇIRIYORLAR!"),
    S(61.4, 'salon', 'dede@290:isaret/kizgin+>; ben@790:sus/sinsi+<', 'ben', balon=('dede', "Ulan o karı kim?!")),
    S(63.1, 'salon', 'dede@290:yuz/soku+>; ben@790:iki_el/sinsi+<', 'ben', balon=('ben', "Genel başkanın karısı dede!"), fx=['unlem@dede', 'flas']),
    S(66.2, 'kirmizi', 'dede@540:yumruk/kizgin+t', 'ben', yazi="\"BÖYLE SİYASET Mİ OLUR ULAN?!\"", renk='#ffffff', fx='ofke', shake=5),
    S(76.1, 'koy', 'dede@540:yukari/kizgin+y', 'ben', yazi="SÖVE SÖVE DIŞARI ÇIKTI!", fx='ofke'),
    S(81.5, 'salon_gece', 'dede@290:anlat/kizgin+>; baba@790:dur/normal+<', 'ben', balon=('dede', "Kurultayda birbirlerini kırdılar!")),
    S(94.6, 'salon_gece', 'dede@290:iki_el/kizgin+>; baba@790:iki_el/soku+<', 'ben', balon=('baba', "Baba ne kılıcı, ne ölmesi?!")),
    S(102.1, 'salon_gece', 'dede@290:yukari/kizgin+>; baba@790:yuz/soku+<', 'ben', prop='at@540,1480,.55', balon=('dede', "Atlarla içeri girdiler!"), fx='toz'),
    S(105.6, 'salon_gece', 'dede@290:isaret/kizgin+>; baba@790:yuz/soku+<', 'ben', balon=('dede', "Genel başkanın karısını kaçırdılar, haberin yok!"), fx='unlem@baba'),
    S(112.1, 'salon_gece', 'nine@290:sus/gulme+>; dede@790:dur/soku+<', 'ben', balon=('nine', "Güngör sana şaka yaptı, o film!")),
    S(116.4, 'kirmizi', 'dede@290:isaret/kizgin+>; ben@790:yuz/gulme+<', 'ben', yazi="\"ULAN SENİ KİTAPSIZ!\"", renk='#ffffff', fx=['flas', 'ofke@dede'], shake=4),
]
def ciz_iki(c, t):
    kisi(c, 330 + 40 * math.sin(t * 2), 1330, .85, t, poz='tut', ifade='sinsi', yuru=True, **KIS['asker']); kisi(c, 720 + 40 * math.sin(t * 2), 1330, .8, t, poz='yukari', ifade='soku', **KIS['kiz'])
kur('7610551567682506002', 119.2, KIS, SAH, ("Haberleri gizlice filme çevirdi…", "DEDESİ GERÇEK SANDI!"), "Dedene yaptığın en büyük şaka?",
    dict(hesap='@swift.hoteltr', anlatan='Güngör Cebeci', izl='1,5 milyon', tur='Kendi anısı (dede)', juri=[10, 10, 10, 10, 10, 8], kapak=63.6, serit='ATLILAR KURULTAYDA',
         ozet="Dedesi televizyonda kurultay kavgası izlerken gizlice Truva filmini açıyor. Dede akşam babaya atlıları ve kaçırılan kadını anlatıyor.", etiket=['#dedem', '#truva', '#güngörcebeci', '#komikanılar']),
    fix={'Frumtay\'ında': 'kurultayında', 'Aklılar': 'Atlılar', 'aklılar': 'atlılar', 'matlılar': 'matlılar', 'gidiyom': 'gideyim', 'basıyom': 'basayım', 'PCD\'ye': 'DVD\'ye', 'CD\'ye@28': 'DVD\'ye', 'Burdan': 'Buradan', 'Aşin': 'Aşil', 'abi@61': 'o', 'karı@61': 'karı', 'karıdan': 'karıdan', 'Lan@76': '', 'kardeş@76': 'Dedem', 'o@77': 'bir', 'Dedemden': 'Dedemle', 'köpekin': 'köpeğin', 'dırdı': 'kırdı', 'vey': 'ne', 'mırıcına': 'mılıcınan', 'kılıcına': 'kılıcınan', 'ölmesin': 'ölmesi', 'Atlanan': 'Atlarınan', 'düğünün': 'dünyadan', 'abi': 'abi', 'aba': 'aba', 'kitapsızım': 'kitapsızın', 'Olan': 'Ulan', 'oldu@117': 'oğlu'}, kes='oto')
