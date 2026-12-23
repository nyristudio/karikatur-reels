import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='yan', sakal='sakal', ust='#7a5a9a', kiyafet='kapusonlu', beden='zayif'), kom=dict(stil='tepekel', sakal='pala', ust='#e8e2d4', kiyafet='gomlek', beden='sisman', yasli=True, bas='kasket', baskol='#5a5148'), sef=dict(stil='yan', bas='sef', sakal='biyik', ust='#f2efe6', kiyafet='gomlek'))
def p_makarna(c, t): fl(c, lambda: ell(c, 0, -20, 170, 40), '#f2efe6'); R = random.Random(2); [cizgi(c, [(R.uniform(-110, 110), -40 - R.uniform(0, 50)), (R.uniform(-110, 110), -50 - R.uniform(0, 60)), (R.uniform(-110, 110), -36)], 9, '#f0c04a') for k in range(16)]; fl(c, lambda: ell(c, 0, -90, 46, 18), '#c0392b', iw=4)
def p_pide(c, t):
    for j, (x, y, a) in enumerate(((0, 0, -.08), (10, -64, .06))):
        c.save(); c.translate(x, y); c.rotate(a); sh(c, lambda: poly(c, [(-210, -20), (-120, -62), (120, -62), (210, -20), (120, 18), (-120, 18)]), '#e0a04a', off=(10, 6)); fl(c, lambda: poly(c, [(-150, -20), (-100, -46), (100, -46), (150, -20), (100, 4), (-100, 4)]), '#fbf0c8', iw=4); [fl(c, lambda k=k: ell(c, -80 + k * 40, -22 + (k % 2) * 8, 11, 8), '#fffaf0', iw=3) for k in range(5)]; c.restore()
def p_ayran(c, t): kutu(c, -44, -130, 88, 130, '#fbfaf6', 14); fl(c, lambda: ell(c, 0, -130, 48, 22), '#ffffff'); [fl(c, lambda k=k: ell(c, -20 + k * 20, -138, 13, 10), '#ffffff', iw=3) for k in range(3)]
def p_seker(c, t): kutu(c, -90, -210, 180, 210, '#fbfaf6', 16); kutu(c, -90, -150, 180, 80, '#3f8fd0', 4, (4, 2)); yaz(c, "ŞEKER", 0, -94, 50, '#ffffff')
P.update(makarna=p_makarna, pide=p_pide, ayran=p_ayran, seker=p_seker)
def makarnalar(c, t, d):
    for k in range(3):
        if d > k * 1.1: c.save(); c.translate(230 + k * 310, 900 + (k % 2) * 60); c.scale(.85, .85); p_makarna(c, t); yaz(c, ("SABAH", "ÖĞLEN", "AKŞAM")[k], 0, 80, 62, '#ffd23f'); c.restore()
