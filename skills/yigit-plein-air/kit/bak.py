# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""Fotoğrafı elle okumak ve resmi fotoğrafla karşılaştırmak için yakın kesitler.

uv run bak.py izgara foto.jpg 380 940 520 1070 orta.jpg              bu dikdörtgeni büyütür, üstüne koordinatları yazar
uv run bak.py izgara foto.jpg 690 925 815 1045 kapi.jpg --ac         gölgede kalan yeri aydınlatır
uv run bak.py yanyana foto.jpg 525 820 695 885 tabela.jpg resim.png  solda (geniş kesitte üstte) fotoğraf, sonra resim

Koordinatlar firca.py ile aynıdır: fotoğrafın uzun kenarı 1448 piksele getirilmiş hâli.
"""
import argparse
from PIL import Image, ImageDraw, ImageOps

a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument("is_", metavar="izgara|yanyana", choices=["izgara", "yanyana"]); a.add_argument("foto"); a.add_argument("kutu", nargs=4, type=float, metavar=("x0", "y0", "x1", "y1")); a.add_argument("cikti"); a.add_argument("resim", nargs="?"); a.add_argument("--ac", action="store_true")
a = a.parse_args(); x0, y0, x1, y1 = a.kutu
if a.is_ == "yanyana" and not a.resim: raise SystemExit("yanyana için resmi de ver")

def kesit(yol, en):
    i = ImageOps.exif_transpose(Image.open(yol)).convert("RGB"); o = max(i.size) / 1448
    c = i.crop([round(v * o) for v in a.kutu]); c = c.resize((en, round(c.height * en / c.width)), Image.LANCZOS)
    return c.point([round(255 * (v / 255) ** .55) for v in range(256)] * 3) if a.ac else c

yatay = (x1 - x0) > 1.7 * (y1 - y0)
if a.is_ == "yanyana":
    p = [kesit(y, 1400 if yatay else 800) for y in (a.foto, a.resim)]; w, h = p[0].size
    s = Image.new("RGB", (w, 2 * h + 8) if yatay else (2 * w + 8, h), "white"); s.paste(p[0], (0, 0)); s.paste(p[1], (0, h + 8) if yatay else (w + 8, 0))
else:
    s = kesit(a.foto, 1300 if yatay else 1100); k = s.width / (x1 - x0); d = ImageDraw.Draw(s); adim = next(n for n in (5, 10, 20, 50, 100) if n * k >= 45)
    for v in range(int(x0 // adim + 1) * adim, int(x1) + 1, adim): d.line([((v - x0) * k, 0), ((v - x0) * k, s.height)], fill=(150, 150, 150)); d.text(((v - x0) * k + 2, 2), str(v), fill="yellow", stroke_width=1, stroke_fill="black")
    for v in range(int(y0 // adim + 1) * adim, int(y1) + 1, adim): d.line([(0, (v - y0) * k), (s.width, (v - y0) * k)], fill=(150, 150, 150)); d.text((2, (v - y0) * k + 1), str(v), fill="cyan", stroke_width=1, stroke_fill="black")
s.save(a.cikti, quality=92); print(a.cikti, s.size)
