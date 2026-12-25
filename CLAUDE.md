# Karikatür Reels hattı — üretim talimatı

Bu depo @cizgikesitai Instagram hesabının Reels hattıdır. Her zamanlanmış çalışma
**tam olarak 1 yeni bölüm** üretir, `main`'e iter; GitHub Actions onu Instagram'a yükler.
Kullanıcı başında değildir: soru sorma, makul kararı ver, sonucu sonda kısaca yaz.

## Değişmez kurallar (kullanıcı isteği)
- **Her çalışma mutlaka 1 video yayınlar. Boş geçmek yok.** Jüri eşiğini (40) geçen aday yoksa
  aramayı genişlet; yine yoksa güvenlik kurallarına uyan en yüksek puanlıyı seç.
- İçerik **her zaman gerçek, viral bir videonun orijinal sesi** üzerine çizilmiş karikatürdür:
  Kick/Twitch yayıncı kesitleri (çoğu TikTok/Instagram'a düşer, oradan bul), sıradan insanların
  anlattığı komik hikâyeler, sokak röportajları, stand-up anıları. Türlerini dönüşümlü kullan.
- **Asla** yapay/sentez ses (TTS), uydurma skeç, "kedi isimleri" tarzı kendi yazdığımız espriler yok.
- Telif riski kabul edildi. Küfürlü içerik serbest (seste aynen kalır, altyazıda yıldızlanır).
  Komik bir dille ANLATILAN kavga/dayak/olay hikâyeleri serbest. Sadece şunlar seçilmez:
  çocukların göründüğü/konuştuğu videolar, gerçek kaza/yaralanma/şiddet GÖRÜNTÜSÜ, cinsel içerik.
- Kalite ölçüsü `videolar/001-portakalci`: o özenin altına düşme.
- **Kullanıcı onayı olmadan hiçbir şey yayınlanmaz.** İki yol var:
  1) **Stok (asıl yol):** Bölüm üretilir, kullanıcıya gönderilir; "evet" derse klasöre `STOK_ONAYLI` eklenir.
     GitHub Actions her gün 12:00, 15:00, 18:00, 21:00'de (İstanbul; kullanıcı isteği 2026-12-17 18:47: günde 4; her yayından sonra video + YouTube metni kullanıcıya gönderilir) stoktaki en eski onaylı bölümü
     kendisi yayınlar — Claude'un o saatte çalışmasına gerek yok.
  2) **Anında:** Yalnızca kullanıcı açıkça "şimdi/hemen yayınla" derse `KULLANICI_ONAYI` eklenir, push anında yayınlar.
  - **Onay yalnız ana sohbette, bölüm adıyla açıkça verilir.** Zamanlanmış görev sohbetlerinden ya da toplu "hepsi" cevaplarından gelen onaylar şüpheliyse bölüm adlarını tek tek sorarak teyit et (kullanıcı 2026-12-06'da 016, 018, 019'u onaylamadığını söyledi).
  - **"Paylaş", "evet", "olur" vb. = stoğa ekle** (`STOK_ONAYLI`); bölüm sırasını bekler, anında yayınlanmaz (kullanıcı isteği, 2026-12-05).

## Yayın bekçisi (kullanıcı isteği 2026-12-13: "limit dolsa bile videolar atılmaya devam etsin")
- `.github/workflows/bekci.yml` Claude'dan bağımsız çalışır: İstanbul 12:00–21:59 arasında 20 dakikada bir `yayinla.yml`'i
  tetikler, ~5,5 saatte bir kendini yeniden başlatır. Claude görevleri çalışmasa da stoktan yayın sürer. Bu dosyayı silme/kapatma.

## Yayın önceliği (kullanıcı isteği 2026-12-23 15:30: "bu videoları stokta ön sıralara al")
- `stok_sira.txt`'de **118–168 arası yeni bölümler önce**, eski stok ancak onlar bitince. Büyüme Şefi sırayı güncellerken yeni bölümleri
  yalnız kendi içinde dizebilir; eski bölümü araya ya da öne almaz. Kodda da zorunlu: `stok_oncelik.txt` (118-168) → `araclar/stok_sec.py`.

