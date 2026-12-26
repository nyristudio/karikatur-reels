"""Kendi sayfamız @komutasende.tr'den gelen ortak gönderi davetini kabul eder; video iki profilde birden görünür.
Başka hesapların davetine dokunmaz. Yalnız elle çalışır: .github/workflows/ortak_davet.yml
(Kullanıcı isteği 2026-12-25 12:29: "Komuta Sende'de at. İkisine dağıt.") Stok sırasını ve günlük yuvaları etkilemez."""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

IZINLI = {"komutasende.tr"}
TOKEN = os.environ.get("IG_ACCESS_TOKEN", "").strip()
API = "https://graph.facebook.com/v26.0"   # davet uçları yalnız Facebook/birleşik giriş anahtarıyla çalışır
UID = os.environ.get("IG_USER_ID") or "17841479805162580"  # @cizgikesitai


def call(method, path, **p):
    q = urllib.parse.urlencode({**p, "access_token": TOKEN})
    r = urllib.request.Request(f"{API}/{path}?{q}", method=method)
    try:
        with urllib.request.urlopen(r, timeout=60) as f:
            return json.load(f)
    except urllib.error.HTTPError as e:
        return {"error": re.sub(r"(EAA|IG)[A-Za-z0-9_\-]{20,}", "***", e.read().decode())[:300]}


def main():
    if not TOKEN or TOKEN.startswith("IG"):
        sys.exit("Bu anahtarla davet kabul edilemiyor.")
    r = call("GET", f"{UID}/collaborative_media", fields="id,permalink,username,timestamp", limit=25)   # kabul edilmiş ortak gönderiler
    ortak = [m for m in r.get("data", []) if m.get("username") in IZINLI or "komutasende" in str(m)]
    print("ortak gönderi listesi:", r.get("error") or f"{len(r.get('data', []))} gönderi", ortak[:3])
    no = re.sub(r"\D", "", os.environ.get("VIDEO_NO", ""))
    if no and any(m.get("id") == no for m in ortak):
        print("Bu video bu sayfada zaten ortak."); return   # kendi yayın kaydımızdaki video numarası (davet listesi boş dönerse)
    for deneme in range(3):   # davet yayından birkaç saniye sonra düşebilir
        r = call("GET", f"{UID}/collaboration_invites", limit=50)
        if "error" in r:
            print("Davet listesi okunamadı:", r["error"]); r = {}
        bizden = [d for d in r.get("data", []) if d.get("media_owner_username") in IZINLI]
        print("listede", len(r.get("data", [])), "davet, bizden", len(bizden))
        if bizden:
            break
        time.sleep(10)
    if not bizden and no:
        bizden = [{"media_owner_username": "komutasende.tr", "media_id": no}]
    if not bizden:
        sys.exit("Kabul edilecek davet bulunamadı. Zaten ortak olanlar: " + (", ".join(m.get("permalink", "?") for m in ortak) or "yok"))
    for d in bizden:
        s = call("POST", f"{UID}/collaboration_invites", media_id=d["media_id"], accept="true")
        print("@" + d["media_owner_username"], d["media_id"], "→", "kabul edildi" if s.get("success") else s)
        if not s.get("success"):
            sys.exit("Davet kabul edilemedi.")


if __name__ == "__main__":
    main()
