import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(baba=dict(kiyafet='takim', ust='#8a2f3a', alt='#3a3a46', stil='kivircik', sac='#8a8580', sakal='biyik', kravat='#ffd23f'), neset=dict(kiyafet='gomlek', ust='#5a6a7a', stil='kisa', bas='kasket', baskol='#4a4a56'), anne=dict(kadin=True, stil='uzun', ust='#e8a0b8', kiyafet='elbise'))
def sahne_(c):
    m_konser(c)
    for x in (-10, 930): sh(c, lambda: blob(c, [(x, 0), (x + 160, 0), (x + 130, 500), (x + 170, 1260), (x - 10, 1260), (x + 10, 500)]), '#a82a2a', off=(16, 0))
def kulis(c):
    m_ofis(c); kutu(c, 700, 640, 300, 560, '#6a4a32', 8); yaz(c, "KULİS", 850, 740, 60, '#ffe6b0')
def bebek(c, t, d, n=1):
    for k in range(n):
        x = 540 + (k - (n - 1) / 2) * 430; c.save(); c.translate(x, 1050); c.scale(1.9, 1.9); c.rotate(.08 * math.sin(t * 4 + k)); sh(c, lambda: ell(c, 0, 60, 92, 120), '#9ad0f0'); sh(c, lambda: ell(c, 0, -60, 66, 62), '#f7d0b0', off=(8, 6)); [cizgi(c, [(q - 12, -62), (q + 12, -62)], 5, INKC) for q in (-24, 24)]; c.new_path(); c.arc(0, -40, 12, .2, 2.9); c.set_line_width(5); src(c, INKC); c.stroke(); c.restore()
SAH = [
    S(0, sahne_, 'baba@540:iki_el/normal', None, fx='alkis'),
    S(4.0, lambda c: m_hastane(c, "DOĞUMHANE"), 'anne@540:yuz/soku', None, yazi="ANNEM DOĞUMDA…", renk='#ffffff', fx='unlem'),
    S(7.8, sahne_, 'baba@540:dusun/uzgun', None, yazi="BABAM SAHNEDE, AKLI ANNEMDE", fx='alkis'),
    S(11.8, kulis, 'baba@300:dur/soku+>y; neset@790:dur/normal+<', None, yazi="OYUNDAN KULİSE KAÇIYOR", fx='hiz'),
    S(17.4, kulis, 'neset@290:dur_sag/normal+>; baba@790:sus/soku+<', 'baba', balon=('baba', "Ne oldu lan?!")),
    S(22.2, kulis, 'neset@290:iki_el/gulme+>; baba@790:yuz/mutlu+<', 'neset', balon=('neset', "Bir oğlun oldu!"), fx='kalp@baba'),
    S(23.7, sahne_, 'baba@540:yukari/gulme', None, yazi="SEYİRCİYE: \"BİR OĞLUM OLMUŞ!\"", fx='alkis'),
    S(28.6, sahne_, 'neset@180:isaret/normal+>; baba@700:iki_el/soku+<', None, yazi="20 DAKİKA SONRA…", fx='alkis'),
    S(32.0, sahne_, 'neset@200:anlat/mutlu+>; baba@700:bel/normal+<', 'neset', balon=('neset', "Abi, bir oğlun oldu!"), fx='alkis'),
    S(34.0, sahne_, 'neset@200:dur/sinsi+>; baba@700:anlat/yorgun+<', 'baba', balon=('baba', "Biliyorum, demin oldu ya!"), fx='alkis'),
    S(35.6, 'mavi', '', None, yazi="\"YOK ABİ… İKİZ!\"", ek=lambda c, t, d: bebek(c, t, d, 2), fx=['flas'], renk='#ffffff'),
    S(36.9, sahne_, 'baba@540:yukari/kizgin', None, balon=('baba', "Spotları kapatın!"), fx=['alkis', 'unlem']),
    S(40.7, sahne_, 'baba@540:yuz/gulme', None, yazi="IŞIĞI GÖREN GELİYOR!", ek=lambda c, t, d: (c.rectangle(-100, -100, 1300, 2200), src(c, '#0a0616', .28 * min(1, d * 2)), c.fill()), fx='alkis'),
]
kur('7588845696594283796', 43.0, KIS, SAH, ("Sahnedeyken \"oğlun oldu\" dediler…", "20 DAKİKA SONRA BİR DAHA!"), "Ailede ikiz var mı?",
    dict(hesap='@o.anlatiyor', anlatan='Behzat Uygur (babası Nejat Uygur)', izl='510 bin', tur='Aile anısı (baba)', juri=[10, 9, 10, 10, 9, 10], kapak=41.9, serit='IŞIĞI GÖREN GELİYOR',
         ozet="Nejat Uygur oyun oynarken oğlu dünyaya geliyor, seyirciyle paylaşıyor. 20 dakika sonra bir haber daha: ikizmiş!", etiket=['#nejatuygur', '#behzatuygur', '#tiyatro', '#komikanılar']),
    fix={'Şöyle': 'İki', 'Samsun\'la': 'Samsun\'da', 'dünyaya': 'dünyaya', 'tülahatçı': 'tuluatçı', 'şöyle': 'ikiz', 'sonra@0': 'sene'})
