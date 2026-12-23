import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(stil='kivircik', sakal='sakal', ust='#3a3a46', beden='iri', kiyafet='kapusonlu'), baba=dict(stil='tepekel', yasli=True, sakal='biyik', kiyafet='yelek', ust='#6b4a3a'), abi=dict(stil='yan', ust='#e8b94a', sort='#d94f3d', sakal='kirli'), esnaf=dict(stil='kisa', sac='#8a8580', sakal='pala', kiyafet='onluk', ust='#4f7a5a', bas='kasket', baskol='#6a5a44'), esnaf2=dict(stil='kel', sakal='pala', kiyafet='gomlek', ust='#a86a4a', beden='sisman'))
def sort(c, t, d):
    pass
SAH = [
    S(0, 'ofis', 'baba@540:telefon/soku', 'ben', fx='unlem'),
    S(1.9, 'koy', 'abi@540:dur/mutlu+y', 'ben', yazi="ABİM SİVRİHİSAR ÇARŞISINDA"),
    S(5.9, 'ofis', 'baba@540:tut/normal', 'ben', prop='telefon@800,1440,1.2', yazi="BABAM TELEFONA BAKAMIYOR…"),
    S(9.2, 'ofis', 'baba@540:yuz/soku', 'ben', prop='telefon@850,1440,1.5', yazi="50 CEVAPSIZ ÇAĞRI!", fx='unlem', renk='#ff6a55', shake=4),
    S(11.6, 'koy', 'esnaf@290:telefon/kizgin; esnaf2@790:telefon/soku', 'ben', yazi="BÜTÜN ESNAF ARAMIŞ"),
    S(17.8, 'koy', 'esnaf@540:telefon/soku', 'ben', balon=('esnaf', "Senin oğlan delirdi! Acil gel!"), zoom=1.08),
    S(21.2, 'ofis', 'baba@540:telefon/agla', 'ben', balon=('baba', "Benim oğlan niye delirsin?!"), fx='soru'),
    S(25.2, 'ofis', 'baba@540:telefon/soku+dt', 'ben', yazi="SAPASAĞLAM ÇOCUKTU!", fx='unlem'),
    S(29.6, 'koy', 'esnaf@270:telefon/kizgin+>; abi@790:dur/mutlu+y', 'ben', yazi="\"DONLA SOKAĞA ÇIKTI!\"", renk='#ff6a55', fx='unlem@esnaf'),
    S(36.0, 'sari', 'abi@540:bel/gulme', 'ben', yazi="SİVRİHİSAR'DAKİ İLK ŞORT DENEMESİ", fx='yildiz'),
]
kur('7637638011282279688', 38.9, KIS, SAH, ("\"Oğlun delirdi, acil gel!\" dediler…", "ŞORT GİYMİŞ!"), "Sizin memlekette ilk şortu kim giydi?",
    dict(hesap='@swift.hoteltr', anlatan='Htalks', izl='167 bin', tur='Kendi ailesinin anısı', juri=[10, 9, 10, 10, 10, 9], kapak=37, serit='İLK ŞORT DENEMESİ',
         ozet="Babanın telefonunda 50 cevapsız çağrı: bütün esnaf \"oğlun delirdi, donla sokağa çıktı\" diyor. Oysa abisi sadece şort giymiş.", etiket=['#sivrihisar', '#abi', '#memleket', '#komikanılar']),
    fix={'Sivrisar\'da': 'Sivrihisar\'da', 'Sivrisar\'a': 'Sivrihisar\'a', 'delildi': 'delirdi', 'tuz': '', 'rahmetten': 'rahmetli', 'Kanter': 'Kan ter'})
