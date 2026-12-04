"""Clean, high-legibility inline SVG illustrations (Google I/O palette, zero clutter, print-safe)
for the 34-slide Building Website Portfolio with AI workshop.
"""

from __future__ import annotations

# =============================================================================
# S04 · 7-PHASE CHAOS VS CONTROLLED RICH MINI-BROWSER DIAGRAMS
# =============================================================================

SVG_S03_CHAOS = """
<svg viewBox="0 0 440 156" style="width:100%; height:auto; max-height:185px; display:block;" role="img" aria-label="Ilustrasi hasil tanpa alur: prompt 1 kalimat menghasilkan website berantakan dan data palsu">
  <!-- Left: Vague 1-line chat bubble -->
  <rect x="4" y="16" width="136" height="124" rx="11" fill="#FFFFFF" stroke="#F6AEA9" stroke-width="1.6"/>
  <rect x="14" y="26" width="116" height="18" rx="9" fill="#FCE8E6"/>
  <text x="72" y="38" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8" font-weight="700" fill="#C5221F">&#9888; PROMPT 1 KALIMAT</text>
  <rect x="14" y="52" width="116" height="36" rx="8" fill="#FFF8F7" stroke="#FAD2CF"/>
  <text x="72" y="67" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" font-weight="700" fill="#202124">"Buatin website</text>
  <text x="72" y="80" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" font-weight="700" fill="#202124">portfolio keren"</text>
  <rect x="20" y="96" width="104" height="15" rx="7.5" fill="#FCE8E6"/>
  <text x="72" y="106.5" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.8" font-weight="700" fill="#C5221F">&#10005; Tanpa Pilihan Desain</text>
  <text x="72" y="129" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.4" font-weight="700" fill="#C5221F">Skip Phase 1–3</text>

  <!-- Animated red arrow -->
  <path d="M 146 78 L 176 78" stroke="#EA4335" stroke-width="2.4" stroke-dasharray="5 3" class="anim-flow"/>
  <polygon points="175,72.5 186,78 175,83.5" fill="#EA4335"/>

  <!-- Right: Realistic broken/generic browser output -->
  <rect x="190" y="6" width="246" height="144" rx="11" fill="#FFFFFF" stroke="#EA4335" stroke-width="1.8" stroke-dasharray="4 3"/>
  <rect x="190" y="6" width="246" height="22" rx="11" fill="#FCE8E6"/>
  <rect x="190" y="18" width="246" height="10" fill="#FCE8E6"/>
  <circle cx="203" cy="17" r="3" fill="#EA4335"/><circle cx="213" cy="17" r="3" fill="#FBBC04"/><circle cx="223" cy="17" r="3" fill="#9AA0A6"/>
  <text x="322" y="20" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" font-weight="700" fill="#C5221F">localhost:3000 &middot; Error!</text>

  <!-- Clashing purple banner -->
  <rect x="200" y="35" width="226" height="28" rx="6" fill="#4A148C"/>
  <text x="313" y="47.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#F3E5F5">WELCOME JOHN DOE PORTFOLIO!!</text>
  <text x="313" y="58.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.1" fill="#E1BEE7">Lorem ipsum dolor sit amet...</text>

  <!-- Broken / Fake boxes -->
  <rect x="200" y="70" width="108" height="32" rx="6" fill="#FFF8F7" stroke="#F6AEA9"/>
  <text x="254" y="83" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8" font-weight="700" fill="#C5221F">999+ Happy Clients</text>
  <text x="254" y="95" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.3" fill="#80868B">(Angka karangan AI!)</text>

  <rect x="316" y="70" width="110" height="32" rx="6" fill="#FCE8E6" stroke="#EA4335"/>
  <text x="371" y="83" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" font-weight="700" fill="#C5221F">&#10005; npm ERR! 404</text>
  <text x="371" y="95" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.3" fill="#C5221F">Foto pecah &amp; gagal deploy</text>

  <!-- Bottom verdict strip -->
  <rect x="200" y="110" width="226" height="28" rx="7" fill="#FCE8E6"/>
  <text x="313" y="127.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.5" font-weight="700" fill="#C5221F">&#10005; Generik, Data Palsu, &amp; Buang Waktu Rombak</text>
</svg>
"""

SVG_S03_CONTROLLED = """
<svg viewBox="0 0 440 156" style="width:100%; height:auto; max-height:185px; display:block;" role="img" aria-label="Ilustrasi 7 langkah Design Wizard lengkap dari Phase 1 sampai Phase 7 Live HTTPS">
  <defs>
    <linearGradient id="s04Av" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1A73E8"/><stop offset="100%" stop-color="#34A853"/>
    </linearGradient>
  </defs>

  <!-- Stage Group 1: PHASE 1–2 (sync highlight id="s04-svg-g1") -->
  <g id="s04-svg-g1" style="transition:opacity 0.25s ease;">
    <rect x="4" y="6" width="84" height="144" rx="10" fill="#FFFFFF" stroke="#4285F4" stroke-width="2"/>
    <rect x="4" y="6" width="84" height="22" rx="10" fill="#E8F0FE"/><rect x="4" y="18" width="84" height="10" fill="#E8F0FE"/>
    <text x="46" y="20.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.2" font-weight="700" fill="#174EA6">PHASE 1–2</text>

    <!-- Sub-phase P1 -->
    <g id="s04-svg-p1" style="transition:opacity 0.25s ease;">
      <rect x="11" y="34" width="70" height="48" rx="7" fill="#F8FAFF" stroke="#C6DAFC"/>
      <circle cx="29" cy="48" r="4.8" fill="#1A73E8"/><circle cx="46" cy="48" r="4.8" fill="#34A853"/><circle cx="63" cy="48" r="4.8" fill="#FBBC04"/>
      <text x="46" y="64" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.4" font-weight="700" fill="#174EA6">P1 · Desain</text>
      <text x="46" y="75" text-anchor="middle" font-family="Roboto, sans-serif" font-size="6.6" fill="#5F6368">Gaya &amp; Warna</text>
    </g>

    <!-- Sub-phase P2 -->
    <g id="s04-svg-p2" style="transition:opacity 0.25s ease;">
      <rect x="11" y="88" width="70" height="54" rx="7" fill="#FCE8E6" stroke="#F6AEA9"/>
      <rect x="19" y="96" width="38" height="3.5" rx="1.8" fill="#EA4335"/>
      <rect x="19" y="103" width="52" height="3" rx="1.5" fill="#9AA0A6"/>
      <text x="46" y="121" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.4" font-weight="700" fill="#C5221F">P2 · Data Asli</text>
      <text x="46" y="133" text-anchor="middle" font-family="Roboto, sans-serif" font-size="6.6" fill="#5F6368">0 Lorem Ipsum</text>
    </g>
  </g>

  <path d="M 91 78 L 106 78" stroke="#1A73E8" stroke-width="2.2" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="105,73.5 113,78 105,82.5" fill="#1A73E8"/>

  <!-- Stage Group 2: PHASE 3 APPROVE (sync highlight id="s04-svg-g2") -->
  <g id="s04-svg-g2" style="transition:opacity 0.25s ease;">
    <rect x="115" y="18" width="80" height="120" rx="10" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2"/>
    <text x="155" y="38" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.4" font-weight="700" fill="#B06000">PHASE 3</text>
    <rect x="123" y="47" width="64" height="30" rx="6" fill="#FFFFFF" stroke="#FDE293"/>
    <text x="155" y="60" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.1" fill="#5F6368">Cek Ringkasan</text>
    <text x="155" y="70.5" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.1" fill="#202124" font-weight="700">Desain &amp; Seksi</text>
    <rect x="122" y="86" width="66" height="22" rx="11" fill="#137333"/>
    <text x="155" y="100" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.2" font-weight="700" fill="#FFFFFF">APPROVE &#10003;</text>
    <text x="155" y="124" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.1" fill="#B06000" font-weight="700">Baru Mulai Build!</text>
  </g>

  <path d="M 198 78 L 213 78" stroke="#34A853" stroke-width="2.2" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="212,73.5 220,78 212,82.5" fill="#34A853"/>

  <!-- Stage Group 3: PHASE 4–7 LIVE PORTFOLIO BROWSER (sync highlight id="s04-svg-g3") -->
  <g id="s04-svg-g3" style="transition:opacity 0.25s ease;">
    <rect x="222" y="6" width="214" height="144" rx="11" fill="#FFFFFF" stroke="#34A853" stroke-width="2"/>
    <rect x="222" y="6" width="214" height="22" rx="11" fill="#E6F4EA"/>
    <rect x="222" y="18" width="214" height="10" fill="#E6F4EA"/>
    <circle cx="233" cy="17" r="2.7" fill="#EA4335"/><circle cx="241.5" cy="17" r="2.7" fill="#FBBC04"/><circle cx="250" cy="17" r="2.7" fill="#34A853"/>
    <rect x="259" y="10.5" width="54" height="13" rx="6.5" fill="#137333"/>
    <text x="286" y="19.3" text-anchor="middle" font-family="Poppins, sans-serif" font-size="6.8" font-weight="700" fill="#FFFFFF">PHASE 4–7</text>
    <text x="373" y="19.8" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.2" font-weight="700" fill="#137333">&#128274; yourname.vercel.app</text>

    <!-- Crisp mini Hero inside live portfolio -->
    <rect x="231" y="33" width="196" height="28" rx="6.5" fill="#F8FAFF" stroke="#C6DAFC"/>
    <circle cx="247" cy="47" r="9.5" fill="url(#s04Av)"/>
    <text x="247" y="49.8" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7" font-weight="700" fill="#FFFFFF">NP</text>
    <rect x="262" y="40" width="76" height="5" rx="2.5" fill="#202124"/>
    <rect x="262" y="49" width="52" height="4" rx="2" fill="#1A73E8"/>
    <rect x="368" y="40" width="50" height="14" rx="7" fill="#137333"/>
    <text x="393" y="49.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="6.8" font-weight="700" fill="#FFFFFF">Projects</text>

    <!-- 2x2 Explicit Phase 4, 5, 6, 7 Tiles (individually synced!) -->
    <g id="s04-svg-p4" style="transition:opacity 0.25s ease;">
      <rect x="231" y="66" width="95" height="26" rx="5.5" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.2"/>
      <text x="278.5" y="77" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.2" font-weight="700" fill="#174EA6">PHASE 4 · AI Build</text>
      <text x="278.5" y="87" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="6.4" fill="#5F6368">HTML, CSS &amp; JS</text>
    </g>

    <g id="s04-svg-p5" style="transition:opacity 0.25s ease;">
      <rect x="332" y="66" width="95" height="26" rx="5.5" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.2"/>
      <text x="379.5" y="77" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.2" font-weight="700" fill="#B06000">PHASE 5 · Cek HP</text>
      <text x="379.5" y="87" text-anchor="middle" font-family="Roboto, sans-serif" font-size="6.5" fill="#5F6368">375px &amp; 0 Error &#10003;</text>
    </g>

    <g id="s04-svg-p6" style="transition:opacity 0.25s ease;">
      <rect x="231" y="96" width="95" height="26" rx="5.5" fill="#F1F3F4" stroke="#5F6368" stroke-width="1.2"/>
      <text x="278.5" y="107" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.2" font-weight="700" fill="#202124">PHASE 6 · GitHub</text>
      <text x="278.5" y="117" text-anchor="middle" font-family="Roboto, sans-serif" font-size="6.5" fill="#5F6368">Upload Kode Aman</text>
    </g>

    <g id="s04-svg-p7" style="transition:opacity 0.25s ease;">
      <rect x="332" y="96" width="95" height="26" rx="5.5" fill="#E6F4EA" stroke="#34A853" stroke-width="1.2"/>
      <text x="379.5" y="107" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.2" font-weight="700" fill="#137333">PHASE 7 · Vercel</text>
      <text x="379.5" y="117" text-anchor="middle" font-family="Roboto, sans-serif" font-size="6.5" fill="#137333">Live HTTPS Gratis &#10003;</text>
    </g>

    <!-- Bottom success strip -->
    <rect x="231" y="126" width="196" height="19" rx="6" fill="#E6F4EA"/>
    <text x="329" y="138.3" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.8" font-weight="700" fill="#137333">&#10003; Rapi, 100% Data Asli, &amp; Siap Pajang</text>
  </g>
</svg>
"""

