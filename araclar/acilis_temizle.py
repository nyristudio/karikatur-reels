"""Hazır bir bölümün ilk 3 sn'sindeki pop yazı/etiket/balonu kaldırır (kaynak src.mp4 gerekmez).

Kullanım: python3 araclar/acilis_temizle.py videolar/<bölüm> cikti.mp4
Sahne iki kez çizilir (yazılı / yazısız); yalnız farkın olduğu pikseller asıl videoya işlenir.
Yazı 3. sn'den sonra da sahnede kalıyorsa kart kaybolunca (3,0 sn) girer; kalmıyorsa hiç görünmez.
Ses ve videonun geri kalanı (ilk uygun anahtar kareden sonrası) yeniden kodlanmadan aynen kopyalanır.
"""
import builtins, io, json, os, re, subprocess, sys, tempfile
import numpy as np, cv2, cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motor, vektor_kit, eski_kit, retro, sahne
W, H, FPS, KART = motor.W, motor.H, 30, 3.0
BOL, OUT = sys.argv[1].rstrip("/"), sys.argv[2]
VID = BOL + "/video.mp4"
MOD = {"m": "kayit"}; SON = {}

def sar(fn, son_sinirli):
    """pop_text / etiket / balon sarmalayıcısı: imzaları (ctx, t, t0, metin, x, y, ...)."""
    def g(c, t, t0, s, *a, **k):
        t1 = k.get("t1")
        if t < t0 or (t1 is not None and t > t1): return
        key = (fn.__name__, s, round(t0, 2))
        if MOD["m"] == "kayit": SON[key] = max(SON.get(key, 0), t)
        if MOD["m"] == "temiz" and t0 < KART:
            if SON.get(key, 0) < KART + 0.7 or t < KART: return
            t0 = KART
        return fn(c, t, t0, s, *a, **k)
    return g

pop = sar(motor.pop_text, False)
for m in (motor, eski_kit, sahne, retro):
    if hasattr(m, "pop_text"): m.pop_text = pop
vektor_kit.etiket = sar(vektor_kit.etiket, True); vektor_kit.balon = sar(vektor_kit.balon, True)

_sahne0 = eski_kit._sahne
def _sahne(ep, v, t_end, *a):
    y = _sahne0(ep, v, t_end, *a)
    if not v.get("balon"): return y
    v2 = dict(v); gec = v.get("balon_gec", 0.2)
    if v["t"] + gec < KART:
        if t_end < KART + 0.7: v2.pop("balon")
        else: v2["balon_gec"] = KART - v["t"]
    z = _sahne0(ep, v2, t_end, *a)
    return lambda c, t, e: (z if MOD["m"] == "temiz" else y)(c, t, e)
eski_kit._sahne = _sahne

TR = BOL + "/altyazi.json"
if not os.path.exists(TR): TR = os.environ.get("TR", "")
E0 = motor.Episode.__init__
def init(self, src, tr, end, fix=None, start=0.0):
    p = TR or tempfile.mkstemp(suffix=".json")[1]
    if not TR: open(p, "w").write("[]")
    E0(self, VID, p, end, fix, 0.0)
    if not TR: self.words = []
motor.Episode.__init__ = init
_wt = motor.Episode.wt   # yazıya dökme farkı yüzünden bulunamayan ileriki kelimeler açılışı etkilemez
motor.Episode.wt = lambda self, tok, after=0.0, default=None: _wt(self, tok, after, max(after, 20.0) if default is None else default)
yak = {}
def run(ep, frame, argv): yak["f"] = frame
motor.run = run; eski_kit.run = run; vektor_kit.run = run
kod = open(BOL + "/animasyon.py", encoding="utf-8").read()
def ac(p, *a, **k):
    if isinstance(p, str) and re.search(r"aday\d+/.*\.json$", p): p = TR
    return builtins.open(p, *a, **k)
sys.argv = ["x", "x"]
exec(compile(kod, BOL, "exec"), {"__name__": "__main__", "open": ac})
frame = yak["f"]
surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
def ciz(t, mod):
    MOD["m"] = mod; c = cairo.Context(surf); frame(c, t); surf.flush()
    return np.ndarray((H, W, 4), np.uint8, surf.get_data())[:, :, :3].copy()

keys = [float(l.split(",")[0]) for l in subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
        "packet=pts_time,flags", "-of", "csv=p=0", VID], capture_output=True, text=True).stdout.split() if ",K" in l]
KES = next(k for k in keys if k >= KART + 1.3); N = round(KES * FPS)
tum = int((KART + 0.8) * FPS)
for i in range(tum): ciz(i / FPS, "kayit")
cap = cv2.VideoCapture(VID); tmp = tempfile.mkdtemp()
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-bf", "3", tmp + "/a.ts"], stdin=subprocess.PIPE)
hata, fark = [], 0
ker = np.ones((9, 9), np.uint8)
for i in range(N):
    ok, o = cap.read(); assert ok
    t = i / FPS; a = ciz(t, "yazili"); b = ciz(t, "temiz")
    d = (np.abs(a.astype(int) - b).max(2) > 3).astype(np.uint8)
    if d.any():
        fark += 1
        m = cv2.GaussianBlur(cv2.dilate(d, ker, iterations=2).astype(np.float32), (9, 9), 0)[..., None]
        ref = np.abs(a.astype(int) - o)[(m[..., 0] > 0) & (d == 0)]
        if ref.size: hata.append(ref.mean())
        o = (o * (1 - m) + b * m).round().astype(np.uint8)
    enc.stdin.write(o.tobytes())
enc.stdin.close(); assert enc.wait() == 0
r = lambda *c: subprocess.run(["ffmpeg", "-v", "error", "-y", *c], check=True)
r("-ss", f"{KES + 0.001:.4f}", "-i", VID, "-map", "0:v", "-c", "copy", "-bsf:v", "h264_mp4toannexb", tmp + "/b.ts")
open(tmp + "/l", "w").write(f"file '{tmp}/a.ts'\nfile '{tmp}/b.ts'\n")
r("-f", "concat", "-safe", "0", "-i", tmp + "/l", "-i", VID, "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", OUT)
def say(p): return subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames,duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip()
print(os.path.basename(BOL), "kesim %.2f" % KES, "değişen kare", fark, "çevre hatası %.1f" % (np.mean(hata) if hata else -1), "|", say(VID), "|", say(OUT))
