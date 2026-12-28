---
name: yigit-plein-air
description: "Bir konuyu ya da eldeki fotoğrafı dijital plein air eskizi olarak boyatır: ışığın türüne göre açık ve koyu payı, aynı koyulukta kıpırdayan renkler, odakta keskin kenar. Işığı seçtirir, resmi dört tona böldürür. Fotoğrafı görsel modeli kullanmadan kodla boyar; fotoğraf yoksa üretici için İngilizce prompt yazar. Çıkanı ölçer, gerekirse rengini fotoğrafa çeker. Şunlarda kullan: \"plein air yap\", \"bu tarzda resim\", \"boyanmış gibi olsun\", \"ışık eskizi\", \"bu fotoğrafı resme çevir\", \"Gordillo tarzı\", \"renkleri daha gerçekçi olsun\", \"painterly illustration\", \"plein air painting\". Cam 3B için yigit-cam-sahne, çizgi illüstrasyon için line-illustrations kullan."
---

# Plein air eskizi

Plein air ressamının az vakti vardır, ışık değişir. O yüzden nesneyi değil, nesneye düşen ışığı boyar. Kararları bu sırayla ver: ışık, ton, odak, renk, kenar. Boya ve prompt en son gelir. Neden: Bu tarzı fırça izi değil, ışığın ve koyunun kadrajdaki payı kurar.

Aşağıdaki numaralar `~/orca/yaratici-referanslar/resimler/gordillo-dijital-eskizler/orijinal/` içindeki dosyalardır (`08-…`, `18-…`). Klasör yoksa: https://www.gordillozart.com/digitalsketches

## 1. Işığı seç

Yukarıdan aşağı oku, ilk uyan dalda dur:

```
├── Güneş battıktan sonra: akşam, gece (yağmurlu da olsa, içeride de olsa) → gece
├── İçerisi, ışık pencereden ya da tek lambadan → ic
├── Sis, yağmur, kar → sis
├── Figürün ya da ürünün arkasında parlak gök → gok
├── Gündüz açık hava: dağ, kır, sahil, park, meydan, bina cephesi → acik
└── Gerisi: iki yanı gölgeli sokak, duvar dibi, ışık ince bir şerit → gunes
```

Seçtiğin türün `Bak` sütunundaki ilk iki resmi aç, sonra yaz. Konu ürünse 24 ve 34'ü aç.

| Tür | Işık | Geçiş | Gölge | Bak |
| --- | --- | --- | --- | --- |
| `gunes` | krem, şeftali, limon (`#FFEEBD` `#FDC5AB` `#FFFEAC`), %5–15 | turuncu, kiremit (`#D58E63` `#834D31`) | mor, bordo (`#512830` `#45271F`), yeşillikte koyu yeşil (`#2B3A25`), %30–45 | 08 18 26 30 |
| `acik` | krem, limon, soluk gök mavisi (`#EFDDBF` `#E8E9BE` `#C7DBEC`), %20–30 | toprak sarısı, kum (`#BF9A56` `#AF9178`) | koyu yeşil, petrol, sıcak kahve (`#474D27` `#30443D` `#4B3D2B`), %5–15 | 04 11 33 06 |
| `gok` | soluk lila ya da mavi gök (`#D9CBCD` `#A7C6C3`), %25–35 | ufukta eriyen kum rengi (`#BC9E73`) | sıcak koyu kahve (`#37342E` `#221F0F`), %10–15 | 01 05 21 |
| `sis` | gri-mavi, gri-lila (`#97B3D9` `#DFCAD8`), %10–20 | gri-mor (`#A59897`) | sıcak kahve, şarap (`#322215` `#342830`), %25–40 | 12 15 17 |
| `gece` | tek kaynağın rengi: nane, camgöbeği, sarı (`#9DD7BC` `#3597B5` `#FFE59F`), %4–10 | aynı rengin en doygunu | bordo, kızıl kahve, lacivert (`#2D171D` `#3A2323` `#263843`), %45–65 | 07 10 20 22 |
| `ic` | krem ya da buz mavisi (`#F7DFBD` `#D1D4EA`), %5–15 | kızıl, turuncu (`#B13D26` `#D3965D`) | kahve, bordo, zeytin (`#47301E` `#4C261F` `#4B4222`), %20–35 | 02 13 27 |

