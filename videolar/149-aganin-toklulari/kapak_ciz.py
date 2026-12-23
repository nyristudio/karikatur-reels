"""Kapak: yüzü yoğurtlu çoban + kanca yazısı (3:4 güvenli alanda)."""
import os, cv2, cairo, numpy as np
import kurgu
from toon import text, rrect
im = kurgu.render(int(kurgu.video_t(62.0) * kurgu.FPS), yazi=False).copy(); buf = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]).copy()
s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s)
rrect(c, 60, 1290, 960, 330, 48); c.set_source_rgba(1, 1, 1, .97); c.fill_preserve(); c.set_source_rgb(.91, .2, .18); c.set_line_width(12); c.stroke()
text(c, 'AĞANIN 100 KOYUNU…', 540, 1406, 70, '#1d1a1c', None); text(c, 'ÇOBANIN', 540, 1492, 78, '#e8332f', None); text(c, 'HESABINA BAK!', 540, 1580, 84, '#e8332f', None); s.flush()
d = os.path.dirname(os.path.abspath(__file__)); cv2.imwrite(d + '/kapak.jpg', buf[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
