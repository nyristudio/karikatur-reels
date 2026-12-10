"""Ortak sahne parçaları (020/021'den): sunucu, seyirci, kalp, sakallı adam (groom), uzun saçlı kadın (bride),
baro/düğün salonu, masa, uçak, biniş kartı, harita, iğne, telefon ekranı. motor+retro ile birlikte kullanılır."""
import math
import cairo
from toon import *
from motor import bg_flat, bg_burst, pop_text
from retro import *


def host(ctx, x, y, s, t, m, look=(0, 0), smile=0.7, laugh=False, note=False):
    legs(ctx, x, y + 300 * s, s, "#2b2b30")
    body(ctx, x, y + 70 * s, s, "#f4f1ea")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.move_to(-12, 0); ctx.line_to(12, 0); ctx.line_to(20, 170); ctx.line_to(0, 195); ctx.line_to(-20, 170); ctx.close_path()
    ctx.set_source_rgb(*rgb("#1c1c1c")); ctx.fill(); ctx.restore()
    head(ctx, x, y - 30 * s, s, "#e2a97f", m, look, beard=True, smile=smile, closed=laugh)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s); ctx.set_source_rgb(*rgb("#1a1310"))
    for k in range(8):
        a = math.pi * (1.08 + k * 0.12); ell(ctx, math.cos(a) * 80, math.sin(a) * 90 - 16, 30, 30); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(x + 120 * s, y + 10 * s); ctx.scale(s, s); ctx.rotate(-0.35)
    rrect(ctx, -12, -10, 24, 110, 8); fs(ctx, "#222222", 4); ell(ctx, 0, -20, 24, 28); fs(ctx, "#555555", 4); ctx.restore()
    if note:   # not defteri + kalem
        ctx.save(); ctx.translate(x - 130 * s, y + 120 * s); ctx.scale(s, s); ctx.rotate(0.15)
        rrect(ctx, -70, -90, 140, 180, 10); fs(ctx, PAL["cream"], 5)
        for k in range(5):
            ctx.rectangle(-50, -60 + k * 30, 100 * (0.5 + 0.5 * ((k * 7) % 3) / 2), 6); ctx.set_source_rgba(0.2, 0.2, 0.4, 0.6); ctx.fill()
        ctx.rotate(-0.6 + 0.15 * math.sin(t * 14)); rrect(ctx, 10, -10, 120, 16, 6); fs(ctx, PAL["mustard"], 4)
        ctx.restore()


def heart(ctx, x, y, r, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(r / 20, r / 20)
    ctx.move_to(0, 18); ctx.curve_to(-30, -4, -18, -28, 0, -10); ctx.curve_to(18, -28, 30, -4, 0, 18)
    ctx.set_source_rgba(0.88, 0.25, 0.3, a); ctx.fill_preserve(); ctx.set_source_rgba(0.14, 0.1, 0.09, a); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def audience(ctx, t, laugh=0.0):
    for i in range(7):
        x = 80 + i * 155; bob = laugh * abs(math.sin(t * 9 + i)) * 18
        ell(ctx, x, 1800 - bob, 70, 90); ctx.set_source_rgb(*rgb(["#3a2a22", "#2a2f3a", "#4a3022", "#2f2a2a"][i % 4])); ctx.fill()




# ------------------------------------------------------------------ karakterler
def groom(ctx, x, y, s, t, m, look=(0, 0), smile=0.3, wide=1.0, sleepy=0.0, angry=0.0, hearts=0.0, bag=False, glass=False, shirt="#efefe8", plaid=None):
    """Avukat koca: kısa saç, sakal, beyaz tişört."""
    legs(ctx, x, y + 300 * s, s, "#2e3440")
    body(ctx, x, y + 70 * s, s, shirt, stripes=plaid)
    head(ctx, x, y - 30 * s, s, "#e6b08a", m, look, hair="short", beard=True, smile=smile, wide=wide, sleepy=sleepy, angry=angry)
    if bag:   # sırt çantası askısı + valiz
        ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
        for sg in (-1, 1):
            ctx.rectangle(sg * 70 - 10, 10, 20, 200); ctx.set_source_rgb(*rgb(PAL["red"])); ctx.fill()
        ctx.restore()
        ctx.save(); ctx.translate(x + 200 * s, y + 380 * s); ctx.scale(s, s)
        rrect(ctx, -70, -110, 140, 200, 18); fs(ctx, PAL["mustard"], 6)
        rrect(ctx, -30, -150, 60, 44, 10); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(8); ctx.stroke()
        for wx in (-40, 40):
            ell(ctx, wx, 100, 14, 14); fs(ctx, "#2b2420", 3)
        ctx.restore()
    if glass:  # bira bardağı
        gx, gy = x + 150 * s, y + 160 * s + 6 * s * math.sin(t * 3)
        ctx.save(); ctx.translate(gx, gy); ctx.scale(s, s); ctx.rotate(0.15 * math.sin(t * 2))
        rrect(ctx, -45, -90, 90, 170, 14); fs(ctx, "#e8b23a", 6)
        ell(ctx, 0, -95, 52, 28); fs(ctx, "#fbf6e9", 5)
        rrect(ctx, 40, -50, 40, 90, 18); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(8); ctx.stroke()
        ctx.restore()
        ell(ctx, gx - 10 * s, gy + 20 * s, 28 * s, 28 * s); fs(ctx, "#e6b08a", 5)
    if hearts > 0:
        for k in range(4):
            ph = (t * 0.9 + k / 4) % 1
            heart(ctx, x + (k - 1.5) * 80 * s + 20 * math.sin(t * 3 + k), y - 170 * s - ph * 260 * s, 26 * s * hearts, 1 - ph)


def bride(ctx, x, y, s, t, m, look=(0, 0), smile=0.5, glow=False, shirt="#8c2f3a", hair="#3b2419", collar=True, wide=1.0, angry=0.0):
    """Ünzile: avukat stajyer, uzun koyu saç, bordo ceket."""
    if glow:
        g = cairo.RadialGradient(x, y + 100 * s, 20, x, y + 100 * s, 520 * s)
        g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.85); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
        ctx.set_source(g); ctx.paint()
    ell(ctx, x, y + 10 * s, 118 * s, 175 * s); ctx.set_source_rgb(*rgb(hair)); ctx.fill()
    legs(ctx, x, y + 300 * s, s, "#2b2b30", shoes="#5a1f24")
    body(ctx, x, y + 70 * s, s, shirt)
    if collar:
        ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
        ctx.move_to(-30, 0); ctx.line_to(0, 70); ctx.line_to(30, 0); ctx.close_path(); fs(ctx, "#f6ecd6", 4)
        ctx.restore()
    head(ctx, x, y - 30 * s, s, "#f0c6a4", m, look, blush=True, smile=smile, wide=wide, angry=angry)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.move_to(-95, -10); ctx.curve_to(-100, -140, 100, -140, 95, -10); ctx.curve_to(30, -90, -50, -80, -95, -10)
    ctx.set_source_rgb(*rgb(hair)); ctx.fill(); ctx.restore()