- Paylar hedeftir. `kontrol.py` sınırı daha geniştir, çünkü üretici paya tam uymaz.
- Işık her zaman yandan ya da arkadan gelir. Neden: Önden gelen ışık gölgeyi siler, boyanacak leke kalmaz.
- Gölge, ışığın koyusu değildir. Işık sıcaksa gölge mora ya da bordoya, ışık soğuksa sıcak kahveye döner. Neden: Gölgeyi güneş değil gök ve çevre aydınlatır, rengi oradan gelir. Araya gri koyma, geçiş rengini kullan.
- `acik` türünde gölgede kalan büyük alanlar (kaya, çimen, kürk, duvar) orta tonda kalır; siyaha yaklaşan koyu yalnız dar bir kenarda durur. Neden: Sekiz açık hava eskizinde karanlık alan en çok %16. `gunes` tarifiyle boyanan dağda %41, marmotta %54 çıktı, kullanıcı ikisini de kasvetli buldu.
- `gece` türünde ikinci, çok küçük bir ışık karşı renkte olur (%1): camgöbeği yüzde çakmak turuncusu (07), petrol gecede kırmızı far (19).

## 2. Dört tonu yaz

Renge geçmeden dört satır yaz; her satır nerede ve kadrajın kaçta kaçı desin:

> En açık: kaldırıma çapraz düşen tek şerit, onda bir. Açık orta: karşı binaların üst yarısı, dörtte bir. Koyu orta: yol ve arabalar, üçte bir. En koyu: sol kenarı boydan boya kaplayan bina, üçte bir.

- En açık ton tek lekedir, yanında en çok iki küçük yankısı olur ve odağa götürür (yol, kaldırım, yere düşen ışık). Neden: Eşit iki ışık olunca göz ikisi arasında gidip gelir.
- Koyu kütle en az bir kenara boydan boya yaslanır, içinde ayrıntı olmaz. Siyaha yakın koyudur ama bir rengi vardır. `acik` ve `gok` türünde bu kütle dar bir banttır, kadrajın en çok %15'i. Neden: Işığı parlak gösteren beyazlık değil, yanındaki koyudur (03, 10, 17, 26, 30).
- Odak, en açık ile en koyunun değdiği yerdedir: açık lekenin önünde koyu figür ya da koyu kütlenin önünde açık figür.
- Üstüne başlık gelecekse koyu kütleyi başlığın tarafına koy, kadrajın en az yarısı olsun; o tarafa figür, lamba, tabela koyma. Neden: Açık renk yazı yalnız ayrıntısız koyuda rahat okunur.

## 3. Odağı ve ölçeği koy

```
Konu ne?
├── Yer (sokak, dükkân önü, sahil, orman) → kare yüksekliğinin %5–35'i kadar bir figür ekle; mesafeyi o ölçer
├── İçeride bir kişi → kare yüksekliğinin %50–90'ı; ışık üst gövdede ve elindeki işte, bacaklar ve gerisi gölgede erir (13)
├── Ürün ya da nesne → yakın plan, sade zemin; kare yüksekliğinin %50–70'i, başlık varsa %35–50'si; ürün, zeminin karşı renginde (24, 34)
└── Kalabalık → tek net figür, gerisi tek dokunuşluk elipsler (22)
```

- Yüz, figür kare yüksekliğinin yarısından küçükse ışıklı ve gölgeli iki düzlemdir, göz ve ağız olmaz (06, 17, 18). Daha büyükse birkaç düz lekedir; göz kapalıdır ya da aşağı bakar, kameraya bakmaz (07, 13, 20, 28). Neden: Göz göze gelen izleyici ışığı değil yüzü görür.
- Tabela, ekran, kitap ve etikette harfe benzeyen ama okunmayan işaretler olur. Neden: Okunan yazı gözü ışıktan önce yakalar. Marka adı ya da fiyat gerekiyorsa görselin üstüne sonradan dizilir.
- Kullanıcının fotoğrafında görünen marka adı ve logo bu kuralın dışındadır: harfi harfine, fotoğraftaki yerinde ve biçiminde kalır. Neden: Bozuk logo üslup diye değil, hata diye okunur.
- Kullanıcının fotoğrafındaki insan ya da hayvanın yüzü de silinmez: gözü, lekeleri ve duruşu aynı kalır. Neden: Yüzü silinen, artık fotoğraftaki değildir.

## 4. Rengi aynı koyulukta böl

