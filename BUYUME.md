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
_(Büyüme Şefi, 2026-12-20 sabah — veri: 46 ölçülen Reels, @cizgikesitai **602 takipçi** (19.12'de 595, +7; 18.12'de 586). İzin hatası yok, insights tam.
Yeni üretim zamanlanmış görevlerde kapalı; dersler **stok sırasını** ve ana sohbetteki üretimi yönlendirir.
Gruplar küçük (n=2–21), konu/kanca/kaynak/çizim tarzı birbirine karışıyor: hepsi **eğilim, kesin yasa değil**. 19.12 bölümleri < 24 saatlik.)_

**19 Aralık'ın 4 bölümü (Cumartesi):**

| Bölüm | Kaynak / konu | Süre | Tutma | Erişim | P+K / erişim | Kanca | Yayın (İst.) |
|---|---|---|---|---|---|---|---|
| 092-susuz-tiras | @viralmasallar, berber | 50,3 | %27 | 1.964 | %0,36 | "YARISINDA PİŞMAN…" | Cmt 12:03 |
| **025-gerizekali-davasi** | @konusanyuzler, araç + baba | 43,0 | **%53** | **5.612** | %0,25 | "BABASI 'GERİZEKALI'…" | Cmt 15:02 |
| 097-tekten-gelmissin | @swift.hoteltr, askerlik | 81,6 | %26 | 1.894 | %0,95 | "EKSİK OLAN BENİM!" | Cmt 18:03 |
| 107-mulk-allahin | @viralmasallar, erkeklerin hâli | 56,0 | %37 | 3.484 | %0,80 | "ALTINDA DEV CİP!" | Cmt 21:03 |

1. **Birinci ağız serisi (081+) 6 bölümde de tutmada zayıf: medyan %34, erişim 1,9 bin.** Aynı iki günde Konuşanlar kesitleri 042 %58 / 8,2 bin ve 025 %53 / 5,6 bin aldı (K kesitleri toplamda n=21: medyan %54 / 4,4 bin).
   Hafta sonu bile yeni seri 2–3,5 bin'de kaldı. Paylaşım sinyali fena değil (P+K medyanı %0,64; 089 %2,82): konu sevilirken **izleyici ilk saniyelerde kaçıyor**.
   → Stok sırası: her gün 2 Konuşanlar (12:00 ve 18:00) + 2 yeni seri (15:00 ve 21:00). Kullanıcı "sürekli konuşanlar olmasın" dediği için sıfırlanmadı, ama güvenli yuvalar onlara verildi.
   → Ana sohbette bu tarzda yeni üretimde: ilk cümle doğrudan olayın ortasından başlasın (selam/giriş/"bir gün…" kesilsin), giriş ≤ 3 sn; ilk karede sonucu ima eden nesne.
2. **Tutma eşiği değişmedi: ~%57.** Tutması ≥ %57 olan 16 bölümün medyan erişimi 8.452; < %50 olan 22'ninki 1.902 (4,4 kat). Jüride ilk soru: "İzleyici sonucu öğrenmek için sonuna kadar bekler mi?"
3. **60 sn+ en kötü süre bandı: n=4, medyan tutma %38, erişim 2,0 bin** (097, 82 sn: %26). 40–60 sn erişimde en iyi (40–50 medyan 5,6 bin, 50–60 4,7 bin); < 40 sn tutar (%56) ama keşfete çıkmaz (1,6 bin).
   → Stoktaki 60 sn+ yeni seri bölümleri (094, 100, 101, 102, 103, 104, 108, 110, 111, 098, 074, 075, 077, 099, 105, 106) ≤ 57 sn'likler ve vektör denemelerinden sonraya kondu. Üretimde 60 sn'yi geçme.
