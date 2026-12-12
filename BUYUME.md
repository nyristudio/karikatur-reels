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
_(Büyüme Şefi, 2026-12-12 sabah — veri: 18 yayınlı Reels, @cizgikesitai **511 takipçi** (11.12'de 490, +21). İzin hatası yok, insights tam.
**Dikkat:** 047/063/052/044 11.12'de (Cum 12:03/15:03/18:05/20:05) çıktı, <24 saatlik; erişim büyüyebilir, ama tutma ve P+K oranı ilk saatlerde belli olur.
Örnek hâlâ küçük (n=18, 3 paylaşım patlaması): güçlü eğilim, kesin yasa değil.)_

| Bölüm | Tür / konu | Süre | Ort. izleme | Tutma | Erişim | P+K / erişim | Yorum | Kanca yazısı | Yayın (İst.) |
|---|---|---|---|---|---|---|---|---|---|
| 016-agaca-selam | halktan askerlik anısı | 54,7 | 32,5 | %59 | **413.531** | **%4,7** | **54** | "…3,5 SAAT AĞACA SELAM" (ASKERDE) | Cmt 13:18 |
| 020-ambulans-kahve | Konuşanlar, meslek/112 | 54,5 | 33,8 | %62 | **43.080** | **%3,3** | 3 | "Acil doktoru ile 112'ci / NASIL SEVGİLİ OLDU?" | Cmt 16:51 |
| **047-cagri-merkezi** | Konuşanlar, meslek/çağrı merkezi | 53,4 | 31,9 | %60 | **18.484** (<24 sa) | **%3,3** | 3 | "İşini öyle anlattı ki… / MEĞER ÇAĞRI MERKEZİ!" | **Cum 12:03** |
| 018-orijinal-egzoz | polis diyaloğu (artık yasak) | 46,4 | 22,8 | %49 | 10.513 | %0,34 | 4 | alıntı | Cmt 20:15 |
| 022-dugunde-tanisma | Konuşanlar, aşk | 48,1 | 28,6 | %59 | 8.113 | %0,55 | 0 | "ADAMIN KENDİ DÜĞÜNÜ!" | Per 18:05 |
| 023-cam-komandosu | Konuşanlar, aşk | 32,5 | 23,0 | **%71** | 7.161 | %0,15 | 0 | "Nereden öğrendi? / KONUŞANLAR'DAN!" | Per 20:02 |
| 012-kirmizi-oje | Konuşanlar, aile | 51,5 | 31,7 | %62 | 5.228 | %0,17 | 0 | yarım olay | Cum 21:00 |
| 013-bayram-sekeri | Konuşanlar, aile | 33,1 | 18,6 | %56 | 4.244 | %0,28 | 0 | soru | Cum 12:21 |
| 017-aksam-aksam | polis diyaloğu (artık yasak) | 36,7 | 22,4 | %61 | 3.164 | %0,22 | 0 | olay cümlesi | Cmt 15:02 |
| 001-portakalci | stand-up, askerlik | 113,7 | 49,1 | %43 | 2.076 | %1,2 | 0 | olay cümlesi | Per 16:16 |
| 002-evtasima | stand-up | 64,7 | 20,7 | **%32** | 1.977 | %0,76 | 0 | soğuk açılış | Per 17:35 |
| 063-kaybolma-dersi | stand-up (TuzBiber), aile | 41,7 | 20,3 | %49 | 1.635 (<24 sa) | %0,55 | 0 | "7 kardeşin en küçüğü… / DAYAK SIRASI HEP ONDA!" | Cum 15:03 |
| 021-umre-bileti | Konuşanlar, aşk | 50,4 | 21,2 | %42 | 1.596 | %0,13 | 0 | "AMA KIZ YARIN UMREDE!" (finali verdi) | Per 15:03 |
| 019-dovme | Konuşanlar, aşk (25 sn) | 25,7 | 14,5 | %56 | 1.518 | %0,46 | 0 | "…/ DÖVME" | Per 12:03 |
| 052-kertenkele | Konuşanlar, okul/genel anekdot | 49,1 | 20,6 | **%42** | 1.382 (<24 sa) | **%0** | 0 | "İngilizce sınav sorusu… / KERTENKELE ZIPLAR MI?!" | Cum 18:05 |
| 044-kopege-hirladi | Konuşanlar, genel anekdot | 50,0 | 17,1 | **%34** | 1.307 (<24 sa) | **%0** | 0 | "Köpek saldırınca… / O DA KÖPEĞE HIRLADI!" | Cum 20:05 |
| 003-whatsapp-gruplari | stand-up | 35,7 | 24,3 | %68 | 920 | %1,1 | 0 | soru kartı | Per 21:36 |
| 009-sahte-baba | yayıncı kesiti | 37,4 | 20,8 | %56 | 901 | %0,44 | 0 | olay cümlesi | Cum 15:23 |

1. **Paylaşımı patlatan tek ortak şey: belli bir MESLEK/KURUM GRUBU.** Üç patlamanın üçü de bir grubun "bu tam biz" diyip kendi grubuna attığı videolar:
   016 askerler (%4,7), 020 sağlıkçılar/112 (%3,3), **047 çağrı merkezi çalışanları (%3,3, Cuma öğlen bile)**. Diğer 15 bölümün hiçbiri %1,2'yi geçmedi.
   → Jüri "Kitle" sorusu: **"Hangi meslek/grup bunu kendi WhatsApp grubuna atar?"** Net bir grup (asker, hemşire, öğretmen, kurye, garson, esnaf,
   şoför, çağrı merkezi, öğrenci yurdu) yoksa Kitle ≤ 6. Yeni bölümlerin **en az 3/4'ü bir meslek/kurum anısı** olsun.
2. **Kanca yazısında grubun adı geçsin.** 016 (askerde), 020 ("Acil doktoru ile 112'ci"), 047 ("ÇAĞRI MERKEZİ") gruba ilk saniyede seslendi; 044/052 kimseye
   seslenmedi → %34/%42 tutma, sıfır paylaşım. → Kanca formülü: **[Grup/kurum] + [absürt sonuç/rakam] + "…"**, ör. "Hemşire nöbette… / HASTA ONU MUAYENE ETTİ!".
   Grubun adını vermek ifşa sayılmaz; ikinci vuruşu (asıl final) vermek yine YASAK (021: finali veren kanca → %42 tutma, %0,13 P+K).
3. **Genel tuhaf anekdot ve aşk/ilişki teması bitti.** Aşk bölümleri (019, 021, 022, 023) ort. P+K %0,32, 0 yorum; grupsuz anekdotlar (044, 052) en kötü yeni tutma.
   → Yeni üretimde aşk/ilişki **5 bölümde en fazla 1**, grupsuz "başıma tuhaf şey geldi" anekdotu seçilmez (jüri Kitle ≤ 5).
4. **Askerlik = hesabın kimliği.** Takipçinin çoğu 016'dan; stoktaki 024 ve 043 bu hafta sonu ölçülecek. → Yeni üretimin **yarısı askerlik/kışla anısı**
   (halktan TikTok + stand-up hikâye bölümleri), başlık serisi "Askerlik anıları #2, #3…". Stand-up'ta bile grup şart: 063 (aile, grupsuz) %49 tutma, %0,55 P+K kaldı.
5. **Süre 45–55 sn.** Üç patlama 53–55 sn, %59–62 tutma. 65+ sn'likler %32–43; grupsuz 50 sn'likler %34–42 (süre değil konu sorunu).
   → Hedef 45–55 sn; 60 sn'yi geçeni kırp. Stoktaki 70+ sn'likler (024, 026, 041, 048, 062) tutmada risk: sonuçlarına göre kırpma kuralı sertleşir.
6. **Yorum sorusu grubun kendi anısını istesin.** 016 "Komutan sana ne derdi?" tipi → 54 yorum; 047 "Siz işinizi nasıl anlatırsınız?" → 3, 044 "köpekten korkar mısınız" → 0.
   → Soru grubu adıyla çağırsın ve tek cümlelik anı istesin: "Askerde senin komutanın ne derdi? 👇", "Çağrı merkezinde en saçma müşterin kimdi? 👇".
7. **Saat etkisi zayıf, konu belirleyici.** 047 Cuma 12:03'te patladı; "12:00 kötü" hipotezi düştü. Hafta sonu öğleden sonra hâlâ en iyi pencere (016/020).
   → Grup/meslek bölümleri her gün yayılsın, en güçlüleri Cmt-Paz 15:00/18:00'e. **Yayın sırası `stok_sira.txt`'de** (bugün yeniden dizildi:
   meslek/askerlik önde, aşk ve grupsuz anekdotlar sona; aynı TuzBiber/Konuşanlar kaynağı ve aynı konu art arda değil).

**Bu hafta ölçülecek:** (a) askerlik #2 = 024 (Cmt 15:00) ve 043 (Paz 15:00) → 016 etkisi tekrarlanıyor mu; (b) stand-up + meslek (064 öğretmen, 067 hastane)
grupsuz 063'ten iyi mi; (c) 70+ sn'lik 024'ün tutması %45'in altındaysa 60 sn tavanı mutlak kural olur.

### Bugünün av listesi (Trend Avcısı)
_Stok 39/40 → bugün en fazla 1 bölüm. Konuşanlar ve polis/memur diyaloğu YOK. Mutlaka bir MESLEK/GRUP anısı ara:_
- **Askerlik (1. öncelik):** TikTok @tuzbiberstandup 🎤 kliplerinde "askerlik", "acemi", "komutan", "nöbet", "içtima"; halktan "askerlik anısı komutan", "acemi birlikte başıma gelen" (016 kaynağı @sabriulu türü derlemeler, aynı video olmasın).
- **Sağlıkçı anıları (020 formülü):** "hemşire nöbet anısı komik", "acil serviste başıma gelen", "stand-up hastane anısı" (067 dışı; gerçek yaralanma görüntüsü yok).
- **Çağrı merkezi / müşteri hizmetleri (047 formülü):** "müşteri hizmetleri komik ses kaydı", "çağrı merkezi anısı tiktok", "operatör müşteri komik konuşma" (bölünmüş ekran).
- **Öğretmen / kurye / garson:** "öğretmen anısı stand-up", "kuryeyken başıma gelen", "garsonluk anısı komik", "esnaf müşteri anısı".
- **Şoför/otobüs/taksi:** "taksici anısı komik", "otobüs şoförü anısı", "muavin anısı" (062/060 dışı yeni olay).
