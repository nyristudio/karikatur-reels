import sys, os, math, cairo
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../araclar"))
from toon import *
S = 1080
surf = cairo.ImageSurface(cairo.FORMAT_RGB24, S, S); ctx = cairo.Context(surf)
g = cairo.RadialGradient(540, 480, 60, 540, 540, 760)
g.add_color_stop_rgb(0, *rgb("#ffb347")); g.add_color_stop_rgb(1, *rgb("#e8562a"))
ctx.set_source(g); ctx.paint()
ctx.set_source_rgba(1, 1, 1, 0.08)
for k in range(16):
    a = k * math.pi / 8
    ctx.move_to(540, 540); ctx.arc(540, 540, 900, a, a + math.pi / 16); ctx.close_path(); ctx.fill()
# speech bubble
rrect(ctx, 200, 250, 680, 470, 150); fs(ctx, "#fff8e8", 18)
ctx.move_to(360, 690); ctx.line_to(300, 850); ctx.line_to(470, 705); ctx.close_path(); fs(ctx, "#fff8e8", 18)
ctx.rectangle(340, 660, 140, 50); ctx.set_source_rgb(*rgb("#fff8e8")); ctx.fill()
# cartoon face drawn inside bubble
head(ctx, 470, 490, 1.25, "#f2c29b", 0.9, (0.3, -0.1), hair="short", smile=0.0, blush=True)
# pencil
ctx.save(); ctx.translate(760, 470); ctx.rotate(0.6)
ctx.rectangle(-34, -200, 68, 300); fs(ctx, "#ffd23f", 10)
ctx.rectangle(-34, -240, 68, 45); fs(ctx, "#ef7a8f", 10)
ctx.move_to(-34, 100); ctx.line_to(34, 100); ctx.line_to(0, 175); ctx.close_path(); fs(ctx, "#f2c29b", 10)
ctx.move_to(-11, 150); ctx.line_to(11, 150); ctx.line_to(0, 175); ctx.close_path(); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
ctx.restore()
surf.write_to_png(sys.argv[1])
