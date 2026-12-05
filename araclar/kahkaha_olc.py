"""Komiklik ön elemesi: seyirci kahkahası/alkışı = konuşma olmayan yüksek sesli bölümler.
python3 kahkaha_olc.py a.wav [a2.wav ...]  → her dosya için kahkaha saniyesi ve oranı."""
import sys, wave, numpy as np
from faster_whisper.vad import get_speech_timestamps, VadOptions
for f in sys.argv[1:]:
    w = wave.open(f); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    sp = np.zeros(len(a), bool)
    for s in get_speech_timestamps(a, VadOptions(threshold=0.6, min_silence_duration_ms=250)):
        sp[s["start"]:s["end"]] = True
    win = 1600; n = len(a) // win
    rms = np.array([np.sqrt(np.mean(a[i*win:(i+1)*win] ** 2)) for i in range(n)])
    ref = np.median(rms[[sp[i*win:(i+1)*win].mean() > 0.5 for i in range(n)]] if n else rms) + 1e-6
    laugh = sum(1 for i in range(n) if sp[i*win:(i+1)*win].mean() < 0.3 and rms[i] > 0.8 * ref)
    dur = len(a) / 16000
    print(f"{f}\t{laugh*0.1:5.1f} sn kahkaha\t{dur:5.1f} sn\toran {laugh*0.1/dur:.2f}")
