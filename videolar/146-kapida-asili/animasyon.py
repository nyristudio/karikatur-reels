import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *; from yeni_kit import _tup, _nota, _duvar, _zemin, _gok, _pencere, _koltuk, _kilim, _tablo, _saat
KIS = dict(ben=dict(stil='yan', sakal='biyik', ust='#7a5232', kiyafet='mont', alt='#5a4a3a'), cun=dict(stil='kisa', sac='#8a8078', sakal='biyik', ust='#2f3a5a', kiyafet='mont', beden='iri', alt='#3a3a46'))
def ahir(c):
    m_koy(c); kutu(c, 560, 560, 520, 640, '#8a4a2a', 6, (20, 0)); sh(c, lambda: poly(c, [(530, 570), (820, 380), (1110, 570)]), '#5a3a2a', off=(10, 0)); kutu(c, 660, 760, 300, 440, '#23150e', 6, (0, 0)); yaz(c, "AHIR", 810, 700, 70, '#ffe6b0')
AT = 'at@600,1470,1.35'
SAH = [
    S(0, 'set', 'ben@290:dur/mutlu+>; cun@790:bagli/kizgin+<', 'ben'),
    S(2.5, 'set', 'cun@330:it/kizgin+>; ben@770:dur/soku+<', 'ben', yazi="ELİNİ OMZUMA KOYDU: AĞIR BİR YÜK!"),
    S(7.8, 'mor', 'ben@540:yuz/mutlu', 'ben', yazi="MEKTUP YAZDIĞIM ADAM BU!", fx='kalp'),
    S(11.2, 'set', 'cun@290:anlat/normal+>; ben@790:dur/soku+<d', 'ben', balon=('cun', "Amcandan haber var mı?")),
    S(13.5, 'set', 'cun@290:bagli/tiksin; ben@790:yuz/uzgun+<', 'ben', balon=('cun', "Nereden buldunuz bunu?!"), fx='unlem@ben'),
    S(17.5, 'set', 'ben@200:dusun/sinsi+>', 'ben', prop='at@660,1460,1.15', yazi="SETE AT GELDİ: GÖZÜNE GİRERİM!", fx='yildiz@ben'),
    S(23.8, 'set', 'ben@560,1230,.85:direksiyon/soku', 'ben', prop=AT, yazi="AT BİNMEYİ BİLDİĞİMDEN DEĞİL…", renk='#ff6a55'),
    S(28.5, 'set', 'ben@560,1230,.85:selam/mutlu+<; cun@140,1440,.62:bagli/normal+>', 'ben', prop=AT, yazi="BANA BAKIYOR MU? BAKIYOR!"),
    S(31.8, 'set', 'ben@560,1230,.85:iki_el/soku+t', 'ben', prop=AT, yazi="AT KENDİ KENDİNE DÖNDÜ!", fx='unlem', shake=4),
    S(36.5, ahir, 'ben@330,1230,.8:direksiyon/soku+>t', 'ben', prop='at@370,1470,1.2', yazi="AHIRDAN DİŞİSİ KİŞNEMİŞ!", fx='kalp@620,900'),
    S(41.1, ahir, 'ben@330,1230,.8:yukari/soku+>t', 'ben', prop='at@370,1470,1.2', yazi="ASILIYORUM, DURMUYOR!", fx='hiz', shake=5),
    S(43.2, ahir, 'ben@330,1230,.8:yuz/soku+>', 'ben', prop='at@370,1470,1.2', yazi="KAPIDAN İKİMİZ GEÇEMEYİZ…", fx='soru'),
    S(48.4, ahir, 'ben@810,1290,.72:yukari/soku+t', 'ben', yazi="AT ALTTAN AKTI GİTTİ, BEN KAPIDA ASILI!", fx='toz@700,560', renk='#ff6a55'),
    S(52.8, ahir, 'ben@330:bel/sinsi', 'ben', yazi="TAM MALKOÇOĞLU GİBİ!", fx='yildiz'),
    S(56.8, 'kirmizi', 'ben@540:dur_sag/kizgin', 'ben', prop='kilic@770,760,1.3', yazi="KILICI ÇEKTİM: \"SAVULUN!\"", renk='#ffffff', fx='flas', shake=4),
    S(66.4, 'set', 'cun@540:isaret/kizgin', 'cun', yazi="\"ŞERŞELİK! ZİBİDİ!\"", renk='#ff6a55', fx='ofke', shake=6),
    S(72.6, 'set', 'cun@330:yumruk/kizgin+>; ben@790:dua/uzgun+<', 'cun', balon=('cun', "35 senemi verdim! Kaburgalarım kırıldı!")),
    S(76.8, 'set', 'cun@330:isaret/kizgin+>; ben@790:yuz/agla+<', 'cun', balon=('cun', "Zibidiler dalga geçsin diye değil!")),
]
kur('7586326750246800658', 79.8, KIS, SAH, ("Cüneyt Arkın'ın gözüne girmek için ata bindi…", "AHIR KAPISINDA ASILI KALDI!"), "Gözüne girmek isterken rezil olduğun kim?",
    dict(hesap='@o.anlatiyor', anlatan='Şoray Uzun', izl='1,2 milyon', tur='Kendi set anısı', juri=[10, 10, 10, 10, 9, 9], kapak=50, serit='MALKOÇOĞLU ÖZENTİSİ',
         ozet="Hayranı olduğu usta onu beğenmiyor. Gözüne girmek için ata biniyor; at ahırdaki dişiye koşuyor, o ise kapıda asılı kalıyor.", etiket=['#cüneytarkın', '#şorayuzun', '#at', '#komikanılar']),
    fix={'Baba@0': 'Malkoçoğlu\'nda', 'oğul': '', 'Da@1': 'Bir de', 'Neler': 'Ben', 'Ök': 'Hık', 'Baksak': 'Maksat', 'zengiden': 'üzengiden', 'mal': 'Malkoçoğlu', 'koç': '', 'savunma': 'Savulun', 'Şerşelik': 'Şerşelik', 'Jibidi': 'Zibidi', 'jibidiler': 'zibidiler', 'her@75': 'el', 'gerei': 'gereği', 'geri@3': 'gereği'}, kes='oto')
