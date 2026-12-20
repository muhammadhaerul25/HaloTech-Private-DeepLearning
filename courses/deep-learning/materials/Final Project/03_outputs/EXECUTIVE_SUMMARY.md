# FrozenVision — Master Executive Summary (CRISP-DM Fase 1–6)

## Ringkasan Metrik Nyata End-to-End (`SEED=42` · 100% Pure CNN)

| Checkpoint | Fase CRISP-DM | Hasil Kunci Terverifikasi |
|---|---|---|
| **CP1 · Data Preparation** | Fase 1–3 | `343` foto bersih (`512x512` Letterbox) · Split `Train 240 / Val 63 / Test 40` · `0` sesi bocor · `0` hash bocor |
| **CP2 · Model Selection** | Fase 4A | Pemenang: **`C2`** (CNN Sedang (4 Blok · GAP)) · `98,085` params · Val Acc `41.3%` · Val Macro-F1 `41.8%` |
| **CP3 · Model Training** | Fase 4B | Run terpilih: **`Run A · Tanpa Augmentasi`** (`Ep*=32`) · Val Acc `54.0%` · Val Macro-F1 `49.5%` · `model_final.keras` (`1.19 MB`, reload `0.00%` selisih) |
| **CP4 · Model Evaluation** | Fase 5A | One-Shot Test Set (`40` foto): Acc **`37.5%`** (CI 95% `[25.0%, 52.5%]`) · Macro-F1 **`30.9%`** · Polos `50.0%` vs Ramai `25.0%` (Gap `+25.0 pp`) |
| **CP5 · Error & Grad-CAM** | Fase 5B | `25` error (`5` overconfident `>=50%`) · Energi Grad-CAM tengah: Polos `51.1%` vs Ramai `45.6%` · Puncak di area tepi: `35.0%` *(indikasi kasar, bukan bukti kausal)* |
| **CP6 · Model Deployment** | Fase 6 | Anti-Skew **`10/10`** (`max diff 1.05%`) · Latensi `36.1 ms` (polos) / `111.0 ms` (Grad-CAM) · Web App 4-Tab × 4 Bahasa (`184` kunci) · `FrozenVision.zip` (`2.81 MB`) |

## Paket Output Utama (`03_outputs/`)
1. `FrozenVision_dataset.zip` — Dataset bersih `512x512` siap training (`CP1`).
2. `FrozenVision_model_results.zip` — Model `model_final.keras` + seluruh artefak modeling & evaluasi (`CP4`).
3. `FrozenVision.zip` — Paket aplikasi web 4-Tab + 4 Bahasa (ID/EN/DE/FR) siap deploy ke Streamlit Community Cloud (Python 3.11) & Hugging Face Spaces (Docker SDK).
