"""FrozenVision — Clean Minimalist 4-Tab AI Dashboard (ID / EN / DE / FR).

100% Pure CNN Character Classification & Model Lifecycle Dashboard.
Design principles:
  - Clean, minimalist spacing with low text noise & generous breathing room.
  - Every chart, Grad-CAM heatmap, and image carries a crisp, optimal visual explanation.
  - Full 4-language parity (ID / EN / DE / FR) with zero untranslated leaks.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from PIL import Image

from i18n import LANGUAGES, t, t_cond, t_list
from inference_utils import (
    compute_threshold_stats,
    load_artifacts,
    predict_with_guardrail,
)

# ---------------------------------------------------------------------------
# 1. PATHS & MINIMALIST PAGE CONFIG
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "model_final.keras"
ART_DIR = BASE_DIR / "artifacts"
SAMPLES_DIR = BASE_DIR / "sample_images"
TEST_IMG_DIR = BASE_DIR / "test_images"

st.set_page_config(
    page_title="FrozenVision — AI Dashboard",
    page_icon="❄️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      .block-container {
        padding-top: 1.35rem;
        padding-bottom: 2.2rem;
        max-width: 1180px;
      }
      .top-accent {
        height: 4px;
        border-radius: 999px;
        background: linear-gradient(90deg, #4285F4 0% 25%, #EA4335 25% 50%, #FBBC04 50% 75%, #34A853 75% 100%);
        margin-bottom: 12px;
      }
      .hdr-row {
        display: flex;
        justify-content: space-between;
        align-items: baseline;
        flex-wrap: wrap;
        gap: 8px;
        margin-bottom: 6px;
      }
      .hdr-title {
        font-size: 1.55rem;
        font-weight: 800;
        color: #0F172A;
        letter-spacing: -0.02em;
        margin: 0;
      }
      .hdr-sub {
        font-size: 0.88rem;
        color: #64748B;
        margin: 0 0 12px 0;
      }
      .pill-tag {
        display: inline-block;
        background: #F1F5F9;
        color: #334155;
        font-size: 0.72rem;
        font-weight: 700;
        padding: 3px 10px;
        border-radius: 999px;
        border: 1px solid #E2E8F0;
        letter-spacing: 0.04em;
      }
      [data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 12px 14px;
      }
      [data-testid="stMetricLabel"] {
        font-size: 0.78rem !important;
        color: #64748B !important;
        font-weight: 600 !important;
      }
      [data-testid="stMetricValue"] {
        font-size: 1.45rem !important;
        color: #0F172A !important;
        font-weight: 800 !important;
      }
      [data-testid="stMetricDelta"] svg {
        display: none !important;
      }
      .pred-card {
        border-radius: 12px;
        padding: 14px 16px;
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-left: 5px solid #34A853;
      }
      .pred-card.warn { border-left-color: #F59E0B; background: #FFFDF7; }
      .pred-card.err  { border-left-color: #EA4335; background: #FFF8F7; }
      .pred-pill {
        display: inline-block;
        font-size: 0.72rem;
        font-weight: 800;
        padding: 2px 9px;
        border-radius: 999px;
        letter-spacing: 0.04em;
      }
      .pred-pill.ok   { background: #E6F4EA; color: #137333; }
      .pred-pill.warn { background: #FEF3C7; color: #92400E; }
      .pred-pill.err  { background: #FCE8E6; color: #C5221F; }
      .pred-main {
        font-size: 1.55rem;
        font-weight: 800;
        color: #0F172A;
        margin: 5px 0 2px 0;
        line-height: 1.15;
      }
      .pred-meta {
        font-size: 0.82rem;
        color: #64748B;
      }
      .vis-caption {
        font-size: 0.81rem;
        color: #475569;
        background: #F8FAFC;
        border-left: 3px solid #CBD5E1;
        border-radius: 0 8px 8px 0;
        padding: 7px 11px;
        margin-top: 6px;
        line-height: 1.45;
      }
      .cov-strip {
        font-size: 0.80rem;
        color: #334155;
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 9px;
        padding: 7px 12px;
        margin-bottom: 10px;
      }
      [data-testid="stTabs"] [role="tab"] {
        font-weight: 600;
        padding-top: 8px;
        padding-bottom: 8px;
      }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# 2. CACHED LOADERS (ANTI-OOM FOR STREAMLIT CLOUD)
# ---------------------------------------------------------------------------
@st.cache_resource(show_spinner="Loading FrozenVision CNN...")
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
# 3. MINIMALIST SIDEBAR (4 LANGUAGES: ID / EN / DE / FR)
# ---------------------------------------------------------------------------
with st.sidebar:
    lang = st.selectbox(
        t("id", "lang_label"),
        options=list(LANGUAGES.keys()),
        format_func=lambda k: LANGUAGES[k],
        index=0,
    )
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
    st.markdown(f"**{t(lang, 'sidebar_title')}**")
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
    with st.expander(t(lang, "closed_set_title"), expanded=False):
        st.caption(t(lang, "closed_set_warn", classes=", ".join(c.title() for c in CLASS_NAMES)))


# ---------------------------------------------------------------------------
# 4. CLEAN MINIMALIST MATPLOTLIB CHARTS (100% LOCALIZED)
# ---------------------------------------------------------------------------
def _style_ax(ax) -> None:
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines["left"].set_color("#CBD5E1")
    ax.spines["bottom"].set_color("#CBD5E1")
    ax.tick_params(colors="#475569", labelsize=8.5)
    ax.grid(alpha=0.22, linestyle=":", color="#94A3B8")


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
        elif v == max(vals_s):
            colors.append("#4285F4" if v >= thr_pct else "#F59E0B")
        else:
            colors.append("#DBEAFE")

    fig, ax = plt.subplots(figsize=(5.4, 2.55), dpi=140)
    bars = ax.barh(labels_s, vals_s, color=colors, height=0.58)
    ax.axvline(thr_pct, color="#EA4335", linestyle="--", linewidth=1.4, label=t(lang_code, "chart_thr_legend", thr=thr_pct))
    ax.set_xlim(0, 110)
    ax.set_xlabel(t(lang_code, "chart_prob_xlabel"), fontsize=8.8, color="#475569")
    ax.set_title(t(lang_code, "chart_prob_title"), fontsize=9.8, fontweight="bold", color="#0F172A", pad=8)
    for b, v in zip(bars, vals_s):
        ax.text(v + 1.8, b.get_y() + b.get_height() / 2, f"{v:.1f}%", va="center", fontsize=8.4, fontweight="bold", color="#1E293B")
    _style_ax(ax)
    ax.grid(axis="y", visible=False)
    ax.legend(loc="lower right", fontsize=7.8, frameon=False)
    fig.tight_layout()
    return fig


def plot_train_curves(df_a: pd.DataFrame, df_b: pd.DataFrame, mode: str, best_a: int, best_b: int, lang_code: str):
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.35), dpi=140)
    ep_a = df_a["epoch"] + 1 if not df_a.empty else []
    ep_b = df_b["epoch"] + 1 if not df_b.empty else []

    if mode in ("a", "both") and not df_a.empty:
        axes[0].plot(ep_a, df_a["loss"], color="#4285F4", lw=2.2, label=t(lang_code, "leg_run_a_loss"))
        axes[1].plot(ep_a, df_a["accuracy"] * 100.0, color="#34A853", lw=2.2, label=t(lang_code, "leg_run_a_acc"))
        axes[0].axvline(best_a, color="#4285F4", ls="--", lw=1.2, alpha=0.8, label=t(lang_code, "best_ep_lbl", ep=best_a))
        axes[1].axvline(best_a, color="#34A853", ls="--", lw=1.2, alpha=0.8, label=t(lang_code, "best_ep_lbl", ep=best_a))
    if mode in ("b", "both") and not df_b.empty:
        axes[0].plot(ep_b, df_b["loss"], color="#EA4335", lw=1.9, ls="-.", label=t(lang_code, "leg_run_b_loss"))
        axes[1].plot(ep_b, df_b["accuracy"] * 100.0, color="#F59E0B", lw=1.9, ls="-.", label=t(lang_code, "leg_run_b_acc"))
        if mode == "b":
            axes[0].axvline(best_b, color="#EA4335", ls="--", lw=1.2, alpha=0.8, label=t(lang_code, "best_ep_lbl", ep=best_b))
            axes[1].axvline(best_b, color="#F59E0B", ls="--", lw=1.2, alpha=0.8, label=t(lang_code, "best_ep_lbl", ep=best_b))

    axes[0].set_title(t(lang_code, "train_chart_loss"), fontsize=9.8, fontweight="bold", color="#0F172A")
    axes[0].set_xlabel(t(lang_code, "axis_epoch"), fontsize=8.8, color="#475569")
    axes[0].set_ylabel(t(lang_code, "axis_loss"), fontsize=8.8, color="#475569")
    axes[1].set_title(t(lang_code, "train_chart_acc"), fontsize=9.8, fontweight="bold", color="#0F172A")
    axes[1].set_xlabel(t(lang_code, "axis_epoch"), fontsize=8.8, color="#475569")
    axes[1].set_ylabel(t(lang_code, "axis_acc"), fontsize=8.8, color="#475569")
    axes[1].set_ylim(0, 82)
    for ax in axes:
        _style_ax(ax)
        ax.legend(fontsize=7.8, frameon=False)
    fig.tight_layout()
    return fig


def plot_lr_schedule(df_a: pd.DataFrame, lang_code: str):
    fig, ax = plt.subplots(figsize=(5.4, 2.55), dpi=140)
    if not df_a.empty and "learning_rate" in df_a.columns:
        ax.step(df_a["epoch"] + 1, df_a["learning_rate"], where="post", color="#EA4335", lw=2.1)
    ax.set_title(t(lang_code, "train_chart_lr"), fontsize=9.5, fontweight="bold", color="#0F172A")
    ax.set_xlabel(t(lang_code, "axis_epoch"), fontsize=8.6, color="#475569")
    ax.set_ylabel(t(lang_code, "axis_lr"), fontsize=8.6, color="#475569")
    _style_ax(ax)
    fig.tight_layout()
    return fig


def plot_train_vs_val(df_hist: pd.DataFrame, run_label: str, best_ep: int, lang_code: str):
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.35), dpi=140)
    ep = df_hist["epoch"] + 1
    axes[0].plot(ep, df_hist["loss"], color="#93C5FD", lw=1.9, label=t(lang_code, "leg_train_loss"))
    axes[0].plot(ep, df_hist["val_loss"], color="#EA4335", lw=2.3, label=t(lang_code, "leg_val_loss"))
    axes[0].axvline(best_ep, color="#34A853", ls="--", lw=1.4, label=t(lang_code, "best_ep_lbl", ep=best_ep))
    axes[0].set_title(t(lang_code, "val_loss_title", run=run_label), fontsize=9.6, fontweight="bold", color="#0F172A")
    axes[0].set_xlabel(t(lang_code, "axis_epoch"), fontsize=8.8, color="#475569")
    axes[0].set_ylabel(t(lang_code, "axis_loss"), fontsize=8.8, color="#475569")

    axes[1].plot(ep, df_hist["accuracy"] * 100.0, color="#93C5FD", lw=1.9, label=t(lang_code, "leg_train_acc"))
    axes[1].plot(ep, df_hist["val_accuracy"] * 100.0, color="#34A853", lw=2.3, label=t(lang_code, "leg_val_acc"))
    axes[1].axvline(best_ep, color="#34A853", ls="--", lw=1.4, label=t(lang_code, "best_ep_lbl", ep=best_ep))
    axes[1].set_title(t(lang_code, "val_acc_title", run=run_label), fontsize=9.6, fontweight="bold", color="#0F172A")
    axes[1].set_xlabel(t(lang_code, "axis_epoch"), fontsize=8.8, color="#475569")
    axes[1].set_ylabel(t(lang_code, "axis_acc"), fontsize=8.8, color="#475569")
    axes[1].set_ylim(0, 74)
    for ax in axes:
        _style_ax(ax)
        ax.legend(fontsize=7.8, frameon=False)
    fig.tight_layout()
    return fig


def plot_model_selection(df_sel: pd.DataFrame, lang_code: str):
    fig, ax = plt.subplots(figsize=(6.0, 3.0), dpi=140)
    codes = df_sel["code"].tolist()
    vals = df_sel["val_macro_f1"].tolist()
    colors = ["#34A853" if bool(s) else "#BFDBFE" for s in df_sel["selected"]]
    bars = ax.bar(codes, vals, color=colors, width=0.52)
    ax.set_ylim(0, 54)
    ax.set_ylabel(t(lang_code, "val_sel_ylabel"), fontsize=8.8, color="#475569")
    ax.set_title(t(lang_code, "val_sel_chart"), fontsize=9.6, fontweight="bold", color="#0F172A", pad=8)
    for b, v, sel in zip(bars, vals, df_sel["selected"]):
        lbl = f"{v:.1f}% ★" if bool(sel) else f"{v:.1f}%"
        ax.text(b.get_x() + b.get_width() / 2, v + 1.4, lbl, ha="center", fontsize=8.4, fontweight="bold", color="#0F172A" if bool(sel) else "#475569")
    _style_ax(ax)
    ax.grid(axis="x", visible=False)
    fig.tight_layout()
    return fig


def plot_threshold_tradeoff(df: pd.DataFrame, active_thr_pct: float, lang_code: str):
    thrs = list(range(30, 85, 5))
    covs, accs = [], []
    for tv in thrs:
        s = compute_threshold_stats(df, tv / 100.0)
        covs.append(s["coverage_pct"])
        accs.append(s["answered_acc_pct"])

    fig, ax = plt.subplots(figsize=(7.6, 2.8), dpi=140)
    ax.plot(thrs, accs, marker="o", ms=5, color="#34A853", linewidth=2.2, label=t(lang_code, "test_tradeoff_acc"))
    ax.plot(thrs, covs, marker="s", ms=4.5, color="#4285F4", linewidth=2.2, label=t(lang_code, "test_tradeoff_cov"))
    ax.axvline(active_thr_pct, color="#EA4335", linestyle="--", linewidth=1.5, label=t(lang_code, "test_tradeoff_active", thr=active_thr_pct))
    ax.set_ylim(-5, 108)
    ax.set_xlabel(t(lang_code, "thr_label"), fontsize=8.8, color="#475569")
    ax.set_ylabel("%", fontsize=8.8, color="#475569")
    ax.set_title(t(lang_code, "test_tradeoff_title"), fontsize=9.6, fontweight="bold", color="#0F172A", pad=8)
    _style_ax(ax)
    ax.legend(loc="best", fontsize=7.8, frameon=False)
    fig.tight_layout()
    return fig


def plot_confusion_matrix(cm: list[list[int]], class_names: list[str], cond_label: str, lang_code: str):
    arr = np.asarray(cm, dtype=int)
    labels = [c.title() for c in class_names]
    fig, ax = plt.subplots(figsize=(4.6, 3.45), dpi=140)
    im = ax.imshow(arr, cmap="Blues", aspect="auto")
    ax.set_xticks(range(len(labels)))
    ax.set_yticks(range(len(labels)))
    ax.set_xticklabels(labels, rotation=26, ha="right", fontsize=8.4, color="#334155")
    ax.set_yticklabels(labels, fontsize=8.4, color="#334155")
    ax.set_xlabel(t(lang_code, "cm_xlabel"), fontsize=8.8, color="#475569")
    ax.set_ylabel(t(lang_code, "cm_ylabel"), fontsize=8.8, color="#475569")
    ax.set_title(t(lang_code, "cm_title", cond=cond_label), fontsize=9.6, fontweight="bold", color="#0F172A", pad=8)
    vmax = max(int(arr.max()), 1)
    for r in range(arr.shape[0]):
        for c in range(arr.shape[1]):
            val = int(arr[r, c])
            txt_col = "#FFFFFF" if val >= vmax * 0.55 else "#0F172A"
            ax.text(c, r, str(val), ha="center", va="center", color=txt_col, fontweight="bold", fontsize=9)
    fig.colorbar(im, ax=ax, fraction=0.044, pad=0.04)
    fig.tight_layout()
    return fig


def plot_per_class_f1(per_class: list[dict], lang_code: str):
    labels = [x["label"] for x in per_class]
    f1s = [x["f1"] for x in per_class]
    colors = ["#34A853" if v >= 50 else ("#F59E0B" if v > 0 else "#EA4335") for v in f1s]
    fig, ax = plt.subplots(figsize=(4.6, 3.45), dpi=140)
    bars = ax.bar(labels, f1s, color=colors, width=0.52)
    ax.set_ylim(0, 108)
    ax.set_ylabel(t(lang_code, "f1_ylabel"), fontsize=8.8, color="#475569")
    ax.set_title(t(lang_code, "f1_title"), fontsize=9.6, fontweight="bold", color="#0F172A", pad=8)
    for b, v in zip(bars, f1s):
        ax.text(b.get_x() + b.get_width() / 2, v + 2.2, f"{v:.1f}%", ha="center", fontsize=8.4, fontweight="bold", color="#1E293B")
    _style_ax(ax)
    ax.grid(axis="x", visible=False)
    fig.tight_layout()
    return fig


def _vis_note(text_md: str) -> None:
    import re
    html = re.sub(r"`([^`]+)`", r"<code>\1</code>", text_md)
    html = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", html)
    html = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", html)
    st.markdown(f'<div class="vis-caption">{html}</div>', unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# 5. SLEEK MINIMALIST HEADER & 4 NAVIGATION TABS
# ---------------------------------------------------------------------------
st.markdown('<div class="top-accent"></div>', unsafe_allow_html=True)
st.markdown(
    f"""
    <div class="hdr-row">
      <div class="hdr-title">❄️ {t(lang, 'hero_title')}</div>
      <span class="pill-tag">{t(lang, 'hero_badge')}</span>
    </div>
    <div class="hdr-sub">{t(lang, 'hero_desc')}</div>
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
# TAB 1: HOME — MINIMALIST LIVE PREDICTOR + 5-CHAR VISUAL STRIP
# ---------------------------------------------------------------------------
with tab_home:
    src_opts = [t(lang, "src_sample"), t(lang, "src_upload"), t(lang, "src_camera")]
    src_mode = st.radio(t(lang, "src_label"), src_opts, horizontal=True, label_visibility="collapsed")

    pil_img: Image.Image | None = None
    source_caption = ""

    if src_mode == src_opts[0]:
        sample_files = sorted(SAMPLES_DIR.glob("sample_*.jpg"))
        if sample_files:
            sample_map = {f.stem.replace("sample_", "").title(): f for f in sample_files}
            names = list(sample_map.keys())
            if "home_sample_char" not in st.session_state or st.session_state["home_sample_char"] not in sample_map:
                st.session_state["home_sample_char"] = "Christoph" if "Christoph" in sample_map else names[0]

            scols = st.columns(len(names), gap="small")
            for col_w, nm in zip(scols, names):
                with col_w:
                    st.image(Image.open(sample_map[nm]), width="stretch")
                    is_active = st.session_state["home_sample_char"] == nm
                    btn_lbl = t(lang, "sample_btn_active", name=nm) if is_active else nm
                    if st.button(
                        btn_lbl,
                        key=f"btn_sample_{nm}",
                        type="primary" if is_active else "secondary",
                        use_container_width=True,
                    ):
                        st.session_state["home_sample_char"] = nm
                        st.rerun()

            chosen = st.session_state["home_sample_char"]
            pil_img = Image.open(sample_map[chosen])
            source_caption = t(lang, "cap_sample", name=chosen)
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
        st.write("")
        res = predict_with_guardrail(
            pil_img,
            model,
            grad_model,
            CLASS_NAMES,
            threshold=threshold_pct / 100.0,
            with_gradcam=show_gradcam,
            collect_gc=True,
        )

        col_img, col_res = st.columns([1.08, 1.12], gap="large")
        with col_img:
            if show_gradcam and show_letterbox:
                c1, c2 = st.columns(2, gap="small")
                c1.image(res["preprocessed_rgb"], caption=t(lang, "cap_letterbox"), width="stretch")
                c2.image(res["gradcam_overlay"], caption=t(lang, "cap_gradcam"), width="stretch")
                _vis_note(f"{t(lang, 'letterbox_note')}<br/>{t(lang, 'gradcam_note')}")
            elif show_gradcam:
                c1, c2 = st.columns(2, gap="small")
                c1.image(pil_img, caption=source_caption, width="stretch")
                c2.image(res["gradcam_overlay"], caption=t(lang, "cap_gradcam"), width="stretch")
                _vis_note(t(lang, "gradcam_note"))
            elif show_letterbox:
                c1, c2 = st.columns(2, gap="small")
                c1.image(pil_img, caption=source_caption, width="stretch")
                c2.image(res["preprocessed_rgb"], caption=t(lang, "cap_letterbox"), width="stretch")
                _vis_note(t(lang, "letterbox_note"))
            else:
                st.image(pil_img, caption=source_caption, width="stretch")

        with col_res:
            if res["is_confident"]:
                st.markdown(
                    f"""
                    <div class="pred-card">
                      <span class="pred-pill ok">{t(lang, 'status_ok_head', thr=threshold_pct)}</span>
                      <div class="pred-main">{res['pred_label']} · {res['confidence_pct']:.1f}%</div>
                      <div class="pred-meta">{t(lang, 'status_ok_sub', ms=res['latency_ms'])}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    f"""
                    <div class="pred-card warn">
                      <span class="pred-pill warn">{t(lang, 'status_warn_head', thr=threshold_pct)}</span>
                      <div class="pred-main">{t(lang, 'status_warn_title')}</div>
                      <div class="pred-meta">{t(lang, 'status_warn_sub', pred=res['pred_label'], conf=res['confidence_pct'], ms=res['latency_ms'])}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            st.write("")
            fig_bar = plot_softmax_bars(res["probs_dict"], float(threshold_pct), lang)
            st.pyplot(fig_bar, width="stretch")
            plt.close(fig_bar)
            _vis_note(t(lang, "chart_prob_note"))

            with st.expander(t(lang, "top3_exp_title"), expanded=False):
                top3_df = pd.DataFrame(res["top3"]).rename(
                    columns={"label": t(lang, "col_char"), "prob_pct": t(lang, "col_prob")}
                )[[t(lang, "col_char"), t(lang, "col_prob")]]
                st.dataframe(top3_df, hide_index=True, width="stretch")
    else:
        st.info(t(lang, "home_empty"))


# ---------------------------------------------------------------------------
# TAB 2: TRAIN — CLEAN EPOCH ANALYTICS
# ---------------------------------------------------------------------------
with tab_train:
    tcmp = data["train_cmp"]
    run_a = tcmp.get("runA", {})
    run_b = tcmp.get("runB", {})
    arch = tcmp.get("winner_arch", {})

    k1, k2, k3, k4 = st.columns(4)
    k1.metric(t(lang, "train_kpi_data"), "240", t(lang, "train_kpi_data_sub"), delta_color="off")
    k2.metric(
        t(lang, "train_kpi_arch"),
        t(lang, "train_kpi_arch_val", code=arch.get("code", "C2")),
        t(lang, "train_kpi_arch_sub", params=int(arch.get("params", 98085))),
        delta_color="off",
    )
    k3.metric(
        t(lang, "train_kpi_ep"),
        t(lang, "train_kpi_ep_val", n=run_a.get("epochs_ran", 44)),
        t(lang, "train_kpi_ep_sub", best_ep=run_a.get("best_epoch", 32), acc=run_a.get("best_train_acc", 48.8)),
        delta_color="off",
    )
    k4.metric(
        t(lang, "train_kpi_lr"),
        "Adam 1e-3",
        t(lang, "train_kpi_lr_sub", drops=run_a.get("lr_drops", 2), sec=run_a.get("train_sec", 157.0)),
        delta_color="off",
    )

    st.write("")
    run_opts = [t(lang, "train_run_a"), t(lang, "train_run_b"), t(lang, "train_run_both")]
    run_choice = st.radio(t(lang, "train_run_pick"), run_opts, horizontal=True, label_visibility="collapsed")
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
    _vis_note(t(lang, "train_chart_note"))

    st.write("")
    c_lr, c_cw = st.columns([1.2, 0.8], gap="large")
    with c_lr:
        fig_lr = plot_lr_schedule(data["hist_a"], lang)
        st.pyplot(fig_lr, width="stretch")
        plt.close(fig_lr)
        _vis_note(t(lang, "train_lr_note"))
    with c_cw:
        st.markdown(f"**{t(lang, 'cw_title')}**")
        cw = model_card.get("class_weight_train", {})
        df_cw = pd.DataFrame(
            [{t(lang, "col_class"): k.title(), t(lang, "col_weight"): round(float(v), 4)} for k, v in cw.items()]
        )
        st.dataframe(df_cw, hide_index=True, width="stretch")
        _vis_note(t(lang, "cw_note"))

    with st.expander(t(lang, "arch_exp_title"), expanded=False):
        st.markdown(t(lang, "train_arch_note"))


# ---------------------------------------------------------------------------
# TAB 3: VALIDATION — CLEAN FIT DIAGNOSIS & MODEL SELECTION
# ---------------------------------------------------------------------------
with tab_val:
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
        t(lang, "val_kpi_acc_sub", delta=run_a.get("val_acc", 54.0) - base_val_acc),
    )
    v3.metric(
        t(lang, "val_kpi_f1"),
        f"{run_a.get('val_macro_f1', 49.5):.1f}%",
        t(lang, "val_kpi_f1_sub", delta=run_a.get("val_macro_f1", 49.5) - base_val_f1),
    )
    v4.metric(
        t(lang, "val_kpi_loss"),
        f"{run_a.get('best_val_loss', 1.1973):.4f}",
        t(lang, "val_kpi_loss_sub", ep=run_a.get("best_epoch", 32)),
        delta_color="off",
    )

    st.write("")
    val_run_opts = [t(lang, "train_run_a"), t(lang, "train_run_b")]
    val_pick = st.radio(t(lang, "train_run_pick"), val_run_opts, horizontal=True, key="val_run_radio", label_visibility="collapsed")
    if val_pick == val_run_opts[0]:
        fig_v = plot_train_vs_val(data["hist_a"], t(lang, "run_a_short"), int(run_a.get("best_epoch", 32)), lang)
        st.pyplot(fig_v, width="stretch")
        plt.close(fig_v)
        _vis_note(t(lang, "val_diag_a"))
    else:
        fig_v = plot_train_vs_val(data["hist_b"], t(lang, "run_b_short"), int(run_b.get("best_epoch", 9)), lang)
        st.pyplot(fig_v, width="stretch")
        plt.close(fig_v)
        _vis_note(t(lang, "val_diag_b"))

    st.write("")
    st.markdown(f"**{t(lang, 'val_sel_head')}**")
    df_sel = data["selection_df"]
    if not df_sel.empty:
        sc1, sc2 = st.columns([1.05, 1.15], gap="large")
        with sc1:
            fig_sel = plot_model_selection(df_sel, lang)
            st.pyplot(fig_sel, width="stretch")
            plt.close(fig_sel)
        with sc2:
            df_sel_disp = pd.DataFrame(
                [
                    {
                        t(lang, "col_sel_code"): r["code"],
                        t(lang, "col_sel_cand"): t(lang, f"cand_{r['code']}") if f"cand_{r['code']}" in ("cand_C1", "cand_C2", "cand_C3", "cand_C4", "cand_C5") else r["label"],
                        t(lang, "col_sel_params"): f"{int(r['params']):,}",
                        t(lang, "col_sel_val_acc"): round(float(r["val_acc"]), 1),
                        t(lang, "col_sel_val_f1"): round(float(r["val_macro_f1"]), 1),
                        t(lang, "col_sel_picked"): "★" if bool(r["selected"]) else "—",
                    }
                    for _, r in df_sel.iterrows()
                ]
            )
            st.dataframe(df_sel_disp, hide_index=True, width="stretch")
        _vis_note(t(lang, "val_sel_why"))


