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
9. **Süre:** 45–57 sn ideal (veri 18.12: < 40 sn bölümlerin medyan erişimi ~1,6 bin, 45–75 sn olanlarınki ~5,4 bin; patlayanlar 53–57 sn, %59–62 tutma). 40 sn altına ancak hikâye gerçekten bitiyorsa in. **Güncelleme 01.01 (yeni kit n=28):** ≤ 40 sn %55 tutma, 40–58 sn %42, > 58 sn %32. Hedef 30–50 sn ve kancada **yer/kimlik/rol terse dönüşü** (121, 122, 137, 118, 129, 131: %62–70); kısalık ya da rakam tek başına yetmiyor (139 30 sn %41, 138 "20 KAT" 29 sn %40). **Güncelleme 02.01 (n=32):** > 58 sn n=4 medyan %37 (143 61 sn %38); 60 sn'yi geçen hikâyeyi en güçlü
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
_(Büyüme Şefi, 2027-01-02 sabah — veri: 98 ölçülen Reels (silinmiş 178 hariç), @cizgikesitai **666 takipçi** (01.01'de 662, +4). İzin hatası yok, insights tam.
Tutma = ort. izleme / video süresi. Yeni üretim zamanlanmış görevlerde kapalı; dersler **stok sırasını** ve ana sohbetteki üretimi yönlendirir.
Yeni kit n=32: **eğilim, kesin yasa değil**. 01.01 bölümleri 9–18 saatlik.)_

**1 Ocak'ın bölümleri (Cuma, yılbaşı tatili):**

| Bölüm | Kaynak / kanca | Süre | Tutma | Erişim | P+K / erişim | Yayın (İst.) |
|---|---|---|---|---|---|---|
| 144-sivasa-taksi | @o.anlatiyor, "Taksiciye kızgınlıkla "Sivas" dedi… BOLU'DA UYANDI!" | 72 | %50 | 2.730 | %0,11 | 12:04 |
| 143-mesir-galasi | @komeditcom, "Londra'daki galaya gidecekti… KENDİNİ MESİR ŞENLİĞİNDE BULDU!" | 61 | %38 | 1.379 | %0,07 | 15:03 |
| 123-ablam-galada | @o.anlatiyor, "Ablamı hayran olduğu ünlüyle tanıştırdım… SONRA BANA DÖNDÜ!" | 43 | %44 | 1.676 | %0,06 | 18:07 |
| 150-sakal-kesme | @midoburak, "Askerlik için sakalını kesti… AYNADAKİ KİM?!" | 48 | %25 | 1.279 | %0,16 | 21:03 |

1. **Kazanan kalıp aynı: düz cümleyle "beklenti tersine döndü".** 131 (%68, 14,2 bin erişime çıktı, hesabın 9. en iyisi) ve 129 (%62) gibi; 144 72 sn olmasına rağmen %50 tuttu.
   Ama **soru biten kanca çöktü:** 150 "AYNADAKİ KİM?!" %25 (yeni kitin en kötüsü). Sabit kural 2 doğrulandı. → Kanca [sıradan niyet] … [tam tersi, DÜZ cümle, büyük harf]; "?!", "NE GELDİ?", "BAK!" ile bitirme.
   Stokta soru kancalı bölümler (154, 160, 133) 15:00/18:00'e kondu.
2. **60 sn üstü artık kural: kırp.** Yeni kit > 58 sn n=4 medyan **%37 / 1,3 bin**; 40–58 sn n=17 %42 / 1,6 bin; ≤ 40 sn n=11 **%55 / 2,2 bin**. 143 (61 sn, aynı yer çelişkisi kalıbı) %38'de kaldı.
   **Sorun büyüdü:** kalan 19 yeni kit bölümünden 17'si > 60 sn, 12'si > 95 sn. → Ana sohbet açılırsa ilk iş bu 17 bölümü `kes='oto'` + en güçlü 30–50 sn'ye kırpmak; öncelik 164, 162, 161, 166 (en net ters köşeler).
3. **Tutma erişimi açıyor, eşik ~%57:** ≥ %57 medyan erişim **8,9 bin** (n=24), %50–57 2,2 bin (n=15), < %50 1,6 bin (n=59). Kanca ve ilk 3 sn'nin tek görevi tutmayı %57'ye taşımak.
4. **Yuvalar yine değişti: 12:00 en iyi, 15:00 en zayıf.** Yeni kit 12:00 n=8 **%49 / 2,2 bin**, 21:00 n=9 %47 / 1,4 bin, 18:00 %42 / 1,7 bin, 15:00 %41 / 1,5 bin. Tüm hesap 12:00 %49 / 2,4 bin.
   Hafta sonu n=30 %50 / 3,5 bin, hafta içi n=68 %45 / 1,7 bin. Yılbaşı tatili (01.01) hafta sonu gibi gitmedi (medyan ~1,5 bin). → En güçlü düz ters köşe 12:00'ye (hafta sonu önce), ikincisi 21:00'e.
5. **Kaynak hesabı da sinyal:** yeni kitte @swift.hoteltr n=5 %52, @o.anlatiyor n=9 %47, @komeditcom n=7 **%38**, @midoburak n=2 %27. Kalan stokta 7 swift bölümü var → iyi yuvalara onlar.
   Üretim açılırsa @komeditcom'dan yalnız 131 gibi net ters köşe alınır.
6. **Paylaşım yeni kitte hâlâ yok:** 32 yeni kit bölümünün hiçbiri P+K %0,5'i geçmedi. Paylaşılanlar halktan eş/aile hâli (113 %2,2) ve meslek/hizmet hattı içi (047 %3,7, 069 %4,0, 020 %3,1).
   → Üretim açılırsa her 3 bölümden biri halktan meslek/aile anısı; açıklamada etiketleten soru ("Bunu o arkadaşına gönder 😅").
7. **Takipçi yavaş ama artıyor (662 → 666).** Stok: 64 onaylı (19 yeni kit + 42 eski + 3 3D) → günde 4 ile ~17.01'e kadar. Sıra 118–168 → eski stok → 3D (kullanıcı kuralları 23.12 ve 25.12); eski stok ve 3D sırası değişmedi.

**Bu hafta ölçülecek:** (a) 164 (120 sn, Pazar 12:00) ve 162/161 uzun ama net ters köşe %45'i geçiyor mu (geçmezse ana sohbette kırpma önerisi zorunlu);
(b) hafta sonu 02–03.01 erişimi ≥ 3 bin mi; (c) 12:00 yuvası (125, 164, 161, 166, 165) %49 medyanını tutuyor mu; (d) soru kancalı 133/154/160 %35'in altına düşerse kural 2 "soru kancası yasak" olur.

### Av listesi (Trend Avcısı — üretim ana sohbette açılırsa)
_Kural (CLAUDE.md 18.12): stand-up YOK, Konuşanlar sürekli değil, polis/memur tartışması YOK; halktan kişinin birinci ağızdan, kısa, absürt sonlu gerçek anısı; kaynaklar farklı hesaplardan. Hedef 30–45 sn, giriş ≤ 3 sn. **Seçim testi:** anının özeti "X yapacaktı… ama kendini Y yerde / Y kişi olarak buldu" diye tek, çizilebilir yer/kimlik çelişkisine iniyor mu ve 45 sn içinde bitiyor mu? İnmiyorsa alma. Ünlü/set anısı en fazla 3 bölümde 1. 3D tarzı yok:_
- **Yanlış yere/yanlış kişiye düşen anılar (118, 121, 122, 137: %59–70):** "yanlış otobüse bindim", "yanlış düğüne gittim", "başka eve girdim", "otelde beni karısının kocası sanmadılar", "yanlış kişiyi aradım"; TikTok ve @swift.hoteltr derlemeleri.
- **Yılbaşı/bayram sonrası akraba rezaletleri (kullanıcı önceliği; 066 23 bin erişim):** "yılbaşında akrabalar", "yılbaşı hediyesi rezalet", "kaynanam başıma gelen", "eniştem"; 1–10 Ocak arası taze içerik, ≤ 45 sn kesitler.
- **"Her erkek böyle" eş/aile hâli (113, 1.168 paylaşım):** "kocam hasta olunca", "erkekler markette", "karım alışverişe çıkınca"; etiketlenebilir ev içi anılar.
- **Mesleğin içinden + hizmet hattı (047, 069, 020: P+K %3–4):** "kuryeyken başıma gelen", "garsonken müşteri", "hemşire nöbet anısı", "kabin memuru anısı", "resepsiyonist anısı"; polis/memur hariç.
- **"Suçlu ben çıktım" / rol terse dönen ev-iş anıları (129 %62, 131 %69; 136 gurbet-yemek %37 düştü):** "zarar veren o ama özür dileyen ben oldum", "şikâyet ettim, ceza bana kesildi", "yardım edeyim dedim, kovuldum", "kayınpederime iyilik yaptım başıma iş açıldı"; TikTok ve @swift.hoteltr derlemeleri, ≤ 50 sn.
