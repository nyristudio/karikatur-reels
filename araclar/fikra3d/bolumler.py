"""Bölüm tarifleri. ses = TikTok video no, kes = (baş, son) sn, fix = altyazı düzeltmesi, kart = 2 satır kanca, sahne = bkz. film.py"""
BOLUM = {}
def b(ad, ses, kes, kart, sahne, fix=None, **k): BOLUM[ad] = dict(ses=ses, kes=kes, kart=kart, fix=fix or {}, sahne=[x.strip() for x in sahne.strip().splitlines() if x.strip()], **k)

b('118-yatak-alti', '7530133162135964935', (.9, 80.6), ('NOT BIRAKIP SAKLANDI…', 'KOCASI NE YAZDI?'), '''
0 | oda | kadin isaret * | +gazete@.75,1.9,.42
bıktım artık | oda | kadin kizgin * | yakin
asla peşimden | oda | kadin kizgin * | +gazete@.8,1.9,.42
sonra kocasının | oda | kadin yat -.35 | +yatak@0,.62,1.5
bir süre sonra | oda | dursun yuru -1.3..-.3 | +yatak@.9,.62,1.2
yatak odasında | oda | dursun dusun 0 | +gazete@.62,1.75,.4
fakat adam | oda | dursun dur 0 | yakin
neyse birkaç | oda | dursun isaret 0 | +gazete@-.7,1.75,.42
ardından telefonu | oda | dursun telefon 0 * | yakin
ve demiş ki | oda | dursun telefon -.5 * ; kadin yat .75 | +yatak@.75,.62,1.2
gezeriz yemek | oda | kadin yat -.35 | +yatak@0,.62,1.5 "NE?!"
derken daha sonra | sokak | dursun yuru -.9..1.1 | +anahtar@.0,3.05,.4
kadın arabanın | oda | kadin uzgun 0 | yakin
yatağın altından | oda | kadin uzgun .4 ; | +yatak@-.6,.62,1.2
ve adamın ne | oda | kadin dusun 0 | +gazete@.62,1.7,.42
adam şöyle | oda | kadin sasir 0 | yakin
ayaklarını | oda | dursun sevinc 0 * | yakin
markete | sokak | dursun anlat 0 * | +borek@.75,1.9,.35
beş dakika | oda | kadin sasir 0 | "!"
''', {'peşimden gelmeyin': 'peşimden gelmeyin', 'ağlı yara çıkmış': 'ağlayarak çıkmış', 'ekmeğiniz bitmiş': 'Ekmeğimiz bitmiş.'})

b('119-sekersiz-cay', '7583723938828668168', (0, 48.6), ('EVDE HİÇ ŞEKER YOKTU…', 'ÇAYI NASIL İÇİRDİ?'), '''
0 | ev | dursun dur ; temel anlat ; patron dur | +cay@-.45,1.35,.28 +cay@.45,1.35,.28
evin hanımı | ev | fadime uzgun * ; dede dur
bey evde | ev | fadime sasir * | yakin
adam demiş ki | ev | fadime dur ; dede isaret * | 
gerisini bana | ev | fadime dur ; dede isaret * | yakin
çaylar gelince | ev | dede anlat 0 | +cay@-.75,1.7,.36 +cay@.75,1.7,.36
bacanaklar çayların | ev | dede isaret 0 * | yakin
kime denk | ev | temel sasir ; dursun sasir ; patron sasir |
deyince çaylar | ev | temel otur ; dursun otur ; patron otur | +cay@-.6,1.05,.26 +cay@.35,1.05,.26 +cay@1.2,1.05,.26
hepsi oh | ev | dursun sevinc 0 * | yakin
bacanağın birisi | ev | temel isaret ; fadime dur |
baldız çay | ev | temel uzgun 0 * | yakin +cay@.5,1.0,.3
bardağa biraz | ev | temel anlat * ; dede sevinc |
''', {'kime dek': 'kime denk', 'bacan ağam birisi': 'Bacanağın birisi'})

b('120-inegini-taniyamadi', '7605088084287376647', (0, 47.6), ('İNEĞİ BİR OKŞADI…', 'EVDE ŞOKA GİRDİ!'), '''
0 | yol | dede yuru -1.2..-.5 ; inek dur .8 <
bir gruba | yol | dursun kizgin -1.0 ; inek dur .1 ; patron kizgin 1.25 |
inek binmekte | yol | inek dur 0 * | yakin "MÖÖ!"
neyse adam | yol | dede yuru -1.5..-.75 ; inek dur .5 < |
şöyle sağ eliyle | yol | dede isaret -.6 ; inek dur .5 < | 
inek sakinleşmiş | yol | inek dur 0 | yakin
adamlar hemen | yol | dursun sevinc -.7 ; inek dur .5 | +araba@0,0,.9 genis
adam gururlanmış | yol | dede sevinc 0 | yakin
sabah namazının | yol | dede isaret 0 * | yakin
neyse gururla | sokak | dede yuru -1.0..1.0 |
bir bakmış | ev | dede dur ; nine uzgun |
niye ağlıyorsun | ev | dede anlat * ; nine uzgun |
ineğimizi | ev | nine sasir 0 * | yakin
oooo | ev | dede sasir 0 * | yakin "!!!"
inek adamı | yol | inek dur 0 * | yakin
adam ineğini | ev | dede uzgun ; nine kizgin |
''', {'ineğe zorla': 'ineği zorla', 'hemen ineğe': 'hemen ineği'})

b('121-baskul', '7572665893885463815', (0, 59.0), ('KARISINA BİR HEDİYE ALDI…', '2 SANİYEDE 0’DAN 100’E!'), '''
0 | dukkan | patron otur ; dursun otur ; temel otur | +cay@-.5,1.05,.26 +cay@.45,1.05,.26
birincisi demiş | dukkan | patron anlat 0 * | yakin
altı saniyede | dukkan | patron anlat2 0 * | "0-100"
diğerleri | dukkan | dursun dusun ; temel dusun | "?"
beyaz bir | yol | patron sevinc 0 * | +araba_beyaz@0,0,.9 genis
ikinci adam | dukkan | dursun isaret 0 * | yakin
hemen anlamışlar | dukkan | patron sasir ; temel sasir |
yoksa ferrari | dukkan | patron sasir 0 * | yakin
evet demiş | yol | dursun sevinc 0 * | +araba_kirmizi@0,0,.9 genis
bu sefer | dukkan | patron dur ; temel dur 0 ; dursun dur |
peki sen | dukkan | patron isaret * ; temel dusun |
ben de öyle | dukkan | temel isaret 0 * | yakin
sadece iki | dukkan | temel anlat2 0 * | "0-100"
adamlar şaşırmışlar | dukkan | patron sasir ; dursun sasir | "!"
atıyorsun | dukkan | dursun kizgin 0 * | yakin
araba aldığımı | dukkan | temel dur 0 * | yakin
ne aldın peki | dukkan | patron dusun ; dursun dusun |
baskül | ev | temel sevinc -.7 * ; fadime kizgin .5 | +baskul@.55,.12,.8
''', {'bardağa oturmuş': 'barda oturmuş', 'şaşılmışlar': 'şaşırmışlar'})

