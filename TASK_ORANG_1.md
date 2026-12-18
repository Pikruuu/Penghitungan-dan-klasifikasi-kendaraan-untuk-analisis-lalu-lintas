# Task Orang 1 — Pengolahan Citra (PCD) & Ekstraksi Fitur

**Tujuan:** mengubah gambar + label (`train` dan `val`) menjadi **tabel angka (CSV)** untuk dipakai Orang 2.

---

## Alur

```mermaid
flowchart TD
    A["1. Crop objek dari gambar asli (crop_awal + label 0-7)"] --> B["2. Resize ke 64x64"]
    B -->|"Jalur Raw: lewati langkah 3"| D["4. Ekstraksi Fitur: HOG + Color Histogram"]
    B -->|"Jalur PCD"| C["3. CLAHE + Denoising"]
    C --> D
    D --> E["Simpan ke CSV"]
    E -->|"Serahkan"| F["Orang 2"]
```

---

## Daftar Task

- [ ] **1. Crop** — Potong objek dari gambar asli pakai koordinat di file `.txt` → `crop_awal`. Simpan juga angka kelasnya (`0–7`).
- [ ] **2. Resize** — Ubah semua `crop_awal` ke ukuran sama, misal `64×64` px.
- [ ] **3. Preprocessing PCD** *(hanya jalur PCD)* — **CLAHE** (perjelas kontras) + **Denoising** (opsional, hilangkan bintik).
  - Jalur Raw melewati langkah ini (dipakai sebagai pembanding).
- [ ] **4. Ekstraksi Fitur → CSV** — Hitung **HOG + Color Histogram** dari gambar `64×64`, simpan bersama `label`:

| Jalur | File Output |
| :--- | :--- |
| PCD (dengan preprocessing) | `train_features.csv`, `val_features.csv` |
| Raw (tanpa preprocessing) | `train_raw_features.csv`, `val_raw_features.csv` |

**Kode intinya (per 1 objek):**

```python
crop = img[y1:y2, x1:x2]                   # 1. potong dari gambar asli
crop_resized = cv2.resize(crop, (64, 64))  # 2. samakan ukuran
# 3. CLAHE / Denoising (jalur PCD saja)
# 4. HOG + Color Histogram -> 1 baris CSV + label
```

---

## Dari 1 Baris Label → 1 Baris CSV

Baris label: `1 0.776042 0.902778 0.077083 0.061111`

| Bagian | Dipakai untuk |
| :--- | :--- |
| `1` | Langsung jadi isi kolom **`label`** (`car`) |
| `0.776042 0.902778 0.077083 0.061111` | **Tidak masuk CSV** — hanya untuk menentukan area crop |

Hasilnya 1 baris CSV:

| hog_0 | hog_1 | ... | hist_0 | ... | aspect_ratio *(opsional)* | label |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0.15` | `0.08` | ... | `0.04` | ... | `lebar_px / tinggi_px` | **`1`** |

---

## Kenapa Harus Di-resize?

HOG menghasilkan jumlah angka yang **tergantung ukuran gambar**. Kalau ukuran crop beda-beda (`120×64`, `40×30`, ...), jumlah kolomnya juga beda → CSV berantakan (`NaN`) dan model ML **error**.

Supaya info ukuran asli tidak hilang setelah resize, pilih salah satu:
- Simpan **`aspect_ratio`** (`lebar_asli / tinggi_asli`) sebagai kolom tambahan, **sebelum** resize.
- Atau pakai **padding/letterbox** (tambah bingkai agar persegi dulu, baru resize) supaya bentuk tidak gepeng.

---

## Kenapa Kolomnya Pakai Nomor (`hog_0`, `hog_1`, ...)?

HOG & Color Histogram menghasilkan **banyak angka** per gambar, bukan satu. Tiap angka butuh kolom sendiri dengan nama unik, jadi diberi nomor urut.

**Jumlah kolom HOG** (gambar `64×64`, `orientations=9`):

| `pixels_per_cell` | `cells_per_block` | Jumlah Kolom | Catatan |
| :---: | :---: | :---: | :--- |
| `(16, 16)` | `(2, 2)` | **324** | Ringan — disarankan |
| `(8, 8)` | `(2, 2)` | **1.764** | Lebih detail |
| `(8, 8)` | `(3, 3)` | **2.916** | Default `skimage`, berat |

**Color Histogram:** misal 8 bin × 3 channel = **24 kolom**.

> Jangan simpan piksel RGB mentah: `64×64×3` = **12.288 kolom** per gambar — terlalu berat dan mudah *overfitting*.

---

## Contoh Sebelum vs Sesudah Preprocessing (Data Fiktif)

| | Sebelum (Raw) | Sesudah (PCD) |
| :--- | :--- | :--- |
| **Ukuran** | Acak, misal `120×64` | Seragam `64×64` |
| **Kondisi** | Gelap, kontras rendah, ada bintik | Bintik hilang, kontras tegas |
| **Contoh piksel** | `[18, 21, 19, 24]`<br>`[20, 22, 55, 23]` ← `55` = noise<br>`[19, 20, 22, 21]` ← hampir rata | `[12, 16, 15, 20]`<br>`[14, 18, 21, 22]` ← noise hilang<br>`[65, 78, 82, 90]` ← tepi tegas |
| **Fitur HOG** | `0.04, 0.02, 0.05` (lemah) | `0.19, 0.03, 0.34` (jelas) |
| **Masuk ke** | `train_raw_features.csv` | `train_features.csv` |

Intinya: tepi kendaraan lebih tajam → fitur lebih mudah dibedakan model (misal `car` vs `van`).

---

## Checklist Sebelum Diserahkan

- [ ] Kolom `label` berisi angka `0–7`
- [ ] Jumlah & urutan kolom `train` dan `val` sama persis
- [ ] Tidak ada `NaN` / `inf`

## Bagian Laporan

Deskripsi dataset (`0–7`), teknik crop & resize, preprocessing PCD (CLAHE, Denoising), dan ekstraksi fitur (HOG, Color Histogram).
