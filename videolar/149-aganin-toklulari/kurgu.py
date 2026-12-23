"""149 — 3B kareler + kanca kartı + karaoke altyazı + kesilmiş özgün ses → video.mp4 ;  `kurgu.py on <kare...>` ön izleme."""
import os, sys, subprocess, numpy as np, cv2, cairo
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B); sys.path.insert(0, os.path.join(B, '..', '..', 'araclar'))
import toon
from toon import text, rrect, karaoke, caption_chunks, back_out
from zaman import *
W, H = 1080, 1920; K3 = '/tmp/k149/'
# (kaynak sn) elle düzeltilmiş kelimeler
WD = [(1.0, 1.76, 'Bir'), (1.76, 2.1, 'köy'), (2.1, 2.58, 'sahibi'), (2.58, 4.2, 'köylüsüne'),
 (4.4, 5.1, 'yüz'), (5.1, 5.38, 'tane'), (5.38, 5.9, 'toklu'), (5.9, 6.98, 'koyun'), (6.98, 7.24, 'alıp'), (7.24, 7.62, 'veriyor.'), (9.8, 10.36, 'Bir'), (10.36, 10.98, 'zaman'), (10.98, 11.36, 'sonra'), (11.36, 12.1, 'köylü'), (12.1, 12.52, 'bir'), (12.52, 12.82, 'kova'), (12.82, 13.2, 'yoğurt'), (13.2, 14.08, 'alıyor,'), (14.12, 14.34, 'geliyor'), (14.34, 15.5, 'ağanın'), (15.5, 15.92, 'yanına.'), (17.85, 18.44, 'Ağa'), (18.44, 18.66, 'daha'), (18.66, 19.2, 'merhaba'), (19.2, 19.7, 'demeden'), (19.7, 19.98, 'diyor:'), (20.02, 20.18, '"Bizim'), (20.18, 20.78, 'toklular'), (20.78, 21.12, 'nasıl?"'), (22.3, 22.94, 'Diyor:'), (23.14, 24.0, '"Sorma."'), (24.2, 24.96, '"Hayırdır?"'), (25.08, 25.68, 'Diyor:'), (25.7, 26.14, '"Kayadan'), (26.14, 26.54, 'uçtu'), (26.54, 26.76, 'baş'), (26.76, 27.3, 'toklu,'), (27.44, 28.68, 'peşinden'), (28.68, 29.0, 'gitti'), (29.0, 29.4, 'beş'), (29.4, 29.9, 'toklu.'), (32.0, 32.52, 'Diyor,'), (32.58, 33.22, 'şimşek'), (33.22, 34.72, 'patladı,'), (34.84, 35.1, 'doksan'), (35.1, 35.62, 'tane'), (35.62, 35.96, 'ödü'), (35.96, 36.6, 'çatladı.'), (39.3, 39.88, 'Diyor,'), (40.0, 40.36, 'birini'), (40.36, 40.94, 'sattık'), (40.94, 41.52, 'kasaba,'), (41.62, 41.74, 'onu'), (41.74, 42.16, 'katma'), (42.16, 42.7, 'hesaba.'), (43.9, 44.48, 'Birini'), (44.48, 44.94, 'aldı'), (44.94, 45.12, 'kel'), (45.12, 45.46, 'oğlan,'), (45.46, 45.72, 'ne'), (45.72, 46.08, 'sağım'), (46.08, 46.32, 'verir'), (46.32, 46.44, 'ne'), (46.44, 46.8, 'bağım.'), (48.4, 48.68, 'Bir'), (48.68, 48.94, 'tane'), (48.94, 49.3, 'kurt'), (49.3, 49.75, 'yedi,'), (49.82, 50.42, 'bir'), (50.42, 50.64, 'tane'), (50.64, 51.08, 'kendini'), (51.08, 51.66, 'gösteriyor,'), (51.68, 51.82, 'bir'), (51.82, 52.04, 'tane'), (52.04, 52.16, 'de'), (52.16, 52.36, 'kurt'), (52.36, 52.8, 'yedi."'), (54.2, 54.78, 'Adam'), (54.78, 55.04, 'da'), (55.04, 55.62, 'küfür'), (55.62, 55.96, 'müfür'), (55.96, 56.4, 'ediyor,'), (56.6, 57.08, 'o'), (57.08, 57.7, 'getirdiği'), (57.7, 58.2, 'kovayı'), (58.2, 58.92, 'başından'), (58.92, 59.44, 'aşağıya'), (59.44, 59.94, 'döküyor.'), (60.4, 61.1, 'Köylü'), (61.1, 61.28, 'diyor:'), (61.32, 61.74, '"Ya Rabbi'), (61.74, 61.9, 'çok'), (61.9, 62.28, 'şükür,'), (62.28, 62.76, 'yüzümüzün'), (62.76, 63.16, 'akıyla'), (63.18, 63.46, 'bu'), (63.46, 64.06, 'hesabı'), (64.06, 64.16, 'da'), (64.16, 64.8, 'verdik."')]
WV = [(video_t(a), video_t(b), w) for a, b, w in WD]; CH, _p = [], []
for w in WV:                                   # tırnakla biten cümlede de altyazıyı böl
    _p.append(w)
    if w[2][-2:] in ('."', '?"', 'r:'): CH += caption_chunks(_p); _p = []
