# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow", "numpy"]
# ///
"""Resmin plein air tarzına uyup uymadığını ölçer, yanına bakma sayfası koyar.

uv run kontrol.py resim.png --isik gunes          döküm + resim-kontrol.png
uv run kontrol.py a.png b.png c.png --isik sis    adayları ölçer, iyiden kötüye sıralar
uv run kontrol.py resim.png --isik acik --foto f.jpg   rengi, boyandığı fotoğrafla da karşılaştırır

Eşikler 33 dijital eskizden çıktı; ışık türü sınırları az örneğe dayanır (tür başına 3-12 resim).
"""
import argparse, glob, io, os
import numpy as np
from PIL import Image, ImageCms, ImageDraw, ImageFilter

REF = os.path.expanduser("~/orca/yaratici-referanslar/resimler/gordillo-dijital-eskizler/orijinal")
# ışık türü: (ışıklı alan en çok, koyu kütle en az, bakma sayfasında yanına konan eskizler)
ISIK = {"gunes": (.28, .11, (8, 18, 26)), "gok": (.35, .08, (1, 5, 21)), "sis": (.25, .20, (12, 15, 17)),
        "gece": (.15, .40, (7, 10, 20)), "ic": (.25, .17, (2, 13, 27)), "acik": (.35, .08, (4, 11, 33))}


def ac(yol):
    im = Image.open(yol)
    icc = im.info.get("icc_profile")
    if im.mode in ("RGBA", "LA", "PA") or "transparency" in im.info:
        im = im.convert("RGBA")
        im = Image.alpha_composite(Image.new("RGBA", im.size, (255, 255, 255, 255)), im)
    im = im.convert("RGB")
    if icc:
        try:
            im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile("sRGB"), outputMode="RGB")
        except ImageCms.PyCMSError:
            pass
    return im


def oklab(im, uzun=None):
    if uzun:
        k = uzun / max(im.size)
        im = im.resize((max(2, round(im.width * k)), max(2, round(im.height * k))), Image.LANCZOS)
    c = np.asarray(im, np.float32) / 255
    c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    a = np.array([[.4122214708, .5363325363, .0514459929], [.2119034982, .6806995451, .1073969566], [.0883024619, .2817188376, .6299787005]], np.float32)
    b = np.array([[.2104542553, .7936177850, -.0040720468], [1.9779984951, -2.4285922050, .4505937099], [.0259040371, .7827717662, -.8086757660]], np.float32)
    return np.cbrt(np.maximum(c @ a.T, 0)) @ b.T


def bulanik(M, s):
    r = int(3 * s + .5)
    g = np.exp(-.5 * (np.arange(-r, r + 1) / s) ** 2)
    for eksen in (0, 1):
        M = np.apply_along_axis(lambda v: np.convolve(np.pad(v, r, "edge"), g / g.sum(), "valid"), eksen, M)
    return M


def kenar_ve_ayrinti(L):
    """keskin: en güçlü kenarların dikliği, bulanık hâline oranla. odak: en ayrıntılı onda bir, en sakin onda üçün kaç katı."""
    egim = lambda M: np.hypot(*np.gradient(M))
    yumusak, sert = egim(bulanik(L, 2)), egim(L)
    sert = np.maximum.reduce([np.roll(sert, (i, j), (0, 1)) for i in (-1, 0, 1) for j in (-1, 0, 1)])
    guclu = yumusak > max(np.percentile(yumusak, 94), 1e-4)
    n, ince = 10, np.abs(L - bulanik(L, 1.2))
    h, w = L.shape[0] // n, L.shape[1] // n
    kare = np.sort(ince[:h * n, :w * n].reshape(n, h, n, w).mean((1, 3)).ravel())
    return float(np.median(sert[guclu] / yumusak[guclu])) if guclu.any() else 0.0, float(kare[-10:].mean() / max(kare[:30].mean(), 1e-4))


def olc(im):
    lab = oklab(im, 480)
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    C = np.hypot(a, b)
    p1, p10, p95, p99 = np.percentile(L, [1, 10, 95, 99])
    renk = lambda s: float(np.hypot(a[s].mean(), b[s].mean()))
    tepe = float(np.percentile(C, 99.5))
    n, oran = 32, []
    for y in range(0, L.shape[0] - n + 1, n):
        for x in range(0, L.shape[1] - n + 1, n):
            d = lab[y:y + n, x:x + n].reshape(-1, 3).std(0)
            if .008 < d[0] < .045:  # yalnız açıklığı neredeyse sabit kareler
                oran.append(np.hypot(d[1], d[2]) / d[0])
    keskin, odak = kenar_ve_ayrinti(oklab(im, 640)[..., 0])
    return dict(canli=float(C.mean()), p1=float(p1), p99=float(p99), acikC=renk(L >= p95), koyuC=renk(L <= p10), isik=float((L >= p99 - .14).mean()),
                karanlik=float((L < .35).mean()),
                koyu=float((L <= p1 + .14).mean()), tepe=tepe, doygun=float((C >= .6 * tepe).mean()), kirik=float(np.median(oran)) if oran else 0.0,
                keskin=keskin, odak=odak)