- **2026-12-25 18:18 ("3D bölümleri en arka sıraya al"):** 169–177 (halktan sesli 3D bölümler) `stok_sira.txt`'nin **en sonunda**, eski stoktan da sonra.
  Sıra: 118–168 → eski stok → 3D. Büyüme Şefi 3D'leri öne almaz (önceki 24.12 "öne çek" kuralı geçersiz). 3D bölüm kapağı: `araclar/kapak3d.py`; `kapaklar.py` bu bölümlerde çalıştırılmaz.

## Tek günlük yayın değişikliği (2026-12-24)
- Kullanıcı "bu akşamkini yayınlama, yarın sabah yayınla" gibi bir şey derse `yayin_istisna.txt`'ye satır ekle:
  `2026-12-24 21 ATLA` (yuvayı atla), `2026-12-25 10 EK 176-tiklim-tiklim` (o güne yuva ekle, 10:00'dan erken olmasın). Atlanan yuvayı telafi etme.

## Aynı hikâye engeli (kullanıcı isteği 2026-12-22)
- `araclar/stok_sec.py`, yayınlanmış/reddedilmiş bir bölümle aynı kaynak ID'sini ya da neredeyse aynı kanca yazısını taşıyan
  stok bölümünü atlar (027 = 015 tekrarı yaşandı). Bilerek yeniden yayın için klasöre `TEKRAR_IZNI` koy. Kaldırma.
- Konuşanlar bölümleri stokta kalır (kullanıcı 22.12: "Konuşanlar bölümlerini çıkartma").

## Hikâye (kullanıcı isteği 2026-12-17)
- **Otomatik hikâye paylaşımı KAPALI** (`araclar/instagram_yukle.py` → `HIKAYE_OTOMATIK = False`). Kullanıcı hikâyeyi
  Instagram'dan elle atar (Reels > paylaş > Hikâyene ekle) ki izleyici dokunup Reels'e gidebilsin. Açma.

## Yeni çizim kiti (2026-12-23, "Stokları güncelle +50 video")
- 118–168 arası bölümler `araclar/yeni_kit.py` ile çizildi: bölüm başına tek `animasyon.py`, sahneler `S(sn, mekân, kişiler, …)` satırları.
  Bölüm klasöründe: `python3 animasyon.py on` (ön izleme sayfası, /tmp/on_<bölüm>.jpg), `yazi` (altyazı dökümü),
  `paket` (video + kapak + kaynak.md + aciklama.txt + ONAYLANDI), `kapak` (yalnız kapak ve metinler).
  `kes='oto'` uzun susmaları kısaltır; sahne ve düzeltme saniyeleri hep ORİJİNAL videoya göre yazılır.
- Yeni bölüm yaparken bu kiti kullan; numara vermeden önce `git pull` yap (başka sohbet de bölüm ekleyebiliyor).

## Kapaklar (kullanıcı isteği 2026-12-23: "hepsine kendiyle alakalı güzel bir kapak")
- Her bölümün `kapak.jpg`'si videodan kare DEĞİL, hikâyesine özel çizilmiş afiştir ve Reels'e kapak olarak gider (`cover_url`).
- Tanımlar `araclar/kapak_liste.py` (tek satır: üst yazı, "başlık|*vurgulu satır*", kişiler, eşya); çizim: `python3 araclar/kapaklar.py 158`
  (`DENE=1` → /tmp/kp'ye deneme). Yazı tipi: `araclar/fontlar/LuckiestGuy-Regular.ttf` → `~/.fonts`'a kopyala, `fc-cache -f`.
- `animasyon.py paket/kapak` komutu eski usul kapak yazar; ardından mutlaka `kapaklar.py <no>` çalıştır. Yeni bölüme satır eklemeden stoğa alma.
- Instagram'da görünen son kapak: `istatistik/son_kapak.jpg` (saatte bir güncellenir).

## YouTube Shorts (kullanıcı isteği, 2026-12-05)
- Videolar YouTube'a **kullanıcı tarafından elle** yüklenir (API yüklemeleri denetimsiz projede gizliye kilitlenir).
- Instagram'a çıkan her bölüm için `python3 araclar/youtube_metni.py videolar/<bölüm>` → `youtube.txt`; sonra
  `video.mp4`'ü SendUserFile ile gönder ve `youtube.txt` içeriğini (başlık / açıklama / etiketler) mesajda kopyalanabilir ver.
  Gönderince klasöre `YOUTUBE_GONDERILDI` dosyası ekle + push. Yayınlanmış ama bu dosyası olmayan bölümleri de gönder.

## Kaynak tercihi — KESİN (kullanıcı isteği 2026-12-18 13:13)
- **Stand-up gösterilerinden ARTIK HİÇ kaynak alma** (085-088 stand-up bölümleri "çok kötü" bulunup reddedildi).
- Yalnız **gerçek insanların kendi başından geçen, viral olmuş hikâyeleri** (halktan kişiler, yayıncıların kendi anıları).
- Konu önceliği (kullanıcı isteği 18.12): akrabalarla ilgili kötü/komik anılar; erkeklerin hareketleri; arada kadınların hareketleri.
- **Örnek tarz (kullanıcı isteği 18.12 15:29, "bu tarzda hikâyeler olsun"):** @viralmasallar'ın park cezası reeli (090) ve
  @erzurumairlines'ın İşCep reeli (089): halktan birinin birinci ağızdan, kısa, absürt sonlu gerçek olayı. Kaynakları **tek hesaptan değil,
  farklı farklı (ünlü olmayan da olabilir) kişilerden** seç; ölçü izlenme ve komik son.
- **Kullanıcı isteği 18.12 15:40:** Ana sohbette bu tarzda üretilen bölümler için tek tek onay sorma: üretince kullanıcıya
  gönder ve doğrudan `STOK_ONAYLI` ekle ("Stoğa al, şey yapmana gerek yok"). Sıra her gün Büyüme Şefi'nin güncel veriye göre
  dizdiği `stok_sira.txt` ile; günde 4 yayın ve bekçi (limit dolsa da yayın) aynen kalır.

## Kaynak tercihi — VERİ (2026-12-17)
- Kendi istatistiğimiz: Konuşanlar n=17 medyan ~3,2 bin; stand-up n=10 medyan ~2,5 bin; **ham, birinci ağızdan gerçek anılar**
  çok daha iyi (016 halktan gencin askerlik anısı 634 bin, P+K %4,7; 040 yayıncı Elraen'in kendi anısı 22 bin).
- Bu yüzden öncelik: yayıncıların/ünlülerin/halktan kişilerin **kendi başından geçen** komik olaylar
  (TikTok @swift.hoteltr derlemeleri: Htalks, Rraenee, Elraen, Güngör Cebeci anıları; hesap medyanı ~85 bin, 3x üstü olanları seç).
- Konuşanlar ara sıra olabilir ama sürekli değil (kullanıcı: "sürekli konuşanlar olmasın").
- Çizim tarzı: eski usul (pycairo motor) + **vektör tarzı** (gün batımı/sinematik düz vektör; örnek /videolar içindeki *-v bölümleri).

## Kaynak tercihi (kullanıcı isteği, 2026-12-10)
- **Konuşanlar kesiti artık hiç kullanma** (kullanıcı isteği 2026-12-10 20:03). Kaynak: stand-up gösterilerinden hikâye/anı bölümleri
  (ör. TikTok @tuzbiberstandup "🎤" klipleri; gerçek kişiyi hedef alan, siyasi ya da cinsel bölümler hariç) ve halktan
  insanların anlattığı komik hikâyeler (askerlik anısı, telefon kaydı/konuşması, başından geçen olay).
- **Polis/memur ile vatandaş tartışması kullanma.**
- Kullanıcı link gönderirse önce onları işle.

## Büyüme Kitabı
Bu dosyadan sonra **`BUYUME.md`'yi oku**: kanca girişi, sessizlik kesme, ilerleme çubuğu, döngü sonu,
kapak ve açıklama kuralları ile "Güncel dersler" her bölümde **zorunludur**. `kaynak.md`'ye
kullandığın kanca yazısını ve açılış tekniğini yaz (Büyüme Şefi karşılaştırır).
Son durum: `istatistik/ozet.md`.

## 0. Hazırlık
- `pip install --break-system-packages -q faster-whisper yt-dlp pycairo` ; `ffmpeg` var.
- Yazıya dökme modeli: `large-v3` (int8, CPU). İlk indirme birkaç dakika sürer; normaldir.
- Daha önce kullanılan kaynaklar: `grep -h "^| Kaynak" videolar/*/kaynak.md`. **Aynı videoyu iki kez kullanma.** Aynı HİKÂYE farklı kesit/ID ile de gelebilir: `grep -h "Kanca yazısı" videolar/*/kaynak.md` ile eski kancaları oku, aynı olayı (ör. 020↔045 112'ci-doktor, 014↔049 kahvaltı baskını) tekrar yapma.
- Bölüm numarası: `videolar/` altındaki en büyük numara + 1 (`002-...`, `003-...`).

## 1. Trend Avcısı — 5 aday bul
- WebSearch ile Türkçe, komik, **son günlerde** yayılan hikâye anlatımı / yayıncı kesiti ara
  (TikTok bağlantıları, Twitch klipleri). Örnek sorgular: "tiktok komik hikaye anlatan",
  "askerlik anısı tiktok", "twitch türk yayıncı komik an", "sokak röportajı komik cevap".
- Twitch klip listesi: `yt-dlp --flat-playlist "https://www.twitch.tv/<kanal>/clips?filter=clips&range=7d"`.
- Kick'i otomatik tarama; Kick API'sine erişim izinli değil.
- İndir: `yt-dlp -f "b[ext=mp4]/b" -o src.mp4 <url>` (tek, herkese açık URL).
  Instagram linki girişsiz inmezse aynı içeriğin TikTok/YouTube Shorts kopyasını ara.

## 2. Viral Jürisi — puanla, eşik 40/60
6 ölçüt × 10 puan: kanca, hikâye akışı, final vuruşu, karikatüre uygunluk, hedef kitle, risk
(yüksek = düşük risk). Süre 25 sn–2 dk. **Reddet yalnızca:** çocuk içeren, gerçek kaza/yaralanma/şiddet
görüntüsü, cinsel içerik. Küfür ve anlatılan kavga hikâyeleri reddedilmez. En yüksek puanlıyı seç; 40'ı geçen yoksa
aramayı genişlet, yine yoksa reddedilmeyen en iyi adayla devam et (boş geçmek yasak).

## 3. Animatör — videoyu çiz
- `python3 araclar/yaziya_dok.py src.mp4 altyazi.json "<ipucu kelimeler>"`; çıktıyı oku,
  bariz yazım hatalarını `FIX` sözlüğüyle düzelt, küfürleri altyazıda yıldızla.
- `videolar/001-portakalci/animasyon.py` **şablondur**: kopyala, sahneleri bu hikâyeye göre yeniden yaz.
  `araclar/toon.py` içindeki karakter/obje fonksiyonlarını kullan, gerekirse yenilerini ekle.
- Kurallar: 1080x1920, 30 fps, **orijinal ses aynen**, ağız hareketi ses zarfıyla, konuşan karaktere
  göre (`SPK` listesi), kelime kelime karaoke altyazı, telefon konuşmalarında bölünmüş ekran,
  her 5–10 sn'de bir sahne/görsel şaka değişimi. Altyazı Reels arayüzüne denk gelmesin (y ≤ 1650).
- Motor artık boil, nefes, sahne geçişi, squash&stretch ve kâğıt dokusunu kendisi ekler (`stiller/STILLER.md`).
  Kullanıcının verdiği stil depoları orada listelenir; her bölümde zamanlamayı izleyiciye göre kur (tek okuma, sebep→tepki).
- Tam render'dan önce 6–10 ön izleme karesi çiz ve **bak**: üst üste binen yazı, kırpılan yüz,
  boş sahne olmasın. Sonra tam render: `video.mp4`.

## 4. Paketçi
- `kapak_ciz.py` (001 şablon) → `kapak.png` + `kapak.jpg` (`ffmpeg -i kapak.png -q:v 2 kapak.jpg`).
  Büyük, okunur başlık; önemli kısım ortadaki 3:4 alanda.
- `aciklama.txt`: kanca cümlesi + 1 satır özet + yorum sorusu + **"🎙️ Ses: @<orijinal hesap>"** +
  3–5 konu etiketi (`#cizgikesitai` dahil; genel #keşfet/#reels yok, Instagram 5'ten fazlasını saymıyor).
  Sonra `python3 araclar/aciklama_kontrol.py videolar/<bölüm>` çalıştır: akışta görünen ilk 125 karakteri gösterir,
  sonuç HAZIR ya da BAK olmalı (DÜZELT ise düzelt). Yükleyici de son güvence olarak fazla etiketi, görünmez
  karakterleri ve em dash'i Instagram'a göndermeden temizler.
- `kaynak.md`: kaynak URL, sahibi, jüri karnesi tablosu, sahne listesi (001 formatı).
- `hikaye.mp4`: videonun ilk ≤58 sn'si, üstte kırmızı "Tamamı profilde ▶" bandıyla
  (001'deki ffmpeg drawbox+drawtext komutu; font DejaVuSans-Bold). Yayıncı bunu hikâyeye atar.
- `ONAYLANDI` dosyası: `Viral Jürisi: <puan>/60 — onaylandı (<tarih>)`.
- `src.mp4`'ü depoya **koyma**.

## 5. Onay ve Yayıncı
- **Zamanlanmış görevler yeni bölüm ÜRETMEZ** (kullanıcı isteği 2026-12-12); yalnız stoktan yayın + YouTube metni.
  Üretim yalnız ana sohbette, kullanıcı istediğinde yapılır (2026-12-17: "30 video hazırla, stoğa koy" → 20 eski usul + 10 vektör tarzı).
- **Stok kontrolü (eski kural, şu an devre dışı):** yayınlanmamış `STOK_ONAYLI` bölüm sayısı ≥ 40 ise (kullanıcı isteği 2026-12-10: stokta 40 bekleyen video olsun) yeni bölüm
  üretme; kısa bir not yazıp bitir (kullanım limitini koru). Değilse 1 bölüm üret, kullanıcıya gönder,
  "Stoğa ekleyeyim mi?" diye sor; "evet" → `STOK_ONAYLI` ekle + push (bu push yayın YAPMAZ).
- **Eski zamanlama (yalnız stok boşsa ve kullanıcı anında yayın isterse):** Yayın saatleri (İstanbul): 12:00, 15:00, 18:00, 21:00 (günde 4 bölüm).
  Bu çalışmanın yayın saati, başladığı andan (`TZ=Europe/Istanbul date`) sonraki ilk
  yayın saatidir (~60 dk sonra). Video **yayın saatinden en geç 15 dk önce** kullanıcıya gitmiş olmalı.
- **Önce onaysız kaydet:** bölüm klasörünü `KULLANICI_ONAYI` OLMADAN commit + push et (bu push yayın yapmaz).
- **Kullanıcıya gönder:** `SendUserFile` ile `video.mp4` ve `kapak.jpg`'yi `status: "proactive"` olarak gönder
  (PushNotification aracı varsa onu da kullan). Mesajda: bölüm adı, kaynak, jüri puanı, açıklama metni,
  yayın saati ve "Yayınlayayım mı? (evet / hayır / şunu değiştir)" sorusu.
- **Cevabı bekle.** "Evet" → yayın saatine kadar `sleep` ile bekle (saat geçtiyse hemen), sonra
  `KULLANICI_ONAYI` dosyasını (`Kullanıcı onayı: <tarih saat>`) ekle, commit + push → Actions yükler.
  "Şunu değiştir" → düzelt, yeniden gönder, tekrar sor. "Hayır" → `REDDEDILDI` dosyası ekle, push et, yayınlama.
  Cevap gelmezse **asla kendi kendine yayınlama**; bölüm onay bekler halde kalır (kullanıcı sonra
  ana sohbette "00X'i yayınla" diyebilir).
- Commit mesajlarının sonuna Co-Authored-By satırı ekle; `git push origin main`.
- Push sonrası `.github/workflows/yayinla.yml` bölümü Instagram'a yükler ve `yayin.json` yazar.
- Doğrula: `gh api repos/nyristudio/karikatur-reels/actions/runs` ile son çalışmanın `success`
  olduğunu ve log'da "yayınlandı" satırını kontrol et (GH_TOKEN geçersizse `env -u GH_TOKEN gh api ...`). Başarısızsa log'u oku
  (`.../actions/jobs/<id>/logs`), düzeltilebiliyorsa düzelt.
