import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(stil='yan', sakal='kirli', gozluk=True, ust='#4b7fc7'), abla=dict(kadin=True, bas='basortu', baskol='#d98a4a', ust='#5a8a6a', kiyafet='onluk'))
def laptop(c, t, kirik=False):
    sh(c, lambda: poly(c, [(-130, 0), (130, 0), (110, -30), (-110, -30)]), '#9aa0aa', off=(0, 6)); kutu(c, -112, -190, 224, 162, '#33363f', 10); rr(c, -98, -176, 196, 134, 4); src(c, '#1a2a4a' if kirik else '#6fc0f0'); c.fill()
    if kirik: [cizgi(c, p, 4, '#dfe8f0') for p in ([(-20, -120), (-98, -170)], [(-20, -120), (60, -176)], [(-20, -120), (98, -90)], [(-20, -120), (10, -42)], [(-20, -120), (-90, -60)])]
P['laptop'] = laptop; P['laptop_kirik'] = lambda c, t: laptop(c, t, True)
SAH = [
    S(0, 'salon', 'abla@300:it/soku+>', 'ben', ek=lambda c, t, d: (c.save(), c.translate(720, 700 + min(690, 900 * d * d)), c.rotate(min(2.8, d * 3)), P['laptop'](c, t), c.restore()), fx='unlem'),
    S(3.1, 'salon', 'abla@290:dua/agla+>; ben@790:dur/soku+<', 'ben', balon=('abla', "Çok özür dilerim, yanlışlıkla oldu!")),
    S(8.4, 'salon', 'ben@350:yuz/soku+>', 'ben', prop='laptop_kirik@760,1440,1.5', yazi="BİLGİSAYARIN CAMI KIRIK!", renk='#ff6a55'),
    S(13.0, 'salon', 'abla@290:yuz/agla; ben@790:dua/uzgun+<', 'ben', yazi="KADIN ÜZGÜN, BEN ONA ÜZÜLDÜM"),
    S(18.4, 'salon', 'abla@290:dua/agla+>; ben@790:iki_el/mutlu+<', 'ben', balon=('ben', "Yok yok, garantisi var zaten!")),
    S(21.8, 'mor', 'ben@540:dusun/yorgun+d', 'ben', yazi="(ÖYLE BİR GARANTİ YOK…)"),
    S(26.0, 'salon', 'ben@540:isaret/normal', 'ben', prop='laptop@820,1100,1.1; masa@820,1440,1.0', yazi="BU SEFER EKRANI TAM AÇTIM"),
    S(30.0, 'salon', 'abla@290:bel/sinsi+>; ben@790:dur/soku+<', 'ben', balon=('abla', "Aaa! Bu sizin suçunuz!"), fx='flas'),
    S(33.2, 'salon', 'abla@290:isaret/kizgin+>; ben@790:yuz/soku+<', 'ben', balon=('abla', "Böyle yapsaydınız düşürmezdim!")),
    S(38.0, 'salon', 'abla@290:bagli/kizgin+>; ben@790:iki_el/uzgun+<', 'ben', yazi="BİR DE ÜSTE ÇIKTI!", fx='ofke@abla', renk='#ff6a55'),
    S(43.4, 'mutfak', 'abla@540:telefon/kizgin', 'ben', balon=('abla', "Ay yoksa ben yapar mıydım? Onun hatası!")),
    S(49.2, 'mutfak', 'abla@290:telefon/kizgin; ben@790:yuz/yorgun', 'ben', balon=('abla', "Açmamış işte onu, ben niye yapayım?")),
    S(52.6, 'mutfak', 'abla@370:telefon/sinsi+>; ben@690:dur/yorgun+<', 'ben', yazi="KULAĞIMIN DİBİNDE ANLATIYOR!"),
]
kur('7592735387068452114', 56.4, KIS, SAH, ("Bilgisayarımı düşürüp kırdı…", "SUÇLU BEN ÇIKTIM!"), "Haklıyken haksız çıktığın oldu mu?",
    dict(hesap='@swift.hoteltr', anlatan='Tunca Arslan', izl='139 bin', tur='Kendi evinden anı', juri=[9, 9, 9, 10, 9, 10], kapak=39.5, serit='BİR DE ÜSTE ÇIKTI',
         ozet="Temizlikte laptop kırılıyor, o üzülmesin diye \"garantisi var\" diyor. Bir hafta sonra suçlunun kendisi olduğunu öğreniyor.", etiket=['#temizlik', '#laptop', '#evhalleri', '#komikanılar']),
    fix={'şahat': 'şangır', 'yanlışlıklı': 'yanlışlıkla', 'kadın@27': 'kadına', 'böylesi': 'böyle', 'bunu@36': 'bunu', 'üstte': 'üste', 'yapar': 'yapar'})
