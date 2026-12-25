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
_(Büyüme Şefi, 2026-12-25 sabah — veri: 63 ölçülen Reels (001, 057 ve < 12 saatlik bölümler gruplamada hariç), @cizgikesitai **636 takipçi** (24.12'de 626, +10). İzin hatası yok, insights tam.
Tutma = ort. izleme / video süresi. Yeni üretim zamanlanmış görevlerde kapalı; dersler **stok sırasını** ve ana sohbetteki üretimi yönlendirir.
Gruplar küçük, konu/kaynak/saat birbirine karışıyor: **eğilim, kesin yasa değil**. 24.12 bölümleri 15–21 saatlik.)_

**24 Aralık'ın bölümleri (Perşembe):**

| Bölüm | Kaynak / tarz | Süre | Tutma | Erişim | P+K / erişim | Yayın (İst.) |
|---|---|---|---|---|---|---|
| **122-sort-sivrihisar** | @swift.hoteltr, **yeni kit**, aile ("Oğlun delirdi, acil gel!") | 39 | **%68** | **8.254** | %0,18 | 12:06 |
| 174-gobeksiz-ev | **3D halktan ses**, kız isteme | 26 | %38 | 1.420 | %0,07 | 15:03 |
| 171-selamunaleykum-ayi | **3D halktan ses**, köy/ayı | 47 | **%17** | 1.098 | %0,09 | 18:04 |
| 178-komuta-sende-1-bolum | kullanıcının kendi paylaşımı (anında) | – | henüz veri yok | | | 19:07 |

1. **Yeni kit çalışabiliyor: 122 %68 tutma ile son 10 günün en iyisi, 15 saatte 8,3 bin erişim (4x).** Ortak noktası: 39 sn, kanca yazısı tırnaklı bir **alıntı + olay** ("Oğlun delirdi, acil gel!"… ŞORT GİYMİŞ!), ilk cümle olayın içinden. 119 (51 sn, "Askerlik bitti ama…") ve 158 (106 sn) %28'de kaldı.
   → Fark kit değil **süre + kanca**: ≤ 45 sn ve alıntılı/olay kancalı yeni kit bölümleri (121, 124, 151, 130, 123) hafta sonu ve 12:00/15:00'e kondu.
2. **3D halktan ses bölümleri zayıf başladı: 174 %38, 171 %17 (ort. 8 sn izlendi), ikisi de ~1,2 bin erişim, P+K ~%0,1.** **Kullanıcı isteği 25.12 18:18: kalan 3D bölümler (169, 175, 172) stokun en sonunda**, eski stoktan da sonra.
   → Ana sohbete not: 3D bölümlerin ilk 3 sn'si (abartılı benzetme kancası "AYIYLA O KADAR İÇ İÇELER Kİ…") izleyiciyi tutmuyor. 176/177/170/173 de < %35 kaldıysa 3D'yi yeni kit/eski usul seviyesine almadan yeni 3D üretme; üretilecekse 40 sn altı ve olay kancalı olsun.
3. **Paylaşım hâlâ iki türden geliyor:** "herkesin evinde olan" eş/aile hâli (113 %2,2, 1.033 paylaşım, şimdi 52 bin erişim) ve **meslek/kurum içinden anı** (047 %3,7, 069 %4,0, 020 %3,2, 089 %2,8). Diğer her şey < %1,5.
   → 151 (karı koca) 26.12 18:00'de, 134 (boşanma-hâkim) 28.12 15:00'te: bu ikisi P+K %1'i geçerse aynı tür üretim önceliği olur. Açıklamada etiketleten soru: "Bunu eşine/kocana gönder 😅".
4. **Süre (n=63, ≥ 12 saat):** 40–57 sn medyan %48 tutma / **4,0 bin** erişim (n=38); < 40 sn %54 / 1,6 bin (n=21; 122 istisna); 58–75 sn n=2; > 75 sn **%28** (001, 158).
   → 14 adet > 75 sn bölüm (153–167) yeni bloğun sonunda (04–07.01). Ana sohbet üretimi açarsa bunları 45–57 sn'ye kırpmak hâlâ en ucuz kazanç.
5. **Tutma erişimi açıyor, eşik ~%57:** ≥ %57 medyan erişim **8,3 bin** (n=19), %50–57 2,9 bin (n=12), < %50 1,8 bin (n=32). İstisna yalnız paylaşılan bölümler (113, 069).
6. **Saat ve gün:** 12:00 medyan %55 tutma / 3,4 bin erişim (n=16), 15:00 %52 (n=12), 18:00 %45 (n=15), **21:00 %38 / 1,6 bin** (n=6, en zayıf). **Hafta sonu** erişim ~2x (4,2 bin / 2,0 bin), tutma %54 / %47.
   → En güçlü kısa bölümler 26–27.12 ve 01.01 (tatil) ile hafta içi 12:00'de; 21:00'e kısa/orta bölüm. 144 (71 sn, 60/60) denemesi hafta sonundan 28.12 12:00'ye alındı (adil ölçüm, güçlü yuva).
7. **Stok:** 97 onaylı bölüm (7 3D + 48 yeni kit + 42 eski). 25.12 akşamı 93 kaldı: sıra 118–168 → eski stok → 3D (169, 175, 172 en sonda, ~17 Ocak). Eski stok sırası değişmedi (kullanıcı kuralı 23.12).

**Bu hafta ölçülecek:** (a) 25.12'deki 4 3D bölümün (176, 177, 170, 173) medyan tutması %35'i geçiyor mu (geçmezse 3D üretimi durdurma önerisi); (b) kısa yeni kit bölümleri (121, 124, 120, 135) 122'yi tekrarlayıp %55'i geçiyor mu; (c) 151 ve 134 P+K %1'i geçiyor mu; (d) 144 (71 sn) 28.12 12:00'de %45 tutuyor mu.

### Av listesi (Trend Avcısı — üretim ana sohbette açılırsa)
_Kural (CLAUDE.md 18.12): stand-up YOK, Konuşanlar sürekli değil, polis/memur tartışması YOK; halktan kişinin birinci ağızdan, kısa, absürt sonlu gerçek anısı; kaynaklar farklı hesaplardan. Hedef 35–57 sn, giriş ≤ 3 sn; ilk cümlesi olayın ortasından ya da bir alıntıyla ("Oğlun delirdi, acil gel!") başlayan kaynakları seç:_
- **Aileden gelen panik telefonu / alıntıyla başlayan anılar (122 formülü, %68):** TikTok "annem aradı acil gel", "babam beni aradı", "köyden telefon geldi", "dayım aradı"; @swift.hoteltr derlemelerinde aile anıları.
- **Karı koca / erkeklerin hâli (113 formülü, 1.033 paylaşım):** "kocam dizi izlerken", "eşimle market alışverişi", "kocam hasta olunca", "karım alışverişe çıkınca"; çiftlerin kendi anlattığı kısa ev içi anılar.
- **Akraba/aile/köy rezaletleri (kullanıcı önceliği; 066 23 bin erişim):** "kaynanam başıma gelen", "eniştem", "bayram ziyareti rezalet", "akraba düğünü olay", "yılbaşında akrabalar".
- **Mesleğin içinden + kurum/hizmet hattı (047, 069, 020: P+K %3–4):** "kuryeyken başıma gelen", "garsonken müşteri", "hemşire nöbet anısı", "müşteri hizmetleri komik konuşma", "kabin memuru anısı"; polis/memur hariç.
- **Askerlik birinci ağız (016, 024 formülü):** "acemi birlikte başıma gelen", "nöbette olan olay"; tek tek anlatan halktan hesaplar; 60 sn'yi geçenleri kırp.