Tarzı en çok bu ele verir: aynı koyuluktaki alanda renk, sıradan fotoğrafın 2,7 katı değişir. Her büyük alan için aynı koyulukta üç renk seç ve prompt'ta üçünü de adıyla yaz.

| Alan | Aynı koyulukta üç renk |
| --- | --- |
| koyu çalı, orman | koyu yeşil, bordo, petrol (32) |
| ahşap, iskele | mor, haki, arduvaz (12) |
| kaya, tuğla | kızıl kahve, mor, zeytin (23) |
| gölgedeki beyaz | lila, gri-mavi, soluk şeftali (02, 23) |
| sarı ya da turuncu ürünün gölgesi | kahve, yeşil, kiremit (24) |
| açık gök | soluk lila, soluk pembe, gri-mavi (05) |
| listede olmayan | kendi rengi, §1'deki gölge rengi, ters sıcaklıkta bir renk (malzeme sıcaksa petrol ya da zeytin, soğuksa bordo ya da kiremit) |

- Doygun renk kadrajın en çok %15'idir; odakta ve ışığın kenarında durur. Neden: Her yer canlıysa hiçbir yer canlı değildir.
- Odağın yakınına iki ila dört küçük saf renk dokunuşu koy (mavi, macenta) (05, 24, 31). Odak bir yüzse dokunuşu arkadaki çiçeğe ya da eşyaya ver. Neden: `beside the face` yazınca üç üreticinin ikisi maviyi marmotun yanağına sürdü.

## 5. Kenarı ve fırçayı seç

```
Parça nerede?
├── Odakta ya da ışık ile gölgenin sınırında → keskin, makasla kesilmiş gibi düz leke
├── Koyu kütlenin içinde → kenar kaybolur, koyu şekiller birleşir (13, 28)
├── Uzakta → bir iki ton, komşusuna eriyen kenar, çizgi yok (05, 12, 26)
└── Kameranın dibinde, konuyla ilgisiz → bulanık, ayrıntısız (02, 08, 32); sahnede yoksa ekleme
```

Fırçayı malzeme seçer. Resmin tamamına tek doku verme; o, yağlı boya filtresidir. Sağdaki sözleri prompt'a aynen yaz:

| Malzeme | Fırça |
| --- | --- |
| su, ıslak zemin | `broken horizontal strokes` (15, 17) |
| yağan yağmur, kar | `a few short slanted strokes where the light catches them` (15) |
| yaprak, kalabalık, uzak ışık | `single dabs, ellipses and clipped wedges` (22, 33) |
| kaya, kumaş, tepe | `wide dry strokes following the surface` (04, 11, 23) |
| ahşap, karton, duvar | `flat hard-edged shapes with a few dry marks along the grain` (12, 13, 16) |
| seramik, meyve, cam | `smooth gradation with a few small hard glints` (24, 34); parlama ışığın karşı renginde |
| sis, lamba çevresi | `smooth haze` (12, 19) |
| kablo, ray, ip, korkuluk | `one thin dark line in a single stroke`, kadrajda tek yerde (05, 26) |

## 6. Kodla boya

```
Nasıl boyanacak?
├── Fotoğraf dosyası var → kodla, aşağıdaki sırayla. Ücret çıkmaz, fotoğraf bilgisayardan çıkmaz
└── Fotoğraf yok ya da kullanıcı görsel modeli istedi → §7
```

Neden: Kullanıcı istasyonun GPT ile boyanmışını geri çevirdi; "skill'in yaptığı" deyince kodla boyananı anlıyor.

Takım `kit/firca.py`, bitmiş örnek `kit/ornek-istasyon/`. Önce örneğin `plan.py`, `arka.py` ve `peron.py` dosyalarını oku, sonra kendi sahneni boş bir klasörde yaz. Çalıştırma komutu `plan.py` dosyasının başında; denemede `OLCEK=1`, teslimde `2`.

1. **Oku.** `uv run <bu skill>/kit/bak.py izgara foto.jpg x0 y0 x1 y1 kesit.jpg` ile sahneyi 8–10 kesite böl. Yazı, logo, her insan ve odaktaki her eşya için ayrıca yakın kesit al; gölgede kalana `--ac` ekle. Köşeleri sayı olarak yaz.
2. **Planı dene.** `plan_gor` ile okuduğun bütün çizgileri fotoğrafın üstüne çiz, resme bak, kayanı düzelt, sonra boya. Neden: Yer hatası boyadan sonra birkaç katmanda birden düzeltilir.
3. **Arkadan öne ayrı dosyalarla boya:** gök ve uzak → yapı → zemin, insan, eşya, yazı → ön plan, tel. Her dosya öncekini `yukle` ile açar, kendini `sakla` ile yazar. Neden: Yalnız değişen katman ve önündekiler yeniden çizilir.
4. **Karşılaştır.** Her katmandan sonra `gor` ile bak; bitince `bak.py yanyana` ile yazıyı, insanları ve kenarları fotoğrafın yanında büyüt.

