"""Prepare final Disney Frozen Figurine Dataset from `Frozen final -20261209T045057Z-1-001.zip`.

- Preserves existing verified labels/sessions from Roboflow v1 (179 overlapping IMG_*).
- Applies verified visual audit labels + session grouping for all 164 new valid figurine photos
  (quarantining `IMG_7030.HEIC` which is an empty wall photo with no figurine).
- Backs up previous `data/frozen_v1/` (199 images) to `data/backup/frozen_v1_rf199/` once.
- Writes clean EXIF-corrected 567x768 JPEGs, `metadata.csv`, and `dataset_summary.json` to `data/frozen_v1/`.
"""

from __future__ import annotations

import hashlib
import io
import json
import re
import shutil
import zipfile
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
import pandas as pd
import pillow_heif
from PIL import Image, ImageOps

pillow_heif.register_heif_opener()

COURSE_DIR = Path(__file__).resolve().parent.parent
ROOT_DIR = COURSE_DIR.parent.parent
ZIP_CANDIDATES = [
    COURSE_DIR / "data" / "raw" / "Frozen final -20261209T045057Z-1-001.zip",
    COURSE_DIR / "data" / "Frozen final -20261209T045057Z-1-001.zip",
    ROOT_DIR / "Frozen final -20261209T045057Z-1-001.zip",
]
OUT_DIR = COURSE_DIR / "data" / "frozen_v1"
BACKUP_DIR = COURSE_DIR / "data" / "backup" / "frozen_v1_rf199"
TARGET_SIZE = (567, 768)
JPEG_QUALITY = 92

CLASS_NAMES = ["anna", "christoph", "elsa", "olaf", "sven"]
CONDITIONS = ["polos", "ramai"]

# Quarantined invalid capture (empty wall, no character)
EXCLUDED_NUMS = {
    7030: "Foto dinding kosong tanpa karakter figurin",
}


