# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow", "numpy", "scipy"]
# ///
"""Boyanmış resmin rengini ve gölge derinliğini fotoğrafa doğru çeker; fırça izine ve çizgiye dokunmaz.

uv run renk.py foto.jpg resim.png                          renk 60, derinlik 40 → resim-r60-d40.png
uv run renk.py foto.jpg resim.png --renk 35 --derinlik 0   0 resmin kendisi, 100 fotoğrafın rengi
uv run renk.py foto.jpg resim.png genis.png                eşlemeyi ilk resimden öğrenir, genişletilmişine de uygular

Fotoğraf ile ilk resmin kadrajı aynı olmalı. Sonraki resimlerin yüksekliği ilk resimle aynı sahneyi göstermeli.
"""
import argparse, os, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
sys.dont_write_bytecode = True  # kit klasöründe __pycache__ kalmasın
from kontrol import ac, oklab

KUTU = (9, 15, 19, 19)  # yükseklik, açıklık, a, b
ALT, UST = np.array([0, 0, -.2, -.2]), np.array([1, 1, .28, .2])


def srgb(lab):
    """OKLab → sRGB. Ekrana sığmayan rengi, tonunu bozmadan soldurarak içeri alır."""
    m1 = np.linalg.inv([[.4122214708, .5363325363, .0514459929], [.2119034982, .6806995451, .1073969566], [.0883024619, .2817188376, .6299787005]]).T.astype(np.float32)
    m2 = np.linalg.inv([[.2104542553, .7936177850, -.0040720468], [1.9779984951, -2.4285922050, .4505937099], [.0259040371, .7827717662, -.8086757660]]).T.astype(np.float32)
    lab = lab.astype(np.float32); c = (lab @ m2) ** 3 @ m1
    for _ in range(12):
        d = (c.min(-1) < -.002) | (c.max(-1) > 1.002)
        if not d.any():
            break
        lab[d, 1:] *= .93; c[d] = (lab[d] @ m2) ** 3 @ m1
    c = np.clip(c, 0, 1)
    return Image.fromarray((np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055) * 255 + .5).astype(np.uint8))


def ornek(lab, n, r):
    """n noktanın özellikleri: açıklık sırası, renk, yer. Yer hafif tutulur: aynı çiçek iki resimde başka yerde olabilir."""
    h, w = lab.shape[:2]; s = r.choice(h * w, n, replace=n > h * w)
    L, a, b = lab.reshape(-1, 3)[s].T; sira = np.empty(n); sira[L.argsort()] = (np.arange(n) + .5) / n
    y, x = s // w / h, s % w / w
    return np.c_[sira * .35, a * 3, b * 3, y * .45, x * .12], np.c_[y, L, a, b]


def esle(X, Y, r, tur=90):
    """X'in renk dağılımını Y'ninkine taşır ve sırayı korur: en mor en mora, en yeşil en yeşile gider."""
    X, q = X.copy(), (np.arange(len(X)) + .5) / len(X)
    for _ in range(tur):
        B = np.linalg.qr(r.normal(size=(X.shape[1],) * 2))[0]; a, b = X @ B, np.sort(Y @ B, 0); d = np.empty_like(a)
        for j in range(len(B)):
            s = a[:, j].argsort(); d[s, j] = np.interp(q, q, b[:, j]) - a[s, j]
        X += .7 * d @ B.T
    return X


def ogren(foto, resim, n=16000):
    """Her (yükseklik, açıklık, renk) için fotoğrafa giden kaymayı veren düzgün tablo."""
    r = np.random.default_rng(1); f, p = oklab(foto, 720), oklab(resim, 720)
    (Y, yf), (X, yr) = ornek(f, n, r), ornek(p, n, r); T = esle(X, Y, r)
    d = np.c_[np.quantile(yf[:, 1], np.clip(T[:, 0] / .35, 0, 1)) - yr[:, 1], T[:, 1:3] / 3 - yr[:, 2:]]
    i = tuple(((yr - ALT) / (UST - ALT) * (np.array(KUTU) - 1)).round().astype(int).clip(0, np.array(KUTU) - 1).T)
    say, top = np.zeros(KUTU), np.zeros(KUTU + (3,)); np.add.at(say, i, 1); np.add.at(top, i, d)
    A, S = np.full(KUTU, 1e-12), np.zeros_like(top)
    for g, w in ((.8, 1), (1.6, .05), (3.5, 1e-3), (8, 1e-5)):  # yakında örnek yoksa uzaktakine bakar
        A += w * gaussian_filter(say, g); S += w * np.stack([gaussian_filter(top[..., k], g) for k in range(3)], -1)
    return S / A[..., None]


def cek(im, tablo, renk, derinlik):
    kuc = im.copy(); kuc.thumbnail((2700, 2700), Image.LANCZOS); lab = oklab(kuc)
    y = np.broadcast_to(np.linspace(0, 1, lab.shape[0])[:, None], lab.shape[:2])
    k = [(v - ALT[i]) / (UST[i] - ALT[i]) * (KUTU[i] - 1) for i, v in enumerate((y, lab[..., 0], lab[..., 1], lab[..., 2]))]
    kay = [map_coordinates(tablo[..., j], k, order=1, mode="nearest").astype(np.float32) * g for j, g in enumerate((derinlik, renk, renk))]
    kay = [np.asarray(Image.fromarray(v).resize(im.size, Image.BICUBIC)) for v in kay]
    return srgb(oklab(im) + np.stack(kay, -1))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("foto"); p.add_argument("resim", nargs="+")
    p.add_argument("--renk", type=int, default=60); p.add_argument("--derinlik", type=int, default=40)
    a = p.parse_args(); foto, ilk = ac(a.foto), ac(a.resim[0])
    if abs(foto.width / foto.height / (ilk.width / ilk.height) - 1) > .03:
        p.error(f"kadraj aynı değil: {a.foto} {foto.size}, {a.resim[0]} {ilk.size}")
    tablo = ogren(foto, ilk)
    for yol in a.resim:
        cik = f"{os.path.splitext(yol)[0]}-r{a.renk}-d{a.derinlik}.png"; cek(ac(yol), tablo, a.renk / 100, a.derinlik / 100).save(cik); print(cik)
