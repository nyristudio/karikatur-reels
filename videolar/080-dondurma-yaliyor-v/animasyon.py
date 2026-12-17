"""080: İsmail Nuri 'Dondurma Nasıl Yenir?' — tam bölüm. İlk 19 sn demo (vektor_demo) sahnesi, sonrası yeni sahneler."""
import sys, math, subprocess
DEMO = "/home/claude/demo-dondurma/"
sys.path.insert(0, DEMO)
import numpy as np, cv2, cairo
import sahne as S                 # demo: kelimeler, RMS, vurgu
import vektor_demo as V
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
import vektor_kit as K

W, H, FPS = 1080, 1920, 30
END = 37.6
V.END = END
t_ilk = S.T("Ben", 19); t_tarz = S.T("Yepyeni"); t_yala = S.T("Adam", 29); t_don = S.T("Dondurma", 31); t_dus = S.T("Böyle", 34)


def dev_dondurma(c, x, y, s, t, lick):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-0.15)
    cone = lambda: K.blob(c, [(-90, 0), (90, 0), (14, 330), (-14, 330)])
    K.shade(c, cone, '#e7b35f', '#c48a3c', off=(20, 8))
    K.shade(c, lambda: K.blob(c, [(-130, 20), (-150, -80), (-90, -170), (0, -190), (90, -170), (150, -80), (130, 20), (60, 40), (0, 20), (-60, 40)]),
            '#f7a8c4', '#e07ea3', off=(24, 16), rim_col='#ffe0ec')
    K.shade(c, lambda: K.blob(c, [(-100, -150), (-100, -250), (-40, -300), (40, -300), (100, -250), (100, -150)]), '#fff3dc', '#efd2a8', off=(18, 12))
    for ex in (-45, 45):
        K.flat(c, lambda ex=ex: K.ell(c, ex, -110, 30, 36), '#ffffff'); K.flat(c, lambda ex=ex: K.ell(c, ex - 8, -104, 13, 16), '#20141a')
    K.flat(c, lambda: K.ell(c, -70, -40, 40, 26), '#4a1420')
    L = 1 + 0.15 * lick
    K.shade(c, lambda: K.blob(c, [(-60, -45), (-190 * L, -20 + 50 * lick), (-260 * L, 40 + 60 * lick), (-200 * L, 60 + 60 * lick), (-60, -25)]),
            '#f26d88', '#cf4b68', off=(0, 10))
    K.flat(c, lambda: K.ell(c, 10, -350, 26, 26), '#d62839')
    c.restore()


def frame(t):
    if t < t_ilk - 0.05:
        return V.frame(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    V.g['c'] = c; V.g['surf'] = surf
    agiz = S.mouth_open(t)
    if t < t_tarz:                       # anlatıcı yakın: ilk defa görüyorum
        z, cx, cy = 1.9, 300, 1040
    elif t < t_yala:                     # geniş: yeni tarz
        z, cx, cy = 1.0, 540, 960
    elif t < t_dus:                      # dev dondurma adamı yalıyor
        z, cx, cy = 1.15, 600, 950
    else:                                # anlatıcıya dönüş
        z, cx, cy = 1.6, 330, 1050
    punch = max([1 - (t - p) / 0.2 for p in S.PEAKS if 0 <= t - p < 0.2] + [0]); z *= 1 + 0.02 * punch
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
    show_cone = not (t_yala <= t < t_dus)
    cdy = 55 + 55 * math.sin(t * 7.0)
    if not show_cone:
        V.g['sahne'](t, 2000, agiz, (t * 40) % 60)      # külah kadrajdan çıkar
        lick = 0.5 + 0.5 * math.sin(t * 8)
        dev_dondurma(c, 1000, 1020 + 400 * (1 - K.ease((t - t_yala) / 0.6)), 1.0, t, lick)
    else:
        V.g['sahne'](t, cdy, agiz, (t * 40) % 60)
    c.restore()
    if t < t_tarz:
        K.etiket(c, t, t_ilk + 0.3, "HAYATIMDA İLK DEFA!", 540, 430, 72, '#ffd166')
        K.etiket(c, t, S.T("Uzun") + 0.2, "YILLARDIR DONDURMA YİYORUM", 540, 560, 54, '#ffffff', box='#1f1830')
    elif t < t_yala:
        K.etiket(c, t, t_tarz, "YEPYENİ BİR TARZ ®", 540, 430, 76, '#ffffff', box='#e63946', rot=-0.08)
    elif t < t_dus:
        K.etiket(c, t, t_yala, "DONDURMAYI YALAMIYOR…", 540, 380, 64, '#ffffff', t1=t_don)
        K.etiket(c, t, t_don, "DONDURMA ADAMI YALIYOR!", 540, 380, 68, '#ffd166')
    else:
        K.etiket(c, t, t_dus, "BÖYLE DÜŞÜNÜYORUM.", 540, 430, 70, '#ffffff', box='#1f1830')
    V.caption(c, t)
    surf.flush()
    img = np.frombuffer(surf.get_data(), np.uint8).reshape(H, surf.get_stride())[:, :W * 4].reshape(H, W, 4)[:, :, :3]
    img = np.clip(img.astype(np.float32) * V.VIG + V.GRAIN[int(t * 4) % 4] * 0.5, 0, 255).astype(np.uint8)
    cv2.rectangle(img, (0, 0), (W, 10), (60, 40, 40), -1); cv2.rectangle(img, (0, 0), (int(W * t / END), 10), (102, 209, 255), -1)
    return img


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        ts = [float(x) for x in sys.argv[2:]]
        cv2.imwrite('/tmp/sheet.png', np.hstack([cv2.resize(frame(t), (270, 480), interpolation=cv2.INTER_AREA) for t in ts]))
    else:
        out = sys.argv[1]
        p = subprocess.Popen(['/usr/bin/ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
                              '-i', '-', '-t', f'{END:.2f}', '-i', DEMO + 'ses.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264',
                              '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
                              '-af', f'afade=t=out:st={END - 0.3:.2f}:d=0.3', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        for k in range(int(END * FPS)):
            p.stdin.write(frame(k / FPS).tobytes())
        p.stdin.close(); sys.exit(p.wait())
