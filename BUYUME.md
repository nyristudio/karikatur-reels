# Büyüme Kitabı — Büyüme Şefi'nin kuralları

Her bölümü üreten çalışma bu dosyayı **CLAUDE.md'den sonra okur ve uygular.**
"Güncel dersler" bölümünü her sabah Büyüme Şefi `istatistik/ozet.md` verisine bakarak günceller.

## Sabit kurallar (izleyiciyi tutma)
1. **İlk 1,5 saniye = kanca.** Video **merak kartı + hikâyenin ilk sorusu/cümlesiyle** doğrudan açılır
   (012/013/016 düzeni). Soğuk açılış + "geri sarma" kullanılmaz: veriyle en kötü tutan açılış (002, %24).
2. **Ekranda kanca yazısı:** İlk 3 saniye boyunca üstte büyük, 2 satırı geçmeyen bir merak
   cümlesi: örn. "Kontür için gece 3'te yabancıyı aradı 😳". Düz olay cümlesi tercih edilir (veri 18.12: %53 tutma, soru kancası %46; stand-up'ta bile 066 "ÖLÜ DİRİLDİ!" %62, 067 "ATLETİ DE Mİ?!" %37).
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
_(Büyüme Şefi, 2026-12-19 sabah — veri: 42 ölçülen Reels, @cizgikesitai **595 takipçi** (18.12'de 586, +9; 17.12'de 566). İzin hatası yok, insights tam.
Yeni üretim zamanlanmış görevlerde kapalı; dersler **stok sırasını** ve ana sohbetteki üretimi yönlendirir.
Gruplar küçük (n=1–16) ve konu/kanca/kaynak birbirine karışıyor: hepsi **eğilim, kesin yasa değil**. 18.12 bölümleri < 24 saatlik.)_

**18 Aralık'ın 4 bölümü** (öncekiler `istatistik/ozet.md`'de ve git geçmişinde):

| Bölüm | Kaynak / konu | Süre | Tutma | Erişim | P+K / erişim | Kanca | Yayın (İst.) |
|---|---|---|---|---|---|---|---|
| **042-spor-salonu** | @konusanyuzler, spor + teklif | 47,0 | **%58** | **7.986** | %0,78 | "ÇIKMA TEKLİFİ ALDI!" | Cum 12:04 |
| 081-ayni-otel | @swift.hoteltr, babam/tatil | 39,5 | %39 | 1.845 | %0,05 | "SONRA AYNI OTELE GELDİ!" | Cum 15:03 |
| 089-ic-cep | @erzurumairlines, banka/yaşlı | 57,1 | %32 | 1.917 | **%2,97** | "ANLADIĞI ŞEY EFSANE!" | Cum 18:04 |
| 090-araba-benim-degil | @viralmasallar, park cezası | 57,4 | %34 | 1.522 | %0,53 | "AMA ARABA BENİM DEĞİL!" | Cum 21:04 |

1. **Erişimi hâlâ tutma açıklıyor: eşik ~%57.** (18.12 hariç 39 bölüm) tutması ≥ %57 olan 16 bölümün medyan erişimi 8.389; %50'nin altındaki 16'nınki 1.827 (4,6 kat).
   042 dün %58'le 8 bin aldı; aynı gün 081/089/090 %32–39'da kalıp 2 bin'i geçemedi.
   → Jüride ve stok sırasında ilk soru değişmedi: "İzleyici sonucu öğrenmek için sonuna kadar bekler mi?"
2. **Yeni "birinci ağızdan monolog" serisinin ilk üçü tutmada zayıf başladı (%32–39), ama paylaşılıyor.** 089 54 paylaşımla P+K %2,97 (hesabın 4. en iyisi); yani konu tutuyor, **ilk 10 saniye kaçırıyor**.
   Olası sebep: tek kişi uzun girişle anlatıyor, absürt son 40. saniyeden sonra geliyor. → Ana sohbette bu tarzda üretimde: girişi ≤ 5 sn'ye kırp, ilk 3 sn'de sonucu ima eden görsel (cezayı yazılmış araba, yanan mutfak) göster,
   her 4–5 sn'de yeni sahne. Stokta bu serinin (091–115) bölümleri **art arda değil, kanıtlanmış türlerle (araç/askerlik/akraba) karışık** dizildi; 20–21.12'de ilk 8'i ölçülecek. **n=3, < 24 saat: yargı için erken.**
3. **50–60 sn en iyi süre; 40 sn altı keşfete çıkmıyor.** 50–60 sn (n=12) medyan erişim 6.728, P+K medyanı %1,40; 40–50 sn 5.108; < 40 sn (n=15) tutması en yüksek (%54) ama erişim 1.615; 60 sn+ (n=3) 2.093.
   → Sabit kural 9 (45–57 sn) doğrulandı. Stoktaki 60 sn+ bölümler (097, 100, 110, 074, 075) yalnız akışı hızlı ve konusu güçlüyse hafta sonuna kondu.
