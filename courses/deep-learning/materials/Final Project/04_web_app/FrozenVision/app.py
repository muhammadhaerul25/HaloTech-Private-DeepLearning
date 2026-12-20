"""FrozenVision — 4-Tab Multi-Language Web & Dashboard (ID / EN / DE).

100% Pure CNN Character Classification & Model Lifecycle Dashboard.
Tabs:
  1. Homepage (Live Character Prediction: Upload / Camera / 1-Click Sample + Grad-CAM)
  2. Train (Training Info, Epoch Loss/Accuracy Curves, LR Schedule, Class Weights)
  3. Validation (Train vs Val Curves, EarlyStopping Diagnosis, 5-Candidate Selection C1–C5)
  4. Test (Overall Metrics, Confusion Matrix, Guardrail Simulator + Interactive 40-Photo Test Explorer & Output Analysis)
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from PIL import Image

from i18n import LANGUAGES, t, t_list
from inference_utils import (
    compute_threshold_stats,
    load_artifacts,
    predict_with_guardrail,
)

# ---------------------------------------------------------------------------
# 1. PATHS & PAGE CONFIG
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "model_final.keras"
ART_DIR = BASE_DIR / "artifacts"
SAMPLES_DIR = BASE_DIR / "sample_images"
TEST_IMG_DIR = BASE_DIR / "test_images"

st.set_page_config(
    page_title="FrozenVision — AI Dashboard (ID / EN / DE)",
    page_icon="❄️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      .top-bar {
        height: 5px;
        border-radius: 999px;
        background: linear-gradient(90deg, #4285F4 0% 25%, #EA4335 25% 50%, #FBBC04 50% 75%, #34A853 75% 100%);
        margin-bottom: 14px;
      }
      .hero-card {
        background: #FFFFFF;
        border: 1.5px solid #DADCE0;
        border-radius: 14px;
        padding: 15px 20px;
        margin-bottom: 14px;
      }
      .hero-badge {
        display: inline-block;
        background: #E6F4EA;
        color: #137333;
        font-size: 11.5px;
        font-weight: 700;
        padding: 3px 10px;
        border-radius: 999px;
        border: 1px solid #A8DAB5;
        margin-bottom: 6px;
      }
      .status-ok {
        background: #E6F4EA;
        border: 1.5px solid #34A853;
        border-radius: 12px;
        padding: 13px 16px;
        color: #137333;
      }
      .status-warn {
        background: #FEF7E0;
        border: 1.5px solid #FBBC04;
        border-radius: 12px;
        padding: 13px 16px;
        color: #8A5A00;
      }
      .status-err {
        background: #FCE8E6;
        border: 1.5px solid #EA4335;
        border-radius: 12px;
        padding: 12px 15px;
        color: #C5221F;
      }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# 2. CACHED LOADERS (ANTI-OOM FOR STREAMLIT CLOUD)
# ---------------------------------------------------------------------------
@st.cache_resource(show_spinner="Loading FrozenVision CNN model...")
def get_model_bundle():
    return load_artifacts(MODEL_PATH, ART_DIR / "model_card.json")


@st.cache_data(show_spinner=False)
def load_all_artifacts() -> dict:
    def _j(name: str):
        p = ART_DIR / name
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}

    def _c(name: str):
        p = ART_DIR / name
        return pd.read_csv(p) if p.exists() else pd.DataFrame()

    return {
        "baseline": _j("01_baseline_majority.json"),
        "selection_df": _c("02_model_selection.csv"),
        "train_cmp": _j("03_training_comparison.json"),
        "hist_a": _c("03_training_history_runA.csv"),
        "hist_b": _c("03_training_history_runB.csv"),
        "eval_report": _j("04_eval_report.json"),
        "test_preds": _c("04_test_predictions.csv"),
    }


model, model_card, grad_model = get_model_bundle()
data = load_all_artifacts()
CLASS_NAMES: list[str] = list(model_card.get("classes", ["anna", "christoph", "elsa", "olaf", "sven"]))


# ---------------------------------------------------------------------------
# 3. SIDEBAR: LANGUAGE SWITCHER (ID / EN / DE) + GLOBAL CONTROLS
# ---------------------------------------------------------------------------
with st.sidebar:
    lang = st.selectbox(
        t("id", "lang_label"),
        options=list(LANGUAGES.keys()),
        format_func=lambda k: LANGUAGES[k],
        index=0,
    )
    st.divider()
    st.markdown(f"### {t(lang, 'sidebar_title')}")
    st.caption(
        t(
            lang,
            "sidebar_model",
            model="FrozenVision-CNN-v1",
            size=model_card.get("model_size_mb", 1.19),
            params=int(model_card.get("selected_candidate", {}).get("params", 98085)),
        )
    )
    st.divider()

    threshold_pct = st.slider(
        t(lang, "thr_label"),
        min_value=30,
        max_value=85,
        value=50,
        step=5,
        help=t(lang, "thr_help"),
    )
    show_gradcam = st.toggle(t(lang, "toggle_gradcam"), value=True)
    show_letterbox = st.toggle(t(lang, "toggle_letterbox"), value=False)

    st.divider()
    st.warning(
        t(lang, "closed_set_warn", classes=", ".join(c.title() for c in CLASS_NAMES))
    )


# ---------------------------------------------------------------------------
# 4. MATPLOTLIB CHART HELPERS (FULLY LOCALIZED)
# ---------------------------------------------------------------------------
def plot_softmax_bars(probs_dict: dict[str, float], thr_pct: float, lang_code: str, true_label: str | None = None):
    labels = list(probs_dict.keys())
    vals = [probs_dict[k] for k in labels]
    order = np.argsort(vals)
    labels_s = [labels[i] for i in order]
    vals_s = [vals[i] for i in order]

    colors = []
    for lbl, v in zip(labels_s, vals_s):
        if true_label and lbl.lower() == true_label.lower():
            colors.append("#34A853")
        elif v >= thr_pct:
            colors.append("#4285F4")
        else:
            colors.append("#9AA0A6" if true_label else "#4285F4")

    fig, ax = plt.subplots(figsize=(5.4, 2.75), dpi=130)
    bars = ax.barh(labels_s, vals_s, color=colors, height=0.58, edgecolor="#202124", linewidth=0.5)
    ax.axvline(thr_pct, color="#EA4335", linestyle="--", linewidth=1.4, label=t(lang_code, "chart_thr_legend", thr=thr_pct))
    ax.set_xlim(0, 106)
    ax.set_xlabel(t(lang_code, "chart_prob_xlabel"), fontsize=9, color="#5F6368")
    ax.set_title(t(lang_code, "chart_prob_title"), fontsize=10, fontweight="bold", color="#202124", pad=8)
    for b, v in zip(bars, vals_s):
        ax.text(v + 1.5, b.get_y() + b.get_height() / 2, f"{v:.1f}%", va="center", fontsize=8.5, fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="lower right", fontsize=8, frameon=True)
    fig.tight_layout()
    return fig


def plot_train_curves(df_a: pd.DataFrame, df_b: pd.DataFrame, mode: str, best_a: int, best_b: int, lang_code: str):
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 3.6), dpi=130)
    ep_a = df_a["epoch"] + 1 if not df_a.empty else []
    ep_b = df_b["epoch"] + 1 if not df_b.empty else []

    if mode in ("a", "both") and not df_a.empty:
        axes[0].plot(ep_a, df_a["loss"], color="#4285F4", lw=2.2, label="Run A (Train Loss)")
        axes[1].plot(ep_a, df_a["accuracy"] * 100.0, color="#34A853", lw=2.2, label="Run A (Train Acc)")
        axes[0].axvline(best_a, color="#4285F4", ls="--", lw=1.3, label=t(lang_code, "best_ep_lbl", ep=best_a))
        axes[1].axvline(best_a, color="#34A853", ls="--", lw=1.3, label=t(lang_code, "best_ep_lbl", ep=best_a))
    if mode in ("b", "both") and not df_b.empty:
        axes[0].plot(ep_b, df_b["loss"], color="#EA4335", lw=2.0, ls="-.", label="Run B (Train Loss)")
        axes[1].plot(ep_b, df_b["accuracy"] * 100.0, color="#FBBC04", lw=2.0, ls="-.", label="Run B (Train Acc)")
        if mode == "b":
            axes[0].axvline(best_b, color="#EA4335", ls="--", lw=1.3, label=t(lang_code, "best_ep_lbl", ep=best_b))
            axes[1].axvline(best_b, color="#FBBC04", ls="--", lw=1.3, label=t(lang_code, "best_ep_lbl", ep=best_b))

    axes[0].set_title(t(lang_code, "train_chart_loss"), fontsize=10, fontweight="bold")
    axes[0].set_xlabel(t(lang_code, "axis_epoch"), fontsize=9)
    axes[0].set_ylabel(t(lang_code, "axis_loss"), fontsize=9)
    axes[1].set_title(t(lang_code, "train_chart_acc"), fontsize=10, fontweight="bold")
    axes[1].set_xlabel(t(lang_code, "axis_epoch"), fontsize=9)
    axes[1].set_ylabel(t(lang_code, "axis_acc"), fontsize=9)
    axes[1].set_ylim(0, 85)
    for ax in axes:
        ax.grid(alpha=0.25, ls=":")
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(fontsize=8)
    fig.tight_layout()
    return fig


def plot_lr_schedule(df_a: pd.DataFrame, lang_code: str):
    fig, ax = plt.subplots(figsize=(5.4, 2.8), dpi=130)
    if not df_a.empty and "learning_rate" in df_a.columns:
        ax.step(df_a["epoch"] + 1, df_a["learning_rate"], where="post", color="#EA4335", lw=2.2)
    ax.set_title(t(lang_code, "train_chart_lr"), fontsize=9.8, fontweight="bold")
    ax.set_xlabel(t(lang_code, "axis_epoch"), fontsize=8.8)
    ax.set_ylabel(t(lang_code, "axis_lr"), fontsize=8.8)
    ax.grid(alpha=0.25, ls=":")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


def plot_train_vs_val(df_hist: pd.DataFrame, run_label: str, best_ep: int, lang_code: str):
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 3.6), dpi=130)
    ep = df_hist["epoch"] + 1
    axes[0].plot(ep, df_hist["loss"], color="#4285F4", lw=2.0, label="Train Loss")
    axes[0].plot(ep, df_hist["val_loss"], color="#EA4335", lw=2.3, label="Val Loss")
    axes[0].axvline(best_ep, color="#34A853", ls="--", lw=1.5, label=t(lang_code, "best_ep_lbl", ep=best_ep))
    axes[0].set_title(t(lang_code, "val_loss_title", run=run_label), fontsize=9.8, fontweight="bold")
    axes[0].set_xlabel(t(lang_code, "axis_epoch"), fontsize=9)
    axes[0].set_ylabel(t(lang_code, "axis_loss"), fontsize=9)

    axes[1].plot(ep, df_hist["accuracy"] * 100.0, color="#4285F4", lw=2.0, label="Train Acc")
    axes[1].plot(ep, df_hist["val_accuracy"] * 100.0, color="#34A853", lw=2.3, label="Val Acc")
    axes[1].axvline(best_ep, color="#34A853", ls="--", lw=1.5, label=t(lang_code, "best_ep_lbl", ep=best_ep))
    axes[1].set_title(t(lang_code, "val_acc_title", run=run_label), fontsize=9.8, fontweight="bold")
    axes[1].set_xlabel(t(lang_code, "axis_epoch"), fontsize=9)
    axes[1].set_ylabel(t(lang_code, "axis_acc"), fontsize=9)
    axes[1].set_ylim(0, 75)
    for ax in axes:
        ax.grid(alpha=0.25, ls=":")
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(fontsize=8)
    fig.tight_layout()
    return fig


def plot_model_selection(df_sel: pd.DataFrame, lang_code: str):
    fig, ax = plt.subplots(figsize=(6.4, 3.3), dpi=130)
    codes = df_sel["code"].tolist()
    vals = df_sel["val_macro_f1"].tolist()
    colors = ["#34A853" if bool(s) else "#4285F4" for s in df_sel["selected"]]
    bars = ax.bar(codes, vals, color=colors, width=0.55, edgecolor="#202124", linewidth=0.6)
    ax.set_ylim(0, 55)
    ax.set_ylabel("Val Macro-F1 (%)", fontsize=9)
    ax.set_title(t(lang_code, "val_sel_chart"), fontsize=9.8, fontweight="bold", pad=8)
    for b, v, sel in zip(bars, vals, df_sel["selected"]):
        lbl = f"{v:.1f}% ★" if bool(sel) else f"{v:.1f}%"
        ax.text(b.get_x() + b.get_width() / 2, v + 1.3, lbl, ha="center", fontsize=8.5, fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=0.25, ls=":")
    fig.tight_layout()
    return fig


def plot_threshold_tradeoff(df: pd.DataFrame, active_thr_pct: float, lang_code: str):
    thrs = list(range(30, 85, 5))
    covs, accs = [], []
    for tv in thrs:
        s = compute_threshold_stats(df, tv / 100.0)
        covs.append(s["coverage_pct"])
        accs.append(s["answered_acc_pct"])

    fig, ax = plt.subplots(figsize=(6.6, 3.1), dpi=130)
    ax.plot(thrs, accs, marker="o", color="#34A853", linewidth=2.2, label=t(lang_code, "test_tradeoff_acc"))
    ax.plot(thrs, covs, marker="s", color="#4285F4", linewidth=2.2, label=t(lang_code, "test_tradeoff_cov"))
    ax.axvline(active_thr_pct, color="#EA4335", linestyle="--", linewidth=1.6, label=t(lang_code, "test_tradeoff_active", thr=active_thr_pct))
    ax.set_ylim(-5, 108)
    ax.set_xlabel(t(lang_code, "thr_label"), fontsize=9)
    ax.set_ylabel("%", fontsize=9)
    ax.set_title(t(lang_code, "test_tradeoff_title"), fontsize=10, fontweight="bold", pad=8)
    ax.grid(alpha=0.25, linestyle=":")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="best", fontsize=8)
    fig.tight_layout()
    return fig


def plot_confusion_matrix(cm: list[list[int]], class_names: list[str], cond_label: str, lang_code: str):
    arr = np.asarray(cm, dtype=int)
    labels = [c.title() for c in class_names]
    fig, ax = plt.subplots(figsize=(4.8, 3.7), dpi=130)
    im = ax.imshow(arr, cmap="Blues", aspect="auto")
    ax.set_xticks(range(len(labels)))
    ax.set_yticks(range(len(labels)))
    ax.set_xticklabels(labels, rotation=28, ha="right", fontsize=8.5)
    ax.set_yticklabels(labels, fontsize=8.5)
    ax.set_xlabel(t(lang_code, "cm_xlabel"), fontsize=9)
    ax.set_ylabel(t(lang_code, "cm_ylabel"), fontsize=9)
    ax.set_title(t(lang_code, "cm_title", cond=cond_label), fontsize=9.8, fontweight="bold", pad=8)
    vmax = max(int(arr.max()), 1)
    for r in range(arr.shape[0]):
        for c in range(arr.shape[1]):
            val = int(arr[r, c])
            txt_col = "#FFFFFF" if val >= vmax * 0.55 else "#202124"
            ax.text(c, r, str(val), ha="center", va="center", color=txt_col, fontweight="bold", fontsize=9)
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    fig.tight_layout()
    return fig


def plot_per_class_f1(per_class: list[dict], lang_code: str):
    labels = [x["label"] for x in per_class]
    f1s = [x["f1"] for x in per_class]
    colors = ["#34A853" if v >= 50 else ("#FBBC04" if v > 0 else "#EA4335") for v in f1s]
    fig, ax = plt.subplots(figsize=(4.8, 3.7), dpi=130)
    bars = ax.bar(labels, f1s, color=colors, width=0.55, edgecolor="#202124", linewidth=0.5)
    ax.set_ylim(0, 105)
    ax.set_ylabel("F1-Score (%)", fontsize=9)
    ax.set_title(t(lang_code, "f1_title"), fontsize=9.8, fontweight="bold", pad=8)
    for b, v in zip(bars, f1s):
        ax.text(b.get_x() + b.get_width() / 2, v + 2.0, f"{v:.1f}%", ha="center", fontsize=8.5, fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


# ---------------------------------------------------------------------------
# 5. HERO HEADER & 4 NAVIGATION TABS
# ---------------------------------------------------------------------------
st.markdown('<div class="top-bar"></div>', unsafe_allow_html=True)
st.markdown(
    f"""
    <div class="hero-card">
      <span class="hero-badge">{t(lang, 'hero_badge')}</span>
      <h2 style="margin:4px 0 4px 0; color:#202124;">{t(lang, 'hero_title')}</h2>
      <p style="margin:0; color:#5F6368; font-size:13.8px;">{t(lang, 'hero_desc')}</p>
    </div>
    """,
    unsafe_allow_html=True,
)

tab_home, tab_train, tab_val, tab_test = st.tabs(
    [
        t(lang, "tab_home"),
        t(lang, "tab_train"),
        t(lang, "tab_val"),
        t(lang, "tab_test"),
    ]
)

# ---------------------------------------------------------------------------
# TAB 1: HOMEPAGE — LIVE CHARACTER PREDICTION
# ---------------------------------------------------------------------------
with tab_home:
    st.subheader(t(lang, "home_sub"))
    st.caption(t(lang, "home_desc"))

    src_opts = [t(lang, "src_sample"), t(lang, "src_upload"), t(lang, "src_camera")]
    src_mode = st.radio(t(lang, "src_label"), src_opts, horizontal=True)

    pil_img: Image.Image | None = None
    source_caption = ""

    if src_mode == src_opts[0]:
        sample_files = sorted(SAMPLES_DIR.glob("sample_*.jpg"))
        if sample_files:
            sample_map = {f.stem.replace("sample_", "").title(): f for f in sample_files}
            chosen = st.selectbox(
                t(lang, "sample_select"),
                list(sample_map.keys()),
                index=1 if "Christoph" in sample_map else 0,
            )
            pil_img = Image.open(sample_map[chosen])
            source_caption = t(lang, "cap_sample", name=sample_map[chosen].name)
    elif src_mode == src_opts[1]:
        up = st.file_uploader(t(lang, "upload_label"), type=["jpg", "jpeg", "png"])
        if up is not None:
            pil_img = Image.open(up)
            source_caption = t(lang, "cap_upload", name=up.name)
    else:
        cam = st.camera_input(t(lang, "camera_label"))
        if cam is not None:
            pil_img = Image.open(cam)
            source_caption = t(lang, "cap_camera")

    if pil_img is not None:
        res = predict_with_guardrail(
            pil_img,
            model,
            grad_model,
            CLASS_NAMES,
            threshold=threshold_pct / 100.0,
            with_gradcam=show_gradcam,
            collect_gc=True,
        )

        col_img, col_res = st.columns([1.05, 1.15], gap="large")
        with col_img:
            if show_gradcam and show_letterbox:
                c1, c2 = st.columns(2)
                c1.image(res["preprocessed_rgb"], caption=t(lang, "cap_letterbox"), width="stretch")
                c2.image(res["gradcam_overlay"], caption=t(lang, "cap_gradcam"), width="stretch")
            elif show_gradcam:
                c1, c2 = st.columns(2)
                c1.image(pil_img, caption=source_caption, width="stretch")
                c2.image(res["gradcam_overlay"], caption=t(lang, "cap_gradcam"), width="stretch")
            elif show_letterbox:
                c1, c2 = st.columns(2)
                c1.image(pil_img, caption=source_caption, width="stretch")
                c2.image(res["preprocessed_rgb"], caption=t(lang, "cap_letterbox"), width="stretch")
            else:
                st.image(pil_img, caption=source_caption, width="stretch")

            if show_gradcam:
                st.caption(t(lang, "gradcam_note"))

        with col_res:
            if res["is_confident"]:
                st.markdown(
                    f"""
                    <div class="status-ok">
                      <div style="font-size:12px; font-weight:700; letter-spacing:0.04em;">{t(lang, 'status_ok_head', thr=threshold_pct)}</div>
                      <div style="font-size:26px; font-weight:800; margin:4px 0;">{res['pred_label']} — {res['confidence_pct']:.1f}%</div>
                      <div style="font-size:13px;">{t(lang, 'status_ok_sub', ms=res['latency_ms'])}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    f"""
                    <div class="status-warn">
                      <div style="font-size:12px; font-weight:700; letter-spacing:0.04em;">{t(lang, 'status_warn_head', thr=threshold_pct)}</div>
                      <div style="font-size:24px; font-weight:800; margin:4px 0;">{t(lang, 'status_warn_title')}</div>
                      <div style="font-size:13px;">{t(lang, 'status_warn_sub', pred=res['pred_label'], conf=res['confidence_pct'], ms=res['latency_ms'])}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            st.write("")
            fig_bar = plot_softmax_bars(res["probs_dict"], float(threshold_pct), lang)
            st.pyplot(fig_bar, width="stretch")
            plt.close(fig_bar)

            top3_df = pd.DataFrame(res["top3"]).rename(
                columns={"label": t(lang, "col_char"), "prob_pct": t(lang, "col_prob")}
            )[[t(lang, "col_char"), t(lang, "col_prob")]]
            st.dataframe(top3_df, hide_index=True, width="stretch")
    else:
        st.info(t(lang, "home_empty"))


# ---------------------------------------------------------------------------
# TAB 2: TRAIN — TRAINING INFO, EPOCH CURVES & LR SCHEDULE
# ---------------------------------------------------------------------------
with tab_train:
    st.subheader(t(lang, "train_sub"))
    tcmp = data["train_cmp"]
    run_a = tcmp.get("runA", {})
    run_b = tcmp.get("runB", {})
    arch = tcmp.get("winner_arch", {})

    k1, k2, k3, k4 = st.columns(4)
    k1.metric(t(lang, "train_kpi_data"), "240", t(lang, "train_kpi_data_sub"), delta_color="off")
    k2.metric(
        t(lang, "train_kpi_arch"),
        f"{arch.get('code', 'C2')} · 4-Block GAP",
        t(lang, "train_kpi_arch_sub", params=int(arch.get("params", 98085))),
        delta_color="off",
    )
    k3.metric(
        t(lang, "train_kpi_ep"),
        f"{run_a.get('epochs_ran', 44)} Epochs",
        t(lang, "train_kpi_ep_sub", best_ep=run_a.get("best_epoch", 32), acc=run_a.get("best_train_acc", 48.8)),
        delta_color="off",
    )
    k4.metric(
        t(lang, "train_kpi_lr"),
        "Adam (1e-3 → 2.5e-4)",
        t(lang, "train_kpi_lr_sub", drops=run_a.get("lr_drops", 2), sec=run_a.get("train_sec", 157.0)),
        delta_color="off",
    )

    st.divider()
    run_opts = [t(lang, "train_run_a"), t(lang, "train_run_b"), t(lang, "train_run_both")]
    run_choice = st.radio(t(lang, "train_run_pick"), run_opts, horizontal=True)
    mode_key = "a" if run_choice == run_opts[0] else ("b" if run_choice == run_opts[1] else "both")

    fig_tr = plot_train_curves(
        data["hist_a"],
        data["hist_b"],
        mode_key,
        int(run_a.get("best_epoch", 32)),
        int(run_b.get("best_epoch", 9)),
        lang,
    )
    st.pyplot(fig_tr, width="stretch")
    plt.close(fig_tr)

    st.divider()
    st.markdown(f"#### {t(lang, 'train_cfg_head')}")
    st.info(t(lang, "train_arch_note"))
    c_lr, c_cw = st.columns([1.15, 0.85], gap="medium")
    with c_lr:
        fig_lr = plot_lr_schedule(data["hist_a"], lang)
        st.pyplot(fig_lr, width="stretch")
        plt.close(fig_lr)
    with c_cw:
        cw = model_card.get("class_weight_train", {})
        df_cw = pd.DataFrame(
            [{t(lang, "col_class"): k.title(), t(lang, "col_weight"): round(float(v), 4)} for k, v in cw.items()]
        )
        st.dataframe(df_cw, hide_index=True, width="stretch")


# ---------------------------------------------------------------------------
# TAB 3: VALIDATION — TRAIN VS VAL DIAGNOSIS & MODEL SELECTION
# ---------------------------------------------------------------------------
with tab_val:
    st.subheader(t(lang, "val_sub"))
    tcmp = data["train_cmp"]
    run_a = tcmp.get("runA", {})
    run_b = tcmp.get("runB", {})
    base = data["baseline"]
    base_val_acc = float(base.get("val_accuracy", 22.22))
    base_val_f1 = float(base.get("val_macro_f1", 7.27))

    v1, v2, v3, v4 = st.columns(4)
    v1.metric(t(lang, "val_kpi_data"), "63", t(lang, "val_kpi_data_sub"), delta_color="off")
    v2.metric(
        t(lang, "val_kpi_acc"),
        f"{run_a.get('val_acc', 54.0):.1f}%",
        t(lang, "val_kpi_acc_sub", delta=run_a.get("val_acc", 54.0) - base_val_acc, base=base_val_acc),
    )
    v3.metric(
        t(lang, "val_kpi_f1"),
        f"{run_a.get('val_macro_f1', 49.5):.1f}%",
        t(lang, "val_kpi_f1_sub", delta=run_a.get("val_macro_f1", 49.5) - base_val_f1, base=base_val_f1),
    )
    v4.metric(
        t(lang, "val_kpi_loss"),
        f"{run_a.get('best_val_loss', 1.1973):.4f}",
        t(lang, "val_kpi_loss_sub", ep=run_a.get("best_epoch", 32)),
        delta_color="off",
    )

    st.divider()
    st.markdown(f"#### {t(lang, 'val_curve_head')}")
    val_run_opts = [t(lang, "train_run_a"), t(lang, "train_run_b")]
    val_pick = st.radio(t(lang, "train_run_pick"), val_run_opts, horizontal=True, key="val_run_radio")
    if val_pick == val_run_opts[0]:
        fig_v = plot_train_vs_val(data["hist_a"], "Run A", int(run_a.get("best_epoch", 32)), lang)
        st.pyplot(fig_v, width="stretch")
        plt.close(fig_v)
        st.success(t(lang, "val_diag_a"))
    else:
        fig_v = plot_train_vs_val(data["hist_b"], "Run B", int(run_b.get("best_epoch", 9)), lang)
        st.pyplot(fig_v, width="stretch")
        plt.close(fig_v)
        st.warning(t(lang, "val_diag_b"))

    st.divider()
    st.markdown(f"#### {t(lang, 'val_sel_head')}")
    df_sel = data["selection_df"]
    if not df_sel.empty:
        sc1, sc2 = st.columns([1.05, 1.15], gap="medium")
        with sc1:
            fig_sel = plot_model_selection(df_sel, lang)
            st.pyplot(fig_sel, width="stretch")
            plt.close(fig_sel)
        with sc2:
            show_cols = ["code", "label", "params", "val_acc", "val_macro_f1", "selected"]
            st.dataframe(df_sel[show_cols], hide_index=True, width="stretch")
            st.info(t(lang, "val_sel_why"))


# ---------------------------------------------------------------------------
# TAB 4: TEST — OVERALL METRICS + INTERACTIVE 40-PHOTO TEST EXPLORER & ANALYSIS
# ---------------------------------------------------------------------------
with tab_test:
    st.subheader(t(lang, "test_sub"))
    ev = data["eval_report"]
    overall = ev.get("overall", {})
    polos = ev.get("polos", {})
    ramai = ev.get("ramai", {})
    ci = ev.get("bootstrap_ci95", {})
    cstats = ev.get("confidence_stats", {})
    df_preds = data["test_preds"]

    t1, t2, t3, t4 = st.columns(4)
    t1.metric(
        t(lang, "test_kpi_acc"),
        f"{overall.get('accuracy', 37.5):.1f}%",
        t(
            lang,
            "test_kpi_acc_sub",
            lo=ci.get("overall_accuracy", {}).get("ci_low", 25.0),
            hi=ci.get("overall_accuracy", {}).get("ci_high", 52.5),
        ),
        delta_color="off",
    )
    t2.metric(
        t(lang, "test_kpi_f1"),
        f"{overall.get('macro_f1', 30.9):.1f}%",
        t(
            lang,
            "test_kpi_f1_sub",
            lo=ci.get("overall_macro_f1", {}).get("ci_low", 18.4),
            hi=ci.get("overall_macro_f1", {}).get("ci_high", 41.7),
        ),
        delta_color="off",
    )
    t3.metric(
        t(lang, "test_kpi_cond"),
        f"{polos.get('accuracy', 50.0):.0f}% vs {ramai.get('accuracy', 25.0):.0f}%",
        t(lang, "test_kpi_cond_sub", gap=ev.get("gap_polos_minus_ramai", {}).get("accuracy_pp", 25.0)),
        delta_color="off",
    )
    t4.metric(
        t(lang, "test_kpi_conf"),
        f"{cstats.get('correct_mean', 52.1):.1f}%",
        t(lang, "test_kpi_conf_sub", ok=cstats.get("correct_mean", 52.1), bad=cstats.get("wrong_mean", 40.4)),
        delta_color="off",
    )

    st.divider()
    st.markdown(f"#### {t(lang, 'test_guard_head', thr=threshold_pct)}")
    if not df_preds.empty:
        tst = compute_threshold_stats(df_preds, threshold_pct / 100.0)
        g1, g2, g3 = st.columns(3)
        g1.metric(
            t(lang, "test_cov"),
            f"{tst['coverage_pct']:.1f}%",
            t(lang, "test_cov_sub", ans=tst["answered"], tot=tst["total"]),
            delta_color="off",
        )
        g2.metric(
            t(lang, "test_ans_acc"),
            f"{tst['answered_acc_pct']:.1f}%",
            t(lang, "test_ans_acc_sub", delta=round(tst["answered_acc_pct"] - tst["overall_acc_pct"], 1)),
        )
        g3.metric(
            t(lang, "test_refused"),
            f"{tst['refused']}",
            t(lang, "test_refused_sub"),
            delta_color="off",
        )
        fig_thr = plot_threshold_tradeoff(df_preds, float(threshold_pct), lang)
        st.pyplot(fig_thr, width="stretch")
        plt.close(fig_thr)

    st.divider()
    st.markdown(f"#### {t(lang, 'test_cm_head')}")
    cond_opts = [t(lang, "cond_all"), t(lang, "cond_polos"), t(lang, "cond_ramai")]
    cond_choice = st.radio(t(lang, "test_cond_filter"), cond_opts, horizontal=True)
    cond_key = "overall" if cond_choice == cond_opts[0] else ("polos" if cond_choice == cond_opts[1] else "ramai")
    block = ev.get(cond_key, overall)
    if block and "confusion_matrix" in block:
        cm_col, f1_col = st.columns(2, gap="medium")
        with cm_col:
            fig_cm = plot_confusion_matrix(block["confusion_matrix"], CLASS_NAMES, cond_choice, lang)
            st.pyplot(fig_cm, width="stretch")
            plt.close(fig_cm)
        with f1_col:
            fig_f1 = plot_per_class_f1(block["per_class"], lang)
            st.pyplot(fig_f1, width="stretch")
            plt.close(fig_f1)

    st.divider()
    st.markdown(f"#### {t(lang, 'test_exp_head')}")
    st.caption(t(lang, "test_exp_desc"))

    if not df_preds.empty:
        fc1, fc2, fc3 = st.columns(3)
        all_lbl = t(lang, "opt_all")
        cls_filter = fc1.selectbox(t(lang, "flt_class"), [all_lbl] + [c.title() for c in CLASS_NAMES])
        cond_filter = fc2.selectbox(t(lang, "flt_cond"), [all_lbl, "Polos", "Ramai"])
        res_opts = [all_lbl, t(lang, "opt_correct"), t(lang, "opt_wrong"), t(lang, "opt_overconf")]
        res_filter = fc3.selectbox(t(lang, "flt_res"), res_opts)

        sub = df_preds.copy()
        if cls_filter != all_lbl:
            sub = sub[sub["true_class"].str.lower() == cls_filter.lower()]
        if cond_filter != all_lbl:
            sub = sub[sub["kondisi"].str.lower() == cond_filter.lower()]
        if res_filter == res_opts[1]:
            sub = sub[sub["correct"] == True]  # noqa: E712
        elif res_filter == res_opts[2]:
            sub = sub[sub["correct"] == False]  # noqa: E712
        elif res_filter == res_opts[3]:
            sub = sub[(sub["correct"] == False) & (sub["confidence"] >= 50.0)]  # noqa: E712

        if sub.empty:
            st.warning(t(lang, "no_match_filter"))
        else:
            options_rows = sub.reset_index(drop=True)
            row_labels = [
                f"{r['filename']} | True: {r['true_class'].title()} → Pred: {r['pred_class'].title()} ({r['confidence']:.1f}% · {r['kondisi'].title()})"
                for _, r in options_rows.iterrows()
            ]
            pick_idx = st.selectbox(
                t(lang, "pick_test_img", n=len(options_rows)),
                options=list(range(len(options_rows))),
                format_func=lambda idx: row_labels[idx],
            )
            sel_row = options_rows.iloc[pick_idx]
            img_path = TEST_IMG_DIR / sel_row["true_class"] / sel_row["filename"]

            if img_path.exists():
                t_img = Image.open(img_path)
                live_res = predict_with_guardrail(
                    t_img,
                    model,
                    grad_model,
                    CLASS_NAMES,
                    threshold=threshold_pct / 100.0,
                    with_gradcam=show_gradcam,
                    collect_gc=True,
                )
                true_lbl = str(sel_row["true_class"]).title()
                pred_lbl = live_res["pred_label"]
                is_right = pred_lbl.lower() == true_lbl.lower()

                ec1, ec2 = st.columns([1.05, 1.15], gap="large")
                with ec1:
                    if show_gradcam:
                        p1, p2 = st.columns(2)
                        p1.image(t_img, caption=f"{sel_row['filename']} ({sel_row['kondisi'].title()})", width="stretch")
                        p2.image(live_res["gradcam_overlay"], caption=t(lang, "cap_gradcam"), width="stretch")
                        st.caption(t(lang, "gradcam_note"))
                    else:
                        st.image(t_img, caption=f"{sel_row['filename']} ({sel_row['kondisi'].title()})", width="stretch")

                with ec2:
                    if is_right:
                        st.markdown(
                            f'<div class="status-ok"><strong>{t(lang, "gt_correct_badge", true_lbl=true_lbl, pred_lbl=pred_lbl, conf=live_res["confidence_pct"])}</strong></div>',
                            unsafe_allow_html=True,
                        )
                    else:
                        st.markdown(
                            f'<div class="status-err"><strong>{t(lang, "gt_wrong_badge", true_lbl=true_lbl, pred_lbl=pred_lbl, conf=live_res["confidence_pct"])}</strong></div>',
                            unsafe_allow_html=True,
                        )

                    st.write("")
                    fig_tbar = plot_softmax_bars(live_res["probs_dict"], float(threshold_pct), lang, true_label=true_lbl)
                    st.pyplot(fig_tbar, width="stretch")
                    plt.close(fig_tbar)

                    # Automated Output Analysis Box
                    top3 = live_res["top3"]
                    margin = round(float(top3[0]["prob_pct"]) - float(top3[1]["prob_pct"]), 1)
                    if is_right and live_res["is_confident"]:
                        case_txt = t(lang, "an_case_ok_conf", thr=threshold_pct)
                    elif is_right and not live_res["is_confident"]:
                        case_txt = t(lang, "an_case_ok_unc", thr=threshold_pct)
                    elif not is_right and not live_res["is_confident"]:
                        case_txt = t(lang, "an_case_err_safe", thr=threshold_pct)
                    else:
                        case_txt = t(lang, "an_case_err_over", thr=threshold_pct)

                    margin_txt = t(
                        lang,
                        "an_margin",
                        margin=margin,
                        t1=f"{top3[0]['label']} {top3[0]['prob_pct']:.1f}%",
                        t2=f"{top3[1]['label']} {top3[1]['prob_pct']:.1f}%",
                        cond=str(sel_row["kondisi"]).title(),
                    )
                    pair_set = {("sven", "olaf"), ("christoph", "anna"), ("elsa", "olaf")}
                    if (sel_row["true_class"], live_res["pred_class"]) in pair_set:
                        pat_txt = t(lang, "an_pattern_pair", true_lbl=true_lbl, pred_lbl=pred_lbl)
                    elif sel_row["true_class"] in ("elsa", "sven"):
                        pat_txt = t(lang, "an_pattern_blind", true_lbl=true_lbl)
                    else:
                        pat_txt = t(lang, "an_pattern_ok", cond=str(sel_row["kondisi"]).title(), true_lbl=true_lbl)

                    st.info(f"**{t(lang, 'analysis_box_title')}**\n\n- {case_txt}\n- {margin_txt}\n- {pat_txt}")
            else:
                st.info(
                    f"Image `{sel_row['filename']}` is not bundled in `test_images/`. "
                    "Upload `dataset_frozen_final.zip` in Step 0 to enable live Test Set image preview."
                )

    with st.expander(t(lang, "exp_limits_title")):
        st.markdown(t(lang, "limits_head"))
        for item in t_list(lang, "limits_list"):
            st.markdown(f"- {item}")
        st.markdown(t(lang, "recs_head"))
        for rec in t_list(lang, "recs_list"):
            st.markdown(f"- {rec}")
