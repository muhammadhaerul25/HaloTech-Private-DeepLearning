"""Reusable inline SVG illustrations (Google I/O palette, zero external deps, print-safe)
for Building Website Portfolio with AI (P01).
"""

from __future__ import annotations

# =============================================================================
# PRIORITY 1 — CONTENT SLIDE ILLUSTRATIONS
# =============================================================================

SVG_S03_CHAOS = """
<svg viewBox="0 0 420 96" style="width:100%; height:auto; max-height:135px; display:block;" role="img" aria-label="Ilustrasi hasil tanpa alur: prompt acak menghasilkan layout berantakan">
  <rect x="2" y="6" width="128" height="84" rx="10" fill="#FFFFFF" stroke="#F6AEA9" stroke-width="1.5"/>
  <rect x="12" y="16" width="108" height="18" rx="6" fill="#FCE8E6"/>
  <text x="66" y="28.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.5" font-weight="700" fill="#C5221F">"Buatin web keren"</text>
  <rect x="12" y="42" width="76" height="8" rx="4" fill="#F1F3F4"/>
  <rect x="12" y="55" width="96" height="8" rx="4" fill="#F1F3F4"/>
  <text x="66" y="80" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.5" font-weight="700" fill="#C5221F">Skip Phase 1–3</text>

  <path d="M 136 48 L 178 48" stroke="#EA4335" stroke-width="2" stroke-dasharray="5 3" class="anim-flow"/>
  <polygon points="178,43 188,48 178,53" fill="#EA4335"/>

  <rect x="194" y="6" width="224" height="84" rx="10" fill="#FFF8F7" stroke="#EA4335" stroke-width="1.5" stroke-dasharray="4 3"/>
  <rect x="204" y="15" width="204" height="18" rx="5" fill="#4A148C"/>
  <text x="306" y="27" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.5" font-weight="700" fill="#F3E5F5">WELCOME JOHN DOE · LOREM IPSUM</text>
  <rect x="204" y="40" width="96" height="22" rx="5" fill="#FFFFFF" stroke="#F6AEA9"/>
  <text x="252" y="54" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8" fill="#C5221F">Fake: 999+ Clients</text>
  <rect x="308" y="40" width="100" height="22" rx="5" fill="#FCE8E6" stroke="#EA4335"/>
  <text x="358" y="54" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8" font-weight="700" fill="#C5221F">npm ERR! Failed</text>
  <text x="306" y="80" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8.8" font-weight="700" fill="#C5221F">&#10005; Generik, Data Palsu, &amp; Sulit Deploy</text>
</svg>
"""

SVG_S03_CONTROLLED = """
<svg viewBox="0 0 420 96" style="width:100%; height:auto; max-height:135px; display:block;" role="img" aria-label="Ilustrasi hasil 7-Phase Wizard: terkontrol dari desain hingga live HTTPS">
  <rect x="2" y="10" width="70" height="76" rx="9" fill="#FFFFFF" stroke="#4285F4" stroke-width="1.5"/>
  <text x="37" y="27" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.5" font-weight="700" fill="#174EA6">P1–P2</text>
  <circle cx="24" cy="44" r="5" fill="#4285F4"/><circle cx="37" cy="44" r="5" fill="#34A853"/><circle cx="50" cy="44" r="5" fill="#FBBC04"/>
  <text x="37" y="64" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8" fill="#3C4043">10 Dim A–J</text>
  <text x="37" y="76" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8" fill="#3C4043">+ Data Asli</text>

  <path d="M 76 48 L 96 48" stroke="#1A73E8" stroke-width="2" stroke-dasharray="4 3" class="anim-flow"/>
  <polygon points="95,44 103,48 95,52" fill="#1A73E8"/>

  <rect x="105" y="16" width="84" height="64" rx="9" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.6"/>
  <text x="147" y="34" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.5" font-weight="700" fill="#B06000">P3 GATE</text>
  <rect x="116" y="42" width="62" height="19" rx="9" fill="#137333"/>
  <text x="147" y="54.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.2" font-weight="700" fill="#FFFFFF">APPROVE &#10003;</text>
  <text x="147" y="73" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.6" fill="#5F6368">Lock CSS Tokens</text>

  <path d="M 193 48 L 213 48" stroke="#34A853" stroke-width="2" stroke-dasharray="4 3" class="anim-flow"/>
  <polygon points="212,44 220,48 212,52" fill="#34A853"/>

  <rect x="222" y="6" width="196" height="84" rx="10" fill="#FFFFFF" stroke="#34A853" stroke-width="1.8"/>
  <rect x="222" y="6" width="196" height="20" rx="10" fill="#E6F4EA"/>
  <rect x="222" y="18" width="196" height="8" fill="#E6F4EA"/>
  <text x="320" y="20" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.3" font-weight="700" fill="#137333">&#128274; namamu.vercel.app (200 OK)</text>
  <rect x="233" y="34" width="56" height="26" rx="5" fill="#E8F0FE" stroke="#C6DAFC"/>
  <text x="261" y="50" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" font-weight="700" fill="#174EA6">HTML/CSS</text>
  <rect x="295" y="34" width="54" height="26" rx="5" fill="#FEF7E0" stroke="#FDE293"/>
  <text x="322" y="50" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" font-weight="700" fill="#B06000">QA 375px</text>
  <rect x="355" y="34" width="54" height="26" rx="5" fill="#E6F4EA" stroke="#A8DAB5"/>
  <text x="382" y="50" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" font-weight="700" fill="#137333">Live &#10003;</text>
  <text x="320" y="79" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8.8" font-weight="700" fill="#137333">&#10003; Terstruktur, 100% Data Asli, &amp; Siap Pajang</text>
</svg>
"""

SVG_S06_HTML = """
<svg viewBox="0 0 280 120" style="width:100%; height:auto; max-height:155px; display:block;" role="img" aria-label="Diagram struktur semantic HTML5">
  <rect x="4" y="4" width="272" height="112" rx="10" fill="#FFFFFF" stroke="#4285F4" stroke-width="1.6"/>
  <rect x="14" y="13" width="252" height="18" rx="5" fill="#E8F0FE" stroke="#C6DAFC"/>
  <text x="22" y="25" font-family="Roboto Mono, monospace" font-size="8.5" font-weight="700" fill="#174EA6">&lt;header&gt;</text>
  <text x="258" y="25" text-anchor="end" font-family="Roboto, sans-serif" font-size="8" fill="#5F6368">Navbar &amp; Links</text>

  <rect x="14" y="36" width="252" height="32" rx="5" fill="#F8FAFF" stroke="#4285F4" stroke-dasharray="3 2"/>
  <circle cx="34" cy="52" r="10" fill="#D2E3FC" stroke="#4285F4"/>
  <text x="52" y="49" font-family="Roboto Mono, monospace" font-size="8.5" font-weight="700" fill="#1A73E8">&lt;h1&gt; Nama &amp; Profesi</text>
  <text x="52" y="61" font-family="Roboto Mono, monospace" font-size="7.8" fill="#5F6368">&lt;p&gt; Tagline + &lt;a&gt; View Projects</text>

  <rect x="14" y="73" width="122" height="22" rx="5" fill="#E8F0FE" stroke="#C6DAFC"/>
  <text x="75" y="87" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8" font-weight="700" fill="#174EA6">&lt;article&gt; Proyek 1</text>
  <rect x="144" y="73" width="122" height="22" rx="5" fill="#E8F0FE" stroke="#C6DAFC"/>
  <text x="205" y="87" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8" font-weight="700" fill="#174EA6">&lt;article&gt; Proyek 2</text>

  <rect x="14" y="99" width="252" height="12" rx="4" fill="#F1F3F4"/>
  <text x="140" y="108" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.5" fill="#5F6368">&lt;footer&gt; Email · LinkedIn · GitHub</text>
</svg>
"""

