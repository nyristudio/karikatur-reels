"""Bölüm kapakları: python3 araclar/kapaklar.py [numara…]  (boş = hepsi). Motor: kapak_kit.py"""
import sys
from kapak_kit import *
K = {}
def k(no, ust, baslik, kim, renk, prop=None, bg=None, kis=None, **a): K[no] = dict(ust=ust, baslik=baslik.split('|'), kim=kim, renk=renk, prop=prop, bg=bg, kis=kis, **a)
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kapak_liste.py')).read(), 'kapak_liste.py', 'exec'))
_S = [l.strip()[:3] for l in open(KOK + '/stok_sira.txt') if l.strip() and l[0] != '#']; _D = ['sari', 'mavi', 'kirmizi', 'yesil', 'mor', 'turuncu', 'turkuaz', 'pembe']
for _n, _a in K.items():      # renk verilmemişse yayın sırasına göre: profilde yan yana aynı renk gelmesin
    if not _a['renk']: _a['renk'] = _D[(_S.index(_n) if _n in _S else int(_n)) % 8]
def ciz(no, yol=None):
    import glob
    d = [x for x in glob.glob(f'{KOK}/videolar/{no}-*') if no != '117' or 'koyun' in x][0]; a = dict(K[no]); esk = dict(P); g = kadro(os.path.basename(d)); kis = {**g.get('KIS', {}), **(a.pop('kis') or {})}
    P.update({**esk, **{q: v for q, v in P.items()}})
    if isinstance(a.get('on'), str): a['on'] = eval(a['on'], {**globals(), **g})
    afis(yol or d + '/kapak.jpg', kis, seed=int(no), **a); P.clear(); P.update(esk); return d
if __name__ == '__main__':
    for n in (sys.argv[1:] or sorted(K)): print(ciz(n, f'/tmp/kp/{n}.jpg' if os.environ.get('DENE') else None))
