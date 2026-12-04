"""002 — Ev Taşıma (nakliyeciler). Kaynak: @standupkomedi70 TikTok 7525533555402001682.
Kurgu: soğuk açılış (final cümlesi) → geri sarma → hikâye (ölü hava kırpılmış) → döngü sonu."""
import json, math, subprocess, sys, wave, random, os
import numpy as np
import cairo
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../araclar"))
from toon import *

FPS = 30
CLIP = "/home/claude/clips/c2"
SRC = f"{CLIP}/src.mp4"
EDIT = f"{CLIP}/edit.wav"

# ---------------------------------------------------------------- source words + edit list
SW = [tuple(w) for w in json.load(open(f"{CLIP}/words_src.json"))]
FIX = {"tabii": "tabii", "alemsin?": "alemsin?"}


def sidx(tok, after):
    for i, (a, b, w) in enumerate(SW):
        if a >= after - 0.05 and w.lower().strip(" .,?!").startswith(tok.lower()):
            return i
    raise KeyError(tok)

# cold open: "Dedi ki abi biz sana üzülüyoruz."
i0 = sidx("Dedi", 58.5)
COLD = (SW[i0][0] - 0.05, SW[i0 + 5][1] + 0.25)
REW = 0.6  # rewind gap (silence)
# main story: from "O dönemde" to end with laughter tail; shrink gaps > 0.7 s
main_words = [w for w in SW if w[0] >= 3.4]
segs = []
st = main_words[0][0] - 0.08
for k in range(len(main_words) - 1):
    a, b = main_words[k][1], main_words[k + 1][0]
    lim = 1.1 if main_words[k + 1][2].strip().startswith("Niye") else 0.7
    if b - a > lim:
        keep_after = 0.75 if lim > 1 else 0.25
        segs.append((st, a + keep_after)); st = b - (0.3 if lim > 1 else 0.12)
segs.append((st, min(70.0, main_words[-1][1] + 1.4)))
PIECES = [COLD, None] + segs  # None = rewind


def build_timeline():
    out, t = [], 0.0
    for p in PIECES:
        if p is None:
            out.append((t, t + REW, None)); t += REW
        else:
            out.append((t, t + p[1] - p[0], p)); t += p[1] - p[0]
    return out, t

TL, END = build_timeline()
T_REW0 = TL[1][0]; T_STORY = TL[2][0]


def map_src(x, pieces=TL[2:]):
    for t0, t1, p in pieces:
        if p[0] - 1e-3 <= x <= p[1] + 1e-3:
            return t0 + x - p[0]
    return None

words = []
for a, b, w in SW:
    if COLD[0] <= a < COLD[1]:
        words.append([a - COLD[0], b - COLD[0], w.strip()])
for a, b, w in main_words:
    ma = map_src(a); mb = map_src(b)
    if ma is not None:
        words.append([ma, mb if mb else ma + 0.3, w.strip()])
for w in words:
    w[2] = FIX.get(w[2], w[2])
CHUNKS = caption_chunks(words, 4, 1.6)


def wt(token, after):
    for a, b, w in words:
        if a >= after - 0.05 and w.lower().strip(".,?!").startswith(token.lower()):
            return a
    raise KeyError(token)


def ws(token, after_src):
    """story-time of a source word"""
    return map_src(SW[sidx(token, after_src)][0])

