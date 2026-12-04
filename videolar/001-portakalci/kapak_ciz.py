import sys, math, random
import cairo
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__file__), "../../araclar"))
from toon import *

surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
ctx = cairo.Context(surf)
# background: night-blue to orange burst
g = cairo.RadialGradient(540, 980, 50, 540, 980, 1200)
g.add_color_stop_rgb(0, *rgb("#ffb347")); g.add_color_stop_rgb(0.45, *rgb("#e8622c")); g.add_color_stop_rgb(1, *rgb("#2a1a3d"))
ctx.set_source(g); ctx.paint()
ctx.set_source_rgba(1, 1, 1, 0.07)
for k in range(24):
    a = k * math.pi / 12
    ctx.move_to(540, 980); ctx.arc(540, 980, 1600, a, a + math.pi / 24); ctx.close_path(); ctx.fill()

# falling oranges
rnd = random.Random(7)
for _ in range(26):
    orange(ctx, rnd.uniform(40, 1040), rnd.uniform(80, 1850), rnd.uniform(28, 55))

# title (inside centre 3:4 safe area: y 285..1635)
ctx.save(); ctx.translate(540, 470); ctx.rotate(-0.04)
rrect(ctx, -500, -150, 1000, 300, 40); fs(ctx, "#fff4d6", 10)
text(ctx, "PORTAKAL", 0, -25, 150, "#ff7a00", INK, 14)
text(ctx, "İSTEMEDİN Mİ SEN?", 0, 105, 84, INK, None)
ctx.restore()

# truck
truck(ctx, 600, 1240, 1.25, 0.3)

# sleepy Hasan with phone, bottom-left
ctx.save()
head(ctx, 250, 1430, 1.0, "#efb98f", 0.8, (0.4, -0.2), angry=1.0, hair="bald", moustache=True)
phone_hand(ctx, 150, 1440, 1.0, -1, "#7a7f87", "#efb98f")
ctx.restore()
# clock badge
clock(ctx, 880, 1440, 120, 3, 30)
text(ctx, "03:30", 880, 1620, 64, "#ffffff", INK, 10)

# hook line
rrect(ctx, 90, 1660, 900, 120, 60); fs(ctx, INK, 6, "#ffd23f")
text(ctx, "Kontür için gece 3'te aradı", 540, 1740, 54, "#ffd23f", None)

surf.write_to_png(sys.argv[1])
