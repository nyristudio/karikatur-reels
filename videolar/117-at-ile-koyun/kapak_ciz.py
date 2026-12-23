"""Kapak: koyunun DUYDU karesi + kanca yazısı (3:4 güvenli alanda)."""
import os, cv2, cairo, numpy as np
import kurgu
from toon import text, rrect
im = kurgu.render(522, yazi=False).copy(); buf = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]).copy()
s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s)
rrect(c, 60, 1290, 960, 330, 48); c.set_source_rgba(1, 1, 1, .97); c.fill_preserve(); c.set_source_rgb(.91, .2, .18); c.set_line_width(12); c.stroke()
text(c, 'HASTA ATI UYARDI…', 540, 1412, 78, '#1d1a1c', None); text(c, 'BAŞINA', 540, 1495, 74, '#e8332f', None); text(c, 'GELENE BAK!', 540, 1580, 84, '#e8332f', None); s.flush()
d = os.path.dirname(os.path.abspath(__file__)); cv2.imwrite(d + '/kapak.png', buf[..., :3]); cv2.imwrite(d + '/kapak.jpg', buf[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
