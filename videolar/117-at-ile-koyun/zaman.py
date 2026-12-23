"""Kurgu: kaynaktan tutulan parçalar (sn). Ölü hava kesildi; son parça sessiz döngü şakası."""
FPS = 24
SRC = '/tmp/aday/7721665542100208903.mp4'; SES = '/tmp/k117.wav'
PARCA = [(0.0, 3.95), (4.72, 13.28), (13.42, 43.98), (45.55, 50.0)]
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
