# Stil kütüphanesi (dış depolar)

Kullanıcının gönderdiği video-üretim depoları. Depoya **kopyalanmaz** (çok büyükler ve lisansları farklı);
gerektiğinde `bash araclar/stilleri_indir.sh` ile `/home/claude/repos/` altına indirilir.
Bu hat şu an pycairo motorunu (`araclar/motor.py`) kullanır; aşağıdaki tablo neyin nereden alındığını söyler.

| Depo | Lisans | Ne işe yarar | Bu hatta durumu |
|---|---|---|---|
| [JohnHeibel/ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase) | MIT | p5.js + p5.brush ile el boyaması karikatür; 31 duygu, animasyon ilkeleri | **İlkeleri motora işlendi** (aşağıda). Kendi render'ı GPU'suz ortamda ~5 sn/kare (30 sn'lik video ≈ 1 saat) → doğrudan kullanılmıyor. Clawd karakteri Anthropic'indir, videolarda kullanılmaz. |
| [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | Kod MIT, belgeler CC BY-NC | 99 kodla üretilen film stili | Stil fikirleri için kaynak (sulu boya, gazete, manga paneli…). STYLE.md metinleri ticari olmayan lisanslı: kopyalanmaz, yalnız fikir alınır. |
| [feitangyuan/onetake](https://github.com/feitangyuan/onetake) | PolyForm **Noncommercial** | Kesintisiz kamera hareketiyle tek planlık akış | Hesap para kazanırsa kullanılamaz; yalnız fikir (sahneler arası kamera taşıma). |
| [pyang5166/gbro-collage-broll](https://github.com/pyang5166/gbro-collage-broll) | MIT | Gazete kupürü / kâğıt kolaj animasyonu | Gemini API anahtarı ister; anahtar yok → şimdilik kapalı. |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 | HTML/CSS → motion graphic video | Kanca kartı/kapak animasyonları için aday; Node 22 + Chrome var. |
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | AGPL-3.0 | Ajan tabanlı tam video üretim sistemi (çoğu ücretli sağlayıcı: fal.ai, Veo…) | Fikirler: kapalı-form yay (spring) yumuşatma, 2B IK kollar, "beğendiğin videoyu yapıştır" analizi. Kodu kopyalanmaz (AGPL). |

## Motora işlenenler (2026-12-05, ClaudeAnimationBase + Ink Theater ilkeleri)
- **Boil:** çizgi kalınlığı ve bütün çizim saniyede 12 kez çok hafif titrer (el çizimi hissi) — `toon.boil()`.
- **Nefes / idle:** her karakter, konumuna göre fazı kaymış hafif nefes alır (ikizlenme yok) — `toon.breath()`.
- **Sahne geçişleri:** her sahne değişiminde 0,18 sn iris / fırça silme / hızlı kaydırma, sırayla — `motor.transition()`.
- **Squash & stretch:** açılan yazılar gerilip yerine oturur, sonra hafifçe sallanır — `motor.pop_text()`.
- **Kâğıt dokusu:** 3 gürültü katmanı, saniyede 12 kez dönüşümlü, yumuşak ışık karışımı.
- **Zamanlama kuralı (Timing: model the viewer):** her sahnede tek "okuma"; sebep sonra tepki; önemli anı tut.
