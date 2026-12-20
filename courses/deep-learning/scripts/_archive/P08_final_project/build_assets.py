"""Build deterministic visual assets & `p08_data.json` for P08 Final Project slides
directly from real execution outputs of `final-code-project.ipynb`.
"""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

import pandas as pd
from PIL import Image

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.registry import get_session  # noqa: E402
from build_visuals_and_videos import build_all_visuals_and_videos  # noqa: E402

SESSION = get_session("P08")
MAT_DIR = SESSION.material_dir
WORK_DIR = MAT_DIR / "workspace"
DEPLOY_DIR = WORK_DIR / "p08-final-deployment"
FIGS_IN = DEPLOY_DIR / "figures"
GC_IN = DEPLOY_DIR / "gradcam_40"
ASSETS_OUT = SESSION.assets_dir

P07_MAT_DIR = get_session("P07").material_dir
P07_ASSETS = P07_MAT_DIR / "assets" / "P07"


def _save_thumb(src: Path, dst: Path, size: tuple[int, int] = (260, 260)) -> None:
    with Image.open(src) as im:
        im.convert("RGB").resize(size, Image.Resampling.LANCZOS).save(dst, quality=88)


def main() -> None:
    if not (DEPLOY_DIR / "deployment_manifest.json").exists():
        raise SystemExit(
            f"Output nyata P08 belum ditemukan di {DEPLOY_DIR}!\n"
            f"Jalankan final-code-project.ipynb terlebih dahulu."
        )

    ASSETS_OUT.mkdir(parents=True, exist_ok=True)

    manifest = json.loads((DEPLOY_DIR / "deployment_manifest.json").read_text(encoding="utf-8"))
    bench = json.loads((DEPLOY_DIR / "06_deployment_benchmark.json").read_text(encoding="utf-8"))
    model_card = json.loads((DEPLOY_DIR / "model_card.json").read_text(encoding="utf-8"))
    df_err = pd.read_csv(DEPLOY_DIR / "05_error_analysis.csv")
    df_att = pd.read_csv(DEPLOY_DIR / "05_gradcam_attention.csv")
    df_rmap = pd.read_csv(DEPLOY_DIR / "06_report_artifact_map.csv")

    data_dir_candidates = [
        WORK_DIR / "input_dataset" / "dataset-final",
        get_session("P06").material_dir / "workspace" / "dataset-final",
    ]
    data_dir = next((p for p in data_dir_candidates if (p / "test").exists()), None)
    assert data_dir is not None, "Folder dataset-final/test tidak ditemukan!"

    # 1. Salin seluruh grafik utama hasil eksekusi notebook
    fig_names = [
        "05_error_gallery.png",
        "05_error_taxonomy.png",
        "05_gradcam_anatomy.png",
        "05_gradcam_attention_summary.png",
        "05_gradcam_matrix_2x2.png",
        "05_gradcam_blindspot.png",
        "06_threshold_tradeoff.png",
        "06_demo_inference_card.png",
    ]
    for fn in fig_names:
        shutil.copy2(FIGS_IN / fn, ASSETS_OUT / fn)

    # 2. Thumbnail 5 karakter untuk Cover
    classes = list(manifest["classes"])
    for c in classes:
        src_th = P07_ASSETS / f"thumb_{c}.jpg"
        if src_th.exists():
            shutil.copy2(src_th, ASSETS_OUT / f"thumb_{c}.jpg")

    # 3. 4 Kuadran Grad-CAM Interaktif (Widget #1 di S18): foto asli + overlay Grad-CAM nyata
    quad_defs = [
        ("ok_polos", "Benar · Polos", True, "polos", "Model fokus ke figurin pada latar bersih dan berhasil menebak tepat."),
        ("ok_ramai", "Benar · Ramai", True, "ramai", "Meski latar ramai, fitur warna & siluet dominan masih tertangkap tepat."),
        ("err_polos", "Salah · Polos", False, "polos", "Pada latar polos, rata-rata GAP masih mudah menarik karakter blind spot ke kelas dominan."),
        ("err_ramai", "Salah · Ramai", False, "ramai", "Overconfident Error di latar ramai: garis rak & cahaya redup ikut memicu aktivasi kelas keliru."),
    ]
    quad_items = []
    for qkey, qlabel, is_ok, kond, note_txt in quad_defs:
        sub = df_att[(df_att["correct"] == is_ok) & (df_att["kondisi"] == kond)].sort_values("confidence", ascending=False)
        row = sub.iloc[0] if len(sub) else df_att.iloc[0]
        orig_dst = ASSETS_OUT / f"quad_{qkey}_orig.jpg"
        gc_dst = ASSETS_OUT / f"quad_{qkey}_gc.jpg"
        _save_thumb(data_dir / row["file_path"], orig_dst, (320, 320))
        _save_thumb(GC_IN / row["gradcam_file"], gc_dst, (320, 320))
        quad_items.append({
            "key": qkey,
            "label": qlabel,
            "correct": bool(row["correct"]),
            "kondisi": str(row["kondisi"]),
            "filename": str(row["filename"]),
            "true_label": str(row["true_class"]).title(),
            "pred_label": str(row["pred_class"]).title(),
            "confidence": round(float(row["confidence"]), 1),
            "center_energy_pct": round(float(row["center_energy_pct"]), 1),
            "border_energy_pct": round(float(row["border_energy_pct"]), 1),
            "peak_in_center": bool(row["peak_in_center"]),
            "orig_img": f"assets/P08/{orig_dst.name}",
            "gc_img": f"assets/P08/{gc_dst.name}",
            "note": note_txt,
        })

    # Cover sample Grad-CAM
    shutil.copy2(ASSETS_OUT / "quad_ok_ramai_orig.jpg", ASSETS_OUT / "cover_orig.jpg")
    shutil.copy2(ASSETS_OUT / "quad_ok_ramai_gc.jpg", ASSETS_OUT / "cover_gc.jpg")

    # 4. Top-5 Overconfident Errors untuk S08 (plus real orig & Grad-CAM thumb paths)
    overconf_df = df_err[df_err["overconfident_error"] == True].sort_values("confidence", ascending=False)
    top_overconf = []
    for idx_oc, (_, r) in enumerate(overconf_df.head(5).iterrows()):
        top_overconf.append({
            "filename": str(r["filename"]),
            "kondisi": str(r["kondisi"]),
            "true_label": str(r["true_class"]).title(),
            "pred_label": str(r["pred_class"]).title(),
            "confidence": round(float(r["confidence"]), 1),
            "true_prob": round(float(r["true_class_prob"]), 1),
            "top2_label": str(r["top2_class"]).title(),
            "top2_prob": round(float(r["top2_prob"]), 1),
            "category": str(r["error_category"]),
            "orig_thumb": f"assets/P08/oc_{idx_oc}_orig.jpg",
            "gc_thumb": f"assets/P08/oc_{idx_oc}_gc.jpg",
        })

    # 5. Bangun seluruh visualisasi nyata, ilustrasi crop, & 3 video .webm (+ poster PNG)
    extra_visual_meta = build_all_visuals_and_videos(
        assets_out=ASSETS_OUT,
        deploy_dir=DEPLOY_DIR,
        data_dir=data_dir,
        df_err=df_err,
        df_att=df_att,
        bench=bench,
        classes=classes,
    )

    zip_path = WORK_DIR / "p08-final-deployment.zip"
    zip_mb = round(zip_path.stat().st_size / (1024 * 1024), 2) if zip_path.exists() else 0.0

    # Per-condition attention summary
    ok_center_e = round(float(df_att[df_att["correct"]]["center_energy_pct"].mean()), 1)
    err_center_e = round(float(df_att[~df_att["correct"]]["center_energy_pct"].mean()), 1)
    ok_peak_c = round(float(df_att[df_att["correct"]]["peak_in_center"].mean() * 100), 1)
    err_peak_c = round(float(df_att[~df_att["correct"]]["peak_in_center"].mean() * 100), 1)

    p08_data = {
        "session_id": "P08",
        "material_folder": SESSION.folder_name,
        "model_name": manifest["model_name"],
        "model_size_mb": manifest["model_size_mb"],
        "params": manifest["params"],
        "classes": classes,
        "class_labels": [c.title() for c in classes],
        "img_size": bench["img_size"],
        "test_summary": model_card["test_summary"],
        "error_summary": manifest["error_and_gradcam_summary"],
        "attention_extra": {
            "ok_center_energy_pct": ok_center_e,
            "err_center_energy_pct": err_center_e,
            "ok_peak_in_center_pct": ok_peak_c,
            "err_peak_in_center_pct": err_peak_c,
        },
        "top_overconfident": top_overconf,
        "gradcam_quadrants": quad_items,
        "benchmark": bench,
        "guardrail": manifest["guardrail_policy"],
        "input_contract": manifest["input_contract"],
        "report_map": df_rmap.to_dict(orient="records"),
        "deploy_zip_mb": zip_mb,
        "extra_visuals": extra_visual_meta,
    }

    (ASSETS_OUT / "p08_data.json").write_text(json.dumps(p08_data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Aset P08 & p08_data.json berhasil dibangun di {ASSETS_OUT}")


if __name__ == "__main__":
    main()
