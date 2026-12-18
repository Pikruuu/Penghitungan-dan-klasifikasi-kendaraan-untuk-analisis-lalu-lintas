# Pembagian Task — Klasifikasi Kendaraan VisDrone

Proyek dikerjakan **2 orang** (mengacu ke `../ALUR_PENGERJAAN.md`):

| | Orang 1 | Orang 2 |
| :--- | :--- | :--- |
| **Peran** | Pengolahan Citra (PCD) & Ekstraksi Fitur | Machine Learning & Evaluasi |
| **Input** | Gambar (`images/`) + label (`new_labels/`) | CSV dari Orang 1 |
| **Output** | `train_features.csv`, `val_features.csv` (+ versi `*_raw_*`) | Model terlatih + hasil evaluasi |
| **Detail** | [TASK_ORANG_1.md](TASK_ORANG_1.md) | [TASK_ORANG_2.md](TASK_ORANG_2.md) |

Titik serah-terima (*handoff*): **file CSV fitur**.

---

## Alur Kerja Tim

```mermaid
flowchart LR
    Start["Mulai"] --> O1["Orang 1: Crop & Resize 64x64"]
    O1 --> O1b["Preprocessing PCD"]
    O1b --> O1c["Ekstraksi Fitur ke CSV"]
    O1c -->|"Serahkan CSV"| O2b["Training & Evaluasi"]

    Start --> O2["Orang 2: Siapkan training.py pakai data dummy"]
    O2 --> O2b
    O2b --> Gabung["Analisis & Laporan Akhir"]
```

Keduanya bisa **mulai bersamaan**: Orang 2 tidak perlu menunggu, cukup pakai `contoh_features.csv` / data dummy dulu.

## Alur Data (Keseluruhan)

```mermaid
flowchart TD
    A["Gambar + label .txt"] --> B["1. Crop objek (crop_awal + label 0-7)"]
    B --> C["2. Resize 64x64"]
    C -->|"Jalur Raw: lewati langkah 3"| E["4. Ekstraksi Fitur: HOG + Color Histogram"]
    C -->|"Jalur PCD"| D["3. CLAHE + Denoising"]
    D --> E
    E --> F["CSV fitur"]
    F --> G["Imbalance + Scaling"]
    G --> H["Training & Evaluasi"]
```

---

## Status Proyek

- [x] Filtering label ke kelas `0–7` (`../reclass.py`)
- [x] Definisi kelas & format label (`new_class.md`)
- [x] `.gitignore` untuk folder `images/`
- [ ] Crop, resize, preprocessing, ekstraksi fitur ke CSV → **Orang 1**
- [ ] Training & evaluasi di `training.py` → **Orang 2**

---

## Bentuk CSV Hasil Akhir

- **1 baris = 1 kendaraan** (1 baris di file `.txt` → 1 baris di CSV).
- **Kolom = fitur** kendaraan itu + kolom `label`.
- **Semua gambar digabung ke 1 file**: semua dari `train/` → `train_features.csv`, semua dari `val/` → `val_features.csv`.

Contoh: `foto_1.txt` berisi 2 mobil, `foto_2.txt` berisi 1 bus → `train_features.csv` berisi **3 baris**:

| hog_0 | hog_1 | ... | hist_0 | ... | label | keterangan |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `0.19` | `0.03` | ... | `0.05` | ... | **`1`** | mobil ke-1 dari `foto_1` |
| `0.17` | `0.06` | ... | `0.08` | ... | **`1`** | mobil ke-2 dari `foto_1` |
| `0.28` | `0.19` | ... | `0.11` | ... | **`6`** | bus dari `foto_2` |

Contoh file lengkap (data acak, 20 baris × 350 kolom): `contoh_features.csv`.

## Aturan CSV (Wajib Disepakati)

1. Kolom target bernama **`label`**, isinya angka **`0–7`** (sesuai `new_class.md`).
2. Jumlah & urutan kolom di file `train` dan `val` **harus sama persis**.
3. Tidak boleh ada nilai `NaN` atau `inf`.

---

## Pembagian Laporan

| Orang 1 | Orang 2 |
| :--- | :--- |
| Deskripsi dataset & filtering kelas | Distribusi kelas & penanganan *imbalance* |
| Teknik cropping & resize | Model ML yang dipakai |
| Preprocessing PCD (CLAHE, Denoising) | Hasil metrik evaluasi |
| Ekstraksi fitur (HOG, Color Histogram) | Analisis Confusion Matrix |
| | Perbandingan hasil tanpa vs dengan PCD |