# =============================================================================
# S06 · 3 CORE LAYERS RICH PORTFOLIO TRANSFORMATION ILLUSTRATIONS
# =============================================================================

SVG_S06_HTML = """
<svg viewBox="0 0 280 156" style="width:100%; height:auto; max-height:196px; display:block;" role="img" aria-label="Ilustrasi kerangka struktur HTML5 halaman portfolio">
  <!-- Browser window frame -->
  <rect x="4" y="4" width="272" height="148" rx="11" fill="#FFFFFF" stroke="#4285F4" stroke-width="1.6"/>
  <rect x="4" y="4" width="272" height="22" rx="11" fill="#E8F0FE"/>
  <rect x="4" y="16" width="272" height="10" fill="#E8F0FE"/>
  <circle cx="16" cy="15" r="3" fill="#EA4335"/><circle cx="26" cy="15" r="3" fill="#FBBC04"/><circle cx="36" cy="15" r="3" fill="#34A853"/>
  <text x="148" y="18.2" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" font-weight="700" fill="#174EA6">index.html &middot; Kerangka Isi</text>

  <!-- Header / Nav skeleton -->
  <rect x="14" y="33" width="252" height="19" rx="5" fill="#F8FAFF" stroke="#C6DAFC"/>
  <rect x="20" y="37" width="44" height="11" rx="3" fill="#D2E3FC"/>
  <text x="42" y="45" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.2" font-weight="700" fill="#174EA6">&lt;nav&gt;</text>
  <text x="258" y="45.5" text-anchor="end" font-family="Roboto, sans-serif" font-size="7.6" fill="#5F6368">About &middot; Projects &middot; Contact</text>

  <!-- Hero skeleton -->
  <rect x="14" y="57" width="252" height="44" rx="6" fill="#F8FAFF" stroke="#4285F4" stroke-dasharray="3 2"/>
  <circle cx="36" cy="79" r="13" fill="#E8F0FE" stroke="#4285F4" stroke-dasharray="2.5 2"/>
  <text x="36" y="82" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7" font-weight="700" fill="#1A73E8">&lt;img&gt;</text>
  <text x="58" y="71" font-family="Roboto Mono, monospace" font-size="8.5" font-weight="700" fill="#174EA6">&lt;h1&gt; Nama &amp; Profesi</text>
  <text x="58" y="83" font-family="Roboto Mono, monospace" font-size="7.6" fill="#5F6368">&lt;p&gt; Tagline &amp; Bio Singkat</text>
  <rect x="58" y="87" width="76" height="10" rx="3" fill="#FFFFFF" stroke="#4285F4"/>
  <text x="96" y="94.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="6.8" font-weight="700" fill="#1A73E8">&lt;button&gt; Proyek</text>

  <!-- 2 Project cards skeleton -->
  <rect x="14" y="106" width="122" height="24" rx="5" fill="#E8F0FE" stroke="#C6DAFC"/>
  <text x="75" y="121" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" font-weight="700" fill="#174EA6">&lt;article&gt; Proyek 1</text>
  <rect x="144" y="106" width="122" height="24" rx="5" fill="#E8F0FE" stroke="#C6DAFC"/>
  <text x="205" y="121" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" font-weight="700" fill="#174EA6">&lt;article&gt; Proyek 2</text>

  <!-- Footer skeleton -->
  <text x="140" y="144" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.4" fill="#5F6368">&lt;footer&gt; Email &middot; LinkedIn &middot; GitHub</text>
</svg>
"""

SVG_S06_CSS = """
<svg viewBox="0 0 280 156" style="width:100%; height:auto; max-height:196px; display:block;" role="img" aria-label="Ilustrasi CSS3 styling warna, tipografi, dan layout responsif laptop ke HP">
  <defs>
    <linearGradient id="cssAv" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1A73E8"/><stop offset="100%" stop-color="#34A853"/>
    </linearGradient>
  </defs>
  <rect x="4" y="4" width="272" height="148" rx="11" fill="#FFFFFF" stroke="#EA4335" stroke-width="1.6"/>
  <!-- Top style token bar -->
  <rect x="4" y="4" width="272" height="28" rx="11" fill="#FCE8E6"/>
  <rect x="4" y="20" width="272" height="12" fill="#FCE8E6"/>
  <circle cx="20" cy="18" r="6" fill="#1A73E8" stroke="#FFFFFF" stroke-width="1.4"/>
  <circle cx="35" cy="18" r="6" fill="#34A853" stroke="#FFFFFF" stroke-width="1.4"/>
  <circle cx="50" cy="18" r="6" fill="#202124" stroke="#FFFFFF" stroke-width="1.4"/>
  <circle cx="65" cy="18" r="6" fill="#FBBC04" stroke="#FFFFFF" stroke-width="1.4"/>
  <rect x="82" y="10" width="66" height="16" rx="8" fill="#FFFFFF" stroke="#F6AEA9"/>
  <text x="115" y="20.8" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.8" font-weight="700" fill="#202124">Aa Poppins</text>
  <rect x="155" y="10" width="110" height="16" rx="8" fill="#FFFFFF" stroke="#F6AEA9"/>
  <text x="210" y="20.8" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.4" font-weight="700" fill="#C5221F">style.css &middot; Layout</text>

  <!-- Left: Styled Laptop Preview -->
  <rect x="13" y="41" width="146" height="101" rx="8" fill="#F8FAFF" stroke="#C6DAFC" stroke-width="1.4"/>
  <text x="86" y="54" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.8" font-weight="700" fill="#174EA6">Laptop &middot; 3 Kolom Rapi</text>
  <!-- Styled mini hero inside laptop -->
  <rect x="20" y="60" width="132" height="32" rx="6" fill="#FFFFFF" stroke="#D2E3FC"/>
  <circle cx="35" cy="76" r="9" fill="url(#cssAv)"/>
  <rect x="49" y="69" width="54" height="5.5" rx="2.5" fill="#202124"/>
  <rect x="49" y="78" width="38" height="4" rx="2" fill="#8AB4F8"/>
  <rect x="112" y="70" width="34" height="12" rx="6" fill="#1A73E8"/>
  <!-- 3 styled project cards -->
  <rect x="20" y="98" width="40" height="36" rx="5" fill="#E8F0FE" stroke="#4285F4"/>
  <rect x="25" y="104" width="24" height="4" rx="2" fill="#1A73E8"/>
  <rect x="25" y="112" width="30" height="3.5" rx="1.5" fill="#8AB4F8"/>
  <rect x="66" y="98" width="40" height="36" rx="5" fill="#E6F4EA" stroke="#34A853"/>
  <rect x="71" y="104" width="24" height="4" rx="2" fill="#137333"/>
  <rect x="71" y="112" width="30" height="3.5" rx="1.5" fill="#81C995"/>
  <rect x="112" y="98" width="40" height="36" rx="5" fill="#FEF7E0" stroke="#FBBC04"/>
  <rect x="117" y="104" width="24" height="4" rx="2" fill="#B06000"/>
  <rect x="117" y="112" width="30" height="3.5" rx="1.5" fill="#FDE293"/>

  <!-- Responsive arrow -->
  <path d="M 164 91 L 185 91" stroke="#EA4335" stroke-width="2" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="184,86.5 192,91 184,95.5" fill="#EA4335"/>

  <!-- Right: Sleek Smartphone Mockup -->
  <rect x="196" y="39" width="70" height="105" rx="12" fill="#202124"/>
  <rect x="220" y="43" width="22" height="3" rx="1.5" fill="#5F6368"/>
  <rect x="201" y="49" width="60" height="89" rx="7" fill="#FFFFFF"/>
  <text x="231" y="61" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.2" font-weight="700" fill="#137333">HP 375px &#10003;</text>
  <rect x="206" y="66" width="50" height="18" rx="4" fill="#F8FAFF" stroke="#C6DAFC"/>
  <circle cx="215" cy="75" r="5" fill="url(#cssAv)"/>
  <rect x="223" y="71.5" width="26" height="3.5" rx="1.5" fill="#202124"/>
  <rect x="223" y="77" width="18" height="2.8" rx="1.4" fill="#8AB4F8"/>
  <rect x="206" y="88" width="50" height="13" rx="4" fill="#E8F0FE" stroke="#4285F4"/>
  <text x="231" y="97" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="6.6" font-weight="700" fill="#174EA6">Proyek 1</text>
  <rect x="206" y="104" width="50" height="13" rx="4" fill="#E6F4EA" stroke="#34A853"/>
  <text x="231" y="113" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="6.6" font-weight="700" fill="#137333">Proyek 2</text>
  <rect x="206" y="120" width="50" height="13" rx="4" fill="#FEF7E0" stroke="#FBBC04"/>
  <text x="231" y="129" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="6.6" font-weight="700" fill="#B06000">1 Kolom</text>
</svg>
"""

