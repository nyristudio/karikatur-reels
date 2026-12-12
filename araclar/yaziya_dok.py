"""Bir videonun konuşmasını kelime zamanlı Türkçe metne çevirir.

Kullanım: python3 yaziya_dok.py kaynak.mp4 altyazi.json "ipucu kelimeler"
Model: faster-whisper large-v3 (ücretsiz, yerelde çalışır).
"""
import json, subprocess, sys, wave
import numpy as np
from faster_whisper import WhisperModel

src, out = sys.argv[1], sys.argv[2]
hint = sys.argv[3] if len(sys.argv) > 3 else None
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ar", "16000", "-ac", "1", "/tmp/_a.wav"], check=True)
w = wave.open("/tmp/_a.wav")
audio = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
model = WhisperModel(__import__("os").environ.get("WM","large-v3"), device="cpu", compute_type="int8")
segs, _ = model.transcribe(audio, language="tr", word_timestamps=True, vad_filter=True,
                           beam_size=5, initial_prompt=hint)
data = []
for s in segs:
    data.append({"s": s.start, "e": s.end, "t": s.text.strip(),
                 "w": [(x.start, x.end, x.word) for x in s.words]})
    print(f"{s.start:6.2f}-{s.end:6.2f} {s.text.strip()}")
json.dump(data, open(out, "w"), ensure_ascii=False)
