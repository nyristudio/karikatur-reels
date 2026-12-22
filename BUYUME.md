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
_(Büyüme Şefi, 2026-12-22 sabah — veri: 54 ölçülen Reels, @cizgikesitai **616 takipçi** (21.12'de 610, +6). İzin hatası yok, insights tam.
Hesaplar 53 bölümle yapıldı; 116 (016'nın tekrarı) ayrı tutuldu. Yeni üretim zamanlanmış görevlerde kapalı; dersler **stok sırasını** ve ana sohbetteki üretimi yönlendirir.
Gruplar küçük; konu/kanca/kaynak/saat birbirine karışıyor: hepsi **eğilim, kesin yasa değil**. 21.12 bölümleri < 24 saatlik.)_

**21 Aralık'ın 4 bölümü (Pazartesi):**

| Bölüm | Kaynak / konu | Süre | Tutma | Erişim | P+K / erişim | Yayın (İst.) |
|---|---|---|---|---|---|---|
| 056-miami-oglan | Konuşanlar, aile / işsiz oğul | 44 | %46 | 2.189 | %0,37 | 12:02 |
| **072-yesili-getirin-v** | @swift.hoteltr **vektör**, hastane, temiz açılış | 47 | **%58** | **11.242** | **%1,37** | 15:04 |
| 058-silmisimdir | Konuşanlar, ayrılan çift | 41 | %52 | 2.096 | %0,19 | 18:04 |
| 096-yanlis-kombici | @viralmasallar, telefon, temiz açılış | 37 | **%24** | 1.360 | %0,51 | 21:04 |

1. **Temiz açılış + vektör çizim işe yaradı: 072 hafta içi 15:00'te %58 tutma, 11,2 bin erişim, %1,37 P+K (günün açık ara en iyisi, hesap medyanının 5 katı).**
   Aynı hesabın (@swift.hoteltr) kalabalık açılışlı eski usul 3 bölümü (081, 115, 097) %27–42'de kaldı. Geçen haftanın (a) sorusunun ilk cevabı: sorun kaynakta değil **açılış/çizimde**.
   → Stoktaki 6 vektör bölümü (076, 079, 073, 075, 077, 074) her gün 12:00 yuvasında; üretim açılırsa birinci ağız anılar vektör tarzında çizilsin.
2. **@viralmasallar açılış temizlense de tutmuyor: n=3, medyan %27 tutma (092 %27, 107 %36, 096 %24), 2,1 bin erişim.** 096'da ort. izleme 9 sn: izleyici ilk 10 sn'de gidiyor.
   Bu hesabın anlatıcısı yavaş başlıyor ("Size bir olay anlatayım…"), olay geç geliyor. Stokta bu hesaptan 15 bölüm var.
   → Stokta **günde en fazla 1 V**, hep 18:00'de (21:00 etkisinden ayırmak için), kısa olanlar (≤ 47 sn) önce; 60 sn+ V'ler sona.
   Üretimde bu hesaptan yeni bölüm alma; alınacaksa ilk 5 sn'yi olayın ortasından başlat.
3. **Konuşanlar istikrarlı ama tavanı alçak: son 6 bölüm %46–56 tutma, 2,1–5,8 bin erişim, P+K %0,2–0,4.** Paylaşılmıyor, yalnız izleniyor.
   En iyileri yine araç/akraba (035 %68 / 11 bin, 030 %54 / 10 bin, 032 %56 / 5,8 bin). → Stokta günde 2 K (15:00/21:00), araç/akraba konulu olanlar öne; aşk/evlilik konuları art arda değil.
4. **İlk 3 saniye kuralı geçerli** (21.12 verisi, n=49): kanca + altyazı dışında yazı/balonla açılan 20 bölüm %40 / 1,9 bin; temiz açılan 29 bölüm %58 / 5,7 bin.
   Stokta artık kalabalık açılış yok (21.12 temizliği). İlk karede olayın yeri/nesnesi (Sabit kural 2b).
5. **Tutma erişimi açıyor, eşik ~%57:** ≥ %57 olanların medyan erişimi ~8,5 bin, %50–57 ~2,7 bin, < %50 ~1,9 bin. 072 bunu tekrar doğruladı (%58 → 11 bin).
6. **Süre 40–57 sn.** 60 sn+ bölümler (n=4) medyan %38 tutma; tek istisna 024 (71 sn, %60, her 5 sn'de yeni vuruş). 37 sn'lik 096 ise %24: kısa olmak tek başına kurtarmıyor, **ilk cümle** kurtarıyor.
   → Stokta 60 sn+ bölümler (074, 098, 110, 100, 105, 108, 075, 077) haftanın sonuna; üretimde 60 sn'yi geçme, kancayı düz olay cümlesiyle kur.
7. **Saat (17.12'den beri 4 yuva, n=5'er):** 12:00 medyan %54, 15:00 %47, 18:00 %52, 21:00 %40. 21:00'de 2 V + 1 yeni seri vardı; saat mi kaynak mı belli değil.
   Hafta sonu erişim hâlâ ~2 kat (4,0 bin / 2,0 bin). → 21:00'e yalnız K koy (K'nin 21:00'de tutup tutmadığı ölçülecek); en güçlü S/K'ler 26–27.12 hafta sonuna.

**Bu hafta ölçülecek:** (a) vektör S'ler (076 22.12, 079 24.12, 073 28.12) %55'i geçiyor mu: geçerse vektör tarzı ana tarz olur;
(b) V'ler 18:00'de (095, 091, 109, 093) %40'ı geçiyor mu: geçmezse kalan V'ler hep sona; (c) 21:00'deki K'ler %50 tutuyor mu (saat etkisi).
**Not:** Stokta 47 onaylı bölüm var (bugünkü 076 dahil); günde 4 ile 2 Ocak 12:00–15:00'te biter. 113, 3D sürüm onayı beklendiği için 23.12 12:00'den öne alınmadı.
Stoktaki 5 stand-up bölümü (080, 061, 083, 084, 062) sonda.

### Av listesi (Trend Avcısı — üretim ana sohbette açılırsa)
_Kural (CLAUDE.md 18.12): stand-up YOK, Konuşanlar sürekli değil, polis/memur tartışması YOK; halktan kişinin birinci ağızdan, kısa, absürt sonlu gerçek anısı; kaynaklar farklı hesaplardan. Hedef 45–57 sn, giriş ≤ 3 sn; ilk cümlesi olayın ortasından başlayan kaynakları seç:_
- **Akraba/aile/köy rezaletleri (kullanıcı önceliği; 066 köy hikâyesi 23 bin erişim):** TikTok "köyde başıma gelen", "ineği satarken", "eniştem", "kayınpederim", "kaynanam başıma gelen", "bayram ziyareti rezalet", "akraba düğünü olay"; @anlatanadam benzeri aile anlatıcıları.
- **Sokakta "başınıza gelen en komik olay" soran röportajlar:** soruyu sunucu sorar, halktan kişi birinci ağızdan anlatır (Konuşanlar'ın tuttuğu soru-cevap ritmi, ama farklı hesaplar): "sokak röportajı başıma gelen", "mikrofon uzattık anı".
- **Askerlik birinci ağız (016, 024 formülü):** "acemi birlikte başıma gelen", "nöbette olan olay", "komutan beni yakaladı"; TikTok @asker.kolisi ve tek tek askerlik anısı anlatan hesaplar. 60 sn'yi geçenleri kırp.
- **Araç/ehliyet/yol (035, 040, 030, 025 formülü):** "ehliyet sınavında başıma gelen", "babam araba satarken", "otostop anısı", "dolmuş şoförü anısı"; kaza görüntüsü yok.
- **Vektör tarzına uygun, tek mekânlı birinci ağız anılar (072 formülü, %58 / 11 bin):** hastane, otel, uçak, düğün salonu gibi tek mekânda geçen, ilk cümlesi olayın içinden başlayan anılar; TikTok "hastanede başıma gelen", "refakatçiyken", "otelde başıma gelen olay". @swift.hoteltr derlemelerinde 3x üstü olanlar.
- **Mesleğin içinden (047, 020, 069 formülü):** "kuryeyken başıma gelen", "garsonken müşteri", "hemşire nöbet anısı", "berber anısı", "banka gişesinde"; P+K en yüksek tür.
