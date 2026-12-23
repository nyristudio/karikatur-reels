# Büyüme Kitabı — Büyüme Şefi'nin kuralları

Her bölümü üreten çalışma bu dosyayı **CLAUDE.md'den sonra okur ve uygular.**
"Güncel dersler" bölümünü her sabah Büyüme Şefi `istatistik/ozet.md` verisine bakarak günceller.

## Sabit kurallar (izleyiciyi tutma)
1. **İlk 1,5 saniye = kanca.** Video **merak kartı + hikâyenin ilk sorusu/cümlesiyle** doğrudan açılır
   (012/013/016 düzeni). Soğuk açılış + "geri sarma" kullanılmaz: veriyle en kötü tutan açılış (002, %24).
2. **Ekranda kanca yazısı:** İlk 3 saniye boyunca üstte büyük, 2 satırı geçmeyen bir merak
   cümlesi: örn. "Kontür için gece 3'te yabancıyı aradı 😳". Düz olay cümlesi tercih edilir (veri 18.12: %53 tutma, soru kancası %46; stand-up'ta bile 066 "ÖLÜ DİRİLDİ!" %62, 067 "ATLETİ DE Mİ?!" %37).
   Cevabı vermez, merak bırakır.
   **2b. İlk 3 saniyede başka yazı yok:** ekranda yalnız kanca kartı + altyazı. Pop yazı, etiket, konuşma/düşünce balonu kart kaybolduktan sonra
   (veri 21.12: fazladan yazılı açılış %40 tutma, temiz açılış %58). İlk karede hikâyenin nesnesi/mekânı görünsün, genel oda fonu olmasın.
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
9. **Süre:** 45–57 sn ideal (veri 18.12: < 40 sn bölümlerin medyan erişimi ~1,6 bin, 45–75 sn olanlarınki ~5,4 bin; patlayanlar 53–57 sn, %59–62 tutma). 40 sn altına ancak hikâye gerçekten bitiyorsa in. 60 sn'yi geçen hikâyeyi en güçlü
   bölüme kırp; kahkaha/alkış aralarını kes. **İstisna:** akışı her 5 sn'de yeni vuruş veren güçlü hikâye 75 sn'ye kadar kalabilir
   (024, 71 sn, %58 tutma). Tutmayı süre değil konu+kanca belirliyor (050, 47 sn, %27).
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
_(Büyüme Şefi, 2026-12-23 sabah — veri: 56 ölçülen Reels, @cizgikesitai **623 takipçi** (22.12'de 616, +7). İzin hatası yok, insights tam.
Hesaplar 116 (016 tekrarı) ve < 12 saatlik 057 hariç yapıldı. Yeni üretim zamanlanmış görevlerde kapalı; dersler **stok sırasını** ve ana sohbetteki üretimi yönlendirir.
Gruplar küçük, konu/kaynak/saat birbirine karışıyor: **eğilim, kesin yasa değil**. 22.12 bölümleri < 24 saatlik.)_

**22 Aralık'ın 4 bölümü (Salı):**

| Bölüm | Kaynak / konu | Süre | Tutma | Erişim | P+K / erişim | Yayın (İst.) |
|---|---|---|---|---|---|---|
| 076-navigasyon-kahpe-v | @swift.hoteltr **vektör**, babam + navigasyon | 52 | %41 | 1.840 | %0,38 | 12:05 |
| **027-on-koltuk-ayrilik** | Konuşanlar, araç yüzünden ayrılık | 39 | **%53** | **6.047** | %0,25 | 15:05 |
| 095-fasulyesiz-fasulye | @viralmasallar, anne/yemek | 32 | %28 | 1.253 | %0,64 | 18:04 |
| 057-falci-tahmin | Konuşanlar, falcı | 36 | %30 | 194 (< 12 sa) | %0 | 21:05 |

1. **Kaynak hesabı en güçlü belirleyici (n=56).** Konuşanlar (@konusanyuzler n=23 medyan %54 tutma / 2,4 bin erişim; @konusanlarklip n=4 %58 / 12 bin)
   > @tuzbiberstandup (n=7, %49 / 4,0 bin) > @swift.hoteltr (n=6, %41,5 / 2,2 bin; 040 ve 072 %57–58, diğer 4'ü %27–42) > **@viralmasallar (n=4, %27,5 / 1,7 bin)**.
   → **Kullanıcı isteği 23.12: önce 118–168 (yeni bölümler), eski stok onlar bitince.** Eski stok kendi içinde bu sıralamayı izler; V'ler en sona.
2. **@viralmasallar ölçümü (b) bitti: 18:00'de de tutmadı (095 %28, ort. izleme 9 sn).** Hesabın 4 bölümünün hiçbiri %40'ı geçmedi; 089/090 (@erzurumairlines, aynı tarz) %32/%40.
   Sorun anlatım hızı: olay 10. saniyeden sonra geliyor. → Stoktaki 14 V **30.12'den sonra**, kısalar önce. Üretimde bu tarzı alırsan ilk cümle olayın ortasından başlamalı; 5 sn içinde vuruş yoksa alma.
3. **Vektör tarzı tek başına kurtarmıyor (ölçüm (a) yarı yarıya):** 072 (hastane, tek mekân) %57 / 13,7 bin; 076 (navigasyon, aynı tarz) %41 / 1,8 bin.
   Fark konuda: 072'de ilk cümle olayın içinden ("Yeşili getirin"), 076'da kurulum uzun. → 079 (24.12) ve 073 (25.12) üçüncü/dördüncü ölçüm; ikisi de %50 altıysa vektör artık öncelik değil, eşit seçenek.
4. **Tutma erişimi açıyor, eşik ~%57:** ≥ %57 bölümlerin medyan erişimi **8,7 bin** (n=17), %50–57 **2,9 bin** (n=12), < %50 **1,8 bin** (n=27).
   Paylaşım+kaydetme ise konuya bağlı: meslek/kurum içinden anılar (047 %3,7, 069 %4,0, 020 %3,2, 089 %2,8) paylaşılıyor; Konuşanlar izleniyor ama paylaşılmıyor (%0,1–0,4).
5. **İlk 3 saniye ve ilk cümle kuralı geçerli:** temiz açılış (yalnız kanca + altyazı) %58 / 5,7 bin; kalabalık açılış %40 / 1,9 bin (21.12, n=49).
   Kısa olmak kurtarmıyor (095 32 sn %28, 096 37 sn %25); 45–57 sn ve ilk cümlesi olay olan bölümler tutuyor.
6. **Süre 40–57 sn.** 60 sn+ bölümler medyan %38; tek istisna akışı her 5 sn'de vuruş veren 024 (71 sn, %60). → Stoktaki 60 sn+ bölümler (075, 028, 041, 077, 048, 074, 098, 062 ve uzun V'ler) 28.12'den sonra.
7. **Saat: Konuşanlar her yuvada ~%52–56 tutuyor** (12:00 032 %56, 15:00 025/027 %55/%53, 18:00 039/058 %52); yuvalar arası farkı kaynak yaratıyor (18:00 ve 21:00'de V'ler vardı).
   21:00'de K ölçümü (057) henüz 12 saatlik ve 194 erişimde: yarın kesinleşir. **Hafta sonu erişim ~2 kat** (medyan 4,0 bin / 2,1 bin) → en güçlü akraba/araç bölümleri 26–27.12'de.

**Bu hafta ölçülecek:** (a) vektör 079 (24.12 12:00) ve 073 (25.12 12:00) %50'yi geçiyor mu; (b) 21:00'deki K'ler (046, 033, 037, 051) %50 tutuyor mu (057'nin düşüklüğü saat mi, konu mu);
(c) stand-up bölümleri (084, 080, 061) 18:00'de %49 hesap medyanını tutturuyor mu (V yuvasının yerine geçtiler).
**Not:** Stokta 43 onaylı bölüm var (bugünkü 113 dahil); günde 4 ile **2 Ocak 18:00'de biter**. Üretim kapalı kaldıkça 3 Ocak'tan itibaren yayın durur: kullanıcı ana sohbette yeni üretim açmalı
(tercihen Konuşanlar-benzeri soru-cevap ritminde ama farklı hesaplardan, birinci ağız, 45–57 sn). 113, 3D sürüm onayı beklendiği için 23.12 12:00'de bırakıldı.

### Av listesi (Trend Avcısı — üretim ana sohbette açılırsa)
_Kural (CLAUDE.md 18.12): stand-up YOK, Konuşanlar sürekli değil, polis/memur tartışması YOK; halktan kişinin birinci ağızdan, kısa, absürt sonlu gerçek anısı; kaynaklar farklı hesaplardan. Hedef 45–57 sn, giriş ≤ 3 sn; ilk cümlesi olayın ortasından başlayan kaynakları seç:_
- **Akraba/aile/köy rezaletleri (kullanıcı önceliği; 066 köy hikâyesi 23 bin erişim):** TikTok "köyde başıma gelen", "ineği satarken", "eniştem", "kayınpederim", "kaynanam başıma gelen", "bayram ziyareti rezalet", "akraba düğünü olay"; @anlatanadam benzeri aile anlatıcıları.
- **Sokakta "başınıza gelen en komik olay" soran röportajlar:** soruyu sunucu sorar, halktan kişi birinci ağızdan anlatır (Konuşanlar'ın tuttuğu soru-cevap ritmi, ama farklı hesaplar): "sokak röportajı başıma gelen", "mikrofon uzattık anı".
- **Askerlik birinci ağız (016, 024 formülü):** "acemi birlikte başıma gelen", "nöbette olan olay", "komutan beni yakaladı"; TikTok @asker.kolisi ve tek tek askerlik anısı anlatan hesaplar. 60 sn'yi geçenleri kırp.
- **Araç/ehliyet/yol (035, 040, 030, 025 formülü):** "ehliyet sınavında başıma gelen", "babam araba satarken", "otostop anısı", "dolmuş şoförü anısı"; kaza görüntüsü yok.
- **Vektör tarzına uygun, tek mekânlı birinci ağız anılar (072 formülü, %58 / 11 bin):** hastane, otel, uçak, düğün salonu gibi tek mekânda geçen, ilk cümlesi olayın içinden başlayan anılar; TikTok "hastanede başıma gelen", "refakatçiyken", "otelde başıma gelen olay". @swift.hoteltr derlemelerinde 3x üstü olanlar.
- **Mesleğin içinden (047, 020, 069 formülü):** "kuryeyken başıma gelen", "garsonken müşteri", "hemşire nöbet anısı", "berber anısı", "banka gişesinde"; P+K en yüksek tür.
- **Kurum/hizmet hattı ses kayıtları (047 çağrı merkezi %3,7 P+K, 069 türbülans anonsu %4,0):** "müşteri hizmetleri komik konuşma", "operatörle kavga ses kaydı", "pilot anonsu komik", "kargo şubesi tartışma"; polis/memur hariç. En çok paylaşılan tür; 45–57 sn kes.
