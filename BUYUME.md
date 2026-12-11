# Büyüme Kitabı — Büyüme Şefi'nin kuralları

Her bölümü üreten çalışma bu dosyayı **CLAUDE.md'den sonra okur ve uygular.**
"Güncel dersler" bölümünü her sabah Büyüme Şefi `istatistik/ozet.md` verisine bakarak günceller.

## Sabit kurallar (izleyiciyi tutma)
1. **İlk 1,5 saniye = kanca.** Video **merak kartı + hikâyenin ilk sorusu/cümlesiyle** doğrudan açılır
   (012/013/016 düzeni). Soğuk açılış + "geri sarma" kullanılmaz: veriyle en kötü tutan açılış (002, %24).
2. **Ekranda kanca yazısı:** İlk 3 saniye boyunca üstte büyük, 2 satırı geçmeyen bir soru/merak
   cümlesi: örn. "Kontür için gece 3'te yabancıyı aradı 😳", "Bu adam askerde ne yaptı?".
   Cevabı vermez, merak bırakır.
3. **İlk 3 saniyede hareket:** Durağan sahneyle açma; zoom, karakter girişi ya da sallanma olsun.
4. **Ölü hava yok:** Konuşmadaki >0,7 sn'lik sessizlikleri ve "ıı/eee" boşluklarını kes
   (ses ve görüntüyü birlikte kırp). Uzun girişleri kısalt.
5. **Her 3–5 saniyede yeni görsel bilgi:** sahne değişimi, yakın çekim, ikon/düşünce balonu,
   ekran sarsıntısı, sayaç. Göz hep yeni bir şey görsün.
6. **Altyazı:** kelime kelime karaoke, ortada, büyük; vurgulu kelime sarı ve %12 büyük.
7. **İlerleme çubuğu:** ekranın üstünde ince, dolan bir çubuk (izleyici sonu görmek ister).
8. **Döngü sonu:** son kare ilk kareye görsel olarak bağlansın (aynı sahne / aynı karakter),
   video bittiğinde baştan izleniyormuş gibi aksın. Sona "Takip et, devamı geliyor" yazısı koyma;
   döngüyü bozar. Bunun yerine son 1 sn'de küçük bir "@cizgikesitai" imzası.
9. **Süre:** 40–55 sn ideal (veri 10.12: viral 016/020 54–55 sn, %60–62 tutma; 65–114 sn'likler %32–43). 60 sn'yi geçen
   hikâyeyi en güçlü bölüme kırp; kahkaha/alkış aralarını kes (giriş+gelişme+final korunur).
10. **Kapak:** kanca yazısıyla aynı cümle, büyük yazı, şaşkın yüz; ortadaki 3:4 alanda.
11. **Açıklama:** ilk satır kanca (125 karakteri geçmesin), sonra yorum sorusu
    ("Senin de böyle bir anın var mı?"), sonra ses kaynağı ve **3–5 konu etiketi** (Instagram 18.12.2025'ten beri en fazla 5 sayıyor; #keşfet/#reels/#viral gibi genel
    etiket yok, `#cizgikesitai` her zaman dahil). Paketlerken `python3 araclar/aciklama_kontrol.py videolar/<bölüm>` → HAZIR ya da BAK olmalı.
12. **Seri hissi:** tekrar eden karakterler ve başlık formatı ("Anlatılan çizildi #12") takipçi kazandırır.

## Ölçüler (Büyüme Şefi takip eder)
- **Ort. izleme süresi / video süresi** (tutma oranı) — en önemli ölçü. Hedef > %60.
- **Paylaşım ve kaydetme / erişim** — keşfete çıkmanın en güçlü sinyali. Hedef > %2 (viral 016 %4,7, 020 %3,3; diğerleri < %1,2).
- **Erişim / takipçi** — keşfete çıkıp çıkmadığını gösterir.

## Kullanıcı geri bildirimi (kalıcı)
- 004-008 REDDEDİLDİ: hepsi aynı anlatıcıdan (@standupkomedi70), aynı tarz, senkron baştan savma.
  → Aynı hesaptan art arda bölüm YOK (son 5 bölümde bir hesap en fazla 1 kez).
  → Türleri gerçekten karıştır: yayıncı kesiti, sokak röportajı, sıradan insanın hikâyesi, iki kişilik diyalog.
  → Jüri her adayı TEK TEK puanlar ve gerekçe yazar; toplu puan yasak.
  → Senkron: sahne geçişleri ve görsel şakalar kelime zaman damgasına oturur; konuşan kişinin ağzı oynar,
    diğerlerinin oynamaz; altyazı düzeltmeleri dikkatle yapılır.


- **(2026-12-05) 010 ve 011 reddedildi; 009 onaylandı.** Kullanıcı: "halktan insanların anlattığı hikâyelerden kesitler bul; pro stand-upçılar olmasın." Sonuç:
  - Asıl kaynak türü artık **sıradan insanların kendi başından geçeni anlattığı videolar** (sokak röportajında "başınıza gelen en komik olay", amca/teyze/taksici/esnaf anlatıları, kendi telefonuna anı anlatan normal insanlar).
  - **Onaylanan örnek: 012-kirmizi-oje** ("Tam bu iyi"). Konuşanlar (@hasancankaya) seyircilerinin anlattığı anılar bu türün en iyi kaynağı; sunucu yalnız soru soruyorsa uygundur. YouTube indirme engelli → TikTok kopyalarını kullan.
  - **(2026-12-05) 014 ve 015 reddedildi:** "Konusu sıkıcıydı, komik gelmedi; çizimlerde sorun yok." Sonuç: seçim ölçütü **komiklik**. Olayı ilk cümlede söyleyip tahmin edilir biten anılar elenir; hazırlık → beklenmedik patlama yapısı aranır (012, 009 gibi). Adaylar seyirci kahkaha yoğunluğuyla (`araclar/kahkaha_olc.py`) ön elemeden geçer.
  - ~~Profesyonel stand-up'çı, sahne komedyeni yok.~~ **(2026-12-10 güncel: CLAUDE.md'ye göre stand-up gösterilerinin hikâye/anı bölümleri artık asıl kaynak; Konuşanlar kesiti kullanılmaz.)** Yayıncı kesiti ancak çok güçlüyse ve seyrek (009 gibi).


