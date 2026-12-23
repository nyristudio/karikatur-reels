import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(kadin=True, stil='uzun', sac='#23232b', ust='#33415c', kiyafet='mont'), hakim=dict(kadin=True, stil='bob', sac='#8a4a2a', ust='#7a1f2a', kiyafet='cubbe', gozluk=True), eski=dict(kiyafet='takim', ust='#5a5a6a', stil='yan', sakal='kirli'))
def m_mahkeme(c):
    c.rectangle(0, 0, W, 1210); c.set_source(lin(0, 0, 0, 1210, (0, '#e8d8b8'), (1, '#c9ae80'))); c.fill()
    [kutu(c, 40 + k * 260, 360, 220, 850, '#a8743f', 6, (14, 0), 5) for k in range(4)]; kutu(c, 250, 130, 580, 120, '#7a1f2a', 12); yaz(c, "ADALET", 540, 216, 78, '#ffe6b0'); c.rectangle(0, 1210, W, H); src(c, '#7a4a3a'); c.fill(); cizgi(c, [(0, 1210), (W, 1210)], 6, INKC)
def p_tokmak(c, t): a = -.9 + .9 * abs(math.sin(t * 5)); c.save(); c.rotate(a); cizgi(c, [(0, 0), (0, -240)], 26, INKC); cizgi(c, [(0, 0), (0, -240)], 16, '#8a5a34'); kutu(c, -80, -300, 160, 80, '#a8643a', 12); c.restore()
P['tokmak'] = p_tokmak
SAH = [
    S(0, m_mahkeme, 'ben@540:iki_el/normal', 'ben'),
    S(4.0, m_mahkeme, 'hakim@540:dur/normal+y', 'ben', yazi="HÂKİME HANIM GELDİ, HERKES AYAKTA"),
    S(9.2, m_mahkeme, 'eski@250:dur/normal+>; hakim@540,1300:bel/normal; ben@850:dur/normal+<', 'ben', prop='masa_uzun@540,1120,.5', yazi="TARAFLAR DİNLENDİ…"),
    S(13.4, 'kirmizi', 'hakim@540:dur_sag/normal', 'ben', prop='tokmak@830,1000,1.2', yazi="TAK TAK! BOŞANDINIZ!", renk='#ffffff', fx='flas', shake=6),
    S(16.2, m_mahkeme, 'hakim@290:dur/normal; ben@790:dur/uzgun+>y', 'ben', yazi="TAM ÇIKIYORUZ…"),
    S(20.0, m_mahkeme, 'hakim@290:dua/mutlu+>; ben@790:dur/soku+<', 'ben', yazi="HERKESİ AYAĞA KALDIRAN KADIN…", fx='kalp@hakim'),
    S(22.3, m_mahkeme, 'hakim@290:dua/gulme+>; ben@790:dur/soku+<', 'ben', balon=('hakim', "Kızım sizi çok seviyor, bir selfie!"), fx='kalp@hakim'),
    S(26.3, m_mahkeme, 'hakim@290:dur/mutlu+>; ben@790:yuz/soku+<', 'ben', balon=('ben', "Ben demin boşandım!")),
    S(28.3, m_mahkeme, 'hakim@290:dua/mutlu+>; ben@790:iki_el/soku+<', 'ben', balon=('hakim', "Biliyorum, ben boşadım! Ne olur!")),
    S(33.3, m_mahkeme, 'hakim@400:selam/gulme+>; ben@690:dur/soku+t', 'ben', yazi="KÜNDEYE ALDI BENİ!", shake=4),
    S(35.6, 'mavi', 'hakim@380:dur_sag/gulme; ben@720:dur/uzgun', 'ben', balon=('hakim', "Ama biraz gülümseyin!"), prop='telefon@560,640,.6', fx='flas'),
    S(39.6, 'mor', 'ben@540:dua/uzgun', 'ben', yazi="O FOTOĞRAFI BANA MAİL ATIN!"),
    S(44.9, 'mavi', 'hakim@380:dur_sag/gulme; ben@720:dur/agla', 'ben', yazi="ADI: ÇİLELİ TEBESSÜM", fx='flas', renk='#ffffff', prop='telefon@560,640,.6'),
]
kur('7514033904160935189', 51.0, KIS, SAH, ("Yeni boşanmıştı…", "HÂKİM SELFIE İSTEDİ!"), "O fotoğrafta sen nasıl gülümserdin?",
    dict(hesap='@komeditcom', anlatan='İrem Derici', izl='736 bin', tur='Kendi anısı (mahkeme)', juri=[10, 9, 10, 10, 9, 9], kapak=36.5, serit='ÇİLELİ TEBESSÜM',
         ozet="Son celse bitiyor, tokmak vuruluyor. Herkesi ayağa kaldıran hâkime hanım bir anda dönüp \"kızım sizi çok seviyor\" diyor.", etiket=['#iremderici', '#mahkeme', '#selfie', '#komikanılar']),
    fix={'topmak': 'tokmak', 'kündel': 'kündeye', 'gülümseyinden': 'gülümseyinden', 'attı@22': 'yaptı', 'adalet@38': 'Adalet', 'zorundayım': 'zorunda değilsin'})
