# Definisi Kelas & Label

```yaml
nc: 8   # jumlah kelas
names:
  0: bicycle
  1: car
  2: van
  3: truck
  4: tricycle
  5: awning-tricycle
  6: bus
  7: motor
```

## Asal Label

Label di folder `new_labels/` dibuat dari label asli VisDrone (`train/labels/`) lewat `../reclass.py`:

- Kelas `0` (`pedestrian`) dan `1` (`people`) **dibuang**.
- Kelas kendaraan `2–9` **digeser** jadi `0–7` → `id_baru = id_lama - 2`.

## Daftar Kelas

| ID Baru | ID Asli | Kelas | Keterangan |
| :---: | :---: | :--- | :--- |
| `0` | `2` | `bicycle` | Sepeda kayuh tanpa mesin |
| `1` | `3` | `car` | Mobil penumpang (sedan, hatchback, SUV, dll.) |
| `2` | `4` | `van` | Mobil boks kecil / minibus / MPV komersial |
| `3` | `5` | `truck` | Truk barang ukuran sedang–besar |
| `4` | `6` | `tricycle` | Roda tiga terbuka (becak / gerobak motor tanpa atap) |
| `5` | `7` | `awning-tricycle` | Roda tiga beratap (bajaj / bentor beratap) |
| `6` | `8` | `bus` | Bus penumpang ukuran besar |
| `7` | `9` | `motor` | Sepeda motor / skuter |

## Format File `.txt` (YOLO)

Satu baris = satu kendaraan:

```text
<class_id> <x_center> <y_center> <width> <height>
```

| Nilai | Arti |
| :--- | :--- |
| `class_id` | Kelas kendaraan (`0–7`) |
| `x_center`, `y_center` | Titik tengah kotak, dalam skala `0.0–1.0` dari lebar/tinggi gambar |
| `width`, `height` | Lebar/tinggi kotak, dalam skala `0.0–1.0` dari lebar/tinggi gambar |

**Contoh:** `1 0.776042 0.902778 0.077083 0.061111` → sebuah `car`, titik tengahnya di 77,6% lebar dan 90,3% tinggi gambar, ukuran kotaknya 7,7% × 6,1% dari gambar.
