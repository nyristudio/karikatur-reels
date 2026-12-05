"""Ortak bölüm motoru: altyazı, ses zarfı, kanca kartı, ilerleme çubuğu, döngü sonu, render.

Bir bölüm dosyası şunları tanımlar ve run(...) çağırır:
  SRC, TR (altyazi.json), END, HOOK=("1. satır", "2. satır"), FIX={...}, SCENES=[(baslangic_sn, fonksiyon)]
Sahne fonksiyonu: fn(ctx, t, ep)  — ep.M(t) ağız açıklığı, ep.wt("kelime", sonra) kelime zamanı.
"""
import json, math, os, subprocess, sys, wave, random
import numpy as np
import cairo
from toon import *
import toon

FPS = 30
SKIN = "#f2c29b"


class Episode:
    def __init__(self, src, tr_path, end, fix=None, start=0.0):
        self.src, self.end, self.start = src, end, start
        segs = json.load(open(tr_path))
        words = []
        for s in segs:
            for a, b, w in s["w"]:
                if start <= a < start + end:
                    words.append([a - start, b - start, w.strip()])
        merged = []
        for w in words:
            if w[2].startswith("'") and merged:
                merged[-1][2] += w[2]; merged[-1][1] = w[1]
            else:
                merged.append(w)
        fix = fix or {}
        for w in merged:
            core = w[2].rstrip(".,?!")
            tail = w[2][len(core):]
            if core in fix:
                w[2] = fix[core] + (tail if fix[core] else "")
        self.words = [w for w in merged if w[2]]
        self.chunks = caption_chunks(self.words, 4, 1.6)
        import os; self._tmp = f"/tmp/_env_{os.getpid()}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-i", src, "-t", str(end),
                        "-ar", "16000", "-ac", "1", self._tmp], check=True, stdin=subprocess.DEVNULL)
        w_ = wave.open(self._tmp)
        A = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).astype(np.float32) / 32768
        hop = 16000 // FPS; self.nfr = int(end * FPS) + 1
        E = np.array([np.sqrt(np.mean(A[i * hop:(i + 1) * hop] ** 2) + 1e-12) if i * hop < len(A) else 0
                      for i in range(self.nfr)])
        E = np.clip((E - np.percentile(E, 30)) / (np.percentile(E, 97) - np.percentile(E, 30) + 1e-9), 0, 1)
        E = np.convolve(E, [0.3, 0.4, 0.3], "same")
        talk = np.zeros(self.nfr)
        for a, b, w in self.words:
            talk[int(a * FPS):int(b * FPS) + 1] = 1
        self.E = E * talk

    def M(self, t):
        return float(self.E[min(self.nfr - 1, max(0, int(t * FPS)))])

    def wt(self, tok, after=0.0, default=None):
        for a, b, w in self.words:
            if a >= after - 0.05 and w.lower().strip(".,?!\"'").startswith(tok.lower()):
                return a
        if default is not None:
            return default
        raise KeyError(tok)


# ------------------------------------------------------------------ karakterler
def narrator(ctx, x, y, s, t, m, look=(0.2, 0)):
    body(ctx, x, y + 70 * s, s, "#2b2b2b")
    ctx.save(); ctx.translate(x + 95 * s, y + 40 * s); ctx.scale(s, s); ctx.rotate(-0.4 + math.sin(t * 6) * 0.08)
    rrect(ctx, -10, -80, 20, 70, 8); fs(ctx, "#444444", 4)
    ell(ctx, 0, -95, 22, 26); fs(ctx, "#777777", 4)
    ell(ctx, 0, 0, 26, 24); fs(ctx, SKIN, 4)
    ctx.restore()
    head(ctx, x, y - 30 * s, s, SKIN, m, look, hair="bald", beard=True, smile=0.6)


def man(ctx, x, y, s, t, m, look=(0, 0), shirt="#3d7cc9", hair="short", moustache=True, beard=False,
        wide=1.0, sleepy=0.0, angry=0.0, smile=0.0, sweat=False, closed=False, cap=False, skin="#e9b48f"):
    body(ctx, x, y + 70 * s, s, shirt)
    head(ctx, x, y - 30 * s, s, skin, m, look, hair=hair, moustache=moustache, beard=beard, wide=wide,
         sleepy=sleepy, angry=angry, smile=smile, closed=closed, cap=cap)
    if sweat:
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1
            ctx.set_source_rgba(0.5, 0.8, 1, 1 - ph)
            ell(ctx, x + 100 * s, y - 80 * s + ph * 120 * s + k * 10, 10 * s, 16 * s); ctx.fill()


