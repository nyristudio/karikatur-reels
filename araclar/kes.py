"""Sessizlik kesme: python3 kes.py src.mp4 tr.json out_dir "0-3.55,8.25-32.2"
Çıktı: out_dir/src_cut.mp4 (yalnız ses, AAC) ve out_dir/tr_cut.json (kaydırılmış zamanlar)."""
import json, subprocess, sys
src, trp, out, spec = sys.argv[1:5]
keep = [tuple(map(float, p.split("-"))) for p in spec.split(",")]
parts = "".join(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}];" for i, (a, b) in enumerate(keep))
cat = "".join(f"[a{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", parts + cat, "-map", "[o]",
                "-c:a", "aac", "-b:a", "192k", f"{out}/src_cut.mp4"], check=True, stdin=subprocess.DEVNULL)
def m(t):
    off = 0.0
    for a, b in keep:
        if a <= t <= b:
            return off + t - a
        off += b - a
    return None
segs = []
for s in json.load(open(trp)):
    w = [(m(a), m(b) if m(b) is not None else m(a) + 0.2, x) for a, b, x in s["w"] if m(a) is not None]
    if w:
        segs.append({"s": w[0][0], "e": w[-1][1], "t": s["t"], "w": w})
json.dump(segs, open(f"{out}/tr_cut.json", "w"), ensure_ascii=False)
print("süre", sum(b - a for a, b in keep))