SVG_S06_JS = """
<svg viewBox="0 0 280 156" style="width:100%; height:auto; max-height:196px; display:block;" role="img" aria-label="Ilustrasi interaksi JavaScript: toggle Dark Mode dan tombol Salin Email">
  <rect x="4" y="4" width="272" height="148" rx="11" fill="#FFFFFF" stroke="#FBBC04" stroke-width="1.6"/>
  <rect x="4" y="4" width="272" height="24" rx="11" fill="#FEF7E0"/>
  <rect x="4" y="17" width="272" height="11" fill="#FEF7E0"/>
  <text x="140" y="19.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" font-weight="700" fill="#B06000">script.js &middot; Klik &rarr; Halaman Bereaksi!</text>

  <!-- ACTION 1: DARK MODE SWITCH -->
  <rect x="13" y="36" width="102" height="48" rx="8" fill="#FFFDF5" stroke="#FDE293" stroke-width="1.3"/>
  <text x="64" y="50" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.6" font-weight="700" fill="#5F6368">1. Klik Toggle</text>
  <!-- Toggle Pill -->
  <rect x="29" y="56" width="62" height="20" rx="10" fill="#202124"/>
  <circle cx="41" cy="66" r="7" fill="#FBBC04"/>
  <text x="72" y="69.5" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#FFFFFF">&#9790;</text>
  <!-- Little click cursor -->
  <polygon points="88,71 88,82 92,79 96,83 98,81 94,77 98,75" fill="#1A73E8" stroke="#FFFFFF" stroke-width="0.9"/>

  <path d="M 120 60 L 144 60" stroke="#B06000" stroke-width="2" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="143,55.5 151,60 143,64.5" fill="#B06000"/>

  <!-- Dark Mode Result Card -->
  <rect x="155" y="36" width="112" height="48" rx="8" fill="#202124" stroke="#5F6368" stroke-width="1.5"/>
  <circle cx="171" cy="52" r="7" fill="#4285F4"/>
  <rect x="183" y="47" width="48" height="4.5" rx="2" fill="#FFFFFF"/>
  <rect x="183" y="54" width="34" height="3.5" rx="1.5" fill="#8AB4F8"/>
  <rect x="165" y="65" width="92" height="13" rx="6.5" fill="#303134" stroke="#FBBC04" stroke-width="0.9"/>
  <text x="211" y="74" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.4" font-weight="700" fill="#FDD663">&#9790; Tema Gelap Aktif &#10003;</text>

  <!-- ACTION 2: COPY EMAIL BUTTON -->
  <rect x="13" y="94" width="102" height="48" rx="8" fill="#F8FAFF" stroke="#C6DAFC" stroke-width="1.3"/>
  <text x="64" y="108" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.6" font-weight="700" fill="#5F6368">2. Click Button</text>
  <rect x="23" y="114" width="80" height="20" rx="7" fill="#1A73E8"/>
  <text x="63" y="127" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.8" font-weight="700" fill="#FFFFFF">&#128203; Salin Email</text>
  <polygon points="94,129 94,140 98,137 102,141 104,139 100,135 104,133" fill="#202124" stroke="#FFFFFF" stroke-width="0.9"/>

  <path d="M 120 118 L 144 118" stroke="#137333" stroke-width="2" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="143,113.5 151,118 143,122.5" fill="#137333"/>

  <!-- Toast Notification Result -->
  <rect x="155" y="94" width="112" height="48" rx="8" fill="#E6F4EA" stroke="#34A853" stroke-width="1.6"/>
  <circle cx="171" cy="112" r="8" fill="#34A853"/>
  <text x="171" y="115.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9.5" font-weight="700" fill="#FFFFFF">&#10003;</text>
  <text x="184" y="112" font-family="Poppins, sans-serif" font-size="8.4" font-weight="700" fill="#137333">Email Disalin!</text>
  <text x="184" y="123" font-family="Roboto, sans-serif" font-size="7.2" fill="#3C4043">Siap di-paste 1 klik</text>
  <rect x="165" y="130" width="92" height="5" rx="2.5" fill="#A8DAB5"/>
  <rect x="165" y="130" width="64" height="5" rx="2.5" fill="#34A853"/>
</svg>
"""

# =============================================================================
# S06 ★ SIMPLIFIED SYSTEM ARCHITECTURE: FILES -> BROWSER -> GITHUB -> VERCEL
# =============================================================================