b('122-kaynana-salincak', '7714179259178241300', (0, 58.6), ('GELİN KAYNANAYA BAKTI…', 'AKŞAM ELİYLE GÖSTERDİ!'), '''
0 | ev | nine kizgin 0 | "CADI"
üç tane de | ev | fadime dur ; kadin dur ; gelin dur |
her gün oğulları | ev | nine isaret * ; dursun kizgin |
kenardan sinsi | ev | nine sevinc 0 | yakin
neyse gel | ev | nine uzgun 0 |
ama huylu | ev | nine kizgin 0 | yakin
neyse bir gün | yayla | dursun yuru -1.6..-.55 ; patron yuru -.4..0.68 |
küçük gelin | ev | kadin anlat * ; dursun dur |
herkes gittikten | ev | kadin isaret ; nine sasir |
bir o duvara | ev | nine sasir -.75..0.75 | 
yanına gelince | ev | kadin kizgin ; nine sasir |
akşam olunca | gece | dursun yuru -1.6..-.55 ; patron yuru -.4..0.68 |
kaynana yattığı | ev | nine isaret 0 |
ve küçük gelini | ev | nine kizgin 0 * | yakin
tabi kimse | ev | dursun dusun ; patron dusun | "?"
anama ne | ev | dursun anlat * ; kadin dur |
küçük gelin cevap | ev | kadin dur 0 | yakin
aman canım | ev | kadin anlat2 0 * | yakin
sağdaki | yayla | kadin isaret 0 * |
boynumdaki | ev | nine sasir 0 | yakin +para@.62,2.0,.35
küçük gelinin | ev | kadin sevinc * ; nine kizgin |
''', {'çok çadı bir': 'Çok cadı bir', 'kaynanayı salıncağı': 'kaynanayı salıncağa', 'çocuklardan biri': 'çocuklarından biri', "kaynana'ya": 'kaynanaya'})

b('123-uniforma', '7699135706337217799', (0, 56.6), ('KOMUTAN 10 DEMİYOR…', 'ARKADAN BİR SES GELDİ!'), '''
0 | kisla | asker dur ; genc dur |
komutan askerde | kisla | asker isaret 0 * | yakin
herkes 10 | kisla | asker anlat -.6 * ; genc yat .5 ; |
neyse komutan | kisla | asker isaret 0 * |
1 2 | kisla | asker isaret -.7 * ; genc yat .5 | "1-2-3"
derken komutan | kisla | genc uzgun 0 | yakin
9 diyor | kisla | asker sevinc 0 * | "9!"
9 diyor | kisla | asker anlat 0 * | yakin "9!"
tabi bu | kisla | genc kizgin ; dursun kizgin ; temel uzgun |
komutan diyor | kisla | asker sevinc 0 * |
bana diyor | kisla | asker isaret 0 * | yakin
üstümde | kisla | asker anlat2 0 * |
küfür geçirmiyor | kisla | asker sevinc 0 * | yakin
arkadan biri | kisla | genc dusun ; temel uzgun |
diyor ki | kisla | temel uzgun 0 * | yakin
SON | kisla | asker sasir 0 | "!!!"
''', {'askerde ellere': 'askerde erlere', 'türlü onu söylemiyor': 'türlü onu söylemiyor', 'bu arada eller': 'bu arada erler', 'ananlamı üniforma': '"Ananla mı üniforma', 'giyiyordu diyor': 'giyiyordu?" diyor.'})

b('124-sarhos-koca', '7579266421453032711', (.9, 85.4), ('KADIN BU SEFER KIZMADI…', 'ADAM NE DEDİ?'), '''
0 | gece | dursun yuru -1.2..1.0 |
orada tüm | dukkan | dursun otur 0 | +sise@.6,1.2,.45
her gece yarısı | gece | dursun yuru -1.0..1.0 | +sise@0,3.05,.4
kapının kilidini | gece | dursun dusun 0 | +anahtar@.55,1.6,.4
karısı da | ev | fadime kizgin ; dursun uzgun |
sonra da her | ev | fadime kizgin 0 * | yakin
yeter yeter | ev | fadime kizgin * ; dursun uzgun | "YETER!"
ama adam | dukkan | dursun sevinc 0 | +sise@.75,1.7,.45
bir gün kadın | ev | fadime uzgun * ; kadin dur |
belki de | ev | kadin isaret 0 * | yakin
adam her | ev | fadime dusun ; kadin anlat * |
belki o zaman | ev | fadime dusun 0 | yakin
gece adam | gece | dursun yuru -1.2..0 | +sise@.7,2.4,.4
gece yarısı kapıda | gece | dursun uzgun 0 | +anahtar@.55,1.6,.4
bu kez | ev | fadime sevinc ; dursun sasir |
yumuşak | ev | fadime dur ; dursun otur |
ayaklarını uzatmış | ev | fadime dur ; dursun otur | yakin
sonra yavaşça | ev | fadime anlat 0 * | yakin
adam şöyle | ev | fadime dur ; dursun dusun |
gidelim | ev | dursun anlat 0 * | yakin
zaten eve | ev | dursun uzgun * ; fadime sasir |
o aptal | ev | fadime kizgin 0 | yakin "!!!"
''', {'yaklaşmanı değiştirmen': 'yaklaşımını değiştirmen', 'zoruna gibi': 'her zamanki gibi', 'kanepeyi oturtmuş': 'kanepeye oturtmuş', 'omuzlarına masay': 'omuzlarına masaj'})

