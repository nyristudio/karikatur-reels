import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(stil='asker', ust='#4f7a5a', alt='#5d6b3a', sakal='kirli'), hanim=dict(kadin=True, stil='uzun', sac='#6b3a24', ust='#e07a9a', kiyafet='elbise'))
SAH = [
    S(0, 'yatak_gun', 'ben@540:selam/normal', 'ben', fx='yildiz'),
    S(4.4, 'yatak_gun', 'ben@300:isaret/normal+>', 'ben', prop='yastik@720,1090,1.5; yastik@720,960,1.2', yazi="YORGANI ASKER USULÜ TOPLAMAK"),
    S(7.4, 'yatak_gun', 'ben@540:dusun/soku', 'ben', prop='', balon=('ben', "Niye böyle topladım ki?"), fx='soru'),
    S(9.1, 'yatak_gun', 'ben@540:dur/yorgun', 'ben', prop='', yazi="İŞİ YOK, SAAT 06:00'DA AYAKTA"),
    S(12.1, 'salon', 'ben@540:bel/uzgun', 'ben', balon=('ben', "Ne yapacağım bütün gün?!")),
    S(14.1, 'mutfak', 'hanim@280:dur/mutlu+>; ben@790:selam/normal+<0', ['ben', 'hanim'], balon=('hanim', "Hayatım, devam eder misin?")),
    S(19.0, 'mutfak', 'hanim@280:dur/soku+>; ben@790:selam/kizgin+<0', ['ben'], balon=('ben', "Emredersiniz komutanım!"), fx='soru@hanim', shake=3),
    S(21.2, 'mutfak', 'hanim@280:bel/kizgin+>; ben@790:selam/normal+<0', lambda t: 'hanim' if t < 22.6 else 'ben', yazi="HANIMIN DA HOŞUNA GİDİYOR…"),
    S(24.8, 'salon', 'ben@300:selam/soku+>0; hanim@790:dur/normal+<', 'ben', yazi="EVİN RÜTBELİSİ GELDİ: DİKKAT!", fx='unlem@ben'),
    S(29.2, 'salon', 'ben@300:selam/normal+>0; hanim@790:iki_el/gulme+<', 'ben', fx='kalp@hanim'),
    S(31.4, 'banyo', 'ben@300:selam/normal+>0; hanim@790:dur/soku+<', 'ben', balon=('ben', "Tuvalet temiz, salon mıntıkası sende!")),
    S(37.4, 'banyo', 'ben@300:dur/normal+>; hanim@790:bel/kizgin+<', lambda t: 'hanim' if t < 39 else 'ben', balon=('hanim', "Mıntıka ne ya?!")),
    S(40.6, 'banyo', 'ben@300:isaret/gulme+>; hanim@790:yuz/soku+<', 'ben', yazi="HEPSİNİ ÖĞRETECEĞİM SANA"),
    S(42.5, 'salon', 'ben@540:bagli/normal', 'ben', yazi="PRİZİN BAŞINDA 21:00'İ BEKLEMEK"),
    S(48.2, 'salon_gece', 'ben@300:selam/mutlu+>0; hanim@790:bel/yorgun+<', 'ben', yazi="IŞIKLAR KAPANDI: YAT SAATİ!", fx='flas'),
]
kur('7594490246830640391', 51.0, KIS, SAH, ("Askerlik bitti ama…", "EVDE YAT SAATİ BAŞLADI!"), "Askerden dönen eşin/abin de böyle mi?",
    dict(hesap='@midoburak', anlatan='Mido Burak', izl='5,8 milyon', tur='Kendi günlük hayatı (erkeklerin hâli)', juri=[10, 9, 9, 10, 10, 10], kapak=26, serit='EVİN RÜTBELİSİ GELDİ',
         ozet="Yorganı asker usulü toplayan, eşine \"emredersiniz komutanım\" diyen, saat dokuzda evin ışıklarını kapatan bir adam.", etiket=['#askerlik', '#karıkoca', '#erkekler', '#komikanılar']),
    fix={'gidersiniz': 'edersiniz', 'komiserim': 'komutanım', 'oturttum': 'oturduğum', 'Tuvaletel': 'Tuvaletler', 'ettin': 'temiz', 'matikası': 'mıntıkası', 'Matika': 'Mıntıka', 'saatini': 'saatine', 'Prizlerin': 'Prizlerin'})
