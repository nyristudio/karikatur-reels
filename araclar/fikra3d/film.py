"""Hızlı kurgu: hazır 3B kütüphane kareleri + özgün ses → video.mp4 (video başına ~1-2 dk).
   python3 film.py <bölüm> [on]     on = yalnız ön izleme sayfası (/tmp/on_<bölüm>.jpg)
   Bölüm tarifi bolumler.py içinde. Sahne satırı: "söz başı | mekân | kişi poz [x] [*] [<] ; ... | ekler"
     *  bu sahnede ağzı oynayan (sözü aktarılan) kişi     <  sola bak
     ekler: yakin (konuşana yakın plan) · genis · +eşya@x,z,ölçek · "kısa yazı" (konuşma balonu simgesi)"""
import os, sys, json, subprocess, re, numpy as np, cv2, cairo
B = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(B, '..', '..'); sys.path[:0] = [B, os.path.join(K, 'araclar')]
import toon
from toon import text, rrect, karaoke, caption_chunks
from bolumler import BOLUM
LIB = os.environ.get('LIB', '/tmp/lib'); HAM = os.environ.get('HAM', '/tmp/s'); FPS = 30; W, H = 1080, 1920
BG = 288.; cv2.setNumThreads(1)
norm = lambda s: re.sub(r'[^a-zçğıöşüâ0-9 ]', '', s.replace('İ', 'i').replace('I', 'ı').lower()).strip()
_spr, _bg = {}, {}
def spr(ad):
    if ad not in _spr:
        if ad.startswith('araba_'):              # sarı arabayı boya
            im = spr('araba').copy(); h = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2HSV); q = (h[..., 0] > 12) & (h[..., 0] < 32) & (h[..., 1] > 70); g = h[..., 2].astype(np.float32); r = {'beyaz': (1.02, 1.0, .98), 'kirmizi': (.13, .10, .92)}[ad[6:]]
            im[..., :3][q] = np.clip(g[q][:, None] * r, 0, 255).astype(np.uint8); _spr[ad] = im; return im
        if not os.path.exists(f'{LIB}/{ad}.png'): raise SystemExit('KARE YOK: ' + ad)
        im = cv2.imread(f'{LIB}/{ad}.png', -1); a = im[..., 3:].astype(np.uint16); _spr[ad] = np.dstack([(im[..., :3] * a // 255).astype(np.uint8), im[..., 3]])
    return _spr[ad]
def bg(ad, bl):
    if (ad, bl) not in _bg:
        im = cv2.imread(f'{LIB}/m_{ad}.jpg')
        if ad == 'cehennem': k = np.clip((im[..., 2:].astype(np.float32) - 120) / 100, 0, 1); im = np.clip(im * (1 - k * np.array([.72, .30, 0])), 0, 255).astype(np.uint8)   # solgun alevleri turuncuya çek
        _bg[ad, bl] = cv2.GaussianBlur(im, (0, 0), 3.2) if bl else im
    return _bg[ad, bl]

class Film:
    def __init__(s, ad):
        s.ad = ad; b = s.b = BOLUM[ad]; s.src = f"{HAM}/{b['ses']}.mp4"; J = json.load(open(f"{HAM}/{b['ses']}.json")); fix = b.get('fix', {}); W0 = []
        AD = ('temel', 'fadime', 'dursun', 'allah', 'azrail', 'rusya', 'türk', 'kayseri')
        J = [x for x in J if 'altyazı' not in norm(x['t']) and norm(x['t']) not in ('müzik', 'yayında')]      # yazıya dökme uydurmaları
        for x, y in zip(J, J[1:]):            # cümle sonu noktası eksikse koy (altyazı orada bölünsün)
            if x['w'] and y['w'] and norm(x['w'][-1][2]) not in ('ve', 'ki', 'ama', 'bir', 'da', 'de', 'diye', 'yoksa', 'için') and x['w'][-1][2].strip()[-1:].isalnum() and y['w'][0][2].strip()[:1].isupper() and not norm(y['w'][0][2]).startswith(AD): x['w'][-1][2] += '.'
        for x in J:
            by = [w for _, _, w in x['w'] if w.strip()[:1].isupper()]
            if len(x['w']) >= 5 and len(by) > .6 * len(x['w']): x['w'] = [[a, z, w if i == 0 or norm(w).startswith(AD) else w.lower()] for i, (a, z, w) in enumerate(x['w'])]
            for a, z, w in x['w']:            # kesme işaretinden bölünen ekleri birleştir (Allah + 'a)
                if W0 and not w.startswith(' ') and w.strip()[:1] in "'’-": W0[-1] = (W0[-1][0], z, W0[-1][2] + w.strip())
                elif w.strip(): W0.append((a, z, w.strip()))
        a0, a1 = b['kes'][0], b['kes'][-1]; W0 = [w for w in W0 if a0 - .05 <= w[0] < a1]
        # altyazı düzeltmesi: "yanlış söz": "doğru söz" (birden çok kelime olabilir)
        for y, d in fix.items():
            ys = norm(y).split(); i = 0; n = len(ys); bul = 0
            while i <= len(W0) - n:
                if [norm(w[2]) for w in W0[i:i + n]] == ys:
                    ds = d.split(); t0, t1 = W0[i][0], W0[i + n - 1][1]; m = max(1, len(ds)); W0[i:i + n] = [(t0 + (t1 - t0) * j / m, t0 + (t1 - t0) * (j + 1) / m, w) for j, w in enumerate(ds)]; bul = 1; i += m
                else: i += 1
            if not bul: print('DÜZELTME BULUNAMADI:', ad, y)
        # ölü havayı kes: kelime araları .55 sn'den uzunsa kısalt
        el = b.get('at', []); P = []; c = a0
        ses = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', s.src, '-ar', '16000', '-ac', '1', '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
        s.env0 = np.sqrt(np.convolve(ses ** 2, np.ones(640) / 640, 'same')[::160]); thr = max(.012, np.percentile(s.env0, 92) * .16)
        for (a, z, _), (a2, _, _) in zip(W0, W0[1:]):
            if a2 - z > .60:
                q = s.env0[int(z * 100):int(a2 * 100)] < thr; i0 = int(z * 100)
                run = [i for i in range(len(q)) if q[i]]      # yalnız gerçekten sessiz olan bölümü at
                if len(run) > 45 and run[-1] - run[0] < len(run) * 1.25: x0, x1 = (i0 + run[0]) / 100 + .20, (i0 + run[-1]) / 100 - .16; el = el + [(x0, x1)] if x1 - x0 > .1 else el
        for x0, x1 in sorted(el):
            if x0 > c: P.append((c, x0))
            c = max(c, x1)
        P.append((c, a1)); s.P = P; s.kuyruk = b.get('kuyruk', .9); s.sure = sum(z - a for a, z in P) + s.kuyruk; s.N = int(s.sure * FPS)
        s.WV = [(s.vt(a), s.vt(z), w) for a, z, w in W0]; s.ch = caption_chunks(s.WV); s.ch = [(a, min(z, s.ch[i + 1][0]) if i + 1 < len(s.ch) else z + .5, c) for i, (a, z, c) in enumerate(s.ch)]
        # sahneler
        nw = [norm(w[2]) for w in W0]; s.S = []; i0 = 0; m0 = None
        for sat in b['sahne']:
            p = [x.strip() for x in sat.split('|')]; cap = norm(p[0]).split(); ek = p[3] if len(p) > 3 else ''
            if p[0] in ('', '0'): t = 0.
            elif p[0] == 'SON': t = s.sure - s.kuyruk
            elif re.fullmatch(r'[\d.]+', p[0]): t = s.vt(float(p[0]))
            else:
                j = next((j for j in range(i0, len(nw)) if nw[j:j + len(cap)] == cap), None)
                if j is None: raise SystemExit(f'{ad}: söz bulunamadı: {p[0]}  → ' + ' '.join(nw[i0:i0 + 60]))
                t = max(0, s.WV[j][0] - .06); i0 = j + 1
            m0 = p[1] or m0; K_ = [x.split() for x in p[2].split(';') if x.strip()]; n = len(K_); X = {1: [0], 2: [-.62, .62], 3: [-.92, 0, .92], 4: [-1.2, -.4, .4, 1.2]}.get(n, [0]); kis = []
            for q, X0 in zip(K_, X):
                x = X0; sol = x > .05; ko = False; hed = None
                for o in q[2:]:
                    if o == '*': ko = True
                    elif o == '<': sol = True
                    elif o == '>': sol = False
                    elif '..' in o: x, hed = map(float, o.split('..'))
                    else: x = float(o)
                kis.append(dict(ad=q[0], poz=q[1], x=x, hed=hed, sol=sol, ko=ko))
            es = [(m[0], float(m[1]), float(m[2]), float(m[3] or 1)) for m in re.findall(r'\+(\w+)@(-?[\d.]+),(-?[\d.]+)(?:,([\d.]+))?', ek)]; bal = re.search(r'"(.+?)"', ek)
            s.S.append(dict(t=t, m=m0, k=kis, e=es, y='yakin' in ek, g='genis' in ek, b=bal and bal[1]))
        for a, z in zip(s.S, s.S[1:] + [dict(t=s.sure)]): a['son'] = z['t']
        s.S[0]['y'] = False              # ilk sahne geniş: kanca kartı yüzü kapatmasın
        s.env = np.interp([s.kt(i / FPS) * 100 for i in range(s.N + 1)], np.arange(len(s.env0)), s.env0); s.env[[i for i in range(s.N + 1) if i / FPS > s.sure - s.kuyruk]] = 0; s.env /= np.percentile(s.env, 95) + 1e-6
    def vt(s, T):
        o = 0
        for a, z in s.P:
            if T < z: return o + max(0, T - a)
            o += z - a
        return o
    def kt(s, t):
        for a, z in s.P:
            if t < z - a: return a + t
            t -= z - a
        return s.P[-1][1]
    def koy(s, im, sp, cx, taban, px, birim, sol, sx=1., sy=1., rot=0., alt=0.):
        """sp'yi ekrana bindir. cx: ekran x, taban: ayak çizgisi ekran y, px: ekran px/birim, birim: sprite px/birim, alt: ayak çizgisinin sprite altından px uzaklığı"""
        h, w = sp.shape[:2]; k = px / birim; fx = -k * sx if sol else k * sx; ca, sa = np.cos(rot), np.sin(rot); A = np.array([[ca * fx, -sa * k * sy], [sa * fx, ca * k * sy]]); o = np.array([w / 2, h - alt]); M = np.hstack([A, (np.array([cx, taban]) - A @ o)[:, None]])
        kö = (A @ np.array([[0, w, 0, w], [0, 0, h, h]])).T + M[:, 2]; x0, y0 = np.maximum(np.floor(kö.min(0)).astype(int), 0); x1, y1 = np.minimum(np.ceil(kö.max(0)).astype(int), (W, H))
        if x1 <= x0 or y1 <= y0: return
        M[:, 2] -= (x0, y0); q = cv2.warpAffine(sp, M, (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_AREA if k < .7 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT); r = im[y0:y1, x0:x1]; ia = cv2.merge([255 - q[..., 3]] * 3); r[:] = cv2.add(cv2.multiply(r, ia, scale=1 / 255), q[..., :3])
    def kare(s, i, yazi=True):
        t = i / FPS; n = max(j for j, q in enumerate(s.S) if q['t'] <= t + 1e-6); q = s.S[n]; u = t - q['t']; d = max(.1, q['son'] - q['t']); kn = next((k for k in q['k'] if k['ko']), q['k'][0] if q['k'] else dict(x=0, ad='', poz='')); hay = lambda a: a in ('at', 'esek', 'beyazat', 'karaesek', 'tavuk')
        otur = kn['poz'] == 'otur'
        vh, cx, cz = (3.75, kn['x'] * .88, 1.30 - .18 * otur) if q['y'] else (6.0, 0, 1.95) if q['g'] else (4.7, 0 if len(q['k']) != 1 else kn['x'] * .5, 1.42)
        if q['y'] and q['b']: vh, cz = 4.1, cz + .36
        cz += {'gokyuzu': .5}.get(q['m'], 0)
        if len(q['k']) >= 3 and not q['y']: vh = max(vh, 5.5 if len(q['k']) == 3 else 6.4)
        cz += .22 * (n == 0) * (not q['y']) + .10 * (n == 0) * q['y']; vh *= 1 - .05 * min(1, u / max(d, 2.5)); vh *= 1 + .05 * max(0, 1 - u / .16) ** 2 if n else 1; px = H / vh; vw = vh * W / H; cx = np.clip(cx, -2.25 + vw / 2, 2.25 - vw / 2); ust = cz + vh * .5
        # fon
        b_ = bg(q['m'], q['y']); M = np.float32([[px / BG, 0, W / 2 - (cx + 2.25) * px], [0, px / BG, (ust - 5.75) * px]]); im = cv2.warpAffine(b_, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        sx_ = lambda x: W / 2 + (x - cx) * px; sy_ = lambda z: (ust - z) * px; e = float(np.clip(s.env[min(i, s.N)], 0, 1.3)); y0 = .0
        su = q['m'] in ('deniz', 'gokyuzu', 'denizalti'); kay = {'deniz': .32 + .05 * np.sin(t * 1.7), 'gokyuzu': .5 + .12 * np.sin(t * 2.1)}.get(q['m'], 0)
        if not su:                       # temas gölgeleri
            for k in q['k']:
                x = k['x'] if k['hed'] is None else k['x'] + (k['hed'] - k['x']) * min(1, u / d) if k['poz'] == 'yuru' else (k['x'] + k['hed']) / 2 + (k['hed'] - k['x']) / 2 * np.sin(u * 3.6); gw, gh = int(.52 * px), int(.10 * px); X, Y = int(sx_(x)), int(sy_(.02)); r = im[max(0, Y - 2 * gh):Y + 2 * gh, max(0, X - int(1.5 * gw)):X + int(1.5 * gw)]
                if r.size: g = np.zeros((r.shape[0] // 4 + 1, r.shape[1] // 4 + 1), np.uint8); cv2.ellipse(g, ((X - max(0, X - int(1.5 * gw))) // 4, (Y - max(0, Y - 2 * gh)) // 4), (gw // 4, gh // 4), 0, 0, 360, 130, -1); g = cv2.resize(cv2.GaussianBlur(g, (0, 0), max(1, gh / 9)), (r.shape[1], r.shape[0])); r[:] = cv2.multiply(r, cv2.merge([255 - g] * 3), scale=1 / 255)
        for j, k in sorted(enumerate(q['k']), key=lambda v: v[1]['ko']):
            f = 7.3 * j + 1.7; x = k['x']; ko = k['ko']; pop = np.exp(-u * 9) * np.cos(u * 26) * .055 * (n > 0); nef = .010 * np.sin(t * 2.4 + f)
            if k['poz'] == 'yat':            # yerde yatan / yatak altında saklanan
                sp = spr(f"{k['ad']}_{'sasir' if os.path.exists(LIB + '/' + k['ad'] + '_sasir_0.png') else 'dur'}_{2 if ko and e > .3 else 0}"); bi = sp.shape[1] / 2.42; o = .56 if any(e_[0] == 'yatak' for e_ in q['e']) else .92; s.koy(im, sp, sx_(x + (1.2 if k['sol'] else -1.2) * o), sy_(.46 * o), px * o, bi, False, rot=(-1.5 if k['sol'] else 1.5) + .01 * np.sin(t * 2), alt=.22 * bi); continue
            if k['poz'] == 'yuru':
                h_ = k['hed'] if k['hed'] is not None else x; o = min(1, u / d); x = x + (h_ - x) * o; ad = f"{k['ad']}_yuru_{int(t * 11) % 8}"; sol = h_ < k['x'] if h_ != k['x'] else k['sol']; dy = 0; rot = 0
            else:
                if k['hed'] is not None: x = (x + k['hed']) / 2 + (k['hed'] - x) / 2 * np.sin(u * 3.6)      # salıncak
                gz = (t + f) % 3.7 < .13 or (t + f * 1.9) % 5.3 < .12; mz = 0 if not ko else 2 if e > .62 else 1 if e > .22 else 0; po = k['poz'] if os.path.exists(f"{LIB}/{k['ad']}_{k['poz']}_0.png") else 'dur'
                m = 3 if gz and mz == 0 else mz; ad = f"{k['ad']}_{po}_{m}"; ad = ad if os.path.exists(f'{LIB}/{ad}.png') else f"{k['ad']}_{po}_{mz if mz != 1 else 2}"; ad = ad if os.path.exists(f'{LIB}/{ad}.png') else f"{k['ad']}_{po}_0"
                sol = k['sol']; rot = (.018 * np.sin(t * 5.1 + f) * (.4 + e) if ko else .008 * np.sin(t * 1.6 + f)) + (.03 * np.sin(t * 34) if k['poz'] == 'kizgin' and u < .5 else 0); dy = .035 * abs(np.sin(t * 6.5 + f)) * min(e, 1) if ko else 0
                if k['poz'] in ('sasir', 'sevinc') and u < .42: dy += .24 * np.sin(np.pi * u / .42)
            sp = spr(ad); bi = sp.shape[1] / 2.42; s.koy(im, sp, sx_(x), sy_(kay + dy), px, bi, sol, 1 - .5 * (pop + nef), 1 + pop + nef, rot, .22 * bi)
            if q['m'] == 'deniz' and j == len(q['k']) - 1:   # kayığın ön bordası kişilerin önünde
                pass
        for ad, x, z, o in q['e']:
            z = {'araba': .93, 'kazan': .98, 'mezar': .86, 'atm': 1.0}.get(ad.split('_')[0], 0) * o or z      # yere oturanlar
            sp = spr(ad); bi = sp.shape[0] / 2.4; g = min(1, u / .18); s.koy(im, sp, sx_(x), sy_(z + (0 if ad.split('_')[0] in ('araba', 'kazan', 'mezar', 'atm', 'yatak', 'ayna', 'baskul') else .03 * np.sin(t * 2.6))), px * o * (1 + .25 * np.sin(np.pi * g) * (g < 1)) * max(.05, g), bi, False, alt=sp.shape[0] / 2)
        if q['m'] == 'gece': im = cv2.multiply(im, np.array([1.0, .86, .80, 0]))
        toon.NOW = t; buf = cv2.cvtColor(cv2.multiply(im, VG, scale=1 / 255), cv2.COLOR_BGR2BGRA); sf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_RGB24, W, H); c = cairo.Context(sf)
        if q['b'] and u < 2.2:
            g = np.clip(u / .15, .05, 1); l = q['b']; r = 96 if len(l) > 3 else 170; c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(r); gw = c.text_extents(l).x_advance / 2 + 40
            iki = len(q['k']) > 1; uz = iki or len(l) > 3; X = 540 if uz else sx_(kn['x']) + (1 if kn['x'] <= .1 else -1) * (.52 * px); X = np.clip(X, gw, W - gw); Y = max(450 if t < 2.6 else 190, sy_(kay + (3.02 if iki else 2.85 if uz else 2.25)) if not q['y'] else 0); c.save(); c.translate(X, Y); c.scale(g, g); c.rotate(.05 * np.sin(t * 5)); text(c, l, 0, 0, r, '#ffd23a', '#231a17', 16); c.restore()
        if yazi:
            if t < 2.6:
                a = 1 if t < 2.4 else (2.6 - t) / .2; c.save(); c.translate(540, 235); z = 1 + .02 * np.sin(t * 6); c.scale(z, z); rrect(c, -492, -118, 984, 236, 42); c.set_source_rgba(1, 1, 1, .97 * a); c.fill_preserve(); c.set_source_rgba(.91, .26, .25, a); c.set_line_width(10); c.stroke()
                if a > .5:
                    for l, y, p, r in ((s.b['kart'][0], -20, 60, '#1d1a1c'), (s.b['kart'][1], 74, 78, '#e8332f')): c.select_font_face('Arial'); text(c, l, 0, y, min(p, 1320 / max(1, len(l))), r, None)
                c.restore()
            for ch in s.ch:
                if ch[0] <= t < ch[1]: karaoke(c, t, ch, 960 if any(k['poz'] == 'yat' for k in q['k']) and any(e_[0] == 'yatak' for e_ in q['e']) else 1560, 76); break
            c.set_source_rgb(1, .82, .25); c.rectangle(0, 0, W * t / s.sure, 12); c.fill()
            if t > s.sure - s.kuyruk - .4: text(c, '@cizgikesitai', 540, 1690, 36, '#ffffff', '#231a17', 8)
        sf.flush(); return cv2.cvtColor(buf, cv2.COLOR_BGRA2BGR)
    def yaz(s, cikti):
        f = ';'.join(f'[1:a]atrim={a:.3f}:{z:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={z - a - .02:.3f}:d=0.02[a{i}]' for i, (a, z) in enumerate(s.P)) + ';' + ''.join(f'[a{i}]' for i in range(len(s.P))) + f'concat=n={len(s.P)}:v=0:a=1,loudnorm=I=-14:TP=-1.5,aresample=48000,apad=whole_dur={s.sure:.3f}[a]'
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-i', s.src, '-filter_complex', f, '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-threads', '1', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-t', f'{s.N / FPS:.3f}', '-movflags', '+faststart', cikti], stdin=subprocess.PIPE)
        for i in range(s.N): p.stdin.write(s.kare(i).tobytes())
        p.stdin.close(); return p.wait()
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); VG = cv2.merge([((1 - .22 * np.clip(np.sqrt(((xx - 540) / 760) ** 2 + ((yy - 960) / 1250) ** 2) - .55, 0, 1) ** 1.4) * 255).astype(np.uint8)] * 3)
if __name__ == '__main__':
    F = Film(sys.argv[1])
    if 'on' in sys.argv:
        T = [cv2.resize(F.kare(min(F.N - 1, int((q['t'] + min(.6 * (q['son'] - q['t']), 1.)) * FPS))), (270, 480), interpolation=cv2.INTER_AREA) for q in F.S]; print(F.ad, f'{F.sure:.1f}s', len(F.S), 'sahne, kesilen', f"{F.b['kes'][-1] - F.b['kes'][0] + F.kuyruk - F.sure:.1f}s"); T += [T[0] * 0] * (-len(T) % 7); cv2.imwrite(f'/tmp/on_{F.ad}.jpg', np.vstack([np.hstack(T[i:i + 7]) for i in range(0, len(T), 7)])); sys.exit()
    d = os.path.join(K, 'videolar', F.ad); os.makedirs(d, exist_ok=True); r = F.yaz(d + '/_video.mp4'); r or os.replace(d + '/_video.mp4', d + '/video.mp4'); sys.exit(r)