b('125-nafaka', '7529564183080242450', (0, 53.2), ('HAKİM SON KEZ UYARDI…', 'ADAMIN HESABI BAŞKA!'), '''
0 | sokak | genc sevinc ; kadin sevinc |
aradan birkaç | sokak | kadin yuru -1.2..1.1 | +para@0,3.05,.45
her gün para | dukkan | kadin sevinc 0 | +para@.8,2.0,.45
kocası kaç | ev | genc uzgun * ; kadin dur |
bizi batıracaksın | ev | genc kizgin 0 * | yakin
ama kadın | ev | genc uzgun ; kadin dur |
aman demiş | ev | kadin anlat2 0 * | yakin
gitmiş yine | dukkan | kadin sevinc 0 | +para@-.8,2.0,.45 +para@.8,2.0,.45
en son adam | sokak | genc yuru -1.1..1.0 |
hakimin | mahkeme | genc dur ; hakim dur |
hakim demiş | mahkeme | hakim anlat 0 * | yakin
oğlum son | mahkeme | hakim isaret 0 * |
senden nafaka | mahkeme | genc sasir ; hakim isaret * |
maaşın yarısı | mahkeme | hakim anlat2 0 * | yakin +para@.6,2.2,.35
adam da | mahkeme | genc dusun 0 |
sayın hakim | mahkeme | genc anlat 0 * | yakin
zararın | mahkeme | genc isaret * ; hakim dusun |
evliyken | mahkeme | genc sevinc 0 * | yakin
SON | mahkeme | hakim sasir 0 | "!"
''', {'neresinden dönersek kar': 'neresinden dönersek kâr'})

b('126-uc-korku', '7545779066989726996', (0, 21.6), ('ERKEK ADAM 3 ŞEYDEN KORKAR…', 'ÜÇÜNCÜSÜ ÇOK FENA!'), '''
0 | yayla | temel isaret 0 * | "3"
allahtan | yayla | temel dusun 0 | yakin
annesinden | ev | nine kizgin * ; temel uzgun |
ve karısından | ev | fadime kizgin 0 * | yakin "!!!"
ilk ikisi | yayla | temel anlat 0 * | yakin
esirgeyen | ev | nine sevinc ; temel sevinc |
üçüncüyle | ev | fadime kizgin ; temel uzgun |
çalışmalar | gece | temel sasir 0 | "İMDAT"
''', {'esirgiyen': 'esirgeyen'})

b('127-kadin-kulagi', '7628681159609748744', (0, 37.6), ('YENİ KULAK TAKTIRDI…', 'DOKTORA BAĞIRDI!'), '''
0 | sokak | dursun uzgun 0 | 
araştırmaları | klinik | dursun dur ; doktor sevinc |
ameliyata girmiş | klinik | doktor anlat 0 | yakin
ameliyat sonrası | klinik | dursun dusun ; doktor dur |
aman allahım | klinik | dursun sasir 0 * | yakin "!!!"
kadın kulakları | klinik | dursun kizgin * ; doktor sasir |
doktor da | klinik | doktor anlat2 0 * | yakin
saçmalama | klinik | dursun dusun ; doktor isaret * |
hasta bağırmaya | klinik | dursun kizgin 0 * | yakin
her şeyi | klinik | dursun isaret 0 * | yakin
ama hiçbir | klinik | dursun anlat2 * ; doktor dusun | "?"
SON | ev | fadime anlat2 * ; dursun dusun | "?"
''', {'bulmuş ve girmiş ameliyete': 'bulmuş ve ameliyata girmiş.', 'ameliyete sonrası': 'Ameliyat sonrası', 'kadına erkeği mi': '"Kadını erkeği mi'})

b('128-ayna-karsisinda', '7523903711018585351', (0, 46.4), ('FADİME’NİN İLACINI DENEDİ…', 'AYNADA YAKALANDI!'), '''
0 | yayla | temel dur ; fadime dur |
bir türlü | yayla | temel uzgun 0 | yakin
tam niyetleniyor | sokak | temel dusun 0 | "..."
bir gün fadimenin | ev | fadime uzgun 0 | yakin "AY!"
doktor doktor | sokak | temel yuru -1.6..-.55 ; fadime yuru -.4..0.68 |
bir doktor | klinik | doktor isaret 0 * | yakin
ve temel | sokak | temel yuru -1.6..-.55 ; fadime yuru -.4..0.68 |
doktor fadimeye | klinik | fadime dur ; doktor anlat * |
15 gün | klinik | doktor isaret 0 * | yakin
bu baş | ev | fadime anlat -.45 * | +ayna@.72,1.5,1.0
diye tekrarlayacaksın | klinik | fadime sasir ; doktor dur |
ve baş | ev | fadime sevinc 0 | 
bunun gerçekten | ev | temel dusun 0 | yakin "!"
bir gün fadime | ev | fadime yuru -1.3..-.2 |
temele bir | ev | fadime dur ; temel dur .7 > |
bu karı | ev | temel anlat -.45 * | +ayna@.72,1.5,1.0
bu karı | ev | temel anlat2 0 * | yakin
diye tekrarlıyormuş | ev | fadime kizgin ; temel sasir | "!!!"
unutursa | ev | fadime kizgin 0 | yakin
''', {'karı benim değil bu karı benim değil': 'karı benim değil, bu karı benim değil'})

b('129-zeka-cekirdegi', '7638859435305143560', (.9, 73.2), ('5 ÇEKİRDEK 500 LİRA…', 'ZEKÂSI AÇILDI!'), '''
0 | tren | patron otur ; genc otur |
hemşerim demiş | tren | genc anlat 0 * | yakin
söyle bakalım | tren | patron dur ; genc isaret * |
bunun bir | tren | genc dusun 0 * | yakin "?"
kayserili hiç | tren | patron dur 0 | +cekirdek@.6,1.5,.4
bak kadasını | tren | patron isaret 0 * | yakin
ama bu bildiğin | tren | patron anlat * ; genc dusun | +cekirdek@0,2.0,.4
özel zeka | tren | patron isaret 0 * | yakin
yolcunun gözleri | tren | genc sasir 0 | yakin
yahu demiş | tren | patron dur ; genc anlat2 * |
kayserili demiş | tren | patron dusun 0 * | yakin
tanesini 100 | tren | patron anlat * ; genc sasir | "100 TL"
yolcu neyse | tren | patron dur ; genc anlat * | +cekirdek@0,2.0,.4
500 lira | tren | patron sevinc 0 | yakin +para@.6,2.1,.35
birkaç dakika | tren | patron dur ; genc dusun | +cekirdek@.95,1.0,.3
ben 500 | tren | genc anlat2 0 * | yakin
sen bana | tren | patron dur ; genc isaret * | "5"
ben galiba | tren | genc uzgun 0 * | yakin
kayserili bıyık | tren | patron sevinc 0 | yakin
bak gördün | tren | patron isaret * ; genc uzgun |
zekan | tren | patron sevinc 0 * | yakin
SON | tren | patron sevinc ; genc sasir | "!"
''', {'gayserinin biri': 'Kayserilinin biri', 'gayserili olduğun': 'Kayserili olduğun', 'gayseriler neden': 'Kayserililer neden', 'gayserili hiç': 'Kayserili hiç', 'kayseri demiş': 'Kayserili demiş', 'çekirdeklerden değer demiş': 'çekirdeklerden değil, demiş.', 'normalde satsmam': 'normalde satmam', 'galiba gazıklandım': 'galiba kazıklandım'})

