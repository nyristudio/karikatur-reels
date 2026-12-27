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
_(Büyüme Şefi, 2026-12-27 sabah — veri: 72 ölçülen Reels (001, 057 ve < 12 saatlik bölümler gruplamada hariç), @cizgikesitai **648 takipçi** (26.12'de 640, +8). İzin hatası yok, insights tam.
Tutma = ort. izleme / video süresi. Yeni üretim zamanlanmış görevlerde kapalı; dersler **stok sırasını** ve ana sohbetteki üretimi yönlendirir.
Gruplar küçük (yeni kit n=8): **eğilim, kesin yasa değil**. 26.12 bölümleri 12–21 saatlik.)_

**26 Aralık'ın bölümleri (Cumartesi):**

| Bölüm | Kaynak / kanca tipi | Süre | Tutma | Erişim | P+K / erişim | Yayın (İst.) |
|---|---|---|---|---|---|---|
| 135-cicegi-yala | @o.anlatiyor, alıntı + sonuç | 51 | %47 | **3.304** | %0,27 | 12:03 |
| 124-dedem-cakir | @gungorcebeci, alıntı + sonuç | 38 | %48 | 1.483 | %0,07 | 15:06 |
| 121-pasaport-izmir | @o.anlatiyor, **somut çelişki** | 39 | **%71** | 2.338 | %0,30 | 18:05 |
| 140-piril-kizancik | @ikonvidyo, olay + alıntı | 31 | %43 | 2.003 | %0,05 | 21:03 |

1. **Kanca dersi düzeltildi: kazanan "alıntı" değil, somut ve görselleşen ÇELİŞKİ.** Yeni kitte kanca tipine göre tutma:
   çelişki (121 "İzmir'e uçakla gidecekti… PASAPORT ALMAYA GİTTİ!" %71, 122 "Oğlun delirdi, acil gel!… ŞORT GİYMİŞ!" %68),
   alıntı + sonuç (135 %47, 124 %48, 140 %43), muğlak sonuç vaadi (151 "SONUCU GÖRÜNCE PİŞMAN OLDU" %37, 119 "Askerlik bitti ama…" %28).
   Formül: **[sıradan niyet/durum] … [onunla çelişen, resmi çizilebilen somut son]**; izleyici "bu nasıl oldu?" diye kalır. Cevabı veren ("O GERÇEKTEN YALADI") ya da hiçbir şey söylemeyen ("…BAK", "SONUÇ BAŞKA ÇIKTI") kanca kaybediyor.
   → Stokta çelişki kancalılar öne: 120 Pokémon, 128 "attıran annesiymiş", 144 "Sivas dedi… Bolu'da uyandı", 125, 129, 143 "Londra galası → Mesir şenliği". Muğlak kancalılar (123, 131, 133, 132) geriye. Yeni üretimde bu formül zorunlu.
2. **Tutma erişimi açıyor, eşik ~%57:** ≥ %57 medyan erişim **8,5 bin** (n=20), %50–57 3,5 bin (n=11), < %50 1,8 bin (n=41). 121 (%71) 15 saatte 2,3 bin; çelişki kancası yarınki ölçümde bunu doğrulamalı.
3. **3D kapandı (6 bölüm medyan %23,5 tutma, 1,3 bin erişim).** Yeni 3D üretme; kalan 3'ü (169, 175, 172) kullanıcı kuralıyla en sonda (~17.01).
4. **Paylaşım hâlâ iki türden ve yeni kit bunu getirmedi:** "herkesin evinde olan" eş/aile hâli (113 **56 bin erişim**, 1.124 paylaşım) ve meslek/kurum içinden anı (047 %3,7, 069 %4,0, 020 %3,2, 089 %2,8). Yeni kitin 8 bölümünde P+K hiç %0,5'i geçmedi (ünlü anıları izleniyor ama paylaşılmıyor).
   → 134 (boşanma-hâkim, kurum) bugün 18:00'de P+K testi. Açıklamada etiketleten soru: "Bunu eşine/kocana gönder 😅". Ana sohbet üretimi açarsa: ünlü anısı yerine halktan meslek/aile anısı.
5. **Süre:** 40–57 sn medyan 3,5 bin erişim (n=41), < 40 sn 1,5 bin (n=27, tutma %49), > 75 sn %27,5 tutma (n=2). 58–75 sn yalnız 2 örnek (024, 072: ikisi de iyi).
   → 144 (71 sn) yarın 12:00'de, 125/142/143 (61–62 sn) bu hafta: 58–75 sn grubu genişliyor. 14 adet > 75 sn bölüm (153–167) yeni bloğun sonunda (02–06.01).
6. **Saat ve gün:** 12:00 medyan %51 tutma / **2,8 bin** erişim (n=20, en iyi), 15:00 %49,5 / 1,8 bin, 18:00 %45 / 2,1 bin, 21:00 %38,5 / 1,6 bin (en zayıf). **Hafta sonu** erişim 2x (3,7 bin / 1,8 bin). 26.12 Cumartesi medyanı 2,2 bin: hafta sonu tek başına yetmiyor, kancayla birleşmeli.
   → Hafta sonu ve 31.12/01.01'de 12:00'e çelişki kancalı 50–62 sn bölümler; 21:00'e kısa (≤ 32 sn) bölümler.
7. **Stok:** 88 onaylı bölüm (43 yeni kit + 42 eski + 3 3D) → günde 4 ile ~17.01'e kadar yetiyor. Sıra 118–168 → eski stok → 3D (kullanıcı kuralları 23.12 ve 25.12); eski stok ve 3D sırası değişmedi.

**Bu hafta ölçülecek:** (a) çelişki kancalı 120/128/144/125/129/143 medyan tutması %55'i geçiyor mu (geçerse kural 2'ye yazılır); (b) 134 P+K %1'i geçiyor mu; (c) 144 (71 sn) %45 tutuyor mu; (d) 31.12–01.01 tatil erişimi hafta sonu düzeyinde (≥ 3 bin) mi.

