import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(kiyafet='takim', ust='#23232f', alt='#23232f', stil='yan', sakal='kirli'), abla=dict(kadin=True, stil='uzun', sac='#8a4a2a', ust='#c0392b', kiyafet='elbise'), unlu=dict(kiyafet='takim', ust='#5a7a9a', alt='#3f5a78', stil='dik', sac='#c9963f', beden='iri', kravat='#f0ece0'))
GALA = 'studyo'
SAH = [
    S(0, 'salon', 'abla@300:iki_el/mutlu+>; ben@790:dur/yorgun+<', 'ben', fx='kalp@abla'),
    S(4.6, 'salon', 'abla@300:it/kizgin+>; ben@790:iki_el/soku+<', 'ben', balon=('abla', "Beni direkt tanıştır!")),
    S(7.6, 'avm', 'ben@540:bel/sinsi', 'ben', yazi="SMOKİN, JİLET, 10 KİLO VERMİŞİM", fx='yildiz'),
    S(12.0, GALA, 'ben@230:isaret/mutlu+>; abla@540:dur/soku+>; unlu@870:selam/mutlu+<', 'ben', yazi="\"ABİ, ABLAM\"", fx='kalp@abla'),
    S(15.4, GALA, 'ben@230:dur/uzgun+>; abla@540:yuz/mutlu+>; unlu@870:dur/mutlu+<', 'ben', yazi="ABLAM BANA HİÇ BAKMADI", fx='kalp@abla'),
    S(18.0, GALA, 'ben@400:selam/normal+<y', 'ben', yazi="BAŞIMA GELECEĞİ BİLİYORUM, KAÇTIM"),
    S(20.5, GALA, 'ben@540:dusun/normal', 'ben', yazi="10 DAKİKA SONRA…", fx='soru'),
    S(25.5, 'sokak_gece', 'abla@540:ic/yorgun', 'ben', prop='bardak2@620,860', yazi="CAMIN DİBİNDE SEMT OTURUŞU"),
    S(33.4, 'sokak_gece', 'abla@300:ic/yorgun; ben@790:dusun/uzgun+<', 'ben', balon=('ben', "Bir şey oldu herhalde…"), fx='soru@ben'),
    S(37.8, 'sokak_gece', 'abla@300:bel/yorgun; ben@790:dur/uzgun+<', 'ben', balon=('ben', "Abla, iyi misin?")),
    S(40.3, 'kirmizi', 'abla@300:isaret/kizgin+>; ben@790:yuz/soku+<', 'ben', yazi="\"SEN ERKEK MİSİN YA?!\"", renk='#ffffff', fx=['flas', 'ofke@abla'], shake=5),
]
P['bardak2'] = lambda c, t: (sh(c, lambda: poly(c, [(-30, -70), (30, -70), (22, 0), (-22, 0)]), '#e8b94a', off=(6, 0), iw=5))
kur('7592970745030987028', 43.0, KIS, SAH, ("Ablamı hayran olduğu ünlüyle tanıştırdım…", "SONRA BANA DÖNDÜ!"), "Ablan sana en son ne dedi?",
    dict(hesap='@o.anlatiyor', anlatan='Atakan Çelik', izl='576 bin', tur='Kendi anısı (abla)', juri=[9, 9, 10, 10, 10, 9], kapak=41.2, serit='SEN ERKEK MİSİN?',
         ozet="Smokin giymiş, 10 kilo vermiş, jilet gibi. Ablasını Kıvanç Tatlıtuğ ile tanıştırıyor; ablası sonra kardeşine bakıp tek cümle kuruyor.", etiket=['#abla', '#kardeş', '#gala', '#komikanılar']),
    fix={'Tatlıtuğ\'u': 'Tatlıtuğ', 'ağırsız': 'arsız', 'söylüyor': 'söylediler', 'smokinimi': 'smokinimi', 'misin@40': 'misin ya'})
