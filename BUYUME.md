# Büyüme Kitabı — Büyüme Şefi'nin kuralları

Her bölümü üreten çalışma bu dosyayı **CLAUDE.md'den sonra okur ve uygular.**
"Güncel dersler" bölümünü her sabah Büyüme Şefi `istatistik/ozet.md` verisine bakarak günceller.

## Sabit kurallar (izleyiciyi tutma)
1. **İlk 1,5 saniye = kanca.** Video **merak kartı + hikâyenin ilk sorusu/cümlesiyle** doğrudan açılır
   (012/013/016 düzeni). Soğuk açılış + "geri sarma" kullanılmaz: veriyle en kötü tutan açılış (002, %24).
2. **Ekranda kanca yazısı:** İlk 3 saniye boyunca üstte büyük, 2 satırı geçmeyen bir merak
   cümlesi: örn. "Kontür için gece 3'te yabancıyı aradı 😳". Düz olay cümlesi tercih edilir (veri 17.12: %53 tutma, soru kancası %46).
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
9. **Süre:** 40–55 sn ideal (veri 13.12: dört patlama/iyi bölüm 53–57 sn, %59–62 tutma). 60 sn'yi geçen hikâyeyi en güçlü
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
_(Büyüme Şefi, 2026-12-17 sabah — veri: 34 yayınlı Reels, @cizgikesitai **566 takipçi** (13.12'de 520, +46). İzin hatası yok, insights tam.
Yeni üretim durdu (12.12): dersler şimdilik **stok sırasını** yönlendirir; üretim açılınca Trend Avcısı/Jüri de uygular.
Gruplar küçük (3–15 bölüm) ve konu/kanca/kaynak birbirine karışıyor: hepsi **eğilim, kesin yasa değil**. 16.12 bölümleri <24 saatlik.)_

**13–16 Aralık'ın 12 bölümü** (öncekiler `istatistik/ozet.md`'de):

| Bölüm | Tür / konu | Süre | Tutma | Erişim | P+K / erişim | Kanca 2. satırı | Yayın (İst.) |
|---|---|---|---|---|---|---|---|
| **040-ehliyet-sinavi** | yayıncı anısı, araç/sınav | 57,0 | **%58** | **13.900** | %0,29 | "EHLİYET SINAVINDA 2 KEZ KALDI!" | Sal 12:05 |
| **035-sirnak-araba** | Konuşanlar, araç/köy okulu | 48,7 | **%68** | **10.895** (<24 sa) | %0,10 | "ARABASI BU SAYEDE SATILDI!" | Çar 20:04 |
| 070-gizli-telefon | sohbet, askerlik | 41,3 | %48 | 8.034 | %0,61 | "ONU KİM YAKALATTI DERSİN?!" | Paz 12:03 |
| 043-askerdeki-sevgili | Konuşanlar, askerlik + aşk | 35,0 | %59 | 6.936 | %0,20 | "PARA KİMİNMİŞ?!" | Pzt 20:04 |
| 067-devlet-hastanesi | stand-up, hastane | 53,9 | %36 | 3.934 | %0,66 | "ATLETİ DE Mİ?!" | Paz 20:04 |
| **069-turbulans-anonsu** | stand-up, hostes | 52,2 | %45 | 3.770 | **%3,47** | "LAZ ŞİVESİYLE YAPSAYDI?!" | Pzt 18:04 |
| 060-otobuste-bayildi | Konuşanlar, otobüs | 49,9 | %47 | 2.119 (<24 sa) | %0,05 | "BÜTÜN OTOBÜS TEK YÜREK!" | Çar 12:05 |
| 071-kira-zammi | stand-up, kiracı | 47,4 | **%35** | 1.808 | %0,22 | "BAKIN NE CEVAP VERDİ?!" | Paz 18:04 |
| 059-isim-kodla | Konuşanlar, telefon/isim | 34,8 | %54 | 1.580 | %0,13 | "HARF HARF KODLADI!" | Sal 18:04 |
| 036-sicak-su | Konuşanlar, otel/esnaf | 37,0 | **%35** | 1.411 | %0,07 | "ESNAFIN ÇÖZÜMÜNE BAK!" | Pzt 12:04 |
| 068-taksi-degisim | stand-up, taksi | 35,5 | %48 | 1.343 | %0,15 | "TAKSİCİ NE DEDİ?!" | Sal 20:04 |
| 065-cift-gormek | stand-up, aile | 35,9 | %48 | 1.341 (<24 sa) | %0,67 | "ANNESİNE MATEMATİK DERSİ!" | Çar 18:04 |

1. **Erişimi en net tutma açıklıyor: eşik ~%57.** Tutması ≥ %57 olan 14 bölümün medyan erişimi 8.307; %50'nin altındaki 16 bölümünki 1.808.
   035 neredeyse hiç paylaşılmadan (%0,1) yalnız %68 tutmayla ilk gecede 10,9 bin aldı.
   → Seçimde ilk soru: "İzleyici sonucu öğrenmek için sonuna kadar bekler mi?" Tek olay, tek soru, sonda cevap. Espri dizisi değil.