### Av listesi (Trend Avcısı — üretim ana sohbette açılırsa)
_Kural (CLAUDE.md 18.12): stand-up YOK, Konuşanlar sürekli değil, polis/memur tartışması YOK; halktan kişinin birinci ağızdan, kısa, absürt sonlu gerçek anısı; kaynaklar farklı hesaplardan. Hedef 40–57 sn, giriş ≤ 3 sn. **Seçim testi:** anının özeti "X yapacaktı… ama Y oldu" diye tek, çizilebilir çelişkiye iniyor mu? İnmiyorsa alma. 3D tarzı yok:_
- **Yanlış yere/yanlış işe giden anılar (121, 122 formülü %68–71):** "yanlış otobüse bindim", "yanlış düğüne gittim", "başka eve girdim", "yanlış kişiyi aradım", "işe pijamayla gittim"; TikTok ve @swift.hoteltr derlemeleri.
- **"Her erkek böyle" eş/aile hâli (113, 1.124 paylaşım):** "kocam hasta olunca", "erkekler markette", "karım alışverişe çıkınca"; etiketlenebilir ev içi anılar.
- **Akraba/aile/köy rezaletleri (kullanıcı önceliği; 066 23 bin erişim):** "kaynanam başıma gelen", "eniştem", "bayram ziyareti rezalet", "yılbaşında akrabalar" (yılbaşı sonrası taze içerik), "akraba düğünü olay".
- **Mesleğin içinden + hizmet hattı (047, 069, 020: P+K %3–4):** "kuryeyken başıma gelen", "garsonken müşteri", "hemşire nöbet anısı", "müşteri hizmetleri komik konuşma", "kabin memuru anısı"; polis/memur hariç.
- **Köy/hayvan absürtlüğü (170, 177 düşük tutmada bile ~%1 P+K):** "köyde inek kaçtı", "çobanlık anısı", "keçi başıma gelen"; 2D kitle, kısa ve çelişki kancalı.
