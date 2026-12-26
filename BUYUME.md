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
_(Büyüme Şefi, 2026-12-26 sabah — veri: 68 ölçülen Reels (001, 057 ve < 12 saatlik bölümler gruplamada hariç), @cizgikesitai **640 takipçi** (25.12'de 636, +4). İzin hatası yok, insights tam.
Tutma = ort. izleme / video süresi. Yeni üretim zamanlanmış görevlerde kapalı; dersler **stok sırasını** ve ana sohbetteki üretimi yönlendirir.
Gruplar küçük, konu/kaynak/saat birbirine karışıyor: **eğilim, kesin yasa değil**. 25.12 bölümleri 12–23 saatlik.)_

**25 Aralık'ın bölümleri (Cuma):**

| Bölüm | Kaynak / tarz | Süre | Tutma | Erişim | P+K / erişim | Yayın (İst.) |
|---|---|---|---|---|---|---|
| 176-tiklim-tiklim | 3D halktan ses (EK yuva) | 22 | %45 | 1.528 | %0,07 | 10:05 |
| 177-kinali-keklik | 3D halktan ses | 35 | %23 | 1.203 | %0,91 | 12:06 |
| 170-kurbaga-cin | 3D halktan ses | 50 | %23 | 1.480 | **%1,01** | 15:03 |
| 173-fazla-deterjan | 3D halktan ses | 50 | **%15** | 1.189 | %0,25 | 18:07 |
| 151-cerceveyi-asamadi | yeni kit, karı koca (@ibrahimselim) | 37 | %37 | 1.138 | %0 | 21:05 (12 saatlik) |

1. **3D ölçümü bitti: 6 bölümde medyan %23 tutma, 1,3 bin erişim (hesap medyanının yarısı).** 25.12 hedefi (%35) tutmadı; yalnız 22 sn'lik 176 %45'e çıktı.
   → **Yeni 3D üretme önerisi** (ana sohbete not). Kalan 3 3D (169, 175, 172) kullanıcı kuralıyla zaten en sonda (~17.01). İlginç yan sinyal: 170 ve 177 düşük tutmaya rağmen ~%1 P+K aldı (hayvanlı/köy absürtlüğü paylaşılıyor), tutma sorunu çizim/kanca tarafında.
2. **Yeni kit karışık: 4 bölümde medyan %32 tutma** (122 %68 / 8,8 bin erişim; 151 %37, 119 %28, 158 %28). Kazanan tek fark **kanca**: 122'de tırnaklı alıntı + olay ("Oğlun delirdi, acil gel!"); 151 "SONUCU GÖRÜNCE PİŞMAN OLDU!", 119 "Askerlik bitti ama…" gibi genel/sonuç vaat eden kancalar tutmadı.
   → Stokta alıntı+olay kancalı bölümler öne alındı: 135 "çiçeği yala geç", 124 "Çakır ölmez", 140 "PÖRSÜMÜŞSÜN", 130 "oğlun oldu" (26–27.12 hafta sonu). Yeni üretimde kanca = **birinin söylediği somut cümle + beklenmedik olay**; "sonuca bak / pişman oldu" kalıbı yok.
3. **Paylaşım hâlâ iki türden:** "herkesin evinde olan" eş/aile hâli (113 %2,2, şimdi **54 bin erişim**, 1.066 paylaşım) ve **meslek/kurum içinden anı** (047 %3,7, 069 %4,0, 020 %3,2, 089 %2,8). Ama 151 (karı koca) %0 P+K: eş teması tek başına yetmiyor, 113'teki "her erkek böyle" genellemesi/tanınırlık gerekiyor.
   → 134 (boşanma-hâkim, kurum) 27.12 18:00'de P+K testi. Açıklamada etiketleten soru: "Bunu eşine/kocana gönder 😅".
4. **Tutma erişimi açıyor, eşik ~%57:** ≥ %57 medyan erişim **8,8 bin** (n=19), %50–57 3,0 bin (n=12), < %50 1,8 bin (n=37). İstisna yalnız çok paylaşılanlar (113, 069).
5. **Süre:** < 40 sn medyan %52 tutma ama 1,5 bin erişim (n=24); 40–57 sn %46,5 / **3,7 bin** (n=40); > 75 sn %28 (n=2). Kısa bölüm tutuyor ama keşfete daha az çıkıyor.
   → 14 adet > 75 sn bölüm (153–167) yeni bloğun sonunda (03–06.01). Ana sohbet üretimi açarsa bunları 45–57 sn'ye kırpmak hâlâ en ucuz kazanç.
6. **Saat ve gün:** 12:00 medyan %55 tutma / 3,4 bin erişim (n=18, en iyi), 15:00 %52 / 1,9 bin, 18:00 %45 / 2,0 bin, 21:00 %43 tutma (en zayıf). **Hafta sonu** erişim 2,3x (4,2 bin / 1,8 bin), tutma %54 / %47.
   → En güçlü bölümler 26–27.12 ve 01.01 (tatil) ile hafta içi 12:00'de; 21:00'e kısa bölüm (140, 118). 144 (71 sn, 60/60) denemesi 28.12 Pzt 12:00'de.
7. **Stok:** 92 onaylı bölüm (47 yeni kit + 42 eski + 3 3D) → günde 4 ile ~17.01'e kadar yetiyor. Sıra 118–168 → eski stok → 3D (kullanıcı kuralları 23.12 ve 25.12); eski stok ve 3D sırası değişmedi.

**Bu hafta ölçülecek:** (a) alıntı kancalı 135/124/140/130 medyan tutması %50'yi geçiyor mu (geçerse kanca dersi kesinleşir); (b) 134 P+K %1'i geçiyor mu; (c) 144 (71 sn) 28.12 12:00'de %45 tutuyor mu; (d) hafta sonu 26–27.12 bölümleri 3 bin erişimi geçiyor mu.

### Av listesi (Trend Avcısı — üretim ana sohbette açılırsa)
_Kural (CLAUDE.md 18.12): stand-up YOK, Konuşanlar sürekli değil, polis/memur tartışması YOK; halktan kişinin birinci ağızdan, kısa, absürt sonlu gerçek anısı; kaynaklar farklı hesaplardan. Hedef 40–57 sn, giriş ≤ 3 sn; ilk cümlesi bir alıntıyla ("Oğlun delirdi, acil gel!") ya da olayın ortasından başlayan kaynakları seç. 3D tarzı şimdilik yok:_
- **Aileden gelen panik telefonu / alıntıyla başlayan anılar (122 formülü, %68):** TikTok "annem aradı acil gel", "babam beni aradı", "köyden telefon geldi", "dayım aradı"; @swift.hoteltr derlemelerinde aile anıları.
- **"Her erkek böyle" eş/aile hâli (113 formülü, 1.066 paylaşım):** "kocam hasta olunca", "erkekler markette", "kocam dizi izlerken", "karım alışverişe çıkınca"; genellenebilir, etiketlenebilir ev içi anılar.
- **Akraba/aile/köy rezaletleri (kullanıcı önceliği; 066 23 bin erişim):** "kaynanam başıma gelen", "eniştem", "bayram ziyareti rezalet", "yılbaşında akrabalar", "akraba düğünü olay".
- **Mesleğin içinden + kurum/hizmet hattı (047, 069, 020: P+K %3–4):** "kuryeyken başıma gelen", "garsonken müşteri", "hemşire nöbet anısı", "müşteri hizmetleri komik konuşma", "kabin memuru anısı"; polis/memur hariç.
- **Köy/hayvan absürtlüğü (170, 177 düşük tutmada bile ~%1 P+K):** "köyde inek kaçtı", "çobanlık anısı", "keçi başıma gelen"; eski usul/yeni kit çizimle, kısa ve alıntı kancalı.