SVG_S06_CSS = """
<svg viewBox="0 0 280 120" style="width:100%; height:auto; max-height:155px; display:block;" role="img" aria-label="Diagram CSS3 design tokens dan layout responsif">
  <rect x="4" y="4" width="272" height="112" rx="10" fill="#FFFFFF" stroke="#EA4335" stroke-width="1.6"/>
  <text x="16" y="21" font-family="Roboto Mono, monospace" font-size="8.3" font-weight="700" fill="#C5221F">:root CSS Tokens</text>
  <rect x="16" y="27" width="38" height="14" rx="4" fill="#1A73E8"/>
  <rect x="59" y="27" width="38" height="14" rx="4" fill="#34A853"/>
  <rect x="102" y="27" width="38" height="14" rx="4" fill="#202124"/>
  <rect x="145" y="27" width="38" height="14" rx="4" fill="#F8F9FA" stroke="#DADCE0"/>
  <text x="192" y="37" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#202124">Aa Poppins</text>

  <!-- Desktop -> Mobile responsive illustration -->
  <rect x="16" y="50" width="138" height="58" rx="7" fill="#FFF8F7" stroke="#F6AEA9" stroke-width="1.3"/>
  <text x="85" y="63" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" font-weight="700" fill="#C5221F">Desktop 1280px (3-Col)</text>
  <rect x="24" y="69" width="36" height="31" rx="4" fill="#FFFFFF" stroke="#EA4335"/>
  <rect x="67" y="69" width="36" height="31" rx="4" fill="#FFFFFF" stroke="#EA4335"/>
  <rect x="110" y="69" width="36" height="31" rx="4" fill="#FFFFFF" stroke="#EA4335"/>

  <path d="M 160 79 L 184 79" stroke="#EA4335" stroke-width="1.8" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="183,75 191,79 183,83" fill="#EA4335"/>

  <rect x="196" y="48" width="68" height="62" rx="9" fill="#202124"/>
  <rect x="201" y="55" width="58" height="48" rx="5" fill="#FFFFFF"/>
  <text x="230" y="66" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.2" font-weight="700" fill="#137333">HP 375px</text>
  <rect x="207" y="71" width="46" height="11" rx="3" fill="#FCE8E6" stroke="#EA4335"/>
  <rect x="207" y="86" width="46" height="11" rx="3" fill="#FCE8E6" stroke="#EA4335"/>
</svg>
"""

SVG_S06_JS = """
<svg viewBox="0 0 280 120" style="width:100%; height:auto; max-height:155px; display:block;" role="img" aria-label="Diagram interaksi Vanilla JS saat tombol diklik">
  <rect x="4" y="4" width="272" height="112" rx="10" fill="#FFFFFF" stroke="#FBBC04" stroke-width="1.6"/>
  <text x="16" y="21" font-family="Roboto Mono, monospace" font-size="8.3" font-weight="700" fill="#B06000">Click Event &rarr; Instant UI State</text>

  <!-- Row 1: Dark mode toggle -->
  <rect x="16" y="30" width="96" height="32" rx="7" fill="#FEF7E0" stroke="#FBBC04"/>
  <text x="64" y="49" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#202124">&#9790; Dark Mode</text>
  <path d="M 116 46 L 144 46" stroke="#B06000" stroke-width="1.8" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="143,42 151,46 143,50" fill="#B06000"/>
  <rect x="155" y="30" width="110" height="32" rx="7" fill="#202124" stroke="#5F6368"/>
  <text x="210" y="49" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#FDD663">Theme: Dark &#10003;</text>

  <!-- Row 2: Copy Email -->
  <rect x="16" y="72" width="96" height="32" rx="7" fill="#E8F0FE" stroke="#4285F4"/>
  <text x="64" y="91" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#174EA6">&#128203; Salin Email</text>
  <path d="M 116 88 L 144 88" stroke="#137333" stroke-width="1.8" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="143,84 151,88 143,92" fill="#137333"/>
  <rect x="155" y="72" width="110" height="32" rx="7" fill="#E6F4EA" stroke="#34A853"/>
  <text x="210" y="91" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#137333">&#10003; Email Disalin!</text>
</svg>
"""

SVG_S11_WEAK_CARD = """
<svg viewBox="0 0 430 142" style="width:100%; height:auto; max-height:185px; display:block;" role="img" aria-label="Mockup kartu proyek yang lemah dan terlalu singkat">
  <rect x="4" y="4" width="422" height="134" rx="12" fill="#FFFFFF" stroke="#F6AEA9" stroke-width="1.6"/>
  <!-- Empty gray thumbnail -->
  <rect x="18" y="18" width="128" height="106" rx="8" fill="#F1F3F4" stroke="#DADCE0" stroke-dasharray="4 3"/>
  <circle cx="82" cy="62" r="18" fill="#E8EAED"/>
  <text x="82" y="68" text-anchor="middle" font-family="Poppins, sans-serif" font-size="16" font-weight="700" fill="#9AA0A6">?</text>
  <text x="82" y="98" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8.8" fill="#80868B">Tanpa Visual / Demo</text>

  <!-- Sparse text -->
  <text x="162" y="36" font-family="Poppins, sans-serif" font-size="13.5" font-weight="700" fill="#202124">E-Commerce Dashboard</text>
  <text x="162" y="56" font-family="Roboto, sans-serif" font-size="10.2" fill="#5F6368">"Saya membuat dashboard penjualan dan</text>
  <text x="162" y="71" font-family="Roboto, sans-serif" font-size="10.2" fill="#5F6368">automasi data di kantor pakai SQL &amp; Python."</text>

  <!-- Missing badges -->
  <rect x="162" y="88" width="80" height="20" rx="10" fill="#FCE8E6" stroke="#F6AEA9"/>
  <text x="202" y="101" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.3" font-weight="700" fill="#C5221F">&#10005; No Problem</text>
  <rect x="248" y="88" width="80" height="20" rx="10" fill="#FCE8E6" stroke="#F6AEA9"/>
  <text x="288" y="101" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.3" font-weight="700" fill="#C5221F">&#10005; No Impact</text>
  <rect x="334" y="88" width="76" height="20" rx="10" fill="#FCE8E6" stroke="#F6AEA9"/>
  <text x="372" y="101" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.3" font-weight="700" fill="#C5221F">&#10005; No Link</text>
</svg>
"""

SVG_S11_STRONG_CARD = """
<svg viewBox="0 0 430 142" style="width:100%; height:auto; max-height:185px; display:block;" role="img" aria-label="Mockup kartu proyek kuat memakai format Problem Action Result">
  <rect x="4" y="4" width="422" height="134" rx="12" fill="#FFFFFF" stroke="#34A853" stroke-width="1.8"/>
  <!-- Mini BI Dashboard SVG Thumbnail -->
  <rect x="16" y="16" width="128" height="110" rx="8" fill="#F8FAFF" stroke="#C6DAFC"/>
  <rect x="16" y="16" width="128" height="18" rx="8" fill="#1A73E8"/>
  <rect x="16" y="26" width="128" height="8" fill="#1A73E8"/>
  <text x="80" y="28.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.8" font-weight="700" fill="#FFFFFF">BI REVENUE DEMO</text>
  <!-- Mini bar chart -->
  <rect x="28" y="72" width="14" height="24" rx="3" fill="#4285F4"/>
  <rect x="48" y="58" width="14" height="38" rx="3" fill="#34A853"/>
  <rect x="68" y="64" width="14" height="32" rx="3" fill="#FBBC04"/>
  <rect x="88" y="46" width="14" height="50" rx="3" fill="#1A73E8"/>
  <rect x="108" y="40" width="14" height="56" rx="3" fill="#137333"/>
  <rect x="24" y="103" width="112" height="16" rx="8" fill="#FEF7E0" stroke="#FBBC04"/>
  <text x="80" y="114" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.5" font-weight="700" fill="#B06000">NDA: Dummy Data &#10003;</text>

  <!-- P-A-R Structured Content -->
  <text x="156" y="30" font-family="Poppins, sans-serif" font-size="12.6" font-weight="700" fill="#137333">E-Commerce BI &amp; Revenue Dashboard</text>
  <rect x="156" y="38" width="22" height="16" rx="4" fill="#FCE8E6"/><text x="167" y="49" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.5" font-weight="700" fill="#C5221F">P</text>
  <text x="184" y="49.5" font-family="Roboto, sans-serif" font-size="9.5" fill="#202124">Data multi-brand tersebar di banyak platform.</text>

  <rect x="156" y="60" width="22" height="16" rx="4" fill="#E8F0FE"/><text x="167" y="71" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.5" font-weight="700" fill="#174EA6">A</text>
  <text x="184" y="71.5" font-family="Roboto, sans-serif" font-size="9.5" fill="#202124">SQL + PostgreSQL + Metabase &amp; REST API.</text>

  <rect x="156" y="82" width="22" height="16" rx="4" fill="#E6F4EA"/><text x="167" y="93" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.5" font-weight="700" fill="#137333">R</text>
  <text x="184" y="93.5" font-family="Roboto, sans-serif" font-size="9.5" fill="#202124">Monitoring KPI terpusat &amp; insight lebih cepat!</text>

  <!-- Tech pills -->
  <rect x="156" y="106" width="44" height="18" rx="9" fill="#E8F0FE"/><text x="178" y="118" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8" font-weight="700" fill="#174EA6">SQL</text>
  <rect x="206" y="106" width="66" height="18" rx="9" fill="#E8F0FE"/><text x="239" y="118" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8" font-weight="700" fill="#174EA6">Metabase</text>
  <rect x="278" y="106" width="60" height="18" rx="9" fill="#E6F4EA"/><text x="308" y="118" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8" font-weight="700" fill="#137333">REST API</text>
  <rect x="344" y="106" width="70" height="18" rx="9" fill="#202124"/><text x="379" y="118" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8" font-weight="700" fill="#FFFFFF">Demo &rarr;</text>
</svg>
"""

