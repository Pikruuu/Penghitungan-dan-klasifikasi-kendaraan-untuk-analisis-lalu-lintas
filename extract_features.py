"""Ekstraksi fitur HOG + Color Histogram"""
import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
import pandas as pd
from skimage.feature import hog

SIZE = (64, 64)
BINS = 8
CLAHE = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
COLUMNS = ([f"hog_{i}" for i in range(324)]
            + [f"hist_{i}" for i in range(BINS * 3)]
            + ["aspect_ratio", "label"])

def preprocess_pcd(img):
    l, a, b = cv2.split(cv2.cvtColor(img, cv2.COLOR_BGR2LAB))
    img = cv2.cvtColor(cv2.merge((CLAHE.apply(l), a, b)), cv2.COLOR_LAB2BGR)
    return cv2.bilateralFilter(img, d=5, sigmaColor=50, sigmaSpace=50)

def features(img):
    """324 HOG + 24 histogram HSV"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    f = hog(gray, orientations=9, pixels_per_cell=(16, 16),
            cells_per_block=(2, 2), block_norm="L2-Hys")
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    hists = []
    for ch, mx in ((0, 180), (1, 256), (2, 256)):
        h = cv2.calcHist([hsv], [ch], None, [BINS], [0, mx]).flatten()
        hists.append(h / max(h.sum(), 1e-12))
    return np.concatenate([f, *hists])

def process_file(args):
    label_path, images_dir, shift = args
    img = cv2.imread(str(images_dir / f"{label_path.stem}.jpg"))
    if img is None:
        return [], []
    H, W = img.shape[:2]
    pcd, raw = [], []
    for line in label_path.read_text().splitlines():
        p = line.split()
        if len(p) < 5:
            continue
        cls = int(float(p[0])) - (2 if shift else 0)
        if not 0 <= cls <= 7 or (shift and int(float(p[0])) > 9):
            continue
        xc, yc, w, h = map(float, p[1:5])
        x1, y1 = max(0, round((xc - w / 2) * W)), max(0, round((yc - h / 2) * H))
        x2, y2 = min(W, round((xc + w / 2) * W)), min(H, round((yc + h / 2) * H))
        if x2 - x1 <= 1 or y2 - y1 <= 1:
            continue
        crop = cv2.resize(img[y1:y2, x1:x2], SIZE, interpolation=cv2.INTER_AREA)
        tail = [(x2 - x1) / (y2 - y1), cls]
        raw.append([*features(crop), *tail])
        pcd.append([*features(preprocess_pcd(crop)), *tail])
    return pcd, raw

def process_split(images_dir, labels_dir, shift, out_pcd, out_raw, workers):
    tasks = [(p, images_dir, shift) for p in sorted(labels_dir.glob("*.txt"))]
    with ProcessPoolExecutor(workers) as ex:
        results = list(ex.map(process_file, tasks, chunksize=32))
    for out, idx in ((out_pcd, 0), (out_raw, 1)):
        rows = [r for res in results for r in res[idx]]
        df = pd.DataFrame(rows, columns=COLUMNS).astype("float32").round(4)
        df["label"] = df["label"].astype(int)
        df.to_csv(out, index=False)
        print(f"{out.name}: {len(df)} baris", flush=True)

def main():
    root = Path(__file__).resolve().parent
    out_dir = root / "features"
    out_dir.mkdir(parents=True, exist_ok=True)
    workers = min(12, os.cpu_count() or 4)
    splits = (
        ("train", root / "images", root / "new_labels", False),
        ("val", root.parent / "val" / "images", root.parent / "val" / "labels", True),
    )
    for name, images_dir, labels_dir, shift in splits:
        process_split(images_dir, labels_dir, shift,
                    out_dir / f"{name}_features.csv",
                    out_dir / f"{name}_raw_features.csv", workers)

if __name__ == "__main__":
    main()