def _build_new_label_map() -> dict[int, tuple[str, str, str, str]]:
    """Explicit verified map for all 164 new valid HEIC captures -> (kelas, kondisi, sub_kondisi, sesi_foto)."""
    m: dict[int, tuple[str, str, str, str]] = {}

    def _add(rng, cls, cond, sub, ses):
        for n in rng:
            m[n] = (cls, cond, sub, ses)

    # S10_polos_dinding_terang (IMG_6797..6818)
    _add(range(6797, 6803), "elsa", "polos", "polos_tangan_dinding", "S10_polos_dinding_terang")
    _add(range(6803, 6807), "anna", "polos", "polos_tangan_dinding", "S10_polos_dinding_terang")
    _add(range(6807, 6811), "christoph", "polos", "polos_tangan_dinding", "S10_polos_dinding_terang")
    _add(range(6811, 6815), "sven", "polos", "polos_tangan_dinding", "S10_polos_dinding_terang")
    _add(range(6815, 6819), "olaf", "polos", "polos_tangan_dinding", "S10_polos_dinding_terang")

    # S02_polos_redup (IMG_6819..6840; 6839 already known)
    _add([6819, 6820, 6823, 6824], "elsa", "polos", "polos_redup", "S02_polos_redup")
    _add(range(6825, 6829), "christoph", "polos", "polos_redup", "S02_polos_redup")
    _add(range(6829, 6833), "sven", "polos", "polos_redup", "S02_polos_redup")
    _add(range(6833, 6837), "anna", "polos", "polos_redup", "S02_polos_redup")
    _add([6837, 6838, 6840], "olaf", "polos", "polos_redup", "S02_polos_redup")

    # S03_ramai_redup extra
    _add([6859], "sven", "ramai", "ramai_rak_redup", "S03_ramai_redup")

    # S11_polos_terang (IMG_6861..6880)
    _add(range(6861, 6865), "anna", "polos", "polos_dinding_terang2", "S11_polos_terang")
    _add(range(6865, 6869), "elsa", "polos", "polos_dinding_terang2", "S11_polos_terang")
    _add(range(6869, 6873), "christoph", "polos", "polos_dinding_terang2", "S11_polos_terang")
    _add(range(6873, 6877), "sven", "polos", "polos_dinding_terang2", "S11_polos_terang")
    _add(range(6877, 6881), "olaf", "polos", "polos_dinding_terang2", "S11_polos_terang")

    # S12_polos_redup (IMG_6881..6901)
    _add(range(6881, 6885), "olaf", "polos", "polos_dinding_redup2", "S12_polos_redup")
    _add(range(6885, 6889), "sven", "polos", "polos_dinding_redup2", "S12_polos_redup")
    _add([6889, 6890, 6891, 6893], "elsa", "polos", "polos_dinding_redup2", "S12_polos_redup")
    _add(range(6894, 6898), "christoph", "polos", "polos_dinding_redup2", "S12_polos_redup")
    _add(range(6898, 6902), "anna", "polos", "polos_dinding_redup2", "S12_polos_redup")

    # S05_polos_hangat extra
    _add([6978], "anna", "polos", "polos_dinding_hangat", "S05_polos_hangat")

    # S06_polos_terang extras (IMG_6987..7004)
    _add(range(6987, 6991), "elsa", "polos", "polos_lengan_terang", "S06_polos_terang")
    _add(range(6991, 6995), "anna", "polos", "polos_lengan_terang", "S06_polos_terang")
    _add(range(6995, 6999), "olaf", "polos", "polos_lengan_terang", "S06_polos_terang")
    _add([6999, 7001, 7002, 7003], "sven", "polos", "polos_lengan_terang", "S06_polos_terang")
    _add([7004], "christoph", "polos", "polos_lengan_terang", "S06_polos_terang")

    # S07_polos_redup extras
    _add([7031], "olaf", "polos", "polos_lampu_samping", "S07_polos_redup")
    _add([7064], "sven", "polos", "polos_lampu_samping", "S07_polos_redup")
    _add(range(7065, 7069), "olaf", "polos", "polos_lampu_samping", "S07_polos_redup")

    # S14_ramai_scanner (IMG_7199..7228)
    _add(range(7199, 7204), "sven", "ramai", "ramai_kasir_scanner", "S14_ramai_scanner")
    _add(range(7204, 7209), "olaf", "ramai", "ramai_kasir_scanner", "S14_ramai_scanner")
    _add(range(7209, 7216), "anna", "ramai", "ramai_kasir_scanner", "S14_ramai_scanner")
    _add(range(7216, 7221), "christoph", "ramai", "ramai_kasir_scanner", "S14_ramai_scanner")
    _add(range(7221, 7229), "elsa", "ramai", "ramai_kasir_scanner", "S14_ramai_scanner")

    # S15_ramai_scanner_gelap (IMG_7229..7256)
    _add(range(7229, 7235), "christoph", "ramai", "ramai_kasir_scanner_gelap", "S15_ramai_scanner_gelap")
    _add(range(7235, 7240), "anna", "ramai", "ramai_kasir_scanner_gelap", "S15_ramai_scanner_gelap")
    _add(range(7240, 7245), "sven", "ramai", "ramai_kasir_scanner_gelap", "S15_ramai_scanner_gelap")
    _add(range(7245, 7249), "olaf", "ramai", "ramai_kasir_scanner_gelap", "S15_ramai_scanner_gelap")
    _add(range(7249, 7257), "elsa", "ramai", "ramai_kasir_scanner_gelap", "S15_ramai_scanner_gelap")

    return m


