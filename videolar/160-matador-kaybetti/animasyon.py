import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='yan', kiyafet='takim', ust='#2f3f5f', kravat='#c0392b', beden='iri'), bul=dict(stil='kisa', sakal='biyik', kiyafet='takim', ust='#5a5148', kravat='#3f6fb0'), gar=dict(stil='yan', sakal='pala', ust='#f2efe6', kiyafet='gomlek', sac='#2a1a14'), adam=dict(stil='tepekel', beden='sisman', ust='#c0392b', kiyafet='takim', yasli=True, sakal='biyik'), kadin=dict(kadin=True, stil='topuz', beden='sisman', ust='#e8b94a', kiyafet='elbise', yasli=True))
def tabak(kac, w, h, col, x=540, y=1180, ates_=True, k=1.0):
    def f(c, t, d):
        c.save(); c.translate(x, y); c.scale(k, k)
        if ates_:
            for q in (-300, -190, 190, 300): a = 90 + 30 * math.sin(t * 11 + q); fl(c, lambda: poly(c, [(q - 40, 0), (q - 26, -a * .6), (q, -a * 1.5), (q + 26, -a * .6), (q + 40, 0)]), '#f0861f', iw=5); fl(c, lambda: poly(c, [(q - 18, 0), (q, -a * .8), (q + 18, 0)]), '#ffe07a', iw=0)
        fl(c, lambda: ell(c, 0, 20, 360, 60), '#b9c2c9'); fl(c, lambda: ell(c, 0, 12, 300, 42), '#dfe6ea', iw=4)
        for j in range(kac): xx = (j - (kac - 1) / 2) * (w * 2 + 16); sh(c, lambda: ell(c, xx, -h + 24, w, h), col, off=(-w * .16, -h * .14)); cizgi(c, [(xx - w * .4, -h * 1.3 + 24), (xx - w * .1, -h * 1.55 + 24)], max(3, w * .06), '#f8dcc0')
        c.restore()
    return f