def woman(ctx, x, y, s, t, m, look=(0, 0), shirt="#c2477a", hair_col="#5a3424", angry=0.0, smile=0.3):
    ell(ctx, x, y - 10 * s, 115 * s, 150 * s); ctx.set_source_rgb(*rgb(hair_col)); ctx.fill()
    body(ctx, x, y + 70 * s, s, shirt)
    head(ctx, x, y - 30 * s, s, SKIN, m, look, angry=angry, blush=True, smile=smile)
    ctx.save(); ctx.translate(x, y - 30 * s); ctx.scale(s, s)
    ctx.move_to(-95, -10); ctx.curve_to(-100, -138, 100, -138, 95, -10)
    ctx.curve_to(40, -80, -40, -90, -95, -10); ctx.set_source_rgb(*rgb(hair_col)); ctx.fill()
    ctx.restore()


# ------------------------------------------------------------------ arka planlar
def bg_stage(ctx):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *rgb("#0e1b4d")); g.add_color_stop_rgb(1, *rgb("#1f3c9e"))
    ctx.set_source(g); ctx.paint()
    ctx.set_source_rgba(0, 0, 0, 0.25)
    for x in range(0, W, 70):
        ctx.rectangle(x, 0, 24, H); ctx.fill()
    ctx.set_source_rgba(1, 1, 0.8, 0.13)
    ctx.move_to(540, 0); ctx.line_to(240, H - 300); ctx.line_to(840, H - 300); ctx.close_path(); ctx.fill()
    ctx.rectangle(0, H - 300, W, 300); ctx.set_source_rgb(*rgb("#3a2618")); ctx.fill()


def bg_flat(ctx, col, stripes=None):
    ctx.set_source_rgb(*rgb(col)); ctx.paint()
    if stripes:
        ctx.set_source_rgba(*rgb(stripes), 0.25)
        for y in range(0, H, 90):
            ctx.rectangle(0, y, W, 8); ctx.fill()


def bg_burst(ctx, c1, c2):
    g = cairo.RadialGradient(540, 900, 40, 540, 900, 1300)
    g.add_color_stop_rgb(0, *rgb(c1)); g.add_color_stop_rgb(1, *rgb(c2))
    ctx.set_source(g); ctx.paint()
    ctx.set_source_rgba(1, 1, 1, 0.07)
    for k in range(24):
        a = k * math.pi / 12
        ctx.move_to(540, 900); ctx.arc(540, 900, 1700, a, a + math.pi / 24); ctx.close_path(); ctx.fill()


