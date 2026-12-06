"""Prepare structured, web- & Colab-ready JPEG dataset from Roboflow `bildererkennung-von-frozen-1`.

Non-destructive: reads `data/raw/bildererkennung-von-frozen-1/{train,valid,test}/`
in read-only mode and writes cleanly to `data/frozen_v1/`:
- `data/frozen_v1/<kelas>/<kondisi>/<kelas>_<kondisi>_<NN>.jpg` (RGB, 567x768)
- `data/frozen_v1/metadata.csv` (complete inventory with kelas, kondisi, sub_kondisi, sesi_foto, rf_split, orig_rf_label, EDA metrics)
- `data/frozen_v1/dataset_summary.json` (real descriptive stats for P02–P08 slides & notebooks)

Source dataset: https://universe.roboflow.com/wurwiarwin/bildererkennung-von-frozen (v1, CC BY 4.0)
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
import pandas as pd
from PIL import Image, ImageOps

ROOT_DIR = Path(__file__).resolve().parent.parent
RAW_RF_DIR = ROOT_DIR / "data" / "raw" / "bildererkennung-von-frozen-1"
OUT_DIR = ROOT_DIR / "data" / "frozen_v1"
JPEG_QUALITY = 92

CLASS_NAMES = ["anna", "christoph", "elsa", "olaf", "sven"]
CONDITIONS = ["polos", "ramai"]

# Visual audit fixes for 3 verified Roboflow annotation defects
LABEL_CORRECTIONS: dict[int, tuple[str, str]] = {
    6849: ("christoph", "Multi-label christoph+sven pada CSV Roboflow (visual hanya Christoph)"),
    7092: ("christoph", "Label Roboflow tercatat anna (visual Christoph dari belakang)"),
    7177: ("christoph", "Label Roboflow tercatat sven (visual Christoph berdiri di rak)"),
}


def classify_rf_session(img_num: int) -> tuple[str, str, str]:
    """Map IMG_<num> to verified (kondisi, sub_kondisi, sesi_foto)."""
    if 6665 <= img_num <= 6704:
        return ("ramai", "ramai_rak_terang", "S01_ramai_terang")
    if 6839 <= img_num <= 6840:
        return ("polos", "polos_redup", "S02_polos_redup")
    if 6841 <= img_num <= 6860:
        return ("ramai", "ramai_rak_redup", "S03_ramai_redup")
    if 6936 <= img_num <= 6956:
        return ("polos", "polos_lengan_putih", "S04_polos_terang")
    if 6957 <= img_num <= 6977:
        return ("polos", "polos_dinding_hangat", "S05_polos_hangat")
    if 7005 <= img_num <= 7028:
        return ("polos", "polos_lengan_terang", "S06_polos_terang")
    if 7029 <= img_num <= 7063:
        return ("polos", "polos_lampu_samping", "S07_polos_redup")
    if 7069 <= img_num <= 7110:
        return ("polos", "polos_meja_tanpa_tangan", "S08_polos_meja")
    if 7172 <= img_num <= 7193:
        return ("ramai", "ramai_sudut_miring", "S09_ramai_miring")
    raise ValueError(f"Nomor file belum terpetakan ke sesi: IMG_{img_num}")


def main() -> None:
    if not RAW_RF_DIR.exists():
        raise FileNotFoundError(f"Folder dataset Roboflow tidak ditemukan: {RAW_RF_DIR}")

    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    raw_items = []
    for sp in ["train", "valid", "test"]:
        csv_path = RAW_RF_DIR / sp / "_classes.csv"
        if not csv_path.exists():
            continue
        df_sp = pd.read_csv(csv_path)
        df_sp.columns = [c.strip() for c in df_sp.columns]
        cls_cols = [c for c in df_sp.columns if c != "filename"]
        for _, r in df_sp.iterrows():
            rf_labels = [c for c in cls_cols if int(r[c]) == 1]
            fname = str(r["filename"])
            m = re.search(r"IMG_(\d+)", fname)
            if not m:
                raise ValueError(f"Tidak dapat membaca nomor gambar dari {fname}")
            img_num = int(m.group(1))
            src_path = RAW_RF_DIR / sp / fname
            if not src_path.exists():
                raise FileNotFoundError(f"Foto tidak ditemukan: {src_path}")
            orig_rf_label = "+".join(rf_labels)
            if img_num in LABEL_CORRECTIONS:
                kelas = LABEL_CORRECTIONS[img_num][0]
            else:
                if len(rf_labels) != 1:
                    raise ValueError(f"IMG_{img_num} punya {len(rf_labels)} label tanpa aturan koreksi: {rf_labels}")
                kelas = rf_labels[0]
            if kelas not in CLASS_NAMES:
                raise ValueError(f"Kelas tak dikenal: {kelas}")
            raw_items.append(
                {
                    "img_num": img_num,
                    "orig_file": f"IMG_{img_num}.jpg",
                    "rf_filename": fname,
                    "rf_split": sp,
                    "orig_rf_label": orig_rf_label,
                    "kelas": kelas,
                    "src_path": src_path,
                }
            )

    raw_items.sort(key=lambda x: x["img_num"])
    counters: dict[tuple[str, str], int] = defaultdict(int)
    records = []
    total_bytes = 0

    for item in raw_items:
        img_num = item["img_num"]
        kelas = item["kelas"]
        kondisi, sub_kondisi, sesi_foto = classify_rf_session(img_num)

        counters[(kelas, kondisi)] += 1
        idx = counters[(kelas, kondisi)]
        rel_path = Path(kelas) / kondisi / f"{kelas}_{kondisi}_{idx:02d}.jpg"
        out_path = OUT_DIR / rel_path
        out_path.parent.mkdir(parents=True, exist_ok=True)

        with Image.open(item["src_path"]) as im:
            im_fixed = ImageOps.exif_transpose(im).convert("RGB")
            orig_w, orig_h = im_fixed.size
            im_fixed.save(out_path, format="JPEG", quality=JPEG_QUALITY, optimize=True)

        jpg_bytes = out_path.read_bytes()
        total_bytes += len(jpg_bytes)
        sha256 = hashlib.sha256(jpg_bytes).hexdigest()

        arr = np.array(Image.open(out_path).convert("RGB"))
        gray = cv2.cvtColor(arr, cv2.COLOR_RGB2GRAY)
        edges = cv2.Canny(gray, 100, 200)
        edge_density = float(np.count_nonzero(edges)) / float(edges.size)

        records.append(
            {
                "file": rel_path.as_posix(),
                "orig_file": item["orig_file"],
                "kelas": kelas,
                "kondisi": kondisi,
                "sub_kondisi": sub_kondisi,
                "sesi_foto": sesi_foto,
                "rf_split": item["rf_split"],
                "orig_rf_label": item["orig_rf_label"],
                "capture_ts": "",
                "orig_w": orig_w,
                "orig_h": orig_h,
                "w": orig_w,
                "h": orig_h,
                "file_kb": round(len(jpg_bytes) / 1024.0, 2),
                "brightness": round(float(gray.mean()), 2),
                "contrast": round(float(gray.std()), 2),
                "edge_density": round(edge_density, 4),
                "sha256": sha256,
            }
        )

    df = pd.DataFrame(records)
    meta_csv = OUT_DIR / "metadata.csv"
    df.to_csv(meta_csv, index=False)

    by_class = {k: int(v) for k, v in df["kelas"].value_counts().sort_index().items()}
    by_cond = {}
    for cond, grp in df.groupby("kondisi"):
        by_cond[cond] = {
            "count": int(len(grp)),
            "mean_brightness": round(float(grp["brightness"].mean()), 2),
            "std_brightness": round(float(grp["brightness"].std()), 2),
            "mean_contrast": round(float(grp["contrast"].mean()), 2),
            "mean_edge_density": round(float(grp["edge_density"].mean()), 4),
        }

    ct = pd.crosstab(df["kelas"], df["kondisi"])
    class_x_cond = {
        kls: {c: int(ct.loc[kls, c]) for c in CONDITIONS}
        for kls in CLASS_NAMES
    }

    summary = {
        "dataset_name": "Disney Frozen Figurine Dataset (Roboflow v1)",
        "source_url": "https://universe.roboflow.com/wurwiarwin/bildererkennung-von-frozen",
        "license": "CC BY 4.0",
        "total_images": int(len(df)),
        "classes": CLASS_NAMES,
        "conditions": CONDITIONS,
        "sessions_count": int(df["sesi_foto"].nunique()),
        "image_size_jpeg": f"{int(df['w'].median())}x{int(df['h'].median())}",
        "total_size_mb": round(total_bytes / (1024 * 1024), 2),
        "by_class": by_class,
        "by_condition": by_cond,
        "class_x_condition": class_x_cond,
        "label_corrections": {
            f"IMG_{k}": {"clean_label": v[0], "reason": v[1]}
            for k, v in LABEL_CORRECTIONS.items()
        },
    }
    summary_json = OUT_DIR / "dataset_summary.json"
    summary_json.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    for rel in df["file"]:
        fp = OUT_DIR / rel
        with Image.open(fp) as im:
            im.verify()

    print(f"✅ Dataset Frozen v1 (Roboflow) siap di: {OUT_DIR}")
    print(f"   Total foto valid : {len(df)} JPEG ({summary['total_size_mb']:.2f} MB)")
    print(f"   Resolusi JPEG    : {summary['image_size_jpeg']}")
    print(f"   Per kelas        : {by_class}")
    print(f"   Polos vs Ramai   : {by_cond}")
    print(f"   Per kelas x kond : {class_x_cond}")
    print(f"   Total sesi       : {summary['sessions_count']}")


if __name__ == "__main__":
    main()
