import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(bas='kulaklik', baskol='#e0466a', ust='#4b7fc7', stil='yan', sakal='kirli'), p1=dict(kiyafet='polis', ust='#2f4a7a', bas='polis', baskol='#2f4a7a', stil='kisa', sac='#b8b4ae', sakal='biyik', beden='sisman'), p2=dict(kiyafet='polis', ust='#2f4a7a', bas='polis', baskol='#2f4a7a', stil='kisa'),
           komsu=dict(kadin=True, yasli=True, bas='basortu', baskol='#8a5a9a', ust='#7a5a4a', kiyafet='hirka'))
SAH = [
    S(0, 'salon', 'komsu@540:bagli/kizgin', 'ben', fx='ofke'),
    S(2.6, 'ofis', 'ben@540:dur/normal', 'ben', prop='mikrofon@330,1440,1.1', yazi="ÇALIŞIYORDUM…"),
    S(3.6, 'salon', 'p2@290:dur/normal+>; p1@770:bel/normal', 'ben', yazi="KAPI ÇALDI: 2 POLİS!", fx='unlem@p1', renk='#ff6a55'),
    S(6.0, 'salon', 'ben@280:anlat/kizgin+>; p1@790:dur/normal+<', 'ben', balon=('ben', "Siz gidin, ben onunla konuşurum!")),
    S(10.4, 'salon', 'p1@540:bel/normal', 'ben', yazi="GÖBEKLİ, KIR SAÇLI BİR ABİMİZ"),
    S(12.9, 'salon', 'ben@280:dur/normal+>; p1@790:anlat/normal+<', 'p1', balon=('p1', "Gürültü oluyormuş?")),
    S(16.9, 'salon', 'ben@280:iki_el/soku+>; p1@790:anlat/normal+<', lambda t: 'p1' if t < 18.2 else 'ben', balon=('p1', "Bağırıyormuşsunuz evde!")),
    S(20.5, 'salon', 'ben@280:dur/soku+>; p1@790:iki_el/soku+<', 'p1', yazi="\"EVDE POKÉMON DİYE BAĞIRIYORMUŞSUNUZ!\"", fx='soru@p1'),
    S(24.0, 'ofis', 'ben@540:anlat/mutlu', 'ben', prop='mikrofon@330,1440,1.1', yazi="JENERİĞİ KAYDEDİYORUM"),
    S(29.2, 'ofis', 'ben@540:iki_el/uzgun', 'ben', prop='mikrofon@330,1440,1.1', yazi="50 VOKALE BÜTÇE YOK: 50 KERE BEN!", fx='para'),
    S(35.6, 'kirmizi', 'ben@540:yukari/soku', 'ben', yazi="POKÉMOOON!", shake=10, zoom=1.1, cy=800, fx='hiz', renk='#ffffff'),
    S(38.7, 'salon', 'komsu@540:yuz/soku', 'komsu', balon=('komsu', "Bu nasıl fetiş ya?!"), fx='soru'),
    S(42.6, 'salon_gece', 'komsu@280:yuz/soku+<; p1@790:yuz/soku+>', 'ben', yazi="UZAKTAN: POKÉMON!", shake=5),
    S(46.4, 'kirmizi', 'ben@540:yukari/kizgin', 'ben', yazi="BİR DE BRUTAL VOKALİ VAR…", shake=8, fx='nota'),
]
kur('7590881741292801298', 50.5, KIS, SAH, ("Komşu polisi çağırdı…", "SEBEP: POKÉMON!"), "Komşun seni ne için şikâyet ederdi?",
    dict(hesap='@swift.hoteltr', anlatan='Harun Can', izl='630 bin', tur='Kendi anısı (komşu)', juri=[10, 9, 10, 10, 9, 9], kapak=35.9, serit='SESLENDİRMECİNİN KOMŞUSU OLMAK',
         ozet="Çizgi film jeneriği seslendiriyor, 50 vokale bütçe yok; 50 kere kendisi bağırıyor. Aşağıdaki komşu ise polisi çoktan aramış.", etiket=['#seslendirme', '#komşu', '#pokemon', '#komikanılar']),
    fix={'Pokemon': 'Pokémon', 'diyor': 'diyor', 'yok@38': 'ya'})