b('130-iyilik-melegi', '7709872185585814836', (0, 45.6), ('“BU UÇAĞA BİNME” DEDİ…', 'SES KİMİNDİ?'), '''
0 | ucak | patron yuru -1.2..0 |
binme bu | ucak | patron sasir 0 | yakin "BİNME!"
bakmış kimse | ucak | patron dusun 0 | "?"
ikinci uçağı | ucak | patron dur 0 | +gazete@.7,1.8,.42
uçak düştü | ucak | patron sasir 0 | yakin
koşmuş | sokak | patron yuru -1.3..1.2 |
tam trene | tren | patron anlat 0 |
binme raydan | tren | patron sasir 0 | yakin "BİNME!"
trene binmemiş | ev | patron dusun 0 | +gazete@.7,1.8,.42
tüyleri | ev | patron sasir 0 | yakin
allaha şükür | ev | patron sevinc 0 |
tam binerken yine | yol | patron isaret -.7 | +araba@0,0,.9 genis
bu otobüse | yol | patron sasir 0 | yakin "BİNME!"
adam dayanamamış | yol | patron kizgin 0 * | yakin
ben senin | gokyuzu | hoca isaret 0 * | yakin
adam iyice | yol | patron kizgin 0 | yakin
ulan demiş | yol | patron anlat2 0 * |
evlenirken | ev | patron kizgin * ; fadime kizgin | "!!!"
''', {"angara'ya": 'Ankara’ya', 'düşecek senmiş': 'düşecek denmiş.', 'otobüs filisi': 'otobüs bileti', "allah'a şükür": 'Allaha şükür', 'neredeydin adamım': 'neredeydin'})

b('131-uc-sarhos-taksi', '7688737869384420629', (0, 27.8), ('TAKSİ HİÇ GİTMEDİ…', 'LAZ TOKADI ÇAKTI!'), '''
0 | gece | patron sevinc ; dursun dusun ; temel sevinc |
şoför bakmış | gece | genc dusun 0 | yakin
çalıştırmış | gece | genc isaret -.9 | +araba@0,0,.9 genis
tamam geldik | gece | genc anlat 0 * | yakin
birinci sarhoş | gece | patron anlat -.6 ; genc sevinc .6 | +para@0,2.3,.4
ikincisi | gece | dursun sevinc -.6 ; genc dur .6 |
üçüncü | gece | temel kizgin -.6 ; genc sasir .6 | "ŞAK!"
şoför eyvah | gece | genc sasir 0 * | yakin
ne oldu | gece | temel kizgin -.6 ; genc uzgun .6 * |
laz bağırmış | gece | temel kizgin 0 | yakin
bir dahaki | gece | temel isaret 0 * | yakin
öldürecektin | gece | temel kizgin -.6 * ; genc sasir .6 |
''', {'lazmış çakmış': 'Laz’mış, çakmış', 'hepsi pert': 'hepsi pert.'})

b('132-toprak-kurumasin', '7573906463136025877', (.9, 43.4), ('KARISININ MEZARI HEP ISLAK…', 'SUÇÜSTÜ YAKALADI!'), '''
0 | ev | fadime anlat 0 * | yakin
eşi de | ev | fadime dusun ; dursun anlat * |
ve kadın iki | yayla | dursun uzgun 0 | yakin
eşi her | yayla | dursun dusun 0 | +mezar@.85,.45,1
toprağı ıslak | yayla | dursun uzgun 0 | yakin "ISLAK!"
ve üzgün | yayla | dursun yuru .8..-1.3 | 
ve aylar | yol | dursun yuru -1.2..0 |
kayınçosunu | yayla | genc dur -.7 ; dursun sasir .8 | +mezar@.05,.45,.9
ablamın mezarını | yayla | genc anlat 0 * | yakin
kurumasın | yayla | genc isaret * ; dursun sasir |
ölmeden önce | ev | fadime isaret -.6 * ; genc dur .6 |
biraz da | yayla | genc sevinc 0 * | yakin +para@.6,2.1,.35
adam güler | yayla | dursun sevinc 0 | yakin
ah kadınlar | yayla | dursun anlat 0 * | yakin
öteki dünyadan | gokyuzu | fadime sevinc 0 |
burayı yönetiyor | yayla | dursun anlat2 0 * |
''', {'yapsığını sorar': 'yaptığını sorar', 'suladım enişte': 'suladım enişte,'})

b('133-memur-boga', '7576305089883802888', (17.0, 64.6), ('BOĞAYI DEVLETE SATTILAR…', 'BİR DAHA KIPIRDAMADI!'), '''
0 | yayla | dede otur ; temel otur ; dursun otur | +cay@-.5,1.05,.26 +cay@.4,1.05,.26
tüm ülkeye | yayla | okuz dur 0 | yakin
satmaya | yayla | dede sevinc ; patron anlat | +para@0,2.3,.42
bakıcıları | ahir | dursun isaret -.7 ; okuz dur .6 |
ineklerin arasına | yayla | inek dur -.95 ; okuz dur .75 |
aradan | yayla | okuz dur 0 | 
ancak boğadan | yayla | dursun dusun -.7 ; okuz dur .6 | "?"
ağacın altına | yayla | okuz dur 0 * | yakin
boğanın bakıcısı | yayla | dursun yuru -1.4..-.7 ; okuz dur .6 |
boğa kardeş | yayla | dursun anlat 0 * | yakin
ne oldu sana | yayla | dursun dusun -.7 * ; okuz dur .6 |
boğa bakıcısına | yayla | okuz dur 0 | yakin
e ne yapalım | yayla | okuz dur 0 * | yakin
biz de | yayla | okuz dur 0 * | yakin
SON | yayla | dursun sasir -.7 ; okuz dur .6 | "!"
''', {'ineklerinin arasına': 'ineklerin arasına', 'boğa kardeşi': '"Boğa kardeş,', 'boğa bakışısına': 'Boğa bakıcısına', 'eee ne yapalım': '"E ne yapalım'})

