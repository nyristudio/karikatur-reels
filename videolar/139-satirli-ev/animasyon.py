import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(kiyafet='gomlek', ust='#e8e2d4', stil='yan', gozluk=True, sakal='kirli'), ab=dict(stil='kisa', ust='#4f7fb0', kiyafet='kapusonlu', sakal='sakal'), hanim=dict(kadin=True, bas='basortu', baskol='#7a1f3a', ust='#3f6fb0', kiyafet='hirka', yasli=True))
def atki(x, y, s=1.0):
    def f(c, t, d): c.save(); c.translate(x, y); c.scale(s, s); [(poly(c, [(-60 + 0, -300), (60, -300), (52, -262), (-52, -262)]), src(c, '#d9a01c'), c.fill_preserve(), ink(c, 5)), (poly(c, [(20, -270), (62, -270), (70, -60), (26, -60)]), src(c, '#a81c2a'), c.fill_preserve(), ink(c, 5)), (c.rectangle(24, -200, 42, 40), src(c, '#d9a01c'), c.fill()), (c.rectangle(26, -120, 42, 40), src(c, '#d9a01c'), c.fill())]; c.restore()
    return f
def p_satir(c, t): c.rotate(.4 * math.sin(t * 10)); kutu(c, -14, -20, 28, 120, '#7a4a2a', 8, (4, 3), 5); kutu(c, -60, -160, 130, 146, '#d5dce2', 8, (8, 0)); fl(c, lambda: ell(c, 44, -134, 9, 9), '#5a6068')
P['satir'] = p_satir
SAH = [
    S(0, 'studyo', 'ab@290:anlat/soku+>; ben@790:dur/normal+<', lambda t: 'ab' if t < 2.3 else 'ben'),
    S(3.0, 'studyo', 'ab@290:yuz/soku+>; ben@790:iki_el/gulme+<', lambda t: 'ab' if t > 5.5 else 'ben', balon=('ben', "Balkondan atladım, ikinci kat!"), fx='unlem@ab'),
    S(7.2, 'sokak', 'ben@540:bel/mutlu', 'ben', ek=atki(540, 1112, 1.0), yazi="\"GALATASARAY ATKISIYLA GİRİN!\"", renk='#ffd23f'),
    S(10.5, 'sokak', 'ben@540:selam/mutlu+y', 'ben', ek=atki(540, 1112, 1.0), yazi="EV SAHİBİ ÇOK SEVİYORMUŞ…"),
    S(12.4, 'kirmizi', 'hanim@540:bagli/kizgin', 'ben', yazi="MEĞER TRABZONSPORLUYMUŞ!", renk='#ffffff', fx=['flas', 'ofke'], shake=4),
    S(15.4, 'salon', 'ben@270:dur/soku+>; hanim@790:isaret_sol/kizgin+<', 'ben', ek=atki(270, 1112), balon=('hanim', "Yemin ettim, bu eve giremezsin!"), fx='ofke@hanim'),
    S(20.3, 'salon', 'ben@270:isaret/kizgin+>; hanim@790:bel/kizgin+<', 'ben', ek=atki(270, 1112), balon=('ben', "Hayır, gireceğim!")),
    S(21.8, 'salon', 'hanim@260:yumruk/kizgin+>y; ben@800:yukari/soku+>y', 'ben', prop='satir@465,700,1.0', yazi="SATIRI KAPTI, KOVALIYOR!", fx='hiz', shake=5, renk='#ff6a55'),
    S(24.0, 'sokak', '', 'ben', ek=lambda c, t, d: kisi(c, 540, 900 + min(560, 420 * d * d), 1.0, t, 0, poz='yukari', ifade='soku', yat=0, egik=.25 * math.sin(t * 6), golge=False, **KIS['ben']), yazi="BALKONDAN AŞAĞI!", fx='hiz'),
    S(26.0, 'studyo', 'ab@290:yuz/soku+>; ben@790:bel/gulme+<', lambda t: 'ab' if t < 26.7 else 'ben', balon=('ben', "Ne olur ne olmaz yani!")),
]
kur('7677186562915962130', 29.6, KIS, SAH, ("Çekime atkıyla girdi…", "EV SAHİBİ SATIRI KAPTI!"), "Senin evde hangi atkı yasak?",
    dict(hesap='@o.anlatiyor', anlatan='Mimar Selim Yuhay', izl='492 bin', tur='Kendi set anısı', juri=[10, 9, 9, 10, 10, 8], kapak=22.8, serit='YANLIŞ ATKI',
         ozet="\"Ev sahibi Galatasaraylı, atkıyla girin\" diyorlar. Kadın koyu Trabzonsporlu çıkınca çıkış kapısı balkon oluyor.", etiket=['#mimarselim', '#galatasaray', '#trabzonspor', '#komikanılar']),
    fix={'kattı': 'kattan', 'yeminle': 'yeminliyim'})
