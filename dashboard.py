import streamlit as st
import streamlit.components.v1 as components
import math

st.set_page_config(
    page_title="Hyperion DSX",
    page_icon="🚜",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"],
  .main, .block-container {
    margin: 0 !important; padding: 0 !important;
    background: transparent !important;
    overflow: hidden !important;
    height: 100vh !important;
    max-width: 100% !important;
  }
  #MainMenu, header, footer, [data-testid="stToolbar"],
  [data-testid="stDecoration"], [data-testid="stStatusWidget"],
  [data-testid="stSidebarContent"], iframe + div { display: none !important; }
  iframe { display: block !important; border: none !important; }
</style>
""", unsafe_allow_html=True)

def svg_gauge(value=0, size=108):
    r = 38
    circ = 2 * math.pi * r
    dash = circ * (value / 100)
    return f"""<svg width="{size}" height="{size}" viewBox="0 0 100 100">
      <circle cx="50" cy="50" r="{r}" fill="none" stroke="#3a4452" stroke-width="7"/>
      <circle cx="50" cy="50" r="{r}" fill="none" stroke="#6ec6f5" stroke-width="7"
        stroke-dasharray="{dash:.1f} {circ:.1f}" stroke-linecap="round"
        style="transform:rotate(-90deg);transform-origin:50% 50%"/>
      <text x="50" y="46" text-anchor="middle" fill="white" font-size="22"
        font-family="Inter,sans-serif" font-weight="300">{value}</text>
      <text x="50" y="62" text-anchor="middle" fill="#8a9aaa" font-size="13"
        font-family="Inter,sans-serif">%</text></svg>"""

def sparkline(uid, color="#6ec6f5"):
    pts = "0,42 22,36 44,40 66,24 88,30 110,17 132,23 154,15 176,19 198,27 220,21"
    return f"""<svg width="100%" height="52" viewBox="0 0 220 52"
      preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="gr{uid}" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="{color}" stop-opacity="0.3"/>
          <stop offset="100%" stop-color="{color}" stop-opacity="0"/>
        </linearGradient>
      </defs>
      <polygon points="0,52 {pts} 220,52" fill="url(#gr{uid})"/>
      <polyline points="{pts}" fill="none" stroke="{color}"
        stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
    </svg>"""

def dot(ok=True):
    c = "#4cd97a" if ok else "#f06060"
    return f'<svg width="10" height="10" viewBox="0 0 10 10"><circle cx="5" cy="5" r="4" fill="{c}"/></svg>'

dashboard_html = f"""
<div id="page-dashboard" class="page active">
  <div class="hero">
    <div class="carousel-row">
      <button class="arr" onclick="prevTractor()"><i class="fa-solid fa-chevron-left"></i></button>
      <div class="tractor-box">
        <i class="fa-solid fa-tractor" id="tractor-icon" style="font-size:64px;color:#4a9e6e;filter:drop-shadow(0 4px 16px rgba(74,158,110,0.4))"></i>
      </div>
      <button class="arr" onclick="nextTractor()"><i class="fa-solid fa-chevron-right"></i></button>
    </div>
    <div class="tractor-name" id="tractor-name">HYPERION DSX 3007</div>
    <button class="select-btn">SELECT</button>
  </div>

  <div class="body">
    <div class="row2">
      <div class="card">
        <div class="card-title"><i class="fa-solid fa-gas-pump card-icon"></i> Fuel Consumption</div>
        <div class="spark">{sparkline('fuel','#6ec6f5')}</div>
      </div>
      <div class="card">
        <div class="card-title"><i class="fa-solid fa-arrows-up-down card-icon"></i> Hidrolic Suspension</div>
        <div class="spark">{sparkline('hyd','#b07af5')}</div>
      </div>
    </div>

    <div class="row3">
      <div class="metric">
        <div class="metric-icon"><i class="fa-solid fa-temperature-high"></i></div>
        <div class="lbl">Brake Temp.</div>
        <div class="val">0</div>
        <div class="unit">°C</div>
      </div>
      <div class="metric">
        <div class="metric-icon"><i class="fa-solid fa-circle-dot"></i></div>
        <div class="lbl">Tire Temp.</div>
        <div class="val">0</div>
        <div class="unit">°C</div>
      </div>
      <div class="metric">
        <div class="metric-icon"><i class="fa-solid fa-stopwatch"></i></div>
        <div class="lbl">Cycle Time</div>
        <div class="val">0</div>
        <div class="unit">s</div>
      </div>
    </div>

    <div class="row-bot">
      <div class="card health-card">
        <div class="card-title"><i class="fa-solid fa-heart-pulse card-icon"></i> Health</div>
        <div class="health-gauge">{svg_gauge(0,108)}</div>
      </div>
      <div class="card">
        <div class="card-title"><i class="fa-solid fa-chart-line card-icon"></i> Condition Monitoring</div>
        <div class="cond-list">
          <div class="cond-item">
            <div class="cond-icon"><i class="fa-solid fa-gas-pump"></i></div>
            <div class="cond-txt">
              <div class="cond-name">Fuel Consumption</div>
              <div class="cond-status">Still good</div>
            </div>
            <div class="cond-dot">{dot(True)}</div>
          </div>
          <div class="cond-item">
            <div class="cond-icon"><i class="fa-solid fa-arrows-up-down"></i></div>
            <div class="cond-txt">
              <div class="cond-name">Hidrolic Suspension</div>
              <div class="cond-status">Still good</div>
            </div>
            <div class="cond-dot">{dot(True)}</div>
          </div>
          <div class="cond-item">
            <div class="cond-icon"><i class="fa-solid fa-temperature-high"></i></div>
            <div class="cond-txt">
              <div class="cond-name">Brake Temperature</div>
              <div class="cond-status">Still good</div>
            </div>
            <div class="cond-dot">{dot(True)}</div>
          </div>
          <div class="cond-item">
            <div class="cond-icon"><i class="fa-solid fa-circle-dot"></i></div>
            <div class="cond-txt">
              <div class="cond-name">Tire Temperature</div>
              <div class="cond-status">Still good</div>
            </div>
            <div class="cond-dot">{dot(True)}</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>
"""

ai_html = """
<div id="page-ai" class="page">
  <div class="page-header">
    <div class="page-icon-wrap">
      <i class="fa-solid fa-robot"></i>
    </div>
    <div>
      <div class="page-title">AI Maintenance Assistant</div>
      <div class="page-sub">Saran & prediksi berbasis data sensor</div>
    </div>
  </div>

  <div class="ai-suggestions">
    <div class="suggestion-label"><i class="fa-solid fa-lightbulb"></i> Saran Cepat</div>
    <div class="suggestion-chips">
      <button class="chip" onclick="sendChip(this)"><i class="fa-solid fa-calendar-check"></i> Prediksi maintenance bulan ini</button>
      <button class="chip" onclick="sendChip(this)"><i class="fa-solid fa-chart-line"></i> Analisis konsumsi bahan bakar</button>
      <button class="chip" onclick="sendChip(this)"><i class="fa-solid fa-heart-pulse"></i> Status kesehatan traktor</button>
      <button class="chip" onclick="sendChip(this)"><i class="fa-solid fa-oil-can"></i> Kapan ganti oli berikutnya?</button>
    </div>
  </div>

  <div class="chat-box" id="chat-box">
    <div class="chat-msg ai">
      <div class="chat-avatar ai-av"><i class="fa-solid fa-robot"></i></div>
      <div class="chat-bubble">
        Halo! Saya AI Maintenance Assistant untuk <b>HYPERION DSX 3007</b>.<br><br>
        Saya bisa membantu Anda dengan:<br>
        &bull; Prediksi kebutuhan maintenance<br>
        &bull; Analisis data sensor secara real-time<br>
        &bull; Saran optimasi performa mesin<br><br>
        Apa yang ingin Anda tanyakan?
      </div>
    </div>
  </div>

  <div class="chat-input-row">
    <input class="chat-input" id="chat-input" type="text"
      placeholder="Tulis pertanyaan Anda..." onkeydown="if(event.key==='Enter')sendMsg()"/>
    <button class="send-btn" onclick="sendMsg()">
      <i class="fa-solid fa-paper-plane"></i>
    </button>
  </div>
</div>
"""

users_html = """
<div id="page-user" class="page">
  <div class="page-header">
    <div class="page-icon-wrap">
      <i class="fa-solid fa-users"></i>
    </div>
    <div>
      <div class="page-title">Manajemen User</div>
      <div class="page-sub">Kelola akses & peran pengguna</div>
    </div>
  </div>

  <div class="user-add-row">
    <input class="u-input" id="new-user-name" type="text" placeholder="Nama pengguna baru..."/>
    <select class="u-select" id="new-user-role">
      <option value="Operator">Operator</option>
      <option value="Teknisi">Teknisi</option>
      <option value="Admin">Admin</option>
    </select>
    <button class="add-btn" onclick="addUser()"><i class="fa-solid fa-plus"></i> Tambah</button>
  </div>

  <div class="section-label"><i class="fa-solid fa-circle-check" style="color:#4cd97a"></i> Pengguna Aktif</div>
  <div class="user-list" id="user-list">
    <div class="user-card">
      <div class="user-avatar" style="background:#4a90d9">A</div>
      <div class="user-info">
        <div class="user-name">Ahmad Fauzi</div>
        <div class="user-role"><i class="fa-solid fa-shield-halved"></i> Admin</div>
      </div>
      <div class="user-badge admin"><i class="fa-solid fa-shield-halved"></i> Admin</div>
      <button class="del-btn" onclick="removeUser(this)"><i class="fa-solid fa-xmark"></i></button>
    </div>
    <div class="user-card">
      <div class="user-avatar" style="background:#4cd97a">B</div>
      <div class="user-info">
        <div class="user-name">Budi Santoso</div>
        <div class="user-role"><i class="fa-solid fa-wrench"></i> Teknisi</div>
      </div>
      <div class="user-badge teknisi"><i class="fa-solid fa-wrench"></i> Teknisi</div>
      <button class="del-btn" onclick="removeUser(this)"><i class="fa-solid fa-xmark"></i></button>
    </div>
    <div class="user-card">
      <div class="user-avatar" style="background:#f5a623">C</div>
      <div class="user-info">
        <div class="user-name">Cahya Putri</div>
        <div class="user-role"><i class="fa-solid fa-user-gear"></i> Operator</div>
      </div>
      <div class="user-badge operator"><i class="fa-solid fa-user-gear"></i> Operator</div>
      <button class="del-btn" onclick="removeUser(this)"><i class="fa-solid fa-xmark"></i></button>
    </div>
    <div class="user-card">
      <div class="user-avatar" style="background:#b07af5">D</div>
      <div class="user-info">
        <div class="user-name">Dewi Rahayu</div>
        <div class="user-role"><i class="fa-solid fa-user-gear"></i> Operator</div>
      </div>
      <div class="user-badge operator"><i class="fa-solid fa-user-gear"></i> Operator</div>
      <button class="del-btn" onclick="removeUser(this)"><i class="fa-solid fa-xmark"></i></button>
    </div>
  </div>
</div>
"""

settings_html = """
<div id="page-settings" class="page">
  <div class="page-header">
    <div class="page-icon-wrap">
      <i class="fa-solid fa-gear"></i>
    </div>
    <div>
      <div class="page-title">Pengaturan</div>
      <div class="page-sub">Personalisasi tampilan & sistem</div>
    </div>
  </div>

  <div class="settings-group">
    <div class="settings-group-title"><i class="fa-solid fa-palette"></i> Tampilan</div>

    <div class="setting-item">
      <div class="setting-info">
        <div class="setting-name"><i class="fa-solid fa-moon"></i> Tema Gelap</div>
        <div class="setting-desc">Aktifkan mode gelap pada tampilan</div>
      </div>
      <label class="toggle">
        <input type="checkbox" checked onchange="applyTheme(this)"/>
        <span class="slider"></span>
      </label>
    </div>

    <div class="setting-item">
      <div class="setting-info">
        <div class="setting-name"><i class="fa-solid fa-droplet"></i> Warna Aksen</div>
        <div class="setting-desc">Warna utama antarmuka</div>
      </div>
      <div class="color-picks">
        <div class="color-dot active" style="background:#6ec6f5" onclick="setAccent('#6ec6f5',this)"></div>
        <div class="color-dot" style="background:#4cd97a" onclick="setAccent('#4cd97a',this)"></div>
        <div class="color-dot" style="background:#f5a623" onclick="setAccent('#f5a623',this)"></div>
        <div class="color-dot" style="background:#b07af5" onclick="setAccent('#b07af5',this)"></div>
        <div class="color-dot" style="background:#f06060" onclick="setAccent('#f06060',this)"></div>
      </div>
    </div>

    <div class="setting-item">
      <div class="setting-info">
        <div class="setting-name"><i class="fa-solid fa-text-height"></i> Ukuran Font</div>
        <div class="setting-desc">Sesuaikan ukuran teks</div>
      </div>
      <select class="u-select" onchange="setFontSize(this.value)">
        <option value="13">Kecil</option>
        <option value="14" selected>Normal</option>
        <option value="16">Besar</option>
      </select>
    </div>
  </div>

  <div class="settings-group">
    <div class="settings-group-title"><i class="fa-solid fa-bell"></i> Notifikasi</div>

    <div class="setting-item">
      <div class="setting-info">
        <div class="setting-name"><i class="fa-solid fa-calendar-check"></i> Alert Maintenance</div>
        <div class="setting-desc">Notifikasi jadwal maintenance</div>
      </div>
      <label class="toggle"><input type="checkbox" checked/><span class="slider"></span></label>
    </div>

    <div class="setting-item">
      <div class="setting-info">
        <div class="setting-name"><i class="fa-solid fa-triangle-exclamation"></i> Peringatan Sensor</div>
        <div class="setting-desc">Alert jika sensor melampaui batas</div>
      </div>
      <label class="toggle"><input type="checkbox" checked/><span class="slider"></span></label>
    </div>

    <div class="setting-item">
      <div class="setting-info">
        <div class="setting-name"><i class="fa-solid fa-envelope"></i> Laporan Harian</div>
        <div class="setting-desc">Kirim ringkasan harian via email</div>
      </div>
      <label class="toggle"><input type="checkbox"/><span class="slider"></span></label>
    </div>
  </div>

  <div class="settings-group">
    <div class="settings-group-title"><i class="fa-solid fa-server"></i> Sistem</div>
    <div class="setting-item">
      <div class="setting-info">
        <div class="setting-name"><i class="fa-solid fa-code-branch"></i> Versi Aplikasi</div>
        <div class="setting-desc">v2.4.1 — Build 20250630</div>
      </div>
      <span style="color:#4cd97a;font-size:11px"><i class="fa-solid fa-circle-check"></i> Terbaru</span>
    </div>
    <div class="setting-item">
      <div class="setting-info">
        <div class="setting-name"><i class="fa-solid fa-rotate-left"></i> Reset Data</div>
        <div class="setting-desc">Hapus semua konfigurasi lokal</div>
      </div>
      <button class="danger-btn" onclick="if(confirm('Reset semua data?'))alert('Data direset.')">
        <i class="fa-solid fa-trash-can"></i> Reset
      </button>
    </div>
  </div>
</div>
"""

full_html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@200;300;400;500;600;700&display=swap" rel="stylesheet"/>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css"/>
<style>
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
html,body{{
  font-family:'Inter',sans-serif;
  background:#6e767d;
  height:100%;
  overflow:hidden;
}}
.shell{{
  display:flex;flex-direction:column;
  height:100vh;max-width:460px;
  margin:0 auto;background:#78818a;
  position:relative;overflow:hidden;
}}

/* ── TOPBAR ── */
.topbar{{
  background:#1c1f23;padding:12px 16px;
  display:flex;align-items:center;justify-content:space-between;
  flex-shrink:0;z-index:100;
}}
.menu-btn{{
  display:flex;align-items:center;gap:8px;
  background:transparent;border:1px solid #3a3f46;color:#bbb;
  padding:7px 14px;border-radius:6px;font-size:12px;font-family:inherit;
  cursor:pointer;letter-spacing:0.5px;transition:border-color .15s,color .15s;
}}
.menu-btn:hover{{border-color:#555;color:#ddd}}
.menu-btn i{{font-size:13px}}

/* ── DRAWER ── */
.drawer{{
  position:absolute;top:0;left:0;bottom:0;width:240px;
  background:#16191d;
  transform:translateX(-100%);
  transition:transform .28s cubic-bezier(.4,0,.2,1);
  z-index:200;display:flex;flex-direction:column;
  box-shadow:4px 0 24px rgba(0,0,0,0.5);
}}
.drawer.open{{transform:translateX(0)}}
.drawer-overlay{{
  position:absolute;inset:0;background:rgba(0,0,0,0);
  z-index:190;pointer-events:none;transition:background .28s;
}}
.drawer-overlay.visible{{background:rgba(0,0,0,0.45);pointer-events:all}}
.drawer-header{{
  padding:20px 18px 16px;
  display:flex;align-items:center;gap:10px;
  border-bottom:1px solid #2a2e34;
}}
.drawer-brand{{color:#f0f0f0;font-size:14px;font-weight:600;letter-spacing:1px}}
.drawer-sub{{color:#6a7a8a;font-size:10px;margin-top:1px}}
.drawer-nav{{flex:1;padding:10px 0;overflow-y:auto}}
.nav-item{{
  display:flex;align-items:center;gap:12px;
  padding:13px 18px;cursor:pointer;
  color:#8a9aaa;font-size:13px;font-weight:500;
  transition:background .15s,color .15s;
  border-left:3px solid transparent;
}}
.nav-item:hover{{background:rgba(255,255,255,0.04);color:#ccd}}
.nav-item.active{{background:rgba(110,198,245,0.08);color:#6ec6f5;border-left-color:#6ec6f5}}
.nav-icon{{font-size:15px;width:20px;text-align:center;flex-shrink:0}}
.drawer-footer{{
  padding:14px 18px;border-top:1px solid #2a2e34;
  color:#445;font-size:10px;letter-spacing:0.5px;
}}

/* ── CONTENT ── */
.content{{flex:1;overflow-y:auto;overflow-x:hidden;scrollbar-width:thin;scrollbar-color:#444 transparent}}

/* ── PAGES ── */
.page{{display:none;flex-direction:column}}
.page.active{{display:flex}}

/* ── PAGE HEADER ── */
.page-header{{display:flex;align-items:center;gap:14px;padding:18px 14px 12px}}
.page-icon-wrap{{
  width:46px;height:46px;border-radius:12px;
  background:rgba(110,198,245,0.12);border:1px solid rgba(110,198,245,0.2);
  display:flex;align-items:center;justify-content:center;
  color:#6ec6f5;font-size:20px;flex-shrink:0;
}}
.page-title{{color:#eef0f2;font-size:16px;font-weight:600}}
.page-sub{{color:#7a8a9a;font-size:11px;margin-top:2px}}
.section-label{{
  color:#7a8a9a;font-size:10px;font-weight:600;
  letter-spacing:0.8px;text-transform:uppercase;
  padding:0 14px;margin-bottom:8px;margin-top:4px;
  display:flex;align-items:center;gap:6px;
}}

/* ── HERO ── */
.hero{{padding:18px 16px 10px;display:flex;flex-direction:column;align-items:center}}
.carousel-row{{display:flex;align-items:center;gap:10px;width:100%;justify-content:center}}
.arr{{
  background:#4a5360;border:none;color:#ccc;
  width:34px;height:34px;border-radius:8px;
  font-size:14px;cursor:pointer;flex-shrink:0;
  display:flex;align-items:center;justify-content:center;
  transition:background .15s,color .15s;
}}
.arr:hover{{background:#5a6370;color:#fff}}
.tractor-box{{
  flex:1;max-width:250px;height:148px;
  background:linear-gradient(145deg,#18191c 0%,#2b2e33 55%,#18191c 100%);
  border-radius:12px;
  box-shadow:0 12px 36px rgba(0,0,0,0.55),inset 0 1px 0 rgba(255,255,255,0.04);
  display:flex;align-items:center;justify-content:center;
  position:relative;overflow:hidden;
}}
.tractor-box::after{{
  content:'';position:absolute;inset:0;
  background:radial-gradient(ellipse at 60% 30%,rgba(255,255,255,0.05) 0%,transparent 70%);
  pointer-events:none;
}}
.tractor-name{{
  color:#eef0f2;font-size:16px;font-weight:600;
  letter-spacing:2.5px;text-transform:uppercase;margin-top:14px;
}}
.select-btn{{
  margin-top:10px;background:transparent;
  border:1px solid #909aa4;color:#c0c8d0;
  padding:5px 30px;border-radius:5px;font-size:11px;font-family:inherit;
  cursor:pointer;letter-spacing:1.5px;text-transform:uppercase;
  transition:border-color .15s,color .15s;
}}
.select-btn:hover{{border-color:#b8c0c8;color:#e0e8f0}}

/* ── BODY ── */
.body{{padding:0 12px;display:flex;flex-direction:column;gap:10px;margin-top:6px;padding-bottom:16px}}
.card{{
  background:#4e5760;border-radius:10px;padding:13px 15px;
  box-shadow:0 2px 10px rgba(0,0,0,0.24),inset 0 1px 0 rgba(255,255,255,0.06);
}}
.card-title{{
  color:#bcc8d4;font-size:10.5px;font-weight:600;letter-spacing:0.6px;
  text-transform:uppercase;margin-bottom:9px;
  display:flex;align-items:center;gap:6px;
}}
.card-icon{{color:#6ec6f5;font-size:11px}}
.spark{{line-height:0}}
.row2{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}
.row3{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px}}
.metric{{
  background:#4e5760;border-radius:10px;padding:10px 6px 13px;text-align:center;
  box-shadow:0 2px 10px rgba(0,0,0,0.24),inset 0 1px 0 rgba(255,255,255,0.06);
}}
.metric-icon{{color:#6ec6f5;font-size:16px;margin-bottom:6px}}
.lbl{{color:#9aaabb;font-size:9px;font-weight:500;letter-spacing:0.3px;text-transform:uppercase;line-height:1.4;margin-bottom:4px}}
.val{{color:#fff;font-size:36px;font-weight:200;line-height:1}}
.unit{{color:#6a7a8a;font-size:10px;margin-top:3px}}
.row-bot{{display:grid;grid-template-columns:1fr 1.65fr;gap:10px}}
.health-card{{
  background:#4e5760;border-radius:10px;padding:13px 10px;
  display:flex;flex-direction:column;
  box-shadow:0 2px 10px rgba(0,0,0,0.24),inset 0 1px 0 rgba(255,255,255,0.06);
}}
.health-gauge{{flex:1;display:flex;align-items:center;justify-content:center;padding:4px 0}}
.cond-list{{display:flex;flex-direction:column;gap:8px}}
.cond-item{{display:flex;align-items:center;gap:9px;background:rgba(0,0,0,0.13);border-radius:7px;padding:7px 9px}}
.cond-icon{{
  width:28px;height:28px;background:rgba(255,255,255,0.08);
  border-radius:7px;display:flex;align-items:center;justify-content:center;
  color:#6ec6f5;font-size:13px;flex-shrink:0;
}}
.cond-txt{{flex:1;min-width:0}}
.cond-name{{color:#dde4ec;font-size:11px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.cond-status{{color:#4cd97a;font-size:9.5px;margin-top:1px}}
.cond-dot{{flex-shrink:0}}

/* ── AI CHAT ── */
.ai-suggestions{{padding:0 14px 12px}}
.suggestion-label{{
  color:#6a7a8a;font-size:10px;font-weight:600;letter-spacing:0.8px;
  text-transform:uppercase;margin-bottom:8px;
  display:flex;align-items:center;gap:6px;
}}
.suggestion-label i{{color:#f5a623}}
.suggestion-chips{{display:flex;flex-wrap:wrap;gap:7px}}
.chip{{
  background:rgba(110,198,245,0.08);border:1px solid rgba(110,198,245,0.2);
  color:#6ec6f5;padding:6px 12px;border-radius:20px;font-size:11px;font-family:inherit;
  cursor:pointer;transition:background .15s;
  display:flex;align-items:center;gap:6px;
}}
.chip i{{font-size:10px}}
.chip:hover{{background:rgba(110,198,245,0.18)}}
.chip:disabled{{opacity:0.4;cursor:not-allowed}}
.chat-box{{
  flex:1;overflow-y:auto;padding:0 14px 12px;
  display:flex;flex-direction:column;gap:12px;
  min-height:200px;
  scrollbar-width:thin;scrollbar-color:#444 transparent;
}}
.chat-msg{{display:flex;gap:10px;align-items:flex-end}}
.chat-msg.user{{flex-direction:row-reverse}}
.chat-avatar{{
  width:32px;height:32px;border-radius:50%;
  display:flex;align-items:center;justify-content:center;
  font-size:14px;flex-shrink:0;
}}
.ai-av{{background:rgba(110,198,245,0.15);color:#6ec6f5;border:1px solid rgba(110,198,245,0.25)}}
.user-av{{background:rgba(176,122,245,0.15);color:#b07af5;border:1px solid rgba(176,122,245,0.25)}}
.chat-bubble{{
  background:#3a4250;border-radius:12px 12px 12px 2px;
  padding:10px 13px;color:#d8e0ec;font-size:12.5px;line-height:1.55;
  max-width:78%;
}}
.chat-msg.user .chat-bubble{{background:rgba(110,198,245,0.12);border-radius:12px 12px 2px 12px;color:#cde6f5}}
.chat-input-row{{
  display:flex;gap:8px;padding:10px 14px 14px;
  background:#3a4250;flex-shrink:0;
}}
.chat-input{{
  flex:1;background:#2a3040;border:1px solid #3a4452;color:#d8e0ec;
  padding:10px 14px;border-radius:8px;font-size:13px;font-family:inherit;
  outline:none;transition:border-color .15s;
}}
.chat-input:focus{{border-color:#6ec6f5}}
.send-btn{{
  background:#6ec6f5;border:none;border-radius:8px;
  width:42px;flex-shrink:0;cursor:pointer;color:#111;font-size:14px;
  display:flex;align-items:center;justify-content:center;
  transition:background .15s;
}}
.send-btn:hover{{background:#5ab8ec}}
.typing{{display:flex;gap:4px;align-items:center;padding:4px 0}}
.typing span{{width:7px;height:7px;background:#6ec6f5;border-radius:50%;animation:blink 1.2s infinite}}
.typing span:nth-child(2){{animation-delay:.2s}}
.typing span:nth-child(3){{animation-delay:.4s}}
@keyframes blink{{0%,80%,100%{{opacity:.2}}40%{{opacity:1}}}}

/* ── USER ── */
.user-add-row{{display:flex;gap:8px;padding:0 14px 14px;flex-wrap:wrap}}
.u-input,.u-select{{
  background:#2a3040;border:1px solid #3a4452;color:#d8e0ec;
  padding:9px 12px;border-radius:8px;font-size:12px;font-family:inherit;
  outline:none;flex:1;min-width:100px;transition:border-color .15s;
}}
.u-input:focus{{border-color:#6ec6f5}}
.u-select option{{background:#2a3040}}
.add-btn{{
  background:#6ec6f5;border:none;border-radius:8px;
  padding:9px 14px;color:#111;font-size:12px;font-family:inherit;
  font-weight:600;cursor:pointer;white-space:nowrap;
  display:flex;align-items:center;gap:6px;
  transition:background .15s;
}}
.add-btn:hover{{background:#5ab8ec}}
.user-list{{display:flex;flex-direction:column;gap:8px;padding:0 14px 16px}}
.user-card{{
  background:#4e5760;border-radius:10px;padding:11px 13px;
  display:flex;align-items:center;gap:11px;
  box-shadow:0 2px 8px rgba(0,0,0,0.2);
}}
.user-avatar{{
  width:36px;height:36px;border-radius:50%;
  display:flex;align-items:center;justify-content:center;
  color:#fff;font-size:15px;font-weight:600;flex-shrink:0;
}}
.user-info{{flex:1;min-width:0}}
.user-name{{color:#eef0f2;font-size:13px;font-weight:500}}
.user-role{{color:#7a8a9a;font-size:10.5px;margin-top:2px;display:flex;align-items:center;gap:4px}}
.user-badge{{
  padding:3px 9px;border-radius:12px;font-size:10px;font-weight:600;flex-shrink:0;
  display:flex;align-items:center;gap:4px;
}}
.user-badge.admin{{background:rgba(192,74,0,0.2);color:#f08050}}
.user-badge.teknisi{{background:rgba(110,198,245,0.15);color:#6ec6f5}}
.user-badge.operator{{background:rgba(76,217,122,0.15);color:#4cd97a}}
.del-btn{{
  background:transparent;border:none;color:#6a7a8a;
  font-size:13px;cursor:pointer;padding:5px 6px;border-radius:5px;
  transition:color .15s,background .15s;
}}
.del-btn:hover{{color:#f06060;background:rgba(240,96,96,0.1)}}

/* ── SETTINGS ── */
.settings-group{{background:#4e5760;border-radius:10px;margin:0 14px 10px;box-shadow:0 2px 8px rgba(0,0,0,0.2);overflow:hidden}}
.settings-group-title{{
  color:#7a8a9a;font-size:10px;font-weight:600;letter-spacing:0.8px;text-transform:uppercase;
  padding:11px 15px 9px;border-bottom:1px solid rgba(255,255,255,0.06);
  display:flex;align-items:center;gap:7px;
}}
.setting-item{{display:flex;align-items:center;gap:12px;padding:12px 15px;border-bottom:1px solid rgba(255,255,255,0.04)}}
.setting-item:last-child{{border-bottom:none}}
.setting-info{{flex:1;min-width:0}}
.setting-name{{color:#d8e0ec;font-size:12.5px;font-weight:500;display:flex;align-items:center;gap:7px}}
.setting-name i{{color:#6ec6f5;font-size:12px;width:14px;text-align:center}}
.setting-desc{{color:#7a8a9a;font-size:10.5px;margin-top:3px;padding-left:21px}}
.toggle{{position:relative;display:inline-block;width:40px;height:22px;flex-shrink:0}}
.toggle input{{opacity:0;width:0;height:0}}
.slider{{position:absolute;inset:0;background:#3a4252;border-radius:22px;cursor:pointer;transition:.3s}}
.slider::before{{content:'';position:absolute;width:16px;height:16px;left:3px;bottom:3px;background:#7a8a9a;border-radius:50%;transition:.3s}}
input:checked+.slider{{background:#6ec6f5}}
input:checked+.slider::before{{transform:translateX(18px);background:#fff}}
.color-picks{{display:flex;gap:7px;align-items:center}}
.color-dot{{width:22px;height:22px;border-radius:50%;cursor:pointer;border:2px solid transparent;transition:border-color .15s,transform .15s}}
.color-dot:hover{{transform:scale(1.12)}}
.color-dot.active{{border-color:#fff}}
.danger-btn{{
  background:rgba(240,96,96,0.12);border:1px solid rgba(240,96,96,0.28);
  color:#f06060;padding:6px 12px;border-radius:6px;
  font-size:11px;font-family:inherit;cursor:pointer;
  display:flex;align-items:center;gap:5px;
  transition:background .15s;
}}
.danger-btn:hover{{background:rgba(240,96,96,0.22)}}
</style>
</head>
<body>
<div class="shell" id="shell">

  <div class="drawer-overlay" id="overlay" onclick="closeDrawer()"></div>

  <div class="drawer" id="drawer">
    <div class="drawer-header">
      <svg width="28" height="28" viewBox="0 0 40 40">
        <polygon points="20,3 37,20 20,37 3,20" fill="#c41a00" stroke="#e02200" stroke-width="0.8"/>
        <polygon points="20,10 30,20 20,30 10,20" fill="#1a1e22"/>
        <polygon points="20,15 25,20 20,25 15,20" fill="#c41a00" opacity="0.55"/>
      </svg>
      <div>
        <div class="drawer-brand">HYPERION DSX</div>
        <div class="drawer-sub">Fleet Management System</div>
      </div>
    </div>
    <nav class="drawer-nav">
      <div class="nav-item active" onclick="goTo('dashboard')">
        <i class="fa-solid fa-gauge nav-icon"></i> Dashboard
      </div>
      <div class="nav-item" onclick="goTo('ai')">
        <i class="fa-solid fa-robot nav-icon"></i> AI Assistant
      </div>
      <div class="nav-item" onclick="goTo('user')">
        <i class="fa-solid fa-users nav-icon"></i> Manajemen User
      </div>
      <div class="nav-item" onclick="goTo('settings')">
        <i class="fa-solid fa-gear nav-icon"></i> Pengaturan
      </div>
    </nav>
    <div class="drawer-footer"><i class="fa-solid fa-microchip"></i> HYPERION v2.4.1 &middot; &copy; 2025</div>
  </div>

  <div class="topbar">
    <button class="menu-btn" onclick="toggleDrawer()">
      <i class="fa-solid fa-bars"></i> Menu
    </button>
    <svg width="30" height="30" viewBox="0 0 40 40">
      <polygon points="20,3 37,20 20,37 3,20" fill="#c41a00" stroke="#e02200" stroke-width="0.8"/>
      <polygon points="20,10 30,20 20,30 10,20" fill="#1a1e22"/>
      <polygon points="20,15 25,20 20,25 15,20" fill="#c41a00" opacity="0.55"/>
    </svg>
  </div>

  <div class="content">
    {dashboard_html}
    {ai_html}
    {users_html}
    {settings_html}
  </div>

</div>

<script>
// ── Carousel ──────────────────────────────────────────────────────────────
const tractors = [
  {{name:'HYPERION DSX 3007', color:'#4a9e6e'}},
  {{name:'HYPERION DSX 2500', color:'#4a70d9'}},
  {{name:'HYPERION PRO 4000', color:'#b07af5'}},
];
let idx = 0;
function updateTractor() {{
  document.getElementById('tractor-name').textContent = tractors[idx].name;
  document.getElementById('tractor-icon').style.color = tractors[idx].color;
  document.getElementById('tractor-icon').style.filter = `drop-shadow(0 4px 16px ${{tractors[idx].color}}66)`;
}}
function prevTractor() {{ idx = (idx - 1 + tractors.length) % tractors.length; updateTractor(); }}
function nextTractor() {{ idx = (idx + 1) % tractors.length; updateTractor(); }}

// ── Navigation ────────────────────────────────────────────────────────────
function goTo(page) {{
  document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('active'));
  document.getElementById('page-' + page).classList.add('active');
  document.querySelector(`.nav-item[onclick="goTo('${{page}}')"]`).classList.add('active');
  closeDrawer();
}}

// ── Drawer ────────────────────────────────────────────────────────────────
function toggleDrawer() {{
  document.getElementById('drawer').classList.toggle('open');
  document.getElementById('overlay').classList.toggle('visible');
}}

function closeDrawer() {{
  document.getElementById('drawer').classList.remove('open');
  document.getElementById('overlay').classList.remove('visible');
}}

// ── AI Chat ───────────────────────────────────────────────────────────────
function sendMsg() {{
  const input = document.getElementById('chat-input');
  const text = input.value.trim();
  if(!text) return;
  
  const box = document.getElementById('chat-box');
  
  // Tampilkan pesan user
  box.innerHTML += `
    <div class="chat-msg user">
      <div class="chat-avatar user-av"><i class="fa-solid fa-user"></i></div>
      <div class="chat-bubble">${{text}}</div>
    </div>
  `;
  input.value = '';
  box.scrollTop = box.scrollHeight;
  
  // Tampilkan indikator typing AI
  const typingId = 'typing-' + Date.now();
  box.innerHTML += `
    <div class="chat-msg ai" id="${{typingId}}">
      <div class="chat-avatar ai-av"><i class="fa-solid fa-robot"></i></div>
      <div class="chat-bubble">
        <div class="typing"><span></span><span></span><span></span></div>
      </div>
    </div>
  `;
  box.scrollTop = box.scrollHeight;
  
  // Simulasi respon AI setelah 1.5 detik
  setTimeout(() => {{
    document.getElementById(typingId).remove();
    box.innerHTML += `
      <div class="chat-msg ai">
        <div class="chat-avatar ai-av"><i class="fa-solid fa-robot"></i></div>
        <div class="chat-bubble">Ini adalah simulasi frontend. Integrasi dengan backend model AI belum tersedia.</div>
      </div>
    `;
    box.scrollTop = box.scrollHeight;
  }}, 1500);
}}

function sendChip(btn) {{
  const input = document.getElementById('chat-input');
  input.value = btn.innerText;
  sendMsg();
}}

// ── User Management ───────────────────────────────────────────────────────
function addUser() {{
  const name = document.getElementById('new-user-name').value.trim();
  const role = document.getElementById('new-user-role').value;
  if(!name) return;
  
  const list = document.getElementById('user-list');
  const initial = name.charAt(0).toUpperCase();
  
  let badgeClass = 'operator';
  let icon = 'fa-user-gear';
  if(role === 'Admin') {{ badgeClass = 'admin'; icon = 'fa-shield-halved'; }}
  else if(role === 'Teknisi') {{ badgeClass = 'teknisi'; icon = 'fa-wrench'; }}
  
  list.innerHTML += `
    <div class="user-card">
      <div class="user-avatar" style="background:#6ec6f5">${{initial}}</div>
      <div class="user-info">
        <div class="user-name">${{name}}</div>
        <div class="user-role"><i class="fa-solid ${{icon}}"></i> ${{role}}</div>
      </div>
      <div class="user-badge ${{badgeClass}}"><i class="fa-solid ${{icon}}"></i> ${{role}}</div>
      <button class="del-btn" onclick="removeUser(this)"><i class="fa-solid fa-xmark"></i></button>
    </div>
  `;
  document.getElementById('new-user-name').value = '';
}}

function removeUser(btn) {{
  if(confirm('Hapus pengguna ini?')) {{
    btn.closest('.user-card').remove();
  }}
}}

// ── Settings ──────────────────────────────────────────────────────────────
function applyTheme(cb) {{
  if(!cb.checked) {{
    document.body.style.background = '#eef0f2';
    document.getElementById('shell').style.background = '#f8f9fa';
  }} else {{
    document.body.style.background = '#6e767d';
    document.getElementById('shell').style.background = '#78818a';
  }}
}}

function setAccent(color, el) {{
  document.querySelectorAll('.color-dot').forEach(d => d.classList.remove('active'));
  el.classList.add('active');
  // (Fungsi untuk integrasi variabel CSS bisa ditambahkan di sini)
}}

function setFontSize(size) {{
  document.body.style.fontSize = size + 'px';
}}
</script>
</body>
</html>
"""

# Render HTML di Streamlit dengan container height penuh
components.html(full_html, height=850, scrolling=True)