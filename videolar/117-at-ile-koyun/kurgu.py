"""3B kareler + kanca kartı + karaoke altyazı + kesilmiş özgün ses → video.mp4 ;  `kurgu.py on <kare...>` ön izleme."""
import os, sys, subprocess, numpy as np, cv2, cairo
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B); sys.path.insert(0, os.path.join(B, '..', '..', 'araclar'))
import toon
from toon import text, rrect, karaoke, caption_chunks, back_out
from zaman import *
W, H = 1080, 1920; K3 = '/tmp/k3d/'
# (kaynak sn) elle düzeltilmiş kelimeler
WD = [(0, .2, 'Adam'), (.2, .52, 'atını'), (.52, .7, 'çok'), (.7, 1.12, 'seviyormuş'), (1.12, 1.36, 'abi.'), (1.44, 1.74, 'Adamın'), (1.74, 2.0, 'atı'), (2.0, 2.14, 'hasta'), (2.14, 2.42, 'olmuş.'), (2.74, 3.26, 'Veterinere'), (3.26, 3.78, 'götürmüş.'),
 (4.88, 5.4, 'Veterinerde'), (5.4, 5.5, 'her'), (5.5, 5.74, 'türlü'), (5.74, 6.04, 'hayvan'), (6.04, 6.22, 'var.'), (6.26, 6.42, 'At'), (6.42, 6.6, 'var,'), (6.64, 7.04, 'eşek'), (7.04, 7.16, 'var,'), (7.2, 7.42, 'inek'), (7.42, 7.62, 'var,'), (7.66, 7.92, 'öküz'), (7.92, 8.08, 'var,'), (8.16, 8.46, 'koyun'), (8.46, 8.6, 'var.'),
 (9.0, 9.52, 'Atı'), (9.52, 10.42, 'tedavi'), (10.42, 10.76, 'etmiş.'), (10.78, 11.1, 'Sonra'), (11.1, 11.4, 'bütün'), (11.4, 12.08, 'hayvanlarla'), (12.08, 12.28, 'aynı'), (12.28, 12.48, 'yere'), (12.48, 13.1, 'götürmüşler.'), (13.48, 14.0, 'Oradan'), (14.0, 14.46, 'atın'), (14.46, 14.9, 'sahibi'), (14.9, 15.18, 'gelmiş.'),
 (15.56, 16.08, 'Demiş'), (16.08, 16.18, 'ki'), (16.18, 16.72, 'veterinere:'), (16.72, 16.88, '"Ya'), (16.88, 17.04, 'ne'), (17.04, 17.28, 'olacak'), (17.28, 17.54, 'bizim'), (17.54, 17.72, 'at?"'), (18.24, 18.76, 'Adam'), (18.76, 18.98, 'demiş'), (18.98, 19.2, 'ki:'), (19.2, 19.38, '"Bu'), (19.38, 19.8, 'eğer,'), (19.8, 19.9, 'at'), (19.9, 20.32, 'ayağa'), (20.32, 21.12, 'kalkamazsa'), (21.12, 21.9, 'bunu'), (21.9, 23.0, 'keselim.'),
 (23.86, 24.38, 'Acı'), (24.38, 24.84, 'çekmesin'), (24.84, 25.06, 'hayvan'), (25.06, 25.44, 'boşuna.'), (25.64, 26.16, 'Öldürelim."'), (26.38, 26.9, 'Bunu'), (26.9, 27.3, 'duyan'), (27.3, 27.9, 'koyun'), (27.9, 28.66, 'koştur'), (28.66, 29.12, 'koştur'), (29.12, 29.26, 'ata'), (29.26, 29.72, 'gitmiş.'),
 (30.0, 30.64, '"Kardeş"'), (30.64, 30.94, 'demiş,'), (30.94, 31.82, '"ayağa'), (31.82, 32.36, 'kalkmazsan'), (32.36, 32.62, 'seni'), (32.62, 33.5, 'öldüreceklermiş,'), (33.5, 33.82, 'haberin'), (33.82, 34.02, 'olsun."'), (34.22, 34.72, 'At'), (34.72, 35.0, 'bunu'), (35.0, 35.46, 'duyunca'), (35.46, 36.06, 'ayaklanıyor'), (36.06, 36.26, 'abi,'), (36.26, 36.42, 'o'), (36.42, 37.06, 'can havliyle.'), (37.16, 37.56, 'Can'), (37.56, 38.02, 'korkusu.'),
 (38.16, 38.64, 'At'), (38.64, 39.2, 'ayağa'), (39.2, 40.02, 'kalkınca'), (40.02, 40.86, 'atın'), (40.86, 41.42, 'sahibi'), (41.42, 42.0, 'sevinçten'), (42.0, 43.18, 'koyunu'), (43.18, 43.68, 'kurban'), (43.68, 43.92, 'ediyor.'), (45.82, 46.72, 'Üzerine'), (46.72, 47.16, 'vazife'), (47.16, 47.54, 'olmayan'), (47.54, 47.72, 'işe'), (47.72, 48.14, 'karışma.')]
