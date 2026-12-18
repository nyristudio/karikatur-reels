"""109: Köydeki lakaplar — 35'lik Tayyar, Cin Ali, Pinokyo Cemal, Çiğ Hacer. Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday14/7715510897464200456"
ep = Episode(D + "/src.mp4", D + "/tr.json", 41.5, {"tayar": "Tayyar", "Cinali": "Cin Ali", "sız": "zeki", "çaptiydi.": "çarpıktı.", "Pinokyu": "Pinokyo",
    "cemal": "Cemal", "gerinde": "yerinde", "hacer": "Hacer", "Yangından": "Yangından", "tarayı.": "kaçardı.", "ahlak": "Ağlak", "Hasas": "Hasan", "donbili": "dombili"})
HOOK = ("Köyün lakapları…", "SONUNDA BANA DA TAKTILAR!")
OKAN = {"tip": "erkek", "shirt": "#4b7fc7", "hair": "short"}
NINE = {"tip": "kadin", "shirt": "#7a4a6a", "hair_col": "#cfcfcf"}
HALA = {"tip": "kadin", "shirt": "#5aa05a", "hair_col": "#5a3a20"}
L = (300, 0.95); R = (780, 0.95)
def iki(sp, o={}, n={}):
    return dict(bg="oda", cast=[(L[0], L[1], dict(OKAN, look=(0.8, 0), **o)), (R[0], R[1], dict(NINE, look=(-0.8, 0), **n))], sp=sp)
V = [
    dict(iki(1, n=dict(smile=0.8)), t=0.0, yazi=("35'LİK TAYYAR", "#ffd23f"), yazi_y=600),
    dict(t=3.0, bg="sokak", cast=[(540, 0.6, {"tip": "abi", "shirt": "#8c5a3a", "y": 1060})], sp=0, yazi=("BOYU 1.35!", "#ffffff")),
    dict(iki(1, n=dict(smile=0.9)), t=7.0, yazi=("CİN ALİ", "#ffd23f")),
    dict(t=13.0, bg="sokak", cast=[(540, 0.9, {"tip": "erkek", "shirt": "#5aa05a", "hair": "short", "tilt": 0.4})], sp=0, yazi=("3 HARFLİLER ÇARPMIŞ", "#ffffff")),
    dict(t=16.0, bg="sokak", cast=[(540, 0.9, {"tip": "erkek", "shirt": "#c8553d", "hair": "short", "kol": "isaret"})], sp=0, yazi=("PİNOKYO CEMAL: KOLU TAHTA", "#ffd23f")),
    dict(t=21.0, bg="sokak", cast=[(540, 0.9, {"tip": "kadin", "shirt": "#e0b040", "hair_col": "#8a4a2a", "wide": 1.3})], sp=0, yazi=("ÇİĞ HACER: YANGINDAN İLK O KAÇTI", "#e8433f")),
    dict(iki(0, o=dict(angry=0.8, kol="isaret")), t=28.0, fx="ofke", fx_xy=(300, 600), balon=("Kim takıyor bu acımasız lakapları?!", 540, 560, (300, 740))),
    dict(t=33.0, bg="oda", cast=[(300, 0.95, dict(OKAN, dx_hiz=-200, angry=0.8)), (780, 0.95, dict(NINE, look=(-0.8, 0), smile=0.6))], sp=1,
         yazi=("KAPIYI ÇARPIP ÇIKTI…", "#ffffff")),
    dict(t=34.0, bg="oda", cast=[(400, 0.95, dict(HALA, smile=1.0, kol="isaret")), (780, 0.95, dict(NINE, look=(-0.8, 0), smile=1.0))], sp=1,
         yazi=("YAZ: AĞLAK PANDA!", "#e8433f")),
]
run(ep, bolum(ep, V, HOOK, "Sizin köyde hangi lakaplar var?"), sys.argv)
