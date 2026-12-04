import json, math, subprocess, sys, wave, random
import numpy as np
import cairo
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__file__), "../../araclar"))
from toon import *

FPS = 30
END = 113.7
SRC = "/home/claude/clips/c1/src.mp4"

# ---------------------------------------------------------------- transcript
segs = json.load(open("/home/claude/clips/c1/tr2.json"))
words = []
for s in segs:
    for a, b, w in s["w"]:
        if a < END:
            words.append([a, b, w.strip()])
merged = []
for w in words:
    if w[2].startswith("'") and merged:
        merged[-1][2] += w[2]; merged[-1][1] = w[1]
    else:
        merged.append(w)
words = merged
FIX = {"Biranesi'nde": "Birahanesi'nde", "duyan.": "duyayım.", "etmeyleme,": "etme eyleme,",
       "etmeyleme": "etme eyleme", "uyuyun": "uyuyor", "indirim": "indiririm", "anasını": "a**sını",
       "siksem": "s**sem", "götüne": "g*tüne", "nana": "anam,", "Türkcell'lerden": "Turkcell'lilerden"}
for w in words:
    for k, v in FIX.items():
        if w[2].rstrip(".,?!") == k.rstrip(".,?!") or k.rstrip(".,?!") in w[2]:
            w[2] = w[2].replace(k.rstrip(".,?!"), v.rstrip(".,?!"))
CHUNKS = caption_chunks(words, 4, 1.7)


def wt(token, after):
    for a, b, w in words:
        if a >= after - 0.05 and w.lower().strip(".,?!").startswith(token.lower()):
            return a
    raise KeyError(token)

# speaker switches C=Cem, H=Hasan, M=anne, B=both laughing
SPK = [(0, "C"), (wt("oğlum", 7), "M"), (10.38, "C"),
       (wt("Nereye", 34), "H"), (wt("Hale", 34), "C"), (wt("Ne", 36), "H"), (wt("Abi", 38.3), "C"),
       (wt("Yok", 39), "H"), (wt("Abi", 43), "C"), (wt("Kardeş", 47), "H"), (50.2, "C"),
       (wt("Kardeş", 59), "H"), (wt("Bak", 62), "C"), (wt("Sen", 65.5), "H"), (wt("O", 67.3), "C"),
       (wt("Ahmet", 72.3), "H"), (78.0, "C"),
       (87.6, "C"), (wt("Hay", 89), "H"), (95.3, "B"), (99.0, "H"), (wt("Dedim", 100.5), "C"),
       (wt("Niye", 101.9), "H"), (wt("Dedim", 103.7), "C"), (wt("E", 106.7), "H")]


def speaker(t):
    cur = "C"
    for st, s in SPK:
        if t >= st:
            cur = s
    return cur

