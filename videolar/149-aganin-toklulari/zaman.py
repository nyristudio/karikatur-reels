"""Kurgu: kaynaktan tutulan parçalar (sn). Yalnız konuşmalar arasındaki boşluk kısaltıldı."""
import os
FPS = 24
SRC = os.environ.get('SRC149', '/tmp/yeni/a/aga.mp4'); SES = os.environ.get('SES149', '/tmp/yeni/a/aga.wav')
PARCA = [(1.0, 7.75), (9.72, 16.0), (17.75, 21.15), (22.2, 30.05), (31.9, 36.75), (39.25, 42.75), (43.85, 46.85), (48.35, 52.85), (54.15, 59.95), (60.35, 66.05)]
SURE = sum(b - a for a, b in PARCA); N = int(SURE * FPS)
def kaynak_t(t):
    for a, b in PARCA:
        if t < b - a: return a + t
        t -= b - a
    return PARCA[-1][1] - 1e-3
def video_t(T):
    o = 0
    for a, b in PARCA:
        if T < b: return o + max(0, T - a)
        o += b - a
    return o
