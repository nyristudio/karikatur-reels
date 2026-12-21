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
_(Büyüme Şefi, 2026-12-21 sabah — veri: 50 ölçülen Reels, @cizgikesitai **610 takipçi** (20.12'de 602, +8). İzin hatası yok, insights tam.
Hesaplar 49 bölümle yapıldı; 116 (016'nın tekrarı) ayrı tutuldu. Yeni üretim zamanlanmış görevlerde kapalı; dersler **stok sırasını** ve ana sohbetteki üretimi yönlendirir.
Gruplar küçük; konu/kanca/kaynak birbirine karışıyor: hepsi **eğilim, kesin yasa değil**. 20.12 bölümleri < 24 saatlik.)_

**20 Aralık'ın 4 bölümü (Pazar):**

| Bölüm | Kaynak / konu | Süre | Tutma | Erişim | P+K / erişim | Yayın (İst.) |
|---|---|---|---|---|---|---|
| **032-tirda-unuttuk** | Konuşanlar, araç + kardeş | 46 | **%56** | **5.710** | %0,19 | 12:03 |
| 115-sut-kaynatma | @swift.hoteltr, erkeklerin hâli | 49 | %39 | 1.702 | %0,35 | 15:02 |
| 039-cimri-eniste | Konuşanlar, akraba | 55 | %51 | 3.072 | %0,42 | 18:07 |
| 116-agaca-selam-tekrar | 016'nın tekrarı (kullanıcı isteği) | 55 | %48 | 6.888 | %0,71 | 20:59 |

1. **YENİ, en net fark: ilk saniyede üçüncü yazı olmasın.** 49 bölümün 1. saniye karesine tek tek bakıldı. Kanca kartı + altyazı dışında
   pop yazı ("ANTALYA HİKÂYESİ") ya da konuşma/düşünce balonu olan 20 bölüm: medyan **%40 tutma, 1,9 bin erişim**; olmayan 29 bölüm: **%58, 5,7 bin**.
   Tutması ≥ %57 olan 16 bölümün 15'i temiz açılışlı. Yalnız Konuşanlar içinde de aynı: %45 (n=7) / %58 (n=18).
   → Üretimde ilk 3 sn'de ekranda **yalnız kanca kartı + altyazı**; pop yazı ve balon kart kaybolduktan sonra gelsin (Sabit kural 2b).
2. **Birinci ağız serisinin (081+) zayıflığı sürüyor: n=7, medyan %36 tutma, 2,0 bin erişim; hiçbiri %45'i geçmedi.** ≤ 57 sn olmak kurtarmadı (115, 49 sn: %39).
   7 bölümün 7'si de 1. maddedeki kalabalık açılışa sahip, yani sorun kaynak değil **açılış** olabilir; henüz ayrıştırılamadı.
   Çoğu ayrıca "Şimdi günlerden bir gün…", "Size Antalya'yla ilgili…" gibi boş girişle başlıyor. → Üretimde ilk cümle olayın içinden.
3. **İlk karede hikâyenin nesnesi/mekânı.** 032 tırla, 016 kışlayla, 040 ehliyet binasıyla, 030 kırmızı arabayla açılıyor (%54–59).
   092 berber hikâyesi boş oturma odasında açıldı: %27. → Genel salon fonu yerine olayın yeri çizilsin; kanca kartı fonu ve nesneyi örtmesin.
4. **Tutma erişimi açıyor, eşik ~%57.** ≥ %57 olan 16 bölümün medyan erişimi 8,5 bin; %50–57 olanların 2,7 bin; < %50 olanların 1,9 bin.
5. **Süre 40–60 sn.** 40–50 sn medyan erişim 5,7 bin, 50–60 sn 4,1 bin; < 40 sn iyi tutar (%56) ama az yayılır (1,6 bin); 60 sn+ (n=4) %38 / 2,2 bin.
   Düz olay kancası %54, soru işaretli kanca %45 tutuyor. → 60 sn'yi geçme, kancayı düz cümleyle kur.
6. **Tekrar yayın işe yarar ama patlama getirmez.** 016 ilk seferinde 425 bin erişim aldı; tekrarı ilk 12 saatte 6,9 bin (izlenmesi hesap medyanının 2,4 katı), tutma %59 → %48.
   Tek örnek. → Tekrar en fazla ayda bir ve yalnız kullanıcı isterse; asıl kazanç 016 türünde (askerlik, araç, akraba, meslek) yeni hikâyede.
7. **Hafta sonu daha geniş, saat hâlâ belirsiz.** Hafta sonu medyan erişim 4,0 bin (n=21), hafta içi 2,0 bin (n=28). 10.12'den beri tutma: 12:00 %56 (n=11), 15:00 %47 (n=6), 18:00 %50 (n=11), 21:00 %39 (n=2, ikisi de yeni seri).
   Saat ile kaynak karıştığı için 22–25.12'de Konuşanlar 15:00/21:00'e, diğerleri 12:00/18:00'e kondu.

**Bu hafta ölçülecek:** (a) temiz açılışlı @swift.hoteltr vektörleri (072 21.12, 076 23.12, 079 24.12, 073 25.12) %50'yi geçiyor mu: geçerse sorun kaynakta değil açılışta demektir;
(b) açılışı temizlenen yeni seri (096, 113, 095, 101, 091, 114, 093) eski 7 bölümün %36'sını geçiyor mu; (c) 15:00/21:00'deki Konuşanlar tutmayı koruyor mu.
**YAPILDI (21.12 öğleden sonra, kullanıcı onayıyla):** Fazladan yazılı 30 stok bölümünün hepsinde ilk 3 sn temizlendi (`araclar/acilis_temizle.py`; 077 elle).
Yazı sahnede kalıyorsa kart kaybolunca (3,0 sn) giriyor; ses, süre ve videonun geri kalanı aynı. `hikaye.mp4` dosyaları yenilenmedi (hikâye paylaşımı kapalı).
→ **Artık stokta kalabalık açılış yok.** Ölçüm: 21.12 21:00'den (096) sonraki yeni seri bölümlerinin tutması, eski 7 bölümün %36 medyanıyla karşılaştırılacak; %50'ye yaklaşırsa neden açılıştı.
**Not:** Stokta 51 onaylı bölüm var; günde 4 ile 2 Ocak 18:00'de biter. Stoktaki 5 stand-up bölümü (080, 083, 084, 061, 062) sona kondu.

### Av listesi (Trend Avcısı — üretim ana sohbette açılırsa)
_Kural (CLAUDE.md 18.12): stand-up YOK, Konuşanlar sürekli değil, polis/memur tartışması YOK; halktan kişinin birinci ağızdan, kısa, absürt sonlu gerçek anısı; kaynaklar farklı hesaplardan. Hedef 45–57 sn, giriş ≤ 3 sn; ilk cümlesi olayın ortasından başlayan kaynakları seç:_
- **Akraba/aile/köy rezaletleri (kullanıcı önceliği; 066 köy hikâyesi 23 bin erişim):** TikTok "köyde başıma gelen", "ineği satarken", "eniştem", "kayınpederim", "kaynanam başıma gelen", "bayram ziyareti rezalet", "akraba düğünü olay"; @anlatanadam benzeri aile anlatıcıları.
- **Sokakta "başınıza gelen en komik olay" soran röportajlar:** soruyu sunucu sorar, halktan kişi birinci ağızdan anlatır (Konuşanlar'ın tuttuğu soru-cevap ritmi, ama farklı hesaplar): "sokak röportajı başıma gelen", "mikrofon uzattık anı".
- **Askerlik birinci ağız (016, 024 formülü):** "acemi birlikte başıma gelen", "nöbette olan olay", "komutan beni yakaladı"; TikTok @asker.kolisi ve tek tek askerlik anısı anlatan hesaplar. 60 sn'yi geçenleri kırp.
- **Araç/ehliyet/yol (035, 040, 030, 025 formülü):** "ehliyet sınavında başıma gelen", "babam araba satarken", "otostop anısı", "dolmuş şoförü anısı"; kaza görüntüsü yok.
- **Mesleğin içinden (047, 020, 069 formülü):** "kuryeyken başıma gelen", "garsonken müşteri", "hemşire nöbet anısı", "berber anısı", "banka gişesinde"; P+K en yüksek tür.
