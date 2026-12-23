import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(kenan=dict(kiyafet='mont', ust='#2f2f3d', alt='#2a2a34', stil='dik', sakal='kirli'), kadin=dict(kadin=True, stil='uzun', sac='#7a3b22', ust='#d94f6a', kiyafet='tisort'),
           ebe=dict(kadin=True, stil='topuz', gozluk=True, kiyafet='doktor', ust='#f7f9fa', alt='#7fb8d8'))
SAH = [
    S(0, 'konser', 'kenan@540:anlat/mutlu', 'kenan', prop='mikrofon@400,1440,1.05', fx=['nota', 'alkis']),
    S(1.6, 'konser', 'kadin@270:dur_sag/normal+>; kenan@800:dur/mutlu', 'kenan', prop='kagit@395,900,.6', fx='alkis', yazi="ÖNDEN BİR KADIN KÂĞIT UZATIYOR"),
    S(6.4, 'konser', 'kenan@620,1400:bel/yorgun+>; kadin@330,1520:it/kizgin+>', 'kenan', yazi="İSTEK ŞARKI SANDIM", fx='alkis'),
    S(8.6, 'konser', 'kadin@330,1560:it/kizgin+>t; kenan@700:yukari/soku+<', 'kenan', yazi="EN SON BACAĞIMI ÇEKTİ!", shake=6, zoom=1.08),
    S(12.4, 'mavi', 'kenan@540:tut/soku+0', 'kenan', prop='kagit@540,1010,1.5', yazi="EBE YÜKSEL! DOĞUM VAR, ACİL!"),
    S(18.7, 'konser', 'kenan@540:iki_el/normal', 'kenan', prop='mikrofon@400,1440,1.05', fx='alkis', balon=('kenan', "Ebe Yüksel var mı aranızda?!"), zoom=1.12, cy=800),
    S(22.2, 'konser', 'kadin@250:yukari/gulme; ebe@540:yukari/gulme; kenan@850:isaret_sol/normal', 'kenan', fx=['alkis', 'nota'], yazi="5 BİN KİŞİ KOPUYOR…"),
    S(28.9, 'konser', 'kenan@540:yukari/soku', 'kenan', fx=['flas', 'unlem'], yazi="KONSERİ KESTİK!", renk='#ff6a55', zoom=1.1, cy=800),
    S(30.4, 'konser', 'kenan@290:isaret/normal+>; ebe@790:yuz/soku+<', 'kenan', yazi="EBE YÜKSEL SAHNEDE"),
    S(32.4, 'konser', 'kenan@270:isaret/soku+>; ebe@760:dur/soku+>y', 'kenan', balon=('kenan', "Çocuk doğuyor, koş!"), fx='hiz@ebe'),
    S(35.0, 'konser', 'kadin@280:dur/mutlu+>; kenan@790:dur/normal+<', 'kenan', yazi="KONSERİN SONU: AYNI KADIN", fx='alkis'),
    S(38.6, 'konser', 'kadin@330,1560:it/mutlu+>; kenan@730:bel/soku+<', 'kenan', balon=('kenan', "Ne oldu?")),
    S(40.1, 'konser', 'kadin@280:iki_el/gulme+>; kenan@790:yuz/mutlu+<', 'kenan', yazi="ÇOCUĞUN ADINI KENAN KOYDULAR!", fx=['kalp@kenan', 'alkis']),
]
kur('7584057786116361492', 44.4, KIS, SAH, ("Konserin ortasında kâğıt uzattılar…", "SAHNEYE EBE ÇAĞIRDI!"), "Sen olsan konseri keser miydin?",
    dict(hesap='@o.anlatiyor', anlatan='Kenan Doğulu', izl='1 milyon', tur='Sanatçının kendi anısı (sahne)', juri=[9, 9, 10, 9, 8, 10], kapak=29.6, serit='GERÇEK KONSER ANISI',
         ozet="Binlerce kişilik konserde önden bir kadın ısrarla kâğıt uzatıyor. İstek şarkı değilmiş: \"Ebe Yüksel, doğum var!\" Finali çok tatlı.", etiket=['#kenandoğulu', '#konseranısı', '#ebe', '#komikanılar']),
    fix={'önden': 'önünden', 'Samsung': 'Samsun', 'yükselerim': 'Yüksel\'i', 'İşte': '', 'doğuyormuş': 'doğuyormuş'})
