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
  - Profesyonel stand-up'çı, sahne komedyeni **yok**. Yayıncı kesiti ancak çok güçlüyse ve seyrek (009 gibi).


## Referans: @cizgiseleniste (kullanıcının "hikâyeler bu tarzda olacak" dediği sayfa, 2026-12-05)
İncelenen 3 reel (43 bin, 9,8 bin beğeni): trafik polisi ↔ ceza yiyen sürücü; müşteri hizmetleri ↔ küfreden müşteri (İlyas);
@anlatanadam'ın karısı ve ergen oğlu hikâyesi.
- **İçerik:** gerçek ses kaydı, çoğunlukla **iki kişilik tartışma/diyalog** (otorite ↔ sıradan vatandaş): polis, çağrı merkezi, aile.
  Gerilim tırmanır, absürt cümleler ("iki katını yaz", "yakarım bu arabayı") ve **ters köşe** (ilk yardım kiti için 4.000 TL daha).
  Küfür serbest, sesde kalır, altyazıda yıldızlanır. Herkesin yaşadığı tanıdık durumlar.
- **Görsel:** sıcak retro palet, kâğıt/eski baskı dokusu; ayrıntılı Türk mekânları (kilim, berjer, duvar saati, çay bardağı, tabela);
  **tam boy**, abartılı karakterler (kızaran yüz, buhar, yumruk); telefon konuşmasında bölünmüş ekran; şakayı taşıyan
  nesneler (ceza makbuzu, tutar yazılıyor). Altyazı ortada, kalın beyaz, kontürlü; fazladan "BAŞLIK" pop yazısı neredeyse yok.
- **Kaynak arama önceliği:** 1) çağrı merkezi / operatör kavgası ses kayıtları, 2) trafik/çevirme diyalogları, 3) anlatıcı hesapları
  (@anlatanadam gibi aile hikâyeleri), 4) tartışma içeren yayıncı/sokak anları.

