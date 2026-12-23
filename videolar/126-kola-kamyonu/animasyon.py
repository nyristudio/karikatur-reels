import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(stil='kisa', ust='#d94f3d', kiyafet='cizgili', ten='esmer'), ark=dict(stil='dik', ust='#4f9a6a', ten='bugday'), ark2=dict(stil='kivircik', ust='#e8b94a', ten='esmer', beden='sisman'), bekci=dict(kiyafet='polis', ust='#5a5a4a', bas='kep', baskol='#5a5a4a', yasli=True, stil='kisa', sakal='biyik'))
def kamyon(c, t):
    kutu(c, -330, -420, 470, 330, '#d9241c', 14, (18, 10)); yaz(c, "KOLA", -95, -220, 120, '#ffffff', '#8a1410', 12); sh(c, lambda: blob(c, [(140, -90), (140, -330), (270, -330), (330, -210), (335, -90)]), '#f0ece2', off=(10, 8)); rr(c, 180, -300, 90, 90, 12); src(c, '#bfe3f2'); c.fill_preserve(); ink(c, 5); c.rectangle(-330, -100, 665, 30); src(c, '#33323c'); c.fill()
    for q in (-220, -60, 240): sh(c, lambda: ell(c, q, -56, 58, 58), '#2a2a32', off=(6, 5)); fl(c, lambda: ell(c, q, -56, 26, 26), '#c9ced4', iw=4)
def sise(c, t): sh(c, lambda: blob(c, [(-26, 0), (-30, -70), (-14, -130), (-12, -180), (12, -180), (14, -130), (30, -70), (26, 0)]), '#5a2416', off=(8, 0)); c.rectangle(-28, -84, 56, 40); src(c, '#d9241c'); c.fill(); kutu(c, -14, -196, 28, 18, '#e8e4da', 4, (3, 2), 4)
P['kamyon'] = kamyon; P['sise'] = sise
SAH = [
    S(0, 'sokak', 'ark@290:anlat/mutlu+>; ben@790:dur/soku+<', 'ben'),
    S(3.3, 'mor', 'ark@540:ic/mutlu', 'ben', prop='sise@630,800,.9', yazi="\"BİR İÇİYORSUN… BÖYLE BİR AAAH!\"", fx='yildiz'),
    S(10.2, 'sokak', 'ark@290:bel/sinsi; ben@790:dua/soku+<', 'ben', balon=('ben', "Sen kola içtin mi? Anlatsana!")),
    S(15.8, 'mavi', 'ark@540:iki_el/mutlu', 'ben', yazi="EYFEL KULESİ'Nİ ANLATIR GİBİ!", fx='yildiz', prop='sise@820,1440,2.4'),
    S(20.0, 'sokak', 'ben@900:yuz/soku+<', 'ben', prop='kamyon@420,1500,1.25', yazi="MAHALLEDE BİR KOLA KAMYONU…", fx='unlem@420,900'),
    S(25.3, 'sokak', 'ben@540,1560,.8:yukari/gulme; ark@230,1560,.8:yuz/soku; ark2@860,1560,.8:dua/mutlu', 'ben', arka='kamyon@540,1330,1.2', yazi="KOSKOCA KAMYON!"),
    S(29.4, 'sokak', 'bekci@800:bel/normal', 'ben', arka='kamyon@400,1330,1.1', yazi="BAŞINDA TEK BİR BEKÇİ"),
    S(32.0, 'koy', 'ben@200,1500,.72:dur/sinsi+>s; ark@430,1560,.72:dur/sinsi+>s; ark2@900,1540,.72:dur/sinsi+<', 'ben', arka='kamyon@600,1250,.9', yazi="BELGESELDEKİ SIRTLANLAR GİBİ…"),
    S(38.9, 'sokak', 'ben@180,1560,.72:tut/sinsi+>; bekci@540,1440,.8:dusun/uzgun; ark2@900,1560,.72:tut/sinsi+<', 'ben', arka='kamyon@540,1290,1.1', yazi="BİR DOLDU ORASI!"),
    S(41.8, 'sokak_gece', 'bekci@290:anlat/normal+>; ben@790:dur/sinsi+<', 'ben', balon=('bekci', "Benim gitmem gerek…")),
    S(45.9, 'sokak_gece', 'bekci@290:isaret/normal+>; ben@790:selam/mutlu+<', 'ben', balon=('bekci', "Kamyona mukayyet olursunuz?")),
    S(48.9, 'sokak_gece', 'ark@200:selam/gulme; ben@540:selam/sinsi; ark2@880:selam/gulme', 'ben', balon=('ben', "Olmaz mı dayım!")),
    S(50.5, 'sokak_gece', 'ark@200:ic/mutlu; ben@540:yukari/gulme; ark2@880:ic/mutlu', 'ben', arka='kamyon@540,1330,1.2', yazi="MAHALLE SABAHA KADAR GEĞİRDİ!", fx='kopuk@540,700', shake=5),
]
kur('7496892906012265736', 55.6, KIS, SAH, ("Kola kamyonunu mahalleye emanet ettiler…", "SABAHA KADAR GEĞİRDİLER!"), "İlk kolanı ne zaman içtin?",
    dict(hesap='@komeditcom', anlatan='Şoray Uzun', izl='808 bin', tur='Kendi mahalle anısı', juri=[10, 10, 10, 10, 9, 9], kapak=52, serit='KOLAYLA TANIŞMA GECESİ',
         ozet="Kola pahalı, içen anlatıyor, gerisi hayal ediyor. Derken mahalleye bir kola kamyonu kalıyor ve bekçinin mesaisi bitiyor.", etiket=['#eskigünler', '#mahalle', '#kola', '#komikanılar']),
    fix={'içeyim': 'içince', 'arka': 'ağır', 'işe': 'bir', 'ne@7': '', 'gidişinde': 'girişinde', 'akpabalar': 'akbabalar', 'yok@43': '', 'gerek@43': 'gerek', 'geyirdi': 'geğirdi'})