SAH = [
    S(0, 'mutfak', 'ben@540:dur/yorgun', 'ben', prop='makarna@540,1440,1.2'),
    S(4.7, 'mavi', '', 'ben', ek=makarnalar, yazi="MAKARNA, MAKARNA, MAKARNA!", renk='#ffffff'),
    S(14.3, 'mutfak', 'ben@540:yuz/agla', 'ben', prop='makarna@250,1440,.9; makarna@830,1440,.9', yazi="EVDE SADECE MAKARNA VAR"),
    S(17.2, 'sokak', 'kom@290:tut/mutlu+>; ben@790:dur/soku+<', 'ben', prop='pide@290,1080,.7', balon=('kom', "Kokmuştur oğlum, al yiyin!"), fx='kalp@ben'),
    S(24.7, 'sokak', 'kom@290:tut/mutlu+>; ben@790:selam/sinsi+<', 'ben', prop='pide@290,1080,.7', balon=('ben', "Yok abi sağ ol, tokuz.")),
    S(26.3, 'mor', 'ben@540:sus/agla', 'ben', yazi="(YALAN: İÇİM DIŞIMA ÇIKMIŞ!)", fx='su'),
    S(30.2, 'sokak', 'ben@540:tut/mutlu+ty', 'ben', prop='pide@540,1080,.9', yazi="HOPPALA HOPPALA! YANIYOR!", fx='hiz', shake=3),
    S(38.3, 'mutfak', 'ben@300:tut/mutlu+>', 'ben', prop='pide@780,1290,.9; ayran@300,1070,.9', yazi="AYRAN DA YAPTIM: TAM ORGANİZASYON!"),
    S(52.7, 'salon', 'ben@540,1480:tut/mutlu', 'ben', prop='masa@540,1500,1.0; pide@480,1270,.8; ayran@740,1270,.8', yazi="VİDEO AÇIK, PİDE HAZIR…", fx='kalp'),
    S(62.6, 'salon', 'ben@540:ic/mutlu', 'ben', prop='pide@600,900,.45', yazi="İLK ISIRIK…"),
    S(66.4, 'kirmizi', 'ben@540:yuz/tiksin', 'ben', yazi="ŞEKERLİ PEYNİRLİ PİDE?!", renk='#ffffff', fx=['flas', 'soru'], shake=6),
    S(73.0, 'mutfak', 'sef@540:tut/soku', 'ben', prop='seker@540,1130,.9', yazi="TUZ DİYE ŞEKER Mİ KOYDULAR?", fx='soru'),
    S(77.4, 'sari', 'kom@540:bel/gulme', 'ben', prop='pide@540,1440,1.1', yazi="MEĞER ORİJİNALİ ZATEN BUYMUŞ!", renk='#ffffff', fx=['flas', 'yildiz']),
    S(82.2, 'studyo', 'ben@540:isaret/kizgin', 'ben', prop='pide@830,1420,.8', yazi="EN KÖTÜ YEMEKLER LİSTESİNE GİRER!"),
    S(86.9, 'studyo', 'ben@540:iki_el/kizgin', 'ben', yazi="NİYE YAPARSINIZ? NİYE YERSİNİZ?", fx='ofke'),
    S(91.9, 'mor', 'ben@540:dua/uzgun', 'ben', yazi="ELAZIĞLILAR! GELECEK NESLE AKTARMAYIN!"),
    S(100.3, 'studyo', 'ben@540:bel/mutlu', 'ben', yazi="MUTFAĞINA SÖZÜM YOK AMA…"),
    S(104.0, 'kirmizi', 'ben@540:it/tiksin', 'ben', prop='pide@860,1300,.7', yazi="PİDE BU, TATLI DEĞİL!", renk='#ffffff', shake=2),
]
kur('7674673949103508754', 108.2, KIS, SAH, ("1 hafta makarna, komşudan pide geldi…", "İLK ISIRIKTA DONDU!"), "Elazığlılar, savunmanızı alalım?",
    dict(hesap='@yolcubeg', anlatan='@yolcubeg', izl='195 bin', tur='Kendi öğrencilik anısı (halktan)', juri=[9, 9, 9, 10, 10, 9], kapak=67.5, serit='TUZ YERİNE ŞEKER Mİ?!',
         ozet="Haftalarca makarna yiyen öğrenciye komşu sıcak pide veriyor. Ayran da hazır. İlk ısırıkta peynirin yanında şeker çıkıyor.", etiket=['#elazığ', '#pide', '#öğrencievi', '#komikanılar']),
    fix={'Hiç': '', 'yaptığımı': 'Yaptığımı', 'yordu': 'gördü', 'yiyin': 'yiyin', 'sırık': 'ısırık', 'Bu@36': 'Bir', 'girecek': 'girmedi', 'Ebe': 'Eve', 'bıktakla': 'bıçakla', 'İçtim': 'Geçtim', 'gömüyeceğim': 'gömeceğim', 'Dede': 'Bir de', 'Kural@84': 'Kesin', 'zirve': 'zirveyi', '-i': '', 'oturttum': 'örttüm', 'yapsam@85': 'yapsan'}, kes='oto')
