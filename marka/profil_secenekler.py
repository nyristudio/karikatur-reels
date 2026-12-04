import sys, os, math, random, cairo
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../araclar"))
from toon import *
S = 1080

def new():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, S, S); return s, cairo.Context(s)

# A) Mascot: an orange character winking, holding a pencil, on night blue
s, c = new()
c.set_source_rgb(*rgb("#1f2a5a")); c.paint()
rnd = random.Random(2)
for _ in range(40):
    c.set_source_rgba(1, 1, 1, rnd.uniform(0.3, 0.9)); c.arc(rnd.uniform(0, S), rnd.uniform(0, S), rnd.uniform(3, 7), 0, 7); c.fill()
c.arc(540, 590, 330, 0, 2 * math.pi); fs(c, "#ff9a1f", 18)
c.set_source_rgba(1, 1, 1, 0.35); ell(c, 420, 440, 90, 55); c.fill()
for k in range(30):
    a = rnd.uniform(0, 6.28); r = rnd.uniform(60, 300)
    c.set_source_rgba(0.85, 0.45, 0.05, 0.35); c.arc(540 + math.cos(a) * r, 590 + math.sin(a) * r, 6, 0, 7); c.fill()
# leaf + stem
c.set_source_rgb(*rgb("#5a3a22")); c.rectangle(525, 225, 30, 60); c.fill()
c.save(); c.translate(610, 245); c.rotate(-0.5); ell(c, 0, 0, 90, 40); fs(c, "#3fa34d", 12); c.restore()
# face: one eye winking
ell(c, 440, 560, 48, 58); fs(c, "#ffffff", 10); ell(c, 452, 568, 24, 30); c.set_source_rgb(*rgb(INK)); c.fill()
c.set_source_rgb(*rgb(INK)); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
c.move_to(590, 565); c.curve_to(615, 590, 665, 590, 690, 565); c.stroke()
c.move_to(430, 720); c.curve_to(500, 790, 610, 790, 670, 715); c.stroke()
c.set_source_rgba(*rgb("#ff5a4f"), 0.5); ell(c, 380, 660, 40, 22); c.fill(); ell(c, 720, 660, 40, 22); c.fill()
# arm holding pencil
c.save(); c.translate(860, 700); c.rotate(0.5)
c.rectangle(-30, -190, 60, 260); fs(c, "#ffd23f", 12)
c.rectangle(-30, -230, 60, 42); fs(c, "#ef7a8f", 12)
c.move_to(-30, 70); c.line_to(30, 70); c.line_to(0, 140); c.close_path(); fs(c, "#f2c29b", 12)
c.restore()
c.arc(820, 740, 50, 0, 7); fs(c, "#ff9a1f", 12)
s.write_to_png("profil_A.png")

# B) Retro flip phone with a laughing cartoon face on its screen, yellow bg
s, c = new()
c.set_source_rgb(*rgb("#ffd23f")); c.paint()
c.set_source_rgba(0, 0, 0, 0.06)
for y in range(-S, 2 * S, 70):
    c.move_to(0, y); c.line_to(S, y + 300); c.set_line_width(28); c.stroke()
c.save(); c.translate(540, 560); c.rotate(-0.12)
rrect(c, -230, -380, 460, 800, 90); fs(c, "#2f3640", 18)
rrect(c, -180, -310, 360, 380, 30); fs(c, "#9fe0c4", 12)
head(c, 0, -110, 1.35, "#f2c29b", 1.0, (0, 0), closed=True, hair="short", blush=True)
for r in range(3):
    for k in range(3):
        rrect(c, -160 + k * 115, 130 + r * 85, 90, 60, 18); fs(c, "#4a5260", 8)
c.restore()
for (x, y, a) in [(190, 230, -0.4), (880, 260, 0.4), (170, 860, 0.3), (900, 840, -0.3)]:
    c.save(); c.translate(x, y); c.rotate(a); text(c, "HA", 0, 0, 90, "#ffffff", INK, 14); c.restore()
s.write_to_png("profil_B.png")

# C) Ink pen drawing a laughing mouth: bold minimal sticker on red
s, c = new()
g = cairo.LinearGradient(0, 0, S, S); g.add_color_stop_rgb(0, *rgb("#ff4d4d")); g.add_color_stop_rgb(1, *rgb("#b3122e"))
c.set_source(g); c.paint()
c.arc(540, 540, 360, 0, 2 * math.pi); fs(c, "#fff8e8", 22)
# big laughing mouth + eyes (minimal)
c.set_source_rgb(*rgb(INK)); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND)
for ex in (430, 650):
    c.move_to(ex - 55, 450); c.curve_to(ex - 30, 400, ex + 30, 400, ex + 55, 450); c.stroke()
c.move_to(340, 560); c.curve_to(380, 790, 700, 790, 740, 560); c.close_path(); fs(c, "#5b1f2a", 22)
ell(c, 540, 700, 110, 40); c.set_source_rgb(*rgb("#ef8a9a")); c.fill()
c.rectangle(380, 560, 320, 46); c.set_source_rgb(1, 1, 1); c.fill()
# sketch strokes around, like being drawn
c.set_source_rgba(*rgb(INK), 1); c.set_line_width(12)
for a in (0.4, 0.8, 2.4, 2.8, 4.0, 5.5):
    c.move_to(540 + math.cos(a) * 400, 540 + math.sin(a) * 400); c.line_to(540 + math.cos(a) * 455, 540 + math.sin(a) * 455); c.stroke()
s.write_to_png("profil_C.png")