SVG_ARCH_WEB_SIMPLE = """
<svg viewBox="0 0 1040 264" style="width:100%; height:auto; max-height:268px; display:block;" role="img" aria-label="Arsitektur interaktif website portfolio dari folder laptop, browser lokal, repositori GitHub, hingga online gratis di Vercel">
  <defs>
    <linearGradient id="archAv" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1A73E8"/><stop offset="100%" stop-color="#34A853"/>
    </linearGradient>
  </defs>

  <!-- STEP 1: LOCAL FOLDER & 4 FILES -->
  <g id="arch-s0" onclick="selectArchStep(0, true)" style="cursor:pointer; transition:opacity 0.25s ease;">
    <rect x="6" y="6" width="224" height="252" rx="14" fill="#F8FAFF" stroke="#4285F4" stroke-width="2"/>
    <rect x="6" y="6" width="224" height="34" rx="14" fill="#4285F4"/>
    <rect x="6" y="26" width="224" height="14" fill="#4285F4"/>
    <!-- Folder icon -->
    <path d="M 22 18 L 28 18 L 30 20 L 38 20 L 38 29 L 22 29 Z" fill="#FFFFFF" opacity="0.92"/>
    <text x="128" y="28" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11.8" font-weight="700" fill="#FFFFFF">1. FOLDER DI LAPTOP</text>

    <!-- Breadcrumb strip -->
    <rect x="18" y="48" width="200" height="21" rx="6" fill="#E8F0FE"/>
    <text x="27" y="62" font-family="Roboto Mono, monospace" font-size="9.4" font-weight="700" fill="#174EA6">portfolio/</text>
    <text x="209" y="62" text-anchor="end" font-family="Roboto, sans-serif" font-size="8.6" font-weight="700" fill="#1A73E8">4 item &middot; &lt;2 MB</text>

    <!-- 4 color-coded file items -->
    <rect x="18" y="75" width="200" height="33" rx="7" fill="#FFFFFF" stroke="#4285F4" stroke-width="1.3"/>
    <rect x="24" y="83" width="32" height="17" rx="4" fill="#E8F0FE"/>
    <text x="40" y="94.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" font-weight="700" fill="#174EA6">HTML</text>
    <text x="63" y="90" font-family="Roboto Mono, monospace" font-size="10.2" font-weight="700" fill="#202124">index.html</text>
    <text x="63" y="102" font-family="Roboto, sans-serif" font-size="8.8" fill="#5F6368">Struktur &amp; isi teks</text>

    <rect x="18" y="113" width="200" height="33" rx="7" fill="#FFFFFF" stroke="#EA4335" stroke-width="1.3"/>
    <rect x="24" y="121" width="32" height="17" rx="4" fill="#FCE8E6"/>
    <text x="40" y="132.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" font-weight="700" fill="#C5221F">CSS</text>
    <text x="63" y="128" font-family="Roboto Mono, monospace" font-size="10.2" font-weight="700" fill="#202124">style.css</text>
    <text x="63" y="140" font-family="Roboto, sans-serif" font-size="8.8" fill="#5F6368">Warna, font, layout HP</text>

    <rect x="18" y="151" width="200" height="33" rx="7" fill="#FFFFFF" stroke="#FBBC04" stroke-width="1.3"/>
    <rect x="24" y="159" width="32" height="17" rx="4" fill="#FEF7E0"/>
    <text x="40" y="170.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" font-weight="700" fill="#B06000">JS</text>
    <text x="63" y="166" font-family="Roboto Mono, monospace" font-size="10.2" font-weight="700" fill="#202124">script.js</text>
    <text x="63" y="178" font-family="Roboto, sans-serif" font-size="8.8" fill="#5F6368">Dark mode &amp; salin email</text>

    <rect x="18" y="189" width="200" height="33" rx="7" fill="#FFFFFF" stroke="#34A853" stroke-width="1.3"/>
    <rect x="24" y="197" width="32" height="17" rx="4" fill="#E6F4EA"/>
    <text x="40" y="208.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" font-weight="700" fill="#137333">IMG</text>
    <text x="63" y="204" font-family="Roboto Mono, monospace" font-size="10.2" font-weight="700" fill="#202124">assets/</text>
    <text x="63" y="216" font-family="Roboto, sans-serif" font-size="8.8" fill="#5F6368">foto.jpg &amp; gambar proyek</text>

    <rect x="18" y="229" width="200" height="20" rx="10" fill="#E8F0FE"/>
    <text x="118" y="242" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#174EA6">Disusun lewat ChatGPT / Gemini / Claude</text>
  </g>

  <!-- CONNECTOR 1 -> 2 -->
  <g id="arch-c0" style="transition:opacity 0.25s ease;">
    <rect x="234" y="106" width="42" height="16" rx="8" fill="#E8F0FE"/>
    <text x="255" y="117" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.8" font-weight="700" fill="#174EA6">Klik 2x</text>
    <path d="M 235 132 L 266 132" stroke="#1A73E8" stroke-width="2.6" stroke-dasharray="5 3" class="anim-flow"/>
    <polygon points="264,126 276,132 264,138" fill="#1A73E8"/>
  </g>

  <!-- STEP 2: BROWSER PREVIEW (DESKTOP + HP 375px) -->
  <g id="arch-s1" onclick="selectArchStep(1, true)" style="cursor:pointer; transition:opacity 0.25s ease;">
    <rect x="280" y="6" width="232" height="252" rx="14" fill="#F8F9FA" stroke="#202124" stroke-width="2"/>
    <rect x="280" y="6" width="232" height="34" rx="14" fill="#202124"/>
    <rect x="280" y="26" width="232" height="14" fill="#202124"/>
    <circle cx="295" cy="23" r="3.2" fill="#EA4335"/><circle cx="305" cy="23" r="3.2" fill="#FBBC04"/><circle cx="315" cy="23" r="3.2" fill="#34A853"/>
    <text x="410" y="28" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11.8" font-weight="700" fill="#FFFFFF">2. BROWSER LOKAL</text>

    <!-- Mini live browser mockup -->
    <rect x="292" y="48" width="208" height="84" rx="9" fill="#FFFFFF" stroke="#DADCE0" stroke-width="1.3"/>
    <rect x="292" y="48" width="208" height="18" rx="9" fill="#F1F3F4"/><rect x="292" y="58" width="208" height="8" fill="#F1F3F4"/>
    <text x="396" y="60.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" font-weight="700" fill="#3C4043">file:///portfolio/index.html</text>
    <!-- Rendered mini website inside browser -->
    <circle cx="314" cy="86" r="10.5" fill="url(#archAv)"/>
    <text x="314" y="89.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.4" font-weight="700" fill="#FFFFFF">NP</text>
    <rect x="331" y="77" width="84" height="6" rx="3" fill="#202124"/>
    <rect x="331" y="87" width="60" height="4.5" rx="2" fill="#1A73E8"/>
    <rect x="444" y="79" width="46" height="14" rx="7" fill="#137333"/>
    <text x="467" y="88.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="6.8" font-weight="700" fill="#FFFFFF">Projects</text>
    <rect x="303" y="105" width="58" height="19" rx="4" fill="#E8F0FE" stroke="#C6DAFC"/>
    <rect x="367" y="105" width="58" height="19" rx="4" fill="#E6F4EA" stroke="#A8DAB5"/>
    <rect x="431" y="105" width="58" height="19" rx="4" fill="#FEF7E0" stroke="#FDE293"/>

    <!-- Responsive comparison box (Laptop vs HP 375px) -->
    <rect x="292" y="140" width="208" height="82" rx="9" fill="#E6F4EA" stroke="#34A853" stroke-width="1.4"/>
    <text x="396" y="156" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9.6" font-weight="700" fill="#137333">Cek Chrome / Edge / Safari:</text>
    <!-- Mini Laptop -->
    <rect x="304" y="164" width="96" height="48" rx="6" fill="#FFFFFF" stroke="#A8DAB5"/>
    <text x="352" y="177" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#202124">Laptop (3 Kolom)</text>
    <rect x="313" y="184" width="23" height="20" rx="3" fill="#E8F0FE" stroke="#4285F4"/>
    <rect x="340" y="184" width="23" height="20" rx="3" fill="#E6F4EA" stroke="#34A853"/>
    <rect x="367" y="184" width="23" height="20" rx="3" fill="#FEF7E0" stroke="#FBBC04"/>
    <!-- Mini Phone -->
    <rect x="410" y="164" width="78" height="48" rx="6" fill="#202124"/>
    <rect x="415" y="168" width="68" height="40" rx="4" fill="#FFFFFF"/>
    <text x="449" y="179.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.2" font-weight="700" fill="#137333">HP 375px &#10003;</text>
    <rect x="424" y="184" width="50" height="8" rx="2" fill="#E8F0FE" stroke="#4285F4"/>
    <rect x="424" y="195" width="50" height="8" rx="2" fill="#E6F4EA" stroke="#34A853"/>

    <rect x="292" y="229" width="208" height="20" rx="10" fill="#E8EAED"/>
    <text x="396" y="242" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#202124">0 Server &middot; 0 Install &middot; 0 Error Console</text>
  </g>

  <!-- CONNECTOR 2 -> 3 -->
  <g id="arch-c1" style="transition:opacity 0.25s ease;">
    <rect x="516" y="106" width="44" height="16" rx="8" fill="#FEF7E0"/>
    <text x="538" y="117" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.8" font-weight="700" fill="#B06000">Upload</text>
    <path d="M 517 132 L 548 132" stroke="#B06000" stroke-width="2.6" stroke-dasharray="5 3" class="anim-flow"/>
    <polygon points="546,126 558,132 546,138" fill="#B06000"/>
  </g>

  <!-- STEP 3: GITHUB REPOSITORY -->
  <g id="arch-s2" onclick="selectArchStep(2, true)" style="cursor:pointer; transition:opacity 0.25s ease;">
    <rect x="562" y="6" width="212" height="252" rx="14" fill="#FEFBF0" stroke="#FBBC04" stroke-width="2"/>
    <rect x="562" y="6" width="212" height="34" rx="14" fill="#FBBC04"/>
    <rect x="562" y="26" width="212" height="14" fill="#FBBC04"/>
    <!-- Geometric Git branch mark -->
    <circle cx="580" cy="18" r="2.5" fill="#202124"/><circle cx="580" cy="28" r="2.5" fill="#202124"/><circle cx="589" cy="23" r="2.5" fill="#202124"/>
    <path d="M 580 20.5 L 580 25.5 M 582 23 L 586.5 23" stroke="#202124" stroke-width="1.6"/>
    <text x="677" y="28" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11.8" font-weight="700" fill="#202124">3. GITHUB (SIMPAN)</text>

    <!-- Repo header box -->
    <rect x="574" y="48" width="188" height="36" rx="8" fill="#FFFFFF" stroke="#FDE293" stroke-width="1.4"/>
    <text x="583" y="63" font-family="Roboto Mono, monospace" font-size="9.4" font-weight="700" fill="#174EA6">kamu/portfolio</text>
    <rect x="716" y="53" width="38" height="14" rx="7" fill="#E6F4EA"/>
    <text x="735" y="63" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.4" font-weight="700" fill="#137333">Public</text>
    <text x="583" y="77" font-family="Roboto Mono, monospace" font-size="8.4" fill="#5F6368">branch: main &middot; 4 files</text>

    <!-- Commit version timeline -->
    <rect x="574" y="92" width="188" height="76" rx="9" fill="#FFFFFF" stroke="#FDE293" stroke-width="1.4"/>
    <text x="585" y="108" font-family="Poppins, sans-serif" font-size="9.2" font-weight="700" fill="#B06000">Riwayat Versi Aman:</text>
    <line x1="592" y1="120" x2="592" y2="156" stroke="#FBBC04" stroke-width="2"/>
    <circle cx="592" cy="121" r="3.5" fill="#34A853"/>
    <text x="603" y="124" font-family="Roboto, sans-serif" font-size="8.8" font-weight="700" fill="#202124">v1.0 Upload awal (4 file)</text>
    <circle cx="592" cy="138" r="3.5" fill="#4285F4"/>
    <text x="603" y="141" font-family="Roboto, sans-serif" font-size="8.8" fill="#3C4043">v1.1 Rapikan layar HP</text>
    <circle cx="592" cy="155" r="3.5" fill="#FBBC04"/>
    <text x="603" y="158" font-family="Roboto, sans-serif" font-size="8.8" fill="#3C4043">v1.2 Tambah proyek baru</text>

    <!-- Upload method card -->
    <rect x="574" y="175" width="188" height="47" rx="9" fill="#FFFFFF" stroke="#DADCE0" stroke-width="1.3"/>
    <text x="668" y="194" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10.4" font-weight="700" fill="#1A73E8">Drag &amp; Drop / Push</text>
    <text x="668" y="211" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.2" fill="#3C4043">Tanpa terminal rumit &middot; Gratis</text>

    <rect x="574" y="229" width="188" height="20" rx="10" fill="#FEF7E0"/>
    <text x="668" y="242" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#B06000">Cloud Backup &middot; 0 Data Rahasia</text>
  </g>

  <!-- CONNECTOR 3 -> 4 -->
  <g id="arch-c2" style="transition:opacity 0.25s ease;">
    <rect x="778" y="106" width="44" height="16" rx="8" fill="#E6F4EA"/>
    <text x="800" y="117" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.8" font-weight="700" fill="#137333">Auto 30s</text>
    <path d="M 779 132 L 810 132" stroke="#34A853" stroke-width="2.6" stroke-dasharray="5 3" class="anim-flow"/>
    <polygon points="808,126 820,132 808,138" fill="#34A853"/>
  </g>

  <!-- STEP 4: VERCEL LIVE HTTPS -->
  <g id="arch-s3" onclick="selectArchStep(3, true)" style="cursor:pointer; transition:opacity 0.25s ease;">
    <rect x="824" y="6" width="210" height="252" rx="14" fill="#F4FBF6" stroke="#34A853" stroke-width="2"/>
    <rect x="824" y="6" width="210" height="34" rx="14" fill="#34A853"/>
    <rect x="824" y="26" width="210" height="14" fill="#34A853"/>
    <!-- Clean geometric triangle mark -->
    <polygon points="846,16 854,29 838,29" fill="#FFFFFF"/>
    <text x="938" y="28" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11.8" font-weight="700" fill="#FFFFFF">4. VERCEL (LIVE!)</text>

    <!-- Auto-Deploy config card -->
    <rect x="836" y="48" width="186" height="58" rx="9" fill="#FFFFFF" stroke="#A8DAB5" stroke-width="1.4"/>
    <circle cx="850" cy="64" r="4" fill="#34A853"/>
    <text x="860" y="67.5" font-family="Poppins, sans-serif" font-size="9.8" font-weight="700" fill="#137333">Auto-Deploy &middot; 30 dtk</text>
    <text x="846" y="84" font-family="Roboto Mono, monospace" font-size="8.4" fill="#3C4043">Preset: Other &middot; Build: Kosong</text>
    <text x="846" y="98" font-family="Roboto, sans-serif" font-size="8.4" fill="#5F6368">Tiap update GitHub &rarr; auto live!</text>

    <!-- Live HTTPS dark green showcase card -->
    <rect x="836" y="114" width="186" height="108" rx="11" fill="#137333"/>
    <rect x="846" y="124" width="166" height="24" rx="12" fill="#0D5524"/>
    <text x="929" y="139.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.6" font-weight="700" fill="#FFFFFF">&#128274; yourname.vercel.app</text>
    <!-- Mini live preview bar -->
    <rect x="848" y="155" width="162" height="32" rx="6" fill="#FFFFFF" opacity="0.14"/>
    <circle cx="863" cy="171" r="8" fill="#81C995"/>
    <rect x="876" y="164" width="66" height="5" rx="2.5" fill="#FFFFFF"/>
    <rect x="876" y="173" width="44" height="4" rx="2" fill="#CEEAD6"/>
    <rect x="962" y="165" width="40" height="12" rx="6" fill="#FBBC04"/>
    <text x="982" y="173.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="6.8" font-weight="700" fill="#202124">LIVE</text>
    <!-- Visitors row -->
    <text x="929" y="203" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9.4" font-weight="700" fill="#FFFFFF">Bisa dibuka HR &amp; Klien</text>
    <text x="929" y="216" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8.4" fill="#CEEAD6">Laptop &amp; HP &middot; 24 Jam &middot; Gratis</text>

    <rect x="836" y="229" width="186" height="20" rx="10" fill="#E6F4EA"/>
    <text x="929" y="242" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#137333">Siap Pajang di CV &amp; LinkedIn &#10003;</text>
  </g>
</svg>
"""

# =============================================================================
# S10 · PROJECT P-A-R BEFORE VS AFTER MOCKUP CARDS
# =============================================================================

