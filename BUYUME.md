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
_(Büyüme Şefi, 2026-12-13 sabah — veri: 22 yayınlı Reels, @cizgikesitai **520 takipçi** (12.12'de 511, +9). İzin hatası yok, insights tam.
Yeni üretim durdu (12.12), bu dersler şimdilik **stok sırasını** yönlendirir; üretim açılınca Trend Avcısı/Jüri de uygular.
Dünkü 4 bölüm <24 saatlik: erişim büyüyebilir, tutma ve P+K oranı ilk saatlerde belli olur. n=22, 3 paylaşım patlaması: eğilim, kesin yasa değil.)_

| Bölüm | Tür / konu | Süre | Ort. izleme | Tutma | Erişim | P+K / erişim | Yorum | Kanca yazısı | Yayın (İst.) |
|---|---|---|---|---|---|---|---|---|---|
| 016-agaca-selam | halktan askerlik anısı | 54,7 | 32,5 | %59 | **414.181** | **%4,7** | **54** | "…3,5 SAAT AĞACA SELAM" (ASKERDE) | Cmt 13:18 |
| 020-ambulans-kahve | Konuşanlar, meslek/112 | 54,5 | 33,8 | %62 | **43.874** | **%3,3** | 3 | "Acil doktoru ile 112'ci / NASIL SEVGİLİ OLDU?" | Cmt 16:51 |
| 047-cagri-merkezi | Konuşanlar, meslek/çağrı merkezi | 53,4 | 32,0 | %60 | **19.254** | **%3,4** | 3 | "İşini öyle anlattı ki… / MEĞER ÇAĞRI MERKEZİ!" | Cum 12:03 |
| **024-karinca-cezasi** | Konuşanlar, askerlik #2 | **70,9** | 41,2 | **%58** | **13.782** (<24 sa) | %0,56 | 0 | "Askerde aldığı ceza: / 1 HAFTA KARINCA BAKICILIĞI!" | Cmt 15:03 |
| 018-orijinal-egzoz | polis diyaloğu (artık yasak) | 46,4 | 22,7 | %49 | 10.579 | %0,34 | 4 | alıntı | Cmt 20:15 |
| 022-dugunde-tanisma | Konuşanlar, aşk | 48,1 | 28,6 | %59 | 8.244 | %0,53 | 0 | "ADAMIN KENDİ DÜĞÜNÜ!" | Per 18:05 |
| 023-cam-komandosu | Konuşanlar, aşk | 32,5 | 23,0 | **%71** | 7.239 | %0,15 | 0 | "Nereden öğrendi? / KONUŞANLAR'DAN!" | Per 20:02 |
| **064-isik-hizi** | stand-up (TuzBiber), öğretmen | 57,2 | 33,5 | %59 | 5.189 (<24 sa) | **%1,43** | 0 | "Öğrencisi Kenan'a göre… / SES, IŞIKTAN HIZLI!" | Cmt 18:04 |
| 012-kirmizi-oje | Konuşanlar, aile | 51,5 | 31,7 | %62 | 5.238 | %0,17 | 0 | yarım olay | Cum 21:00 |
| 013-bayram-sekeri | Konuşanlar, aile | 33,1 | 18,7 | %56 | 4.283 | %0,28 | 0 | soru | Cum 12:21 |
| 017-aksam-aksam | polis diyaloğu (artık yasak) | 36,7 | 22,5 | %61 | 3.197 | %0,22 | 0 | olay cümlesi | Cmt 15:02 |
| 001-portakalci | stand-up, askerlik | 113,7 | 49,0 | %43 | 2.082 | %1,2 | 0 | olay cümlesi | Per 16:16 |
| 002-evtasima | stand-up | 64,7 | 20,6 | %32 | 1.985 | %0,76 | 0 | soğuk açılış | Per 17:35 |
| **031-adim-askim** | Konuşanlar, telefon/isim | 33,3 | 19,7 | %59 | 1.935 (<24 sa) | %0,26 | 0 | "Adı "Aşkım"… / TELEFONDA SİPARİŞ VEREMİYOR!" | Cmt 12:03 |
| 063-kaybolma-dersi | stand-up (TuzBiber), aile | 41,7 | 20,4 | %49 | 1.735 | %0,52 | 0 | "7 kardeşin en küçüğü… / DAYAK SIRASI HEP ONDA!" | Cum 15:03 |
| 052-kertenkele | Konuşanlar, grupsuz anekdot | 49,1 | 21,4 | %44 | 1.702 | %0 | 0 | "İngilizce sınav sorusu… / KERTENKELE ZIPLAR MI?!" | Cum 18:05 |
| 021-umre-bileti | Konuşanlar, aşk | 50,4 | 21,5 | %43 | 1.621 | %0,12 | 0 | "AMA KIZ YARIN UMREDE!" (finali verdi) | Per 15:03 |
| 019-dovme | Konuşanlar, aşk (25 sn) | 25,7 | 14,5 | %56 | 1.542 | %0,45 | 0 | "…/ DÖVME" | Per 12:03 |
| 044-kopege-hirladi | Konuşanlar, grupsuz anekdot | 50,0 | 17,6 | %35 | 1.485 | %0,27 | 0 | "Köpek saldırınca… / O DA KÖPEĞE HIRLADI!" | Cum 20:05 |
| **050-kampus-ayisi** | Konuşanlar, gece/kampüs anekdotu | 47,5 | 13,0 | **%27** | 1.169 (<24 sa) | %0,09 | 0 | "Gece kampüste… / AYI MI, DOMUZ MU?!" | Cmt 20:04 |
| 003-whatsapp-gruplari | stand-up | 35,7 | 24,2 | %68 | 926 | %1,2 | 0 | soru kartı | Per 21:36 |
| 009-sahte-baba | yayıncı kesiti | 37,4 | 20,9 | %56 | 906 | %0,44 | 0 | olay cümlesi | Cum 15:23 |

1. **Paylaşımı yine MESLEK/KURUM grubu taşıyor.** Patlamalar 016 asker, 020 sağlıkçı, 047 çağrı merkezi (%3,3–4,7); dünkü tek güçlü P+K da
   **064 öğretmen anısı (%1,43, viral üçlü dışındaki en iyi)**. Grupsuz/gruba seslenmeyen 031, 050, 044, 052 hep ≤ %0,3.
   → Stokta ve ileride jüri "Kitle" sorusu: **"Hangi meslek/grup bunu kendi WhatsApp grubuna atar?"** Net grup yoksa Kitle ≤ 6.
2. **Askerlik erişim getiriyor ama paylaşımı otomatik getirmiyor.** 024 (askerlik #2) 13,8 bin erişim, 418 beğeni, %58 tutma (5,4x medyan) ama P+K %0,56.
   016'nın farkı: herkesin yaşadığı ortak an (adını söyleyince komutanın cezası) + "senin komutanın ne derdi?" çağrısı. 024 ise kişiye özel absürt ceza.
   → Askerlik bölümlerinde **"her askerin bildiği an"** (içtima, nöbet, acemi, komutan lafı) seçilir; kanca ve yorum sorusu ortak deneyimi çağırır.
3. **Süre değil konu+kanca tutuyor.** 71 sn'lik 024 %58, 57 sn'lik 064 %59 tuttu; 47 sn'lik 050 %27, 50 sn'lik 044 %35'te kaldı.
   → Sabit kural 9 yumuşatıldı: 40–55 sn ideal, güçlü akış 75 sn'ye kadar kalabilir; zayıf konuyu kısaltmak kurtarmaz, seçme.
4. **"X mi, Y mi?!" ikili soru kancası grupsuzsa en kötü açılış.** 050 "AYI MI, DOMUZ MU?!" %27, 052 "ZIPLAR MI?!" %44: izleyici cevabı umursamıyor.
   En iyi kancalar **[grup/kurum] + [absürt sonuç]** düz cümle (047 "MEĞER ÇAĞRI MERKEZİ!", 024 "1 HAFTA KARINCA BAKICILIĞI!", 064 "SES, IŞIKTAN HIZLI!").
   → Üretim açılınca: ikili seçenek kancası yasak; grubun adı ilk satırda, finali vermeyen absürt sonuç ikinci satırda.
5. **Konuşanlar kesitleri yoruldu, kaynak çeşitliliği şart.** Son 5 Konuşanlar bölümü ort. tutma %45 (024 %58, 031 %59, 052 %44, 044 %35, 050 %27), P+K ort. %0,24;
   TuzBiber stand-up son ikisi %49/%59, P+K %0,5/%1,43. Stokun ~%65'i Konuşanlar.
   → Sıra: Konuşanlar art arda en fazla 2; araya TuzBiber/@standupfalan/@asker.kolisi/@swift.hoteltr. Üretim açılırsa Konuşanlar 5 bölümde en fazla 1.
6. **Saat: 18:00 en iyi, 20:00 en zayıf yuva.** 18:00'de 064 (%1,43) ve 022; 12:00'de 047 patladı, 031 %59 tuttu; 20:00'de 050 %27, 044 %35 (023 tek istisna).
   → En güçlü grup/meslek bölümü 18:00'e, ikincisi 12:00'ye; 20:00'e kısa (≤ 45 sn) ve grubu net bölüm. Hafta sonu öğle-akşam hâlâ en verimli.
7. **Yorum hâlâ tek bölümde (016: 54).** Diğer 21 bölüm 0–4 yorum. → Açıklama sorusu grubu adıyla çağırıp tek cümlelik anı istesin:
   "Kiracıysan ev sahibin sana ne dedi? 👇", "Askerde komutanın en saçma lafı neydi? 👇". Yayın sırası **`stok_sira.txt`'de** (bugün yeniden dizildi).

**Bu hafta ölçülecek:** (a) 070 askerlik (yeni kaynak, Pazar 12:00) 024'ten fazla paylaşım alıyor mu; (b) 071 kiracı (18:00) ve 067/069 meslek stand-up'ları
064'ün %1,4 P+K'sını tekrarlıyor mu; (c) 20:00 yuvası 067/043 gibi güçlü bölümlerle de zayıf kalırsa en zayıf bölümler oraya, güçlüler 12/18'e sabitlenir.

### Av listesi (Trend Avcısı — üretim yeniden açılırsa)
_Şu an yeni üretim YOK (kullanıcı isteği 12.12). Açılınca Konuşanlar ve polis/memur diyaloğu YOK; mutlaka bir MESLEK/GRUP anısı:_
- **Askerlik ortak anları (1. öncelik):** TikTok @asker.kolisi (070 kaynağı; aynı video olmasın), @tuzbiberstandup 🎤 "acemi", "içtima", "nöbet", "komutan";
  arama: "askerlik anısı komutan tiktok", "acemi birlikte başıma gelen", "nöbette başıma gelen komik".
- **Kiracı / ev sahibi / emlakçı:** @standupfalan (071 kaynağı) ve "ev sahibi kira zammı komik", "emlakçı anısı tiktok"; çok geniş, paylaşımcı grup.
- **Öğretmen / öğrenci (064 formülü):** "öğretmen anısı stand-up", "öğretmenim derste başıma gelen", "veli toplantısı komik anı".
- **Sağlıkçı / çağrı merkezi (020/047 formülü):** "hemşire nöbet anısı komik", "acil serviste başıma gelen", "müşteri hizmetleri komik ses kaydı" (bölünmüş ekran; yaralanma görüntüsü yok).
- **Esnaf / garson / kurye / taksici:** "garsonluk anısı komik", "kuryeyken başıma gelen", "taksici anısı komik", "berber müşteri anısı".