# ---------------------------------------------------------------- audio edit
if not os.path.exists(EDIT) or os.path.getmtime(EDIT) < os.path.getmtime(__file__):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-ar", "44100", "-ac", "2", f"{CLIP}/full.wav"], check=True)
    wf = wave.open(f"{CLIP}/full.wav"); SR = wf.getframerate()
    A = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).reshape(-1, 2).astype(np.float32)
    parts = []
    for t0, t1, p in TL:
        n = int(round((t1 - t0) * SR))
        if p is None:
            seg = np.zeros((n, 2), np.float32)
        else:
            s0 = int(p[0] * SR); seg = A[s0:s0 + n].copy()
            if len(seg) < n: seg = np.vstack([seg, np.zeros((n - len(seg), 2), np.float32)])
            f = min(441, n // 4); ramp = np.linspace(0, 1, f)[:, None]
            seg[:f] *= ramp; seg[-f:] *= ramp[::-1]
        parts.append(seg)
    out = np.clip(np.vstack(parts), -32768, 32767).astype(np.int16)
    wo = wave.open(EDIT, "wb"); wo.setnchannels(2); wo.setsampwidth(2); wo.setframerate(SR); wo.writeframes(out.tobytes()); wo.close()

wv = wave.open(EDIT); SR = wv.getframerate()
A = np.frombuffer(wv.readframes(wv.getnframes()), np.int16).reshape(-1, 2).mean(1).astype(np.float32) / 32768
hop = SR // FPS
nfr = int(END * FPS) + 1
E = np.array([np.sqrt(np.mean(A[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(nfr)])
E = np.clip((E - np.percentile(E, 30)) / (np.percentile(E, 97) - np.percentile(E, 30) + 1e-9), 0, 1)
E = np.convolve(E, [0.3, 0.4, 0.3], "same")
talk = np.zeros(nfr)
for a, b, w in words:
    talk[int(a * FPS):int(b * FPS) + 1] = 1
E = E * talk


def M(t):
    return float(E[max(0, min(nfr - 1, int(t * FPS)))])

# speakers: N=anlatıcı, K=karısı, A=annesi, D=nakliyeci
SPK = [(0, "D"), (T_STORY, "N"),
       (wt("Ne", ws("Ne", 22.5) - 0.1), "K"), (wt("E", ws("E", 23.6) - 0.1), "N"),
       (wt("Sen", ws("Sen", 29.4) - 0.1), "K"), (wt("Ya", ws("Ya", 30.1) - 0.1), "N"),
       (wt("abi", ws("abi", 59.1) - 0.1), "D"), (wt("Niye", ws("Niye", 63.9) - 0.1), "N"),
       (wt("Biz", ws("Biz", 65.1) - 0.1), "D")]


def speaker(t):
    cur = "N"
    for st_, s in SPK:
        if t >= st_:
            cur = s
    return cur


def mm(t, who):
    return M(t) if speaker(t) == who else 0.0

SKIN = "#f2c29b"; SKIN2 = "#e3a77f"


def body(ctx, x, y, s, shirt, stripes=None, **kw):
    """bel planı: gövde kadrajın altına kadar uzanır (havada duran büst olmasın)"""
    L = (H + 60 - y) / s
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    def path():
        ctx.move_to(-130, L); ctx.line_to(-130, 260); ctx.curve_to(-140, 40, -90, 0, 0, 0)
        ctx.curve_to(90, 0, 140, 40, 130, 260); ctx.line_to(130, L); ctx.close_path()
    path(); fs(ctx, shirt, 6)
    if stripes:
        ctx.save(); path(); ctx.clip(); ctx.set_source_rgb(*rgb(stripes))
        for k in range(-160, 160, 44):
            ctx.rectangle(k, 0, 18, 330); ctx.fill()
        ctx.restore()
    # pantolon + kemer: gövde orantılı dursun
    ctx.save(); path(); ctx.clip()
    ctx.rectangle(-200, 330, 400, L); ctx.set_source_rgb(*rgb("#3d405b")); ctx.fill()
    ctx.rectangle(-200, 318, 400, 24); ctx.set_source_rgb(*rgb("#2b2d42")); ctx.fill()
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6); ctx.move_to(0, 380); ctx.line_to(0, L); ctx.stroke()
    ctx.restore(); path(); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()

# key story times
T = dict(
    house=T_STORY,
    fridge=ws("Buzdolabının", 7.5),
    scream=ws("Ve", 13.6),
    salon=ws("Bunları", 18.2),
    kill=ws("Beni", 21.0),
    alem=ws("Ne", 22.5),
    adama=ws("E", 23.6),
    karisma=ws("Sen", 29.4),
    dryer=ws("Yani", 31.3),
    box=ws("Elim", 35.5),
    cant=ws("Ben", 38.4),
    yell=ws("Ya", 40.1),
    upstairs=ws("Dediler", 43.1),
    truckup=ws("Ben", 46.6),
    leave=ws("Karımla", 48.2),
    done=ws("Sonra", 53.4),
    sorry=ws("Kusura", 55.6),
    sad=ws("Dedi", 58.8),
    niye=ws("Niye", 63.9),
    final=ws("Biz", 65.1),
)

# ---------------------------------------------------------------- characters


def narrator(ctx, x, y, s, t, m, look=(0, 0), smile=0.0, wide=1.0, closed=False, shake=0.0, sweat=False, angry=0.0):
    dx = math.sin(t * 40) * shake * 6
    body(ctx, x + dx, y + 70 * s, s, "#e9c46a", stripes="#d4a940")
    head(ctx, x + dx, y - 30 * s, s, SKIN, m, look, hair="short", beard=False, smile=smile, wide=wide, closed=closed, angry=angry)
    if sweat:
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1
            ctx.set_source_rgba(0.5, 0.8, 1, 1 - ph)
            ell(ctx, x + dx + (110 + k * 12) * s, y - (90 - ph * 80) * s, 9 * s, 14 * s); ctx.fill()


def wife(ctx, x, y, s, t, m, look=(0, 0), angry=0.0, shake=0.0):
    dx = math.sin(t * 45) * shake * 7
    # long hair behind
    ctx.save(); ctx.translate(x + dx, y - 30 * s); ctx.scale(s, s)
    ctx.move_to(-105, -20); ctx.curve_to(-130, 120, -110, 200, -70, 210); ctx.line_to(70, 210)
    ctx.curve_to(110, 200, 130, 120, 105, -20); ctx.curve_to(80, -150, -80, -150, -105, -20)
    ctx.set_source_rgb(*rgb("#6b3b26")); ctx.fill(); ctx.restore()
    body(ctx, x + dx, y + 70 * s, s, "#e76f51")
    head(ctx, x + dx, y - 30 * s, s, SKIN, m, look, angry=angry, smile=0.0 if angry else 0.3)
    ctx.save(); ctx.translate(x + dx, y - 30 * s); ctx.scale(s, s)
    ctx.move_to(-95, -10); ctx.curve_to(-100, -130, 100, -130, 95, -10); ctx.curve_to(40, -80, -40, -80, -95, -10)
    ctx.set_source_rgb(*rgb("#6b3b26")); ctx.fill(); ctx.restore()


def mom(ctx, x, y, s, t, m, look=(0, 0), angry=0.0, shake=0.0):
    dx = math.sin(t * 38) * shake * 7
    body(ctx, x + dx, y + 70 * s, s, "#8e6bb3")
    head(ctx, x + dx, y - 30 * s, s, SKIN2, m, look, scarf="#f4a6c4", angry=angry)


def mover(ctx, x, y, s, t, m, look=(0, 0), sad=0.0, shirt="#264653", flip=1):
    body(ctx, x, y + 70 * s, s * 1.15, shirt)
    # overalls straps
    ctx.save(); ctx.translate(x, y + 70 * s); ctx.scale(s * 1.15, s)
    for sg in (-1, 1):
        ctx.rectangle(sg * 55 - 10, 0, 20, 330); ctx.set_source_rgb(*rgb("#f4a261")); ctx.fill()
    ctx.restore()
    head(ctx, x, y - 30 * s, s, "#d9a07a", m, look, hair="bald", moustache=True, sleepy=sad * 0.5)
    if sad > 0:  # worried brows
        ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
        ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(7)
        ctx.move_to(-55, -42); ctx.line_to(-15, -55); ctx.move_to(55, -42); ctx.line_to(15, -55); ctx.stroke()
        ctx.restore()


def fridge(ctx, x, y, s, rope=True, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -110, -260, 220, 520, 24); fs(ctx, "#eef3f5", 8)
    ctx.move_to(-110, -80); ctx.line_to(110, -80); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6); ctx.stroke()
    rrect(ctx, 70, -200, 14, 80, 6); fs(ctx, "#aab4ba", 4)
    rrect(ctx, 70, -40, 14, 110, 6); fs(ctx, "#aab4ba", 4)
    if rope:
        ctx.set_source_rgb(*rgb("#b5835a")); ctx.set_line_width(12)
        for yy in (-150, 120):
            ctx.move_to(-118, yy); ctx.curve_to(-40, yy + 20, 40, yy + 20, 118, yy); ctx.stroke()
    ctx.restore()


def dryer(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -110, -120, 220, 240, 20); fs(ctx, "#f8f9fa", 8)
    ctx.arc(0, 15, 70, 0, 2 * math.pi); fs(ctx, "#a8dadc", 7)
    ctx.arc(0, 15, 45, 0, 2 * math.pi); fs(ctx, "#457b9d", 5)
    for k in range(3):
        ctx.arc(-70 + k * 30, -90, 9, 0, 2 * math.pi); fs(ctx, "#ced4da", 3)
    ctx.restore()


def box(ctx, x, y, s, label="KOLİ", rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -90, -75, 180, 150, 8); fs(ctx, "#c68b59", 7)
    ctx.rectangle(-18, -75, 36, 150); ctx.set_source_rgb(*rgb("#e9d8a6")); ctx.fill()
    text(ctx, label, 0, 50, 30, "#5a3a22", None)
    ctx.restore()


def moving_truck(ctx, x, y, s, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.translate(0, math.sin(t * 18) * 2)
    rrect(ctx, -380, -360, 500, 320, 14); fs(ctx, "#f1faee", 8)
    text(ctx, "NAKLİYAT", -130, -210, 64, "#e63946", INK, 8)
    text(ctx, "EVDEN EVE", -130, -130, 40, "#1d3557", None)
    ctx.move_to(120, -40); ctx.line_to(120, -260); ctx.line_to(240, -260); ctx.line_to(320, -150); ctx.line_to(320, -40); ctx.close_path()
    fs(ctx, "#e63946", 8)
    ctx.move_to(140, -240); ctx.line_to(230, -240); ctx.line_to(290, -160); ctx.line_to(140, -160); ctx.close_path(); fs(ctx, "#bfe6ff", 5)
    ctx.rectangle(-390, -50, 720, 24); fs(ctx, "#555555", 5)
    for wx in (-280, -40, 220):
        ctx.arc(wx, -20, 50, 0, 2 * math.pi); fs(ctx, "#2b2b2b", 6)
        ctx.arc(wx, -20, 18, 0, 2 * math.pi); fs(ctx, "#bbbbbb", 4)
    ctx.restore()


def shout_marks(ctx, x, y, t, col="#ff3b30"):
    for k, (dx, dy, r) in enumerate(((-60, 0, -0.4), (0, -30, 0), (60, 0, 0.4))):
        j = math.sin(t * 30 + k) * 5
        ctx.save(); ctx.translate(x + dx + j, y + dy); ctx.rotate(r)
        text(ctx, "!", 0, 0, 90, col, INK, 10); ctx.restore()

# ---------------------------------------------------------------- backgrounds


def bg_street(ctx, h, t):
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgb(0, *rgb("#8ecae6")); g.add_color_stop_rgb(1, *rgb("#cdeffd"))
    ctx.set_source(g); ctx.rectangle(0, 0, W, h); ctx.fill()
    # apartment
    ctx.rectangle(560, 120, 480, h); fs(ctx, "#e9c9a8", 8)
    for r in range(5):
        for c in range(3):
            ctx.rectangle(600 + c * 150, 180 + r * 230, 100, 140); fs(ctx, "#a8dadc", 5)
    ctx.rectangle(0, h - 330, W, 330); ctx.set_source_rgb(*rgb("#6c757d")); ctx.fill()
    ctx.rectangle(0, h - 340, W, 20); ctx.set_source_rgb(*rgb("#adb5bd")); ctx.fill()


def bg_living(ctx, h, col="#f6e7cb"):
    ctx.set_source_rgb(*rgb(col)); ctx.rectangle(0, 0, W, h); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.05)
    for x in range(0, W, 60):
        ctx.rectangle(x, 0, 28, h * 0.7); ctx.fill()
    ctx.rectangle(0, h * 0.7, W, h * 0.3); ctx.set_source_rgb(*rgb("#b08968")); ctx.fill()
    ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(6); ctx.move_to(0, h * 0.7); ctx.line_to(W, h * 0.7); ctx.stroke()


def panel(ctx, y0, h, fn, t):
    ctx.save(); ctx.rectangle(0, y0, W, h); ctx.clip(); ctx.translate(0, y0)
    fn(ctx, t, h)
    ctx.restore()
    ctx.rectangle(0, y0, W, h); ctx.set_source_rgb(*rgb(INK)); ctx.set_line_width(10); ctx.stroke()

# ---------------------------------------------------------------- scenes


def sc_door(ctx, t, h, sad=1.0, leaving=0.0):
    """movers at the door, truck behind — cold open & loop end"""
    bg_street(ctx, h, t)
    tx = 380 - leaving * 1600
    moving_truck(ctx, tx, h - 260, 1.0, t)
    zoom = 1.0 + 0.04 * math.sin(t * 2)
    ctx.save(); ctx.translate(540, 1100); ctx.scale(zoom, zoom); ctx.translate(-540, -1100)
    if leaving < 0.05:
        mover(ctx, 330, 930, 1.15, t, mm(t, "D"), look=(0.3, 0.1), sad=sad)
        mover(ctx, 760, 950, 1.1, t, 0, look=(-0.3, 0.1), sad=sad, shirt="#2a9d8f")
    ctx.restore()


def sc_house(ctx, t, h):
    bg_street(ctx, h, t)
    u = ease((t - T["house"]) / 0.8)
    moving_truck(ctx, 1500 - 1100 * u, h - 260, 0.95, t)
    for k in range(4):
        box(ctx, 140 + k * 45, h - 400 - k * 120, 0.9, rot=0.05 * (k % 2 * 2 - 1))
    narrator(ctx, 760, 820, 1.1, t, mm(t, "N"), look=(-0.5, 0), smile=0.6)
    text(ctx, "TAŞINMA GÜNÜ", 540, 140, 76, "#ffd23f", INK, 10)


def sc_fridge(ctx, t, h):
    bg_living(ctx, h)
    lt = t - T["fridge"]
    walk = max(0, lt - 2.2)
    x = 520 - walk * 60
    if lt < 2.2:
        fridge(ctx, 280, h * 0.7 - 260, 1.0, rope=lt > 0.8)
        mover(ctx, 700, 650, 1.2, t, mm(t, "N") * 0.6, look=(0.4, 0.2), shirt="#264653")
        if lt > 0.3 and lt < 1.6:
            text(ctx, "İP SARILDI ✓", 280, 300, 56, "#2a9d8f", INK, 8)
    else:
        bob = abs(math.sin(walk * 6)) * 14
        fridge(ctx, x + 110, 640 - bob, 1.0, rot=0.2)
        mover(ctx, x - 40, 760 - bob, 1.2, t, 0.5 + 0.5 * abs(math.sin(t * 9)), look=(-0.6, 0))
        bubble(ctx, 300, 300, 420, 170, (x - 40, 520))
        text(ctx, "\"...e abi sonra?\"", 300, 320, 46, INK, None)
        text(ctx, "SOHBET + BUZDOLABI", 540, 140, 60, "#ffd23f", INK, 8)


def sc_scream(ctx, t, h):
    bg_living(ctx, h, "#ffd6c9")
    sh = 1.0
    mom(ctx, 290, 700, 1.05, t, 0.6 + 0.4 * abs(math.sin(t * 13)), look=(0.6, -0.1), angry=1, shake=sh)
    wife(ctx, 790, 690, 1.05, t, 0.6 + 0.4 * abs(math.sin(t * 11 + 1)), look=(-0.6, -0.1), angry=1, shake=sh)
    shout_marks(ctx, 290, 330, t); shout_marks(ctx, 790, 320, t + 0.3)
    text(ctx, "ANNEM", 290, 1180, 52, "#ffffff", INK, 8)
    text(ctx, "KARIM", 790, 1180, 52, "#ffffff", INK, 8)
    # tiny mover with fridge passing, unbothered
    lt = t - T["scream"]
    fx = -200 + lt * 260
    fridge(ctx, fx, 1000, 0.45, rot=-0.15)
    head(ctx, fx + 30, 920, 0.45, "#d9a07a", 0.3, (0.6, 0), hair="bald", moustache=True)


def sc_salon(ctx, t, h):
    bg_living(ctx, h, "#e0e7ff")
    lt = t - T["salon"]
    # door slamming
    door = ease(lt / 0.5)
    ctx.rectangle(820, 220, 220, 640); fs(ctx, "#5c4033", 7)
    ctx.save(); ctx.translate(820, 220); ctx.scale(max(0.05, door), 1)
    ctx.rectangle(0, 0, 220, 640); fs(ctx, "#a47148", 7); ctx.restore()
    if 0.4 < lt < 1.0:
        text(ctx, "KÜT!", 900, 200, 80, "#ff3b30", INK, 10)
    s = speaker(t)
    kill = t >= T["kill"] and t < T["alem"]
    narrator(ctx, 540, 640, 1.15, t, mm(t, "N"), look=(0, 0.1), wide=1.3 if kill else 1.0, shake=0.6 if kill else 0)
    mom(ctx, 200, 760, 0.9, t, mm(t, "A"), look=(0.6, -0.2), angry=0.6)
    wife(ctx, 860, 780, 0.9, t, mm(t, "K"), look=(-0.6, -0.2), angry=0.8 if t > T["alem"] else 0.3)
    if kill:
        # thought: fridge falling on him
        bubble(ctx, 540, 200, 420, 260, (560, 420))
        ctx.save(); ctx.rectangle(340, 80, 400, 240); ctx.clip()
        fy = 40 + min(1, (t - T["kill"]) / 0.6) * 130
        fridge(ctx, 540, fy, 0.35, rot=0.3)
        head(ctx, 540, 280, 0.35, SKIN, 1, (0, -0.8), hair="short", wide=1.3)
        ctx.restore()


def sc_argue(ctx, t, h):
    """'adama bağırıyorsun → adam da sana... beni öldürecek' — imagined face-off"""
    bg_living(ctx, h, "#fff1e6")
    lt = t - T["adama"]
    mover(ctx, 780, 640, 1.25, t, 0.0, look=(-0.6, 0), shirt="#264653")
    narrator(ctx, 300, 700, 1.0, t, mm(t, "N"), look=(0.6, -0.3), wide=1.2, sweat=True)
    # size comparison bars
    if lt > 1.2:
        text(ctx, "120 KG", 780, 1220, 60, "#ffd23f", INK, 8)
        text(ctx, "65 KG", 300, 1220, 60, "#9fd3ff", INK, 8)
    if t > ws("beni", 28.5) - 0.1:
        text(ctx, "☠", 300, 300, 140, "#ffffff", INK, 6)


def sc_karisma(ctx, t, h):
    bg_living(ctx, h, "#ffe5ec")
    wife(ctx, 560, 640, 1.35, t, mm(t, "K"), look=(-0.4, 0.1), angry=1.0)
    narrator(ctx, 180, 900, 0.75, t, mm(t, "N"), look=(0.7, -0.4), wide=1.1)
    if t < ws("Ya", 30.1):
        text(ctx, "KARIŞMA!", 560, 220, 110, "#ff3b30", INK, 12)


def sc_dryer(ctx, t, h):
    bg_living(ctx, h)
    lt = t - T["dryer"]
    x = 1250 - min(1, lt / 1.0) * 700
    mover(ctx, x, 620, 1.25, t, 0.0, look=(-0.5, 0), shirt="#2a9d8f")
    dryer(ctx, x + 150, 840, 0.95)
    ctx.set_source_rgb(*rgb("#d9a07a")); ell(ctx, x + 60, 840, 40, 32); ctx.fill()
    narrator(ctx, 230, 760, 0.85, t, mm(t, "N"), look=(0.7, 0), wide=1.25)
    if lt > 0.8:
        text(ctx, "KOLTUK ALTI: KURUTMA MAKİNESİ", 540, 160, 50, "#ffd23f", INK, 8)


def sc_box(ctx, t, h):
    bg_living(ctx, h)
    cant = t >= T["cant"]
    strain = 0.5 + 0.5 * math.sin(t * 25)
    narrator(ctx, 540, 600, 1.2, t, mm(t, "N"), look=(0, 0.6), wide=1.2 if cant else 1.0,
             shake=1.0 if cant else 0, sweat=cant, angry=0.6 if cant else 0)
    bx_y = 960 - (4 * strain if cant else 0)
    box(ctx, 540, bx_y + 60, 1.4, "KİTAPLAR")
    # hands on box
    for sg in (-1, 1):
        ctx.set_source_rgb(*rgb(SKIN)); ell(ctx, 540 + sg * 135, bx_y + 40, 34, 28); fs(ctx, SKIN, 5)
    if cant:
        text(ctx, "KALDIRAMADIM", 540, 200, 90, "#ff3b30", INK, 12)
        text(ctx, "0 cm", 820, 700, 80, "#ffffff", INK, 8)
    else:
        bubble(ctx, 540, 190, 600, 170, (540, 330))
        text(ctx, "\"Elim boş gitmeyeyim\"", 540, 210, 50, INK, None)


def sc_yell_up(ctx, t, h):
    bg_living(ctx, h, "#e9f5db")
    up = t >= T["upstairs"]
    narrator(ctx, 540, 640, 1.15, t, mm(t, "N"), look=(0.4 if up else -0.4, -0.2), smile=0.0, wide=1.1 if up else 1.0)
    mover(ctx, 150, 700, 1.0, t, 0, look=(0.6, 0), shirt="#264653")
    mover(ctx, 930, 700, 1.0, t, 0, look=(-0.6, 0), shirt="#2a9d8f")
    if up:
        ctx.save(); ctx.translate(540, 210); ctx.rotate(-0.04)
        rrect(ctx, -380, -70, 760, 140, 30); fs(ctx, "#ffffff", 7)
        text(ctx, "KAMYONA ÇIK, ORADA DUR!", 0, 20, 46, INK, None); ctx.restore()
    else:
        shout_marks(ctx, 540, 260, t, "#ffb703")


def sc_on_truck(ctx, t, h):
    bg_street(ctx, h, t)
    moving_truck(ctx, 430, h - 260, 1.05, t)
    narrator(ctx, 280, 760, 0.85, t, mm(t, "N"), look=(0.8, -0.6), smile=0.5)
    # window: wife & mom vs movers
    if t >= T["leave"]:
        u = back_out((t - T["leave"]) / 0.4)
        ctx.save(); ctx.translate(810, 420); ctx.scale(u, u)
        ctx.rectangle(-210, -190, 420, 380); fs(ctx, "#ffd6c9", 9)
        ctx.save(); ctx.rectangle(-210, -190, 420, 380); ctx.clip()
        wife(ctx, -100, -20, 0.5, t, 0.5 + 0.5 * abs(math.sin(t * 12)), look=(0.6, 0), angry=1, shake=1)
        mom(ctx, -20, 20, 0.5, t, 0.5 + 0.5 * abs(math.sin(t * 10)), look=(0.6, 0), angry=1, shake=1)
        mover(ctx, 130, 0, 0.5, t, 0, look=(-0.6, 0), sad=1.0)
        ctx.restore(); ctx.restore()
        text(ctx, "BAŞ BAŞA...", 810, 690, 50, "#ffffff", INK, 8)


def sc_sorry(ctx, t, h):
    bg_street(ctx, h, t)
    moving_truck(ctx, 380, h - 260, 1.0, t)
    narrator(ctx, 240, 900, 1.0, t, mm(t, "N"), look=(0.7, 0), smile=0.3)
    mover(ctx, 600, 900, 1.0, t, 0, look=(-0.6, 0), sad=0.0)
    mover(ctx, 900, 920, 1.0, t, 0, look=(-0.6, 0), sad=0.0, shirt="#2a9d8f")
    text(ctx, "\"Kusura bakmayın...\"", 540, 170, 62, "#ffffff", INK, 9)


def sc_final(ctx, t, h):
    """Dedi ki abi biz sana üzülüyoruz → Niye? → Biz gidiyoruz sen kalıyorsun"""
    if t < T["niye"]:
        sc_door(ctx, t, h, sad=1.0)
        narrator(ctx, 120, 1250, 0.7, t, mm(t, "N"), look=(0.7, -0.4))
        return
    if t < T["final"]:
        bg_living(ctx, h, "#fff3b0")
        narrator(ctx, 540, 640, 1.3, t, mm(t, "N"), look=(0.2, 0), wide=1.3)
        text(ctx, "?", 840, 330, 200, "#ff3b30", INK, 12)
        return
    # truck leaves; narrator left with wife & mom
    lt = t - T["final"]
    bg_street(ctx, h, t)
    leave = ease(max(0, lt - 0.6) / 2.0)
    moving_truck(ctx, 380 - leave * 1600, h - 260, 1.0, t)
    if lt < 0.6 or leave < 0.3:
        mover(ctx, 760, 900, 1.05, t, mm(t, "D"), look=(-0.4, 0), sad=1.0)
    narrator(ctx, 300, 900, 1.0, t, 0, look=(0.6, 0), wide=1.3, sweat=True)
    if lt > 1.2:
        wife(ctx, 640, 960 - min(1, (lt - 1.2) / 0.4) * 60, 0.9, t, 0, look=(-0.6, 0), angry=1)
        mom(ctx, 900, 980 - min(1, (lt - 1.2) / 0.4) * 60, 0.9, t, 0, look=(-0.6, 0), angry=1)


def sc_rewind(ctx, t):
    lt = (t - T_REW0) / REW
    ctx.set_source_rgb(*rgb("#1d3557")); ctx.paint()
    random.seed(int(t * 60))
    ctx.set_source_rgba(1, 1, 1, 0.35)
    for _ in range(40):
        y = random.uniform(0, H); ctx.rectangle(0, y, W, random.uniform(2, 8)); ctx.fill()
    ctx.set_line_width(10); ctx.set_source_rgb(1, 1, 1)
    for k in range(6):
        x = W - ((lt * 3 + k / 6) % 1) * W
        ctx.move_to(x, 900); ctx.line_to(x - 120, 960); ctx.line_to(x, 1020); ctx.stroke()
    text(ctx, "ᐊᐊ  O gün...", 540, 800, 90, "#ffd23f", INK, 10)


SCENES = [(0, lambda c, t, h: sc_door(c, t, h, 1.0)), (T["house"], sc_house), (T["fridge"], sc_fridge),
          (T["scream"], sc_scream), (T["salon"], sc_salon), (T["adama"], sc_argue), (T["karisma"], sc_karisma),
          (T["dryer"], sc_dryer), (T["box"], sc_box), (T["yell"], sc_yell_up), (T["truckup"], sc_on_truck),
          (T["sorry"], sc_sorry), (T["sad"], sc_final)]
FULLCAP = 1490


def frame(ctx, t):
    ctx.set_source_rgb(0, 0, 0); ctx.paint()
    if T_REW0 <= t < T_STORY:
        sc_rewind(ctx, t)
    else:
        fn = SCENES[0][1]
        for st_, f in SCENES:
            if t >= st_:
                fn = f
        if t < T_REW0:
            fn = SCENES[0][1]
        # small punch-in on scene start
        st_ = max([s for s, _ in SCENES if s <= t] + [0])
        z = 1 + 0.06 * max(0, 1 - (t - st_) / 0.35) if t >= T_STORY else 1.0
        ctx.save(); ctx.translate(540, 960); ctx.scale(z, z); ctx.translate(-540, -960)
        panel(ctx, 0, H, fn, t)
        ctx.restore()
    # hook text (first 3 s)
    if t < 3.0:
        a = min(1, (3.0 - t) / 0.3)
        ctx.save(); ctx.translate(540, 330); s = back_out(t / 0.35); ctx.scale(s, s)
        rrect(ctx, -500, -130, 1000, 260, 36); fs(ctx, "#fffbe6", 9)
        text(ctx, "Nakliyeciler gitmeden", 0, -20, 66, INK, None)
        text(ctx, "ona neden üzüldü?", 0, 70, 66, "#e63946", None)
        ctx.restore()
    # captions
    cy = FULLCAP
    for ch in CHUNKS:
        if ch[0] <= t < ch[1]:
            karaoke(ctx, t, ch, cy, 64)
            break
    # progress bar
    ctx.rectangle(0, 0, W, 14); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    ctx.rectangle(0, 0, W * min(1, t / END), 14); ctx.set_source_rgb(*rgb("#ffd23f")); ctx.fill()
    if t > END - 1.0:
        text(ctx, "@cizgikesitai", 540, 1630, 44, "#ffffff", INK, 6)


def main():
    if sys.argv[1] == "info":
        print("END", END, "story", T_STORY); print({k: round(v, 2) for k, v in T.items()}); return
    if sys.argv[1] == "preview":
        surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        for tm in map(float, sys.argv[2:]):
            ctx = cairo.Context(surf); frame(ctx, tm); surf.write_to_png(f"{CLIP}/pv_{tm:06.2f}.png")
        return
    out = sys.argv[1]
    n = int(END * FPS)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", EDIT, "-map", "0:v", "-map", "1:a", "-t", str(END),
           "-af", f"afade=t=out:st={END - 0.4}:d=0.4",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    for i in range(n):
        ctx = cairo.Context(surf); frame(ctx, i / FPS); surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); sys.exit(p.wait())


if __name__ == "__main__":
    main()
