# yigit-skills

Skills I wrote for Claude Code.

```bash
npx skills add yigitozen33/yigit-skills
```

## yigit-plein-air

Give it a photo, get a painting. There is no image model: Claude reads the photo and writes Python that paints it, stroke by stroke.

![Seven photos and the seven paintings made from them, side by side on a strip of slide film](assets/film.jpg)

### Use it

Give Claude a photo and say:

> paint this photo plein air

You need [uv](https://docs.astral.sh/uv/) to run the scripts. A detailed photo can take up to two hours.

### How it paints

1. **Light.** It decides what kind of light the scene has: open sun, bright sky, fog, night or a window.
2. **Tones.** It splits the picture into four tones and gives each one a share of the frame.
3. **Color.** Each large area keeps one brightness but mixes three hues.
4. **Paint.** It paints from back to front in layers: sky, buildings, ground and people, then the foreground. Edges are sharp only at the focus.
5. **Check.** It measures the result, puts it next to the photo and fixes what is off. Signs, logos and people should match the photo.

Without a photo, it writes an English prompt for an image generator instead.

### What's inside

| File | What it does |
| --- | --- |
| [`SKILL.md`](skills/yigit-plein-air/SKILL.md) | The method Claude follows |
| [`kit/firca.py`](skills/yigit-plein-air/kit/firca.py) | Brushes, layers and lettering |
| [`kit/bak.py`](skills/yigit-plein-air/kit/bak.py) | Close-ups of the photo, alone or next to the painting |
| [`kit/kontrol.py`](skills/yigit-plein-air/kit/kontrol.py) | Measures light, dark and color |
| [`kit/renk.py`](skills/yigit-plein-air/kit/renk.py) | Pulls the colors back toward the photo |
| [`kit/ornek-istasyon`](skills/yigit-plein-air/kit/ornek-istasyon) | A finished scene to learn from. The photo it was painted from is not included |

The skill and its code comments are in Turkish. You can talk to Claude in English.

### Credit

The measurements come from studying Gordillo's [digital sketches](https://www.gordillozart.com/digitalsketches). None of them are in this repo. The skill works without them; the check sheet just has no examples to compare with.

## License

[MIT](LICENSE)
