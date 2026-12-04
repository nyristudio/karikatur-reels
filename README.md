# Karikatür Reels 🎨

Viral hikâye ve yayıncı kesitlerini **orijinal sesiyle** karikatüre çeviren Reels hattı.
Her bölüm `videolar/` altında kendi klasöründe durur:

```
videolar/001-portakalci/
├── video.mp4        → yüklenecek Reels (1080x1920, altyazılı)
├── kapak.png        → Reels kapak fotoğrafı (önemli kısım ortadaki 3:4 alanda)
├── aciklama.txt     → videonun altına yazılacak metin + etiketler
├── kaynak.md        → kaynak bağlantı, viral jüri karnesi, sahne planı
├── altyazi.json     → kelime zamanlı yazı dökümü
├── animasyon.py     → videoyu çizen kod
└── kapak_ciz.py     → kapağı çizen kod
```

## Ekip (5 NPC)

| # | NPC | Görevi | Çıktısı |
|---|---|---|---|
| 1 | **Trend Avcısı** | TikTok, Twitch ve gönderilen Instagram bağlantılarından son günlerin komik hikâye/kesitlerini bulur, 5 aday çıkarır | aday listesi |
| 2 | **Viral Jürisi** | Her adayı 6 ölçütte 10 üzerinden puanlar (kanca, hikâye, final, karikatüre uygunluk, kitle, risk). **40/60 altı reddedilir** | `kaynak.md` karnesi |
| 3 | **Animatör** | Sesi yazıya döker (`araclar/yaziya_dok.py`), sahneleri planlar, karakterleri çizer, ağızları sese oynatır, kelime kelime altyazı basar | `video.mp4` |
| 4 | **Paketçi** | Kapak fotoğrafını çizer, açıklama + etiketleri yazar, kaynağı belirtir | `kapak.png`, `aciklama.txt` |
| 0 | **Büyüme Şefi** (baş) | Her sabah `istatistik/ozet.md`'yi inceler, neyin tuttuğunu bulur, `BUYUME.md`'deki dersleri günceller; diğer NPC'ler her videoda bu kitaba uyar | `BUYUME.md` |
| 5 | **Yayıncı** | Hepsini Instagram'a Reels olarak yükler (`araclar/instagram_yukle.py`) | `yayin.json` |

### Viral Jürisi ölçütleri
1. **İlk 3 saniyede kanca** — kaydırmayı durduruyor mu?
2. **Hikâye akışı** — kurulum, gerilim, dönüş var mı?
3. **Final vuruşu** — son cümle güldürüyor mu?
4. **Karikatüre uygunluk** — çizince daha komik olacak görsel anlar var mı?
5. **Hedef kitle** — Türkiye'de geniş kitleye hitap ediyor mu?
6. **Risk** — küfür yoğunluğu, ticari kayıt mı, birini aşağılıyor mu? (yüksek puan = düşük risk)

### Kurallar
- Süre: 30 sn – 2 dk arası tercih.
- Küfür seste kalır, altyazıda yıldızlanır.
- Açıklamada orijinal ses sahibi her zaman etiketlenir.
- Çocuklar, kaza/şiddet, birini küçük düşüren içerik seçilmez.

## Instagram'a otomatik yükleme
`.github/workflows/yayinla.yml` her yeni bölüm depoya geldiğinde çalışır:
`ONAYLANDI` dosyası olan ve `yayin.json`'u olmayan bölümü (her seferinde en fazla 1 tane)
`araclar/instagram_yukle.py` ile Reels olarak yayınlar, sonra linki `yayin.json`'a yazar.

- Erişim anahtarı **depoya yazılmaz**: Settings → Secrets and variables → Actions → `IG_ACCESS_TOKEN`.
- Birleşik girişten alınan system-user anahtarının süresi dolmaz. Instagram hesabı: @cizgikesitai (17841479805162580).
- Elle tetiklemek için: Actions → "Instagram'a yayınla" → Run workflow.