def satirlar(m, tur, foto=None):
    ust, alt, _ = ISIK[tur]
    canli = max(.08, 1.4 * foto) if foto else .08  # kullanıcının beğendiği dağ footer'ı .075, fotoğrafının 1,37 katı
    s = [  # ad, değer, geçti mi, sınır, düzeltme
        ("aynı tonda renk", m["kirik"], m["kirik"] >= .28, "≥ 0.28", "büyük alanları aynı koyulukta üç renge böl"),
        ("ayrıntı odakta", m["odak"], m["odak"] >= 4, "≥ 4", "odak dışındaki nesneleri prompt'tan sil, yalnız kütlesini yaz"),
        ("keskin kenar", m["keskin"], m["keskin"] >= 2.5, "≥ 2.5", "hard cut edges sözünü en başta tut, soft ve gentle sözlerini sil"),
        ("ışıklı alan", m["isik"], m["isik"] <= ust, f"≤ {ust:.2f}", "ışığı tek lekeye indir, gerisini gölgeye al"),
        ("koyu kütle", m["koyu"], m["koyu"] >= alt, f"≥ {alt:.2f}", "bir kenarı boydan boya koyu kütleye ver"),
        ("doygun alan", m["doygun"], m["doygun"] <= .20, "≤ 0.20", "doygun rengi odağa ve ışık kenarına topla, kalanını grile"),
        ("renk canlılığı", m["canli"], m["canli"] <= canli, f"≤ {canli:.3f}", "fotoğraf varsa renk.py ile çek, yoksa büyük alanların rengini grile"),
        ("doygun tepe", m["tepe"], m["tepe"] >= .11, "≥ 0.11", "odağa tek saf renk koy"),
        ("en açık ton", m["p99"], m["p99"] <= .985, "≤ 0.985", "saf beyazı krem, şeftali ya da buz mavisi yap"),
        ("en açığın rengi", m["acikC"], m["acikC"] >= .02, "≥ 0.020", "ışığa renk ver, beyaz ışık kullanma"),
        ("en koyu ton", m["p1"], m["p1"] >= .10, "≥ 0.10", "siyahı aç, en koyu yer koyu bir renk olsun"),
        ("en koyunun rengi", m["koyuC"], m["koyuC"] >= .012, "≥ 0.012", "gölgeye renk ver: bordo, petrol, koyu yeşil"),
    ]
    if tur == "acik":  # sekiz açık hava eskizinde .01-.16
        s.append(("karanlık alan", m["karanlik"], m["karanlik"] <= .18, "≤ 0.18", "kasvetli: koyuyu tek kenarda onda bire indir, gölgeli alanlara middle yaz"))
    return s


def karar(s):
    """(sıra, söz). Kasvetli gündüz tek hatayla da geri döner; öteki ölçüler onu yakalamıyor."""
    hata = sum(not x[2] for x in s)
    if any(x[0] == "karanlık alan" and not x[2] for x in s):
        return hata + 10, f"YENİDEN ÜRET ({hata} hata, kasvetli)"
    return hata, f"{'GEÇTİ' if hata <= 1 else 'SINIRDA' if hata == 2 else 'YENİDEN ÜRET'} ({hata} hata)"


def sayfa(im, yol, komsu):
    """Üstte aday, dört tonlu hâli, kısık göz hâli ve paleti; altta fotoğraf (verildiyse) ve aynı ışıktaki eskizler."""
    r = im.copy(); r.thumbnail((1000, 760), Image.LANCZOS)
    k = im.copy(); k.thumbnail((420, 340), Image.LANCZOS)
    L = oklab(k.filter(ImageFilter.GaussianBlur(3)))[..., 0]
    m = np.percentile(L, [5, 35, 65, 95])
    for _ in range(12):
        i = np.abs(L[..., None] - m).argmin(-1)
        m = np.array([L[i == j].mean() if (i == j).any() else m[j] for j in range(4)])
    ton = Image.fromarray(np.array([25, 100, 170, 240], np.uint8)[i]).convert("RGB")
    q = k.quantize(8, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    pay = sorted(q.getcolors(), reverse=True); pal = q.getpalette()
    ust = max(r.height, 2 * k.height + 80) + 20
    S = Image.new("RGB", (r.width + k.width + 30, ust + (330 if komsu else 0)), (128, 128, 128))
    S.paste(r, (10, 10)); x = r.width + 20
    S.paste(ton, (x, 10)); S.paste(k.filter(ImageFilter.GaussianBlur(9)), (x, k.height + 20))
    d, sol = ImageDraw.Draw(S), x
    for adet, j in pay:
        g = adet / (k.width * k.height) * k.width
        d.rectangle((sol, 2 * k.height + 30, sol + g, 2 * k.height + 80), fill=tuple(pal[3 * j:3 * j + 3])); sol += g
    for n, e in enumerate(komsu):
        e = e.copy(); e.thumbnail((S.width // len(komsu) - 14, 320), Image.LANCZOS)
        S.paste(e, (10 + n * (S.width // len(komsu)), ust))
    cik = os.path.splitext(yol)[0] + "-kontrol.png"
    S.save(cik)
    return cik


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("resim", nargs="+"); p.add_argument("--isik", choices=ISIK, default="gunes"); p.add_argument("--foto")
    a = p.parse_args(); sonuc = []
    foto = ac(a.foto) if a.foto else None; canli = olc(foto)["canli"] if foto else None
    komsu = ([foto] if foto else []) + [ac(f) for n in ISIK[a.isik][2] for f in glob.glob(f"{REF}/{n:02d}-*")]
    for yol in a.resim:
        im = ac(yol); s = satirlar(olc(im), a.isik, canli); sonuc.append((*karar(s), yol, s, sayfa(im, yol, komsu)))
    for _, soz, yol, s, cik in sorted(sonuc, key=lambda x: x[0]):
        print(f"\n{os.path.basename(yol)} · {soz}")
        for ad, v, ok, sinir, duzelt in s:
            print(f"  {'ok  ' if ok else 'HATA'} {ad:17s} {v:.4f}  sınır {sinir}" + ("" if ok else f"  → {duzelt}"))
        print(f"  bak: {cik}")