SVG_S14_ONESHOT = """
<svg viewBox="0 0 430 124" style="width:100%; height:auto; max-height:168px; display:block;" role="img" aria-label="Chat UI One-Shot Prompt menghasilkan output acak">
  <rect x="3" y="4" width="186" height="116" rx="10" fill="#FFFFFF" stroke="#F6AEA9" stroke-width="1.5"/>
  <text x="14" y="21" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#5F6368">AI CHAT (1 PESAN SINGKAT)</text>
  <rect x="14" y="30" width="164" height="32" rx="8" fill="#FCE8E6"/>
  <text x="22" y="44" font-family="Roboto, sans-serif" font-size="8.6" font-weight="700" fill="#C5221F">User:</text>
  <text x="22" y="55" font-family="Roboto Mono, monospace" font-size="7.8" fill="#202124">"Buatin portfolio keren dong!"</text>
  <rect x="14" y="70" width="164" height="40" rx="8" fill="#F8F9FA" stroke="#DADCE0"/>
  <text x="22" y="84" font-family="Roboto, sans-serif" font-size="8.4" font-weight="700" fill="#5F6368">AI langsung menebak:</text>
  <text x="22" y="97" font-family="Roboto Mono, monospace" font-size="7.6" fill="#C5221F">install React + Lorem Ipsum...</text>

  <path d="M 194 62 L 222 62" stroke="#EA4335" stroke-width="2" stroke-dasharray="4 3" class="anim-flow"/>
  <polygon points="221,58 229,62 221,66" fill="#EA4335"/>

  <rect x="234" y="4" width="192" height="116" rx="10" fill="#FFF8F7" stroke="#EA4335" stroke-width="1.5" stroke-dasharray="4 3"/>
  <rect x="244" y="14" width="172" height="22" rx="5" fill="#4A148C"/>
  <text x="330" y="28" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.4" font-weight="700" fill="#F3E5F5">HELLO WORLD · LOREM IPSUM</text>
  <rect x="244" y="44" width="82" height="34" rx="5" fill="#FFFFFF" stroke="#F6AEA9"/>
  <text x="285" y="60" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8" fill="#C5221F">Warna Acak</text>
  <text x="285" y="71" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.4" fill="#80868B">Kontras Buruk</text>
  <rect x="334" y="44" width="82" height="34" rx="5" fill="#FCE8E6" stroke="#EA4335"/>
  <text x="375" y="60" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" font-weight="700" fill="#C5221F">npm build ERR</text>
  <text x="375" y="71" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.4" fill="#C5221F">Stuck Deploy</text>
  <text x="330" y="103" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.8" font-weight="700" fill="#C5221F">&#10005; Rombak Ulang Berulang Kali</text>
</svg>
"""

SVG_S14_WIZARD = """
<svg viewBox="0 0 430 124" style="width:100%; height:auto; max-height:168px; display:block;" role="img" aria-label="Chat UI 7-Phase Interactive Wizard menghasilkan website rapi">
  <rect x="3" y="4" width="186" height="116" rx="10" fill="#FFFFFF" stroke="#34A853" stroke-width="1.6"/>
  <text x="14" y="20" font-family="Poppins, sans-serif" font-size="8.4" font-weight="700" fill="#137333">INTERACTIVE WIZARD DIALOG</text>
  <rect x="14" y="27" width="144" height="20" rx="7" fill="#E8F0FE"/>
  <text x="22" y="40" font-family="Roboto, sans-serif" font-size="8" fill="#174EA6">AI: Pilih Style &amp; Palette (A–J)?</text>
  <rect x="44" y="51" width="134" height="20" rx="7" fill="#F1F3F4"/>
  <text x="52" y="64" font-family="Roboto, sans-serif" font-size="8" fill="#202124">User: Clean Minimal + Form Data</text>
  <rect x="14" y="75" width="144" height="18" rx="7" fill="#FEF7E0"/>
  <text x="22" y="87" font-family="Roboto, sans-serif" font-size="7.8" fill="#B06000">AI: Ini Spec + 7 CSS Tokens...</text>
  <rect x="92" y="96" width="86" height="18" rx="9" fill="#137333"/>
  <text x="135" y="108" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8" font-weight="700" fill="#FFFFFF">User: APPROVE &#10003;</text>

  <path d="M 194 62 L 222 62" stroke="#34A853" stroke-width="2" stroke-dasharray="4 3" class="anim-flow"/>
  <polygon points="221,58 229,62 221,66" fill="#34A853"/>

  <rect x="234" y="4" width="192" height="116" rx="10" fill="#FFFFFF" stroke="#34A853" stroke-width="1.8"/>
  <rect x="234" y="4" width="192" height="19" rx="10" fill="#E6F4EA"/>
  <rect x="234" y="16" width="192" height="7" fill="#E6F4EA"/>
  <text x="330" y="17" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8" font-weight="700" fill="#137333">SPEC APPROVED &rarr; CLEAN BUILD</text>
  <rect x="244" y="30" width="172" height="26" rx="6" fill="#E8F0FE"/>
  <circle cx="258" cy="43" r="8" fill="#1A73E8"/>
  <rect x="272" y="37" width="80" height="5" rx="2.5" fill="#174EA6"/>
  <rect x="272" y="45" width="118" height="4" rx="2" fill="#5F6368"/>
  <rect x="244" y="63" width="54" height="26" rx="5" fill="#F8F9FA" stroke="#DADCE0"/>
  <rect x="303" y="63" width="54" height="26" rx="5" fill="#F8F9FA" stroke="#DADCE0"/>
  <rect x="362" y="63" width="54" height="26" rx="5" fill="#F8F9FA" stroke="#DADCE0"/>
  <text x="330" y="106" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.8" font-weight="700" fill="#137333">&#10003; Pure HTML/CSS/JS · 0 Data Palsu</text>
</svg>
"""

