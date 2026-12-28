"""Kodla boyama takımı: tuval, fırça, maske, renk. Sahne dosyaları `from firca import *` ile başlar.

FOTO=foto.jpg OLCEK=1 PYTHONPATH=<skill>/kit uv run --with numpy --with opencv-python-headless --with pillow python sahne.py

Bütün koordinatlar fotoğrafın uzun kenarı 1448 piksele getirilmiş hâline göredir; `bak.py izgara` da bu sayıları yazar.
OLCEK teslim boyudur: denemede 1, teslimde 2. Renkler OKLab dizisidir: [açıklık, a, b]; `hx('#c8443f')` çevirir.
Örnek sahne: ornek-istasyon/
"""
import os, numpy as np, cv2
from PIL import Image, ImageCms, ImageDraw, ImageFont, ImageOps
cv2.setNumThreads(3)
def _ac(yol): i = ImageOps.exif_transpose(Image.open(yol)).convert('RGB'); k = 1448/max(i.size); return i if k == 1 else i.resize((round(i.width*k), round(i.height*k)), Image.LANCZOS)
FOTO = np.asarray(_ac(os.environ['FOTO'])); BOY, EN = FOTO.shape[:2]; S = float(os.environ.get('OLCEK', 1)); W, H = round(EN*S), round(BOY*S)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)/S                  # her pikselin fotoğraftaki yeri

# --- renk
A = np.array([[.4122214708,.5363325363,.0514459929],[.2119034982,.6806995451,.1073969566],[.0883024619,.2817188376,.6299787005]])
B = np.array([[.2104542553,.7936177850,-.0040720468],[1.9779984951,-2.4285922050,.4505937099],[.0259040371,.7827717662,-.8086757660]]); Ai, Bi = np.linalg.inv(A), np.linalg.inv(B)
def lin(c): return np.where(c <= .04045, c/12.92, ((c+.055)/1.055)**2.4)
def unlin(c): c = np.clip(c, 0, 1); return np.where(c <= .0031308, c*12.92, 1.055*c**(1/2.4)-.055)
def lab(c): return np.cbrt(np.maximum(lin(np.asarray(c, np.float64)/255) @ A.T, 0)) @ B.T      # 0..255 → OKLab
def rgb(L): return unlin((np.asarray(L, np.float64) @ Bi.T)**3 @ Ai.T).astype(np.float32)       # OKLab → 0..1
def hx(h): return lab(np.array([int(h[i:i+2], 16) for i in (1, 3, 5)]))
def kar(a, b, k): return np.asarray(a)*(1-k)+np.asarray(b)*k
def yum(v, s): return cv2.GaussianBlur(v.astype(np.float32), (0, 0), s)                          # s tuval pikseli
def ys(x, a, b): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)                                # yumuşak eşik