SVG_S11_WEAK_CARD = """
<svg viewBox="0 0 430 142" style="width:100%; height:auto; max-height:185px; display:block;" role="img" aria-label="Mockup kartu proyek website portfolio yang lemah dan terlalu singkat">
  <rect x="4" y="4" width="422" height="134" rx="12" fill="#FFFFFF" stroke="#F6AEA9" stroke-width="1.6"/>
  <rect x="18" y="18" width="128" height="106" rx="8" fill="#F1F3F4" stroke="#DADCE0" stroke-dasharray="4 3"/>
  <circle cx="82" cy="62" r="18" fill="#E8EAED"/>
  <text x="82" y="68" text-anchor="middle" font-family="Poppins, sans-serif" font-size="16" font-weight="700" fill="#9AA0A6">?</text>
  <text x="82" y="98" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8.8" fill="#80868B">Tanpa Preview / Link</text>

  <text x="162" y="36" font-family="Poppins, sans-serif" font-size="13.5" font-weight="700" fill="#202124">Website Portfolio Pribadi</text>
  <text x="162" y="56" font-family="Roboto, sans-serif" font-size="10.2" fill="#5F6368">"Saya membuat website portfolio pribadi</text>
  <text x="162" y="71" font-family="Roboto, sans-serif" font-size="10.2" fill="#5F6368">pakai AI supaya bisa dilihat orang lain."</text>

  <rect x="162" y="88" width="80" height="20" rx="10" fill="#FCE8E6" stroke="#F6AEA9"/>
  <text x="202" y="101" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.3" font-weight="700" fill="#C5221F">&#10005; No Problem</text>
  <rect x="248" y="88" width="80" height="20" rx="10" fill="#FCE8E6" stroke="#F6AEA9"/>
  <text x="288" y="101" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.3" font-weight="700" fill="#C5221F">&#10005; No Impact</text>
  <rect x="334" y="88" width="76" height="20" rx="10" fill="#FCE8E6" stroke="#F6AEA9"/>
  <text x="372" y="101" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.3" font-weight="700" fill="#C5221F">&#10005; No Link</text>
</svg>
"""

SVG_S11_STRONG_CARD = """
<svg viewBox="0 0 430 142" style="width:100%; height:auto; max-height:185px; display:block;" role="img" aria-label="Mockup kartu proyek website portfolio kuat memakai format Problem Action Result">
  <rect x="4" y="4" width="422" height="134" rx="12" fill="#FFFFFF" stroke="#34A853" stroke-width="1.8"/>
  <rect x="16" y="16" width="128" height="110" rx="8" fill="#F8FAFF" stroke="#C6DAFC"/>
  <rect x="16" y="16" width="128" height="18" rx="8" fill="#1A73E8"/>
  <rect x="16" y="26" width="128" height="8" fill="#1A73E8"/>
  <text x="80" y="28.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.6" font-weight="700" fill="#FFFFFF">PORTFOLIO LIVE DEMO</text>
  <!-- Mini Portfolio Preview inside thumbnail -->
  <circle cx="40" cy="54" r="11" fill="#4285F4"/>
  <text x="40" y="57.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.5" font-weight="700" fill="#FFFFFF">NP</text>
  <rect x="57" y="45" width="72" height="7" rx="3.5" fill="#202124"/>
  <rect x="57" y="56" width="52" height="5" rx="2.5" fill="#8AB4F8"/>
  <rect x="24" y="72" width="52" height="24" rx="5" fill="#FFFFFF" stroke="#C6DAFC"/>
  <rect x="30" y="78" width="32" height="4.5" rx="2" fill="#1A73E8"/>
  <rect x="30" y="86" width="40" height="4" rx="2" fill="#DADCE0"/>
  <rect x="82" y="72" width="54" height="24" rx="5" fill="#FFFFFF" stroke="#A8DAB5"/>
  <rect x="88" y="78" width="34" height="4.5" rx="2" fill="#34A853"/>
  <rect x="88" y="86" width="42" height="4" rx="2" fill="#DADCE0"/>
  <rect x="24" y="103" width="112" height="16" rx="8" fill="#E6F4EA" stroke="#34A853"/>
  <text x="80" y="114" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.5" font-weight="700" fill="#137333">Live HTTPS &#10003;</text>

  <text x="156" y="30" font-family="Poppins, sans-serif" font-size="12.4" font-weight="700" fill="#137333">Personal Website Portfolio (Static AI)</text>
  <rect x="156" y="38" width="22" height="16" rx="4" fill="#FCE8E6"/><text x="167" y="49" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.5" font-weight="700" fill="#C5221F">P</text>
  <text x="184" y="49.5" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">CV PDF 1 halaman sulit menampilkan demo karya.</text>

  <rect x="156" y="60" width="22" height="16" rx="4" fill="#E8F0FE"/><text x="167" y="71" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.5" font-weight="700" fill="#174EA6">A</text>
  <text x="184" y="71.5" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">Design Wizard + HTML/CSS/JS + GitHub &amp; Vercel.</text>

  <rect x="156" y="82" width="22" height="16" rx="4" fill="#E6F4EA"/><text x="167" y="93" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.5" font-weight="700" fill="#137333">R</text>
  <text x="184" y="93.5" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">Live HTTPS 24 jam, mulus di HP 375px &amp; siap CV!</text>

  <rect x="156" y="106" width="68" height="18" rx="9" fill="#E8F0FE"/><text x="190" y="118" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" font-weight="700" fill="#174EA6">HTML/CSS/JS</text>
  <rect x="229" y="106" width="66" height="18" rx="9" fill="#E8F0FE"/><text x="262" y="118" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" font-weight="700" fill="#174EA6">HP 375px</text>
  <rect x="300" y="106" width="48" height="18" rx="9" fill="#E6F4EA"/><text x="324" y="118" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" font-weight="700" fill="#137333">Vercel</text>
  <rect x="353" y="106" width="62" height="18" rx="9" fill="#202124"/><text x="384" y="118" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8" font-weight="700" fill="#FFFFFF">Live &rarr;</text>
</svg>
"""

# =============================================================================
# S11 ★ SIMPLIFIED DESIGN THINKING x PROMPT ARCHITECTURE
# =============================================================================

SVG_ARCH_DT_SIMPLE = """
<svg viewBox="0 0 1040 296" style="width:100%; height:auto; max-height:295px; display:block;" role="img" aria-label="Arsitektur sederhana Design Thinking dan 4 Blok Prompt Wizard">
  <!-- TOP ROW: DESIGN THINKING -->
  <rect x="8" y="6" width="1024" height="132" rx="14" fill="#F8FAFF" stroke="#C6DAFC" stroke-width="1.6"/>
  <text x="24" y="28" font-family="Poppins, sans-serif" font-size="11.5" font-weight="700" fill="#174EA6">ATAS &middot; ALUR DESIGN THINKING (CARA BERPIKIR MANUSIA)</text>

  <rect x="24" y="42" width="178" height="78" rx="10" fill="#FFFFFF" stroke="#4285F4" stroke-width="1.8"/>
  <text x="113" y="66" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11.2" font-weight="700" fill="#174EA6">1. DEFINE STYLE</text>
  <text x="113" y="86" text-anchor="middle" font-family="Roboto, sans-serif" font-size="10.2" fill="#3C4043">Pilih gaya &amp; warna</text>
  <text x="113" y="106" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" font-weight="700" fill="#1A73E8">Phase 1: Desain</text>

  <path d="M 206 81 L 222 81" stroke="#5F6368" stroke-width="2" class="anim-flow" stroke-dasharray="4 2"/><polygon points="220,76 229,81 220,86" fill="#5F6368"/>

  <rect x="232" y="42" width="178" height="78" rx="10" fill="#FFFFFF" stroke="#EA4335" stroke-width="1.8"/>
  <text x="321" y="66" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11.2" font-weight="700" fill="#C5221F">2. EMPATHIZE &amp; DATA</text>
  <text x="321" y="86" text-anchor="middle" font-family="Roboto, sans-serif" font-size="10.2" fill="#3C4043">Pahami HR &amp; biodata</text>
  <text x="321" y="106" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" font-weight="700" fill="#C5221F">Phase 2: Form Data</text>

  <path d="M 414 81 L 430 81" stroke="#5F6368" stroke-width="2" class="anim-flow" stroke-dasharray="4 2"/><polygon points="428,76 437,81 428,86" fill="#5F6368"/>

  <rect x="440" y="42" width="178" height="78" rx="10" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.8"/>
  <text x="529" y="66" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11.5" font-weight="700" fill="#B06000">3. ALIGN</text>
  <text x="529" y="86" text-anchor="middle" font-family="Roboto, sans-serif" font-size="10.2" fill="#202124">Cek ringkasan desain</text>
  <text x="529" y="106" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" font-weight="700" fill="#B06000">Phase 3: APPROVE</text>

  <path d="M 622 81 L 638 81" stroke="#5F6368" stroke-width="2" class="anim-flow" stroke-dasharray="4 2"/><polygon points="636,76 645,81 636,86" fill="#5F6368"/>

  <rect x="648" y="42" width="178" height="78" rx="10" fill="#FFFFFF" stroke="#4285F4" stroke-width="1.8"/>
  <text x="737" y="66" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11.5" font-weight="700" fill="#174EA6">4. PROTOTYPE</text>
  <text x="737" y="86" text-anchor="middle" font-family="Roboto, sans-serif" font-size="10.2" fill="#3C4043">Build HTML/CSS/JS</text>
  <text x="737" y="106" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" font-weight="700" fill="#1A73E8">Phase 4: Build</text>

  <path d="M 830 81 L 846 81" stroke="#137333" stroke-width="2" class="anim-flow" stroke-dasharray="4 2"/><polygon points="844,76 853,81 844,86" fill="#137333"/>

  <rect x="856" y="42" width="160" height="78" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/>
  <text x="936" y="66" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11.5" font-weight="700" fill="#137333">5. TEST &amp; LIVE</text>
  <text x="936" y="86" text-anchor="middle" font-family="Roboto, sans-serif" font-size="10.2" fill="#202124">Cek HP &amp; Publish</text>
  <text x="936" y="106" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" font-weight="700" fill="#137333">Phase 5–7 Live!</text>

  <!-- BOTTOM ROW: 4 SIMPLE PROMPT BLOCKS -->
  <rect x="8" y="152" width="1024" height="136" rx="14" fill="#F8F9FA" stroke="#DADCE0" stroke-width="1.6"/>
  <text x="24" y="174" font-family="Poppins, sans-serif" font-size="11.5" font-weight="700" fill="#202124">BAWAH &middot; 4 BLOK UTAMA PROMPT WIZARD (YANG MEMBUAT OUTPUT AI RAPI)</text>

  <rect x="24" y="188" width="182" height="84" rx="10" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.6"/>
  <text x="115" y="212" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11.2" font-weight="700" fill="#174EA6">1. PERAN AI</text>
  <text x="115" y="233" text-anchor="middle" font-family="Roboto, sans-serif" font-size="10.2" fill="#202124">Web Designer &amp;</text>
  <text x="115" y="249" text-anchor="middle" font-family="Roboto, sans-serif" font-size="10.2" fill="#202124">Frontend Developer</text>

  <rect x="218" y="188" width="182" height="84" rx="10" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.6"/>
  <text x="309" y="212" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11.2" font-weight="700" fill="#C5221F">2. ATURAN URUT</text>
  <text x="309" y="233" text-anchor="middle" font-family="Roboto, sans-serif" font-size="10.2" fill="#202124">Tunggu APPROVE &amp;</text>
  <text x="309" y="249" text-anchor="middle" font-family="Roboto, sans-serif" font-size="10.2" fill="#202124">hanya HTML/CSS/JS</text>

  <rect x="412" y="188" width="182" height="84" rx="10" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.6"/>
  <text x="503" y="212" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11.2" font-weight="700" fill="#B06000">3. PILIHAN DESAIN</text>
  <text x="503" y="233" text-anchor="middle" font-family="Roboto, sans-serif" font-size="10.2" fill="#202124">Gaya, warna, font,</text>
  <text x="503" y="249" text-anchor="middle" font-family="Roboto, sans-serif" font-size="10.2" fill="#202124">&amp; layout pilihanmu</text>

  <rect x="606" y="188" width="182" height="84" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="1.6"/>
  <text x="697" y="212" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11.2" font-weight="700" fill="#137333">4. DATA ASLI</text>
  <text x="697" y="233" text-anchor="middle" font-family="Roboto, sans-serif" font-size="10.2" fill="#202124">Biodata &amp; proyek asli</text>
  <text x="697" y="249" text-anchor="middle" font-family="Roboto, sans-serif" font-size="10.2" fill="#202124">(0 teks karangan!)</text>

  <path d="M 796 230 L 826 230" stroke="#137333" stroke-width="2.6" stroke-dasharray="5 3" class="anim-flow"/>
  <polygon points="824,224 836,230 824,236" fill="#137333"/>

  <rect x="840" y="188" width="176" height="84" rx="12" fill="#202124" stroke="#34A853" stroke-width="2"/>
  <text x="928" y="216" text-anchor="middle" font-family="Poppins, sans-serif" font-size="12" font-weight="700" fill="#81C995">HASIL AI RAPI</text>
  <text x="928" y="238" text-anchor="middle" font-family="Roboto, sans-serif" font-size="10.5" fill="#E8EAED">Sesuai selera &amp; siap</text>
  <text x="928" y="255" text-anchor="middle" font-family="Roboto, sans-serif" font-size="10.5" font-weight="700" fill="#FDD663">dipublish hari ini! &#10003;</text>
</svg>
"""