## Referans: @cizgiseleniste (kullanıcının "hikâyeler bu tarzda olacak" dediği sayfa, 2026-12-05)
İncelenen 3 reel (43 bin, 9,8 bin beğeni): trafik polisi ↔ ceza yiyen sürücü; müşteri hizmetleri ↔ küfreden müşteri (İlyas);
@anlatanadam'ın karısı ve ergen oğlu hikâyesi.
- **İçerik:** gerçek ses kaydı, çoğunlukla **iki kişilik tartışma/diyalog** (otorite ↔ sıradan vatandaş): polis, çağrı merkezi, aile.
  Gerilim tırmanır, absürt cümleler ("iki katını yaz", "yakarım bu arabayı") ve **ters köşe** (ilk yardım kiti için 4.000 TL daha).
  Küfür serbest, sesde kalır, altyazıda yıldızlanır. Herkesin yaşadığı tanıdık durumlar.
- **Görsel:** sıcak retro palet, kâğıt/eski baskı dokusu; ayrıntılı Türk mekânları (kilim, berjer, duvar saati, çay bardağı, tabela);
  **tam boy**, abartılı karakterler (kızaran yüz, buhar, yumruk); telefon konuşmasında bölünmüş ekran; şakayı taşıyan
  nesneler (ceza makbuzu, tutar yazılıyor). Altyazı ortada, kalın beyaz, kontürlü; fazladan "BAŞLIK" pop yazısı neredeyse yok.
- **Kaynak arama önceliği:** 1) çağrı merkezi / operatör kavgası ses kayıtları, 2) ~~trafik/çevirme diyalogları~~ (2026-12-10'dan beri polis/memur tartışması YOK), 3) anlatıcı hesapları
  (@anlatanadam gibi aile hikâyeleri), 4) tartışma içeren yayıncı/sokak anları.

