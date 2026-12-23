import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(kadin=True, stil='bob', sac='#8a3a24', ust='#4f7a9a', kiyafet='mont'), esi=dict(stil='yan', sakal='biyik', ust='#6a5a4a', kiyafet='mont', sac='#5a4a3a'), rec=dict(kiyafet='takim', ust='#7a2f3a', stil='yan', kravat='#ffd23f'))
M_ = 'masa_uzun@800,1130,.62'
SAH = [
    S(0, 'otel', 'ben@230:iki_el/uzgun; esi@540:dur/yorgun; rec@870:bagli/uzgun+<', 'ben', prop='bavul@390,1440,.8'),
    S(3.2, 'otel', 'ben@290:dur/mutlu+>; rec@800:dua/mutlu+<', 'ben', prop=M_, balon=('rec', "Sizi çok severim!"), fx='kalp@rec'),
    S(7.4, 'otel', 'ben@290:dua/mutlu+>; rec@800:sus/sinsi+<', 'ben', prop=M_, balon=('rec', "Bir rezervasyonu kaydırırım, oda sizin!")),
    S(12.0, 'otel', 'esi@290:dur/soku+>; rec@800:isaret_sol/kizgin+<', 'ben', prop=M_, balon=('rec', "Ama beyefendi için YOK!"), fx='unlem@esi'),
    S(14.2, 'otel', 'esi@200:dur/uzgun; ben@440:isaret/normal+>; rec@850:dur/normal+<', 'ben', prop='masa_uzun@870,1130,.5', balon=('ben', "Yok, biz beraber kalacağız!")),
    S(16.3, 'otel', 'esi@200:dur/normal; ben@440:dur/normal+>; rec@850:yuz/soku+<', 'ben', prop='masa_uzun@870,1130,.5', balon=('rec', "Öyle mi?!"), fx='flas'),
    S(18.0, 'otel', 'ben@290:dur/normal+>; rec@800:bagli/tiksin+<', 'ben', prop=M_, balon=('rec', "Müjdat Bey nasıllar?")),
    S(20.6, 'sari', 'esi@290:bel/mutlu; ben@790:isaret_sol/gulme+<', 'ben', yazi="\"MÜJDAT'LA DEĞİL, BU BEYLE EVLİYİM!\"", fx='kalp@esi', renk='#ffffff'),
    S(24.7, 'otel', 'esi@200:bagli/sinsi+>; ben@440:dur/gulme+>; rec@850:yuz/uzgun+<d', 'ben', prop='masa_uzun@870,1130,.5', yazi="\"ÖZÜR DİLERİM, BİZ ÖYLE BİLİYORDUK…\""),
]
kur('7587363941593009415', 29.4, KIS, SAH, ("Kocasıyla otele gitti…", "RESEPSİYON: \"BEYE ODA YOK!\""), "Seni kiminle evli sanıyorlar?",
    dict(hesap='@o.anlatiyor', anlatan='Perran Kutman', izl='614 bin', tur='Kendi anısı (otel)', juri=[9, 9, 10, 9, 9, 10], kapak=17, serit='DİZİDEKİ KOCASI SANDI',
         ozet="Oteller dolu, resepsiyoncu hayranı: \"Size oda var, beyefendiye yok!\" Meğer onu dizideki eşiyle evli sanıyormuş.", etiket=['#perrankutman', '#otel', '#perihanabla', '#komikanılar']),
    fix={'şey@1': '', 'resesyondaki': 'resepsiyondaki', 'adamların': 'adamların', 'dedi@23': 'dedim', 'dedi@26': 'dedim'})
