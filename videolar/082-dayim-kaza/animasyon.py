"""082: Cem Yılmaz — dayısının kazası (akraba anısı). Eski usul, eski_kit."""
import sys
sys.path.insert(0, "/home/claude/karikatur-reels/araclar")
from eski_kit import *

D = "/home/claude/aday12/7574189678274907410"
ep = Episode(D + "/src.mp4", D + "/tr.json", 40.2, {"kulede": "Yedikule'de", "yedi": ""})
HOOK = ("Dayım kaza yaptı…", "SONRA ŞOFÖRÜ ARADI!")
DAYI = {"tip": "abi", "shirt": "#8c5a3a", "pants": "#33415c"}
CEM = {"tip": "erkek", "shirt": "#2b2b33", "hair": "short", "beard": True}
MEMUR = {"tip": "erkek", "shirt": "#33415c", "cap": True, "pants": "#26304a"}

V = [
    dict(t=0.0, bg="sahne", cast=[(540, 1.05, CEM)], prop=[("mikrofon", 700, 800, 1.0)], sp=0,
         yazi=("1987, YEDİKULE", "#ffd23f"), yazi_y=560),
    dict(t=3.3, bg="sokak_gece", cast=[(700, 0.7, dict(DAYI, rot=-2.4, closed=True))], arka=[("otomobil_ters", 380, 1000, 1.0)], sp=None,
         shake=14, fx="yildiz", fx_xy=(540, 900), yazi=("5 TAKLA!", "#e8433f")),
    dict(t=5.0, bg="sokak_gece", cast=[(620, 0.9, dict(DAYI, rot=-1.0, wide=1.5, y=760))], arka=[("otomobil_ters", 200, 1050, 0.8)], sp=None, shake=6,
         yazi=("ÖN CAMDAN FIRLADI!", "#ffffff")),
    dict(t=6.58, bg="sokak_gece", cast=[(600, 0.9, dict(DAYI, rot=-1.57, closed=True, y=820))], sp=None,
         arka=[("otomobil_ters", 150, 1060, 0.6)], fx="zz", fx_xy=(560, 1150), yazi=("300 METRE İLERİDE YATIYOR", "#ffffff")),
    dict(t=10.88, bg="sokak_gece", cast=[(600, 0.9, dict(DAYI, rot=-1.57, closed=True, y=820))], sp=None, zoom=1.15, cy=1050,
         yazi=("YARIM SAAT SONRA…", "#9fd6ff"), fx="zz", fx_xy=(560, 1150)),
    dict(t=12.86, bg="sokak_gece", cast=[(420, 1.0, dict(DAYI, look=(0.8, 0), wide=1.4))], arka=[("otomobil_ters", 870, 1060, 0.75)], sp=None,
         fx="unlem", fx_xy=(560, 820), yazi=("İLERİDE BİR KAZA VAR!", "#ffd23f")),
    dict(t=18.64, bg="sokak_gece", cast=[(420, 1.0, dict(DAYI, look=(0.8, 0), smile=0.5, kol="isaret"))], sp=0,
         arka=[("otomobil_ters", 870, 1060, 0.75)], balon=("Dur lan, yardım edeyim!", 540, 560, (450, 760))),
    dict(t=22.72, bg="sokak_gece", cast=[(330, 0.95, dict(DAYI, look=(0.8, 0))), (760, 0.95, dict(MEMUR, look=(-0.8, 0)))], sp=0,
         balon=("Memur bey, hayırdır?", 360, 560, (330, 760))),
    dict(t=26.58, bg="sokak_gece", cast=[(330, 0.95, dict(DAYI, look=(0.8, 0))), (760, 0.95, dict(MEMUR, look=(-0.8, 0)))], sp=1,
         balon=("Şoförü bulamıyoruz!", 720, 560, (760, 760)), yazi=("ÇOK BÜYÜK KAZA", "#ffffff"), yazi_y=360),
    dict(t=31.96, bg="sokak_gece", cast=[(330, 1.0, dict(DAYI, look=(0.8, 0), angry=0.8, kol="yukari")), (760, 0.95, dict(MEMUR, look=(-0.8, 0)))],
         sp=0, fx="ofke", fx_xy=(330, 700), balon=("Ulan insanlık öldü mü?!", 540, 560, (330, 760))),
    dict(t=34.86, bg="orman_gece", cast=[(300, 0.9, dict(DAYI, look=(1, 0), dx_hiz=60)), (620, 0.9, dict(MEMUR, look=(1, 0), dx_hiz=60))],
         sp=None, yazi=("ŞOFÖRÜ BERABER ARIYORLAR…", "#ffd23f")),
    dict(t=37.48, bg="sahne", cast=[(540, 1.05, dict(CEM, smile=0.9))], prop=[("mikrofon", 700, 800, 1.0)], sp=0,
         yazi=("ŞOFÖR: DAYIM 😅", "#ffd23f")),
]
run(ep, bolum(ep, V, HOOK, "Sizin ailede böyle biri var mı?"), sys.argv)