# 10 Mini SVG thumbnails for S16 (Dimensions A–J)
SVG_S16_THUMBS: dict[str, str] = {
    "A": """<svg viewBox="0 0 150 38" style="width:100%; height:auto; max-height:54px; display:block;"><rect x="2" y="3" width="44" height="32" rx="5" fill="#FFFFFF" stroke="#4285F4" stroke-width="1.3"/><rect x="8" y="10" width="22" height="4" rx="2" fill="#1A73E8"/><rect x="8" y="18" width="32" height="3" rx="1.5" fill="#DADCE0"/><rect x="53" y="3" width="44" height="32" rx="5" fill="#202124" stroke="#5F6368"/><rect x="59" y="10" width="24" height="4" rx="2" fill="#8AB4F8"/><rect x="59" y="18" width="30" height="3" rx="1.5" fill="#5F6368"/><rect x="104" y="3" width="44" height="32" rx="5" fill="#FEF7E0" stroke="#202124" stroke-width="1.6"/><rect x="110" y="10" width="26" height="5" rx="1" fill="#202124"/><rect x="110" y="20" width="20" height="5" rx="1" fill="#EA4335"/></svg>""",
    "B": """<svg viewBox="0 0 150 38" style="width:100%; height:auto; max-height:54px; display:block;"><rect x="2" y="3" width="146" height="32" rx="7" fill="#FFFFFF" stroke="#A8DAB5"/><circle cx="24" cy="19" r="9" fill="#1A73E8"/><circle cx="49" cy="19" r="9" fill="#123B5D"/><circle cx="74" cy="19" r="9" fill="#173D32"/><circle cx="99" cy="19" r="9" fill="#6D4AFF"/><circle cx="124" cy="19" r="9" fill="#202124"/></svg>""",
    "C": """<svg viewBox="0 0 150 38" style="width:100%; height:auto; max-height:54px; display:block;"><rect x="2" y="3" width="146" height="32" rx="7" fill="#FFFFFF" stroke="#FDE293"/><text x="26" y="25" text-anchor="middle" font-family="Poppins, sans-serif" font-size="16" font-weight="700" fill="#202124">Aa</text><text x="76" y="25" text-anchor="middle" font-family="Georgia, serif" font-size="16" font-weight="700" fill="#B06000">Aa</text><text x="122" y="24" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="13" font-weight="700" fill="#1A73E8">&lt;/&gt;</text></svg>""",
    "D": """<svg viewBox="0 0 150 38" style="width:100%; height:auto; max-height:54px; display:block;"><rect x="2" y="3" width="68" height="32" rx="5" fill="#FFFFFF" stroke="#F6AEA9"/><rect x="8" y="9" width="28" height="20" rx="3" fill="#FCE8E6"/><rect x="40" y="9" width="24" height="20" rx="3" fill="#EA4335" opacity="0.75"/><rect x="78" y="3" width="70" height="32" rx="5" fill="#FFFFFF" stroke="#F6AEA9"/><rect x="84" y="8" width="28" height="10" rx="2" fill="#E8F0FE"/><rect x="116" y="8" width="26" height="22" rx="2" fill="#E6F4EA"/><rect x="84" y="21" width="28" height="9" rx="2" fill="#FEF7E0"/></svg>""",
    "E": """<svg viewBox="0 0 150 38" style="width:100%; height:auto; max-height:54px; display:block;"><rect x="2" y="3" width="146" height="32" rx="7" fill="#FFFFFF" stroke="#DADCE0"/><rect x="14" y="21" width="12" height="10" rx="2" fill="#4285F4"/><rect x="30" y="14" width="12" height="17" rx="2" fill="#34A853"/><rect x="46" y="9" width="12" height="22" rx="2" fill="#FBBC04"/><text x="103" y="22" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#202124">Tone &amp; Vibe</text></svg>""",
    "F": """<svg viewBox="0 0 150 38" style="width:100%; height:auto; max-height:54px; display:block;"><rect x="2" y="3" width="146" height="32" rx="7" fill="#F8FAFF" stroke="#C6DAFC"/><rect x="10" y="10" width="40" height="18" rx="4" fill="#1A73E8"/><text x="30" y="22" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.5" font-weight="700" fill="#FFF">Solid</text><rect x="55" y="10" width="42" height="18" rx="9" fill="#FFFFFF" stroke="#1A73E8" stroke-width="1.3"/><text x="76" y="22" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.5" font-weight="700" fill="#1A73E8">Pill</text><rect x="102" y="10" width="38" height="18" rx="6" fill="#E8F0FE"/><text x="121" y="22" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.5" font-weight="700" fill="#174EA6">Soft</text></svg>""",
    "G": """<svg viewBox="0 0 150 38" style="width:100%; height:auto; max-height:54px; display:block;"><rect x="2" y="3" width="146" height="32" rx="7" fill="#F4FBF6" stroke="#A8DAB5"/><path d="M 16 28 Q 52 6 88 26 T 134 12" fill="none" stroke="#34A853" stroke-width="2.2" stroke-dasharray="5 3" class="anim-flow"/><circle cx="16" cy="28" r="3.5" fill="#137333"/><circle cx="134" cy="12" r="4" fill="#34A853"/></svg>""",
    "H": """<svg viewBox="0 0 150 38" style="width:100%; height:auto; max-height:54px; display:block;"><rect x="2" y="3" width="146" height="32" rx="7" fill="#FEFBF0" stroke="#FDE293"/><circle cx="32" cy="19" r="11" fill="#4285F4"/><circle cx="32" cy="16" r="4" fill="#FFF"/><path d="M 24 27 Q 32 21 40 27" fill="#FFF"/><rect x="64" y="8" width="22" height="22" rx="6" fill="#34A853"/><text x="75" y="23" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#FFF">MH</text><rect x="106" y="8" width="22" height="22" rx="2" fill="#F1F3F4" stroke="#B06000" stroke-dasharray="3 2"/><text x="117" y="22" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.5" fill="#5F6368">None</text></svg>""",
    "I": """<svg viewBox="0 0 150 38" style="width:100%; height:auto; max-height:54px; display:block;"><rect x="2" y="3" width="146" height="32" rx="7" fill="#FFF8F7" stroke="#F6AEA9"/><rect x="10" y="9" width="38" height="20" rx="4" fill="#FFFFFF" stroke="#EA4335"/><rect x="55" y="9" width="38" height="20" rx="4" fill="#FFFFFF" stroke="#EA4335"/><rect x="100" y="9" width="40" height="20" rx="4" fill="#FCE8E6" stroke="#EA4335"/></svg>""",
    "J": """<svg viewBox="0 0 150 38" style="width:100%; height:auto; max-height:54px; display:block;"><rect x="2" y="3" width="146" height="32" rx="7" fill="#FFFFFF" stroke="#A8DAB5"/><rect x="12" y="10" width="46" height="18" rx="9" fill="#202124"/><circle cx="23" cy="19" r="6" fill="#FBBC04"/><text x="43" y="22" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.5" font-weight="700" fill="#FFF">&#9790;</text><rect x="68" y="10" width="34" height="18" rx="9" fill="#E8F0FE" stroke="#4285F4"/><text x="85" y="22" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.5" font-weight="700" fill="#174EA6">ID/EN</text><rect x="108" y="10" width="32" height="18" rx="5" fill="#E6F4EA"/><text x="124" y="22" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.2" font-weight="700" fill="#137333">Nav</text></svg>""",
}

SVG_S19_FORM_HEADER = """
<svg viewBox="0 0 430 62" style="width:100%; height:auto; max-height:74px; display:block;" role="img" aria-label="Ilustrasi Formulir Data Portofolio A sampai C">
  <rect x="2" y="4" width="426" height="54" rx="10" fill="#F8FAFF" stroke="#C6DAFC" stroke-width="1.4"/>
  <rect x="14" y="13" width="34" height="36" rx="6" fill="#1A73E8"/>
  <rect x="20" y="21" width="22" height="3.5" rx="1.5" fill="#FFFFFF"/>
  <rect x="20" y="28" width="16" height="3.5" rx="1.5" fill="#D2E3FC"/>
  <rect x="20" y="35" width="20" height="3.5" rx="1.5" fill="#D2E3FC"/>
  <text x="60" y="27" font-family="Roboto Mono, monospace" font-size="10.2" font-weight="700" fill="#174EA6">Formulir_Data_Portofolio.md</text>
  <text x="60" y="43" font-family="Roboto, sans-serif" font-size="9.2" fill="#5F6368">Sumber Fakta Utama &middot; A. Personal &middot; B. Proyek &middot; C. Target</text>
  <rect x="332" y="17" width="84" height="26" rx="13" fill="#E6F4EA" stroke="#34A853"/>
  <text x="374" y="33.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#137333">&#10003; 0 Secrets</text>
</svg>
"""

