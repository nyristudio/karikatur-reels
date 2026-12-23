import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(kiyafet='asker', ust='#5d6b3a', alt='#5d6b3a', stil='asker'), yon=dict(yasli=True, stil='kisa', sakal=None, gozluk=True, kiyafet='mont', ust='#6a4a3a', bas='sapka', baskol='#33333f'), kam=dict(stil='kisa', sakal='sakal', ust='#33333f', bas='sapka', baskol='#5a5a6a'), kiz=dict(kadin=True, stil='uzun', ust='#e07a9a', kiyafet='elbise'))
def p_papatya(c, t):
    for k, (x, y) in enumerate(((-40, -120), (0, -150), (42, -118), (-18, -96), (24, -90))):
        cizgi(c, [(x, y), (0, 0)], 7, '#4f8a4a')
        for j in range(8): a = j * math.tau / 8; fl(c, lambda: ell(c, x + 20 * math.cos(a), y + 20 * math.sin(a), 13, 8, a), '#ffffff', iw=2.5)
        fl(c, lambda: ell(c, x, y, 11, 11), '#ffd23f', iw=3)
def p_kamera(c, t):
    [cizgi(c, [(0, -230), (q, 0)], 14, '#33333f') for q in (-90, 0, 90)]; kutu(c, -110, -370, 200, 140, '#3a3a46', 14); kutu(c, 90, -340, 70, 80, '#23232b', 10); fl(c, lambda: ell(c, -70, -398, 38, 38), '#55555f', iw=5); fl(c, lambda: ell(c, 24, -398, 38, 38), '#55555f', iw=5); (int(t * 2) % 2) and fl(c, lambda: ell(c, -86, -344, 9, 9), '#ff3b30')
P.update(papatya=p_papatya, kamera=p_kamera)
SAH = [
    S(0, 'set', 'ben@540:selam/soku', 'ben', prop='kamera@880,1440,1.1'),
    S(4.0, 'set', 'yon@540:bel/kizgin', 'ben', yazi="YÖNETMEN KOMUTAN GİBİ BİR ADAM"),
    S(8.0, 'set', 'yon@290:bagli/kizgin+>; ben@790:dur/soku+<td', 'ben', yazi="BABAMDAN O KADAR KORKMAZDIM"),
    S(11.1, 'set', 'ben@290:tut/mutlu+>y; kiz@790:dur/mutlu+<', 'ben', prop='papatya@330,1010,1.2', yazi="KIZA PAPATYA VERECEĞİM", fx='kalp@kiz'),
    S(17.3, 'set', 'yon@540:yumruk/kizgin', 'ben', yazi="ARKADAN BAĞIRIYOR!", shake=5, prop='kamera@180,1440,1.0', fx='ofke'),
    S(20.4, 'set', 'ben@540:tut/soku+t', 'ben', prop='papatya@540,1010,1.3', yazi="\"BANA MI BAĞIRIYOR?\"", fx='soru'),
    S(22.6, 'kirmizi', 'yon@540:isaret/kizgin', 'ben', yazi="\"ÇİÇEĞİ YALA GEÇ!\"", renk='#ffffff', shake=7, fx='flas'),
    S(26.7, 'set', 'kam@420:isaret/normal+>', 'ben', prop='kamera@200,1440,1.1; papatya@850,1010,1.5', yazi="YANİ KAMERA YAKINDAN GEÇECEK"),
    S(31.0, 'mor', 'ben@540:tut/soku+d', 'ben', prop='papatya@540,1010,1.4', yazi="YALASAM MI, YALAMASAM MI?", fx='soru'),
    S(37.4, 'sari', 'ben@540:ic/kapali', 'ben', prop='papatya@590,830,1.1', yazi="ÇİÇEĞİ YALAMAYA BAŞLADIM!", renk='#ffffff'),
    S(39.0, 'set', 'kiz@200:dur/soku+>; ben@540:ic/kapali; kam@880:dur/soku+<', 'ben', prop='papatya@580,900,.95', yazi="HERKES SUSTU…"),
    S(41.2, 'set', 'yon@540:yuz/gulme', 'ben', yazi="KAHKAHA!", shake=5, fx='yildiz'),
    S(43.6, 'set', 'yon@290:isaret/kizgin+>; ben@790:tut/soku+<', 'ben', prop='papatya@790,1010,1.1', balon=('yon', "Asker! Ne yapıyor bu salak?!")),
    S(47.6, 'set', 'kiz@200:yuz/gulme; kam@540:yukari/gulme; yon@880:yuz/gulme', 'ben', yazi="SETE 1 SAAT ARA!", shake=3),
]
kur('7693509202181999893', 51.0, KIS, SAH, ("Yönetmen \"çiçeği yala geç\" dedi…", "O GERÇEKTEN YALADI!"), "Yanlış anlayıp rezil olduğun an hangisi?",
    dict(hesap='@o.anlatiyor', anlatan='Mehmet Kurt', izl='279 bin', tur='Kendi set anısı', juri=[10, 10, 10, 10, 9, 10], kapak=38, serit='KAMERAYA DİYORMUŞ!',
         ozet="İlk çekim, elde papatyalar, yönetmen arkadan bağırıyor: \"Çiçeği yala geç!\" Kameraya söylüyormuş. O ise düşünüp yalamaya başlıyor.", etiket=['#emretkomutanım', '#set', '#yanlışanlama', '#komikanılar']),
    fix={'Karsaltıbet': 'Kartal Tibet', 'arkada@43': 'arkadan', 'O@44': 'Bu', 'yıkıldım': 'yıkıldı', 'araya': 'araya', 'Saat@49': 'Bir saat'})