def chief(ctx, x, y, s, t, m, wave=0.0):
    """Baro başkanı: gri saç, bıyık, lacivert takım, kırmızı kravat."""
    legs(ctx, x, y + 300 * s, s, "#232a3a")
    body(ctx, x, y + 70 * s, s, "#2f3b57")
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s, s)
    ctx.move_to(-30, 0); ctx.line_to(0, 60); ctx.line_to(30, 0); ctx.close_path(); fs(ctx, "#ffffff", 4)
    ctx.move_to(-10, 10); ctx.line_to(10, 10); ctx.line_to(16, 120); ctx.line_to(0, 140); ctx.line_to(-16, 120); ctx.close_path(); fs(ctx, PAL["red"], 3)
    ctx.restore()
    head(ctx, x, y - 30 * s, s, "#e2a97f", m, (0.4, 0), moustache=True, smile=0.8)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    for sg in (-1, 1):
        ell(ctx, sg * 80, -30, 26, 42); ctx.set_source_rgb(*rgb("#c9c4bb")); ctx.fill()
    ctx.restore()
    if wave > 0:
        a = math.sin(t * 9) * 0.3
        arm(ctx, x + 120 * s, y + 90 * s, x + (220 + 30 * a) * s, y - 40 * s, s, "#2f3b57", "#e2a97f")