# ---------------------------------------------------------------------------
# TAB 4: TEST — CLEAN 2-VIEW LAYOUT (EXPLORER ↔ METRICS & GUARDRAIL)
# ---------------------------------------------------------------------------
with tab_test:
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
        t(lang, "test_kpi_acc_sub", lo=ci.get("overall_accuracy", {}).get("ci_low", 25.0), hi=ci.get("overall_accuracy", {}).get("ci_high", 52.5)),
        delta_color="off",
    )
    t2.metric(
        t(lang, "test_kpi_f1"),
        f"{overall.get('macro_f1', 30.9):.1f}%",
        t(lang, "test_kpi_f1_sub", lo=ci.get("overall_macro_f1", {}).get("ci_low", 18.4), hi=ci.get("overall_macro_f1", {}).get("ci_high", 41.7)),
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
        t(lang, "test_kpi_conf_sub", bad=cstats.get("wrong_mean", 40.4)),
        delta_color="off",
    )

    st.write("")
    view_opts = [t(lang, "test_view_explorer"), t(lang, "test_view_metrics")]
    active_view = st.radio(t(lang, "test_view_pick"), view_opts, horizontal=True, label_visibility="collapsed")

    if active_view == view_opts[0] and not df_preds.empty:
        # Compact 1-line 5-Character Sample Coverage Strip
        cov_parts = []
        for cname in CLASS_NAMES:
            sub_c = df_preds[df_preds["true_class"].str.lower() == cname]
            n_p = int((sub_c["kondisi"].str.lower() == "polos").sum())
            n_r = int((sub_c["kondisi"].str.lower() == "ramai").sum())
            cov_parts.append(
                t(lang, "test_cov_item", cls=cname.title(), n=len(sub_c), p=n_p, r=n_r, lbl_p=t(lang, "bg_polos")[0], lbl_r=t(lang, "bg_ramai")[0])
            )
        st.markdown(
            f'<div class="cov-strip">✓ <strong>{t(lang, "test_cov_banner", summary=" · ".join(cov_parts))}</strong></div>',
            unsafe_allow_html=True,
        )

        fc1, fc2, fc3 = st.columns(3)
        all_lbl = t(lang, "opt_all")
        cls_filter = fc1.selectbox(t(lang, "flt_class"), [all_lbl] + [c.title() for c in CLASS_NAMES])

        cond_code_opts = ["all", "polos", "ramai"]
        cond_label_map = {"all": all_lbl, "polos": t(lang, "bg_polos"), "ramai": t(lang, "bg_ramai")}
        cond_filter_code = fc2.selectbox(t(lang, "flt_cond"), options=cond_code_opts, format_func=lambda code: cond_label_map[code])

        res_code_opts = ["all", "correct", "wrong", "overconf"]
        res_label_map = {"all": all_lbl, "correct": t(lang, "opt_correct"), "wrong": t(lang, "opt_wrong"), "overconf": t(lang, "opt_overconf")}
        res_filter_code = fc3.selectbox(t(lang, "flt_res"), options=res_code_opts, format_func=lambda code: res_label_map[code])

        sub = df_preds.copy()
        if cls_filter != all_lbl:
            sub = sub[sub["true_class"].str.lower() == cls_filter.lower()]
        if cond_filter_code != "all":
            sub = sub[sub["kondisi"].str.lower() == cond_filter_code]
        if res_filter_code == "correct":
            sub = sub[sub["correct"] == True]  # noqa: E712
        elif res_filter_code == "wrong":
            sub = sub[sub["correct"] == False]  # noqa: E712
        elif res_filter_code == "overconf":
            sub = sub[(sub["correct"] == False) & (sub["confidence"] >= 50.0)]  # noqa: E712

        if sub.empty:
            st.warning(t(lang, "no_match_filter"))
        else:
            options_rows = sub.reset_index(drop=True)
            row_labels = [
                t(lang, "row_item_fmt", fn=r["filename"], true_lbl=str(r["true_class"]).title(), pred_lbl=str(r["pred_class"]).title(), conf=float(r["confidence"]), cond=t_cond(lang, r["kondisi"]))
                for _, r in options_rows.iterrows()
            ]
            filter_sig = f"{cls_filter}|{cond_filter_code}|{res_filter_code}|{len(options_rows)}"
            if st.session_state.get("test_filter_sig") != filter_sig:
                st.session_state["test_filter_sig"] = filter_sig
                st.session_state["test_pick_idx"] = 0

            cur_idx = int(st.session_state.get("test_pick_idx", 0))
            if cur_idx >= len(options_rows):
                cur_idx = 0

            nav_sel, nav_prev, nav_next = st.columns([3.6, 0.7, 0.7], vertical_alignment="bottom")
            with nav_prev:
                if st.button(t(lang, "btn_prev"), use_container_width=True, disabled=(cur_idx <= 0)):
                    st.session_state["test_pick_idx"] = max(0, cur_idx - 1)
                    st.rerun()
            with nav_next:
                if st.button(t(lang, "btn_next"), use_container_width=True, disabled=(cur_idx >= len(options_rows) - 1)):
                    st.session_state["test_pick_idx"] = min(len(options_rows) - 1, cur_idx + 1)
                    st.rerun()
            with nav_sel:
                pick_idx = st.selectbox(t(lang, "pick_test_img", n=len(options_rows)), options=list(range(len(options_rows))), index=cur_idx, format_func=lambda idx: row_labels[idx])
                if pick_idx != cur_idx:
                    st.session_state["test_pick_idx"] = pick_idx

            sel_row = options_rows.iloc[int(st.session_state["test_pick_idx"])]
            img_path = TEST_IMG_DIR / sel_row["true_class"] / sel_row["filename"]
            cond_localized = t_cond(lang, sel_row["kondisi"])

            if img_path.exists():
                t_img = Image.open(img_path)
                live_res = predict_with_guardrail(
                    t_img, model, grad_model, CLASS_NAMES,
                    threshold=threshold_pct / 100.0, with_gradcam=show_gradcam, collect_gc=True,
                )
                true_lbl = str(sel_row["true_class"]).title()
                pred_lbl = live_res["pred_label"]
                is_right = pred_lbl.lower() == true_lbl.lower()

                ec1, ec2 = st.columns([1.08, 1.12], gap="large")
                with ec1:
                    if show_gradcam:
                        p1, p2 = st.columns(2, gap="small")
                        p1.image(t_img, caption=f"{sel_row['filename']} · {cond_localized}", width="stretch")
                        p2.image(live_res["gradcam_overlay"], caption=t(lang, "cap_gradcam"), width="stretch")
                        _vis_note(t(lang, "gradcam_note"))
                    else:
                        st.image(t_img, caption=f"{sel_row['filename']} · {cond_localized}", width="stretch")

                with ec2:
                    card_cls = "pred-card" if is_right else "pred-card err"
                    pill_cls = "ok" if is_right else "err"
                    badge_txt = t(lang, "gt_correct_badge" if is_right else "gt_wrong_badge", true_lbl=true_lbl, pred_lbl=pred_lbl, conf=live_res["confidence_pct"])
                    st.markdown(
                        f'<div class="{card_cls}"><span class="pred-pill {pill_cls}">{badge_txt}</span></div>',
                        unsafe_allow_html=True,
                    )

                    st.write("")
                    fig_tbar = plot_softmax_bars(live_res["probs_dict"], float(threshold_pct), lang, true_label=true_lbl)
                    st.pyplot(fig_tbar, width="stretch")
                    plt.close(fig_tbar)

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

                    margin_txt = t(lang, "an_margin", margin=margin, t1=f"{top3[0]['label']} {top3[0]['prob_pct']:.1f}%", t2=f"{top3[1]['label']} {top3[1]['prob_pct']:.1f}%", cond=cond_localized)
                    pair_set = {("sven", "olaf"), ("christoph", "anna"), ("elsa", "olaf")}
                    if (sel_row["true_class"], live_res["pred_class"]) in pair_set:
                        pat_txt = t(lang, "an_pattern_pair", true_lbl=true_lbl, pred_lbl=pred_lbl)
                    elif sel_row["true_class"] in ("elsa", "sven"):
                        pat_txt = t(lang, "an_pattern_blind", true_lbl=true_lbl)
                    else:
                        pat_txt = t(lang, "an_pattern_ok", cond=cond_localized, true_lbl=true_lbl)

                    _vis_note(f"<strong>{t(lang, 'analysis_box_title')}:</strong><br/>• {case_txt}<br/>• {margin_txt}<br/>• {pat_txt}")
            else:
                st.info(t(lang, "missing_test_img", fn=sel_row["filename"]))

    else:
        # View 2: Confusion Matrix, Per-Class F1 & Guardrail Simulation
        cond_opts = [t(lang, "cond_all"), t(lang, "cond_polos"), t(lang, "cond_ramai")]
        cond_choice = st.radio(t(lang, "test_cond_filter"), cond_opts, horizontal=True, label_visibility="collapsed")
        cond_key = "overall" if cond_choice == cond_opts[0] else ("polos" if cond_choice == cond_opts[1] else "ramai")
        block = ev.get(cond_key, overall)
        if block and "confusion_matrix" in block:
            cm_col, f1_col = st.columns(2, gap="large")
            with cm_col:
                fig_cm = plot_confusion_matrix(block["confusion_matrix"], CLASS_NAMES, cond_choice, lang)
                st.pyplot(fig_cm, width="stretch")
                plt.close(fig_cm)
                _vis_note(t(lang, "cm_note"))
            with f1_col:
                fig_f1 = plot_per_class_f1(block["per_class"], lang)
                st.pyplot(fig_f1, width="stretch")
                plt.close(fig_f1)
                _vis_note(t(lang, "f1_note"))

            with st.expander(t(lang, "pc_table_exp_title"), expanded=False):
                df_pc = pd.DataFrame(
                    [
                        {
                            t(lang, "col_char"): row["label"],
                            t(lang, "col_support"): int(row["support"]),
                            t(lang, "col_prec"): round(float(row["precision"]), 1),
                            t(lang, "col_rec"): round(float(row["recall"]), 1),
                            t(lang, "col_f1"): round(float(row["f1"]), 1),
                        }
                        for row in block["per_class"]
                    ]
                )
                st.dataframe(df_pc, hide_index=True, width="stretch")

        if not df_preds.empty:
            st.write("")
            st.markdown(f"**{t(lang, 'test_guard_head', thr=threshold_pct)}**")
            tst = compute_threshold_stats(df_preds, threshold_pct / 100.0)
            g1, g2, g3 = st.columns(3)
            g1.metric(t(lang, "test_cov"), f"{tst['coverage_pct']:.1f}%", t(lang, "test_cov_sub", ans=tst["answered"], tot=tst["total"]), delta_color="off")
            g2.metric(t(lang, "test_ans_acc"), f"{tst['answered_acc_pct']:.1f}%", t(lang, "test_ans_acc_sub", delta=round(tst["answered_acc_pct"] - tst["overall_acc_pct"], 1)))
            g3.metric(t(lang, "test_refused"), f"{tst['refused']}", t(lang, "test_refused_sub"), delta_color="off")
            fig_thr = plot_threshold_tradeoff(df_preds, float(threshold_pct), lang)
            st.pyplot(fig_thr, width="stretch")
            plt.close(fig_thr)
            _vis_note(t(lang, "test_tradeoff_note"))

    st.write("")
    with st.expander(t(lang, "exp_limits_title"), expanded=False):
        lc1, lc2 = st.columns(2, gap="large")
        with lc1:
            st.markdown(t(lang, "limits_head"))
            for item in t_list(lang, "limits_list"):
                st.markdown(f"- {item}")
        with lc2:
            st.markdown(t(lang, "recs_head"))
            for rec in t_list(lang, "recs_list"):
                st.markdown(f"- {rec}")