def bayrak(c, t): [kutu(c, -540, -1440 + k * 60, 1080, 34, ('#d9241c', '#ffc81f', '#d9241c')[k], 0, (0, 0), 0) for k in range(3)]
P['bayrak'] = bayrak
LK = 'lokanta'
SAH = [
    S(0, 'ucak', 'ben@290:bel/mutlu+>; bul@790:dur/mutlu+<', 'ben', prop='bavul@540,1440,.9'),
    S(3.6, LK, 'ben@290:anlat/mutlu+>; bul@790:dur/normal+<', 'ben', balon=('ben', "Bülent abi, bir lokantaya gidelim!")),
    S(7.4, LK, 'adam@290:bel/mutlu; kadin@790:dur/mutlu', 'ben', yazi="YAN MASADA KELLİ FELLİ BİR ÇİFT"),
    S(15.7, 'mor', 'gar@540:yukari/mutlu', 'ben', yazi="IŞIKLAR SÖNDÜ… OLEY!", fx=['flas', 'nota@gar']),
    S(21.2, 'mor', '', 'ben', ek=tabak(2, 150, 160, '#b8643a', y=1100), yazi="KAVUN BÜYÜKLÜĞÜNDE İKİ PARÇA!", fx='yildiz@540,700'),
    S(30.0, LK, 'adam@290:tut/mutlu; kadin@790:ic/mutlu', 'ben', ek=tabak(2, 90, 100, '#b8643a', y=1400, k=.8, ates_=False), yazi="ÇATUR ÇUTUR, AFİYETLE YEDİLER"),
    S(41.2, LK, 'ben@290:dusun/soku+>; bul@790:iki_el/soku+<', 'ben', balon=('ben', "Bu ne ya? Kavun mu, et mi?"), fx='soru@bul'),
    S(50.4, LK, 'gar@290:dur_sag/sinsi+>; ben@790:dur/normal+<', 'ben', balon=('ben', "Garson! O neydi?")),
    S(53.5, 'kirmizi', 'gar@540:bel/sinsi', 'ben', yazi="\"BOĞA YUMURTASI!\"", renk='#ffffff', fx='flas', shake=4),
    S(56.6, LK, 'ben@290:anlat/mutlu+>; bul@790:yuz/soku+<', 'ben', balon=('ben', "Kırk yılda bir geldik, biz de yiyelim!")),
    S(62.7, LK, 'gar@290:tut/normal+>; ben@790:dua/uzgun+<', 'ben', prop='kagit@290,1050,.7', balon=('gar', "Bu akşam yok. Yarın sekizde gelin!")),
    S(69.4, LK, 'gar@290:tut/normal+>; ben@790:bel/sinsi+<', 'ben', prop='kagit@290,1050,.7', yazi="REZERVASYON TAMAM: İKİ KİŞİ!"),
    S(76.8, 'sokak_gece', 'ben@300:bel/sinsi+y; bul@790:dur/mutlu+y', 'ben', yazi="ERTESİ AKŞAM, ÇOK HAVALIYIZ", fx='yildiz@ben'),
    S(82.0, LK, 'ben@290:bagli/mutlu+>; bul@790:dusun/normal+<', 'ben', yazi="SAAT 9 OLDU…", fx='soru@bul'),
    S(88.5, 'mor', 'ben@290:yukari/gulme; bul@790:yukari/mutlu', 'ben', yazi="IŞIKLAR KISILDI, VER MÜZİĞİ!", fx=['flas', 'nota@ben', 'nota@bul']),
    S(92.4, 'mor', 'gar@540:tut/mutlu', 'ben', ek=tabak(0, 1, 1, '#000000', y=1180, k=.9), yazi="YANARLI DÖNERLİ GELİYOR!"),
    S(100.0, LK, 'ben@290:yukari/gulme; bul@790:dua/mutlu', 'ben', yazi="ÖMRÜMÜN İLK BOĞA YUMURTASI!", fx='kalp'),
    S(105.3, 'sari', '', 'ben', ek=tabak(2, 26, 32, '#8aa84a', y=1100, ates_=False), yazi="YEŞİL ERİK KADAR?!", renk='#ffffff', fx=['flas', 'soru'], shake=3),
    S(110.8, LK, 'gar@290:dur/uzgun+>; ben@790:iki_el/kizgin+<', 'ben', balon=('ben', "Bu ne lan, bu ne?!"), fx='ofke@ben'),
    S(112.7, LK, 'gar@290:dua/uzgun+>; ben@790:dur/soku+<', 'ben', balon=('gar', "Sorry… Bugün matador kaybetti!"), fx='flas'),
]
kur('7613148956083719432', 117.6, KIS, SAH, ("İspanya'da boğa yumurtası sipariş etti…", "TABAĞA NE GELDİ?!"), "Yurt dışında yediğin en garip şey?",
    dict(hesap='@swift.hoteltr', anlatan='Ahmet Çakar', izl='495 bin', tur='Kendi yurt dışı anısı', juri=[9, 10, 10, 10, 9, 9], kapak=22, serit='MATADOR KAYBETTİ',
         ozet="Yan masaya kavun büyüklüğünde bir yemek geliyor, onlar da ertesi akşama sipariş ediyor. Tabak gelince garsonun açıklaması bomba.", etiket=['#ahmetçakar', '#ispanya', '#lokanta', '#komikanılar']),
    fix={'kemi': 'hakemi', 'giyarmış': 'çağırmış', 'Şimdi@3.7': 'Akşam', 'yaşlandılar': 'yaşlarında', 'getirdiler@29': 'getirdiler', 'gibi@32': '', 'kalan': 'kalantor', 'tor': '', 'minyora': 'sinyora', 'senora': 'sinyora', 'Bizen': 'Biz', 'zerdemsi': 'zerde gibi', 'Garson@50': 'Garsona', 'eski@51': 'soralım', 'biz@52': '', 'bir@51': 'bir', 'alsan': 'alsak', 'orta': 'ordövr', 'öf': '', 'doğa': 'boğa', 'yanarlı': 'yanarlı dönerli', 'Ömr': 'Ömrü', 'yumurta@104': 'yumurtası', 'şüpheler': 'şu kadar', 'büyük@109': 'büyüklüğünde', 'günde@109': '', 'yaşımda': 'yaşım da', 'Matador': 'matador'}, kes='oto')
