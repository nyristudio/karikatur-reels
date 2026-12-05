"""YouTube Shorts metni: python3 youtube_metni.py videolar/<bölüm>  → <bölüm>/youtube.txt
Başlık (≤100 karakter, #Shorts ile), açıklama ve etiketler aciklama.txt'den üretilir.
Kullanıcı videoyu YouTube uygulamasından elle yükler (API yüklemeleri denetimsiz projede gizliye kilitleniyor)."""
import os, re, sys
d = sys.argv[1]
lines = [l.strip() for l in open(os.path.join(d, "aciklama.txt"), encoding="utf-8").read().splitlines()]
body = [l for l in lines if l]
tags = [w for l in body if l.startswith("#") for w in l.split() if w.startswith("#")]
text = [l for l in body if not l.startswith("#")]
hook = re.sub(r"\s+", " ", text[0]).strip()
title = hook if len(hook) <= 88 else hook[:85].rsplit(" ", 1)[0] + "…"
title = f"{title} #Shorts"
desc = "\n\n".join(text[1:] + ["Her gün yeni bölüm: Instagram @cizgikesitai", " ".join(["#Shorts"] + tags[:10])])
yt_tags = ", ".join(t.lstrip("#") for t in tags[:12])
out = f"BAŞLIK:\n{title}\n\nAÇIKLAMA:\n{desc}\n\nETİKETLER:\n{yt_tags}\n"
open(os.path.join(d, "youtube.txt"), "w", encoding="utf-8").write(out)
print(out)
