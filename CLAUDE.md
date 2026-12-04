# Karikatür Reels hattı — üretim talimatı

Bu depo @cizgikesitai Instagram hesabının Reels hattıdır. Her zamanlanmış çalışma
**tam olarak 1 yeni bölüm** üretir, `main`'e iter; GitHub Actions onu Instagram'a yükler.
Kullanıcı başında değildir: soru sorma, makul kararı ver, sonucu sonda kısaca yaz.

## 0. Hazırlık
- `pip install --break-system-packages -q faster-whisper yt-dlp pycairo` ; `ffmpeg` var.
- Yazıya dökme modeli: `large-v3` (int8, CPU). İlk indirme birkaç dakika sürer; normaldir.
- Daha önce kullanılan kaynaklar: `grep -h "^| Kaynak" videolar/*/kaynak.md`. **Aynı videoyu iki kez kullanma.**
- Bölüm numarası: `videolar/` altındaki en büyük numara + 1 (`002-...`, `003-...`).

## 1. Trend Avcısı — 5 aday bul
- WebSearch ile Türkçe, komik, **son günlerde** yayılan hikâye anlatımı / yayıncı kesiti ara
  (TikTok bağlantıları, Twitch klipleri). Örnek sorgular: "tiktok komik hikaye anlatan",
  "askerlik anısı tiktok", "twitch türk yayıncı komik an", "sokak röportajı komik cevap".
- Twitch klip listesi: `yt-dlp --flat-playlist "https://www.twitch.tv/<kanal>/clips?filter=clips&range=7d"`.
- Kick'i otomatik tarama; Kick API'sine erişim izinli değil.
- İndir: `yt-dlp -f "b[ext=mp4]/b" -o src.mp4 <url>` (tek, herkese açık URL).

## 2. Viral Jürisi — puanla, eşik 40/60
6 ölçüt × 10 puan: kanca, hikâye akışı, final vuruşu, karikatüre uygunluk, hedef kitle, risk
(yüksek = düşük risk). Süre 25 sn–2 dk. **Reddet:** çocuk içeren, kaza/şiddet, birini aşağılayan,
siyasi/dini kavga, cinsel içerik, ağır küfür yoğunluğu. En yüksek puanlıyı seç; hiçbiri 40'ı
geçmezse bölüm üretme, çalışmayı "uygun aday yok" diye bitir (zorla düşük kaliteli video atma).

## 3. Animatör — videoyu çiz
- `python3 araclar/yaziya_dok.py src.mp4 altyazi.json "<ipucu kelimeler>"`; çıktıyı oku,
  bariz yazım hatalarını `FIX` sözlüğüyle düzelt, küfürleri altyazıda yıldızla.
- `videolar/001-portakalci/animasyon.py` **şablondur**: kopyala, sahneleri bu hikâyeye göre yeniden yaz.
  `araclar/toon.py` içindeki karakter/obje fonksiyonlarını kullan, gerekirse yenilerini ekle.
- Kurallar: 1080x1920, 30 fps, **orijinal ses aynen**, ağız hareketi ses zarfıyla, konuşan karaktere
  göre (`SPK` listesi), kelime kelime karaoke altyazı, telefon konuşmalarında bölünmüş ekran,
  her 5–10 sn'de bir sahne/görsel şaka değişimi. Altyazı Reels arayüzüne denk gelmesin (y ≤ 1650).
- Tam render'dan önce 6–10 ön izleme karesi çiz ve **bak**: üst üste binen yazı, kırpılan yüz,
  boş sahne olmasın. Sonra tam render: `video.mp4`.

## 4. Paketçi
- `kapak_ciz.py` (001 şablon) → `kapak.png` + `kapak.jpg` (`ffmpeg -i kapak.png -q:v 2 kapak.jpg`).
  Büyük, okunur başlık; önemli kısım ortadaki 3:4 alanda.
- `aciklama.txt`: kanca cümlesi + 1 satır özet + yorum sorusu + **"🎙️ Ses: @<orijinal hesap>"** +
  8–12 etiket.
- `kaynak.md`: kaynak URL, sahibi, jüri karnesi tablosu, sahne listesi (001 formatı).
- `ONAYLANDI` dosyası: `Viral Jürisi: <puan>/60 — onaylandı (<tarih>)`.
- `src.mp4`'ü depoya **koyma**.

## 5. Yayıncı
- `git add` + commit (sonuna Co-Authored-By satırı) + `git push origin main`.
- Push sonrası `.github/workflows/yayinla.yml` bölümü Instagram'a yükler ve `yayin.json` yazar.
- Doğrula: `gh api repos/nyristudio/karikatur-reels/actions/runs` ile son çalışmanın `success`
  olduğunu kontrol et (GH_TOKEN geçersizse `env -u GH_TOKEN gh api ...`). Başarısızsa log'u oku
  (`.../actions/jobs/<id>/logs`), düzeltilebiliyorsa düzelt.