SVG_S20_STACK_STRIP = """
<svg viewBox="0 0 510 74" style="width:100%; height:auto; max-height:115px; display:block;" role="img" aria-label="Perbandingan teknologi yang diizinkan vs tidak diperlukan">
  <!-- Allowed side -->
  <rect x="2" y="4" width="202" height="66" rx="9" fill="#FFFFFF" stroke="#34A853" stroke-width="1.5"/>
  <text x="103" y="21" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.8" font-weight="700" fill="#137333">&#10003; ALLOWED (PURE STATIC)</text>
  <rect x="12" y="29" width="56" height="30" rx="6" fill="#E8F0FE" stroke="#4285F4"/>
  <text x="40" y="48" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" font-weight="700" fill="#174EA6">HTML5</text>
  <rect x="75" y="29" width="56" height="30" rx="6" fill="#FCE8E6" stroke="#EA4335"/>
  <text x="103" y="48" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" font-weight="700" fill="#C5221F">CSS3</text>
  <rect x="138" y="29" width="56" height="30" rx="6" fill="#FEF7E0" stroke="#FBBC04"/>
  <text x="166" y="48" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" font-weight="700" fill="#B06000">JS</text>

  <!-- Forbidden side -->
  <rect x="216" y="4" width="292" height="66" rx="9" fill="#FFFFFF" stroke="#EA4335" stroke-width="1.5"/>
  <text x="362" y="21" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.8" font-weight="700" fill="#C5221F">&#10005; NOT NEEDED (SKIP FOR BEGINNERS)</text>
  <g font-family="Roboto Mono, monospace" font-size="8.5" font-weight="700" fill="#C5221F">
    <rect x="225" y="30" width="50" height="27" rx="6" fill="#FCE8E6" stroke="#F6AEA9"/>
    <text x="250" y="47" text-anchor="middle" text-decoration="line-through">React</text>
    <rect x="281" y="30" width="54" height="27" rx="6" fill="#FCE8E6" stroke="#F6AEA9"/>
    <text x="308" y="47" text-anchor="middle" text-decoration="line-through">Next.js</text>
    <rect x="341" y="30" width="60" height="27" rx="6" fill="#FCE8E6" stroke="#F6AEA9"/>
    <text x="371" y="47" text-anchor="middle" text-decoration="line-through">Tailwind</text>
    <rect x="407" y="30" width="42" height="27" rx="6" fill="#FCE8E6" stroke="#F6AEA9"/>
    <text x="428" y="47" text-anchor="middle" text-decoration="line-through">npm</text>
    <rect x="455" y="30" width="44" height="27" rx="6" fill="#FCE8E6" stroke="#F6AEA9"/>
    <text x="477" y="47" text-anchor="middle" text-decoration="line-through">SQL DB</text>
  </g>
</svg>
"""

SVG_S23_STEP1 = """
<svg viewBox="0 0 180 92" style="width:100%; height:auto; max-height:130px; display:block;" role="img" aria-label="Ilustrasi memeriksa halaman di browser">
  <rect x="8" y="8" width="134" height="76" rx="8" fill="#FFFFFF" stroke="#4285F4" stroke-width="1.5"/>
  <rect x="8" y="8" width="134" height="16" rx="8" fill="#E8F0FE"/><rect x="8" y="18" width="134" height="6" fill="#E8F0FE"/>
  <circle cx="19" cy="16" r="2.8" fill="#EA4335"/><circle cx="28" cy="16" r="2.8" fill="#FBBC04"/><circle cx="37" cy="16" r="2.8" fill="#34A853"/>
  <rect x="18" y="32" width="114" height="14" rx="4" fill="#F1F3F4"/>
  <rect x="18" y="52" width="52" height="24" rx="4" fill="#FCE8E6" stroke="#EA4335" stroke-dasharray="3 2"/>
  <rect x="76" y="52" width="56" height="24" rx="4" fill="#E6F4EA"/>
  <!-- Magnifying glass -->
  <circle cx="136" cy="56" r="18" fill="#E8F0FE" fill-opacity="0.72" stroke="#1A73E8" stroke-width="2.4"/>
  <line x1="149" y1="69" x2="165" y2="84" stroke="#1A73E8" stroke-width="4" stroke-linecap="round"/>
</svg>
"""

SVG_S23_STEP2 = """
<svg viewBox="0 0 180 92" style="width:100%; height:auto; max-height:130px; display:block;" role="img" aria-label="Ilustrasi menunjuk satu bagian spesifik">
  <rect x="12" y="10" width="156" height="72" rx="8" fill="#FFFFFF" stroke="#FDE293" stroke-width="1.5"/>
  <rect x="22" y="20" width="40" height="52" rx="5" fill="#F1F3F4"/>
  <rect x="70" y="20" width="40" height="52" rx="5" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2"/>
  <rect x="118" y="20" width="40" height="52" rx="5" fill="#F1F3F4"/>
  <!-- Target reticle on center card -->
  <circle cx="90" cy="46" r="18" fill="none" stroke="#EA4335" stroke-width="2"/>
  <circle cx="90" cy="46" r="6" fill="#EA4335"/>
  <line x1="90" y1="22" x2="90" y2="33" stroke="#EA4335" stroke-width="2"/>
  <line x1="90" y1="59" x2="90" y2="70" stroke="#EA4335" stroke-width="2"/>
  <line x1="66" y1="46" x2="77" y2="46" stroke="#EA4335" stroke-width="2"/>
  <line x1="103" y1="46" x2="114" y2="46" stroke="#EA4335" stroke-width="2"/>
</svg>
"""

SVG_S23_STEP3 = """
<svg viewBox="0 0 180 92" style="width:100%; height:auto; max-height:130px; display:block;" role="img" aria-label="Ilustrasi lampirkan screenshot ke AI">
  <!-- Screenshot crop box -->
  <rect x="10" y="14" width="68" height="64" rx="7" fill="#FFFFFF" stroke="#34A853" stroke-width="1.8" stroke-dasharray="5 3"/>
  <rect x="18" y="24" width="52" height="28" rx="4" fill="#E6F4EA"/>
  <polygon points="24,48 38,34 48,44 56,37 64,48" fill="#34A853"/>
  <circle cx="30" cy="32" r="3.5" fill="#FBBC04"/>
  <text x="44" y="66" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.6" font-weight="700" fill="#137333">bug.png</text>

  <path d="M 83 46 L 106 46" stroke="#137333" stroke-width="2.2" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="104,42 112,46 104,50" fill="#137333"/>

  <!-- AI Chat box -->
  <rect x="115" y="16" width="56" height="60" rx="9" fill="#202124"/>
  <text x="143" y="38" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9.5" font-weight="700" fill="#81C995">AI Vision</text>
  <rect x="123" y="47" width="40" height="18" rx="5" fill="#137333"/>
  <text x="143" y="59" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.8" font-weight="700" fill="#FFF">Fix 100%</text>
</svg>
"""

SVG_S23_STEP4 = """
<svg viewBox="0 0 180 92" style="width:100%; height:auto; max-height:130px; display:block;" role="img" aria-label="Ilustrasi mengunci bagian yang sudah bagus">
  <rect x="10" y="10" width="160" height="72" rx="8" fill="#FFFFFF" stroke="#DADCE0" stroke-width="1.5"/>
  <!-- Locked Hero Banner -->
  <rect x="20" y="18" width="140" height="32" rx="6" fill="#E6F4EA" stroke="#34A853" stroke-width="1.6"/>
  <text x="30" y="38" font-family="Poppins, sans-serif" font-size="9.5" font-weight="700" fill="#137333">Hero + CSS Tokens</text>
  <!-- Padlock icon -->
  <rect x="134" y="29" width="16" height="13" rx="3" fill="#137333"/>
  <path d="M 138 29 V 25 A 4 4 0 0 1 146 25 V 29" fill="none" stroke="#137333" stroke-width="2.2"/>
  <text x="90" y="69" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" font-weight="700" fill="#C5221F">LOCKED: DO NOT MODIFY</text>
</svg>
"""

SVG_S27_PRIVACY = """
<svg viewBox="0 0 280 124" style="width:100%; height:auto; max-height:155px; display:block;" role="img" aria-label="Ilustrasi pemblokiran API key dan data sensitif">
  <rect x="4" y="4" width="272" height="116" rx="10" fill="#FFFFFF" stroke="#F6AEA9" stroke-width="1.5"/>
  <rect x="16" y="14" width="142" height="44" rx="7" fill="#FCE8E6" stroke="#EA4335"/>
  <text x="26" y="30" font-family="Roboto Mono, monospace" font-size="8.4" font-weight="700" fill="#C5221F">API_KEY=sk-xxxx</text>
  <text x="26" y="45" font-family="Roboto Mono, monospace" font-size="8.2" fill="#C5221F">NIK · Alamat · Pass</text>
  <rect x="166" y="21" width="98" height="30" rx="15" fill="#EA4335"/>
  <text x="215" y="40" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9.2" font-weight="700" fill="#FFFFFF">&#10005; BLOCKED!</text>

  <line x1="16" y1="68" x2="264" y2="68" stroke="#E8EAED" stroke-width="1.2"/>

  <text x="16" y="84" font-family="Poppins, sans-serif" font-size="8.4" font-weight="700" fill="#137333">&#10003; AMAN UNTUK PUBLIK:</text>
  <rect x="16" y="92" width="76" height="20" rx="10" fill="#E6F4EA" stroke="#A8DAB5"/><text x="54" y="105" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8" font-weight="700" fill="#137333">Email Kerja</text>
  <rect x="98" y="92" width="74" height="20" rx="10" fill="#E8F0FE" stroke="#C6DAFC"/><text x="135" y="105" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8" font-weight="700" fill="#174EA6">LinkedIn</text>
  <rect x="178" y="92" width="86" height="20" rx="10" fill="#F1F3F4" stroke="#DADCE0"/><text x="221" y="105" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8" font-weight="700" fill="#202124">GitHub + Kota</text>
</svg>
"""