4. **Düz absürt sonuç kancası soru kancasını yenmeye devam ediyor.** Düz olay kancası 25 bölüm ort. tutma %54, "?" içeren 13 bölüm %49. 066 "ÖLÜ DİRİLDİ!" %63 / 22,4 bin (hâlâ büyüyor).
   → 2. satır imkânsız/tuhaf **somut** sonuç olsun. 089'daki "ANLADIĞI ŞEY EFSANE!" gibi sonucu söylemeyen övgü kancası yerine: "KARTI KESİP CEBİNE KOYDU!" tarzı nesneli cümle.
5. **Konu sıralaması değişmedi: askerlik, araç/yol, köy/akraba absürdü, mesleğin içinden anlatan.** 016 (askerlik) 422 bin; 020/047 (meslek) 47 ve 20 bin, P+K > %3; 024 askerlik 15,8 bin; 035/030/040 araç 11–14 bin; 066 köy 22 bin.
   → Stokta bu konular (097, 101, 110, 075 askerlik; 025, 032, 082, 026, 076 araç; 100, 039, 112, 114 akraba; 094, 074, 072 meslek) hafta sonuna ve günün ilk iki yuvasına yayıldı.
6. **Hafta sonu ~2,5 kat daha geniş.** Hafta sonu medyan erişim 4.892 (n=14), hafta içi 1.956 (n=28); tutma farkı küçük (%52 / %50). → En güçlü bölümler Cumartesi/Pazar'a (19–20.12, 26–27.12).
7. **Saat belirleyici değil; 12:00 hafif önde, 21:00 henüz ölçülemedi.** 10.12'den beri ort. tutma 12:00 %53 (n=9), 15:00 %48 (n=4), 18:00 %49 (n=9), 20:00 %50 (n=7), 21:00 %34 (n=1: 090).
   Yorum hâlâ yok (016: 55, kalanlar 0–3). → Güçlü bölümleri 12:00'ye ve dönüşümlü 21:00'e koy; 26.12'de 21:00 yuvasını 6+ veriyle karşılaştır. Üretimde yorum sorusu tek kelimeyle cevaplanabilsin.

**Bu hafta ölçülecek:** (a) @viralmasallar/@swift.hoteltr birinci ağız serisi (092, 107, 100, 115, 101, 082…) ≥ %50 tutuyor mu; tutmuyorsa stokta geriye al, üretimde giriş kırpmasını sıkılaştır;
(b) vektör tarzı (072, 076, 075, 074) eski usulle aynı tutmayı veriyor mu; (c) 21:00 yuvası; (d) 60 sn+ bölümler (097, 100, 110) erişimde 50–60 sn'lik bölümlere yetişiyor mu.
**Not:** Stokta 58 onaylı bölüm var (072–080 vektörler artık onaylı); günde 4 ile ~2 Ocak'ta biter. Stoktaki 5 stand-up bölümü (083, 084, 061, 062, 080) kullanıcı 18.12'de stand-up'ı istemediği için en sona kondu.

### Av listesi (Trend Avcısı — üretim ana sohbette açılırsa)
_Kural (CLAUDE.md 18.12): stand-up YOK, Konuşanlar sürekli değil, polis/memur tartışması YOK; halktan kişinin birinci ağızdan, kısa, absürt sonlu gerçek anısı; kaynaklar farklı hesaplardan. Hedef 45–57 sn, giriş ≤ 5 sn:_
- **Akraba/aile rezaletleri (kullanıcı önceliği):** TikTok "eniştem", "kayınpederim", "kaynanam başıma gelen", "bayram ziyareti rezalet", "akraba düğünü olay"; @anlatanadam benzeri aile anlatıcıları.
- **Askerlik birinci ağız (016, 024 formülü):** "acemi birlikte başıma gelen", "nöbette olan olay", "komutan beni yakaladı"; TikTok @asker.kolisi ve tek tek askerlik anısı anlatan hesaplar.
- **Araç/ehliyet/yol (035, 040, 030 formülü):** "ehliyet sınavında başıma gelen", "araba satarken", "otostop anısı", "dolmuş şoförü anısı"; kaza görüntüsü yok.
- **Mesleğin içinden (047, 020, 069 formülü):** "kuryeyken başıma gelen", "garsonken müşteri", "hemşire nöbet anısı", "berber anısı", "banka gişesinde"; P+K en yüksek tür.
- **Erkeklerin / kadınların hâli:** "erkekler bunu yapar" değil, **tek gerçek olay** anlatan kısa videolar: "kocam marketten ne aldı", "eşim mutfağa girdi" (115 formülü), "babam teknolojiyle" (089 formülü).