| Parça | Araç |
| --- | --- |
| gök, su | iki üç renkten geçiş, üstüne uzun `firca` darbeleri |
| dağ, kaya, kar, uzak orman | `kes`: fotoğrafın tonunu dörde keser, her tonu §4'teki üç renge böler; üstüne yamaç yönünde `firca` |
| ağaç, çalı, kürk | koyu maske, üstüne `TARAK` ve `TUTAM` dokulu `firca` |
| çakıl | `tas`, öne geldikçe büyüyen taşlar |
| çatı, duvar, eşya, insan | okunan köşelerden `leke`, sonra `el_titret` ve `boya` |
| yazı, logo | `harf` ile harf harf, logo `leke` ile; `el_titret` ve `boya` geçişinden sonra çiz |
| kablo, ray, korkuluk | `cz` |

- Elle çizilen her düz lekeyi `boya` ile geç, yüzleri dışarıda bırak. Neden: İstasyonun ilk hâlinde bina çizgi film gibi durdu, bu geçişten sonra boyanmış göründü.
- En açık lekenin arkasındaki alanı ondan en az 0,15 daha koyu yap (OKLab açıklığı). Neden: Ufuktaki gök kar kadar açıkken zirve kayboldu; fark 0,19 olunca seçildi.
- `leke` ile çizilen parçanın altını, önündeki parçanın içine kadar uzat. Neden: Uç uca bitirilen dağ ile çatının arasından mavi zemin göründü.
- Görsel modelinden çıkan resmi kaynak ya da kalıp olarak kullanma; tek kaynak fotoğraftır.

## 7. Prompt'u yaz ve üret

Köşeli parantezleri 1–5'teki kararlarla doldur, cümle sırasını bozma:

```text
[RATIO] digital speed painting by a concept artist, a fast light study. Big flat brush shapes with hard cut edges, a few dry-brush drags, detail only at the focus. The paint covers the whole frame edge to edge.
Scene: [place, camera height and distance]. [Who does what.]
Light: [kind of light] from [the side, slightly behind]. It lands as one small connected patch on [where], about [N] percent of the image, [light color].
Dark: one huge quiet mass of deep [shadow color], close to black, fills the whole [side], about [N] percent of the image, its shapes melting into each other.
Between them: [light middle: where, color]; [dark middle: where, color].
Focus: [figure or object], [a dark shape against the light patch | light against the dark mass], [N] percent of the frame height. [Face, if there is a figure.]
Color: where light meets shadow the edge burns [transition color]. Each big area keeps one brightness but mixes hues: the dark mass in [a, b, c]; [area] in [d, e, f]; [area] in [g, h, i]. The most vivid color is [place]; a few tiny dabs of pure blue and magenta sit beside it.
Brush: [material: stroke]; [material: stroke]; [material: stroke].
```

`gok` türünde ışık büyük, koyu küçüktür; iki satır şöyle olur:

```text
Light: the bright sky behind the focus, strongest at [where], about [N] percent of the image, [light color].
Dark: one quiet band of deep [shadow color], close to black, runs along the bottom and through the figures, about [N] percent of the image.
```

`acik` türünde üç satır şöyle olur:

```text
Light: high clear sun from [side]. Light fills most of the picture: [area, color]; [area, color], about [N] percent of the image. [Shape] is the brightest shape, [light color].
Dark: small and quiet, deep [shadow color] along [one edge], about 10 percent of the image.
Between them: [sunlit area: color]; the shaded [area] is a middle [color], clearly lighter than that edge.
```

`acik` prompt'unun ilk satırında `a fast light study` sözünü `of a bright, clear [season] morning in [place]` diye uzat, en sona `The mood is fresh, airy and cheerful, high key, ten in the morning.` yaz.

Sahnede karşılığı varsa sona ekle, yoksa yazma: `One tiny [color] glint at [where] answers the main light.` · `The [side] half stays calm and empty.` · `Close to the camera, [thing] is a blurred plain shape.` · `Signs carry loose painted marks.`