def pop_text(ctx, t, t0, s, x, y, size, col="#ffffff", rot=-0.03):
    if t < t0:
        return
    k = min(1.0, (t - t0) / 0.3)
    u = back_out(k)
    sq = (1 - k) * 0.35                       # gerilip yerine oturma (squash & stretch)
    wob = 0.02 * math.sin((t - t0) * 9) * max(0, 1 - (t - t0) / 1.2)
    ctx.save(); ctx.translate(x, y); ctx.scale(u * (1 - sq), u * (1 + sq)); ctx.rotate(rot + wob)
    text(ctx, s, 0, 0, size, col, INK, max(8, size // 7))
    ctx.restore()


def card(ctx, t, t0, x, y, w, h, fill="#fff4d6"):
    if t < t0:
        return False
    u = back_out((t - t0) / 0.3)
    ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
    rrect(ctx, -w / 2, -h / 2, w, h, 36); fs(ctx, fill, 8)
    ctx.restore()
    return True


# ------------------------------------------------------------------ çerçeve + render
_GRAIN = []


def _grain():
    """Kâğıt dokusu: 3 hazır gürültü katmanı, saniyede 12 kez dönüşümlü (el yapımı his)."""
    if not _GRAIN:
        rng = np.random.default_rng(7)
        for _ in range(3):
            a = (rng.random((H // 4, W // 4)) * 255).astype(np.uint8)
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W // 4, H // 4)
            buf = np.ndarray((H // 4, surf.get_stride() // 4, 4), np.uint8, surf.get_data())
            buf[:, :W // 4, 0] = a; buf[:, :W // 4, 1] = a; buf[:, :W // 4, 2] = a; buf[:, :W // 4, 3] = 255
            surf.mark_dirty(); _GRAIN.append(surf)
    return _GRAIN[0]   # sabit doku (dönüşümlü doku dosyayı şişiriyordu)


def transition(ctx, t, t0, kind):
    """Sahne geçişi (0,22 sn): iris açılışı, fırça silme ya da hızlı kaydırma."""
    k = (t - t0) / 0.18
    if not 0 <= k < 1:
        return
    e = ease(k)
    ctx.save()
    if kind == 0:      # iris: krem renk, büyüyen daire dışını örter
        ctx.rectangle(0, 0, W, H); ctx.arc_negative(540, 860, 40 + 1300 * e, 0, -2 * math.pi)
        ctx.set_source_rgb(*rgb("#fdf6e3")); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.fill()
    elif kind == 1:    # fırça silme: çapraz, tırtıklı kenarlı şerit soldan sağa çekilir
        x0 = -300 + 1700 * e
        ctx.move_to(x0, -50)
        for i in range(0, 21):
            y = -50 + i * 101
            ctx.line_to(x0 + 260 + 40 * math.sin(i * 2.3) - y * 0.25, y)
        ctx.line_to(W + 400, H + 50); ctx.line_to(W + 400, -50); ctx.close_path()
        ctx.set_source_rgb(*rgb("#2b2233")); ctx.fill()
    else:              # whip pan: yatay hız çizgileri
        ctx.set_source_rgba(1, 1, 1, 0.85 * (1 - e))
        for i in range(14):
            y = (i * 137 + 40) % H
            ctx.rectangle(-200 + e * 400 - (i % 3) * 80, y, W + 400, 26 + (i % 4) * 10); ctx.fill()
    ctx.restore()


def make_frame(ep, scenes, hook, handle="@cizgikesitai"):
    scenes = sorted(scenes, key=lambda s: s[0])

    def frame(ctx, t):
        toon.NOW = t
        fn, st0, idx = scenes[0][1], scenes[0][0], 0
        for i, (st, f) in enumerate(scenes):
            if t >= st:
                fn, st0, idx = f, st, i
        # boil: bütün çizim saniyede 12 kez çok hafif kayar/döner (el çizimi titreşimi)
        # Not: bütün kareyi kaydıran "boil" dosya boyutunu 5-10 kat şişirdiği için kaldırıldı
        # (jsDelivr 20 MB sınırı); titreşim yalnız çizgi kalınlığında (toon.fs) kalır.
        fn(ctx, t, ep)
        if idx > 0:
            transition(ctx, t, st0, idx % 3)
        ctx.save(); ctx.scale(4, 4); ctx.set_source_surface(_grain(), 0, 0)
        ctx.get_source().set_filter(cairo.FILTER_NEAREST)
        ctx.set_operator(cairo.OPERATOR_SOFT_LIGHT); ctx.paint_with_alpha(0.10); ctx.restore()
        if t < 3.0 and hook:
            a = 1 if t < 2.6 else (3.0 - t) / 0.4
            u = back_out(t / 0.35)
            ctx.save(); ctx.translate(540, 250); ctx.scale(u, u)
            rrect(ctx, -490, -120, 980, 240, 36); ctx.set_source_rgba(1, 0.97, 0.88, a); ctx.fill()
            ctx.set_source_rgba(0, 0, 0, a); ctx.set_line_width(8); rrect(ctx, -490, -120, 980, 240, 36); ctx.stroke()
            text(ctx, hook[0], 0, -20, 56, "#e8433f", None)
            text(ctx, hook[1], 0, 60, 50, INK, None)
            ctx.restore()
        ctx.set_source_rgb(*rgb("#ffd23f")); ctx.rectangle(0, 0, W * min(1, t / ep.end), 14); ctx.fill()
        for ch in ep.chunks:
            if ch[0] <= t < ch[1]:
                karaoke(ctx, t, ch, 1560, 64); break
        if t > ep.end - 1.0:
            text(ctx, handle, 540, 1760, 40, "#ffffff", INK, 8)
        if t > ep.end - 0.25:
            ctx.set_source_rgba(1, 1, 1, (t - (ep.end - 0.25)) / 0.25); ctx.paint()
    return frame


def run(ep, frame, argv):
    if argv[1] == "preview":
        surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        outs = []
        for tm in map(float, argv[2:]):
            ctx = cairo.Context(surf); frame(ctx, tm)
            p = f"/tmp/pv_{os.getpid()}_{tm:06.2f}.png"; surf.write_to_png(p); outs.append(p)
        args = []
        for p in outs:
            args += ["-i", p]
        subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex",
                        f"hstack={len(outs)},scale=2400:-1", "/tmp/sheet.png"], check=True)
        return
    out = argv[1]
    n = int(ep.end * FPS)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-ss", str(ep.start), "-i", ep.src, "-map", "0:v", "-map", "1:a", "-t", str(ep.end),
           "-af", f"afade=t=out:st={ep.end - 0.3}:d=0.3",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    for i in range(n):
        ctx = cairo.Context(surf); frame(ctx, i / FPS); surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); sys.exit(p.wait())
