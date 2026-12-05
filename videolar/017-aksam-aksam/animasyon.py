import sys, math, json
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from motor import *
from retro import *

D = "/home/claude/aday7/7683538353425288469"
# Altyazı düzeltmeleri (videodaki orijinal altyazıyla karşılaştırıldı): segment -> doğru metin
TXT = {0: "Sana ceza yazıyorum bak.", 5: "Tam teşkilat olacak, artık ceza yazılıyor.", 6: "Her şeyim var zaten, full ekipman.",
       7: "Ceza yazılıyor artık.", 8: "Ceza yazılıyor derken? Eldiven falan her şeyim var zaten.", 15: "Artık mı yazılıyor?"}
segs = json.load(open(D + "/tr.json"))
for i, s in enumerate(segs):
    if i in TXT:
        ws = TXT[i].split(); a, b = s["w"][0][0], s["w"][-1][1]; d = (b - a) / len(ws)
        s["w"] = [[a + k * d, a + (k + 1) * d, " " + w] for k, w in enumerate(ws)]; s["t"] = TXT[i]
json.dump(segs, open("/tmp/v1_tr.json", "w"), ensure_ascii=False)
ep = Episode(D + "/src.mp4", "/tmp/v1_tr.json", 36.7, {})
HOOK = ("Polis ceza yazmak için", "BAHANE ARIYOR…")
T = ep.wt
COP = {0, 2, 5, 7, 9, 11, 13, 16, 18, 19, 21}
IV = [(s["w"][0][0] - 0.05, s["w"][-1][1] + 0.15, i in COP) for i, s in enumerate(segs)]


def who(t):
    for a, b, c in IV:
        if a <= t <= b:
            return "C" if c else "B"
    return None


MC = lambda t: ep.M(t) if who(t) == "C" else 0.0
MB = lambda t: ep.M(t) if who(t) == "B" else 0.0


def duo(ctx, t, night=0.0, cop_kw=None, bike_kw=None, sign="AMASYA 12 km"):
    road_scene(ctx, t, night=night, sign=sign)
    motorcycle(ctx, 930, 1480, 0.85, t)
    police(ctx, 290, 800, 1.35, t, MC(t), look=(0.6, 0), **(cop_kw or {}))
    biker(ctx, 790, 820, 1.3, t, MB(t), look=(-0.6, 0), **(bike_kw or {}))
    vignette(ctx)


def mark(ctx, t, t0, txt, x, y, ok):
    if t < t0:
        return
    u = back_out(min(1, (t - t0) / 0.3))
    ctx.save(); ctx.translate(x, y); ctx.scale(u, u)
    rrect(ctx, -170, -46, 340, 92, 22); fs(ctx, PAL["cream"], 5)
    text(ctx, txt, -20, 18, 40, INK, None)
    col = "#3f8f3f" if ok else PAL["red"]
    ctx.set_source_rgb(*rgb(col)); ctx.set_line_width(12)
    if ok:
        ctx.move_to(120, 0); ctx.line_to(138, 22); ctx.line_to(165, -24); ctx.stroke()
    else:
        ctx.move_to(122, -22); ctx.line_to(164, 22); ctx.move_to(164, -22); ctx.line_to(122, 22); ctx.stroke()
    ctx.restore()


TL = [("PLAKA", "34 KMT 061", 0.6), ("İHLAL", "Teşkilat eksik", T("teşkilat")), ("EK İHLAL", "Reflektör (akşam)", T("akşam"))]


def s1(ctx, t, ep):        # sana ceza yazıyorum bak — efendim?
    duo(ctx, t, cop_kw=dict(writing=True, angry=0.3), bike_kw=dict(wide=1.0 + 0.5 * (t > 2.2)))


def s2(ctx, t, ep):        # ne dizliğin var, ne eldivenin var, hiçbir şeyin yok
    duo(ctx, t, cop_kw=dict(point=1.0, angry=0.5), bike_kw=dict(wide=1.3))
    mark(ctx, t, T("dizliğin"), "DİZLİK", 800, 250, False)
    mark(ctx, t, T("eldivenin"), "ELDİVEN", 800, 360, False)
    mark(ctx, t, T("şeyin"), "ŞEY", 800, 470, False)


def s3(ctx, t, ep):        # doğru söylüyorsun vallahi abi — tam teşkilat olacak, ceza yazılıyor
    if t < T("Tam") - 0.1:
        duo(ctx, t, cop_kw=dict(point=0.6), bike_kw=dict(smile=0.8))
        return
    road_scene(ctx, t, sign="AMASYA 12 km"); vignette(ctx)
    ticket(ctx, 540, 780, 1.25, t, T("Tam") - 0.1, TL[:2])
    ctx.save(); ctx.translate(840 + 20 * math.sin(t * 14), 900); ctx.rotate(0.6)
    rrect(ctx, -10, -150, 20, 150, 6); fs(ctx, "#2b2b2b", 3); ctx.restore()