Fotoğrafta marka adı ya da logo varsa son cümlenin yerine şunu yaz: `Keep the sign and the logo exactly as in the image, sharp and readable.` Üretici harfi yine bozarsa tabelayı fotoğraftan alıp görselin üstüne oturt.

- En çok 350 kelime yaz. Neden: Z-Image ve FLUX.2 klein 512 token'dan sonrasını okumaz; 420 kelimelik denemede son cümleler hiç okunmadı. FLUX.2 başa yazılana daha çok uyar.
- Yalnız görmek istediğini yaz; `no`, `never`, `without` kullanma. Neden: FLUX.2 olumsuz cümleyi desteklemez, Gemini kılavuzu da olumlusunu yazdırır.
- Kadrajda istemediğin şeyin ve koyu kütlede kaybolacak nesnelerin adını yazma. Neden: Adı geçen şey çizilir. `window outside the frame` yazınca pencere resmin en parlak yeri oldu, `mass of shelving` yazınca koyu kütle yerine çömlek dolu bir raf geldi. Fotoğrafta zaten duran ufak şeyi de yazma: istasyonda adı geçen bayrak ikiye çıktı, zirvedeki haç büyüdü.
- `plein air` ve `sketch` yazma. Neden: Bu sözlerle başlayan iki denemenin biri klasik yağlı boya, öteki kenarları yırtık beyaz bir illüstrasyon çıktı.

Kullanıcı fotoğraf ya da render dosyası verdiyse `Scene` satırını sil, prompt'un başına şunu ekle ve dosyayı referans olarak kullan (kendi aracında üretecekse eklemesini söyle):

```text
Repaint this image. Keep the camera, layout and proportions. Replace its lighting and rendering with the following.
```

Fotoğrafta insan ya da hayvan varsa `Focus` satırına ekle: `Keep the [animal or person] exactly recognizable: same face, markings and pose.` Kişiler kadrajda küçükse her birinin saçını ya da şapkasını ve giysisini de üç beş sözle yaz. Neden: İstasyonda yalnız `same people` yazıldı; GPT kısa saçlı birine uzun saç, kahverengi şapkaya lacivert verdi.

Yerleşim fotoğraftan, ışık bu dosyadan gelir. Koyu kütleyi fotoğrafta zaten duran bir şeye ver (duvar, ağaç, zemin); öyle bir şey yoksa arka planın bir yanını karart (`acik` türünde karartma), yeni nesne ekleme. Neden: Eklenen her nesne kullanıcının kendi karesini bozar.

```
Nerede üretilecek?
├── Higgsfield bağlı ve `balance` 0'dan büyük → `estimate_image_cost` ile fiyatı söyle, onay al, sonra
│   `generate_image`: model auto, use_case illustration, aspect_ratio [oran], resolution 2k, count 2
└── Kredi ya da bağlantı yok → prompt'u kod bloğunda ver, oranı ayardan da seçmesini ve çıkanı ölçmen için
    göndermesini söyle. Sorulmadan kredi ya da plan önerme
```

Fotoğraftan boyatırken üreticiyi seçebiliyorsan GPT Image 2.6 Sunburst al. Neden: Aynı iki prompt'la o ikisini de boyadı; FLUX 3.1 marmotta alt yarıyı fotoğraf gibi bıraktı, dağda çayırı kum rengine çevirdi; Nano Banana 3 iki fotoğrafı da neredeyse değiştirmedi. Fotoğrafta küçük yazı ya da insan varsa büyük boyut iste (3:4 için 2304×3072, yaklaşık 0,17 dolar). Neden: İstasyon tabelası bu boyutta ilk seferde harfi harfine çıktı.

Gerçek bir ürün satılacaksa ve dosyası yoksa prompt'u yine ver, ama ürünün fotoğrafını iste. Neden: Üretici ürünü uydurur, satılan ürün o olmaz.

Sanatçının adını ve referans klasöründeki resimleri üreticiye verme. Neden: İstenen onun yöntemi; adı ya da resmi vermek tek tek işlerini kopyalatır.

## 8. Ölç, düzelt, gerekirse rengini çek

Fotoğraftan boyandıysa sona `--foto foto.jpg` ekle:

`uv run <bu skill>/kit/kontrol.py a.png b.png --isik gunes`

