"""Stoktan sıradaki bölümü seç (zamanlı çalışma).
Yayın saatleri (İstanbul): 12, 14, 16, 18, 20 (kullanıcı isteği 2026-12-17: günde 5). GitHub'ın zamanlayıcısı gecikip atlayabildiği için
her 20 dakikada bir çalışılır; bugünkü stok yayını sayısı, saati gelmiş yuvalardan azsa
ve son stok yayınından en az 90 dk geçtiyse en eski STOK_ONAYLI bölüme KULLANICI_ONAYI yazılır."""
import glob, os, re
from datetime import datetime, timedelta, timezone

IST = timezone(timedelta(hours=3))
SLOTS = [12, 14, 16, 18, 20]
now = datetime.now(IST)
today = now.strftime("%Y-%m-%d")
due = sum(1 for h in SLOTS if now.hour >= h)

done, last = 0, None
for f in glob.glob("videolar/*/KULLANICI_ONAYI"):
    m = re.search(r"stoktan otomatik \((\d{4}-\d{2}-\d{2}) (\d{2}:\d{2})\)", open(f).read())
    if m:
        ts = datetime.strptime(m.group(1) + " " + m.group(2), "%Y-%m-%d %H:%M").replace(tzinfo=IST)
        last = ts if last is None or ts > last else last
        if m.group(1) == today:
            done += 1

# Bugün başka yoldan (anında onay) yapılan yayınlar da yuvayı doldurur
import json
for f in glob.glob("videolar/*/yayin.json"):
    try:
        z = datetime.strptime(json.load(open(f))["zaman"], "%Y-%m-%d %H:%M UTC").replace(tzinfo=timezone.utc).astimezone(IST)
    except Exception:
        continue
    if z.strftime("%Y-%m-%d") == today and "stoktan otomatik" not in open(os.path.dirname(f) + "/KULLANICI_ONAYI").read():
        done += 1
        last = z if last is None or z > last else last

print(f"Saat {now:%H:%M}, saati gelen yuva {due}, bugün yayınlanan {done}, son {last}")
if done >= due or now.hour >= 22:
    raise SystemExit(0)
if last and now - last < timedelta(minutes=90):
    print("Son yayından 90 dk geçmedi, bekleniyor"); raise SystemExit(0)
# Büyüme Şefi'nin sırası (stok_sira.txt) önce, sonra kalanlar klasör sırasıyla
sira = []
if os.path.exists("stok_sira.txt"):
    for l in open("stok_sira.txt", encoding="utf-8"):
        l = l.strip()
        if l and not l.startswith("#") and os.path.isdir(f"videolar/{l}"):
            sira.append(f"videolar/{l}/")
sira += [d for d in sorted(glob.glob("videolar/*/")) if d not in sira]
for d in sira:
    if os.path.exists(d + "STOK_ONAYLI") and not os.path.exists(d + "KULLANICI_ONAYI") \
            and not os.path.exists(d + "REDDEDILDI") and not os.path.exists(d + "yayin.json"):
        open(d + "KULLANICI_ONAYI", "w").write(f"Kullanıcı onayı: stoktan otomatik ({now:%Y-%m-%d %H:%M})\n")
        print("Stoktan seçildi:", d)
        break
else:
    print("Stokta onaylı bölüm yok")
