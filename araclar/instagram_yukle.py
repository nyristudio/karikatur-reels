"""Bir bölümü Instagram Reels olarak yayınlar (resmi Instagram Graph API).

Gerekenler (bir kez kurulur):
  IG_USER_ID       Instagram profesyonel hesabının kimliği
  IG_ACCESS_TOKEN  uzun ömürlü erişim anahtarı (instagram_content_publish izni)
Video ve kapak, Instagram'ın indirebileceği herkese açık bir adreste olmalı
(VIDEO_URL / COVER_URL). Depo gizliyse GitHub Releases yerine bu adresler
başka bir herkese açık depolamadan verilmeli.

Kullanım:
  python3 instagram_yukle.py videolar/001-portakalci VIDEO_URL COVER_URL
"""
import os, sys, time, json, urllib.parse, urllib.request

API = "https://graph.instagram.com/v21.0"


def call(method, path, **params):
    params["access_token"] = os.environ["IG_ACCESS_TOKEN"]
    data = urllib.parse.urlencode(params).encode()
    if method == "GET":
        req = urllib.request.Request(f"{API}/{path}?{data.decode()}")
    else:
        req = urllib.request.Request(f"{API}/{path}", data=data, method="POST")
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def main():
    folder, video_url, cover_url = sys.argv[1:4]
    caption = open(os.path.join(folder, "aciklama.txt"), encoding="utf-8").read().strip()
    uid = os.environ["IG_USER_ID"]
    box = call("POST", f"{uid}/media", media_type="REELS", video_url=video_url,
               cover_url=cover_url, caption=caption, share_to_feed="true")
    cid = box["id"]
    print("kapsayıcı:", cid)
    for _ in range(60):  # video işlenene kadar bekle (en fazla ~10 dk)
        st = call("GET", cid, fields="status_code")["status_code"]
        print("durum:", st)
        if st == "FINISHED":
            break
        if st == "ERROR":
            sys.exit("Instagram videoyu işleyemedi")
        time.sleep(10)
    res = call("POST", f"{uid}/media_publish", creation_id=cid)
    print("yayınlandı:", res["id"])
    with open(os.path.join(folder, "yayin.json"), "w") as f:
        json.dump({"media_id": res["id"], "zaman": time.strftime("%Y-%m-%d %H:%M")}, f)


if __name__ == "__main__":
    main()