# --- şekil ve maske (noktalar fotoğraf koordinatı)
def pol(*p): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(np.array(p, float)*S*16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m
def ci(*n): n = np.array(n, float); return lambda x: np.interp(x, n[:, 0], n[:, 1])                 # noktalardan geçen çizgi: y = f(x)
def ser(ust, alt, x0=0, x1=None, n=24): x = np.linspace(x0, EN if x1 is None else x1, n); return np.r_[np.c_[x, [ust(a) for a in x]], np.c_[x, [alt(a) for a in x]][::-1]]     # iki çizgi arasındaki şerit
def elips(cx, cy, rx, ry=None, n=22, a0=0, a1=360): a = np.radians(np.linspace(a0, a1, n)); return [(cx+rx*np.cos(q), cy+(ry or rx)*np.sin(q)) for q in a]
def kir(p, g=.7, tohum=3, adim=16.):
    """uzun kenarları elle kesilmiş gibi çok az oynatır"""
    r = np.random.default_rng(tohum); p = np.array(p, float); C = []
    for a, b in zip(p, np.roll(p, -1, 0)):
        L = np.hypot(*(b-a)); n = max(1, int(L/adim)); d = (b-a)/max(L, 1e-6); t = np.linspace(0, 1, n, endpoint=False); o = r.normal(0, g, n)*(t > 0); C.append(a+(b-a)*t[:, None]+np.c_[-d[1]*o, d[0]*o])
    return np.concatenate(C)
def plan_gor(P, ad, cizgiler=()):
    """planı fotoğrafın üstüne çizer; boyamadan önce bak. P: {ad: noktalar}, cizgiler: [(uç, uç, …)]"""
    i = Image.fromarray(FOTO).resize((EN*2, BOY*2), Image.LANCZOS); d = ImageDraw.Draw(i)
    for n, p in P.items(): q = [(x*2, y*2) for x, y in p]; d.line(q+q[:1], fill='#ff00ff', width=2); d.text(q[0], n, fill='#ffff00', stroke_width=2, stroke_fill='#000000')
    for a, b, *_ in cizgiler: d.line([(a[0]*2, a[1]*2), (b[0]*2, b[1]*2)], fill='#00ffff', width=2)
    i.save(ad, quality=90)
def gurultu(olcek, tohum):
    r = np.random.default_rng(tohum).random((max(2, int(BOY/olcek)+3), max(2, int(EN/olcek)+3))).astype(np.float32); n = cv2.resize(r, (W, H), interpolation=cv2.INTER_CUBIC); return np.clip((n-n.min())/(n.max()-n.min()), 0, 1)
def yama(aci, uz, dar, tohum, k=3):
    """aci yönünde uzayan, eşit paylı k renkli yama haritası: aynı koyulukta üç rengin nereye düşeceği. aci yerine (u, v) alanı da verilebilir"""
    if isinstance(aci, tuple): u, v = aci
    else: c, s = np.cos(np.radians(aci)), np.sin(np.radians(aci)); u, v = xx*c+yy*s, -xx*s+yy*c
    r = np.random.default_rng(tohum); P = []
    for j in range(k): n = r.random((int(np.ptp(v)/dar)+6, int(np.ptp(u)/uz)+6)).astype(np.float32); P.append(cv2.remap(n, ((u-u.min())/uz+1).astype(np.float32), ((v-v.min())/dar+1).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE))
    return np.argmax(np.stack(P), 0).astype(np.uint8)
def cog(etk, k, s):
    """çoğunluk süzgeci: parçaları düz kenarlı kesik lekeye çevirir; s fotoğraf pikseli"""
    en, sec = np.full(etk.shape, -1, np.float32), np.zeros(etk.shape, np.uint8)
    for j in range(k): b = yum((etk == j).astype(np.float32), s*S); d = b > en; en[d] = b[d]; sec[d] = j
    return sec
def fototon(sil=(), alt=None):
    """gürültüsü alınmış fotoğraf (OKLab, tuval boyunda). sil: [(uç, uç, …)] şeklin önünden geçen ince koyu teller; yalnız y < alt olan yerde silinir"""
    f = FOTO.copy()
    if len(sil):
        m = np.zeros(f.shape[:2], np.uint8)
        for a, b, *_ in sil: cv2.line(m, (round(a[0]), round(a[1])), (round(b[0]), round(b[1])), 255, 7, cv2.LINE_AA)
        if alt: m[alt:] = 0
        g = cv2.cvtColor(f, cv2.COLOR_RGB2GRAY); m[(m > 0) & (cv2.blur(g, (9, 9)).astype(int)-g < 6)] = 0; f = cv2.inpaint(f, cv2.dilate(m, np.ones((3, 3), np.uint8)), 4, cv2.INPAINT_TELEA)
    return lab(cv2.resize(cv2.bilateralFilter(f, 7, 22, 3), (W, H), interpolation=cv2.INTER_CUBIC)).astype(np.float32)

# --- fırça dokuları: 64 kıl x 256 boy, iki küçültülmüş hâliyle
def _yum(v, s): return cv2.GaussianBlur(v.astype(np.float32), (0, 0), sigmaX=max(s[1], .01), sigmaY=max(s[0], .01))
def _n(v): return (v-v.min())/(np.ptp(v)+1e-6)
def _firca(tohum, kuru):
    """kuru arttıkça uca doğru kıllar açılır"""
    r = np.random.default_rng(tohum); w, l = 64, 256; y = np.linspace(0, 1, l)[None]; kil = _n(_yum(r.random((w, 1)), (1.1, .01))); tane = _n(_yum(r.random((w, l)), (.8, 9)))
    a = np.clip((kil*.55+tane*.45 - kuru*(.12+.75*y**1.4))*9+.5, 0, 1); bas = _n(_yum(r.random((w, 1)), (2, .01)))*.06; son = _n(_yum(r.random((w, 1)), (1.4, .01)))*(.10+.35*kuru)
    a *= np.clip((y-bas)*60, 0, 1)*np.clip((1-son-y)*45, 0, 1); kenar = np.minimum(np.arange(w), w-1-np.arange(w))[:, None]/w; dal = _n(_yum(r.random((1, l)), (.01, 14)))*.05
    return (a*np.clip((kenar-dal)*40, 0, 1)).astype(np.float32)
def _tutam(tohum, dis, acik=.0):
    """kökte yuvarlak, uçta dis kadar sivri diş; acik, dişlerin arasındaki boşluk"""
    r = np.random.default_rng(tohum); w, l = 64, 256; y = np.linspace(0, 1, l)[None]; v = (np.arange(w)[:, None]+.5)/w*2-1; m = np.sort(r.uniform(-.75, .75, dis)); boy = 1-.42*np.abs(m)**1.3-r.uniform(0, .22, dis); boy /= max(boy.max(), 1e-3); a = np.zeros((w, l), np.float32)
    for c, b in zip(m, boy): c_ = c*(.55+.45*np.sin(np.pi*np.clip(y/b, 0, 1)*.5))+.05*np.sin(y*5+r.random()*6); g = 1.25/dis**.75*np.clip(y/.10, 0, 1)**.6*np.clip((b-y)/(b*.72), 0, 1)**.85; a = np.maximum(a, np.clip((g-np.abs(v-c_))*26, 0, 1))
    if acik: t = _n(_yum(r.random((w, l)), (.7, 16))); a = a*np.clip((t-acik*(.3+.7*y))*8+.5, 0, 1)
    return a.astype(np.float32)
def _mip(t): return [t, cv2.resize(t, (128, 32), interpolation=cv2.INTER_AREA), cv2.resize(t, (64, 16), interpolation=cv2.INTER_AREA)]
DUZ = [_mip(_firca(i, .06)) for i in range(14)]; YARI = [_mip(_firca(100+i, .42)) for i in range(14)]; KURU = [_mip(_firca(200+i, .85)) for i in range(14)]        # dolu, yarı kuru, kuru fırça
TUTAM = [_mip(_tutam(300+i, 1+i % 4)) for i in range(16)]; TARAK = [_mip(_tutam(400+i, 4+i % 4, .28)) for i in range(16)]                                     # yaprak, tüy, iğne
ISLEM = [_mip(_n(_yum(np.random.default_rng(600+i).random((64, 256)), (.9, 60)))*2-1) for i in range(8)]                                                    # boyanın kıl izi

class Tuval:
    def __init__(s, renk=None, p=None, tohum=11):
        if p is None: s.p = np.empty((H, W, 3), np.float32); s.p[:] = rgb(hx(renk))
        else: s.p = p.copy()
        s.r = np.random.default_rng(tohum); s.n = 0
    def _bas(s, x0, x1, y0, y1, a, renk, iz, u01, renk2, kirp, n=None):
        if kirp is not None: a = a*(kirp[y0:y1, x0:x1].astype(np.float32)/255)
        c = rgb(renk) if renk2 is None else rgb(kar(np.asarray(renk)[None, None], np.asarray(renk2)[None, None], np.clip(u01, 0, 1)[..., None]))
        if n is not None and iz: c = c*(1+iz*n[..., None])
        q = s.p[y0:y1, x0:x1]; q += (c-q)*a[..., None]; s.n += 1
    def vur(s, x, y, aci, boy, en, renk, alfa=1., doku=None, bukum=0., kirp=None, renk2=None, iz=.05):
        """tek fırça darbesi. x, y, boy, en fotoğraf ölçüsünde; açı derece (kökten uca)"""
        x, y, boy, en = x*S, y*S, boy*S, en*S; c, k = np.cos(np.radians(aci)), np.sin(np.radians(aci)); b = abs(bukum)*en; ex, ey = abs(c)*boy/2+abs(k)*(en/2+b)+2, abs(k)*boy/2+abs(c)*(en/2+b)+2
        x0, x1, y0, y1 = max(0, int(x-ex)), min(W, int(x+ex)+1), max(0, int(y-ey)), min(H, int(y+ey)+1)
        if x1-x0 < 2 or y1-y0 < 2: return
        X, Y = np.arange(x0, x1, dtype=np.float32)[None]-x, np.arange(y0, y1, dtype=np.float32)[:, None]-y; u = (X*c+Y*k)/boy+.5; v = (-X*k+Y*c)/en+.5-bukum*((2*u-1)**2-.33)
        d = DUZ if doku is None else doku; t = d[s.r.integers(len(d))]; m = 0 if en > 30 else 1 if en > 13 else 2; t = t[m]; h_, w_ = t.shape
        if s.r.random() < .5: t = t[::-1]
        mu, mv = (u*w_-.5).astype(np.float32), (v*h_-.5).astype(np.float32); a = cv2.remap(t, mu, mv, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)*alfa
        n = cv2.remap(ISLEM[s.r.integers(8)][m], mu, mv, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) if iz and en > 5 else None; s._bas(x0, x1, y0, y1, a, renk, iz, u, renk2, kirp, n)
    def cokgen(s, p, renk, alfa=1., kirp=None, sol=None, renk2=None, olcekli=False):
        """düz kesik leke. sol=(açı, tam, sıfır): bir yanı bu yönde eriyen kenar; renk2: aynı yönde ikinci renk; olcekli: noktalar zaten tuval pikseli"""
        P = np.array(p, float)*(1 if olcekli else S); x0, y0 = np.maximum(np.floor(P.min(0)).astype(int)-2, 0); x1, y1 = np.ceil(P.max(0)).astype(int)+3; x1, y1 = min(x1, W), min(y1, H)
        if x1-x0 < 2 or y1-y0 < 2: return
        m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(m, [np.round((P-[x0, y0])*16).astype(np.int32)], 255, cv2.LINE_AA, 4); a = m.astype(np.float32)/255*alfa; g = None
        if sol is not None:
            c, k = np.cos(np.radians(sol[0])), np.sin(np.radians(sol[0])); q = P@[c, k]; X, Y = np.meshgrid(np.arange(x0, x1), np.arange(y0, y1)); g = ((X*c+Y*k-q.min())/max(np.ptp(q), 1e-3)).astype(np.float32)
            if sol[1] is not None: a = a*(1-ys(g, sol[1], sol[2]))
        s._bas(x0, x1, y0, y1, a, renk, 0, g, renk2, kirp)
    def cizgi(s, noktalar, en, renk, alfa=1., kirp=None, incel=True):
        """tek hamlelik çizgi; incel: uçları incelir"""
        P = np.array(noktalar, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; t = np.linspace(0, d[-1], max(8, int(d[-1]/6))); Q = np.c_[np.interp(t, d, P[:, 0]), np.interp(t, d, P[:, 1])]
        for _ in range(4): Q[1:-1] = (Q[:-2]+2*Q[1:-1]+Q[2:])/4
        g = np.gradient(Q, axis=0); n = np.c_[-g[:, 1], g[:, 0]]/np.maximum(np.hypot(*g.T), 1e-6)[:, None]; z = np.linspace(0, 1, len(Q)); gen = en/2*((np.sin(np.pi*np.clip(z, .04, .96))**.5) if incel else np.ones(len(Q)))*(1+.18*np.sin(z*17+s.r.random()*6))
        s.cokgen(np.r_[Q+n*gen[:, None], (Q-n*gen[:, None])[::-1]], renk, alfa, kirp)
    def buhar(s, m, renk, guc, sig, haric=None):
        """yumuşak hava fırçası: m maskesinin sig kadar yayılmış hâli; pus, yansıyan ışık"""
        k = 4 if S > 1 else 2; a = np.clip(yum(cv2.resize(m, (W//k, H//k), interpolation=cv2.INTER_AREA)/255, sig*S/k)*guc, 0, 1); a = cv2.resize(a, (W, H))[..., None]
        if haric is not None: a = a*(1-haric.astype(np.float32)[..., None]/255)
        s.p += (rgb(renk)-s.p)*a

# --- elle çizilen lekeler
def leke(t, p, renk, alfa=1., r2=None, aci=90): t.cokgen(p, hx(renk), alfa, sol=(aci, None, None) if r2 else None, renk2=hx(r2) if r2 else None)     # r2: aci yönünde varılan ikinci renk
def cz(t, a, b, en, renk, alfa=1., kirp=None): t.cizgi([a, b], en, hx(renk), alfa, kirp, False)
def harf(t, h, x0, x1, ust, alt, renk, yazi, sira=0):
    """bir harfi fotoğrafta okunan yerine oturtur. x0–x1: mürekkebin iki yanı; ust(x): büyük harfin tepesi; alt(x): satır çizgisi. Nokta ve çengel kutudan kendiliğinden taşar"""
    f = ImageFont.truetype(yazi, 600, index=sira)
    def ciz(c): i = Image.new('L', (1500, 1300)); ImageDraw.Draw(i).text((300, 250), c, 255, font=f); return np.asarray(i)
    g = ciz(h); a, b = np.where(g.max(0) > 127)[0][[0, -1]]+[0, 1]; c, d = np.where(ciz('H').max(1) > 127)[0][[0, -1]]+[0, 1]; K = 4; ix, iy = int((x0-3)*S), int((min(ust(x0), ust(x1))-6)*S); w, h_ = int((x1+3)*S)+1-ix, int((max(alt(x0), alt(x1))+8)*S)+1-iy
    M = cv2.getPerspectiveTransform(np.float32([[a, c], [b, c], [b, d], [a, d]]), np.float32([[(x*S-ix)*K, (y*S-iy)*K] for x, y in ((x0, ust(x0)), (x1, ust(x1)), (x1, alt(x1)), (x0, alt(x0)))])); o = (d-c)/((alt(x0)-ust(x0))*S*K)
    m = cv2.resize(cv2.warpPerspective(cv2.GaussianBlur(g, (0, 0), max(.3, .45*o)), M, (w*K, h_*K), flags=cv2.INTER_LINEAR), (w, h_), interpolation=cv2.INTER_AREA).astype(np.float32)/255; q = t.p[iy:iy+h_, ix:ix+w]; q += (rgb(hx(renk))-q)*m[..., None]

# --- fotoğrafın tonundan kesilen alanlar: dağ, kaya, ağaç, çakıl
def dok(t, C, m, a=1.):
    """C (OKLab alanı) rengini m maskesiyle tuvale döker"""
    y, x = np.where(m > 0)
    if len(y): q = np.s_[y.min():y.max()+1, x.min():x.max()+1]; t.p[q] += (rgb(C[q])-t.p[q])*(m[q].astype(np.float32)/255*a)[..., None]
def kes(t, m, ton, G, ym, esik=(30, 56, 80), sis=.95, kenar=.75, G2=None, gecis=None, pus=None):
    """fotoğrafın ışığını m içinde len(esik)+1 tona keser, her tonu ym haritasıyla aynı koyulukta renklere böler.
    G: koyudan açığa [[üç renk], …]; G2, gecis: ikinci palet ve ona geçiş alanı (0..1); pus: (renk, pay) uzaklık. Ton haritasını döndürür"""
    L = yum(ton[..., 0], sis*S); e = cog(np.digitize(L, np.percentile(L[m > 127], esik)).astype(np.uint8), len(G), kenar); C = np.zeros((H, W, 3), np.float32)
    for j in range(len(G)):
        for k in range(len(G[j])): b = (e == j) & (ym == k); C[b] = hx(G[j][k]) if G2 is None else (hx(G[j][k])*(1-gecis[..., None])+hx(G2[j][k])*gecis[..., None])[b]
    if pus: C = C*(1-pus[1])+hx(pus[0]).astype(np.float32)*pus[1]
    dok(t, C, m); return e
def firca(t, m, aci, boy, en, yog, renk, alfa=.9, doku=None, sapma=6, bukum=.0, tohum=1, kirp=True, iz=.05, sira=None, dL=.012):
    """m içinde yönlü darbeler. yog: kat sayısı; renk(X, Y, c, r) → OKLab, c darbenin düştüğü yerdeki tuval rengi; aci sayı ya da aci(x, y)"""
    r = np.random.default_rng(tohum); Y, X = np.where(m > 127)
    if not len(Y): return
    j = r.integers(0, len(Y), int(yog*len(Y)/(boy*en*S*S)))
    if sira == 'y': j = np.sort(j)
    for i in j:
        y, x = Y[i], X[i]; q = np.array(renk(x, y, lab(np.clip(t.p[y, x], 0, 1)*255), r), float); q[0] += r.normal(0, dL); a = aci(x/S, y/S) if callable(aci) else aci
        t.vur(x/S, y/S, a+r.normal(0, sapma), boy*r.uniform(.55, 1.4), en*r.uniform(.6, 1.3), q, alfa*r.uniform(.75, 1), doku, bukum*r.normal(), m if kirp else None, iz=iz)
def uclu(renkler, ym, pay=.7, karis=.16):
    """firca için renk: tuvalin tonunu tutar, rengini aynı koyuluktaki üç renkten birine çeker"""
    U = np.array([hx(h) for h in renkler])
    def f(x, y, c, r): j = ym[y, x] if r.random() > karis else r.integers(len(U)); return [c[0], *(c[1:]*(1-pay)+U[j][1:]*pay)]
    return f
def tas(t, m, boy, renkler, sayi, tohum, dL=(-.05, .06), koyu=.10, isik=.07, ton=None, pay=.25):
    """çakıl: her taş, solu ışıklı sağı gölgeli birkaç kesik leke. boy(y): taş boyu, öne geldikçe büyür; ton: fotoğrafın koyusu taşa da geçsin"""
    r = np.random.default_rng(tohum); Y, X = np.where(m > 127); R = np.array([hx(h) for h in renkler])
    for i in np.sort(r.integers(0, len(Y), sayi)):
        x, y = X[i]/S, Y[i]/S; b = boy(y)*r.uniform(.6, 1.35); n = r.integers(5, 7); a = np.linspace(0, 2*np.pi, n, endpoint=False)+r.uniform(-.35, .35, n); q = b*r.uniform(.72, 1.12, n); p = np.c_[x+np.cos(a)*q, y+np.sin(a)*q*.72]; c = R[r.integers(len(R))].copy(); c[0] += r.uniform(*dL)
        if ton is not None: c[0] += pay*np.clip(ton[Y[i], X[i], 0]-.45, -.2, .25)
        t.cokgen(p+[b*.16, b*.22], c-[koyu, 0, 0], .85, m); t.cokgen(p, c, .96, m); t.cokgen(p*.62+np.array([x-b*.22, y-b*.2])*.38, c+[isik*r.uniform(.4, 1.2), .003, .008], .8, m)

# --- düz lekelerin çizgi film gibi durmasını önleyen iki geçiş
def el_titret(t, m, gen=.42, olcek=9, tohum=3):
    """kenarları cetvel çizgisi olmaktan çıkarır: çok küçük, yumuşak kayma. Yazıdan ve logodan önce çağır"""
    dx, dy = ((gurultu(olcek, tohum+i)-.5)*2*gen*S*yum(m.astype(np.float32)/255, 3*S) for i in (0, 1)); X, Y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); t.p = cv2.remap(t.p, X+dx.astype(np.float32), Y+dy.astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).clip(0, 1)
def _yonler(P, varsayilan):
    """kenara yakın yerde darbe kenarı izler, düz yerde verilen yönü"""
    g = yum(P @ np.float32([.3, .55, .15]), .9*S); gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1); a, b, c = (yum(v, 2.6*S) for v in (gx*gx, gy*gy, gx*gy)); aci = np.degrees(.5*np.arctan2(2*c, a-b))+90; gu = np.sqrt((a-b)**2+4*c*c); return np.where(gu > np.percentile(gu, 62), aci, varsayilan), np.sqrt(a+b)
def boya(t, m, boy, en, yog, aci=-3, tohum=1, dL=.02, dr=.007, tau=.055, alfa=.8, doku=None, ince=.45):
    """m içindeki lekeleri fırçayla geçer: her darbe rengini altındaki lekeden alır, o lekenin kenarında durur. dL, dr: ton ve renk oynaması; ince: kenarda darbenin küçülme payı"""
    P = t.p.copy(); A_, D = _yonler(P, aci); D = np.clip(D/np.percentile(D[m > 127], 88), 0, 1); r = np.random.default_rng(tohum); Y, X = np.where(m > 127); I = r.integers(0, len(Y), int(yog*len(Y)/(boy*en*S*S))); ym = yama(aci, 46, 20, tohum+40); K = np.array([[.0, .010, .012], [.0, .004, -.016], [.0, -.012, .006]]); dk = doku or DUZ
    for i in I:
        y, x = Y[i], X[i]; o = 1-(1-ince)*D[y, x]; b, e = boy*o*r.uniform(.6, 1.35)*S, en*o*r.uniform(.65, 1.3)*S; a = np.radians(A_[y, x]+r.normal(0, 5)); c, s = np.cos(a), np.sin(a); ex, ey = int(abs(c)*b/2+abs(s)*e/2)+2, int(abs(s)*b/2+abs(c)*e/2)+2
        x0, x1, y0, y1 = max(0, x-ex), min(W, x+ex+1), max(0, y-ey), min(H, y+ey+1); XX, YY = np.arange(x0, x1, dtype=np.float32)[None]-x, np.arange(y0, y1, dtype=np.float32)[:, None]-y; u, v = (XX*c+YY*s)/b+.5, (-XX*s+YY*c)/e+.5; tk = dk[r.integers(len(dk))][0 if e > 30 else 1 if e > 13 else 2]; h_, w_ = tk.shape
        al = cv2.remap(tk if r.random() < .5 else tk[::-1], (u*w_-.5).astype(np.float32), (v*h_-.5).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0); c0 = P[y, x]; f = ((P[y0:y1, x0:x1]-c0)**2).sum(-1); al = al*np.exp(-f/(tau*tau))*alfa*(m[y0:y1, x0:x1].astype(np.float32)/255)
        l = lab(np.clip(c0, 0, 1)*255)+K[ym[y, x]]*dr/.012*r.uniform(.4, 1.3); l[0] += r.normal(0, dL); T = t.p[y0:y1, x0:x1]; T += (rgb(l)-T)*al[..., None]

# --- katmanı sakla, bak, bitir
def sakla(t, ad): np.save(f'{ad}-{S:g}.npy', t.p)
def yukle(ad): return Tuval(p=np.load(f'{ad}-{S:g}.npy'))
def gor(t, ad, kutu=None, en=1100):
    """ara bakış: kutu fotoğraf koordinatı"""
    i = Image.fromarray((np.clip(t.p, 0, 1)*255+.5).astype(np.uint8)).crop([round(v*S) for v in (kutu or (0, 0, EN, BOY))]); i.resize((en, round(i.height*en/i.width)), Image.LANCZOS).save(ad, quality=90)
def bitir(t, ad, koyu=.085):
    """son ton eğrisiyle png yazar: yalnız koyuları derinleştirir, açık ve orta tonlar yerinde kalır"""
    p = np.empty_like(t.p)
    for i in range(0, H, 256): o = lab(np.clip(t.p[i:i+256], 0, 1)*255); o[..., 0] -= koyu*(1-ys(o[..., 0], .34, .60)); p[i:i+256] = rgb(o)
    Image.fromarray((np.clip(p, 0, 1)*255+.5).astype(np.uint8)).save(ad, icc_profile=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes())