b('134-verdikce-veriyor', '7590033244469431560', (.9, 49.4), ('BÜYÜK İKRAMİYE ÇIKTI…', 'YOLDA TELEFON ÇALDI!'), '''
0 | ev | dursun sevinc 0 | +para@-.9,2.3,.45 +para@.9,2.3,.45
karısına bile | ev | dursun dusun ; fadime dur |
sabaha karşı | gece | dursun yuru -1.2..1.0 |
tam yarı | yol | dursun telefon 0 | "ZIRR!"
arayan | sokak | genc telefon 0 | yakin
neredesin | sokak | genc telefon 0 * | yakin
dışardayım | yol | dursun telefon 0 * | yakin
çabuk eve | sokak | genc telefon 0 * |
ne oldu | yol | dursun telefon 0 * | yakin
hemen gel | sokak | genc telefon 0 * | yakin
yoksa hasta | yol | dursun telefon 0 * | yakin
yok sizlere | sokak | genc uzgun 0 * | yakin
telefonu kapattıktan | yol | dursun uzgun 0 |
gülmekten | yol | dursun sevinc 0 | yakin
ey güzel | yayla | dursun sevinc 0 * |
verdikçe | yayla | dursun anlat2 0 * | yakin
verdikçe | yayla | dursun sevinc 0 * | +para@-.9,2.3,.45 +para@.9,2.3,.45
kalleş | gokyuzu | fadime kizgin 0 | "!!!"
''', {'kayınmiraderim': 'kayınbiraderi.', 'düşardayım hayırdır': 'Dışardayım, hayırdır?', 'kendini ağlamaz': 'kendini alamaz.', 'da eşkım': 'da...'})

b('135-minik-kusur', '7675000313899683080', (.9, 35.0), ('TERTEMİZ DAMAT ADAYI…', 'MİNİK BİR KUSURU VAR!'), '''
0 | ev | genc dur ; nine dur ; dede dur |
damada | ev | dede anlat 0 * | yakin
damat demiş | ev | genc dur 0 | yakin
içkim yok | ev | genc anlat 0 * | yakin
kahveye | ev | genc anlat2 * ; dede sevinc |
hovardalık | ev | genc isaret 0 * | yakin
kalp kırmam | ev | nine sevinc ; dede sevinc |
saymış da | ev | genc anlat2 0 * |
ama demiş | ev | genc dusun 0 * | yakin
oradaki herkes | ev | nine dusun ; dede dusun | "?"
aman canım | ev | nine sevinc * ; dede sevinc |
deyince biri | ev | dede dusun 0 | yakin
nedir | ev | dede anlat * ; genc dur |
çok yalan | ev | genc sevinc 0 * | yakin
SON | ev | nine sasir ; dede sasir | "!!!"
''', {'iş kim yok sigaram': '"İçkim yok, sigaram', 'kahveye gismem': 'Kahveye gitmem.', 'o vardalık yapmam': 'Hovardalık yapmam,'})

b('136-supermen', '7660880697787272466', (.9, 44.2), ('KARISI “SÜPERMEN” DEDİ…', 'SEBEBİNE BAK!'), '''
0 | gece | dursun yuru -1.2..1.0 |
üstelik | gece | dursun dusun 0 | yakin
karısı son | ev | fadime kizgin 0 | yakin
kocasını | ev | dursun uzgun ; fadime kizgin |
söyle bakalım | ev | fadime isaret 0 * | yakin
valla karıcığım | ev | dursun anlat 0 * | yakin
müşterileri | dukkan | patron sevinc ; dursun sevinc ; genc sevinc | +cay@-.45,1.35,.26 +cay@.45,1.35,.26
eee sonra | ev | fadime kizgin 0 * | yakin
oradan | ev | dursun dusun 0 * | yakin
ben sadece | ev | dursun anlat2 * ; fadime kizgin |
yani sen | ev | fadime isaret 0 * | yakin
ben bir şey | ev | dursun anlat 0 * | yakin
niye ikide | ev | dursun dusun * ; fadime dur | "?"
kadın da | ev | fadime dur 0 | yakin
valla der | ev | fadime anlat2 0 * | yakin
donunu | ev | dursun sasir 0 | yakin
bir de | ev | dursun uzgun ; fadime isaret * |
''', {'alköllü ve de': 'alkollü ve de', "stipris'e gittik": 'striptize gittik,', 'süpermeni dersin': 'Süpermen’i derim.'})

b('137-sigara-molasi', '7562549223250545941', (2.0, 78.4), ('CEHENNEMDE KAPI SEÇTİ…', '4. KAPIYA SEVİNDİ!'), '''
0 | cehennem | temel dusun 0 |
zebaniler | cehennem | zebani isaret 0 * | yakin
öyle bir | cehennem | temel sevinc ; zebani dur |
dört tane | cehennem | temel dusun 0 | "4 KAPI"
kapının bir | cehennem | temel yuru -1.2..0 |
iğneli | cehennem | zebani sevinc 0 | yakin
değdiriyorlar geri | cehennem | dursun sasir .5 ; zebani isaret -.6 | "AAA!"
uuuu demiş | cehennem | temel sasir 0 * | yakin
ikinci kapıyı | cehennem | temel yuru -1.2..0 |
bir bakmış | cehennem | patron sasir ; dursun sasir | "YANIYOR!"
demiş aman | cehennem | temel sasir 0 * | yakin
hemen örtmüş | cehennem | temel yuru .2..1.3 |
üçüncü | cehennem | temel dusun 0 |
yüksek | cehennem | genc yat 0 |
abu | cehennem | temel sasir 0 * | yakin
dördüncü | cehennem | temel yuru -1.2..0 |
bakmış adamlar | cehennem | patron otur ; dursun otur ; genc otur |
ellerinde | cehennem | dursun otur 0 | yakin
tamam demiş | cehennem | temel sevinc 0 * | yakin
öbürlerinden | cehennem | temel anlat 0 * |
hızlıca | cehennem | temel yuru -1.3..0 |
adamların yanına | cehennem | dursun otur ; temel sevinc ; genc otur |
tam yakacak | cehennem | temel sevinc 0 | yakin
zebani | cehennem | zebani isaret 0 * |
arkadaşlar | cehennem | zebani anlat2 0 * | yakin
yemeye | cehennem | zebani sevinc 0 * | yakin
SON | cehennem | temel sasir 0 | "!!!"
''', {'fıçığa değdiriyorlar': 'fıçıya değdiriyorlar,', 'canlı diri diri': 'canlı canlı, diri diri', 'abi etermiş demiş': 'yaşanmaz, demiş.', 'zevani seslenmiş': 'Zebani seslenmiş:', 'bir pokun içinde': 'bir b*kun içinde', 'pokmok olabilir': 'b*k m*k olabilir', 'bitti pok yemeye': 'bitti! B*k yemeye'})