# ---------------------------------------------------------------- audio envelope
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-ar", "16000", "-ac", "1", "/tmp/env.wav"], check=True)
w_ = wave.open("/tmp/env.wav"); A = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).astype(np.float32) / 32768
hop = 16000 // FPS
nfr = int(END * FPS) + 1
E = np.array([np.sqrt(np.mean(A[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(nfr)])
# voice band-ish normalize
E = np.clip((E - np.percentile(E, 30)) / (np.percentile(E, 97) - np.percentile(E, 30)), 0, 1)
E = np.convolve(E, [0.3, 0.4, 0.3], "same")
# only talk while a word is active
talk = np.zeros(nfr)
for a, b, w in words:
    talk[int(a * FPS):int(b * FPS) + 1] = 1
E = E * talk


def M(t):
    return float(E[min(nfr - 1, int(t * FPS))])

SKIN = "#f2c29b"
GREEN = "#6b7a40"


# ---------------------------------------------------------------- backgrounds / panels
def panel(ctx, y0, h, fn, t):
    ctx.save(); ctx.rectangle(0, y0, W, h); ctx.clip(); ctx.translate(0, y0)
    fn(ctx, t, h)
    ctx.restore()
    ctx.rectangle(0, y0, W, h); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(10); ctx.stroke()


def bg_beerhall(ctx, h):
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgb(0, *rgb("#7a3e1d")); g.add_color_stop_rgb(1, *rgb("#c47a3a"))
    ctx.set_source(g); ctx.rectangle(0, 0, W, h); ctx.fill()
    for lx in (220, 540, 860):  # hanging lamps
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(4); ctx.move_to(lx, 0); ctx.line_to(lx, 110); ctx.stroke()
        ctx.arc(lx, 150, 50, math.pi, 2 * math.pi); fs(ctx, "#2e5d4b", 5)
        ctx.set_source_rgba(1, 0.9, 0.5, 0.25); ell(ctx, lx, 260, 140, 120); ctx.fill()
    ctx.rectangle(60, 240, 300, 120); fs(ctx, "#3b2215", 6)
    text(ctx, "BİRAHANE", 210, 320, 46, "#ffd77a", INK, 8)


def bg_kitchen(ctx, h):
    ctx.set_source_rgb(*rgb("#cfe3c8")); ctx.rectangle(0, 0, W, h); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.4)
    for x in range(0, W, 90):
        for y in range(0, h, 90):
            ctx.rectangle(x + 4, y + 4, 82, 82); ctx.fill()
    ctx.rectangle(700, 120, 260, 200); fs(ctx, "#bfe6ff", 8)
    ctx.move_to(830, 120); ctx.line_to(830, 320); ctx.stroke()
    # wall phone cabinet
    ctx.rectangle(0, h - 160, W, 160); fs(ctx, "#a8754a", 6)


def bg_dorm(ctx, h, t):
    ctx.set_source_rgb(*rgb("#1c2340")); ctx.rectangle(0, 0, W, h); ctx.fill()
    ctx.rectangle(760, 90, 220, 260); fs(ctx, "#2b3866", 8)
    ctx.set_source_rgb(*rgb("#f4f1c9")); ctx.arc(870, 190, 50, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgb(*rgb("#2b3866")); ctx.arc(895, 175, 46, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(8)
    ctx.move_to(870, 90); ctx.line_to(870, 350); ctx.move_to(760, 220); ctx.line_to(980, 220); ctx.stroke()
    # bunk bed
    ctx.set_source_rgb(*rgb("#5c6680"))
    for bx in (40, 340):
        ctx.rectangle(bx, 300, 14, h); ctx.fill()
    ctx.rectangle(40, 330, 314, 26); ctx.fill()
    ell(ctx, 200, 312, 140, 30); ctx.set_source_rgb(*rgb("#40486b")); ctx.fill()
    zz(ctx, 230, 290, t)


def bg_bedroom(ctx, h, lamp):
    ctx.set_source_rgb(*rgb("#232a4d")); ctx.rectangle(0, 0, W, h); ctx.fill()
    if lamp > 0:
        g = cairo.RadialGradient(170, 330, 10, 170, 330, 700)
        g.add_color_stop_rgba(0, 1, 0.9, 0.55, 0.55 * lamp); g.add_color_stop_rgba(1, 1, 0.9, 0.55, 0)
        ctx.set_source(g); ctx.rectangle(0, 0, W, h); ctx.fill()
    # lamp
    ctx.rectangle(120, 380, 100, 140); fs(ctx, "#6d4c3d", 5)
    ctx.move_to(110, 380); ctx.line_to(230, 380); ctx.line_to(200, 300); ctx.line_to(140, 300); ctx.close_path()
    fs(ctx, "#ffe49a" if lamp > 0.5 else "#8b7d5a", 5)
    # headboard
    rrect(ctx, 260, 250, 760, 300, 40); fs(ctx, "#7b4e36", 7)


def cem(ctx, x, y, s, t, m, look=(0, 0), phone=True, smile=0.0, closed=False, beer=False, shake=0.0):
    dx = math.sin(t * 40) * shake * 6
    body(ctx, x + dx, y + 70 * s, s, GREEN)
    # collar
    ctx.save(); ctx.translate(x + dx, y + 70 * s); ctx.scale(s, s)
    ctx.move_to(-40, 0); ctx.line_to(0, 40); ctx.line_to(40, 0); fs(ctx, "#56622f", 5); ctx.restore()
    head(ctx, x + dx, y - 30 * s, s, SKIN, m, look, closed=closed, cap=True, smile=smile, blush=smile > 0.5)
    if phone:
        phone_hand(ctx, x + dx + 100 * s, y - 20 * s, s, 1, "#2f3640", SKIN)


def hasan(ctx, x, y, s, t, m, look=(0, 0), sleepy=0.0, angry=0.0, closed=False, phone=True, shake=0.0, wide=1.0, smile=0.0):
    dx = math.sin(t * 40) * shake * 6
    body(ctx, x + dx, y + 70 * s, s, "#8fb3d9", stripes="#6d93bf")
    head(ctx, x + dx, y - 30 * s, s, "#efb98f", m, look, closed=closed, angry=angry, sleepy=sleepy,
         hair="bald", moustache=True, wide=wide, smile=smile)
    if phone:
        phone_hand(ctx, x + dx - 100 * s, y - 20 * s, s, -1, "#7a7f87", "#efb98f")


def anne(ctx, x, y, s, t, m):
    body(ctx, x, y + 70 * s, s, "#9b5fa8")
    head(ctx, x, y - 30 * s, s, SKIN, m, (0.5, -0.2), scarf="#e7a6c9", smile=0.2)
    # corded phone
    ctx.save(); ctx.translate(x - 105 * s, y - 20 * s); ctx.scale(s, s); ctx.rotate(-0.3)
    rrect(ctx, -20, -70, 40, 140, 18); fs(ctx, "#d9d2c3", 5); ctx.restore()
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(4)
    ctx.move_to(x - 110 * s, y + 50 * s)
    for k in range(12):
        ctx.rel_curve_to(-10, 10, 10, 20, 0, 22)
    ctx.stroke()


def bed_cover(ctx, y, wife=True, t=0):
    if wife:
        ell(ctx, 780, y - 40, 150, 80); fs(ctx, "#d48aa6", 6)
        ctx.set_source_rgb(*rgb("#4a2a22")); ell(ctx, 700, y - 90, 60, 50); ctx.fill()
        zz(ctx, 860, y - 140, t)
    ctx.move_to(240, y); ctx.curve_to(400, y - 60, 900, y - 60, 1080, y - 20); ctx.line_to(1080, y + 400); ctx.line_to(240, y + 400); ctx.close_path()
    fs(ctx, "#e8e1d0", 7)
    ctx.set_source_rgba(0.6, 0.5, 0.4, 0.4)
    for k in range(4):
        ctx.arc(400 + k * 160, y + 120, 18, 0, 2 * math.pi); ctx.fill()


def timer_badge(ctx, x, y, secs, done):
    rrect(ctx, x - 170, y - 50, 340, 100, 50); fs(ctx, "#2ecc71" if done else "#ffffff", 6)
    mm = int(secs // 60); ss = int(secs % 60)
    text(ctx, f"⏱ {mm:02d}:{ss:02d}" if False else f"{mm:02d}:{ss:02d}", x + 20, y + 20, 56, INK if not done else "#ffffff", None)
    ctx.set_source_rgb(*rgb(INK)); ctx.arc(x - 110, y, 26, 0, 2 * math.pi); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(x - 110, y); ctx.line_to(x - 110, y - 16); ctx.move_to(x - 110, y); ctx.line_to(x - 98, y + 6); ctx.stroke()


# ---------------------------------------------------------------- scenes
def sc_beer(ctx, t, h):
    bg_beerhall(ctx, h)
    s = speaker(t)
    cem(ctx, 540, 640, 1.25, t, M(t) if s == "C" else 0, look=(0.3, 0.3), phone=False, smile=0.6)
    # table
    ctx.rectangle(-20, 960, W + 40, 60); fs(ctx, "#5a3420", 7)
    ctx.rectangle(-20, 1020, W + 40, h); ctx.set_source_rgb(*rgb("#3b2215")); ctx.fill()
    # beer mug
    ctx.rectangle(720, 760, 130, 200); fs(ctx, "#f2b632", 6)
    ell(ctx, 785, 760, 75, 30); fs(ctx, "#fffaf0", 6)
    ctx.arc(870, 860, 45, -math.pi / 2, math.pi / 2); ctx.set_line_width(18); ctx.set_source_rgb(*rgb(INK)); ctx.stroke()
    # phone on table buzzing
    buzz = math.sin(t * 60) * 6 if (t % 1.2) < 0.6 else 0
    ctx.save(); ctx.translate(300 + buzz, 930); ctx.rotate(-0.2)
    rrect(ctx, -50, -30, 100, 60, 12); fs(ctx, "#2f3640", 5)
    ctx.restore()
    if (t % 1.2) < 0.6:
        rrect(ctx, 150, 790, 300, 80, 30); fs(ctx, "#ffffff", 5)
        text(ctx, "EV arıyor...", 300, 845, 40, INK, None)


def sc_mom(ctx, t, h):
    bg_kitchen(ctx, h)
    anne(ctx, 480, 470, 1.25, t, M(t) if speaker(t) == "M" else 0)
    ell(ctx, 330, 220, 30, 30) if False else None


def sc_cem_beer_phone(ctx, t, h):
    bg_beerhall(ctx, h)
    cem(ctx, 540, 470, 1.2, t, M(t) if speaker(t) == "C" else 0, look=(-0.4, -0.3))


def sc_ad(ctx, t, h, t0):
    # city wall with big ad
    ctx.set_source_rgb(*rgb("#8ec5e8")); ctx.rectangle(0, 0, W, h); ctx.fill()
    ctx.set_source_rgb(*rgb("#d9c7a8")); ctx.rectangle(0, 1250, W, h); ctx.fill()
    u = back_out((t - t0) / 0.6)
    ctx.save(); ctx.translate(540, 520); ctx.scale(u, u)
    rrect(ctx, -470, -380, 940, 700, 30); fs(ctx, "#ffd23f", 10)
    text(ctx, "GECE SÜPER", 0, -270, 72, "#e8433f", INK, 10)
    text(ctx, "KAMPANYA!", 0, -185, 72, "#e8433f", INK, 10)
    # phone graphic
    rrect(ctx, -380, -120, 210, 380, 30); fs(ctx, "#2f3640", 8)
    ctx.set_source_rgb(*rgb("#9fd3ff")); ctx.rectangle(-350, -80, 150, 150); ctx.fill()
    text(ctx, "5 DK", 120, -40, 110, "#ffffff", INK, 12)
    text(ctx, "KONUŞ", 120, 60, 80, "#ffffff", INK, 10)
    text(ctx, "= 5 KONTÜR", 120, 190, 76, "#2ecc71", INK, 10)
    ctx.restore()
    # Cem looking up
    idea = t > wt("5", 25.3) - 0.2
    cem(ctx, 300 if not idea else 330, 1450, 1.0, t, M(t), look=(0.6, -0.8), phone=False, smile=1.0 if idea else 0.2)
    if idea:
        v = back_out((t - 25.2) / 0.4)
        ctx.save(); ctx.translate(560, 1230); ctx.scale(v, v)
        ctx.arc(0, 0, 60, 0, 2 * math.pi); fs(ctx, "#fff27a", 7)
        ctx.rectangle(-25, 55, 50, 40); fs(ctx, "#9a9a9a", 6)
        ctx.set_source_rgb(*rgb("#ffb800")); ctx.set_line_width(8)
        for k in range(8):
            a = k * math.pi / 4
            ctx.move_to(math.cos(a) * 80, math.sin(a) * 80); ctx.line_to(math.cos(a) * 110, math.sin(a) * 110); ctx.stroke()
        ctx.restore()


def sc_clock_card(ctx, t, t0, title):
    ctx.set_source_rgb(*rgb("#141a33")); ctx.paint()
    random.seed(3)
    for _ in range(60):
        x, y = random.uniform(0, W), random.uniform(0, H)
        ctx.set_source_rgba(1, 1, 1, 0.5 + 0.5 * math.sin(t * 3 + x)); ctx.arc(x, y, 3, 0, 2 * math.pi); ctx.fill()
    u = back_out((t - t0) / 0.5)
    ctx.save(); ctx.translate(540, 700); ctx.scale(u, u)
    clock(ctx, 0, 0, 230, 3, 30)
    ctx.restore()
    text(ctx, title, 540, 1150, 90, "#ffd23f", INK, 12)


def call_top(ctx, t, h, laugh=False):
    bg_dorm(ctx, h, t)
    s = speaker(t)
    m = M(t) if s in ("C", "B") else 0
    cem(ctx, 560, 470, 1.15, t, m, look=(0.5, 0), smile=1.0 if (s == "C" or laugh) else 0.4,
        closed=laugh, shake=1.0 if laugh else 0)
    text(ctx, "CEM", 120, 90, 48, "#ffd23f", INK, 8, center=False)


def call_bottom(ctx, t, h, t_answer, angry_from=1e9, laugh=False, hang=1e9, wife=True):
    lamp = ease((t - t_answer) / 0.2)
    bg_bedroom(ctx, h, lamp)
    s = speaker(t)
    m = M(t) if s in ("H", "B") else 0
    awake = t > t_answer
    angry = 1.0 if (t > angry_from and not laugh) else 0
    sleepy = 0 if not awake else max(0, 0.55 - (t - t_answer) * 0.05) if angry == 0 else 0
    hasan(ctx, 520, 470, 1.1, t, m, look=(-0.4, 0), sleepy=sleepy, angry=angry,
          closed=(not awake) or laugh, phone=awake and t < hang, shake=1.0 if laugh else 0, smile=1.0 if laugh else 0)
    bed_cover(ctx, 640, wife, t)
    if not awake:
        # ringing phone on nightstand
        if (t % 0.8) < 0.4:
            text(ctx, "ZIRRR!", 170, 270, 52, "#ffd23f", INK, 8)
    text(ctx, "HASAN ABİ", 120, 90, 48, "#9fd3ff", INK, 8, center=False)


def thought_truck(ctx, t, t0, t1, x, y):
    if not (t0 - 0.1 < t < t1 + 0.3):
        return
    u = back_out((t - t0) / 0.4) if t < t1 else max(0.01, 1 - (t - t1) / 0.3)
    ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
    bubble(ctx, 0, 0, 520, 330, (230, 150))
    ctx.save(); ctx.rectangle(-250, -155, 500, 310); ctx.clip()
    ctx.set_source_rgb(*rgb("#9b9b9b")); ctx.rectangle(-260, 60, 520, 100); ctx.fill()
    truck(ctx, -40 + math.sin(t) * 20, 110, 0.6, t)
    ctx.restore(); ctx.restore()


def phone_contact(ctx, t, t0):
    ctx.set_source_rgb(*rgb("#1c2340")); ctx.paint()
    u = back_out((t - t0) / 0.5)
    ctx.save(); ctx.translate(540, 980); ctx.scale(u, u)
    rrect(ctx, -280, -560, 560, 1120, 70); fs(ctx, "#2f3640", 10)
    rrect(ctx, -240, -470, 480, 640, 20); fs(ctx, "#cfe8c4", 6)
    text(ctx, "YENİ KİŞİ", 0, -390, 50, INK, None)
    n = "PORTAKALCI"
    k = int(max(0, min(len(n), (t - t0 - 0.3) / 0.12)))
    text(ctx, n[:k] + ("|" if (t * 3) % 1 < 0.5 else ""), 0, -200, 64, "#d35400", None)
    orange(ctx, 0, -40, 70)
    for r in range(3):
        for c in range(3):
            rrect(ctx, -180 + c * 130, 230 + r * 95, 100, 70, 18); fs(ctx, "#4a5260", 4)
    ctx.restore()


def sc_window(ctx, t, h, t0):
    ctx.set_source_rgb(*rgb("#232a4d")); ctx.rectangle(0, 0, W, h); ctx.fill()
    # window frame showing street
    ctx.rectangle(80, 80, 920, 560); fs(ctx, "#101628", 10)
    ctx.save(); ctx.rectangle(80, 80, 920, 560); ctx.clip()
    ctx.set_source_rgb(*rgb("#3c4766")); ctx.rectangle(80, 480, 920, 160); ctx.fill()
    x = 1300 - (t - t0) * 520
    truck(ctx, x, 600, 0.75, t)
    ctx.restore()
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(12)
    ctx.move_to(540, 80); ctx.line_to(540, 640); ctx.stroke()
    hasan(ctx, 540, 900, 1.35, t, M(t), look=(0.6, -0.4), wide=1.25, phone=True)


def frame(ctx, t):
    ctx.set_source_rgb(0, 0, 0); ctx.paint()
    TOP, MID, BOT = (0, 860), (860, 200), (1060, 860)
    if t < 7.3:
        panel(ctx, 0, H, sc_beer, t)
    elif t < 15.0:
        panel(ctx, *TOP, sc_mom, t)
        panel(ctx, *BOT, sc_cem_beer_phone, t)
    elif t < 29.9:
        panel(ctx, 0, H, lambda c, tt, h: sc_ad(c, tt, h, 15.0), t)
    elif t < 31.6:
        sc_clock_card(ctx, t, 29.9, "GECE 03:30")
    elif t < 78.0:
        panel(ctx, *TOP, lambda c, tt, h: call_top(c, tt, h), t)
        panel(ctx, *BOT, lambda c, tt, h: call_bottom(c, tt, h, 31.9, angry_from=59.4, hang=77.0), t)
        thought_truck(ctx, t, 43.0, 46.6, 300, 290)
        thought_truck(ctx, t, 50.2, 57.6, 300, 290)
        # call timer
        if t > 32.0:
            secs = min(300, (t - 32.0) / (wt("Baktım", 68) + 0.6 - 32.0) * 300)
            timer_badge(ctx, 820, 790, secs, secs >= 300)
            if secs >= 300:
                v = back_out((t - wt("Baktım", 68) - 0.6) / 0.4)
                ctx.save(); ctx.translate(800, 650); ctx.scale(v, v)
                text(ctx, "+5 KONTÜR!", 0, 0, 70, "#2ecc71", INK, 12); ctx.restore()
        if t > 77.0:
            text(ctx, "*KLİK*", 540, 1350, 100, "#ff5a4f", INK, 14)
    elif t < 82.6:
        phone_contact(ctx, t, 78.0)
    elif t < 87.6:
        sc_clock_card(ctx, t, 82.6, "1 HAFTA SONRA...")
        text(ctx, "Gece 03:30", 540, 1260, 60, "#ffffff", INK, 10)
    elif t < 110.3:
        laugh = 95.3 <= t < 99.0
        panel(ctx, *TOP, lambda c, tt, h: call_top(c, tt, h, laugh), t)
        panel(ctx, *BOT, lambda c, tt, h: call_bottom(c, tt, h, 88.0, angry_from=89.4, laugh=laugh, wife=True), t)
        if laugh:
            text(ctx, "HAHAHAHA", 540, 1000 if False else 300 + 0, 0.1, "#ffffff", None)
    else:
        panel(ctx, 0, H, lambda c, tt, h: sc_window(c, tt, h, 110.3), t)
    # captions: middle band for split scenes, lower for full scenes
    cy = 975
    if t < 7.3: cy = 1250
    elif 29.9 <= t < 31.6 or 82.6 <= t < 87.6: cy = 1450
    elif 78.0 <= t < 82.6: cy = 1640
    elif t >= 110.3: cy = 1500
    for ch in CHUNKS:
        if ch[0] <= t < ch[1]:
            karaoke(ctx, t, ch, cy, 62)
            break
    if t < 0.25:
        ctx.set_source_rgba(0, 0, 0, 1 - t / 0.25); ctx.paint()


def main():
    if sys.argv[1] == "preview":
        surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        for tm in map(float, sys.argv[2:]):
            ctx = cairo.Context(surf); frame(ctx, tm); surf.write_to_png(f"/home/claude/clips/c1/pv_{tm:06.2f}.png")
        return
    out = sys.argv[1]
    n = int(END * FPS)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", SRC, "-map", "0:v", "-map", "1:a", "-t", str(END),
           "-af", f"afade=t=out:st={END - 0.4}:d=0.4",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    for i in range(n):
        ctx = cairo.Context(surf); frame(ctx, i / FPS); surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); sys.exit(p.wait())


main()
