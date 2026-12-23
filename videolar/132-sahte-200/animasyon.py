import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(stil='yan', sac='#8a5a34', ust='#8a4a9a', kiyafet='gomlek', sakal='top'), bey=dict(kiyafet='takim', ust='#33415c', stil='yan', sakal='kirli', ten='acik'), g1=dict(kiyafet='onluk', ust='#33333f', stil='kisa', sakal='biyik'), g2=dict(kiyafet='onluk', ust='#33333f', stil='tepekel', beden='sisman'), pompa=dict(kiyafet='gomlek', ust='#d94f3d', alt='#d94f3d', bas='sapka', baskol='#d94f3d', stil='kisa', ten='esmer', beden='zayif'))
def saz(c, x, y):
    c.save(); c.translate(x, y); c.rotate(-.9); kutu(c, -9, -330, 18, 260, '#7a4a2a', 5, (4, 0), 5); sh(c, lambda: blob(c, [(0, -90), (62, -20), (70, 60), (0, 120), (-70, 60), (-62, -20)]), '#c98b4e'); fl(c, lambda: ell(c, 0, 24, 15, 15), '#3a2216'); [cizgi(c, [(q, -320), (q, 90)], 2, '#f4efe2') for q in (-5, 0, 5)]; c.restore()
sz = lambda x: (lambda c, t, d: saz(c, x, 1010 + 6 * math.sin(t * 9)))
def p_200(c, t): c.rotate(-.12); kutu(c, -150, -80, 300, 150, '#e6a0b0', 10, (8, 6)); yaz(c, "200", 0, 26, 92, '#a83a5a', None)
P['ikiyuz'] = p_200
SAH = [
    S(0, 'studyo', 'ben@540:dusun/normal', None, fx='soru'),
    S(3.4, 'lokanta', 'ben@290:tut/mutlu; bey@790:dur/mutlu+<', 'ben', ek=sz(290), fx='nota@ben'),
    S(6.3, 'lokanta', 'ben@290:tut/normal+>; bey@790:anlat/sinsi+<', 'ben', balon=('bey', "Bozuğum yok. 200 taksam, 100 alsam?"), ek=sz(290)),
    S(9.0, 'lokanta', 'ben@290:selam/mutlu+>; bey@790:tut/sinsi+<', 'ben', prop='ikiyuz@560,960,.8', yazi="OLUR DEDİM", fx='para'),
    S(13.8, 'lokanta', 'ben@540:tut/gulme', 'ben', yazi="\"VAY ÇUBUKLUĞUM, ŞÖYLE ÇUBUKLUĞUM!\"", ek=sz(540), fx='nota'),
    S(17.1, 'lokanta', 'ben@540:yuz/soku', 'ben', prop='ikiyuz@540,1150,1.4', yazi="200 LİRA SAHTE ÇIKTI!", renk='#ff6a55', fx=['flas', 'unlem'], shake=5),
    S(21.1, 'lokanta', 'ben@540,1500:yuz/agla', 'ben', yazi="ELİM KOLUM TUTMADI"),
    S(22.9, 'lokanta', 'ben@540:telefon/kizgin', 'ben', balon=('ben', "Yakışıklının biri! Sahte 200!")),
    S(28.2, 'lokanta', 'g1@230:anlat/normal+>; ben@540:dur/agla; g2@860:selam/sinsi+<', 'ben', balon=('g1', "Moralini bozma ya!")),
    S(32.4, 'lokanta', 'g1@230:dur_sag/sinsi+>; ben@540:tut/uzgun; g2@860:bel/sinsi+<', 'ben', balon=('g1', "Ver sen o 200'ü, biz hallederiz!")),
    S(34.5, 'lokanta', 'g1@230:bagli/sinsi+>; ben@540:iki_el/normal; g2@860:bel/gulme+<', 'ben', balon=('g2', "Pompacıya geçiririz!"), fx='flas'),
    S(37.2, 'lokanta', 'g1@230:dur/soku+>; ben@540:iki_el/kizgin; g2@860:dur/soku+<', 'ben', balon=('ben', "Siz nasıl insansınız?!"), fx='ofke@ben'),
    S(39.2, 'sokak', 'pompa@540:tut/uzgun', 'ben', yazi="ASGARİ ÜCRETLİ BİR GARİBAN O!"),
    S(43.0, 'lokanta', 'g1@230:yuz/gulme; ben@540:isaret/kizgin; g2@860:yuz/gulme', 'ben', yazi="BIRAKIN BU İŞLERİ!", shake=3),
]
kur('7633007396171943188', 46.0, KIS, SAH, ("Sahte 200 liraya kandı…", "GARSONLARIN ÇÖZÜMÜNE BAK!"), "Eline sahte para geçse ne yapardın?",
    dict(hesap='@o.anlatiyor', anlatan='Hüseyin Kağıt', izl='515 bin', tur='Kendi anısı (sahne)', juri=[9, 9, 9, 9, 9, 9], kapak=18.5, serit='YAKIŞIKLI DOLANDIRICI',
         ozet="Sahnedeyken şık bir beyefendi 200 takıp 100 para üstü alıyor. Para sahte çıkınca garsonların teklifi daha da beter.", etiket=['#dolandırıcı', '#sahtepara', '#sahne', '#komikanılar']),
    fix={'sas': 'saz', 'olurum': 'olur mu', 'levan': 'elemana', 'yakışıklığın': 'yakışıklının', 'varım': 'var mı', 'yapacağınız': 'yapacaksınız', 'oluyor@41': 'o', 'yüzü': 'yüz'})