# =============================================================================
# S13 · 3 GROUP ILLUSTRATIONS FOR PHASE 1 DESIGN SELECTION
# =============================================================================

SVG_P1_GRP1 = """
<svg viewBox="0 0 280 94" style="width:100%; height:auto; max-height:118px; display:block;" role="img" aria-label="Ilustrasi Gaya, Palet Warna, Font, dan Layout">
  <rect x="4" y="4" width="272" height="86" rx="10" fill="#FFFFFF" stroke="#C6DAFC" stroke-width="1.5"/>
  <circle cx="34" cy="30" r="10" fill="#1A73E8"/><circle cx="58" cy="30" r="10" fill="#123B5D"/>
  <circle cx="82" cy="30" r="10" fill="#173D32"/><circle cx="106" cy="30" r="10" fill="#202124"/>
  <text x="140" y="35" font-family="Poppins, sans-serif" font-size="16" font-weight="700" fill="#202124">Aa</text>
  <text x="174" y="35" font-family="Georgia, serif" font-size="16" font-weight="700" fill="#1A73E8">Aa</text>
  <rect x="210" y="18" width="54" height="24" rx="5" fill="#E8F0FE" stroke="#4285F4"/>
  <rect x="216" y="23" width="18" height="14" rx="2" fill="#1A73E8"/><rect x="238" y="23" width="20" height="14" rx="2" fill="#FFFFFF"/>
  <text x="140" y="72" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9.5" font-weight="700" fill="#174EA6">Style &middot; Color &middot; Font &middot; Layout</text>
</svg>
"""

SVG_P1_GRP2 = """
<svg viewBox="0 0 280 94" style="width:100%; height:auto; max-height:118px; display:block;" role="img" aria-label="Ilustrasi Kartu, Tombol, Foto Profil, dan Proyek">
  <rect x="4" y="4" width="272" height="86" rx="10" fill="#FFFFFF" stroke="#FDE293" stroke-width="1.5"/>
  <circle cx="38" cy="34" r="16" fill="#4285F4"/>
  <text x="38" y="39" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11" font-weight="700" fill="#FFFFFF">MH</text>
  <rect x="68" y="22" width="56" height="24" rx="12" fill="#1A73E8"/>
  <text x="96" y="37" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#FFFFFF">Button</text>
  <rect x="136" y="18" width="60" height="32" rx="6" fill="#F8F9FA" stroke="#DADCE0"/>
  <rect x="204" y="18" width="60" height="32" rx="6" fill="#FEF7E0" stroke="#FBBC04"/>
  <text x="140" y="72" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9.5" font-weight="700" fill="#B06000">Avatar &middot; Card &middot; Hover Motion</text>
</svg>
"""

SVG_P1_GRP3 = """
<svg viewBox="0 0 280 94" style="width:100%; height:auto; max-height:118px; display:block;" role="img" aria-label="Ilustrasi Dark Mode, Bahasa, dan Navigasi">
  <rect x="4" y="4" width="272" height="86" rx="10" fill="#FFFFFF" stroke="#A8DAB5" stroke-width="1.5"/>
  <rect x="20" y="20" width="76" height="28" rx="14" fill="#202124"/>
  <circle cx="36" cy="34" r="9" fill="#FBBC04"/>
  <text x="68" y="38" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10" font-weight="700" fill="#FFFFFF">&#9790;</text>
  <rect x="110" y="20" width="68" height="28" rx="14" fill="#E8F0FE" stroke="#4285F4"/>
  <text x="144" y="38" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10" font-weight="700" fill="#174EA6">ID / EN</text>
  <rect x="190" y="20" width="72" height="28" rx="8" fill="#E6F4EA" stroke="#34A853"/>
  <text x="226" y="38" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9.5" font-weight="700" fill="#137333">Sticky Nav</text>
  <text x="140" y="72" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9.5" font-weight="700" fill="#137333">Theme &middot; Language &middot; Sticky Header</text>
</svg>
"""

# =============================================================================
# S14, S15, S18, S19 ILLUSTRATIONS
# =============================================================================

SVG_S19_FORM_HEADER = """
<svg viewBox="0 0 430 62" style="width:100%; height:auto; max-height:74px; display:block;" role="img" aria-label="Ilustrasi Formulir Data Portofolio A sampai C">
  <rect x="2" y="4" width="426" height="54" rx="10" fill="#F8FAFF" stroke="#C6DAFC" stroke-width="1.4"/>
  <rect x="14" y="13" width="34" height="36" rx="6" fill="#1A73E8"/>
  <rect x="20" y="21" width="22" height="3.5" rx="1.5" fill="#FFFFFF"/>
  <rect x="20" y="28" width="16" height="3.5" rx="1.5" fill="#D2E3FC"/>
  <rect x="20" y="35" width="20" height="3.5" rx="1.5" fill="#D2E3FC"/>
  <text x="60" y="27" font-family="Roboto Mono, monospace" font-size="10.2" font-weight="700" fill="#174EA6">Formulir_Data_Portofolio.md</text>
  <text x="60" y="43" font-family="Roboto, sans-serif" font-size="9.0" fill="#5F6368">Sumber Fakta Utama &middot; Bagian A&ndash;D (7 Sections)</text>
  <rect x="332" y="17" width="84" height="26" rx="13" fill="#E6F4EA" stroke="#34A853"/>
  <text x="374" y="33.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#137333">&#10003; 0 Secrets</text>
</svg>
"""

SVG_P2_DATA_FLOW = """
<svg viewBox="0 0 430 78" style="width:100%; height:auto; max-height:86px; display:block;" role="img" aria-label="Ilustrasi alur data asli Phase 2 menjadi konten portfolio nyata tanpa Lorem Ipsum">
  <rect x="2" y="3" width="426" height="72" rx="10" fill="#F8FAFF" stroke="#C6DAFC" stroke-width="1.3"/>
  <!-- Left: Form A-D + Foto -->
  <rect x="12" y="11" width="122" height="56" rx="8" fill="#FFFFFF" stroke="#4285F4" stroke-width="1.3"/>
  <circle cx="31" cy="30" r="10.5" fill="#1A73E8"/>
  <text x="31" y="33.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.5" font-weight="700" fill="#FFFFFF">NP</text>
  <rect x="47" y="21" width="76" height="5" rx="2.5" fill="#174EA6"/>
  <rect x="47" y="30" width="58" height="4" rx="2" fill="#8AB4F8"/>
  <rect x="47" y="38" width="66" height="4" rx="2" fill="#A8DAB5"/>
  <text x="73" y="58" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.6" font-weight="700" fill="#174EA6">Form A&ndash;D + Foto</text>

  <!-- Arrow 1 -->
  <path d="M 138 39 L 157 39" stroke="#1A73E8" stroke-width="2" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="155,35 163,39 155,43" fill="#1A73E8"/>

  <!-- Middle: Filter Guard -->
  <rect x="166" y="13" width="106" height="52" rx="8" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.3"/>
  <text x="219" y="29" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.8" font-weight="700" fill="#B06000">100% Real Data</text>
  <rect x="175" y="35" width="88" height="11" rx="5.5" fill="#FFFFFF" stroke="#FDE293"/>
  <text x="219" y="43" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="6.6" font-weight="700" fill="#C5221F">0 Lorem Ipsum</text>
  <text x="219" y="58" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.2" font-weight="700" fill="#137333">&#10003; NDA Safe</text>

  <!-- Arrow 2 -->
  <path d="M 276 39 L 295 39" stroke="#34A853" stroke-width="2" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="293,35 301,39 293,43" fill="#34A853"/>

  <!-- Right: Mini Portfolio Card -->
  <rect x="304" y="11" width="114" height="56" rx="8" fill="#FFFFFF" stroke="#34A853" stroke-width="1.4"/>
  <rect x="304" y="11" width="114" height="13" rx="8" fill="#E6F4EA"/>
  <rect x="304" y="18" width="114" height="6" fill="#E6F4EA"/>
  <circle cx="312" cy="17.5" r="2" fill="#EA4335"/><circle cx="318" cy="17.5" r="2" fill="#FBBC04"/><circle cx="324" cy="17.5" r="2" fill="#34A853"/>
  <text x="369" y="20" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="6.4" font-weight="700" fill="#137333">7 Sections</text>
  <rect x="312" y="29" width="30" height="22" rx="4" fill="#E8F0FE" stroke="#C6DAFC"/>
  <rect x="346" y="29" width="30" height="22" rx="4" fill="#FEF7E0" stroke="#FDE293"/>
  <rect x="380" y="29" width="30" height="22" rx="4" fill="#E6F4EA" stroke="#A8DAB5"/>
  <text x="361" y="61" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.4" font-weight="700" fill="#137333">Siap Dirancang AI</text>
</svg>
"""

