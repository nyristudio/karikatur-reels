"""Stoktan sıradaki bölümü seç (zamanlı çalışma).
Yayın saatleri (İstanbul): 12, 15, 18, 21 (kullanıcı isteği 2026-12-17 18:47: günde 4). GitHub'ın zamanlayıcısı gecikip atlayabildiği için
her 20 dakikada bir çalışılır; bugünkü stok yayını sayısı, saati gelmiş yuvalardan azsa
ve son stok yayınından en az 90 dk geçtiyse en eski STOK_ONAYLI bölüme KULLANICI_ONAYI yazılır."""
import glob, os, re
from datetime import datetime, timedelta, timezone

IST = timezone(timedelta(hours=3))
SLOTS = [12, 15, 18, 21]
now = datetime.now(IST)
today = now.strftime("%Y-%m-%d")
# Tek günlük istisnalar (yayin_istisna.txt): "2026-12-24 21 ATLA" o yuvayı kaldırır, "2026-12-25 10 EK <bölüm>" o güne yuva ekler
# ve o bölümü öne alır. Günü geçen satırların etkisi yoktur.
EK = []
if os.path.exists("yayin_istisna.txt"):
    for l in open("yayin_istisna.txt", encoding="utf-8"):
        m = re.match(r"^(\d{4}-\d{2}-\d{2})\s+(\d{1,2})\s+(ATLA|EK)(?:\s+(\S+))?\s*$", l.strip())
        if not m or m.group(1) != today:
            continue
        h = int(m.group(2))
        if m.group(3) == "ATLA":
            SLOTS = [x for x in SLOTS if x != h]
        else:
            SLOTS = sorted(set(SLOTS) | {h})
            if m.group(4):
                EK.append(f"videolar/{m.group(4)}/")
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
# Kullanıcı önceliği (2026-12-23 "bu videoları stokta ön sıralara al"): stok_oncelik.txt'deki numara aralıkları hep önce;
# kendi içlerindeki sıra stok_sira.txt'den gelir. Aralık bitince eski stok normal sırasıyla sürer.
try:
    ARALIK = [tuple(map(int, l.split("-"))) for l in open("stok_oncelik.txt", encoding="utf-8") if re.match(r"^\d+-\d+\s*$", l)]
except Exception:
    ARALIK = []
def _oncelikli(d):
    m = re.match(r"videolar/(\d+)", d)
    return bool(m) and any(x <= int(m.group(1)) <= y for x, y in ARALIK)
sira.sort(key=lambda d: not _oncelikli(d))  # sort kararlı: iç sıra bozulmaz
sira.sort(key=lambda d: d not in EK)  # bugüne özel eklenen bölüm en önde

# --- Aynı hikâye kontrolü (kullanıcı isteği 2026-12-22: 027 ön koltuk, 015'in tekrarıydı) ---
# Daha önce yayınlanmış ya da reddedilmiş bir bölümle aynı hikâye stoktan yayınlanmaz.
# Ölçü: aynı kaynak video ID'si ya da kanca yazısında en az 4 ortak kök ve küçük kümenin %60'ı.
# Bilerek yeniden yayın için bölüm klasörüne TEKRAR_IZNI dosyası koy.
def _oku(d, ad):
    try:
        return open(d + ad, encoding="utf-8").read()
    except Exception:
        return ""

_STOP = set("bir bu ve ile ama için gibi diye dedi neden nasıl sonra bana beni onu ona ben sen kendi bütün".split())
def _imza(d):
    md = _oku(d, "kaynak.md")
    kaynak = re.search(r"^\|\s*Kaynak\s*\|([^|]*)", md, re.M)
    kid = re.search(r"\d{15,}|reel/[A-Za-z0-9_-]+", kaynak.group(1)) if kaynak else None
    kanca = re.search(r"Kanca yazısı\s*\|([^|]*)", md)
    w = re.findall(r"[a-zçğıöşü0-9]+", (kanca.group(1) if kanca else "").replace("I", "ı").replace("İ", "i").lower())
    return (kid.group(0) if kid else None), {x[:5] for x in w if (len(x) >= 3 or x.isdigit()) and x not in _STOP}

_eski = [(e, *_imza(e)) for e in glob.glob("videolar/*/")
         if os.path.exists(e + "yayin.json") or os.path.exists(e + "REDDEDILDI")]
def ayni_hikaye(d):
    if os.path.exists(d + "TEKRAR_IZNI"):
        return None
    kid, kok = _imza(d)
    for e, ekid, ekok in _eski:
        if e == d:
            continue
        if kid and kid == ekid:
            return e
        ort = kok & ekok
        if kok and ekok and len(ort) >= 4 and len(ort) / min(len(kok), len(ekok)) >= 0.6:
            return e
    return None

for d in sira:
    if os.path.exists(d + "STOK_ONAYLI") and not os.path.exists(d + "KULLANICI_ONAYI") \
            and not os.path.exists(d + "REDDEDILDI") and not os.path.exists(d + "yayin.json"):
        e = ayni_hikaye(d)
        if e:
            print(f"Atlandı (aynı hikâye: {e}):", d)
            continue
        open(d + "KULLANICI_ONAYI", "w").write(f"Kullanıcı onayı: stoktan otomatik ({now:%Y-%m-%d %H:%M})\n")
        print("Stoktan seçildi:", d)
        break
else:
    print("Stokta onaylı bölüm yok")
