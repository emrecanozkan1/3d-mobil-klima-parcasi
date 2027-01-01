# Mobil klima hortum aparatları (Preo PR-12 MC)

Klima ile balkon camı arasındaki hortumun iki ucu için 3 baskı parçası.

> **Durum: v2, deneme halkası basılıp klimada denenmeden diğer parçaları sipariş etme.** Henüz hiçbir parça basılmadı.

## Klima tarafı nasıl kilitlenir

Ağzın içinde, karşılıklı iki kanal var. Adaptörün iki tırnağı kanalların arasındaki boşluktan içeri girer,
**saat yönünde** çevrilince kanallara oturur. Çıkarmak için geri çevirip çekilir.
Adaptörün kenarındaki iki büyük çentik tırnakların yerini gösterir.

## Önce deneme halkasını bas

`0_deneme_halkasi` (~42 g, PLA olabilir) yalnızca kanala uyumu dener. Ağza yaslanan yüzüne 4–5 mm sünger yapıştır,
it, çevir, geri çevir, çıkar. Takılırsa veya boş dönerse aşağıdaki kanal ölçüleri düzeltilir.

## Siparişten önce ölç

| Ölçü | Tasarımdaki değer | Nereden geldi |
|---|---|---|
| Klima ağzının **dış** çapı | 153 mm | fotoğraftan, ±4 mm |
| Ağız kenarından ilk kaburganın başına derinlik | 5,5 mm | fotoğraftan, ±1–2 mm |
| Kanal genişliği (iki kaburga arası) | 4,5 mm (tırnak 3 mm) | fotoğraftan, ±1–2 mm |
| Karşılıklı kaburga uçları arası | 134,6 mm (boru 130 mm) | fotoğraftan, ±2–3 mm |
| Hortumun **iç** çapı | 124–144 mm arası uyar | 25 kuruşla ölçüldü: ~130 mm, ±10 mm |
| Cam kalınlığı | 8 mm (4–24 mm uyar, cıvata boyu değişir) | varsayım |

## Basılacak parçalar (`baski/` STL, `step/` STEP)

| Dosya | Adet | Boyut (mm) | Ağırlık |
|---|---|---|---|
| `0_deneme_halkasi` | 1 | 160 × 160 × 18 | ~42 g |
| `1_klima_adaptoru` | 1 | 160 × 160 × 90 | ~173 g |
| `2_cam_ic_flansi` | 1 | 215 × 215 × 97 | ~218 g |
| `3_cam_dis_izgarasi` | 1 | 215 × 215 × 41 | ~153 g |

### Baskıcıya iletilecek not

- Malzeme: **ASA** (güneşe dayanıklı). Olmazsa PETG. **PLA olmasın**, sıcakta yumuşar.
- FDM, 0,2 mm katman, 4 duvar, %40–50 dolgu. Renk: beyaz.
- Birim mm, ölçek %100. STL'ler baskı yönünde duruyor. 0 ve 1 numarada iki tırnağın altına **küçük destek** gerekir; 2 ve 3 desteksiz.
- Tabla en az 220 × 220 mm olmalı, 250 mm ve üstü rahat olur.

## Ayrıca alınacaklar

- Hortum kelepçesi (ayarlı, 150 mm'yi kapsayan): 2 adet, hortum uçları için
- Yapışkanlı sünger bant 4–5 mm kalın, 10 mm enli: yaklaşık 0,5 m
- Yapışkanlı EPDM conta, 2–3 mm: yaklaşık 1,3 m (camın iki yüzü)
- Paslanmaz M4 altı köşe cıvata, somun ve pul: 6 takım. 8 mm cam için M4×30.
  Diğer camlarda boy = cam kalınlığı + 22 mm, bir üst standart boy.

## Camcıya

- Delik çapı **175 mm** (+2 / −0), kenarları rodajlı.
- Temperli cam sonradan delinemez; delik temperlemeden önce açılır, yani yeni cam gerekir.
- **Deliği, basılan parçalar eline geçip ölçüldükten sonra kestir.**

## Montaj

1. Sünger bandı adaptör flanşının klimaya bakan yüzüne yapıştır. Tırnakları boşluklara denk getir, it, saat yönünde çevir.
2. Cıvataları dış ızgaranın altıgen yuvalarına oturt, bantla sabitle.
3. Contaları iki flanşın cama bakan yüzüne yapıştır. Cam, sert plastiğe veya metale değmemeli.
4. Dış ızgarayı, aşağı düşmemesi için **ızgarasından bir iple içeri bağlayarak** dışarıdan tak. Aşağıda kimse olmasın.
5. İç flanşı geçir, somunları çapraz sırayla ve hafifçe sık. Fazla sıkmak camı çatlatabilir.
6. Hortumun yırtık ucunu düzgün kes, konik uçlara sonuna kadar it ve kelepçele.

## Kaynak

`kaynak/` klasörü parametrik tasarımdır. Ölçü değişirse parçalar buradan yeniden üretilir.