4. **Düz, nesneli sonuç kancası.** Önceki ölçüm (19.12): düz olay kancası ort. %54, soru kancası %49; 066 "ÖLÜ DİRİLDİ!" %55 / 22,7 bin. Yeni serinin kancaları da düzdü ama tutmadı: kanca tek başına yetmiyor, **ilk 3 sn'nin görüntüsü ve ilk cümle** kancayı taşımalı.
5. **Konu sıralaması aynı: askerlik, araç/yol, akraba/köy absürdü, mesleğin içinden.** 016 askerlik 425 bin; 020/047 meslek 48 ve 20 bin, P+K > %3; 024 askerlik 15,8 bin; 040/035/030 araç 10–14 bin; 025 araç+baba dün 5,6 bin.
   → Stokta araç/akraba konulu K'ler (032, 039, 027, 026) ve kısa akraba/babam bölümleri (115, 114, 082, 112) öne alındı.
6. **Hafta sonu ~2 kat geniş.** Hafta sonu medyan erişim 4.196 (n=18), hafta içi 2.010 (n=28); tutma %55 / %50. → En güçlü K'ler (033, 037, 051, 026) 26–27.12 hafta sonuna ayrıldı.
7. **Saat belirleyici değil; 12:00 tutmada önde.** 10.12'den beri medyan tutma 12:00 %55 (n=10), 15:00 %51 (n=5), 18:00 %47 (n=10), 20:00 %48 (n=7), 21:00 %40 (n=2: 090, 107, ikisi de yeni seri). 21:00'ı yargılamak için K bölümü de görmeli.
   Yorum hâlâ yok (016: 55, kalanlar 0–5). → Üretimde yorum sorusu tek kelimeyle cevaplanabilsin.

**Bu hafta ölçülecek:** (a) ≤ 57 sn'lik yeni seri bölümleri (115, 091, 109, 114, 095…) %45'i geçiyor mu; geçmiyorsa 60 sn+ olanlar daha da geriye, K oranı artırılır;
(b) vektör tarzı (072 21.12, 076 23.12) eski usulden iyi tutuyor mu; (c) 21:00 yuvası K dışı bölümlerle bile ≥ %45 veriyor mu; (d) tutma düşüklüğü kaynaktan mı çizimden mi: yeni serinin hepsi 18.12'de eski_kit ile toplu üretildi, K bölümleri öncesinde üretilmişti.
**Not:** Stokta 54 onaylı bölüm var; günde 4 ile 2 Ocak öğlesi biter. Stoktaki 5 stand-up bölümü (080, 083, 084, 061, 062) en sona kondu.

### Av listesi (Trend Avcısı — üretim ana sohbette açılırsa)
_Kural (CLAUDE.md 18.12): stand-up YOK, Konuşanlar sürekli değil, polis/memur tartışması YOK; halktan kişinin birinci ağızdan, kısa, absürt sonlu gerçek anısı; kaynaklar farklı hesaplardan. Hedef 45–57 sn, giriş ≤ 3 sn; ilk cümlesi olayın ortasından başlayan kaynakları seç:_
- **Akraba/aile rezaletleri (kullanıcı önceliği):** TikTok "eniştem", "kayınpederim", "kaynanam başıma gelen", "bayram ziyareti rezalet", "akraba düğünü olay"; @anlatanadam benzeri aile anlatıcıları.
- **Sokakta "başınıza gelen en komik olay" soran röportajlar:** soruyu sunucu sorar, halktan kişi birinci ağızdan anlatır (Konuşanlar'ın tuttuğu soru-cevap ritmi, ama farklı hesaplar): "sokak röportajı başıma gelen", "mikrofon uzattık anı".
- **Askerlik birinci ağız (016, 024 formülü):** "acemi birlikte başıma gelen", "nöbette olan olay", "komutan beni yakaladı"; TikTok @asker.kolisi ve tek tek askerlik anısı anlatan hesaplar. 60 sn'yi geçenleri kırp.
- **Araç/ehliyet/yol (035, 040, 030, 025 formülü):** "ehliyet sınavında başıma gelen", "babam araba satarken", "otostop anısı", "dolmuş şoförü anısı"; kaza görüntüsü yok.
- **Mesleğin içinden (047, 020, 069 formülü):** "kuryeyken başıma gelen", "garsonken müşteri", "hemşire nöbet anısı", "berber anısı", "banka gişesinde"; P+K en yüksek tür.
