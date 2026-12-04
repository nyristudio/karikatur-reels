"""Videodan bir kare alıp üstüne büyük başlık basarak kapak üretir.

Kullanım: python3 kapak_kare.py video.mp4 saniye "BAŞLIK 1" "BAŞLIK 2" "alt şerit" cikti.png
"""
import subprocess, sys
import cairo
from toon import *

video, sec, l1, l2, strip, out = sys.argv[1:7]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", sec, "-i", video, "-frames:v", "1", "/tmp/_kk.png"],
               check=True, stdin=subprocess.DEVNULL)
bg = cairo.ImageSurface.create_from_png("/tmp/_kk.png")
surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(surf)
ctx.set_source_surface(bg, 0, 0); ctx.paint()
# hide the burnt-in caption band and darken edges a little
g = cairo.LinearGradient(0, 1300, 0, H); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.25, 0, 0, 0, 0.98)
ctx.set_source(g); ctx.rectangle(0, 1300, W, H - 1300); ctx.fill()
ctx.save(); ctx.translate(540, 470); ctx.rotate(-0.04)
rrect(ctx, -500, -170, 1000, 340, 40); fs(ctx, "#fff4d6", 10)
text(ctx, l1, 0, -40, 96 if len(l1) < 14 else 78, "#e8433f", INK, 12)
text(ctx, l2, 0, 95, 70 if len(l2) < 18 else 58, INK, None)
ctx.restore()
rrect(ctx, 90, 1640, 900, 120, 60); fs(ctx, INK, 6, "#ffd23f")
text(ctx, strip, 540, 1720, 54, "#ffd23f", None)
surf.write_to_png(out)