2. **Araç/yol ve askerlik en geniş konular.** Medyan erişim: araç 10.756 (n=5, ikisi artık yasak polis diyaloğu), askerlik 8.034 (n=5); tüm hesapta medyan 2.677.
   Taksi (068) bu başarıyı getirmedi: araç tek başına yetmiyor, **somut olay** (satıldı, sınavda kaldı, kaybedildi) gerekiyor.
   → Stoktaki araçlı olaylar (025, 032, 030, 027, 026) öne alındı, art arda konmadı.
3. **Meslek esprisi paylaştırıyor ama her meslek değil.** 069 hostes %3,47; 020, 047 ile birlikte 016 dışındaki en güçlü P+K. Ama 071 kiracı %0,22,
   068 taksi %0,15, 036 esnaf %0,07. Farkı: ilk üçü mesleğin **kendi içindeki** dili/anı (anons, 112, çağrı merkezi) anlatıyor; diğerlerinde meslek sadece karşı taraf.
   → "Kitle" puanı ≥ 8 yalnız anlatan ya da kahraman o mesleğin içindeyse. P+K yüksek olsa da tutma %45'te kalınca (069) erişim büyümedi: ikisi birlikte aranır.
4. **Kanca düz olay cümlesi olsun; "…?!" ile biten soru daha zayıf tutuyor.** 10.12'den beri soru kancalı 9 bölüm ort. %46, düz olay cümleli 15 bölüm ort. %53.
   071 "NE CEVAP VERDİ?!" %35, 067 "ATLETİ DE Mİ?!" %36, 050 "AYI MI, DOMUZ MU?!" %28. İstisna 023 (%71) ve 043 (%59).
   → 1. satır kişi + durum, 2. satır **somut, tuhaf sonuç** ("ARABASI BU SAYEDE SATILDI!"). "Bakın ne dedi / çözüme bak" gibi içi boş merak cümlesi yok (036 da %35).
5. **Düzeltme: aşk/ilişki en zayıf tema değil.** 7 aşk bölümü ort. %58 tutma, medyan 6.936 erişim (020, 022, 023, 043 iyi; 019, 021, 031 zayıf).
   Düzeltme: "Konuşanlar yoruldu" da doğrulanmadı; 13.12'den beri Konuşanlar ort. %53, diğer kaynaklar %45 tuttu (diğerleri daha çok paylaşılıyor: %0,61'e karşı %0,10).
   → Stokta Konuşanlar'ı kaynağı yüzünden geriye atma, hikâyesine bak. Üretim açılırsa kullanıcı kuralı geçerli: **yeni Konuşanlar kesiti yok.**
6. **Düzeltme: saat belirleyici görünmüyor.** 10.12'den beri ort. tutma 12:00 %52, 18:00 %50, 20:00 %50; medyan erişim 2.119 / 1.808 / 3.934 (her yuva n=7).
   "20:00 en zayıf" dersi iptal: 043 ve 035 orada iyi gitti. Hafta sonu medyanı (3.934) hafta içinden (1.808) yüksek ama n=7.
   → **Deneme:** güçlü bölümleri üç yuvaya dengeli dağıt, en güçlü altısı hafta sonuna; 24.12'de yeniden karşılaştır.
7. **Yorum hâlâ yok (016: 55, kalan 33 bölüm 0–5).** Genel "sen olsan ne derdin?" çalışmıyor. → Üretim açılınca soru tek kelimeyle cevaplanabilsin:
   "Ehliyeti kaçıncıda aldın? 👇", "Nerede askerlik yaptın? 👇".

**Bu hafta ölçülecek:** (a) 030, 025, 032, 027 araç hikâyeleri ≥ %57 tutuyor mu; (b) 054 (doktor + tanışma) 020'nin paylaşımına yaklaşıyor mu;
(c) aşk/düğün bölümleri (029, 042, 026) %58 ortalamayı koruyor mu; (d) 20:00 yuvası 12 ve 18 ile eşit kalıyor mu.

### Av listesi (Trend Avcısı — üretim yeniden açılırsa)
_Şu an yeni üretim YOK (kullanıcı isteği 12.12). Açılınca Konuşanlar ve polis/memur diyaloğu YOK. Aranan: tek olay + somut tuhaf sonuç:_
- **Araç/ehliyet/yol olayları (040, 035 formülü):** "ehliyet sınavı anısı komik", "araba satarken başıma gelen", "arabayı nereye park ettiğimi unuttum komik"; kaza görüntüsü yok.
- **Askerlik ortak anları (016 formülü):** TikTok @asker.kolisi, @tuzbiberstandup 🎤 "içtima", "nöbet", "komutan"; "acemi birlikte başıma gelen".
- **Mesleğin içinden anlatanlar (069, 020, 047 formülü):** "hostes anısı komik", "hemşire nöbet anısı", "çağrı merkezinde çalışırken", "kuryeyken başıma gelen".
- **Yayıncının kendi başından geçeni anlattığı kesitler (040 formülü):** @swift.hoteltr ve "yayıncı anısını anlatıyor komik"; tepki/oyun kesiti değil, anı.
- **Düğün/nişan aksilikleri (022 formülü):** "düğünde başıma gelen komik", "nişanda rezil oldum", "damat düğüne geç kaldı anısı".