En çok bir hata `GEÇTİ`, iki hata `SINIRDA`, üç ve üstü `YENİDEN ÜRET` demektir; her hatanın yanında ne değişeceği yazar. `acik` türünde karanlık alan %18'i geçerse tek başına `YENİDEN ÜRET` olur. Sonra yanına yazılan `-kontrol.png` sayfasını aç. Altta aynı ışıktaki üç eskiz (verdiysen önünde fotoğraf) durur, adayı onlarla karşılaştır:

1. Koyusu onlarınki kadar koyu, kenarı onlarınki kadar keskin mi?
2. Dört tonlu hâlinde ışık tek leke mi, odağa gidiyor mu?
3. Kısık göz hâlinde konu hâlâ seçiliyor mu?

Biri hayırsa ölçü `GEÇTİ` dese de geçmedi say. Neden: 44 klasik tablonun 3'ü, 40 fotoğrafın 2'si ölçüden geçti.

| Gördüğün | Prompt'ta değiştir |
| --- | --- |
| Klasik yağlı boya ya da pastel: her yer yumuşak, koyular orta tonda | `deep` ve `close to black` yerinde mi bak; `soft`, `gentle`, `warm atmosphere` gibi sözleri sil |
| Her yer aynı derecede ayrıntılı | Odak dışındaki nesneleri sil, yalnız kütlesini ve rengini yaz |
| Kenarda beyaz, yırtık boya | `The paint covers the whole frame edge to edge.` cümlesini en başa al |
| İstemediğin nesne (pencere, güneş, şövale) | Adını prompt'tan tamamen sil |
| Vektör ya da çizgi film gibi düz | `Color` satırını `Light` satırının hemen altına al, üç alan için üçer renk yaz |
| Ölçü geçti ama sıkıcı (`acik` ve `gok` dışında) | Koyu kütleyi büyüt, ışığı yarıya indir |
| Gündüz ama kasvetli | Türü `acik` yap; koyuyu tek kenarda onda bire indir, gölgeli alanlara `middle` yaz |
| Fotoğraf neredeyse olduğu gibi kaldı | Prompt'u değil üreticiyi değiştir (§7) |

Kodla boyandıysa prompt yoktur, sahne dosyasını düzelt: vektör gibi duruyorsa o katmana `boya` geçişi ekle; konfeti gibi duruyorsa `boy` ile `en` değerini büyüt; koyular soluksa `bitir` içindeki `koyu` değerini artır.

Her denemede en çok iki şeyi değiştir. Neden: Fazlasında neyin işe yaradığı anlaşılmaz. Üç denemede geçmezse prompt'u yamalama, §1'e dönüp ışığı değiştir.

Üreticiden çıkan renge kendiliğinden dokunma. Neden: Kullanıcı dağ footer'ının iki hâlini yan yana gördü, çekilmemişini beğendi; o, fotoğrafın 1,4 katı canlıydı. Rengi yalnız iki durumda fotoğrafa çek: `renk canlılığı` satırı `HATA` derse (karar `GEÇTİ` olsa da) ya da kullanıcı daha gerçekçi renk isterse. İkisinde de yeniden üretme:

`uv run <bu skill>/kit/renk.py foto.jpg resim.png --renk 60 --derinlik 40`

`renk` 0 iken resmin kendi rengi, 100 iken fotoğrafınki kalır; `derinlik` aynı şeyi gölgeye yapar. Fırça izi değişmez, ilk dosya durur, ücret çıkmaz.

| Durum | renk | derinlik |
| --- | --- | --- |
| Ölçü `HATA` dedi ya da kullanıcı `biraz daha gerçekçi` dedi | 60 | 40 |
| `fotoğrafa yakın` | 85 | 50 |
| Çektikten sonra `boya gibi kalsın`, `masalsı` | 35 | 20 |
| Çektikten sonra `soluk duruyor` | 15 azalt | 10 artır |
| Çektikten sonra `kasvetli`, `karanlık` | aynı | 20 azalt |

- Işığı bilerek değiştirdiysen (gündüz fotoğrafını gece boyattıysan) çekme. Neden: Fotoğrafın eski ışığını geri getirir.
- Kasvetli boyanmış resmi bununla kurtarmaya çalışma, yeniden boyat. Neden: Binada karanlık alan %58'den ancak %42'ye indi.
- Resim genişletildiyse geniş hâlini üçüncü dosya olarak ver. Neden: Yanların fotoğrafı yok; eşleme ilk resimden öğrenilir, ikisine aynı uygulanır.

