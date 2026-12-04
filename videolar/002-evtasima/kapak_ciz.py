import sys, math, random
import cairo
sys.argv = ["x", "info"]
sys.path.insert(0, __import__("os").path.dirname(__file__))
import animasyon as A
from toon import *

surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
ctx = cairo.Context(surf)
g = cairo.RadialGradient(540, 980, 50, 540, 980, 1200)
g.add_color_stop_rgb(0, *rgb("#ffe08a")); g.add_color_stop_rgb(0.5, *rgb("#f4a261")); g.add_color_stop_rgb(1, *rgb("#1d3557"))
ctx.set_source(g); ctx.paint()
ctx.set_source_rgba(1, 1, 1, 0.08)
for k in range(24):
    a = k * math.pi / 12
    ctx.move_to(540, 980); ctx.arc(540, 980, 1600, a, a + math.pi / 24); ctx.close_path(); ctx.fill()
# title in centre 3:4 area (y 285..1635)
ctx.save(); ctx.translate(540, 470); ctx.rotate(-0.03)
rrect(ctx, -500, -150, 1000, 300, 40); fs(ctx, "#fffbe6", 10)
text(ctx, "NAKLİYECİLER", 0, -30, 120, "#e63946", INK, 14)
text(ctx, "NEDEN ÜZÜLDÜ?", 0, 100, 92, INK, None)
ctx.restore()
A.fridge(ctx, 820, 1050, 0.8, rot=0.2)
A.mover(ctx, 700, 1080, 1.05, 0.3, 0.2, look=(-0.4, 0.1), sad=1.0)
A.narrator(ctx, 300, 1060, 1.1, 0.3, 0.9, look=(0.5, -0.2), wide=1.35, sweat=True)
A.box(ctx, 300, 1420, 1.2, "KİTAPLAR")
surf.write_to_png("kapak.png")
