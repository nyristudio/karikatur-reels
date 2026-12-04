import json, math, subprocess, sys, wave, random
import numpy as np
import cairo
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from toon import *

FPS = 30
END = 35.7
SRC = "/home/claude/clips/c3/src.mp4"

segs = json.load(open("/home/claude/clips/c3/tr.json"))
words = []
for s in segs:
    for a, b, w in s["w"]:
        words.append([a, b, w.strip()])
merged = []
for w in words:
    if w[2].startswith("'") and merged:
        merged[-1][2] += w[2]; merged[-1][1] = w[1]
    else:
        merged.append(w)
words = merged
FIX = {"kepsler": "capsler", "saklı": "Saklıköy'ün", "köyün": "", "Onu": "O", "sessizleyin": "sessize alın", "atmayı": "atmış,", "Anlayın": "Ama"}
for w in words:
    if w[2].rstrip(".,?!") in FIX:
        tail = w[2][len(w[2].rstrip(".,?!")):]
        w[2] = FIX[w[2].rstrip(".,?!")] + (tail if FIX[w[2].rstrip(".,?!")] else "")
words = [w for w in words if w[2]]
CHUNKS = caption_chunks(words, 4, 1.6)


def wt(tok, after=0):
    for a, b, w in words:
        if a >= after - 0.05 and w.lower().strip(".,?!").startswith(tok.lower()):
            return a
    raise KeyError(tok)

subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-ar", "16000", "-ac", "1", "/tmp/env3.wav"], check=True)
w_ = wave.open("/tmp/env3.wav"); A = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).astype(np.float32) / 32768
hop = 16000 // FPS; nfr = int(END * FPS) + 1
E = np.array([np.sqrt(np.mean(A[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(nfr)])
E = np.clip((E - np.percentile(E, 30)) / (np.percentile(E, 97) - np.percentile(E, 30) + 1e-9), 0, 1)
E = np.convolve(E, [0.3, 0.4, 0.3], "same")
talk = np.zeros(nfr)
for a, b, w in words:
    talk[int(a * FPS):int(b * FPS) + 1] = 1
E *= talk


def M(t):
    return float(E[min(nfr - 1, int(t * FPS))])

SKIN = "#f2c29b"


# ------------------------------------------------------------------ characters
def narrator(ctx, x, y, s, t, m, look=(0, 0), wave=0.0):
    body(ctx, x, y + 70 * s, s, "#2b2b2b")
    # mic hand
    ctx.save(); ctx.translate(x + 95 * s, y + 40 * s); ctx.scale(s, s); ctx.rotate(-0.4 + wave * math.sin(t * 6) * 0.3)
    rrect(ctx, -10, -80, 20, 70, 8); fs(ctx, "#444444", 4)
    ell(ctx, 0, -95, 22, 26); fs(ctx, "#777777", 4)
    ell(ctx, 0, 0, 26, 24); fs(ctx, SKIN, 4)
    ctx.restore()
    head(ctx, x, y - 30 * s, s, SKIN, m, look, hair="bald", beard=True, smile=0.6)


def ahmet(ctx, x, y, s, t, m, look=(0, 0), wide=1.0, sleepy=0.0, sweat=False, smile=0.0, angry=0.0):
    body(ctx, x, y + 70 * s, s, "#3d7cc9")
    head(ctx, x, y - 30 * s, s, "#e9b48f", m, look, hair="short", moustache=True, wide=wide,
         sleepy=sleepy, smile=smile, angry=angry)
    if sweat:
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1
            ctx.set_source_rgba(0.5, 0.8, 1, 1 - ph)
            ell(ctx, x + 100 * s, y - 80 * s + ph * 120 * s + k * 10, 10 * s, 16 * s); ctx.fill()


def wife(ctx, x, y, s, t, m, look=(0, 0), angry=0.0):
    ell(ctx, x, y - 10 * s, 115 * s, 150 * s); ctx.set_source_rgb(*rgb("#5a3424")); ctx.fill()
    body(ctx, x, y + 70 * s, s, "#c2477a")
    head(ctx, x, y - 30 * s, s, SKIN, m, look, hair="short", angry=angry, blush=True)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.move_to(-95, -10); ctx.curve_to(-100, -138, 100, -138, 95, -10)
    ctx.curve_to(40, -80, -40, -90, -95, -10); ctx.set_source_rgb(*rgb("#5a3424")); ctx.fill()
    ctx.restore()


# ------------------------------------------------------------------ props
def stage(ctx, h):
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgb(0, *rgb("#0e1b4d")); g.add_color_stop_rgb(1, *rgb("#1f3c9e"))
    ctx.set_source(g); ctx.rectangle(0, 0, W, h); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.25)
    for x in range(0, W, 70):
        ctx.rectangle(x, 0, 24, h); ctx.fill()
    ctx.set_source_rgba(1, 1, 0.8, 0.13)
    ctx.move_to(540, 0); ctx.line_to(240, h); ctx.line_to(840, h); ctx.close_path(); ctx.fill()
    ctx.rectangle(0, h - 300, W, 300); ctx.set_source_rgb(*rgb("#3a2618")); ctx.fill()


def phone_frame(ctx, x, y, w, h):
    rrect(ctx, x - 20, y - 20, w + 40, h + 40, 60); fs(ctx, "#1b1b1f", 8)
    rrect(ctx, x, y, w, h, 40); ctx.set_source_rgb(*rgb("#ece5dd")); ctx.fill()
    rrect(ctx, x, y, w, 150, 40); ctx.set_source_rgb(*rgb("#128c7e")); ctx.fill()
    ctx.rectangle(x, y + 100, w, 50); ctx.fill()
    ctx.arc(x + 80, y + 85, 40, 0, 2 * math.pi); fs(ctx, "#ffd23f", 4)
    text(ctx, "🍻", x + 80, y + 100, 1, "#000000", None)
    text(ctx, "BEYLER", x + 140, y + 80, 46, "#ffffff", None, center=False)
    text(ctx, "Ahmet, Murat, Selo, +12", x + 140, y + 125, 28, "#d9f2ee", None, center=False, bold=False)


def chat_msg(ctx, x, y, w, sender, body_txt, appear, t, color="#ffffff", icon=None):
    u = back_out((t - appear) / 0.3)
    if t < appear:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
    hgt = 150 if icon else 120
    rrect(ctx, 0, 0, w, hgt, 24); fs(ctx, color, 4, "#b9b0a6")
    text(ctx, sender, 24, 40, 30, "#c2477a", None, center=False)
    if icon:
        icon(ctx, 24, 55)
        text(ctx, body_txt, 150, 115, 38, INK, None, center=False)
    else:
        text(ctx, body_txt, 24, 95, 40, INK, None, center=False)
    ctx.restore()


def ic_photo(ctx, x, y):
    rrect(ctx, x, y, 100, 80, 10); fs(ctx, "#7fb6c9", 3)
    ctx.move_to(x + 10, y + 70); ctx.line_to(x + 40, y + 35); ctx.line_to(x + 60, y + 55); ctx.line_to(x + 75, y + 40)
    ctx.line_to(x + 92, y + 70); ctx.close_path(); ctx.set_source_rgb(*rgb("#3f8f4a")); ctx.fill()


def ic_caps(ctx, x, y):
    rrect(ctx, x, y, 100, 80, 10); fs(ctx, "#ffffff", 3)
    text(ctx, "😂", x + 50, y + 55, 1, INK, None)
    ctx.set_source_rgb(*rgb(INK)); ctx.rectangle(x + 10, y + 10, 80, 12); ctx.fill(); ctx.rectangle(x + 10, y + 60, 80, 12); ctx.fill()


def ic_video(ctx, x, y):
    rrect(ctx, x, y, 100, 80, 10); fs(ctx, "#333333", 3)
    ctx.move_to(x + 40, y + 22); ctx.line_to(x + 70, y + 40); ctx.line_to(x + 40, y + 58); ctx.close_path()
    ctx.set_source_rgb(1, 1, 1); ctx.fill()


def couch_room(ctx, h, dark=0.0):
    ctx.set_source_rgb(*rgb("#e8d9c0")); ctx.rectangle(0, 0, W, h); ctx.fill()
    ctx.set_source_rgba(0.6, 0.45, 0.3, 0.2)
    for y in range(0, h, 80):
        ctx.rectangle(0, y, W, 6); ctx.fill()
    # window + curtain
    ctx.rectangle(640, 160, 320, 380); fs(ctx, "#bfe6ff", 8)
    cur = dark
    ctx.rectangle(640, 160, 160 * cur, 380); ctx.set_source_rgb(*rgb("#9b2f3f")); ctx.fill()
    ctx.rectangle(960 - 160 * cur, 160, 160 * cur, 380); ctx.fill()
    # couch
    rrect(ctx, 60, 1080, 960, 260, 50); fs(ctx, "#6b8f3e", 8)
    rrect(ctx, 30, 980, 120, 360, 40); fs(ctx, "#5a7a33", 8)
    rrect(ctx, 930, 980, 120, 360, 40); fs(ctx, "#5a7a33", 8)
    if dark > 0:
        ctx.set_source_rgba(0, 0, 0.1, 0.35 * dark); ctx.rectangle(0, 0, W, h); ctx.fill()


def hand_phone(ctx, x, y, s, glow=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -60, -110, 120, 220, 20); fs(ctx, "#1b1b1f", 6)
    rrect(ctx, -48, -95, 96, 185, 12); ctx.set_source_rgb(*rgb("#9fe0c4" if glow else "#444444")); ctx.fill()
    ell(ctx, -60, 60, 40, 34); fs(ctx, "#e9b48f", 5); ell(ctx, 60, 60, 40, 34); fs(ctx, "#e9b48f", 5)
    ctx.restore()


def village_ad(ctx, x, y, w, h, t):
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *rgb("#8fd3ff")); g.add_color_stop_rgb(1, *rgb("#dff3ff"))
    ctx.set_source(g); ctx.rectangle(x, y, w, h); ctx.fill()
    ctx.set_source_rgb(*rgb("#fff3a0")); ctx.arc(x + w - 120, y + 120, 60, 0, 7); ctx.fill()
    for k, col in enumerate(("#7cc36b", "#5fae52")):
        ctx.move_to(x, y + h * 0.6 + k * 60)
        ctx.curve_to(x + w * 0.3, y + h * 0.45 + k * 60, x + w * 0.7, y + h * 0.75 + k * 60, x + w, y + h * 0.55 + k * 60)
        ctx.line_to(x + w, y + h); ctx.line_to(x, y + h); ctx.close_path(); ctx.set_source_rgb(*rgb(col)); ctx.fill()
    # cow
    cx = x + w * 0.35 + math.sin(t * 2) * 20; cy = y + h * 0.72
    ell(ctx, cx, cy, 110, 65); fs(ctx, "#ffffff", 6)
    ell(ctx, cx - 40, cy - 15, 30, 22); ctx.set_source_rgb(*rgb(INK)); ctx.fill()
    ell(ctx, cx + 30, cy + 20, 25, 18); ctx.fill()
    ell(ctx, cx + 120, cy - 40, 45, 38); fs(ctx, "#ffffff", 6)
    ell(ctx, cx + 140, cy - 25, 22, 14); fs(ctx, "#f3a6b3", 4)
    for lx in (-70, -30, 30, 70):
        ctx.rectangle(cx + lx - 10, cy + 50, 20, 60); fs(ctx, "#ffffff", 5)
    # ad text
    rrect(ctx, x + 40, y + 40, 420, 120, 20); fs(ctx, "#ffffff", 5)
    text(ctx, "SAKLIKÖY", x + 250, y + 105, 64, "#2e7d32", None)
    text(ctx, "doğal tatil köyü", x + 250, y + 145, 32, "#555555", None, bold=False)
    ctx.restore()


# ------------------------------------------------------------------ scenes
def sc_stage(ctx, t):
    stage(ctx, H)
    narrator(ctx, 540, 860, 1.6, t, M(t), look=(0.2, 0), wave=1.0)


def sc_chat(ctx, t):
    stage(ctx, H)
    zoom = ease((t - 3.9) / 0.4)
    ctx.save(); ctx.translate(540, 760); ctx.scale(0.6 + 0.4 * zoom, 0.6 + 0.4 * zoom); ctx.translate(-540, -760)
    phone_frame(ctx, 170, 120, 740, 1260)
    chat_msg(ctx, 210, 320, 520, "Murat", "Fotoğraf", wt("fotoğraf", 3.9), t, icon=ic_photo)
    chat_msg(ctx, 350, 500, 520, "Selo", "Caps", wt("capsler", 3.9), t, icon=ic_caps)
    chat_msg(ctx, 210, 680, 520, "Ahmet", "Video", wt("videolar", 3.9), t, icon=ic_video)
    if t > 6.6:
        n = int((t - 6.6) * 8)
        for k in range(min(n, 4)):
            chat_msg(ctx, 210 + (k % 2) * 140, 860 + k * 100, 520, ["Kemal", "Burak", "Hakan", "Murat"][k], "Fotoğraf +" + str(3 + k * 7), 6.6 + k * 0.12, t)
    ctx.restore()


def sc_couch(ctx, t):
    dark = ease((t - wt("yalnızken", 8)) / 1.2)
    couch_room(ctx, H, dark)
    looking = (math.sin(t * 5) > 0) and t < 15.4
    ahmet(ctx, 540, 900, 1.3, t, 0, look=((-0.9 if looking else 0.9), 0), wide=1.15, sweat=t > 12.7)
    hand_phone(ctx, 540, 1150, 1.0)
    msgs = [("Murat", "Beyler sesi kısın", wt("Beyler", 8.1)),
            ("Murat", "Beyler YALNIZKEN açın!", wt("yalnızken", 8)),
            ("Selo", "Beyler kimse yokken bakın", wt("kimse", 12))]
    for k, (snd, txt, ap) in enumerate(msgs):
        chat_msg(ctx, 60 + (k % 2) * 120, 120 + k * 150, 860, snd, txt, ap, t, color="#dcf8c6")


def sc_ad(ctx, t):
    couch_room(ctx, H, 1.0)
    t0 = wt("Saklıköy", 15)
    village_ad(ctx, 90, 120, 900, 620, t)
    rrect(ctx, 90, 120, 900, 620, 10); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(10); ctx.stroke()
    disappointed = t > t0 + 1.2
    ahmet(ctx, 540, 1000, 1.3, t, 0, look=(0, -0.8), wide=0.9 if disappointed else 1.25,
          sleepy=0.5 if disappointed else 0, smile=0.0)
    if disappointed:
        text(ctx, "...", 700, 900, 120, "#ffffff", INK, 12)


def sc_counter(ctx, t):
    ctx.set_source_rgb(*rgb("#141a33")); ctx.paint()
    t0 = 20.4
    v = int(min(1, (t - t0) / 1.5) ** 0.5 * 3482117)
    rrect(ctx, 90, 300, 900, 360, 40); fs(ctx, "#dcf8c6", 8)
    text(ctx, "BEYLER grubunda", 540, 400, 52, "#128c7e", None)
    text(ctx, f"{v:,}".replace(",", ".") + " izlenme", 540, 520, 76, INK, None)
    if t > t0 + 1.2:
        u = back_out((t - t0 - 1.2) / 0.4)
        ctx.save(); ctx.translate(540, 900); ctx.scale(u, u); ctx.rotate(-0.04)
        rrect(ctx, -450, -160, 900, 320, 40); fs(ctx, "#ffffff", 8)
        text(ctx, "Saklıköy'ün resmi", 0, -50, 52, "#2e7d32", None)
        text(ctx, "reklamı: 312 izlenme", 0, 50, 60, INK, None)
        ctx.restore()


def sc_wife(ctx, t):
    ctx.set_source_rgb(*rgb("#f6e7d8")); ctx.paint()
    rrect(ctx, 40, 1240, 1000, 120, 30); fs(ctx, "#8d6e63", 6)
    t0 = 24.4
    ahmet(ctx, 330, 860, 1.05, t, M(t), look=(0.8, 0), wide=1.3, sweat=True)
    wife(ctx, 780, 860, 1.05, t, 0, look=(-0.8, 0), angry=0.6)
    bubble(ctx, 780, 330, 560, 170, (740, 560))
    text(ctx, "Telefonuna bir", 780, 315, 46, INK, None)
    text(ctx, "bakabilir miyim?", 780, 375, 46, INK, None)
    # 10 second timer
    if t > wt("10", 24.4) - 0.2:
        left = max(0, 10 - (t - wt("10", 24.4)) * 2.2)
        rrect(ctx, 120, 520, 420, 120, 60); fs(ctx, "#e8433f", 6)
        text(ctx, f"⏱ 00:{int(left):02d}".replace("⏱ ", ""), 330, 605, 72, "#ffffff", None)


def sc_gallery(ctx, t):
    ctx.set_source_rgb(*rgb("#141a33")); ctx.paint()
    phone_frame(ctx, 170, 120, 740, 1260)
    ctx.save(); rrect(ctx, 170, 270, 740, 1110, 30); ctx.clip()
    ctx.set_source_rgb(1, 1, 1); ctx.rectangle(170, 270, 740, 1110); ctx.fill()
    off = (t * 2200) % 240
    rnd = random.Random(int(t * 2200) // 240)
    for r in range(-1, 6):
        for c in range(3):
            x = 190 + c * 240; y = 290 + r * 240 + off
            col = rnd.choice(["#7fb6c9", "#f3a6b3", "#ffd23f", "#9fe0c4", "#c7b3f0"])
            rrect(ctx, x, y, 220, 220, 16); ctx.set_source_rgb(*rgb(col)); ctx.fill()
    ctx.restore()
    text(ctx, "GALERİ TARANIYOR...", 540, 1450, 56, "#ffd23f", INK, 10)
    # Ahmet's sweating face corner
    ahmet(ctx, 150, 1300, 0.7, t, M(t), look=(0.6, -0.6), wide=1.3, sweat=True)


def sc_final(ctx, t):
    ctx.set_source_rgb(*rgb("#f6e7d8")); ctx.paint()
    s = 1.0 + ease((t - 32.9) / 1.5) * 0.9
    ctx.save(); ctx.translate(540, 900); ctx.scale(s, s); ctx.translate(-540, -900)
    ahmet(ctx, 540, 900, 1.5, t, M(t), look=(math.sin(t * 14), 0), wide=1.35, sweat=True)
    ctx.restore()
    if t > wt("Sildik", 32.5):
        text(ctx, "SİLDİK Mİ?", 540, 330, 96, "#e8433f", INK, 14)
    if t > wt("Sildik", 32.5) + 1.1:
        text(ctx, "DURUYOR MU?!", 540, 450, 96, "#ffd23f", INK, 14)


def frame(ctx, t):
    if t < 3.9:
        sc_stage(ctx, t)
    elif t < 8.1:
        sc_chat(ctx, t)
    elif t < 15.4:
        sc_couch(ctx, t)
    elif t < 20.4:
        sc_ad(ctx, t)
    elif t < 24.4:
        sc_counter(ctx, t)
    elif t < 30.0:
        sc_wife(ctx, t)
    elif t < 32.9:
        sc_gallery(ctx, t)
    else:
        sc_final(ctx, t)
    # hook card (first 3s)
    if t < 3.0:
        a = 1 if t < 2.6 else (3.0 - t) / 0.4
        u = back_out(t / 0.35)
        ctx.save(); ctx.translate(540, 260); ctx.scale(u, u)
        rrect(ctx, -480, -120, 960, 240, 36); ctx.set_source_rgba(1, 0.97, 0.88, a); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, a); ctx.set_line_width(8); rrect(ctx, -480, -120, 960, 240, 36); ctx.stroke()
        text(ctx, "\"Beyler yalnızken açın\"", 0, -20, 58, "#e8433f", None)
        text(ctx, "dedikleri video neydi?", 0, 60, 52, INK, None)
        ctx.restore()
    # progress bar
    ctx.set_source_rgb(*rgb("#ffd23f")); ctx.rectangle(0, 0, W * min(1, t / END), 14); ctx.fill()
    # captions
    cy = 1560
    for ch in CHUNKS:
        if ch[0] <= t < ch[1]:
            karaoke(ctx, t, ch, cy, 64); break
    # signature last second + loop flash to stage
    if t > END - 1.0:
        text(ctx, "@cizgikesitai", 540, 1760, 40, "#ffffff", INK, 8)
    if t > END - 0.25:
        ctx.set_source_rgba(1, 1, 1, (t - (END - 0.25)) / 0.25); ctx.paint()


def main():
    if sys.argv[1] == "preview":
        surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        for tm in map(float, sys.argv[2:]):
            ctx = cairo.Context(surf); frame(ctx, tm); surf.write_to_png(f"/home/claude/clips/c3/pv_{tm:06.2f}.png")
        return
    out = sys.argv[1]
    n = int(END * FPS)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", SRC, "-map", "0:v", "-map", "1:a", "-t", str(END),
           "-af", f"afade=t=out:st={END - 0.3}:d=0.3",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    for i in range(n):
        ctx = cairo.Context(surf); frame(ctx, i / FPS); surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); sys.exit(p.wait())


main()
