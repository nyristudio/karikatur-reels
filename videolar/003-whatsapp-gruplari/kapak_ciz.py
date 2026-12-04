import sys, os, math, cairo
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from toon import *
surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(surf)
g = cairo.RadialGradient(540, 900, 50, 540, 900, 1200)
g.add_color_stop_rgb(0, *rgb("#25d366")); g.add_color_stop_rgb(0.5, *rgb("#128c7e")); g.add_color_stop_rgb(1, *rgb("#0b3d36"))
ctx.set_source(g); ctx.paint()
ctx.save(); ctx.translate(540, 470); ctx.rotate(-0.04)
rrect(ctx, -480, -170, 960, 340, 40); fs(ctx, "#fff4d6", 10)
text(ctx, "\"BEYLER", 0, -50, 110, "#e8433f", INK, 12)
text(ctx, "YALNIZKEN AÇIN\"", 0, 90, 96, "#e8433f", INK, 12)
ctx.restore()
# chat bubble
rrect(ctx, 160, 760, 760, 180, 30); fs(ctx, "#dcf8c6", 8)
text(ctx, "Murat", 200, 820, 40, "#c2477a", None, center=False)
rrect(ctx, 200, 840, 90, 80, 10); fs(ctx, "#333333", 4)
ctx.move_to(232, 858); ctx.line_to(262, 880); ctx.line_to(232, 902); ctx.close_path(); ctx.set_source_rgb(1,1,1); ctx.fill()
text(ctx, "Video (0:35)", 320, 900, 52, INK, None, center=False)
# sweating guy
body(ctx, 540, 1250, 1.5, "#3d7cc9")
head(ctx, 540, 1130, 1.5, "#e9b48f", 0.6, (0.9, 0), hair="short", moustache=True, wide=1.35)
for k in range(3):
    ctx.set_source_rgba(0.5, 0.8, 1, 0.9); ell(ctx, 720 + k * 25, 1020 + k * 60, 16, 26); ctx.fill()
rrect(ctx, 90, 1640, 900, 120, 60); fs(ctx, INK, 6, "#ffd23f")
text(ctx, "Erkek WhatsApp grupları", 540, 1720, 56, "#ffd23f", None)
surf.write_to_png(sys.argv[1])