SVG_S27_NDA = """
<svg viewBox="0 0 280 124" style="width:100%; height:auto; max-height:155px; display:block;" role="img" aria-label="Ilustrasi konversi data rahasia kantor ke data dummy publik">
  <rect x="4" y="4" width="272" height="116" rx="10" fill="#FFFFFF" stroke="#FDE293" stroke-width="1.5"/>
  <!-- Locked real table -->
  <rect x="14" y="16" width="106" height="92" rx="8" fill="#FCE8E6" stroke="#EA4335"/>
  <text x="67" y="33" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.4" font-weight="700" fill="#C5221F">Data Kantor (NDA)</text>
  <rect x="24" y="42" width="86" height="12" rx="3" fill="#F6AEA9"/>
  <rect x="24" y="59" width="86" height="12" rx="3" fill="#F6AEA9"/>
  <rect x="24" y="76" width="86" height="12" rx="3" fill="#F6AEA9"/>
  <text x="67" y="101" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.6" font-weight="700" fill="#C5221F">PRIVATE · LOCKED</text>

  <path d="M 125 62 L 150 62" stroke="#B06000" stroke-width="2.2" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="148,58 156,62 148,66" fill="#B06000"/>

  <!-- Safe dummy table -->
  <rect x="160" y="16" width="106" height="92" rx="8" fill="#E6F4EA" stroke="#34A853" stroke-width="1.6"/>
  <text x="213" y="33" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.4" font-weight="700" fill="#137333">Demo Dummy &#10003;</text>
  <rect x="170" y="42" width="86" height="12" rx="3" fill="#FFFFFF"/><text x="213" y="51" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.2" fill="#202124">Brand_A · 1.2x</text>
  <rect x="170" y="59" width="86" height="12" rx="3" fill="#FFFFFF"/><text x="213" y="68" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.2" fill="#202124">Brand_B · 1.5x</text>
  <rect x="170" y="76" width="86" height="12" rx="3" fill="#FFFFFF"/><text x="213" y="85" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.2" fill="#202124">Synthetic CSV</text>
  <text x="213" y="101" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.6" font-weight="700" fill="#137333">PUBLIC SAFE</text>
</svg>
"""

SVG_S27_ASSETS = """
<svg viewBox="0 0 280 124" style="width:100%; height:auto; max-height:155px; display:block;" role="img" aria-label="Ilustrasi sumber aset visual legal dan initial avatar">
  <rect x="4" y="4" width="272" height="116" rx="10" fill="#FFFFFF" stroke="#A8DAB5" stroke-width="1.5"/>
  <!-- 3 Legal asset tiles -->
  <rect x="14" y="16" width="78" height="68" rx="8" fill="#E8F0FE" stroke="#C6DAFC"/>
  <polygon points="24,58 42,38 56,52 66,42 82,58" fill="#4285F4"/>
  <circle cx="34" cy="33" r="5" fill="#FBBC04"/>
  <text x="53" y="76" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8" font-weight="700" fill="#174EA6">Unsplash</text>

  <rect x="101" y="16" width="78" height="68" rx="8" fill="#FEF7E0" stroke="#FDE293"/>
  <rect x="122" y="28" width="16" height="16" rx="4" fill="none" stroke="#B06000" stroke-width="2"/>
  <circle cx="152" cy="46" r="8" fill="none" stroke="#137333" stroke-width="2"/>
  <text x="140" y="76" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8" font-weight="700" fill="#B06000">Lucide SVG</text>

  <rect x="188" y="16" width="78" height="68" rx="8" fill="#E6F4EA" stroke="#A8DAB5"/>
  <circle cx="227" cy="44" r="16" fill="#137333"/>
  <text x="227" y="49" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11" font-weight="700" fill="#FFFFFF">MH</text>
  <text x="227" y="76" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8" font-weight="700" fill="#137333">Initial Avatar</text>

  <rect x="14" y="92" width="252" height="20" rx="10" fill="#E6F4EA"/>
  <text x="140" y="105" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.4" font-weight="700" fill="#137333">&#10003; 100% Free License &middot; 0 Watermark &middot; 0 Fake Photos</text>
</svg>
"""

SVG_S30_GITHUB = """
<svg viewBox="0 0 430 116" style="width:100%; height:auto; max-height:145px; display:block;" role="img" aria-label="Alur Phase 6 dari folder lokal ke GitHub repository">
  <rect x="2" y="4" width="426" height="108" rx="10" fill="#FFFFFF" stroke="#C6DAFC" stroke-width="1.5"/>
  <!-- Node 1: Local -->
  <rect x="14" y="18" width="106" height="76" rx="8" fill="#E8F0FE" stroke="#4285F4"/>
  <text x="67" y="36" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#174EA6">1. portfolio/</text>
  <text x="67" y="53" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" fill="#202124">index.html</text>
  <text x="67" y="65" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" fill="#202124">style.css + js</text>
  <text x="67" y="83" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.4" font-weight="700" fill="#137333">.gitignore OK</text>

  <path d="M 124 56 L 150 56" stroke="#1A73E8" stroke-width="2" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="148,52 156,56 148,60" fill="#1A73E8"/>

  <!-- Node 2: Commit -->
  <rect x="159" y="18" width="112" height="76" rx="8" fill="#FEF7E0" stroke="#FBBC04"/>
  <text x="215" y="36" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#B06000">2. Safe Commit</text>
  <rect x="168" y="44" width="94" height="19" rx="5" fill="#FFFFFF" stroke="#FDE293"/>
  <text x="215" y="56.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.5" fill="#202124">git commit -m</text>
  <text x="215" y="81" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.8" font-weight="700" fill="#C5221F">No Force-Push!</text>

  <path d="M 275 56 L 301 56" stroke="#202124" stroke-width="2" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="299,52 307,56 299,60" fill="#202124"/>

  <!-- Node 3: GitHub -->
  <rect x="310" y="18" width="106" height="76" rx="8" fill="#202124" stroke="#34A853" stroke-width="1.6"/>
  <text x="363" y="38" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9.5" font-weight="700" fill="#FFFFFF">3. GitHub Repo</text>
  <rect x="322" y="47" width="82" height="18" rx="9" fill="#137333"/>
  <text x="363" y="59" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.6" font-weight="700" fill="#FFFFFF">branch: main &#10003;</text>
  <text x="363" y="81" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.6" fill="#A8DAB5">Public &middot; 0 Secrets</text>
</svg>
"""