def main() -> None:
    zip_path = next((p for p in ZIP_CANDIDATES if p.exists()), None)
    if zip_path is None:
        raise FileNotFoundError(f"Arsip zip final tidak ditemukan di: {ZIP_CANDIDATES}")

    # Load previous metadata (or backup if already moved)
    prev_meta_path = BACKUP_DIR / "metadata.csv" if BACKUP_DIR.exists() else (OUT_DIR / "metadata.csv")
    df_prev = pd.read_csv(prev_meta_path)
    prev_map = {int(re.search(r"(\d+)", str(r["orig_file"])).group(1)): r.to_dict() for _, r in df_prev.iterrows()}
    new_map = _build_new_label_map()

    # Back up existing 199-photo frozen_v1 once before replacing
    if OUT_DIR.exists() and not BACKUP_DIR.exists():
        BACKUP_DIR.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(OUT_DIR, BACKUP_DIR)
        print(f"Backup dataset lama disimpan ke: {BACKUP_DIR}")

    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    z = zipfile.ZipFile(zip_path)
    entries = []
    for name in z.namelist():
        if name.endswith("/"):
            continue
        stem = Path(name).stem
        num = int(re.search(r"(\d+)", stem).group(1))
        if num in EXCLUDED_NUMS:
            continue
        if num in prev_map:
            r = prev_map[num]
            kelas, kondisi, sub_kondisi, sesi_foto = r["kelas"], r["kondisi"], r["sub_kondisi"], r["sesi_foto"]
            source_tag = "roboflow_v1+final"
        elif num in new_map:
            kelas, kondisi, sub_kondisi, sesi_foto = new_map[num]
            source_tag = "frozen_final_heic"
        else:
            raise KeyError(f"IMG_{num} belum memiliki pemetaan label/sesi!")
        entries.append((num, name, stem, kelas, kondisi, sub_kondisi, sesi_foto, source_tag))

    entries.sort(key=lambda x: x[0])
    counters: dict[tuple[str, str], int] = defaultdict(int)
    seen_hashes: set[str] = set()
    records = []
    total_bytes = 0

    for num, zname, stem, kelas, kondisi, sub_kondisi, sesi_foto, source_tag in entries:
        counters[(kelas, kondisi)] += 1
        idx = counters[(kelas, kondisi)]
        rel_path = Path(kelas) / kondisi / f"{kelas}_{kondisi}_{idx:02d}.jpg"
        out_path = OUT_DIR / rel_path
        out_path.parent.mkdir(parents=True, exist_ok=True)

        raw_bytes = z.read(zname)
        with Image.open(io.BytesIO(raw_bytes)) as im:
            exif = im.getexif()
            capture_ts = str(exif.get(36867) or exif.get(306) or "")
            im_fixed = ImageOps.exif_transpose(im).convert("RGB")
            orig_w, orig_h = im_fixed.size
            im_resized = im_fixed.resize(TARGET_SIZE, Image.Resampling.LANCZOS)
            im_resized.save(out_path, format="JPEG", quality=JPEG_QUALITY, optimize=True)

        jpg_bytes = out_path.read_bytes()
        total_bytes += len(jpg_bytes)
        sha256 = hashlib.sha256(jpg_bytes).hexdigest()
        if sha256 in seen_hashes:
            raise ValueError(f"Duplikat SHA-256 terdeteksi pada {stem}!")
        seen_hashes.add(sha256)

        arr = np.array(Image.open(out_path).convert("RGB"))
        gray = cv2.cvtColor(arr, cv2.COLOR_RGB2GRAY)
        edges = cv2.Canny(gray, 100, 200)
        edge_density = float(np.count_nonzero(edges)) / float(edges.size)

        records.append(
            {
                "file": rel_path.as_posix(),
                "orig_file": f"{stem}.HEIC",
                "kelas": kelas,
                "kondisi": kondisi,
                "sub_kondisi": sub_kondisi,
                "sesi_foto": sesi_foto,
                "source_tag": source_tag,
                "capture_ts": capture_ts,
                "orig_w": orig_w,
                "orig_h": orig_h,
                "w": TARGET_SIZE[0],
                "h": TARGET_SIZE[1],
                "file_kb": round(len(jpg_bytes) / 1024.0, 2),
                "brightness": round(float(gray.mean()), 2),
                "contrast": round(float(gray.std()), 2),
                "edge_density": round(edge_density, 4),
                "sha256": sha256,
            }
        )

    df = pd.DataFrame(records)
    df.to_csv(OUT_DIR / "metadata.csv", index=False)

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
    class_x_cond = {kls: {c: int(ct.loc[kls, c]) for c in CONDITIONS} for kls in CLASS_NAMES}

    summary = {
        "dataset_name": "Disney Frozen Figurine Dataset (Frozen Final)",
        "total_images": int(len(df)),
        "excluded_raw_count": len(EXCLUDED_NUMS),
        "excluded_files": {f"IMG_{k}.HEIC": v for k, v in EXCLUDED_NUMS.items()},
        "classes": CLASS_NAMES,
        "conditions": CONDITIONS,
        "sessions_count": int(df["sesi_foto"].nunique()),
        "image_size_jpeg": f"{TARGET_SIZE[0]}x{TARGET_SIZE[1]}",
        "total_size_mb": round(total_bytes / (1024 * 1024), 2),
        "by_class": by_class,
        "by_condition": by_cond,
        "class_x_condition": class_x_cond,
    }
    (OUT_DIR / "dataset_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    for rel in df["file"]:
        with Image.open(OUT_DIR / rel) as im:
            im.verify()

    print(f"✅ Dataset Frozen Final siap di: {OUT_DIR}")
    print(f"   Total foto valid : {len(df)} JPEG ({summary['total_size_mb']:.2f} MB) | Excluded: {len(EXCLUDED_NUMS)}")
    print(f"   Per kelas        : {by_class}")
    print(f"   Polos vs Ramai   : {by_cond}")
    print(f"   Per kelas x kond : {class_x_cond}")
    print(f"   Total sesi       : {summary['sessions_count']} ({sorted(df['sesi_foto'].unique())})")


if __name__ == "__main__":
    main()
