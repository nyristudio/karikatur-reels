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
_(Büyüme Şefi, 2026-12-24 sabah — veri: 59 ölçülen Reels (116 tekrarı, 001 ve < 12 saatlik 057 hariç), @cizgikesitai **626 takipçi** (23.12'de 623, +3). İzin hatası yok, insights tam.
Tutma = ort. izleme / video süresi. Yeni üretim zamanlanmış görevlerde kapalı; dersler **stok sırasını** ve ana sohbetteki üretimi yönlendirir.
Gruplar küçük ve konu/kaynak/saat birbirine karışıyor: **eğilim, kesin yasa değil**. 23.12 bölümleri < 24 saatlik.)_

**23 Aralık'ın 4 bölümü (Çarşamba):**

| Bölüm | Kaynak / konu | Süre | Tutma | Erişim | P+K / erişim | Yayın (İst.) |
|---|---|---|---|---|---|---|
| **113-hanimcilik** | @swift.hoteltr, eski usul, karı koca / "dizi izleyelim" | 37 | %47 | **40.682** | **%2,1** (773 paylaşım) | 12:04 |
| 055-unluyle-foto | Konuşanlar, ünlüyle fotoğraf | 35 | %46 | 1.312 | %0 | 15:06 |
| 119-askerlik-aliskanlik | @midoburak, **yeni kit**, erkeklerin hâli | 51 | %29 | 1.370 | %0,29 | 18:06 |
| 158-yanlis-araba | @yolcubeg, **yeni kit**, halktan anı | **106** | %28 | 1.159 | %0,26 | 21:05 |

1. **113 hesabın 3. büyük patlaması (17,5x): ev içi karı koca hâli paylaşılıyor.** Tutma yalnız %47 iken 773 paylaşım erişimi 40 bine taşıdı: izleyici eşini/arkadaşını etiketlemek için gönderiyor.
   Paylaşılan iki tür artık net: **"herkesin evinde olan" eş/aile hâli** (113 %2,1) ve **meslek/kurum içinden anı** (047 %3,7, 069 %4,0, 020 %3,2, 089 %2,8).
   → Stokta karı koca/erkeklerin hâli bölümü (151) hafta sonu öğle yuvasına kondu. Bu bölümlerin açıklamasında yorum sorusu etiketletsin: "Bunu eşine/kocana gönder 😅".
2. **Süre en net ayrıştırıcı (n=59):** 40–57 sn medyan %50 tutma / **4,1 bin** erişim; < 40 sn %54 / 1,6 bin; 58–75 sn %40 / 2,1 bin; > 75 sn **%27** (001 ve 158).
   → 118–168 içinde ≤ 57 sn olan 29 bölüm önce (24–31.12), 58–75 sn 6 bölüm 31.12–01.01, **> 75 sn 14 bölüm (153–167, 81–124 sn) 1–5 Ocak'a**.
   Ana sohbet üretimi yeniden açarsa bu 14 bölümü yayından önce en güçlü 45–57 sn'ye kırpmak en ucuz kazançtır.
3. **Yeni kit (118–168) ilk iki ölçümde zayıf: 119 %29, 158 %28** (ikisi de < 15 saatlik). 158'in sorunu süre; 119 ise 51 sn ve 58/60 jüriye rağmen ort. 15 sn izlendi: kanca "Askerlik bitti ama…" yavaş açılıyor.
   → Bugün ve yarın 8 kısa yeni kit bölümü (122, 121, 126, 150, 134, 133, 128, 127) kararı verir: medyanları %45'in altındaysa sorun kit/çizim temposunda, ana sohbete bildir.
4. **Tutma erişimi açıyor, eşik ~%57:** ≥ %57 bölümlerin medyan erişimi **8,7 bin** (n=17), %50–57 **2,9 bin** (n=12), < %50 **1,8 bin** (n=30). Tek istisna paylaşım: 113 (%47) ve 069 (%45) paylaşımla açıldı.
   → Üretimde iki yoldan biri şart: ya ilk cümlesi olayın içinden başlayıp %57+ tutacak, ya da paylaşılacak (eş/aile hâli, meslek içi).
5. **Saat:** 12:00 ve 15:00 medyan **%54** tutma (n=15 / 11), 18:00 %47 (n=14), **21:00 %38** (n=6, en zayıf). **Hafta sonu** erişim ~2x (medyan 4,0 bin / 2,0 bin), tutma %55 / %47.
   → Güçlü kısa bölümler 12:00/15:00 ve 26–27.12'de; 21:00'e orta güçte kısa bölüm.
6. **Kaynak ve kanca:** Konuşanlar (soru-cevap ritmi, ilk cümle olay) medyan %54; eski usul halktan anılar (@viralmasallar, @swift.hoteltr) %34, "Sonuç ipucu kancası" (… ALTINDA DEV CİN!) ile açılanlar çoğunlukla %40 altı.
   Kalıcı kural geçerli: ilk 3 sn yalnız kanca + altyazı (temiz açılış %58 / kalabalık %40). Kancada sonucu ima etmek yetmiyor; **ilk konuşulan cümle olayın ortasından** başlamalı.
7. **Stok:** 91 onaylı bölüm (49 yeni + 42 eski). Günde 4 ile yeni blok 05.01 12:00'de, tüm stok ~16 Ocak'ta biter. Eski stok sırası değişmedi (kullanıcı kuralı 23.12).

**Bu hafta ölçülecek:** (a) yeni kitin kısa bölümleri (24–25.12) %45'i geçiyor mu; (b) 151 (karı koca, 26.12 12:00) 113'ü tekrarlayıp P+K %1'i geçiyor mu;
(c) **deneme:** 144-sivasa-taksi (71 sn, 60/60) 27.12 18:00'de: akışlı uzun bölüm hafta sonu %45 tutarsa 58–75 sn grubu öne alınabilir.

### Av listesi (Trend Avcısı — üretim ana sohbette açılırsa)
_Kural (CLAUDE.md 18.12): stand-up YOK, Konuşanlar sürekli değil, polis/memur tartışması YOK; halktan kişinin birinci ağızdan, kısa, absürt sonlu gerçek anısı; kaynaklar farklı hesaplardan. Hedef 45–57 sn, giriş ≤ 3 sn; ilk cümlesi olayın ortasından başlayan kaynakları seç:_
- **Karı koca / erkeklerin hâli (113 formülü, 773 paylaşım):** TikTok "kocam dizi izlerken", "eşimle market alışverişi", "kocam hasta olunca", "karım alışverişe çıkınca", "erkekler evde"; çiftlerin kendi anlattığı kısa ev içi anılar.
- **Akraba/aile/köy rezaletleri (kullanıcı önceliği; 066 23 bin erişim):** "kaynanam başıma gelen", "eniştem", "bayram ziyareti rezalet", "akraba düğünü olay", "köyde başıma gelen".
- **Mesleğin içinden + kurum/hizmet hattı (047, 069, 020: P+K %3–4):** "kuryeyken başıma gelen", "garsonken müşteri", "hemşire nöbet anısı", "müşteri hizmetleri komik konuşma", "pilot anonsu komik"; polis/memur hariç.
- **Sokakta "başınıza gelen en komik olay" röportajları:** Konuşanlar'ın tutan soru-cevap ritmi ama farklı hesaplar: "sokak röportajı başıma gelen", "mikrofon uzattık anı".
- **Askerlik birinci ağız (016, 024 formülü):** "acemi birlikte başıma gelen", "nöbette olan olay"; TikTok @asker.kolisi ve tek tek anlatan hesaplar; 60 sn'yi geçenleri kırp.
