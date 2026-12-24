"""Onaylı ve henüz yayınlanmamış bölümleri Instagram'a Reels olarak gönderir.

GitHub Actions içinde çalışır (bkz. .github/workflows/yayinla.yml).
Gizli anahtar: IG_ACCESS_TOKEN (depo ayarlarında "secret" olarak durur, koda yazılmaz).

Bir bölüm şu durumda yayınlanır:
  videolar/<bölüm>/ONAYLANDI  var   (Viral Jürisi onayı)
  videolar/<bölüm>/KULLANICI_ONAYI var (kullanıcı videoyu görüp "yayınla" dedi)
  videolar/<bölüm>/yayin.json yok   (daha önce yayınlanmamış)
Video ve kapak, jsDelivr üzerinden herkese açık adresle Instagram'a verilir.
"""
import glob, json, os, subprocess, sys, time, urllib.parse, urllib.request, urllib.error

# Birleşik girişten (system-user) alınan anahtar graph.facebook.com ile çalışır;
# Instagram girişi anahtarı (IG... ile başlar) graph.instagram.com ile.
TOKEN_PEEK = os.environ.get("IG_ACCESS_TOKEN", "").strip()
API = ("https://graph.instagram.com/v21.0" if TOKEN_PEEK.startswith("IG")
       else "https://graph.facebook.com/v21.0")
IG_USER_ID = os.environ.get("IG_USER_ID", "17841479805162580")  # @cizgikesitai
REPO = os.environ.get("GITHUB_REPOSITORY", "nyristudio/karikatur-reels")
TOKEN = os.environ.get("IG_ACCESS_TOKEN", "").strip()


def call(method, path, soft=False, **params):
    params["access_token"] = TOKEN
    q = urllib.parse.urlencode(params)
    if method == "GET":
        req = urllib.request.Request(f"{API}/{path}?{q}")
    else:
        req = urllib.request.Request(f"{API}/{path}", data=q.encode(), method="POST")
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        msg = e.read().decode()[:500]
        if soft:
            return {"error": msg}
        sys.exit(f"Instagram hatası ({path}): {msg}")


def public_url(path, sha):
    # jsDelivr depo 50 MB'ı geçince dosya vermiyor (2026-12-05); GitHub'ın ham dosya adresi kullanılır.
    return f"https://raw.githubusercontent.com/{REPO}/{sha}/{path}"


def publish(folder, sha, uid):
    caption = open(os.path.join(folder, "aciklama.txt"), encoding="utf-8").read().strip()
    try:  # 5 etiket sınırı, görünmez karakter, em dash (araclar/aciklama_kontrol.py)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from aciklama_kontrol import temizle
        caption, notlar = temizle(caption)
        for n in notlar:
            print("  açıklama:", n)
    except Exception as e:  # noqa - denetim hatası yayını durdurmaz
        print("  açıklama denetimi atlandı:", e)
    # Gerçekçi yapay zekâ görüntüsü olan bölümde (klasörde YAPAY_ZEKA dosyası) Instagram'ın etiketi açılır; yalnız yüklerken verilebilir.
    etiket = {"is_ai_generated": "true"} if os.path.exists(os.path.join(folder, "YAPAY_ZEKA")) else {}
    box = call("POST", f"{uid}/media", media_type="REELS",
               video_url=public_url(f"{folder}/video.mp4", sha),
               cover_url=public_url(f"{folder}/kapak.jpg", sha),
               caption=caption, share_to_feed="true", **etiket)
    cid = box["id"]
    print(folder, "→ kapsayıcı", cid)
    for _ in range(90):
        info = call("GET", cid, fields="status_code,status")
        st = info.get("status_code")
        print("  durum:", st, info.get("status", ""))
        if st == "FINISHED":
            break
        if st in ("ERROR", "EXPIRED"):
            sys.exit(f"Instagram videoyu işleyemedi: {folder}")
        time.sleep(10)
    res = call("POST", f"{uid}/media_publish", creation_id=cid)
    link = call("GET", res["id"], fields="permalink").get("permalink")
    print("  yayınlandı:", link)
    with open(os.path.join(folder, "yayin.json"), "w") as f:
        json.dump({"media_id": res["id"], "link": link,
                   "zaman": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())}, f, ensure_ascii=False, indent=1)


def wait_ready(cid, label):
    for _ in range(90):
        st = call("GET", cid, fields="status_code").get("status_code")
        print(f"  {label} durum:", st)
        if st == "FINISHED":
            return True
        if st in ("ERROR", "EXPIRED"):
            return False
        time.sleep(10)
    return False


# Otomatik hikâye KAPALI (kullanıcı isteği 2026-12-17): API hikâyeye Reels'e giden tıklanabilir paylaşım atamıyor;
# kullanıcı hikâyeyi Instagram'dan elle (Reels > paylaş > Hikâyene ekle) atıyor. Açmak için True yap.
HIKAYE_OTOMATIK = False


def publish_story(folder, sha, uid):
    """Reels'in 58 sn'lik hikâye sürümünü (hikaye.mp4) hikâyeye atar. Hata yayını durdurmaz."""
    try:
        box = call("POST", f"{uid}/media", media_type="STORIES",
                   video_url=public_url(f"{folder}/hikaye.mp4", sha), soft=True)
        if "id" not in box:
            print("  hikâye atılamadı:", box); return
        if not wait_ready(box["id"], "hikâye"):
            print("  hikâye işlenemedi"); return
        res = call("POST", f"{uid}/media_publish", creation_id=box["id"], soft=True)
        print("  hikâye yayınlandı:", res)
        if "id" in res:
            with open(os.path.join(folder, "hikaye.json"), "w") as f:
                json.dump({"media_id": res["id"], "zaman": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())}, f)
    except Exception as e:  # noqa
        print("  hikâye hatası:", e)


def main():
    todo = sorted(d for d in glob.glob("videolar/*")
                  if os.path.exists(f"{d}/ONAYLANDI") and os.path.exists(f"{d}/KULLANICI_ONAYI")
                  and not os.path.exists(f"{d}/yayin.json"))
    stories = [] if not HIKAYE_OTOMATIK else sorted(d for d in glob.glob("videolar/*")
                     if os.path.exists(f"{d}/yayin.json") and os.path.exists(f"{d}/hikaye.mp4")
                     and not os.path.exists(f"{d}/hikaye.json"))
    if not todo and not stories:
        print("Yayınlanacak yeni bölüm yok."); return
    if not TOKEN:
        print("IG_ACCESS_TOKEN tanımlı değil; yayın atlandı. Bekleyen:", todo); return
    me = call("GET", IG_USER_ID, fields="username")
    print("Hesap:", me.get("username"), "| API:", API)
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    for d in todo[:1]:  # her çalışmada en fazla 1 Reels
        publish(d, sha, IG_USER_ID)
        if HIKAYE_OTOMATIK and os.path.exists(f"{d}/hikaye.mp4"):
            publish_story(d, sha, IG_USER_ID)
    for d in stories[:1]:  # Reels'i olup hikâyesi atılmamış bölüm
        publish_story(d, sha, IG_USER_ID)


if __name__ == "__main__":
    main()