b('138-turk-cehennemi', '7564773892972186887', (0, 69.8), ('İKİ CEHENNEMDEN BİRİ…', 'UYANIK YANLIŞ SEÇTİ!'), '''
0 | yol | patron sevinc -.8 ; temel sevinc .7 | +araba@0,0,.9 genis
azrail türk | cehennem | hakim isaret 0 * | yakin
fark nedir | cehennem | temel dusun ; patron dusun ; dursun dusun | "?"
azrail avrupa | cehennem | hakim anlat 0 * | yakin
türk cehenneminde | cehennem | hakim anlat2 0 * | +kazan@.95,.5,.7
üç tanesi | cehennem | temel anlat * ; dursun sevinc ; genc sevinc |
bir tanesi | cehennem | patron isaret 0 | yakin
ve aradan | cehennem | patron uzgun 0 |
artık kepçe | cehennem | patron uzgun 0 | yakin
arkadaşlarının | cehennem | patron dusun 0 | "?"
hallerini | cehennem | patron yuru -1.3..0 |
oysa onlar | cehennem | temel sevinc ; dursun sevinc ; genc sevinc |
dayanamamış | cehennem | patron sasir 0 | yakin
ben bir kepçesini | cehennem | patron anlat2 0 * | yakin
siz burada | cehennem | patron isaret * ; temel sevinc | +kazan@0,.45,.6
oğlum oğlum | cehennem | temel sevinc 0 * | yakin
bir gün b*k | cehennem | temel anlat 0 * |
bir gün kova | cehennem | dursun anlat2 0 * | yakin
üç aydır | cehennem | temel sevinc * ; patron sasir |
SON | cehennem | patron sasir 0 | yakin "!!!"
''', {'kova bok yersiniz demişler': 'kova b*k yersiniz, demiş.', 'şen şahra gülerek': 'şen şakrak gülerek', 'kepçesini azmedemezken': 'kepçesini hazmedemezken', 'bok olur kava olmaz': 'B*k olur, kova olmaz.', 'kava olur bok olmaz': 'Kova olur, b*k olmaz.', 'bir bok yediğimiz': 'bir b*k yediğimiz'})

b('139-konut-kredisi', '7591723690329476359', (.9, 65.6), ('KÂĞIDA EV ÇİZDİ…', 'TEMEL YANLIŞ ANLADI!'), '''
0 | dukkan | temel sevinc 0 | yakin
rusyaya | dukkan | temel yuru -1.2..0 |
siparişlerini | dukkan | temel otur 0 | +cay@.62,1.1,.3
afet bir | dukkan | kadin dur 0 | yakin
davetkar | dukkan | temel isaret -.7 ; kadin sevinc .7 |
hatun gelip | dukkan | temel otur ; kadin otur |
ancak ikisi | dukkan | temel dusun ; kadin dusun | "?"
hatun çantasından | dukkan | kadin isaret 0 | +kagit@.75,1.9,.42
sigara | dukkan | kadin dur 0 | +kagit@.72,2.0,.6
bizim laz | dukkan | temel anlat ; kadin sevinc |
hatun daha | dukkan | kadin isaret 0 | +sise@.75,1.9,.45
bizimki hemen | dukkan | temel isaret 0 * | yakin
ve en iyi | dukkan | temel sevinc ; kadin sevinc | +sise@0,1.9,.45
hatun bu | dukkan | kadin isaret 0 | +ev_@.75,2.0,.45
100 dolar | dukkan | kadin sevinc 0 | +ev_@-.75,2.0,.45 +para@.75,2.0,.45
bizimki içinden | dukkan | temel dusun 0 | yakin
ulan demiş | dukkan | temel sasir 0 | yakin
banka müdürü | dukkan | temel sevinc 0 | yakin
konut kredisi | dukkan | temel isaret 0 * | +ev_@.8,2.0,.45
SON | dukkan | kadin sasir ; temel sevinc | "?!"
''', {'olan las temel': 'olan Laz Temel'})

b('140-sagir-ziyaret', '7569463976484998408', (1.9, 43.4), ('CEVAPLARI ÖNCEDEN EZBERLEDİ…', 'HASTAYA NE DEDİ?'), '''
0 | sokak | dede dusun 0 |
hastanede yatan | oda | dursun uzgun 0 | yakin
düşünmüş | ev | dede dusun 0 | yakin "?"
klasik | ev | dede isaret 0 |
nasılsın derim | ev | dede anlat 0 * | yakin
ben de oh | ev | dede sevinc 0 * | yakin
hastaneye gidip | klinik | dede yuru -1.3..-.6 ; dursun otur .7 |
nasılsın iyi | klinik | dede anlat 0 * | yakin
ölüyorum | klinik | dursun uzgun 0 * | yakin "AH!"
oh oh | klinik | dede sevinc 0 * | yakin
ne ilaç | klinik | dede isaret * ; dursun otur | +ilac@0,2.1,.35
zehir | klinik | dursun kizgin 0 * | yakin "ZEHİR!"
o ilaç | klinik | dede sevinc 0 * | yakin +ilac@.65,2.1,.3
doktorun | klinik | dede dusun * ; dursun uzgun |
azrail | klinik | dursun kizgin 0 * | yakin
ondan daha | klinik | dede sevinc 0 * | yakin
SON | klinik | dede sevinc ; dursun sasir | "!!!"
''', {})

b('141-tik', '7623785506748550418', (0, 24.6), ('ÖĞRETMEN SORDU, BİLDİ…', 'ADI ORTAYA ÇIKTI!'), '''
0 | ev | dede isaret 0 * | yakin
çocuğum refleks | ev | dede anlat -.7 * ; genc dusun .7 |
insanların | ev | dede dusun 0 * | yakin
öğrenci tiktir | ev | genc sevinc 0 * | yakin
öğretmen aferin | ev | dede sevinc ; genc dur |
senin adın | ev | dede isaret 0 * | yakin
öğrenci | ev | genc dur 0 | yakin
tüleyman | ev | genc sevinc 0 * | yakin
SON | ev | dede sasir ; genc sevinc | "!"
''', {'insanların isteksiz': 'insanların isteksiz'})

