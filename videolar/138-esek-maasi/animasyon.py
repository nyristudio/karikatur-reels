import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup
KIS = dict(ben=dict(kiyafet='yelek', ust='#a8362e', stil='kisa', sakal='pala', ten='esmer', bas='kasket', baskol='#3a3a46'), mud=dict(kiyafet='takim', ust='#33415c', stil='tepekel', gozluk=True, yasli=True))
def p_esek(c, t):
    col = '#8f8a86'
    for k, q in enumerate((-110, -70, 80, 118)): _tup(c, [(q, -190), (q + 3, -14)], 34, col, 5)
    _tup(c, [(-150, -260), (-190, -190 + 10 * math.sin(t * 5))], 14, '#5a5450', 2); sh(c, lambda: blob(c, [(-160, -260), (-60, -305), (80, -300), (150, -260), (140, -170), (-140, -160)]), col, off=(18, 12))
    sh(c, lambda: blob(c, [(90, -270), (150, -400), (220, -430), (240, -390), (190, -300), (160, -210)]), col); a = .1 * math.sin(t * 6)
    for q in (0, 34): c.save(); c.translate(190 + q, -440); c.rotate(.1 + q * .012 + a); sh(c, lambda: blob(c, [(-16, 10), (-22, -60), (0, -124), (22, -60), (16, 10)]), col, off=(5, 0)); c.restore()
    sh(c, lambda: blob(c, [(160, -440), (240, -450), (330, -380), (322, -330), (250, -330), (180, -370)]), col); sh(c, lambda: blob(c, [(280, -400), (340, -374), (334, -326), (276, -328)]), '#e8e2da', off=(5, 4)); fl(c, lambda: ell(c, 232, -408, 13, 16), '#ffffff', iw=4); fl(c, lambda: ell(c, 236, -406, 7, 9), '#120a08'); fl(c, lambda: ell(c, 322, -362, 5, 7), '#3a2a26')
def p_esek_zengin(c, t): p_esek(c, t); kutu(c, 196, -428, 74, 34, '#1d1d24', 8, (3, 2), 4); cizgi(c, [(196, -414), (150, -424)], 7, '#1d1d24'); c.new_path(); c.arc(140, -290, 60, .2, 2.4); c.set_line_width(16); src(c, INKC); c.stroke(); c.new_path(); c.arc(140, -290, 60, .2, 2.4); c.set_line_width(9); src(c, '#ffd23f'); c.stroke()
P.update(esek=p_esek, esek_zengin=p_esek_zengin)
def kulak(c, t, d):
    for q in (-46, 46): c.save(); c.translate(270 + q, 560); c.rotate(q * .006 + .08 * math.sin(t * 5)); sh(c, lambda: blob(c, [(-22, 20), (-30, -70), (0, -150), (30, -70), (22, 20)]), '#8f8a86', off=(6, 0)); fl(c, lambda: blob(c, [(-10, 0), (-14, -60), (0, -110), (14, -60), (10, 0)]), '#e8b0a8'); c.restore()
SAH = [
    S(0, 'set', 'ben@270:isaret/normal+>', 'ben', prop='esek@690,1440,1.05'),
    S(6.4, lambda c: m_ofis(c, "GENEL MÜDÜRLÜK"), 'mud@540:tut/normal', 'ben', prop='masa_uzun@540,1130,.8; kagit@540,1000,.8', yazi="EŞEĞE GENEL MÜDÜR İMZALI İZİN!"),
    S(11.6, 'koy', 'ben@250:dua/normal+>', 'ben', prop='esek@690,1440,1.05', yazi="ÜSTELİK HANIM EŞEĞİYMİŞ!", fx='kalp@860,800'),
    S(13.2, 'sari', '', 'ben', prop='esek_zengin@430,1440,1.75', yazi="EŞEK: 250 BİN LİRA!", fx='para', renk='#ffffff'),
    S(15.4, 'mavi', 'ben@540:iki_el/uzgun', 'ben', yazi="BİZ: 12 BİN 500 LİRA", renk='#ffffff'),
    S(17.4, 'studyo', 'ben@540:anlat/sinsi', 'ben', balon=('ben', "Sanatçının değeri nedir? Bunu anlatıyorum!")),
    S(24.0, 'set', 'ben@270:bel/sinsi+>', 'ben', prop='esek_zengin@710,1440,1.0', yazi="BİLSEYDİK EŞEK KILIĞINA BİZ GİRERDİK!", fx='para', ek=kulak),
]
kur('7590688655337868565', 28.6, KIS, SAH, ("Filmde eşekle oynadı…", "EŞEK 20 KAT FAZLA KAZANDI!"), "İş yerinde senden çok kazanan kim?",
    dict(hesap='@o.anlatiyor', anlatan='Mahmut Tuncer', izl='425 bin', tur='Kendi set anısı', juri=[10, 9, 9, 10, 9, 9], kapak=14, serit='SANATÇININ DEĞERİ',
         ozet="Sete getirmek için genel müdür imzası gereken bir eşek ve bordro farkı: eşek 250 bin, sanatçı 12 bin 500.", etiket=['#mahmuttuncer', '#eşek', '#maaş', '#komikanılar']),
    fix={'hanvar': 'hanım', 'biliriz': 'bürünürdük', 'bilse': 'bilsek'})