def s4(ctx, t, ep):        # her şeyim var zaten full ekipman ... dizlik
    td = T("Dizlik")
    if t < td:
        duo(ctx, t, cop_kw=dict(writing=True), bike_kw=dict(smile=0.4))
        mark(ctx, t, T("Her"), "KASK", 800, 250, True)
        mark(ctx, t, T("full"), "MONT", 800, 360, True)
        mark(ctx, t, T("Eldiven"), "ELDİVEN", 800, 470, True)
    else:   # dizlere zoom
        z = 1 + 0.6 * min(1, (t - td) / 0.4)
        ctx.save(); ctx.translate(790, 1350); ctx.scale(z, z); ctx.translate(-790, -1350)
        duo(ctx, t, cop_kw=dict(point=1.0), bike_kw=dict(wide=1.4))
        ctx.restore()
        ctx.set_source_rgb(*rgb(PAL["red"])); ctx.set_line_width(14)
        ctx.arc(790, 1350, 230, 0, 2 * math.pi); ctx.stroke()
        pop_text(ctx, t, td, "DİZLİK!", 540, 360, 120, PAL["red"])


def s5(ctx, t, ep):        # reflektör, akşam — akşam değildi ki sabahtayız abi — diyom yani akşam akşam
    ta, ts, t1, t2 = T("akşam"), T("sabahtayız"), T("akşam", after=21.5), T("akşam", after=22.0)
    night = 0.0
    for k0, k1 in ((ta, ts - 0.15), (t1, 99)):
        if t >= k0:
            night = 1.0 if t < k1 else night
    if t >= ts - 0.15 and t < t1:
        night = 0.0
    if t >= t1:
        night = 0.0 if (t2 <= t < t2 + 0.15) else 1.0
    duo(ctx, t, night=night, cop_kw=dict(angry=0.4, point=0.8 if who(t) == "C" else 0),
        bike_kw=dict(wide=1.5 if night else 1.0, angry=0.3 if t > ts else 0))
    if ts <= t < t1:
        pop_text(ctx, t, ts, "SABAHTAYIZ ABİ!", 540, 330, 92, "#ffffff")
    if t >= t1:
        pop_text(ctx, t, t1, "AKŞAM, AKŞAM.", 540, 330, 100, "#ffd23f")


def s6(ctx, t, ep):        # şu an ceza mı yazacaksınız anlamadım — artık mı yazılıyor — artık
    road_scene(ctx, t, sign="AMASYA 12 km")
    biker(ctx, 540, 1040, 1.35, t, MB(t), look=(0, 0), wide=1.4, sweat=True)
    if t > T("Artık", after=25.5):
        ticket(ctx, 540, 400, 0.6, t, T("Artık", after=25.5), TL, amount="CEZA!", t_amount=T("Artık", after=25.5))
    vignette(ctx)


def s7(ctx, t, ep):        # ben gönderirim, biri yazarsa ... motora biniyorsan her şeyin tamı olacak
    road_scene(ctx, t, sign="AMASYA 12 km")
    police(ctx, 540, 820, 1.5, t, MC(t), look=(0, 0), angry=0.3, tablet=True, point=0.5 + 0.5 * math.sin(t * 6))
    pop_text(ctx, t, T("tamı"), "TAM TEŞKİLAT!", 540, 330, 96, "#ffffff")
    vignette(ctx)


def s8(ctx, t, ep):        # üstadım her şeyim tam ... bir tek dizliğim yok, o da bugünlük giymedim
    tb = T("bugünlük")
    duo(ctx, t, cop_kw=dict(point=0.8 if who(t) == "C" else 0), bike_kw=dict(smile=0.7 if t > tb else 0.2, bare_knee=t > T("dizliğim", after=35)))
    pop_text(ctx, t, tb, "BUGÜNLÜK GİYMEDİM", 540, 330, 76, "#ffd23f")


SCENES = [(0, s1), (T("Ne") - 0.1, s2), (T("Doğru") - 0.1, s3), (T("Her") - 0.1, s4), (T("Reflektör") - 0.1, s5),
          (T("Şu") - 0.1, s6), (T("Ben", after=26) - 0.1, s7), (T("Üstadım") - 0.1, s8)]
run(ep, make_frame(ep, SCENES, HOOK), sys.argv)