## Güncel dersler
_(Büyüme Şefi, 2026-12-10 sabah — veri: 10 yayınlı Reels, @cizgikesitai **458 takipçi** (06.12'de 5). İzin hatası yok, insights tam geliyor.
Örnek hâlâ küçük (n=10, 2 viral); kesin yasa değil, güçlü eğilim. **06.12'den beri yeni yayın yok, stokta yalnız 019 var.**)_

| Bölüm | Tür | Süre | Ort. izleme | Tutma | Erişim | Paylaşım+Kayıt / erişim | Yorum | Kanca / açılış | Yayın (İst.) |
|---|---|---|---|---|---|---|---|---|---|
| 016-agaca-selam | halktan askerlik anısı (TikTok) | 54,7 sn | 32,6 sn | %60 | **395.260** | **%4,7** (17.076+1.380) | **51** | yarım kalan olay + sayı ("3,5 SAAT AĞACA SELAM"); merak kartı + zoom | Cmt 13:18 |
| 020-ambulans-kahve | halktan anı (Konuşanlar seyircisi) | 54,5 sn | 33,9 sn | %62 | **40.271** | **%3,3** (1.047+286) | 3 | soru ("NASIL SEVGİLİ OLDU?") + ters köşe final | Cmt 16:51 |
| 018-orijinal-egzoz | polis çevirmesi diyaloğu | 46,4 sn | 22,8 sn | %49 | 10.257 | %0,35 | 4 | alıntı ("HİÇBİR MOTORUN…") | Cmt 20:15 |
| 012-kirmizi-oje | halktan anı (Konuşanlar) | 51,5 sn | 31,7 sn | %62 | 5.160 | %0,17 | 0 | yarım kalan olay | Cum 21:00 |
| 013-bayram-sekeri | halktan anı (Konuşanlar) | 33,1 sn | 18,5 sn | %56 | 4.046 | %0,30 | 0 | soru | Cum 12:21 |
| 017-aksam-aksam | polis çevirmesi diyaloğu | 36,7 sn | 22,4 sn | %61 | 3.081 | %0,23 | 0 | olay cümlesi | Cmt 15:02 |
| 001-portakalci | stand-up (askerlik) | 113,7 sn | 48,8 sn | %43 | 2.042 | %1,2 | 0 | olay cümlesi | Per 16:16 |
| 002-evtasima | stand-up | 64,7 sn | 20,5 sn | %32 | 1.939 | %0,8 | 0 | soğuk açılış + geri sarma | Per 17:35 |
| 003-whatsapp-gruplari | stand-up | 35,7 sn | 24,3 sn | **%68** | 880 | %1,1 | 0 | soru kartı | Per 21:36 |
| 009-sahte-baba | yayıncı kesiti | 37,4 sn | 20,7 sn | %55 | 860 | %0,5 | 0 | olay cümlesi | Cum 15:23 |

1. **Patlamayı tutma değil PAYLAŞIM getiriyor.** 012, 016, 017, 020 hepsi ~%60 tutuyor; ama erişimi 3 bin → 395 bin ayıran tek fark
   paylaşım+kayıt oranı (%0,2–0,4 → %3,3–4,7). → %55+ tutma "giriş bileti"; Jüri'de **"Kitle" ölçütünü "Arkadaşına/gruba atılır mı?"**
   diye puanla ve 8'in altındaki adayı seçme. Paylaşılan iki videonun ortak noktası: herkesin bildiği kurum/rol (komutan, 112, acil doktoru)
   + **iki vuruşlu ters köşe** (ağaca selam → bir de takım sorgusu; kahve teklifi → meğer herkese diyormuş).
2. **Askerlik anısı = hesabın kimliği.** 458 takipçinin neredeyse tamamı 016'dan geldi (395 bin erişim, 17 bin paylaşım). 001 (askerlik, stand-up)
   da paylaşımda ikinciydi (%1,2). → Önümüzdeki 5 bölümün **en az 2'si halktan askerlik anısı** olsun; başlık serisi "Askerlik anıları #2, #3…"
   (yeni gelen takipçi aynı şeyi bekliyor). Diğerleri: halktan iş yeri/aşk ters köşesi (020 türü) ve aile/bayram.
3. **Halktan anı > polis diyaloğu > stand-up/yayıncı.** Halktan anılar (012/013/016/020) ort. ~111 bin erişim; polis çevirmesi (017/018) ort. 6,7 bin,
   018 tutması %49; stand-up/yayıncı 0,9–2 bin. → Polis/çevirme diyaloğu en fazla 5 bölümde 1; yayıncı kesiti ve sahne stand-up'ı üretme.
   Not: 019 ve 020 ikisi de Konuşanlar kaynaklı → **sıradaki bölüm Konuşanlar/@hasancankaya/@konusanlarklip'ten OLMASIN** (son 5 bölüm kuralı).
4. **Süre: 45–55 sn tatlı nokta.** İki viral video da 54–55 sn, tutma %60–62; 36 sn'likler de ~%60 ama hikâye bitmeden kesildiğinde paylaşılmıyor.
   114 sn %43, 65 sn %32. → Hedef **40–55 sn**; finali ve ikinci vuruşu asla kırpma, kahkaha/boşlukları kırp. 019 (25 sn) yayınlanınca kısa deneyini ölç.
5. **Kanca: somut sayı/abartılı sonuç + yarım bırak.** En iyi kanca "Askerde adını söyledi… / 3,5 SAAT AĞACA SELAM!" (sonucu söyler, sebebi saklar);
   ikinci "NASIL SEVGİLİ OLDU?" (soru). Alıntı kancası (018 "Hiçbir motorun…") en düşük tutan yeni bölüm (%49). → Kanca yazısında
   rakam/süre/absürt sonuç + "…" kullan; alıntıyla açma.
6. **Yorum getiren soru: kişisel ve tek kelimelik cevaplı.** 016 "Komutan 'Hangi takımdasın?' diye sorsa ne derdin? 👇" → 51 yorum;
   "Sizce kim haklı?" (018) 4, "Ciddiye alır mıydın?" (020) 3. → Açıklamadaki ve son karedeki soru izleyiciyi **kendi cevabını/kendi anısını**
   yazmaya çağırsın (takım, memleket, "sen ne derdin", "senin komutanın ne dedi?").
7. **Yayın saati: hafta sonu öğleden sonra en iyi, ama içerik baskın.** İki viral Cmt 13:18 ve 16:51; aynı gün 15:02 ve 20:15 sıradan kaldı.
   → En güçlü (askerlik/ters köşe) bölümü **12:00 veya 15:00** yuvasına koy; 20:00'yi ikinci sıradakine ver. Ayrıca **ara verme**: 4 gündür
   yayın yok, 458 yeni takipçi bekliyor → stok 4'e çıkana kadar her çalışma 1 bölüm üretsin. Kullanıcıya öneri: 016'yı profilde sabitle.

**Bu hafta ölçülecek deneyler:** (a) "Askerlik anıları #2" serisi 016'nın kitlesini geri getiriyor mu (paylaşım > %2?); (b) kişisel tek-kelime soru yorumu
10+'a çıkarıyor mu; (c) 019'un 25 sn'si tutmayı %70'e çıkarıyor mu ve paylaşımı düşürüyor mu.

### Bugünün av listesi (Trend Avcısı)
_Stok yalnız 1 (019) → bugün mutlaka üret. Öncelik sırası:_
- **Halktan askerlik anısı (1. öncelik):** TikTok "askerlik anısı komutan", "acemi birlikte başıma gelen", "nöbette başıma gelen olay",
  "dedem askerlik anısı anlatıyor", "askerde komutana yakalandım". @sabriulu gibi derleme hesaplarının son paylaşımlarına bak (016 kaynağı; ama aynı video olmasın).
- **Futbol + otorite ters köşesi:** "derbi günü başıma gelen", "taraftar anısı komik", "hangi takımlısın diye sordu" — 016'daki takım vuruşunu tekrar yakalar.
- **İş yerinde ters köşe (020 türü, Konuşanlar DIŞI):** "hemşire anısı komik", "acilde başıma gelen", "garsonluk anısı", "kuryeyken başıma gelen",
  "öğretmenlik anısı" (çocuk görünmeyen/konuşmayan).
- **Sokak röportajı "başına gelen en komik olay":** "sokak röportajı en komik anın", "bana anlat sokak röportajı" — hasancankaya dışı hesaplar.
- **Çağrı merkezi / aile telefon kaydı:** "müşteri hizmetleri kavga ses kaydı", "babamı aradım tepkisi" — bölünmüş ekran; polis/çevirme yerine tercih et.