SVG_S30_VERCEL_UI = """
<svg viewBox="0 0 430 168" style="width:100%; height:auto; max-height:205px; display:block;" role="img" aria-label="Mockup tampilan konfigurasi Vercel Import Project">
  <rect x="2" y="3" width="426" height="162" rx="11" fill="#FFFFFF" stroke="#34A853" stroke-width="1.6"/>
  <!-- Top Vercel bar -->
  <rect x="2" y="3" width="426" height="26" rx="11" fill="#202124"/>
  <rect x="2" y="19" width="426" height="10" fill="#202124"/>
  <polygon points="18,21 24,11 30,21" fill="#FFFFFF"/>
  <text x="38" y="19.5" font-family="Poppins, sans-serif" font-size="9.2" font-weight="700" fill="#FFFFFF">Vercel &middot; Configure Project</text>
  <rect x="328" y="9" width="88" height="14" rx="7" fill="#137333"/>
  <text x="372" y="19" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.4" font-weight="700" fill="#FFFFFF">Static Preset</text>

  <!-- Form rows -->
  <text x="16" y="49" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#5F6368">Framework Preset</text>
  <rect x="148" y="36" width="264" height="20" rx="5" fill="#E6F4EA" stroke="#34A853" stroke-width="1.3"/>
  <text x="158" y="49.5" font-family="Roboto Mono, monospace" font-size="9" font-weight="700" fill="#137333">Other  (Static HTML/CSS/JS)</text>
  <text x="402" y="49.5" text-anchor="end" font-family="sans-serif" font-size="8" fill="#137333">&#9662;</text>

  <text x="16" y="77" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#5F6368">Build Command</text>
  <rect x="148" y="64" width="264" height="20" rx="5" fill="#F8F9FA" stroke="#DADCE0"/>
  <text x="158" y="77.5" font-family="Roboto Mono, monospace" font-size="8.6" fill="#5F6368">(kosongkan / leave empty)</text>

  <text x="16" y="105" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#5F6368">Output Directory</text>
  <rect x="148" y="92" width="264" height="20" rx="5" fill="#E8F0FE" stroke="#4285F4"/>
  <text x="158" y="105.5" font-family="Roboto Mono, monospace" font-size="8.8" font-weight="700" fill="#174EA6">./  (root folder berisi index.html)</text>

  <!-- Deploy button + Live badge -->
  <rect x="16" y="124" width="120" height="28" rx="8" fill="#202124"/>
  <polygon points="34,142 39,133 44,142" fill="#FFFFFF"/>
  <text x="84" y="142" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10" font-weight="700" fill="#FFFFFF">Deploy Now</text>

  <rect x="148" y="124" width="264" height="28" rx="8" fill="#E6F4EA" stroke="#34A853"/>
  <text x="280" y="142" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" font-weight="700" fill="#137333">&#128274; https://namamu.vercel.app &middot; LIVE!</text>
</svg>
"""

# =============================================================================
# PRIORITY 2 — Q&A (4) & QUIZ (5) RIGHT-HAND PANEL MINI ILLUSTRATIONS
# =============================================================================

SVG_QA1_WHY = """
<svg viewBox="0 0 280 128" style="width:100%; height:auto; max-height:185px; display:block; margin-bottom:12px;" role="img" aria-label="Perbandingan CV PDF statis vs Live Website Portfolio">
  <rect x="8" y="10" width="104" height="108" rx="9" fill="#FFFFFF" stroke="#DADCE0" stroke-width="1.5"/>
  <rect x="18" y="20" width="44" height="14" rx="4" fill="#F1F3F4"/>
  <text x="40" y="30" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8" font-weight="700" fill="#5F6368">CV.pdf</text>
  <rect x="18" y="42" width="84" height="6" rx="3" fill="#E8EAED"/>
  <rect x="18" y="54" width="70" height="6" rx="3" fill="#E8EAED"/>
  <rect x="18" y="66" width="80" height="6" rx="3" fill="#E8EAED"/>
  <rect x="18" y="78" width="56" height="6" rx="3" fill="#E8EAED"/>
  <text x="60" y="106" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8.2" fill="#5F6368">Teks Statis</text>

  <text x="128" y="68" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11" font-weight="700" fill="#1A73E8">vs</text>

  <rect x="144" y="10" width="128" height="108" rx="9" fill="#FFFFFF" stroke="#4285F4" stroke-width="1.8"/>
  <rect x="144" y="10" width="128" height="20" rx="9" fill="#E8F0FE"/><rect x="144" y="22" width="128" height="8" fill="#E8F0FE"/>
  <text x="208" y="23.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.5" font-weight="700" fill="#174EA6">&#128274; portfolio.vercel.app</text>
  <circle cx="164" cy="46" r="9" fill="#4285F4"/>
  <rect x="178" y="40" width="78" height="5" rx="2.5" fill="#202124"/>
  <rect x="178" y="49" width="58" height="4" rx="2" fill="#5F6368"/>
  <rect x="154" y="64" width="50" height="28" rx="5" fill="#E6F4EA" stroke="#34A853"/>
  <rect x="210" y="64" width="52" height="28" rx="5" fill="#FEF7E0" stroke="#FBBC04"/>
  <text x="208" y="108" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.2" font-weight="700" fill="#137333">Live Proof 24/7 &#10003;</text>
</svg>
"""

SVG_QA2_CSS = """
<svg viewBox="0 0 280 120" style="width:100%; height:auto; max-height:180px; display:block; margin-bottom:12px;" role="img" aria-label="Perbandingan tampilan sebelum dan sesudah style.css diperbaiki">
  <rect x="8" y="10" width="112" height="100" rx="8" fill="#FFFFFF" stroke="#F6AEA9" stroke-width="1.5"/>
  <text x="64" y="27" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.4" font-weight="700" fill="#C5221F">Before (Issue)</text>
  <rect x="18" y="36" width="92" height="16" rx="3" fill="#F1F3F4"/>
  <text x="64" y="47" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.8" fill="#BDC1C6">Teks Pudar &amp; Mepet</text>
  <rect x="18" y="55" width="44" height="22" rx="3" fill="#FCE8E6"/><rect x="64" y="55" width="46" height="22" rx="3" fill="#FCE8E6"/>
  <text x="64" y="96" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.5" fill="#C5221F">Kontras &amp; Jarak?</text>

  <path d="M 125 60 L 151 60" stroke="#1A73E8" stroke-width="2" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="149,56 157,60 149,64" fill="#1A73E8"/>

  <rect x="160" y="10" width="112" height="100" rx="8" fill="#FFFFFF" stroke="#34A853" stroke-width="1.6"/>
  <text x="216" y="27" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.4" font-weight="700" fill="#137333">After (Clean!)</text>
  <rect x="172" y="36" width="88" height="18" rx="5" fill="#E8F0FE" stroke="#4285F4"/>
  <text x="216" y="48" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8" font-weight="700" fill="#174EA6">Kontras Tajam</text>
  <rect x="172" y="61" width="88" height="22" rx="5" fill="#E6F4EA" stroke="#34A853"/>
  <text x="216" y="75" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8" font-weight="700" fill="#137333">Spacing HP Lega</text>
  <text x="216" y="99" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.6" font-weight="700" fill="#1A73E8">style.css &#10003;</text>
</svg>
"""

SVG_QA3_GATE = """
<svg viewBox="0 0 280 124" style="width:100%; height:auto; max-height:180px; display:block; margin-bottom:12px;" role="img" aria-label="Diagram 3 keputusan Phase 3: APPROVE, REVISE, RESET">
  <rect x="74" y="6" width="132" height="28" rx="8" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.5"/>
  <text x="140" y="24" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#174EA6">Phase 3: Design Spec</text>

  <path d="M 140 34 L 140 50 M 140 50 L 48 50 L 48 64 M 140 50 L 140 64 M 140 50 L 232 50 L 232 64" fill="none" stroke="#5F6368" stroke-width="1.6"/>

  <rect x="8" y="64" width="80" height="52" rx="8" fill="#E6F4EA" stroke="#34A853" stroke-width="1.5"/>
  <text x="48" y="83" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#137333">APPROVE</text>
  <text x="48" y="99" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.6" fill="#3C4043">Lanjut Coding</text>
  <text x="48" y="109" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.6" fill="#3C4043">Phase 4</text>

  <rect x="100" y="64" width="80" height="52" rx="8" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2"/>
  <text x="140" y="83" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#B06000">REVISE</text>
  <text x="140" y="99" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.6" fill="#202124">Ubah 1 Poin</text>
  <text x="140" y="109" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.6" fill="#202124">(Warna Saja)</text>

  <rect x="192" y="64" width="80" height="52" rx="8" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.5"/>
  <text x="232" y="83" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#C5221F">RESET</text>
  <text x="232" y="99" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.6" fill="#3C4043">Ulang Semua</text>
  <text x="232" y="109" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.6" fill="#3C4043">Phase 1</text>
</svg>
"""