b('142-turkiye-kazani', '7645554368988597522', (0, 54.8), ('TÜRK KAZANINDAN ÇIKAN YOK…', 'ZEBANİ SEBEBİNİ BULDU!'), '''
0 | cehennem | zebani anlat 0 | +kazan@-1.0,.55,.8 +kazan@1.0,.55,.8
ve içinde | cehennem | zebani isaret 0 * | yakin
günah işleyenler | cehennem | temel sasir ; dursun sasir | "YANDIM!"
kazandan kafasını | cehennem | patron sasir 0 | +kazan@0,.62,1.35
zebaniler tak | cehennem | zebani kizgin -.8 ; patron sasir .55 | "TAK!"
bir gün | cehennem | zebani dusun 0 | yakin
diğer kazanlarda | cehennem | patron sasir -.75 ; genc sasir .75 | +kazan@-.75,.55,1 +kazan@.75,.55,1
ancak bir | cehennem | zebani sasir -.7 | +kazan@.7,.6,1.25 "?"
baş zebani | cehennem | zebani kizgin 0 | yakin
ne için | cehennem | zebani anlat2 0 * | yakin
yoksa orada | cehennem | zebani dusun 0 * | "?"
zebani şu | cehennem | zebani dur 0 | yakin
olmaz olur | cehennem | zebani isaret 0 * | yakin
çıkmaya çalışanı | cehennem | temel sasir -.5 ; dursun kizgin .5 | +kazan@0,.62,1.6
geri çekiyor | cehennem | zebani sevinc 0 * | yakin
SON | cehennem | temel uzgun -.5 ; dursun sevinc .5 | +kazan@0,.62,1.6
''', {'işleyenlerden bu': 'işleyenler de bu', 'yok sonra da günahkar': 'yoksa orada günahkâr'})

b('143-bilet-almiyor', '7582075075105410311', (0, 74.4), ('30 YIL ÖLMEDİ…', 'AZRAİL SIRRINI SÖYLEDİ!'), '''
0 | dukkan | dede anlat2 0 * | yakin
otuz yıl sonra | dukkan | dede isaret 0 * | "30 YIL"
millet adamı | dukkan | dursun uzgun ; temel uzgun ; patron uzgun |
ve bazıları | dukkan | temel sevinc 0 | yakin
adam otuz | dukkan | dede yuru -1.3..0 |
hey millet beni | dukkan | dede sevinc 0 * | yakin
çocuklarınıza | dukkan | dede isaret -.7 * ; genc sasir .7 |
nesil | dukkan | genc dur ; patron dur ; kadin dur |
içlerinden | dukkan | genc anlat 0 * | yakin
hadi hocaya | sokak | genc yuru -1.6..-.55 ; patron yuru -.4..0.68 |
hocaya olayı | ev | genc anlat * ; hoca dur |
hoca der | ev | hoca isaret 0 * | yakin
hoca rüyada | gokyuzu | hoca dusun 0 | yakin
bu adam neden | gokyuzu | hoca anlat * ; hakim dur |
azrail der | gokyuzu | hakim anlat 0 * | yakin
hoca der | gokyuzu | hoca dusun 0 * | "?"
allahım bana | dukkan | dede sevinc 0 * | yakin +para@.75,2.1,.4
ve duası | gokyuzu | hakim dur ; hoca dur .7 |
hoca der | gokyuzu | hoca isaret 0 * | yakin
neden çıkmıyor | gokyuzu | hoca anlat2 0 * | "?"
madem | gokyuzu | hoca dusun 0 * |
azrail allahın | gokyuzu | hakim dusun 0 * | yakin
bilet almıyor | gokyuzu | hakim anlat2 0 * | yakin "BİLET YOK"
ölmeyim | dukkan | dede sevinc 0 | yakin
''', {'meçsup zanneder': 'meczup zanneder,', 'işlerinden biri': 'İçlerinden biri', "azrail'e konuşur": 'Azrail’le konuşur,', "allah'tan bir dilektir": 'Allahtan bir dilek', "allah'ım bana": 'Allahım bana', "azail allah'ın": 'Azrail, Allahın', 'ki şerefsizden ölmeyim': 'ki ş*refsiz, ölmeyim'})

b('144-dolabin-icinde', '7579849248284495112', (.9, 47.0), ('PENCEREDEN DOLAP ATTI…', '3. ADAM NEREDEN ÇIKTI?'), '''
0 | oda | dursun kizgin 0 * | yakin
karısının | oda | dursun kizgin -.7 ; fadime sasir .7 |
kocaman dolabı | oda | dursun sevinc 0 | +dolap@.0,2.9,.75
pencereden aşağı | sokak | patron sasir -.5 | +dolap@.5,2.9,.8 "!!!"
ancak dolapla | sokak | dursun sasir 0 | +dolap@.75,2.0,.8
öteki dünyada | gokyuzu | hakim dur 0 | 
üç tane | gokyuzu | dursun dur ; patron dur ; genc dur |
birinci adam | gokyuzu | dursun anlat 0 | yakin
dolabı atan | gokyuzu | dursun isaret 0 * | yakin
ikincisi | gokyuzu | patron dur 0 | yakin
dolabın altında | gokyuzu | patron uzgun 0 * | +dolap@.85,2.2,.5
melek | gokyuzu | hakim dusun ; genc uzgun |
peki sen | gokyuzu | hakim isaret 0 * | yakin
adam çekinerek | gokyuzu | genc uzgun 0 | yakin
dolabın içindeki | gokyuzu | genc uzgun 0 * | yakin
SON | gokyuzu | dursun kizgin ; genc sasir | "SEN MİYDİN!"
''', {'adamın bir evine': 'Adamın biri evine', 'üstüne asmış': 'üstüne atmış.'})