## Güncel dersler
_(Büyüme Şefi, 2026-12-11 sabah — veri: 14 yayınlı Reels, @cizgikesitai **490 takipçi** (10.12'de 458, +32). İzin hatası yok, insights tam.
**Dikkat:** 019/021/022/023 10.12'de (Per 12:03/15:03/18:05/20:02) çıktı, <24 saatlik; erişimleri büyüyebilir ama tutma ve paylaşım oranı
ilk saatlerde zaten belli olur. Örnek hâlâ küçük (n=14, 2 viral): güçlü eğilim, kesin yasa değil.)_

| Bölüm | Tür / konu | Süre | Ort. izleme | Tutma | Erişim | P+K / erişim | Yorum | Kanca yazısı | Yayın (İst.) |
|---|---|---|---|---|---|---|---|---|---|
| 016-agaca-selam | halktan askerlik anısı | 54,7 | 32,5 | %59 | **410.224** | **%4,7** | **53** | "3,5 SAAT AĞACA SELAM" (sonuç + sebep saklı) | Cmt 13:18 |
| 020-ambulans-kahve | Konuşanlar, meslek/112 | 54,5 | 33,8 | %62 | **41.924** | **%3,3** | 3 | "NASIL SEVGİLİ OLDU?" | Cmt 16:51 |
| 018-orijinal-egzoz | polis diyaloğu (artık yasak) | 46,4 | 22,8 | %49 | 10.415 | %0,35 | 4 | alıntı | Cmt 20:15 |
| 022-dugunde-tanisma | Konuşanlar, aşk | 48,1 | 27,8 | %58 | 6.225 | %0,53 | 0 | "ADAMIN KENDİ DÜĞÜNÜ!" | Per 18:05 |
| 023-cam-komandosu | Konuşanlar, aşk/aldatılma | 32,5 | 22,4 | **%69** | 5.665 | %0,14 | 0 | "Nereden öğrendi? / KONUŞANLAR'DAN!" | Per 20:02 |
| 012-kirmizi-oje | Konuşanlar, aile | 51,5 | 31,7 | %62 | 5.194 | %0,17 | 0 | yarım olay | Cum 21:00 |
| 013-bayram-sekeri | Konuşanlar, aile | 33,1 | 18,6 | %56 | 4.123 | %0,29 | 0 | soru | Cum 12:21 |
| 017-aksam-aksam | polis diyaloğu (artık yasak) | 36,7 | 22,4 | %61 | 3.131 | %0,22 | 0 | olay cümlesi | Cmt 15:02 |
| 001-portakalci | stand-up, askerlik | 113,7 | 49,0 | %43 | 2.067 | **%1,2** | 0 | olay cümlesi | Per 16:16 |
| 002-evtasima | stand-up | 64,7 | 20,6 | **%32** | 1.968 | %0,76 | 0 | soğuk açılış | Per 17:35 |
| 019-dovme | Konuşanlar, aşk (25 sn deneyi) | 25,7 | 14,5 | %56 | 1.476 | %0,41 | 0 | "3 aylık sevgilisinin tarihini / DÖVME" | Per 12:03 |
| 021-umre-bileti | Konuşanlar, aşk | 50,4 | 20,6 | **%41** | 1.460 | **%0,07** | 0 | "AMA KIZ YARIN UMREDE!" | Per 15:03 |
| 003-whatsapp-gruplari | stand-up | 35,7 | 24,3 | %68 | 911 | %1,1 | 0 | soru kartı | Per 21:36 |
| 009-sahte-baba | yayıncı kesiti | 37,4 | 20,8 | %56 | 893 | %0,45 | 0 | olay cümlesi | Cum 15:23 |

1. **Patlatan şey PAYLAŞIM; tutma yalnız giriş bileti.** 023 en yüksek yeni tutmayı aldı (%69) ama P+K %0,14 → 5,7 bin erişimde kaldı.
   016/020 (%4,7 / %3,3) dışında hiçbir bölüm %1,2'yi geçmedi. → Jüri'de **"Kitle" = "Bir arkadaşına/aile grubuna atılır mı?"**; 8'in altını seçme.
   Paylaşılanların ortak formülü: **herkesin tanıdığı kurum/rol (komutan, 112, doktor) + iki vuruşlu ters köşe.**
2. **Aşk/sevgili teması doydu.** Son 4 yayın (019, 021, 022, 023) hepsi Konuşanlar + aşk/ilişki: ort. P+K %0,29, **0 yorum**, 020'nin başarısı
   tekrarlanamadı. Konuşanlar kaynağı zaten kapatıldı (CLAUDE.md, 10.12). → Yeni bölümlerde aşk/ilişki **5 bölümde en fazla 1**;
   öncelik **askerlik, meslek/iş yeri, aile-akraba, yolculuk/otobüs** gibi ortak deneyimler.
3. **Askerlik = hesabın kimliği; stand-up askerlik anısı artık kaynak.** 490 takipçinin çoğu 016'dan; 001 (stand-up askerlik) da paylaşımda 3. (%1,2).
   → Yeni üretimin **yarısı askerlik/kışla anısı** olsun (halktan TikTok + TuzBiber gibi stand-up gösterilerinin hikâye bölümleri).
   Başlık serisi: "Askerlik anıları #2, #3…". Stand-up'ta 001/002 hatası tekrarlanmasın: **60 sn'yi geçeni kırp**, soğuk açılış yok.
4. **Süre 40–55 sn; kısa deney başarısız.** 019 (25 sn) tutma %56'da kaldı ve paylaşılmadı; 32–37 sn'likler %60–69 tutuyor ama hiçbiri
   %0,5 P+K'yı geçmedi. İki viral 54–55 sn. 65+ sn'likler %32–43. → Hedef **45–55 sn**; ikinci vuruşa kadar kesme, yalnız kahkaha/boşluk kırp.
5. **Kanca ve açıklama finali ELE VERMESİN.** 021'in kancası ("AMA KIZ YARIN UMREDE") ve açıklama ilk satırı tüm hikâyeyi söylüyor
   ("…Ukrayna biletini yırtıp o da Umre'ye gitti") → **en kötü tutma (%41) ve en düşük paylaşım (%0,07)**. 023 açıklaması da sonu veriyor.
   016 ise sonucu söyleyip **sebebi** sakladı. → Kanca yazısı: rakam/süre/absürt sonuç + "…"; açıklamanın ilk 125 karakterinde ikinci vuruş YASAK,
   özet satırı yalnızca kurulumu anlatsın. Alıntıyla açma (018, %49).
6. **Yorum sorusu kişisel ve tek kelimelik olsun.** 016 "Komutan 'Hangi takımdasın?' diye sorsa ne derdin? 👇" → 53 yorum; diğer 13 bölüm toplam 10.
   → Soru izleyicinin **kendi cevabını/anısını** istesin ("Senin komutanın ne derdi?", "Memleketin neresi?", "Sen olsan ne yapardın?"),
   "Sizce kim haklı?" türü değil.
7. **Yayın sırası içerikten daha az önemli, ama stok dengesi kritik.** Per 12:03 (019) ve 15:03 (021) en düşük, 18:05/20:02 daha iyi; viral ikili Cmt
   öğleden sonra. Stok **39/40** ve **34'ü Konuşanlar** → önümüzdeki ~9 gün aşk ağırlıklı Konuşanlar yayınlanacak. → Kalan üretim hakkı
   askerlik/stand-up'a gitsin. **Yayın sırası artık `stok_sira.txt`'de** (kullanıcı onayı 11.12): `stok_sec.py` önce bu listeyi izler.
   Meslek/askerlik/aile önde, aşk bölümleri 4'te 1'e seyreltildi, en güçlüler (024 askerlik, 062, 043) Cmt-Paz 15:00/18:00'de.
   Yeni üretilen güçlü bölümü (askerlik/stand-up) Büyüme Şefi listenin önlerine ekler; listede olmayan bölüm en sona düşer.

**Deney sonuçları (10.12 planı):** (c) 25 sn'lik 019 tutmayı %70'e çıkarmadı (%56) → kısa format bırakıldı. (a) "Askerlik #2" henüz yayınlanmadı (043 stokta),
(b) kişisel soru deneyi yeni 4 bölümde uygulanmadı (0 yorum). **Bu hafta:** 043 ile (a), yeni her bölümde (b), ve "açıklama sonu vermesin" kuralıyla 021 tipi düşüşü ölç.

### Bugünün av listesi (Trend Avcısı)
_Stok 39/40 → bugün en fazla 1 bölüm. Konuşanlar ve polis/memur diyaloğu YOK. Aşk konusu değil, ortak deneyim ara:_
- **Stand-up askerlik anısı (1. öncelik):** TikTok @tuzbiberstandup "🎤" klipleri → "askerlik", "acemi", "komutan", "nöbet" geçenler (061–063 dışı yeni bölüm;
  aynı komedyenden art arda olmasın, İsa Çulun 2 kez kullanıldı).
- **Halktan askerlik anısı:** "askerlik anısı komutan", "acemi birlikte başıma gelen", "nöbette başıma gelen olay", "dedem askerlik anısı" (016 kaynağı @sabriulu türü derlemeler; aynı video olmasın).
- **Meslek/iş yeri ters köşesi (020 formülü, Konuşanlar dışı):** "hemşire anısı komik", "garsonluk anısı", "kuryeyken başıma gelen", "taksici anısı".
- **Aile telefon kaydı / çağrı merkezi:** "babamı aradım tepkisi", "annemi şakayla aradım", "müşteri hizmetleri komik ses kaydı" (bölünmüş ekran; çocuk sesi yok).
- **Sokak röportajı "başına gelen en komik olay":** @semihvarol dışı hesaplar; "sokak röportajı en komik anın", "başına gelen en saçma olay".