def plane(ctx, x, y, s, rot=0.0, label=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(rot)
    rrect(ctx, -170, -34, 340, 68, 34); fs(ctx, "#f4f1ea", 6)
    ctx.move_to(-20, 0); ctx.line_to(-90, 130); ctx.line_to(-40, 130); ctx.line_to(60, 0); ctx.close_path(); fs(ctx, PAL["teal"], 5)
    ctx.move_to(-20, 0); ctx.line_to(-90, -130); ctx.line_to(-40, -130); ctx.line_to(60, 0); ctx.close_path(); fs(ctx, PAL["teal"], 5)
    ctx.move_to(-150, 0); ctx.line_to(-200, -80); ctx.line_to(-160, -80); ctx.line_to(-110, 0); ctx.close_path(); fs(ctx, PAL["red"], 5)
    for k in range(5):
        ell(ctx, 30 + k * 26, -6, 8, 9); fs(ctx, "#9fc7d6", 3)
    ctx.restore()
    if label:
        text(ctx, label, x, y + 120 * s, 44, "#ffffff", INK, 8)


def boarding(ctx, x, y, s, t, t0, dest, when, rot=-0.05, torn=0.0):
    """Uçak bileti; torn>0 ise ikiye yırtılır."""
    u = back_out(min(1, max(0, (t - t0) / 0.3)))
    if u <= 0:
        return
    for half in ((0,) if torn <= 0 else (-1, 1)):
        ctx.save(); ctx.translate(x + half * 120 * torn, y + abs(half) * 80 * torn); ctx.scale(s * u, s * u)
        ctx.rotate(rot + half * 0.35 * torn)
        if torn > 0:
            ctx.rectangle(-400 if half < 0 else 0, -200, 400, 400); ctx.clip()
        rrect(ctx, -380, -150, 760, 300, 26); fs(ctx, PAL["cream"], 7)
        ctx.rectangle(-380, -150, 760, 80); ctx.set_source_rgb(*rgb(PAL["navy"])); ctx.fill()
        text(ctx, "✈ BİNİŞ KARTI", 0, -95, 40, "#ffffff", None)
        text(ctx, dest, -40, 10, 84, PAL["red"], None)
        text(ctx, when, -40, 100, 40, INK, None)
        for k in range(8):
            ctx.rectangle(250, -55 + k * 22, 90, 10); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
        ctx.restore()


def map_bg(ctx, t):
    bg_flat(ctx, "#bfd8d2")
    ctx.set_source_rgb(*rgb("#e8d9b0"))
    for cx, cy, rx, ry in ((300, 700, 420, 300), (760, 520, 360, 260), (650, 1050, 420, 260), (260, 1200, 220, 160)):
        ell(ctx, cx, cy, rx, ry); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.06)


def pin(ctx, x, y, lab, t, t0):
    u = back_out(min(1, max(0, (t - t0) / 0.3)))
    if u <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
    ctx.move_to(0, 0); ctx.curve_to(-60, -70, -50, -130, 0, -130); ctx.curve_to(50, -130, 60, -70, 0, 0); fs(ctx, PAL["red"], 5)
    ell(ctx, 0, -95, 18, 18); fs(ctx, "#ffffff", 3)
    ctx.restore()
    text(ctx, lab, x, y + 60, 46, "#ffffff", INK, 8)


def hall_bg(ctx, t, banner="BAROLAR BİRLİĞİ YEMEĞİ", wall="#6b2d2a"):
    """Baro yemeği salonu: avize, uzun masa, pankart."""
    bg_flat(ctx, wall)
    for k in range(0, W, 110):
        ctx.rectangle(k, 0, 55, 1250); ctx.set_source_rgba(0.5, 0.15, 0.12, 0.5); ctx.fill()
    rrect(ctx, 140, 200, 800, 120, 16); fs(ctx, PAL["cream"], 6)
    text(ctx, banner, 540, 278, 46, PAL["navy"], None)
    for cx in (220, 860):   # avize
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(4); ctx.move_to(cx, 0); ctx.line_to(cx, 420); ctx.stroke()
        for k in range(5):
            ell(ctx, cx - 80 + k * 40, 440, 14, 22); fs(ctx, "#ffe8a0", 3)
    ctx.rectangle(0, 1250, W, 670); ctx.set_source_rgb(*rgb("#4a2a1e")); ctx.fill()
    hatch(ctx, 0, 0, W, H, 0.05)


def table(ctx, y, t, plates=6):
    rrect(ctx, -20, y, W + 40, 90, 10); fs(ctx, "#f6f2e8", 6)
    ctx.rectangle(-20, y + 90, W + 40, 260); ctx.set_source_rgb(*rgb("#e9e2d2")); ctx.fill()
    for k in range(plates):
        px = 90 + k * (900 / max(1, plates - 1))
        ell(ctx, px, y + 40, 60, 20); fs(ctx, "#ffffff", 4)
        rrect(ctx, px + 50, y - 60, 16, 80, 6); fs(ctx, "#b8d6dd", 3)


def phone_screen(ctx, t, ts, tok):
    def fn(c):
        c.set_source_rgb(*rgb("#f4f4f4")); c.paint()
        ell(c, 0, -170, 70, 70); fs(c, "#d9c29a", 4)
        text(c, "Ünzile", 0, -60, 44, INK, None)
        if t < tok:
            rrect(c, -120, 20, 240, 80, 40); fs(c, "#3b82f6", 4)
            text(c, "İstek gitti", 0, 72, 34, "#ffffff", None)
            for k in range(3):
                ell(c, -40 + k * 40, 170, 12 * (1 + 0.4 * math.sin(t * 8 + k)), 12); c.set_source_rgb(*rgb("#9a9a9a")); c.fill()
        else:
            rrect(c, -130, 20, 260, 80, 40); fs(c, "#34a853", 4)
            text(c, "✓ KABUL", 0, 72, 38, "#ffffff", None)
    return fn


def studio(ctx, t, laugh=0.0):
    studio_bg(ctx); audience(ctx, t, laugh)


