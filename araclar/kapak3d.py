"""3D bölümler için kapak: python3 araclar/kapak3d.py <temiz kare> <kapak.jpg> "üst yazı" "başlık|*vurgulu satır*" [kaydırma px] [büyütme] [uzat: üstü aynalamak yerine uzat]
Yazı düzeni 2D afişlerle (kapak_kit.py) aynıdır; zemin bölümün yazısız 3D karesidir. Kare aşağı kaydırılır ki başlık yüzlere binmesin."""
import sys
import cairo, cv2, numpy as np
from kapak_kit import W, H, _baslik, _kicker, src

def kapak3d(kare, yol, ust, baslik, kay=150, buyut=1.0, yansit=True):
    im = cv2.resize(cv2.imread(kare), None, fx=1, fy=1); im = cv2.resize(im, (int(W * buyut), int(H * buyut)), interpolation=cv2.INTER_LANCZOS4)
    x = (im.shape[1] - W) // 2; im = cv2.copyMakeBorder(im[:, x:x + W], kay, 0, 0, 0, cv2.BORDER_REFLECT_101 if yansit else cv2.BORDER_REPLICATE)[:H]
    if kay and not yansit: im[:kay + 40] = cv2.GaussianBlur(im[:kay + 80], (0, 0), 12)[:kay + 40]
    b = np.dstack([im, np.full((H, W), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    for y0, y1, a0, a1 in ((0, 900, .45, 0), (1500, 1920, 0, .72)):
        g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgba(0, .06, .02, .06, a0); g.add_color_stop_rgba(1, .06, .02, .06, a1); c.set_source(g); c.rectangle(0, y0, W, y1 - y0); c.fill()
    satir = baslik.split('|'); _kicker(c, ust, 318); _baslik(c, satir, 'mavi', 392, 700 if len(satir) > 1 else 600)
    c.select_font_face('Inter Display', 0, 1); c.set_font_size(38); a = '@cizgikesitai'; w = c.text_extents(a).x_advance
    c.move_to(540 - w / 2, 1770); c.text_path(a); src(c, '#1a0a14'); c.set_line_width(9); c.stroke(); c.move_to(540 - w / 2, 1770); src(c, '#ffffff'); c.show_text(a)
    s.flush(); cv2.imwrite(yol, b[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])

if __name__ == '__main__':
    a = sys.argv; kapak3d(*a[1:5], int(a[5]) if len(a) > 5 else 150, float(a[6]) if len(a) > 6 else 1.0, len(a) < 8)