SVG_QA4_NDA = """
<svg viewBox="0 0 280 120" style="width:100%; height:auto; max-height:180px; display:block; margin-bottom:12px;" role="img" aria-label="Ilustrasi perisai privasi NDA mengubah data rahasia jadi demo dummy">
  <rect x="8" y="14" width="96" height="92" rx="9" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.5"/>
  <text x="56" y="34" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#C5221F">Data Asli</text>
  <rect x="20" y="44" width="72" height="10" rx="3" fill="#F6AEA9"/>
  <rect x="20" y="59" width="72" height="10" rx="3" fill="#F6AEA9"/>
  <text x="56" y="92" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" font-weight="700" fill="#C5221F">NDA LOCKED</text>

  <!-- Center shield -->
  <path d="M 140 24 L 164 34 V 58 C 164 76 140 88 140 88 C 140 88 116 76 116 58 V 34 Z" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2"/>
  <text x="140" y="60" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#B06000">NDA</text>

  <rect x="176" y="14" width="96" height="92" rx="9" fill="#E6F4EA" stroke="#34A853" stroke-width="1.6"/>
  <text x="224" y="34" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#137333">Public Demo</text>
  <rect x="190" y="64" width="12" height="16" rx="2" fill="#4285F4"/>
  <rect x="207" y="52" width="12" height="28" rx="2" fill="#34A853"/>
  <rect x="224" y="58" width="12" height="22" rx="2" fill="#FBBC04"/>
  <rect x="241" y="44" width="12" height="36" rx="2" fill="#137333"/>
  <text x="224" y="96" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.6" font-weight="700" fill="#137333">Dummy Safe &#10003;</text>
</svg>
"""

SVG_QUIZ1_JS = """
<svg viewBox="0 0 280 116" style="width:100%; height:auto; max-height:175px; display:block; margin-bottom:12px;" role="img" aria-label="Tumpukan 3 lapisan HTML CSS JS">
  <rect x="24" y="8" width="232" height="26" rx="7" fill="#E8F0FE" stroke="#4285F4"/>
  <text x="140" y="25" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" font-weight="700" fill="#174EA6">1. HTML5 &mdash; Tombol &lt;button&gt;</text>
  <rect x="24" y="42" width="232" height="26" rx="7" fill="#FCE8E6" stroke="#EA4335"/>
  <text x="140" y="59" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" font-weight="700" fill="#C5221F">2. CSS3 &mdash; Warna &amp; Bentuk Tombol</text>
  <rect x="24" y="76" width="232" height="32" rx="7" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2"/>
  <text x="140" y="96" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.2" font-weight="700" fill="#B06000">3. ??? &mdash; Klik &rarr; "Email Disalin!"</text>
</svg>
"""

SVG_QUIZ2_ORDER = """
<svg viewBox="0 0 280 108" style="width:100%; height:auto; max-height:170px; display:block; margin-bottom:12px;" role="img" aria-label="Urutan Phase 1 hingga Phase 4">
  <rect x="6" y="24" width="58" height="58" rx="8" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.5"/>
  <text x="35" y="48" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#174EA6">P1</text>
  <text x="35" y="64" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8" fill="#202124">Design</text>
  <polygon points="67,50 74,53 67,56" fill="#5F6368"/>
  <rect x="76" y="24" width="58" height="58" rx="8" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.5"/>
  <text x="105" y="48" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#C5221F">P2</text>
  <text x="105" y="64" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8" fill="#202124">Form</text>
  <polygon points="137,50 144,53 137,56" fill="#5F6368"/>
  <rect x="146" y="24" width="58" height="58" rx="8" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.8"/>
  <text x="175" y="48" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#B06000">P3</text>
  <text x="175" y="64" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8" fill="#202124">Gate</text>
  <polygon points="207,50 214,53 207,56" fill="#137333"/>
  <rect x="216" y="24" width="58" height="58" rx="8" fill="#E6F4EA" stroke="#34A853" stroke-width="1.5"/>
  <text x="245" y="48" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#137333">P4</text>
  <text x="245" y="64" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8" fill="#202124">Code</text>
</svg>
"""

SVG_QUIZ3_STATIC = """
<svg viewBox="0 0 280 112" style="width:100%; height:auto; max-height:175px; display:block; margin-bottom:12px;" role="img" aria-label="Ilustrasi 3 file pure static website">
  <rect x="14" y="12" width="76" height="66" rx="8" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.6"/>
  <text x="52" y="44" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.2" font-weight="700" fill="#174EA6">index.html</text>
  <text x="52" y="62" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.8" fill="#5F6368">Structure</text>

  <rect x="102" y="12" width="76" height="66" rx="8" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.6"/>
  <text x="140" y="44" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.2" font-weight="700" fill="#C5221F">style.css</text>
  <text x="140" y="62" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.8" fill="#5F6368">Styling</text>

  <rect x="190" y="12" width="76" height="66" rx="8" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.6"/>
  <text x="228" y="44" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.2" font-weight="700" fill="#B06000">script.js</text>
  <text x="228" y="62" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.8" fill="#5F6368">Actions</text>

  <rect x="38" y="86" width="204" height="20" rx="10" fill="#E6F4EA" stroke="#34A853"/>
  <text x="140" y="99.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.4" font-weight="700" fill="#137333">0 Framework &middot; 0 npm &middot; 0 Database</text>
</svg>
"""

SVG_QUIZ4_MOBILE = """
<svg viewBox="0 0 280 120" style="width:100%; height:auto; max-height:180px; display:block; margin-bottom:12px;" role="img" aria-label="Ilustrasi pengujian layar HP 375px di DevTools">
  <!-- Phone -->
  <rect x="28" y="8" width="78" height="104" rx="12" fill="#202124"/>
  <rect x="34" y="18" width="66" height="84" rx="6" fill="#FFFFFF"/>
  <text x="67" y="30" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.5" font-weight="700" fill="#137333">375px OK</text>
  <rect x="40" y="36" width="54" height="16" rx="4" fill="#E8F0FE"/>
  <rect x="40" y="57" width="54" height="16" rx="4" fill="#E6F4EA"/>
  <rect x="40" y="78" width="54" height="16" rx="4" fill="#FEF7E0"/>

  <!-- DevTools panel -->
  <rect x="122" y="16" width="144" height="88" rx="9" fill="#202124" stroke="#34A853" stroke-width="1.5"/>
  <text x="134" y="34" font-family="Roboto Mono, monospace" font-size="8.4" font-weight="700" fill="#8AB4F8">DevTools (F12)</text>
  <rect x="134" y="44" width="120" height="20" rx="5" fill="#2D2E31"/>
  <text x="142" y="57" font-family="Roboto Mono, monospace" font-size="7.8" fill="#81C995">&#10003; 0 Horizontal Scroll</text>
  <rect x="134" y="70" width="120" height="20" rx="5" fill="#2D2E31"/>
  <text x="142" y="83" font-family="Roboto Mono, monospace" font-size="7.8" fill="#81C995">&#10003; Console: 0 Errors</text>
</svg>
"""

SVG_QUIZ5_VERCEL = """
<svg viewBox="0 0 280 118" style="width:100%; height:auto; max-height:180px; display:block; margin-bottom:12px;" role="img" aria-label="Ilustrasi konfigurasi Vercel Static Deploy">
  <rect x="12" y="8" width="256" height="102" rx="10" fill="#FFFFFF" stroke="#FBBC04" stroke-width="1.6"/>
  <rect x="12" y="8" width="256" height="22" rx="10" fill="#202124"/><rect x="12" y="22" width="256" height="8" fill="#202124"/>
  <polygon points="24,23 29,14 34,23" fill="#FFFFFF"/>
  <text x="42" y="22" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#FFFFFF">Vercel Static Import</text>

  <text x="24" y="48" font-family="Roboto Mono, monospace" font-size="8.4" fill="#5F6368">Preset :</text>
  <rect x="92" y="37" width="162" height="16" rx="4" fill="#FEF7E0" stroke="#FBBC04"/>
  <text x="173" y="48.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" font-weight="700" fill="#B06000">? (Static Website)</text>

  <text x="24" y="70" font-family="Roboto Mono, monospace" font-size="8.4" fill="#5F6368">Build  :</text>
  <rect x="92" y="59" width="162" height="16" rx="4" fill="#F8F9FA" stroke="#DADCE0"/>
  <text x="173" y="70.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" fill="#5F6368">?</text>

  <text x="24" y="92" font-family="Roboto Mono, monospace" font-size="8.4" fill="#5F6368">Output :</text>
  <rect x="92" y="81" width="162" height="16" rx="4" fill="#E6F4EA" stroke="#34A853"/>
  <text x="173" y="92.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" font-weight="700" fill="#137333">root (index.html)</text>
</svg>
"""