CH += caption_chunks(_p)
CH = [(a, min(b, CH[i + 1][0]) if i + 1 < len(CH) else b, c) for i, (a, b, c) in enumerate(CH)]
KANCA = ('AĞA 100 KOYUN EMANET ETTİ…', 'ÇOBANIN HESABINA BAK!')
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); vg = 1 - .22 * np.clip(np.sqrt(((xx - 540) / 760) ** 2 + ((yy - 960) / 1250) ** 2) - .55, 0, 1) ** 1.4; VG = cv2.merge([(vg * 255).astype(np.uint8)] * 3)
KES = [video_t(c) for c in (4.2, 5.95, 9.72, 13.55, 17.75, 22.2, 24.15, 25.15, 31.9, 39.25, 43.85, 48.35, 49.76, 54.15, 56.55, 58.1, 60.35)]


YAKIN = [(58.1, 59.95, 1.3, .50, .40)]      # yoğurt anına yakın plan
PAT = [(4.45, 5.9, '100!', 540, 420, 190), (20.05, 21.15, 'NASIL?', 760, 430, 120), (27.45, 30.0, '5!', 800, 330, 170), (26.0, 27.3, '1!', 800, 330, 170), (34.9, 36.75, '90!', 540, 430, 210), (41.55, 42.75, 'ŞŞŞT!', 330, 420, 120), (55.05, 56.5, '#@!%&!', 600, 300, 120)]   # ekrana patlayan yazılar (kaynak sn)


def yakin(x, t):
    h, w = x.shape[:2]
    for a, b, z, cx, cy in YAKIN:
        if video_t(a) <= t < video_t(b):
            cw, ch = w / z, h / z; x0 = min(max(cx * w - cw / 2, 0), w - cw); y0 = min(max(cy * h - ch / 2, 0), h - ch); return x[int(y0):int(y0 + ch), int(x0):int(x0 + cw)]
    return x


def kart(c, a=1., s=1.):
    c.save(); c.translate(540, 235); c.scale(s, s); rrect(c, -492, -118, 984, 236, 42); c.set_source_rgba(1, 1, 1, .97 * a); c.fill_preserve(); c.set_source_rgba(.91, .26, .25, a); c.set_line_width(10); c.stroke()
    if a > .5: text(c, KANCA[0], 0, -20, 52, '#1d1a1c', None); text(c, KANCA[1], 0, 72, 62, '#e8332f', None)
    c.restore()


def render(i, yazi=True):
    t = i / FPS; x = cv2.imread(f'{K3}{i:04d}.jpg'); x = yakin(x, t); x = cv2.resize(x, (W, H), interpolation=cv2.INTER_LANCZOS4); b = cv2.GaussianBlur(x, (0, 0), 1.6); x = cv2.addWeighted(x, 1.5, b, -.5, 0)
    for k in KES:
        if 0 <= t - k < .16: z = 1 + .07 * (1 - (t - k) / .16) ** 2; x = cv2.warpAffine(x, np.float32([[z, 0, 540 - z * 540], [0, z, 960 - z * 960]]), (W, H), flags=cv2.INTER_LINEAR)
    g = cv2.cvtColor(cv2.cvtColor(x, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); x = cv2.addWeighted(x, 1.32, g, -.18, -14)      # canlı renk
    x = cv2.multiply(x, VG, scale=1 / 255); buf = np.dstack([x, np.full((H, W), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); toon.NOW = t
    if yazi and t < 2.6: kart(c, 1 if t < 2.4 else (2.6 - t) / .2, 1 + .025 * np.sin(t * 6))
    for ch in CH:
        if yazi and ch[0] <= t < ch[1]: karaoke(c, t, ch, 1560, 76); break
    for a, b, y, px, py, bo in PAT:
        q = t - video_t(a)
        if yazi and 0 <= q and t < video_t(b): z = back_out(min(1, q / .22)); c.save(); c.translate(px, py); c.rotate(-.06); c.scale(z, z); text(c, y, 0, 0, bo, '#ffd23f', '#231a17', 22); c.restore()
    if yazi:
        c.set_source_rgb(1, .82, .25); c.rectangle(0, 0, W * t / SURE, 12); c.fill()
        if t > SURE - 1.2: text(c, '@cizgikesitai', 540, 1640, 40, '#ffffff', '#231a17', 8)
    s.flush(); return buf[..., :3]


def ses_filtre():
    p = [f'[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={b - a - .02:.3f}:d=0.02[a{i}]' for i, (a, b) in enumerate(PARCA)]
    return ';'.join(p) + ';' + ''.join(f'[a{i}]' for i in range(len(PARCA))) + f'concat=n={len(PARCA)}:v=0:a=1,highpass=f=70,afftdn=nr=8:nf=-38,apad=whole_dur={SURE},loudnorm=I=-14:TP=-1.5,aresample=48000[a]'


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'on':
        cv2.imwrite('/tmp/on.jpg', np.hstack([cv2.resize(render(int(i)), (432, 768), interpolation=cv2.INTER_AREA) for i in sys.argv[2:]])); sys.exit()
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-i', SRC, '-filter_complex', ses_filtre(), '-map', '0:v', '-map', '[a]', '-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-t', f'{N / FPS:.3f}', '-movflags', '+faststart', os.path.join(B, 'video.mp4')], stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(render(i).tobytes())
    p.stdin.close(); sys.exit(p.wait())