WV = [(video_t(a), video_t(b), w) for a, b, w in WD]; CH, _p = [], []
for w in WV:                                   # tırnakla biten cümlede de altyazıyı böl
    _p.append(w)
    if w[2][-2:] in ('."', '?"'): CH += caption_chunks(_p); _p = []
CH += caption_chunks(_p)
CH = [(a, min(b, CH[i + 1][0]) if i + 1 < len(CH) else b, c) for i, (a, b, c) in enumerate(CH)]
KANCA = ('KOYUN, HASTA ATI UYARDI…', 'BAŞINA GELENE BAK! 😳'.replace(' 😳', ''))
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); vg = 1 - .22 * np.clip(np.sqrt(((xx - 540) / 760) ** 2 + ((yy - 960) / 1250) ** 2) - .55, 0, 1) ** 1.4; VG = cv2.merge([(vg * 255).astype(np.uint8)] * 3)
KES = [video_t(c) for c in (2.62, 4.72, 8.95, 10.8, 13.42, 21.95, 23.7, 26.3, 29.85, 34.12, 38.1, 42.0, 45.55)]


# konuşma sahnesinde tek açı uzun kalmasın: konuşana yakın plan (kaynak sn, sn, yakınlık, merkez x, merkez y)
YAKIN = [(15.5, 18.1, 1.38, .30, .36), (18.1, 20.5, 1.38, .70, .36), (25.5, 26.3, 1.45, .50, .56)]
KES += [video_t(q) for q in (15.5, 18.1, 20.5, 25.5)]
def yakin(x, t):
    h, w = x.shape[:2]
    for a, b, z, cx, cy in YAKIN:
        if video_t(a) <= t < video_t(b):
            cw, ch = w / z, h / z; x0 = min(max(cx * w - cw / 2, 0), w - cw); y0 = min(max(cy * h - ch / 2, 0), h - ch); return x[int(y0):int(y0 + ch), int(x0):int(x0 + cw)]
    return x


def kart(c, a=1., s=1.):
    c.save(); c.translate(540, 235); c.scale(s, s); rrect(c, -492, -118, 984, 236, 42); c.set_source_rgba(1, 1, 1, .97 * a); c.fill_preserve(); c.set_source_rgba(.91, .26, .25, a); c.set_line_width(10); c.stroke()
    if a > .5: text(c, KANCA[0], 0, -20, 56, '#1d1a1c', None); text(c, KANCA[1], 0, 72, 74, '#e8332f', None)
    c.restore()


def render(i, yazi=True):
    t = i / FPS; x = cv2.imread(f'{K3}{i:04d}.jpg'); x = yakin(x, t); x = cv2.resize(x, (W, H), interpolation=cv2.INTER_LANCZOS4); b = cv2.GaussianBlur(x, (0, 0), 1.6); x = cv2.addWeighted(x, 1.5, b, -.5, 0)
    for k in KES:
        if 0 <= t - k < .16: z = 1 + .07 * (1 - (t - k) / .16) ** 2; x = cv2.warpAffine(x, np.float32([[z, 0, 540 - z * 540], [0, z, 960 - z * 960]]), (W, H), flags=cv2.INTER_LINEAR)
    x = cv2.multiply(x, VG, scale=1 / 255); buf = np.dstack([x, np.full((H, W), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); toon.NOW = t
    if yazi and t < 2.6: kart(c, 1 if t < 2.4 else (2.6 - t) / .2, 1 + .025 * np.sin(t * 6))
    for ch in CH:
        if yazi and ch[0] <= t < ch[1]: karaoke(c, t, ch, 1560, 76); break
    if yazi:
        c.set_source_rgb(1, .82, .25); c.rectangle(0, 0, W * t / SURE, 12); c.fill()
        if t > SURE - 1.2: text(c, '@cizgikesitai', 540, 1500, 40, '#ffffff', '#231a17', 8)
    s.flush(); return buf[..., :3]


def ses_filtre():
    p = [f'[1:a]atrim={a}:{min(b, 48.5)},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={min(b, 48.5) - a - .02:.3f}:d=0.02[a{i}]' for i, (a, b) in enumerate(PARCA)]
    return ';'.join(p) + ';' + ''.join(f'[a{i}]' for i in range(len(PARCA))) + f'concat=n={len(PARCA)}:v=0:a=1,apad=whole_dur={SURE},loudnorm=I=-14:TP=-1.5,aresample=48000[a]'


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'on':
        cv2.imwrite('/tmp/on.jpg', np.hstack([cv2.resize(render(int(i)), (432, 768), interpolation=cv2.INTER_AREA) for i in sys.argv[2:]])); sys.exit()
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-i', SRC, '-filter_complex', ses_filtre(), '-map', '0:v', '-map', '[a]', '-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-t', f'{N / FPS:.3f}', '-movflags', '+faststart', os.path.join(B, 'video.mp4')], stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(render(i).tobytes())
    p.stdin.close(); sys.exit(p.wait())