## 9. Denenip bırakılanlar

Bunları kural diye prompt'a ya da `kontrol.py` içine ekleme.

| Tahmin | Ölçüm |
| --- | --- |
| Işıktan gölgeye ton kayması tarzın imzasıdır | Fotoğrafların 40'ta 34'ünde de var |
| Işığın çevresi hep turuncu bir haleyle yanar | 33 resmin 14'ünde var |
| En öndeki nesne hep bulanıktır | 33 resmin 7'sinde var |
| Düz boyanmış alan çoktur | Fotoğrafla aynı çıktı (%55'e %50) |
| Kanal kayması ve gren tarzın parçasıdır | Yalnız birkaç şehir resminde var; kullanıcı isterse ekle |
| Fotoğraftaki marka tabelası da okunmayan işarete döner | İlk gerçek işte kullanıcı bozuk buldu, tabela ve logo yeniden çizildi |
| Üreticiden çıkan her resmin rengi fotoğrafa çekilmelidir | Kullanıcı dağ footer'ında 60/40 çekilmiş hâli değil, üreticiden çıkanı beğendi |
| Fotoğrafı görsel modeline boyatmak yeter | Kullanıcı istasyonda bunu geri çevirdi, kodla boyanmasını istedi (§6) |
| Her gündüz sahnesi küçük ışık, büyük koyu ister | İlk dağ ve marmot böyle boyandı, kullanıcı kasvetli buldu; `acik` türü bu yüzden ayrıldı |

## 10. Bitti

- [ ] Dört ton satırı yazıldı; ışık tek leke, koyu kütle bir kenara yaslı (`acik` ise dar bir kenarda).
- [ ] Her büyük alan için aynı koyulukta üç renk sayıldı; prompt yazıldıysa 350 kelimeyi geçmedi.
- [ ] Rengi çektiysen nedenini ve iki sayıyı kullanıcıya söyledin; çekilmemiş dosya da duruyor.
- [ ] Resim boyandıysa ya da üretildiyse `kontrol.py` `GEÇTİ` dedi ve üç soruya evet dedin. Üretilmediyse bunu söyledin.
- [ ] Fotoğraftan boyandıysa yazıyı, logoyu, kişileri ve ufak eşyayı büyütüp fotoğrafla yan yana baktın: harfler aynı, uydurulan bir şey kalmadı.
- [ ] Kullanıcıya sırayla verdin: hangi ışık ve neden (bir cümle), dört ton satırı, görsel ya da prompt.

**Durum, 28 Aralık 2026:** Kurallar ve `kontrol.py` resimlerle sınandı; 33 eskizin 30'u, eşiklerde hiç kullanılmayan 38 çalışmanın 21'i geçti. Kalıbın ilk hâli açık bir üreticide (Z-Image-Turbo) iki sahnede denendi, §7'deki yazım kuralları oradan çıktı. `acik` kalıbı fal'da iki fotoğraf ve üç üreticiyle denendi: altı resimde karanlık alan %0–21, GPT Image 2.6'nın iki resminde en çok %2. Tabelalı ve insanlı bir istasyon fotoğrafında ilk üretim `GEÇTİ` (karanlık alan %3); ikinci bir bayrak, uzun saç ve üç ufak yer sonradan elle düzeltildi. Aynı fotoğraf sonra §6 yoluyla kodla boyandı: `GEÇTİ`, karanlık alan %6, tek uyarı mavi göğün doygunluğu. `firca.py` başka oranda bir fotoğrafla da çalıştırıldı, ama §6 ile ikinci bir sahne henüz boyanmadı; ilkinde işe yaramayan adımı düzelt. `renk.py` bu iki resimde ve dağın geniş hâlinde denendi: 60/40'ta renk gücü fotoğrafın 1,1–1,2 katına indi, karanlık alan en çok %9 kaldı. `kontrol.py` içindeki canlılık sınırı (fotoğrafın 1,4 katı) tek beğeniden, dağ footer'ından geliyor; kullanıcı daha canlısını beğenirse sınırı aç. Öteki türlerin kalıbı bu hâliyle henüz üretilmedi; ilk üretimde iki aday çıkar, işe yaramayan cümleyi sil ve bu notu güncelle. Kullanıcı bir denemeyi geri çevirirse nedenini §9'a yaz.
