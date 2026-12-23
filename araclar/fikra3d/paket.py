"""Bölüm klasörünü tamamla: kapak, açıklama, kaynak.md.  python3 paket.py <bölüm...>"""
import os, sys, cv2, cairo, numpy as np
import film
from film import Film, K, text, rrect
from metin import METIN
def sigdir(c, l, en_buyuk, genislik=880):
    """Yazı kutunun içinde kalacak en büyük punto."""
    c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(100)
    return min(en_buyuk, 100 * genislik / c.text_extents(l).x_advance)


def kapak(F, d, m):
    s = F.S[m.get('kapak', 0)]; im = F.kare(int((s['t'] + min(.7 * (s['son'] - s['t']), .9)) * film.FPS), yazi=False).copy(); buf = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]).copy(); sf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(sf); a, b = F.b['kart']; ws = b.split(); y = [b]
    if len(b) > 14 and len(ws) > 1: j = min(range(1, len(ws)), key=lambda j: abs(len(' '.join(ws[:j])) - len(' '.join(ws[j:])))); y = [' '.join(ws[:j]), ' '.join(ws[j:])]
    h = 150 + 96 * len(y); y0 = 1610 - h; rrect(c, 50, y0, 980, h, 48); c.set_source_rgba(1, 1, 1, .97); c.fill_preserve(); c.set_source_rgb(.91, .2, .18); c.set_line_width(12); c.stroke()
    text(c, a, 540, y0 + 92, sigdir(c, a, 66), '#1d1a1c', None)
    for i, l in enumerate(y): text(c, l, 540, y0 + 190 + 94 * i, sigdir(c, l, 88), '#e8332f', None)
    sf.flush(); cv2.imwrite(d + '/kapak.jpg', buf[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 90])
for ad in sys.argv[1:]:
    F = Film(ad); m = METIN[ad]; d = os.path.join(K, 'videolar', ad); os.makedirs(d, exist_ok=True); kapak(F, d, m); hes = F.b.get('hesap', 'sarilarinmehmet')
    open(d + '/aciklama.txt', 'w').write(f"{m['giris']}\n\n{m['ozet']}\n\n{m['soru']}\n\n🎙️ Ses: @{hes}\n\n#fıkra #cizgikesitai #3danimasyon {m['etiket']}\n")
    k = F.b['kart']; url = f"https://www.tiktok.com/@{hes}/video/{F.b['ses']}"
    open(d + '/kaynak.md', 'w').write(f"""# {ad}

| Alan | Bilgi |
|---|---|
| Kaynak | {url} |
| Ses sahibi | @{hes} ({'radyo programı, Radyo Durak Ankara' if hes == 'sarilarinmehmet' else 'kendi telefonuna anlatıyor'}) |
| Kesit | {F.b['kes'][0]:.1f}–{F.b['kes'][-1]:.1f} sn |
| Stand-up | Değil |
| İzin | Ses sahibinden izin alınmadı |
| Kanca yazısı | {k[0]} {k[1]} |
| Açılış tekniği | Kart + ilk cümle doğrudan olay |
| Süre | {F.sure:.0f} sn |

## Üretim
`python3 araclar/fikra3d/film.py {ad}` (sahne tarifi `araclar/fikra3d/bolumler.py`, 3B kareler `araclar/fikra3d/kutuphane.py`).
"""); print(ad, 'paket tamam')
