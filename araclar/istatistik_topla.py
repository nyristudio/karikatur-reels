"""Yayınlanan her Reels'in Instagram istatistiklerini toplar (GitHub Actions'ta çalışır).

Çıktı: istatistik/reels.json (ham veri) ve istatistik/ozet.md (okunur tablo).
Her metrik tek tek istenir; Instagram'ın desteklemediği biri olursa atlanır.
"""
import glob, json, os, time, urllib.parse, urllib.request, urllib.error

TOKEN = os.environ.get("IG_ACCESS_TOKEN", "").strip()
API = ("https://graph.instagram.com/v21.0" if TOKEN.startswith("IG")
       else "https://graph.facebook.com/v21.0")
IG_USER_ID = os.environ.get("IG_USER_ID", "17841479805162580")
METRICS = ["views", "reach", "likes", "comments", "shares", "saved", "total_interactions",
           "ig_reels_avg_watch_time", "ig_reels_video_view_total_time"]


def get(path, **params):
    params["access_token"] = TOKEN
    url = f"{API}/{path}?{urllib.parse.urlencode(params)}"
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        return {"error": e.read().decode()[:300]}


def son_kapak():
    """Instagram'da son Reels'in görünen kapağını istatistik/son_kapak.jpg'ye indirir (bizim kapak.jpg çıkmış mı kontrolü)."""
    try:
        y = max(glob.glob("videolar/*/yayin.json"), key=lambda f: json.load(open(f)).get("zaman", "")); bolum = os.path.basename(os.path.dirname(y))
        os.makedirs("istatistik", exist_ok=True); not_ = "istatistik/son_kapak.txt"
        if os.path.exists(not_) and open(not_).read().strip() == bolum: return
        u = get(json.load(open(y))["media_id"], fields="thumbnail_url").get("thumbnail_url")
        if u:
            open("istatistik/son_kapak.jpg", "wb").write(urllib.request.urlopen(u, timeout=60).read()); open(not_, "w").write(bolum + "\n"); print("son kapak:", bolum)
    except Exception as e:  # noqa - kontrol hatası istatistiği durdurmaz
        print("kapak kontrolü atlandı:", e)


def main():
    if not TOKEN:
        print("IG_ACCESS_TOKEN yok"); return
    son_kapak()
    acc = get(IG_USER_ID, fields="username,followers_count,media_count")
    rows = []
    for yj in sorted(glob.glob("videolar/*/yayin.json")):
        folder = os.path.dirname(yj)
        meta = json.load(open(yj))
        row = {"bolum": os.path.basename(folder), "link": meta.get("link"), "yayin": meta.get("zaman")}
        for m in METRICS:
            d = get(f"{meta['media_id']}/insights", metric=m)
            if "data" in d and d["data"]:
                row[m] = d["data"][0]["values"][0]["value"]
            elif "error" in d:
                row.setdefault("hatalar", {})[m] = d["error"][:160]
                print("metrik hatası", m, d["error"][:160])
        jury = open(f"{folder}/ONAYLANDI").read().strip() if os.path.exists(f"{folder}/ONAYLANDI") else ""
        row["juri"] = jury.split(":")[1].split("—")[0].strip() if ":" in jury else ""
        rows.append(row)
    os.makedirs("istatistik", exist_ok=True)
    snap = {"zaman": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()), "hesap": acc, "reels": rows}
    json.dump(snap, open("istatistik/reels.json", "w"), ensure_ascii=False, indent=1)

    def f(v, k=1):
        return "-" if v is None else (f"{v / k:.1f}" if k != 1 else str(v))
    lines = [f"# İstatistik ({snap['zaman']})", "",
             f"@{acc.get('username')} — takipçi: {acc.get('followers_count')}, gönderi: {acc.get('media_count')}", "",
             "Kat = izlenme / hesabın medyan izlenmesi (3x üstü gerçek sıçrama, 1,5x altı normal gün). "
             "P+K/Erişim = (paylaşım + kaydetme) / erişim; keşfete çıkmanın en güçlü sinyali.", "",
             "| Bölüm | İzlenme | Kat | Erişim | Ort. izleme (sn) | Beğeni | Yorum | Paylaşım | Kaydetme | P+K/Erişim | Jüri |",
             "|---|---|---|---|---|---|---|---|---|---|---|"]
    izl = sorted(r["views"] for r in rows if r.get("views"))
    medyan = (izl[len(izl) // 2] if len(izl) % 2 else (izl[len(izl) // 2 - 1] + izl[len(izl) // 2]) / 2) if izl else 0
    for r in rows:
        r["kat"] = round(r["views"] / medyan, 1) if medyan and r.get("views") else None
        pk = (r.get("shares") or 0) + (r.get("saved") or 0)
        r["pk_erisim"] = round(pk * 100 / r["reach"], 2) if r.get("reach") else None
    json.dump(snap, open("istatistik/reels.json", "w"), ensure_ascii=False, indent=1)
    for r in sorted(rows, key=lambda r: -(r.get("views") or 0)):
        kat = "-" if r["kat"] is None else f"{r['kat']}x"
        pk = "-" if r["pk_erisim"] is None else f"%{r['pk_erisim']}"
        lines.append(f"| [{r['bolum']}]({r['link']}) | {f(r.get('views'))} | {kat} | {f(r.get('reach'))} | "
                     f"{f(r.get('ig_reels_avg_watch_time'), 1000)} | {f(r.get('likes'))} | {f(r.get('comments'))} | "
                     f"{f(r.get('shares'))} | {f(r.get('saved'))} | {pk} | {r.get('juri')} |")
    open("istatistik/ozet.md", "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
