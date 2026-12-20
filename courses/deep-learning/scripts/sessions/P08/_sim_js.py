"""Interactive JavaScript simulators & PDF/PPTX expanders for P08 Half-Project 3 (36 slides)."""
from __future__ import annotations

import json


def build_sim_js(d: dict) -> str:
    sweep_json = json.dumps(d["benchmark"]["threshold_sweep"], ensure_ascii=False)
    return f"""
    // =========================================================================
    // SIMULATOR #1 (S08): PEMILIH STACK & PLATFORM DEPLOYMENT
    // =========================================================================
    const P08_STACKS = {{
      streamlit_cloud: {{
        title: "Streamlit + Streamlit Community Cloud (Pilihan Utama)",
        badge: "PALING MUDAH · 0 DOCKER · 0 TERMINAL",
        color: "#4285F4",
        tint: "#E8F0FE",
        ram: "Dinamis ~1–2.7 GB RAM · Up to 2 vCPU (Gratis)",
        deploy_time: "2–3 menit via upload browser GitHub -> share.streamlit.io",
        best_for: "Pemula non-IT yang ingin membuat Web App + Dashboard KPI lengkap 100% Python.",
        pros: [
          "Tampilan langsung seperti web dashboard profesional (Tabs, KPI Cards, Kamera HP).",
          "Tidak perlu menulis HTML, CSS, JavaScript, maupun Dockerfile.",
          "Model kita hanya 1.19 MB — jauh di bawah batas upload web GitHub (25 MB)."
        ],
        watchout: "Wajib pakai tensorflow-cpu + @st.cache_resource + pilih Python 3.11 di Advanced settings agar tidak kehabisan RAM (OOM)."
      }},
      hf_docker: {{
        title: "Streamlit + Hugging Face Spaces (Docker SDK)",
        badge: "CADANGAN ANTI-OOM · 16 GB RAM GRATIS",
        color: "#34A853",
        tint: "#E6F4EA",
        ram: "16 GB RAM & 2 vCPU Gratis (sangat lega untuk TensorFlow!)",
        deploy_time: "3–5 menit via upload folder + Dockerfile otomatis (port 7860)",
        best_for: "Portofolio AI di Hugging Face atau saat aplikasi butuh RAM besar untuk banyak pengunjung.",
        pros: [
          "RAM 16 GB membuat risiko Out-of-Memory (OOM) TensorFlow hampir nol.",
          "Notebook P08 sudah otomatis membuat Dockerfile & README.md — tinggal upload!",
          "Versi Python 3.11-slim terkunci rapi di dalam container sehingga selalu stabil."
        ],
        watchout: "HF Spaces kini menjalankan Streamlit lewat Docker SDK (bukan native SDK lama), sehingga Dockerfile wajib ikut diunggah."
      }},
      gradio_hf: {{
        title: "Gradio + Hugging Face Spaces (Native SDK)",
        badge: "PROTOTIPE KILAT · SHARE=TRUE COLAB",
        color: "#FBBC04",
        tint: "#FEF7E0",
        ram: "16 GB RAM & 2 vCPU Gratis di HF Spaces",
        deploy_time: "1 menit di Colab (share=True 72 jam) atau 2 menit di HF Spaces",
        best_for: "Demo uji model 1 input -> 1 output yang super cepat tanpa butuh layout dashboard multi-tab.",
        pros: [
          "Hanya ~40–50 baris Python untuk demo upload foto & bar probabilitas.",
          "Didukung native oleh Hugging Face Spaces tanpa perlu file Dockerfile.",
          "Bisa langsung bikin link publik sementara dari sel Google Colab."
        ],
        watchout: "Kurang luwes jika ingin menampilkan Dashboard KPI evaluasi P07, filter kondisi, dan tabel batch monitoring."
      }},
      fastapi_api: {{
        title: "FastAPI REST API + Frontend Web/Mobile Terpisah",
        badge: "POLA INDUSTRI · BACKEND /PREDICT",
        color: "#EA4335",
        tint: "#FCE8E6",
        ram: "Tergantung server (Render / Railway / Cloud VM / Docker)",
        deploy_time: "Setup lebih panjang (Backend Python + Frontend HTML/JS/Mobile)",
        best_for: "Tim rekayasa perangkat lunak yang ingin memanggil model CNN dari aplikasi Android, iOS, atau WhatsApp Bot.",
        pros: [
          "Arsitektur bersih: satu endpoint POST /predict bisa melayani banyak aplikasi sekaligus.",
          "Skalabilitas tinggi, mudah dipasangkan autentikasi API Key & logging produksi."
        ],
        watchout: "Membutuhkan 2 keahlian terpisah (API backend + frontend UI) — terlalu kompleks untuk proyek pertama pemula."
      }}
    }};

    function selectStackP08(key) {{
      const s = P08_STACKS[key];
      if (!s) return;
      document.querySelectorAll('.p08-stack-btn').forEach(b => {{
        const active = b.dataset.stack === key;
        b.style.borderColor = active ? s.color : '#DADCE0';
        b.style.background = active ? s.tint : '#FFFFFF';
        b.style.boxShadow = active ? '0 3px 10px rgba(32,33,36,0.10)' : 'none';
      }});
      const panel = document.getElementById('p08-stack-detail');
      if (!panel) return;
      const prosLi = s.pros.map(x => `<li style="margin-bottom:4px;">${{x}}</li>`).join('');
      panel.innerHTML = `
        <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:8px;">
          <strong style="font-size:15px; color:#202124;">${{s.title}}</strong>
          <span class="pill" style="background:${{s.tint}}; color:#202124; border:1px solid ${{s.color}}; font-size:9.8px; font-weight:800;">${{s.badge}}</span>
        </div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px; margin-bottom:10px;">
          <div style="background:#F8F9FA; border-radius:8px; padding:7px 10px; font-size:11.3px;">
            <strong style="color:#1A73E8;">Kapasitas Gratis:</strong><br/>${{s.ram}}
          </div>
          <div style="background:#F8F9FA; border-radius:8px; padding:7px 10px; font-size:11.3px;">
            <strong style="color:#137333;">Estimasi Deploy:</strong><br/>${{s.deploy_time}}
          </div>
        </div>
        <div style="font-size:11.6px; margin-bottom:6px;"><strong>Cocok untuk:</strong> ${{s.best_for}}</div>
        <ul style="margin:0 0 8px 16px; padding:0; font-size:11.4px; color:#3C4043;">${{prosLi}}</ul>
        <div style="background:#FEF7E0; border-left:4px solid #FBBC04; border-radius:6px; padding:7px 10px; font-size:11.2px; color:#202124;">
          <strong>Hal yang Wajib Diperhatikan:</strong> ${{s.watchout}}
        </div>
      `;
    }}

    // =========================================================================
    // SIMULATOR #2 (S17): CONFIDENCE THRESHOLD GUARDRAIL (DATA NYATA 40 FOTO)
    // =========================================================================
    const P08_SWEEP = {sweep_json};

    function setThresholdP08(thrVal) {{
      const t = parseInt(thrVal, 10);
      const row = P08_SWEEP.find(x => x.threshold_pct === t) || P08_SWEEP[4];
      const slider = document.getElementById('p08-thr-slider');
      if (slider) slider.value = row.threshold_pct;

      const elLbl = document.getElementById('p08-thr-val');
      if (elLbl) elLbl.textContent = row.threshold_pct + '%';

      const elCov = document.getElementById('p08-thr-cov');
      const elAcc = document.getElementById('p08-thr-acc');
      const elRef = document.getElementById('p08-thr-ref');
      const elCovBar = document.getElementById('p08-bar-cov');
      const elAccBar = document.getElementById('p08-bar-acc');
      const elNote = document.getElementById('p08-thr-note');

      if (elCov) elCov.textContent = `${{row.coverage_pct.toFixed(1)}}% (${{row.answered}}/40)`;
      if (elAcc) elAcc.textContent = `${{row.answered_acc_pct.toFixed(1)}}% (${{(row.answered_acc_pct - 37.5 >= 0 ? '+' : '') + (row.answered_acc_pct - 37.5).toFixed(1)}} pp)`;
      if (elRef) elRef.textContent = `${{row.refused}} foto dicegat`;
      if (elCovBar) elCovBar.style.width = Math.max(4, row.coverage_pct) + '%';
      if (elAccBar) elAccBar.style.width = Math.max(4, row.answered_acc_pct) + '%';

      if (elNote) {{
        if (row.threshold_pct <= 40) {{
          elNote.style.background = '#FCE8E6';
          elNote.style.borderLeftColor = '#EA4335';
          elNote.innerHTML = '<strong>Terlalu Longgar:</strong> Banyak foto dijawab otomatis (Coverage tinggi), tetapi kasus salah prediksi ikut lolos ke pengguna.';
        }} else if (row.threshold_pct <= 55) {{
          elNote.style.background = '#E6F4EA';
          elNote.style.borderLeftColor = '#34A853';
          elNote.innerHTML = '<strong>Titik Seimbang (Rekomendasi Default 50%):</strong> Akurasi foto terjawab melonjak drastis (37.5% &rarr; 54.5% di 50%, 80.0% di 55%) sementara kasus ragu dialihkan aman ke manusia.';
        }} else {{
          elNote.style.background = '#FEF7E0';
          elNote.style.borderLeftColor = '#FBBC04';
          elNote.innerHTML = '<strong>Sangat Ketat (High-Precision):</strong> Akurasi foto terjawab mencapai 100%, namun &gt;92% foto ditolak sebagai RAGU (beban cek manual tinggi).';
        }}
      }}
      document.querySelectorAll('.p08-thr-preset').forEach(b => {{
        const on = parseInt(b.dataset.thr, 10) === row.threshold_pct;
        b.style.background = on ? '#4285F4' : '#FFFFFF';
        b.style.color = on ? '#FFFFFF' : '#202124';
        b.style.borderColor = on ? '#4285F4' : '#DADCE0';
      }});
    }}

    // =========================================================================
    // SIMULATOR #3 (S31): KLINIK TROUBLESHOOTING 5 ERROR DEPLOY UMUM
    // =========================================================================
    const P08_TROUBLE = {{
      oom: {{
        err: "App has gone over its resource limits (Out of Memory / OOM)",
        where: "Streamlit Community Cloud",
        cause: "Memasang paket <code>tensorflow</code> penuh (membawa driver GPU/CUDA besar) atau memuat ulang <code>load_model()</code> setiap kali user menggeser slider.",
        fix: "1) Ganti <code>tensorflow</code> &rarr; <code>tensorflow-cpu</code> di <code>requirements.txt</code>. 2) Wajib bungkus loader dengan <code>@st.cache_resource</code>. 3) Panggil <code>gc.collect()</code> pasca-prediksi. 4) Jika masih penuh, pindah ke Hugging Face Spaces (16 GB RAM gratis)."
      }},
      py313: {{
        err: "ERROR: Could not find a version that satisfies tensorflow-cpu",
        where: "Streamlit Cloud saat pip install",
        cause: "Streamlit Cloud kadang memakai Python versi paling baru (mis. 3.13/3.14) yang belum memiliki paket biner wheel <code>tensorflow-cpu</code> yang cocok.",
        fix: "Saat klik Deploy di <code>share.streamlit.io</code>, buka menu <strong>Advanced settings</strong> lalu pilih <strong>Python version: 3.11</strong>. Di Hugging Face Spaces, <code>Dockerfile</code> kita sudah mengunci <code>FROM python:3.11-slim</code>."
      }},
      abspath: {{
        err: "FileNotFoundError: D:\\\\Haerul\\\\...\\\\model_final.keras",
        where: "Streamlit Cloud & Hugging Face Spaces (Linux)",
        cause: "Kode memakai path absolut Windows (<code>C:\\\\...</code> atau <code>D:\\\\...</code>) atau path <code>/content/...</code> dari Google Colab yang tidak ada di server cloud Linux.",
        fix: "Selalu gunakan <code>Path(__file__).resolve().parent / 'models' / 'model_final.keras'</code> (path relatif) agar berjalan mulus di Windows, Mac, Colab, maupun Linux cloud."
      }},
      sleep: {{
        err: "Zzz... This app has gone to sleep due to inactivity",
        where: "Streamlit Community Cloud & HF Spaces Free Tier",
        cause: "Wajar pada hosting gratis! Server otomatis menidurkan aplikasi setelah tidak diakses 24–48 jam untuk menghemat energi.",
        fix: "Cukup klik tombol <strong>Yes, get this app back up!</strong> (Streamlit) atau tunggu ~20–40 detik saat membuka URL pertama kali sebelum presentasi/demo."
      }},
      closedset: {{
        err: "Foto kucing/wajah manusia ditebak sebagai 'Anna 44%'",
        where: "Pengguna akhir mengunggah foto di luar 5 figurin Frozen",
        cause: "Model kita adalah <strong>Closed-Set Classifier</strong> (Softmax 5 kelas selalu berjumlah 100%, tidak punya kelas 'Bukan Frozen').",
        fix: "Aktifkan <strong>Confidence Threshold Guardrail (50%)</strong> untuk menangkap tebakan ragu (<code>44% &rarr; RAGU</code>) + tampilkan banner peringatan Closed-Set di sidebar + rencanakan kelas ke-6 <code>other</code> pada iterasi v2."
      }}
    }};

    function selectTroubleP08(key) {{
      const t = P08_TROUBLE[key];
      if (!t) return;
      document.querySelectorAll('.p08-tr-btn').forEach(b => {{
        const on = b.dataset.tr === key;
        b.style.borderColor = on ? '#EA4335' : '#DADCE0';
        b.style.background = on ? '#FCE8E6' : '#FFFFFF';
      }});
      const box = document.getElementById('p08-trouble-detail');
      if (!box) return;
      box.innerHTML = `
        <div style="font-family:var(--font-code); font-size:11.6px; font-weight:700; color:#C5221F; background:#FCE8E6; border:1px solid #F6AEA9; border-radius:8px; padding:8px 10px; margin-bottom:10px;">
          ✕ ${{t.err}}
        </div>
        <div style="font-size:11.4px; color:#5F6368; margin-bottom:8px;"><strong>Sering muncul di:</strong> ${{t.where}}</div>
        <div style="background:#F8F9FA; border-left:4px solid #FBBC04; border-radius:7px; padding:9px 11px; margin-bottom:9px; font-size:12px;">
          <strong style="color:#8A5A00;">Akar Penyebab:</strong><br/>${{t.cause}}
        </div>
        <div style="background:#E6F4EA; border-left:4px solid #34A853; border-radius:7px; padding:9px 11px; font-size:12px; color:#137333;">
          <strong>Obat / Solusi Instan:</strong><br/><span style="color:#202124;">${{t.fix}}</span>
        </div>
      `;
    }}

    // Register PDF/PPTX expanders (generic exporter.py function contract)
    window.SLIDE_PDF_EXPANDERS = window.SLIDE_PDF_EXPANDERS || [];

    window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
      const slide = document.getElementById('slide-sim-stack');
      if (!slide) return;
      const keys = ['streamlit_cloud', 'hf_docker', 'gradio_hf'];
      const clones = keys.map((k) => {{
        selectStackP08(k);
        return cloneSlideWithCanvases(slide, 'stack-' + k);
      }});
      clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
      slide.remove();
    }});

    window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
      const slide = document.getElementById('slide-sim-threshold');
      if (!slide) return;
      const thrs = [50, 60];
      const clones = thrs.map((t) => {{
        setThresholdP08(t);
        return cloneSlideWithCanvases(slide, 'thr-' + t);
      }});
      clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
      slide.remove();
    }});

    window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
      const slide = document.getElementById('slide-sim-trouble');
      if (!slide) return;
      const keys = ['oom', 'py313'];
      const clones = keys.map((k) => {{
        selectTroubleP08(k);
        return cloneSlideWithCanvases(slide, 'tr-' + k);
      }});
      clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
      slide.remove();
    }});

    document.addEventListener('DOMContentLoaded', () => {{
      selectStackP08('streamlit_cloud');
      setThresholdP08(50);
      selectTroubleP08('oom');
    }});
"""
