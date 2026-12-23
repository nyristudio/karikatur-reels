import sys; sys.path.insert(0, '/home/claude/karikatur-reels/araclar')
from yeni_kit import *
KIS = dict(ben=dict(stil='kisa', sakal='sakal', ust='#5b7f8f', beden='iri', kiyafet='kapusonlu'), dede=dict(yasli=True, stil='tepekel', bas='takke', sakal='sakal', sac='#e8e4dc', kiyafet='yelek', ust='#5a4a3a'), cakir=dict(kiyafet='takim', ust='#1d1d28', alt='#1d1d28', stil='yan', sakal='biyik', kravat='#23232b'))
def tvde(c, t, d):
    c.save(); c.translate(790, 1440); c.scale(1.7, 1.7); P['tv'](c, t); c.restore(); c.save(); rr(c, 790 - 1.7 * 170, 1440 - 1.7 * 370, 1.7 * 340, 1.7 * 200, 10); c.clip(); kisi(c, 790, 1690, .92, t, max(0, math.sin(t * 9)) * .6, golge=False, poz='anlat', konusuyor=True, **KIS['cakir']); c.restore()
SAH = [
    S(0, 'salon', 'dede@300:dusun/normal+>', 'ben', ek=tvde),
    S(3.2, 'mor', 'cakir@540:bel/sinsi', 'ben', yazi="DİZİDE ÇAKIR'I VURDULAR"),
    S(7.0, 'salon', 'ben@290:dur/normal+>; dede@790:isaret_sol/kizgin+<', 'ben', balon=('dede', "Çakır ölmez oğlum!")),
    S(8.9, 'salon', 'ben@290:iki_el/soku+>; dede@790:bagli/normal+<', 'ben', balon=('ben', "Dede, cenazesini kaldırdılar!")),
    S(12.4, 'salon', 'ben@290:anlat/uzgun+>; dede@790:bagli/tiksin+<', 'ben', yazi="GIYABİ CENAZE NAMAZI BİLE KILINDI"),
    S(15.7, 'salon', 'ben@290:bel/yorgun+>; dede@790:isaret_sol/kizgin+<', 'ben', balon=('dede', "Benim bildiğim Çakır ölmez! Çıkar bir yerden!")),
    S(19.4, 'salon_gece', 'ben@250:dur/normal+>', 'ben', yazi="BİRKAÇ GÜN SONRA…", ek=tvde),
    S(24.6, 'salon_gece', 'ben@250:yuz/soku+>', 'ben', yazi="ÇAKIR CANLI YAYINDA RÖPORTAJ VERİYOR!", ek=tvde, fx='unlem'),
    S(27.6, 'salon_gece', 'dede@300:it/sinsi+>; ben@790:dur/soku+<', 'ben', yazi="DEDEM BENİ DÜRTTÜ"),
    S(29.3, 'sari', 'dede@300:isaret/gulme+>; ben@790:yuz/soku+<', 'ben', yazi="\"GÖRÜYOR MUSUN? ÖLMEMİŞ!\"", fx=['flas', 'yildiz@dede']),
    S(33.4, 'salon_gece', 'dede@540:bel/sinsi', 'ben', yazi="BEN SANA DEMEDİM Mİ?"),
]
kur('7494608669259189512', 37.6, KIS, SAH, ("Dedem \"Çakır ölmez\" dedi…", "BİR GÜN TELEVİZYONA ÇIKTI!"), "Senin deden hangi diziyi gerçek sanıyordu?",
    dict(hesap='@gungorcebeci', anlatan='Güngör Cebeci', izl='174 bin', tur='Kendi anısı (dede)', juri=[9, 9, 10, 10, 10, 10], kapak=30.5, serit='DEDEM HAKLIYMIŞ',
         ozet="Dizide Çakır ölünce herkes ağladı, dede inanmadı: \"Çıkar bir yerden.\" Birkaç gün sonra oyuncu röportaja çıkınca dede dürttü.", etiket=['#dedem', '#kurtlarvadisi', '#çakır', '#komikanılar']),
    fix={'Kerapaşarlar': 'Karahanlılar', 'Kıyabı': 'Gıyabi', 'düzenliyorum': 'kılıyorlar', 'Söportaj': 'Röportaj', 'dırttı': 'dürttü', 'Görünmüsün': 'Görüyor musun'})
