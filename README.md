# Mobil klima hortum aparatları (Preo PR-12 MC)

Klima ile balkon camı arasındaki hortumun iki ucu için 3 baskı parçası.

> **Durum: v1, sipariş öncesi ölçü onayı bekliyor.** Hiçbir parça henüz basılıp denenmedi.

## Siparişten önce ölç

Hortumda çevreyi mezurayla al ve 3,1416'ya böl. Klima ağzının kenarında küçük çıkıntılar var; orada cetvelle,
çıkıntıların olmadığı iki noktadan, dıştan dışa, hem yatay hem dikey ölç.

| Ölçü | Tasarımdaki değer | Çevre karşılığı |
|---|---|---|
| Klima ağzının **dış** çapı | 153 mm | 481 mm (çap için kabul aralığı 151–155 mm) |
| Hortumun **iç** çapı | 142–150 mm arası uyar | 446–471 mm |
| Cam kalınlığı | 8 mm (4–24 mm uyar, cıvata boyu değişir) | – |

Ağzın 15 cm ölçüsü üç fotoğraftan hesapla doğrulandı: dış çap yaklaşık 153 mm (±4 mm).
Ölçek için paneldeki fiş yuvasının standart delik aralıkları kullanıldı.

## Basılacak parçalar (`baski/` STL, `step/` STEP)

| Dosya | Adet | Boyut (mm) | Ağırlık |
|---|---|---|---|
| `1_klima_adaptoru` | 1 | 166 × 166 × 85 | ~136 g |
| `2_cam_ic_flansi` | 1 | 215 × 215 × 87 | ~207 g |
| `3_cam_dis_izgarasi` | 1 | 215 × 215 × 41 | ~149 g |

### Baskıcıya iletilecek not

- Malzeme: **ASA** (güneşe dayanıklı). Olmazsa PETG. **PLA olmasın**, sıcakta yumuşar.
- FDM, 0,2 mm katman, 4 duvar, %40 dolgu. Renk: beyaz.
- Birim mm, ölçek %100. STL'ler baskı yönünde duruyor, **destek gerekmez**.
- Tabla en az 220 × 220 mm olmalı, 250 mm ve üstü rahat olur.

## Ayrıca alınacaklar

- Hortum kelepçesi (ayarlı, 150 mm'yi kapsayan): 2 adet, hortum uçları için
- Hortum kelepçesi (ayarlı, 165 mm'yi kapsayan): 1 adet, klima ağzı için
- Yapışkanlı sünger bant 4–5 mm kalın, 20 mm enli: yaklaşık 0,5 m
- Yapışkanlı EPDM conta, 2–3 mm: yaklaşık 1,3 m (camın iki yüzü)
- Paslanmaz M4 altı köşe cıvata, somun ve pul: 6 takım. 8 mm cam için M4×30.
  Diğer camlarda boy = cam kalınlığı + 22 mm, bir üst standart boy.

## Camcıya

- Delik çapı **175 mm** (+2 / −0), kenarları rodajlı.
- Temperli cam sonradan delinemez; delik temperlemeden önce açılır, yani yeni cam gerekir.
- **Deliği, basılan parçalar eline geçip ölçüldükten sonra kestir.**

## Montaj

1. Sünger bandı adaptörün geniş ağzının içine yapıştır, ağza geçir, kelepçeyi sık.
2. Cıvataları dış ızgaranın altıgen yuvalarına oturt, bantla sabitle.
3. Contaları iki flanşın cama bakan yüzüne yapıştır. Cam, sert plastiğe veya metale değmemeli.
4. Dış ızgarayı, aşağı düşmemesi için **ızgarasından bir iple içeri bağlayarak** dışarıdan tak. Aşağıda kimse olmasın.
5. İç flanşı geçir, somunları çapraz sırayla ve hafifçe sık. Fazla sıkmak camı çatlatabilir.
6. Hortumun yırtık ucunu düzgün kes, konik uçlara sonuna kadar it ve kelepçele.

## Kaynak

`kaynak/` klasörü parametrik tasarımdır. Ölçü değişirse parçalar buradan yeniden üretilir.