b('145-imamin-dogum-yili', '7572941839355923720', (0, 49.8), ('10 YIL SONRA KÖYE DÖNDÜ…', 'KİMSE UNUTMAMIŞ!'), '''
0 | ev | hoca dur 0 | yakin
yanlışlıkla | ev | hoca sasir 0 | yakin "PIRT!"
utancından | ev | hoca uzgun 0 | yakin
eşyalarını | sokak | hoca yuru -1.6..-.55 ; fadime yuru -.4..0.68 |
başka bir | yayla | hoca anlat 0 |
kaçtığı köyü | yayla | hoca dusun 0 | yakin
nasıl olsa | yayla | hoca sevinc 0 * | yakin
köyüne | yayla | hoca yuru -1.3..1.0 |
köyün kahvesinde | dukkan | dede otur ; hoca otur ; dursun otur | +cay@-.5,1.05,.26 +cay@.45,1.05,.26
hoş sohbet | dukkan | hoca anlat 0 * | yakin
küçük bir | dukkan | hoca dur ; genc dur |
adın ne | dukkan | hoca isaret 0 * | yakin
abi adım | dukkan | genc anlat 0 * | yakin
yaşımı tam | dukkan | genc dusun 0 * | "?"
imamın | dukkan | genc sevinc 0 * | yakin
SON | dukkan | hoca sasir 0 | yakin "!!!"
''', {'yanlışlıkla oluşturmuş': 'yanlışlıkla os*rmuş.', 'imamın osulduğu': '"İmamın os*rduğu'})

b('146-brezilyali-es', '7568877387643964680', (1.9, 60.0), ('PATRONUN EŞİ BREZİLYALI…', 'NASIL KURTARDI?'), '''
0 | dukkan | genc anlat 0 | yakin
patronu | dukkan | patron isaret 0 | yakin
seni tebrik | dukkan | patron sevinc * ; genc sevinc |
seni brezilyadaki | dukkan | patron anlat2 0 * | yakin
hemen eşyalarını | dukkan | patron isaret * ; genc dusun |
adamın sevineceğini | dukkan | patron sevinc 0 | yakin
ama adam | dukkan | genc kizgin 0 | yakin
olmaz öyle | dukkan | genc kizgin * ; patron sasir |
niye diye | dukkan | patron dusun 0 * | yakin
ya futbolcu | dukkan | genc anlat2 0 * | yakin
benim ne | dukkan | genc isaret * ; patron kizgin |
sen ne | dukkan | patron kizgin 0 * | yakin "NE?!"
benim demiş | dukkan | patron kizgin * ; genc sasir |
pazarlamacı | dukkan | genc uzgun 0 * | yakin
karınız hangi | dukkan | genc sevinc * ; patron kizgin |
SON | dukkan | patron sasir 0 | "?!"
''', {'oraya gitsmem demiş patron': 'oraya gitmem, demiş. Patron', "brezilya'daki": 'Brezilyadaki'})

b('147-ilk-hata', '7634248828656323848', (0, 47.5), ('ATM 1 MİLYAR FAZLA VERDİ…', 'KAYSERİLİ SUSTU!'), '''
0 | sokak | genc anlat 0 | yakin
bir ay | dukkan | genc dur ; patron isaret |
gidip atmye | sokak | genc isaret 0 | +atm@.85,1.0,1.0
ve parayı | sokak | genc sevinc 0 | yakin +para@.6,2.1,.35
bir milyar | sokak | genc sasir 0 | yakin "+1 MİLYAR"
çok sevinmiş | sokak | genc sevinc 0 | +para@-.85,2.2,.4 +para@.85,2.2,.4
gitmiş parayı | dukkan | genc sevinc 0 | +para@.8,2.1,.45
ikinci | dukkan | genc uzgun ; patron dur |
sonra tekrardan | sokak | genc isaret 0 | +atm@.85,1.0,1.0
bakmış ki iki | sokak | genc sasir 0 | yakin "-2 MİLYAR"
hemen muhasebeye | sokak | genc yuru -1.2..1.1 |
neden benim | mahkeme | genc kizgin * ; patron dur |
muhasebedeki | mahkeme | patron dusun 0 | yakin
neden geçen | mahkeme | patron isaret 0 * | yakin
az yatırınca | mahkeme | patron kizgin * ; genc dusun |
kayserili genç | mahkeme | genc dur 0 | yakin
benim prensibimdir | mahkeme | genc isaret 0 * | yakin
ben ilk | mahkeme | genc sevinc 0 * | yakin
SON | mahkeme | patron sasir ; genc sevinc | "!!!"
''', {"atm'ye kartını takmış ve": 'ATMye kartını takmış ve', 'eksik parayı atmış': 'eksik para yatmış.', '2 ay fazla yatınca sessiz sıkmirde': 'geçen ay fazla yatınca sesiniz çıkmir de', 'figan edirsiz': 'figan edirsiz?'})

b('148-yabanci-dil', '7583806742710979858', (1.2, 50.28), ('TURİST ADRES SORDU…', 'ERZURUMLU NE DEDİ?'), '''
0 | sokak | dursun dur ; genc dur |
istanbula iş | sokak | dursun yuru -1.6..-.55 ; genc yuru -.4..0.68 |
biraz dolaştıktan | sokak | dursun uzgun ; genc uzgun |
ve dilenmeye | sokak | dursun dusun 0 | yakin
bir caminin | sokak | dursun otur ; genc otur |
dilenmeye başlamışlar | sokak | dursun otur 0 | yakin
tam o | sokak | patron yuru -1.3..0 | +gazete@0,3.05,.35
bir adres | sokak | patron isaret 0 * | yakin "WHERE?"
bizim erzurumlular | sokak | dursun dusun ; genc dusun | "?"
turist gitmiş | sokak | patron yuru -.2..1.4 |
bizim erzurumlular | sokak | dursun otur ; genc otur |
ula mehmet | sokak | genc anlat 0 * | yakin
bizim yabancı | sokak | genc isaret * ; dursun dusun |
öğrenirsek | sokak | genc sevinc 0 * | yakin
yanındaki | sokak | dursun kizgin 0 | yakin
ula deminki | sokak | dursun isaret 0 * | yakin
biliyor da | sokak | dursun kizgin * ; genc sasir |
daha gideceği | sokak | dursun anlat2 0 * | yakin
SON | sokak | dursun sevinc ; genc sasir | "!"
''', {'bizim erzurumların yanına': "bizim Erzurumluların yanına", 'bizim erzurumlar anlamamış': 'Bizim Erzurumlular anlamamış', 'bizim erzurumlar kendi': 'Bizim Erzurumlular kendi', 'ne pogay arıyor': 'ne b*k arıyor?'}, hesap='can.halil25')
BOLUM['147-ilk-hata']['hesap'] = 'can.halil25'

BOLUM.pop('126-uc-korku')   # 30'da kalsın: fıkra değil, söz
