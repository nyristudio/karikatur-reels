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
_(Büyüme Şefi, 2026-12-18 sabah — veri: 37 ölçülen Reels, @cizgikesitai **586 takipçi** (17.12'de 566, +20; 13.12'de 520). İzin hatası yok, insights tam.
Yeni üretim durdu (12.12): dersler şimdilik **stok sırasını** yönlendirir; üretim açılınca Trend Avcısı/Jüri de uygular.
Gruplar küçük (n=3–19) ve konu/kanca/kaynak birbirine karışıyor: hepsi **eğilim, kesin yasa değil**. 17.12 bölümleri <24 saatlik.)_

**17 Aralık'ın 4 bölümü** (öncekiler `istatistik/ozet.md`'de ve git geçmişinde):

| Bölüm | Tür / konu | Süre | Tutma | Erişim | P+K / erişim | Kanca 2. satırı | Yayın (İst.) |
|---|---|---|---|---|---|---|---|
| **066-iki-kere-olmek** | stand-up, köy/aile | 55,1 | **%62** | **16.889** | **%1,34** | "ÖLÜ DİRİLDİ!" | Per 18:03 |
| 030-kirmizi-araba | Konuşanlar, araç | 46,5 | %54 | 10.020 | %0,34 | "ARABA SUNUCUNUNMUŞ!" | Per 16:03 |
| 053-inek-esek | Konuşanlar, köy | 25,9 | %53 | 2.195 | %0,55 | "İNEK YERİNE EŞEK GİTTİ!" | Per 12:03 |
| 054-kaza-ask | Konuşanlar, doktor + aşk | 32,7 | %45 | 1.385 | %0,14 | "TANIŞMALARI BİR KAZAYMIŞ!" | Per 14:04 |

1. **Erişimi en net tutma açıklıyor: eşik ~%57.** Tutması ≥ %57 olan 15 bölümün medyan erişimi 8.702; %50'nin altındaki 17 bölümünki 1.820 (4,8 kat).
   066 dün %62 tutmayla 16,9 bin aldı; 035 hiç paylaşılmadan %68'le 11,2 bine çıktı.
   → Stok sırasında ve üretim açılınca jüride ilk soru: "İzleyici sonucu öğrenmek için sonuna kadar bekler mi?" Tek olay, tek soru, sonda cevap.
2. **Kaynak değil kanca belirliyor; stand-up da düz olay kancasıyla patlıyor.** @tuzbiberstandup 7 bölüm: düz absürt sonuç kancalı 066 (%62, 16,9 bin) ve 064 (%61, 8 bin, P+K %1,37);
   "…?!" kancalı 067 (%37), 069 (%45), 071 (%35, @standupfalan). 10.12'den beri tüm hesapta soru kancası 9 bölüm ort. %46, düz olay 19 bölüm ort. %53.
   → 1. satır kişi + durum, 2. satır **imkânsız/tuhaf somut sonuç** ("ÖLÜ DİRİLDİ!", "ARABASI BU SAYEDE SATILDI!"). "Ne dedi / tepkisi / tuttu mu?" yok.
3. **45 sn altı bölümler keşfete çıkmıyor.** < 40 sn olan 14 bölümün medyan erişimi ~1.600; 45–75 sn olanlarınki ~5.400. 053 (26 sn) %53 tuttuğu hâlde 2,2 bin'de kaldı.
   Kısa videoda yüksek tutma oranı yetmiyor, toplam izlenme süresi az kalıyor. → Sabit kural 9 güncellendi: hedef **45–57 sn**; stoktaki 30–36 sn'lik bölümler (038, 034, 055, 057, 029) hafta içi yuvalarına.
4. **Araç/yol, askerlik ve "köy/aile absürdü" en geniş konular.** Araç n=6 medyan ~10.900 (030 dün yine 10 bin; somut olay: sürttüğü araba sunucununmuş), askerlik n=5 medyan 8.043,
   066 ölüm/köy absürdü 16,9 bin. Tüm hesap medyanı ~2.400. → Stoktaki araç bölümleri (025, 032, 026, 027) hafta sonu ve Pazartesi öğlesine, art arda değil.