SVG_S20_STACK_STRIP = """
<svg viewBox="0 0 510 74" style="width:100%; height:auto; max-height:115px; display:block;" role="img" aria-label="Perbandingan teknologi yang diizinkan vs tidak diperlukan">
  <rect x="2" y="4" width="202" height="66" rx="9" fill="#FFFFFF" stroke="#34A853" stroke-width="1.5"/>
  <text x="103" y="21" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.8" font-weight="700" fill="#137333">&#10003; DIPAKAI (PURE STATIC)</text>
  <rect x="12" y="29" width="56" height="30" rx="6" fill="#E8F0FE" stroke="#4285F4"/>
  <text x="40" y="48" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" font-weight="700" fill="#174EA6">HTML5</text>
  <rect x="75" y="29" width="56" height="30" rx="6" fill="#FCE8E6" stroke="#EA4335"/>
  <text x="103" y="48" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" font-weight="700" fill="#C5221F">CSS3</text>
  <rect x="138" y="29" width="56" height="30" rx="6" fill="#FEF7E0" stroke="#FBBC04"/>
  <text x="166" y="48" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" font-weight="700" fill="#B06000">JS</text>

  <rect x="216" y="4" width="292" height="66" rx="9" fill="#FFFFFF" stroke="#EA4335" stroke-width="1.5"/>
  <text x="362" y="21" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.8" font-weight="700" fill="#C5221F">&#10005; TIDAK PERLU (SKIP UNTUK PEMULA)</text>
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
  <rect x="14" y="16" width="106" height="92" rx="8" fill="#FCE8E6" stroke="#EA4335"/>
  <text x="67" y="33" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.4" font-weight="700" fill="#C5221F">Data Kantor (NDA)</text>
  <rect x="24" y="42" width="86" height="12" rx="3" fill="#F6AEA9"/>
  <rect x="24" y="59" width="86" height="12" rx="3" fill="#F6AEA9"/>
  <rect x="24" y="76" width="86" height="12" rx="3" fill="#F6AEA9"/>
  <text x="67" y="101" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.6" font-weight="700" fill="#C5221F">PRIVATE · LOCKED</text>

  <path d="M 125 62 L 150 62" stroke="#B06000" stroke-width="2.2" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="148,58 156,62 148,66" fill="#B06000"/>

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
  <rect x="14" y="18" width="106" height="76" rx="8" fill="#E8F0FE" stroke="#4285F4"/>
  <text x="67" y="36" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#174EA6">1. portfolio/</text>
  <text x="67" y="53" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" fill="#202124">index.html</text>
  <text x="67" y="65" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.8" fill="#202124">style.css + js</text>
  <text x="67" y="83" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.4" font-weight="700" fill="#137333">0 Secrets OK</text>

  <path d="M 124 56 L 150 56" stroke="#1A73E8" stroke-width="2" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="148,52 156,56 148,60" fill="#1A73E8"/>

  <rect x="159" y="18" width="112" height="76" rx="8" fill="#FEF7E0" stroke="#FBBC04"/>
  <text x="215" y="36" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#B06000">2. Upload / Push</text>
  <rect x="167" y="44" width="96" height="19" rx="5" fill="#FFFFFF" stroke="#FDE293"/>
  <text x="215" y="56.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="7.6" font-weight="700" fill="#174EA6">Drag &amp; Drop Web</text>
  <text x="215" y="81" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.4" font-weight="700" fill="#5F6368">atau git push</text>

  <path d="M 275 56 L 301 56" stroke="#202124" stroke-width="2" stroke-dasharray="4 2" class="anim-flow"/>
  <polygon points="299,52 307,56 299,60" fill="#202124"/>

  <rect x="310" y="18" width="106" height="76" rx="8" fill="#202124" stroke="#34A853" stroke-width="1.6"/>
  <text x="363" y="38" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9.5" font-weight="700" fill="#FFFFFF">3. GitHub Repo</text>
  <rect x="322" y="47" width="82" height="18" rx="9" fill="#137333"/>
  <text x="363" y="59" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.6" font-weight="700" fill="#FFFFFF">branch: main &#10003;</text>
  <text x="363" y="81" text-anchor="middle" font-family="Roboto, sans-serif" font-size="7.6" fill="#A8DAB5">Public &middot; 0 Secrets</text>
</svg>
"""

SVG_S30_VERCEL_UI = """
<svg viewBox="0 0 430 168" style="width:100%; height:auto; max-height:200px; display:block;" role="img" aria-label="Mockup tampilan konfigurasi Vercel Import Project">
  <rect x="2" y="3" width="426" height="162" rx="11" fill="#FFFFFF" stroke="#34A853" stroke-width="1.6"/>
  <rect x="2" y="3" width="426" height="26" rx="11" fill="#202124"/>
  <rect x="2" y="19" width="426" height="10" fill="#202124"/>
  <polygon points="18,21 24,11 30,21" fill="#FFFFFF"/>
  <text x="38" y="19.5" font-family="Poppins, sans-serif" font-size="9.2" font-weight="700" fill="#FFFFFF">Vercel &middot; Configure Project</text>
  <rect x="328" y="9" width="88" height="14" rx="7" fill="#137333"/>
  <text x="372" y="19" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.4" font-weight="700" fill="#FFFFFF">Static Preset</text>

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

  <rect x="16" y="124" width="120" height="28" rx="8" fill="#202124"/>
  <polygon points="34,142 39,133 44,142" fill="#FFFFFF"/>
  <text x="84" y="142" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10" font-weight="700" fill="#FFFFFF">Deploy Now</text>

  <rect x="148" y="124" width="264" height="28" rx="8" fill="#E6F4EA" stroke="#34A853"/>
  <text x="280" y="142" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" font-weight="700" fill="#137333">&#128274; https://yourname.vercel.app &middot; LIVE!</text>
</svg>
"""

# =============================================================================
# WARM-UP + 3 QUIZZES MINI VISUAL PANELS
# =============================================================================

SVG_QA1_WHY_Q = """
<svg viewBox="0 0 280 128" style="width:100%; height:auto; max-height:185px; display:block; margin-bottom:12px;" role="img" aria-label="Perbandingan CV PDF statis vs Website Portfolio">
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
  <text x="208" y="108" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.2" font-weight="700" fill="#1A73E8">1 Link Interaktif (?)</text>
</svg>
"""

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

SVG_QUIZ1_JS = """
<svg viewBox="0 0 280 116" style="width:100%; height:auto; max-height:175px; display:block; margin-bottom:12px;" role="img" aria-label="Tumpukan 3 lapisan HTML CSS JS">
  <rect x="24" y="8" width="232" height="26" rx="7" fill="#E8F0FE" stroke="#4285F4"/>
  <text x="140" y="25" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" font-weight="700" fill="#174EA6">1. HTML5 &mdash; &lt;button&gt; Element</text>
  <rect x="24" y="42" width="232" height="26" rx="7" fill="#FCE8E6" stroke="#EA4335"/>
  <text x="140" y="59" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" font-weight="700" fill="#C5221F">2. CSS3 &mdash; Color &amp; Button Style</text>
  <rect x="24" y="76" width="232" height="32" rx="7" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2"/>
  <text x="140" y="96" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.2" font-weight="700" fill="#B06000">3. ??? &mdash; Klik &rarr; "Email Disalin!"</text>
</svg>
"""

SVG_QUIZ2_ORDER_Q = """
<svg viewBox="0 0 280 108" style="width:100%; height:auto; max-height:170px; display:block; margin-bottom:12px;" role="img" aria-label="Tantangan urutan Phase 1 hingga Phase 4">
  <rect x="6" y="24" width="58" height="58" rx="8" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.5"/>
  <text x="35" y="48" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#174EA6">P1</text>
  <text x="35" y="65" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11" font-weight="700" fill="#1A73E8">?</text>
  <polygon points="67,50 74,53 67,56" fill="#5F6368"/>
  <rect x="76" y="24" width="58" height="58" rx="8" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.5"/>
  <text x="105" y="48" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#C5221F">P2</text>
  <text x="105" y="65" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11" font-weight="700" fill="#C5221F">?</text>
  <polygon points="137,50 144,53 137,56" fill="#5F6368"/>
  <rect x="146" y="24" width="58" height="58" rx="8" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.8"/>
  <text x="175" y="48" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#B06000">P3</text>
  <text x="175" y="65" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11" font-weight="700" fill="#B06000">?</text>
  <polygon points="207,50 214,53 207,56" fill="#137333"/>
  <rect x="216" y="24" width="58" height="58" rx="8" fill="#E6F4EA" stroke="#34A853" stroke-width="1.5"/>
  <text x="245" y="48" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#137333">P4</text>
  <text x="245" y="64" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8" fill="#202124">Build</text>
</svg>
"""

SVG_QUIZ2_ORDER = """
<svg viewBox="0 0 280 108" style="width:100%; height:auto; max-height:170px; display:block; margin-bottom:12px;" role="img" aria-label="Urutan Phase 1 hingga Phase 4">
  <rect x="6" y="24" width="58" height="58" rx="8" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.5"/>
  <text x="35" y="48" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#174EA6">P1</text>
  <text x="35" y="64" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8" fill="#202124">Desain</text>
  <polygon points="67,50 74,53 67,56" fill="#5F6368"/>
  <rect x="76" y="24" width="58" height="58" rx="8" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.5"/>
  <text x="105" y="48" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#C5221F">P2</text>
  <text x="105" y="64" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8" fill="#202124">Data</text>
  <polygon points="137,50 144,53 137,56" fill="#5F6368"/>
  <rect x="146" y="24" width="58" height="58" rx="8" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.8"/>
  <text x="175" y="48" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#B06000">P3</text>
  <text x="175" y="64" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8" fill="#202124">Approve</text>
  <polygon points="207,50 214,53 207,56" fill="#137333"/>
  <rect x="216" y="24" width="58" height="58" rx="8" fill="#E6F4EA" stroke="#34A853" stroke-width="1.5"/>
  <text x="245" y="48" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9" font-weight="700" fill="#137333">P4</text>
  <text x="245" y="64" text-anchor="middle" font-family="Roboto, sans-serif" font-size="8" fill="#202124">Build</text>
</svg>
"""

