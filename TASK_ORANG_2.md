# Task Orang 2 — Machine Learning & Evaluasi

**Tujuan:** melatih model ML di `training.py` memakai CSV dari Orang 1, lalu mengevaluasi hasilnya.

---

## Alur

```mermaid
flowchart TD
    A["1. Siapkan training.py pakai data dummy"] --> B["2. Terima CSV asli dari Orang 1"]
    B --> C["3. Tangani imbalance (train saja)"]
    C --> D["4. Scaling"]
    D --> E["5. Training beberapa model"]
    E --> F["6. Evaluasi"]
```

## Alur Eksperimen (untuk Laporan)

```mermaid
flowchart LR
    R["CSV Raw (tanpa PCD)"] --> M1["Training"] --> S1["Skor Baseline"]
    P["CSV PCD (dengan preprocessing)"] --> M2["Training"] --> S2["Skor Setelah PCD"]
    S1 --> C["Bandingkan"]
    S2 --> C
```

Tujuannya membuktikan bahwa preprocessing PCD **benar-benar meningkatkan** hasil.

---

## Daftar Task

- [ ] **1. Siapkan `training.py`** — Baca CSV, pisahkan `X` (fitur) dan `y` (`label`), buat alur evaluasi. Pakai data dummy dulu selagi menunggu Orang 1.
- [ ] **2. Imbalance** — Cek jumlah tiap kelas (`y.value_counts()`). Kelas seperti `car` jauh lebih banyak dari `awning-tricycle`. Atasi dengan `class_weight='balanced'` atau *over/undersampling* — **hanya di data `train`**.
- [ ] **3. Scaling** — Pakai `StandardScaler()` atau `MinMaxScaler()`:
  - `.fit_transform()` → **hanya** `X_train`
  - `.transform()` → `X_val`
  - Tujuannya mencegah *data leakage* (data val "bocor" ke proses training).
- [ ] **4. Training** — Coba beberapa model: **Random Forest**, **SVM**, **XGBoost**, **KNN**, **MLP**.
- [ ] **5. Evaluasi** —
  - **Accuracy, Precision, Recall, F1-Score** (`classification_report`)
  - **Confusion Matrix** → lihat kelas yang sering tertukar (misal `car` vs `van`, `bicycle` vs `motor`)
  - Bandingkan hasil **Raw vs PCD**

---

## Data Dummy

Data dummy dipakai untuk **memastikan kode jalan tanpa bug**, bukan untuk mengukur skor asli.

**Pilihan 1** — pakai `contoh_features.csv` (format sama persis dengan hasil Orang 1).

**Pilihan 2** — generate data berpola dengan `scikit-learn`:

```python
import pandas as pd
from sklearn.datasets import make_classification

X, y = make_classification(
    n_samples=250, n_features=20, n_informative=12, n_classes=8,
    weights=[0.05, 0.45, 0.12, 0.10, 0.05, 0.03, 0.08, 0.12],  # sengaja timpang
    random_state=42,
)
df = pd.DataFrame(X, columns=[f"f_{i}" for i in range(20)])
df["label"] = y
df.iloc[:200].to_csv("train_features.csv", index=False)
df.iloc[200:].to_csv("val_features.csv", index=False)
```

> `contoh_features.csv` isinya **acak murni**, jadi skornya wajar rendah. Untuk cek model bisa belajar, pakai Pilihan 2.

## Cara Tahu `training.py` Sudah Benar

| Cek | Hasil yang Diharapkan |
| :--- | :--- |
| **Bandingkan dengan tebakan acak** | 8 kelas → acak ≈ `12,5%`. Skor harus jauh di atas itu (pada data Pilihan 2). |
| **Tes overfit** | Latih di 10–20 baris, tes di baris yang sama → akurasi ≈ `100%`. Kalau tidak, ada bug. |
| **Pantau loss** | Untuk MLP / XGBoost, nilai *loss* harus terus turun. Untuk Random Forest, skor membaik saat `n_estimators` naik (`10` → `100`). |
| **Confusion Matrix** | Model tidak boleh menebak 1 kelas terus. Kelas kecil harus punya precision/recall > `0`. |

Kalau semua lolos → tinggal ganti CSV dummy dengan CSV asli dari Orang 1.

---

## Format CSV yang Diterima

- 1 baris = 1 kendaraan, kolom = fitur + `label`
- Kolom `label` berisi angka `0–7`
- Jumlah & urutan kolom `train` dan `val` sama persis
- Tidak ada `NaN` / `inf`

## Bagian Laporan

Distribusi kelas & penanganan imbalance, model yang dipakai, hasil metrik, analisis Confusion Matrix, perbandingan tanpa vs dengan PCD.