5. **Aşk/tanışma tek başına taşımıyor.** 054 (doktor + tanışma) 020'nin formülünü tekrarlayamadı: %45, 1,4 bin, P+K %0,14. 8 aşk bölümünün ort. tutması %57'ye düştü; iyi gidenler (023, 022, 020)
   **beklenmedik bir yerde/kişiyle** (kendi düğünü, Konuşanlar'dan öğrenmek, 112 hattı) olanlar. → Stokta ilişki bölümleri çok (≈12/23): art arda koyma, tahmin edilebilir tanışma hikâyelerini geriye al.
6. **Meslek içi dil paylaştırıyor (P+K), tutma ise erişimi büyütüyor.** P+K > %3: 016, 047 çağrı merkezi, 069 hostes, 020 112. 069 %45 tutmada kaldığı için 3,9 bin'de durdu.
   → İkisini birden arayan: meslek içinden anlatılan + düz absürt sonuç. Üretim açılırsa jüride "Kitle" ≥ 8 yalnız anlatan o mesleğin içindeyse.
7. **Saat hâlâ belirleyici değil; 21:00 yeni yuva, ölçülecek.** 10.12'den beri ort. tutma 12:00 %52 (n=8), 15:00 %51 (n=3), 18:00 %51 (n=8), 20:00 %50 (n=7).
   Hafta sonu medyan erişimi 3.961 (n=7), hafta içi 2.195 (n=21). Yorum hâlâ yok (016: 55, kalanlar 0–5).
   → En güçlüler Cumartesi/Pazar'a, her gün bir güçlü bölüm 21:00'e (yeni yuva testi). Üretim açılınca yorum sorusu tek kelimeyle cevaplanabilsin: "Ehliyeti kaçıncıda aldın? 👇".

**Bu hafta ölçülecek:** (a) 21:00 yuvası 12/15/18 ile eşit mi (24.12'de 6+ veriyle karşılaştır); (b) araç bölümleri 025, 032, 026, 027 ≥ %57 tutuyor mu;
(c) 45 sn altı stok bölümleri (029, 055, 038, 034, 057) 2 bin'i geçebiliyor mu; (d) 062 ve 061 (@tuzbiberstandup) 064/066'nın %61'ine yaklaşıyor mu.
**Not:** 072–080 vektör bölümlerinde `STOK_ONAYLI` yok; kullanıcı ana sohbette onaylayana kadar stok sırasına girmezler. Mevcut stok (23) Çarşamba 23.12 akşamı biter.

### Av listesi (Trend Avcısı — üretim yeniden açılırsa)
_Şu an yeni üretim YOK (kullanıcı isteği 12.12). Açılınca Konuşanlar ve polis/memur diyaloğu YOK. Aranan: tek olay + imkânsız/tuhaf somut sonuç, 45–57 sn:_
- **Köy/akraba absürt anıları (066 formülü):** @tuzbiberstandup 🎤 "cenaze", "köyde başıma gelen", "dedem/amcam anısı"; "köy cenazesi komik anı", "akraba düğünü rezalet".
- **Araç/ehliyet/yol olayları (040, 035, 030 formülü):** "ehliyet sınavı anısı komik", "araba satarken başıma gelen", "otobüs/minibüs şoförü anısı"; kaza görüntüsü yok.
- **Askerlik ortak anları (016, 024 formülü):** TikTok @asker.kolisi, "içtima", "nöbet", "komutan cezası"; "acemi birlikte başıma gelen".
- **Mesleğin içinden anlatanlar (047, 069, 020 formülü):** "hostes anısı komik", "hemşire nöbet anısı", "çağrı merkezinde çalışırken", "kuryeyken başıma gelen", "öğretmen sınıf anısı" (064).
- **Yayıncının kendi başından geçeni anlattığı kesitler (040 formülü):** @swift.hoteltr derlemeleri (Htalks, Rraenee, Elraen), "yayıncı anısını anlatıyor"; tepki/oyun kesiti değil, anı.