SVG_QUIZ3_DEPLOY_Q = """
<svg viewBox="0 0 280 118" style="width:100%; height:auto; max-height:180px; display:block; margin-bottom:12px;" role="img" aria-label="Tantangan konfigurasi Vercel Static Deploy">
  <rect x="12" y="8" width="256" height="102" rx="10" fill="#FFFFFF" stroke="#34A853" stroke-width="1.6"/>
  <rect x="12" y="8" width="256" height="22" rx="10" fill="#202124"/><rect x="12" y="22" width="256" height="8" fill="#202124"/>
  <polygon points="24,23 29,14 34,23" fill="#FFFFFF"/>
  <text x="42" y="22" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#FFFFFF">Vercel Static Import</text>

  <text x="24" y="48" font-family="Roboto Mono, monospace" font-size="8.4" fill="#5F6368">Preset :</text>
  <rect x="92" y="37" width="162" height="16" rx="4" fill="#FEF7E0" stroke="#FBBC04"/>
  <text x="173" y="48.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" font-weight="700" fill="#B06000">?</text>

  <text x="24" y="70" font-family="Roboto Mono, monospace" font-size="8.4" fill="#5F6368">Build  :</text>
  <rect x="92" y="59" width="162" height="16" rx="4" fill="#F8F9FA" stroke="#DADCE0"/>
  <text x="173" y="70.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" font-weight="700" fill="#5F6368">?</text>

  <text x="24" y="92" font-family="Roboto Mono, monospace" font-size="8.4" fill="#5F6368">Output :</text>
  <rect x="92" y="81" width="162" height="16" rx="4" fill="#E8F0FE" stroke="#4285F4"/>
  <text x="173" y="92.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" font-weight="700" fill="#174EA6">?</text>
</svg>
"""

SVG_QUIZ3_DEPLOY = """
<svg viewBox="0 0 280 118" style="width:100%; height:auto; max-height:180px; display:block; margin-bottom:12px;" role="img" aria-label="Jawaban konfigurasi Vercel Static Deploy">
  <rect x="12" y="8" width="256" height="102" rx="10" fill="#FFFFFF" stroke="#34A853" stroke-width="1.6"/>
  <rect x="12" y="8" width="256" height="22" rx="10" fill="#202124"/><rect x="12" y="22" width="256" height="8" fill="#202124"/>
  <polygon points="24,23 29,14 34,23" fill="#FFFFFF"/>
  <text x="42" y="22" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#FFFFFF">Vercel Static Import &#10003;</text>

  <text x="24" y="48" font-family="Roboto Mono, monospace" font-size="8.4" fill="#5F6368">Preset :</text>
  <rect x="92" y="37" width="162" height="16" rx="4" fill="#E6F4EA" stroke="#34A853"/>
  <text x="173" y="48.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" font-weight="700" fill="#137333">Other (Static HTML)</text>

  <text x="24" y="70" font-family="Roboto Mono, monospace" font-size="8.4" fill="#5F6368">Build  :</text>
  <rect x="92" y="59" width="162" height="16" rx="4" fill="#E6F4EA" stroke="#34A853"/>
  <text x="173" y="70.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" font-weight="700" fill="#137333">(kosongkan / empty)</text>

  <text x="24" y="92" font-family="Roboto Mono, monospace" font-size="8.4" fill="#5F6368">Output :</text>
  <rect x="92" y="81" width="162" height="16" rx="4" fill="#E6F4EA" stroke="#34A853"/>
  <text x="173" y="92.5" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" font-weight="700" fill="#137333">./ (berisi index.html)</text>
</svg>
"""

# =============================================================================
# S28 · 5 HANDS-ON TECH STACK CUSTOM VECTOR LOGOS (CODE-DRAWN, PRINT-SAFE)
# =============================================================================

SVG_LOGO_BENCHMARK = """
<svg viewBox="0 0 44 44" style="width:42px; height:42px; flex-shrink:0;" role="img" aria-label="Logo Referensi muhammadhaerul.tech">
  <defs>
    <linearGradient id="mhGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1A73E8"/><stop offset="100%" stop-color="#34A853"/>
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="40" height="40" rx="12" fill="url(#mhGrad)"/>
  <text x="22" y="27" text-anchor="middle" font-family="Poppins, sans-serif" font-size="15.5" font-weight="800" fill="#FFFFFF" letter-spacing="-0.5">MH</text>
  <circle cx="35" cy="9" r="4.5" fill="#FBBC04" stroke="#FFFFFF" stroke-width="1.6"/>
</svg>
"""

SVG_LOGO_PLAYBOOK = """
<svg viewBox="0 0 44 44" style="width:42px; height:42px; flex-shrink:0;" role="img" aria-label="Logo Prompt Playbook">
  <rect x="2" y="2" width="40" height="40" rx="12" fill="#E6F4EA" stroke="#34A853" stroke-width="1.6"/>
  <rect x="11" y="9" width="20" height="26" rx="4" fill="#FFFFFF" stroke="#137333" stroke-width="1.6"/>
  <line x1="15" y1="16" x2="27" y2="16" stroke="#1A73E8" stroke-width="2" stroke-linecap="round"/>
  <line x1="15" y1="21" x2="25" y2="21" stroke="#5F6368" stroke-width="1.8" stroke-linecap="round"/>
  <line x1="15" y1="26" x2="23" y2="26" stroke="#5F6368" stroke-width="1.8" stroke-linecap="round"/>
  <circle cx="31" cy="30" r="7" fill="#FBBC04" stroke="#FFFFFF" stroke-width="1.5"/>
  <path d="M 31 26 L 32.1 28.9 L 35 30 L 32.1 31.1 L 31 34 L 29.9 31.1 L 27 30 L 29.9 28.9 Z" fill="#202124"/>
</svg>
"""

SVG_LOGO_GENAI_ROW = """
<div style="display:flex; align-items:center; gap:6px; flex-shrink:0;">
  <!-- ChatGPT geometric swirl emblem -->
  <span title="ChatGPT" style="width:36px; height:36px; border-radius:10px; background:#10A37F; display:grid; place-items:center; box-shadow:0 2px 6px rgba(16,163,127,0.22);">
    <svg viewBox="0 0 24 24" style="width:20px; height:20px;" fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
      <circle cx="12" cy="12" r="3.4"/>
      <path d="M12 3.5a4.2 4.2 0 0 1 3.7 2.2l2.1 3.6a4.2 4.2 0 0 1-.1 4.2"/>
      <path d="M19.4 16.2a4.2 4.2 0 0 1-3.7 2.2h-4.2a4.2 4.2 0 0 1-3.6-2.1"/>
      <path d="M4.6 16.2a4.2 4.2 0 0 1 0-4.3l2.1-3.6A4.2 4.2 0 0 1 10.4 6"/>
    </svg>
  </span>
  <!-- Gemini 4-point sparkle star emblem -->
  <span title="Gemini" style="width:36px; height:36px; border-radius:10px; background:linear-gradient(135deg,#1A73E8,#7B61FF); display:grid; place-items:center; box-shadow:0 2px 6px rgba(26,115,232,0.22);">
    <svg viewBox="0 0 24 24" style="width:20px; height:20px;" fill="#FFFFFF">
      <path d="M12 2.5C12.7 7.6 16.4 11.3 21.5 12C16.4 12.7 12.7 16.4 12 21.5C11.3 16.4 7.6 12.7 2.5 12C7.6 11.3 11.3 7.6 12 2.5Z"/>
    </svg>
  </span>
  <!-- Claude warm terracotta starburst emblem -->
  <span title="Claude" style="width:36px; height:36px; border-radius:10px; background:#D97757; display:grid; place-items:center; box-shadow:0 2px 6px rgba(217,119,87,0.24);">
    <svg viewBox="0 0 24 24" style="width:20px; height:20px;" stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round">
      <line x1="12" y1="3.5" x2="12" y2="20.5"/>
      <line x1="3.5" y1="12" x2="20.5" y2="12"/>
      <line x1="6" y1="6" x2="18" y2="18"/>
      <line x1="18" y1="6" x2="6" y2="18"/>
    </svg>
  </span>
</div>
"""

SVG_LOGO_GITHUB = """
<svg viewBox="0 0 44 44" style="width:42px; height:42px; flex-shrink:0;" role="img" aria-label="Logo GitHub">
  <rect x="2" y="2" width="40" height="40" rx="12" fill="#202124"/>
  <path fill="#FFFFFF" fill-rule="evenodd" clip-rule="evenodd" d="M22 10.5c-6.4 0-11.5 5.1-11.5 11.5 0 5.1 3.3 9.4 7.9 10.9.6.1.8-.3.8-.6v-2.1c-3.2.7-3.9-1.5-3.9-1.5-.5-1.3-1.3-1.7-1.3-1.7-1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.7 1.3 3.4 1 .1-.7.4-1.3.7-1.6-2.6-.3-5.2-1.3-5.2-5.7 0-1.3.5-2.3 1.2-3.1-.1-.3-.5-1.5.1-3.1 0 0 1-.3 3.2 1.2.9-.3 1.9-.4 2.9-.4s2 .1 2.9.4c2.2-1.5 3.2-1.2 3.2-1.2.6 1.6.2 2.8.1 3.1.8.8 1.2 1.8 1.2 3.1 0 4.4-2.7 5.4-5.3 5.7.4.4.8 1.1.8 2.1v3.2c0 .3.2.7.8.6 4.6-1.5 7.9-5.8 7.9-10.9 0-6.4-5.1-11.5-11.5-11.5z"/>
</svg>
"""

SVG_LOGO_VERCEL = """
<svg viewBox="0 0 44 44" style="width:42px; height:42px; flex-shrink:0;" role="img" aria-label="Logo Vercel">
  <rect x="2" y="2" width="40" height="40" rx="12" fill="#111111"/>
  <polygon points="22,12 33.5,32 10.5,32" fill="#FFFFFF"/>
</svg>
"""
