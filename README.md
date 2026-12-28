# yigit-skills

Claude Code için yazdığım skill'ler.

```bash
npx skills add yigitozen33/yigit-skills
```

## yigit-plein-air

Bir fotoğrafı dijital plein air eskizi olarak boyar. Görsel modeli kullanmaz: Claude fotoğrafı okur, sahneyi Python'la katman katman çizer, sonucu ölçüp fotoğrafla karşılaştırır. Fotoğraf yoksa görsel üreticisi için İngilizce prompt yazar.

Claude'a "bu fotoğrafı plein air yap" demen yeter.

- Script'ler [uv](https://docs.astral.sh/uv/) ile çalışır.
- Bitmiş örnek: [`kit/ornek-istasyon`](skills/yigit-plein-air/kit/ornek-istasyon). Boyandığı fotoğraf repoda yok.
- Ölçüler, Gordillo'nun [dijital eskizlerinden](https://www.gordillozart.com/digitalsketches) çıktı. Eskizler repoda yok; onlarsız da ölçer, yalnız karşılaştırma sayfasına örnek koymaz.
