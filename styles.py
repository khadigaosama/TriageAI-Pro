MAIN_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

:root {
    --bg-primary: #0a0e27;
    --bg-secondary: #131842;
    --bg-card: rgba(255,255,255,0.05);
    --critical: #ff3860;
    --high: #ff8c42;
    --medium: #ffd166;
    --low: #06d6a0;
    --accent: #4cc9f0;
    --accent2: #7b2ff7;
    --text: #ffffff;
    --text-secondary: #a0a4b8;
    --border: rgba(255,255,255,0.08);
}

.stApp {
    background: linear-gradient(135deg, var(--bg-primary) 0%, var(--bg-secondary) 50%, #1a0a2e 100%) !important;
    font-family: 'Inter', sans-serif !important;
    color: var(--text);
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1137 0%, #131842 100%) !important;
    border-right: 1px solid var(--border) !important;
}

section[data-testid="stSidebar"] .stSelectbox > div > div,
section[data-testid="stSidebar"] .stNumberInput > div > div > input {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    color: white !important;
    border-radius: 10px !important;
}

h1, h2, h3, h4, h5 { color: #ffffff !important; }

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: rgba(255,255,255,0.03);
    border-radius: 16px;
    padding: 6px;
    border: 1px solid var(--border);
}

.stTabs [data-baseweb="tab"] {
    border-radius: 12px !important;
    color: var(--text-secondary) !important;
    font-weight: 500 !important;
    padding: 10px 24px !important;
    transition: all 0.3s ease !important;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, var(--accent2), var(--accent)) !important;
    color: white !important;
    font-weight: 600 !important;
    box-shadow: 0 4px 15px rgba(123,47,247,0.4) !important;
}

.stButton > button {
    background: linear-gradient(135deg, var(--accent2), var(--accent)) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.7rem 2rem !important;
    font-weight: 600 !important;
    font-size: 1rem !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 15px rgba(123,47,247,0.3) !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(123,47,247,0.5) !important;
}

.stDataFrame, .stTable {
    background: var(--bg-card) !important;
    border-radius: 16px !important;
    border: 1px solid var(--border) !important;
    backdrop-filter: blur(20px) !important;
}

div[data-testid="stMetric"] {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 16px !important;
    padding: 1rem !important;
    backdrop-filter: blur(20px) !important;
}

div[data-testid="stMetric"] label { color: var(--text-secondary) !important; }
div[data-testid="stMetric"] div[data-testid="stMetricValue"] { color: var(--text) !important; }

/* Glass card */
.glass-card {
    background: rgba(255,255,255,0.04);
    backdrop-filter: blur(20px);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    transition: all 0.3s ease;
}
.glass-card:hover {
    border-color: rgba(76,201,240,0.3);
    box-shadow: 0 8px 32px rgba(76,201,240,0.1);
    transform: translateY(-2px);
}

/* Header */
.app-header {
    text-align: center;
    padding: 2rem 0 1rem;
    position: relative;
}
.app-header h1 {
    font-size: 2.8rem !important;
    font-weight: 800 !important;
    background: linear-gradient(135deg, #4cc9f0, #7b2ff7, #ff3860);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.3rem;
}
.app-header p {
    color: var(--text-secondary);
    font-size: 1.1rem;
    font-weight: 300;
}

/* Heartbeat line */
.heartbeat-line {
    height: 40px;
    overflow: hidden;
    margin: 0.5rem 0 1.5rem;
}
.heartbeat-line svg { animation: heartbeat-scroll 3s linear infinite; }
@keyframes heartbeat-scroll {
    0% { transform: translateX(0); }
    100% { transform: translateX(-50%); }
}

/* Triage badge */
.triage-badge {
    display: inline-block;
    padding: 12px 32px;
    border-radius: 50px;
    font-size: 1.4rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 2px;
    animation: badge-pulse 2s ease-in-out infinite;
    margin: 1rem 0;
}
@keyframes badge-pulse {
    0%, 100% { box-shadow: 0 0 20px rgba(255,255,255,0.1); }
    50% { box-shadow: 0 0 40px rgba(255,255,255,0.3); }
}
.badge-critical { background: linear-gradient(135deg, #ff3860, #ff1744); color: white; }
.badge-high { background: linear-gradient(135deg, #ff8c42, #ff6d00); color: white; }
.badge-medium { background: linear-gradient(135deg, #ffd166, #ffab00); color: #1a1a2e; }
.badge-low { background: linear-gradient(135deg, #06d6a0, #00c853); color: #1a1a2e; }

/* Vital card */
.vital-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 1rem;
    text-align: center;
    transition: all 0.3s ease;
}
.vital-card:hover { border-color: rgba(76,201,240,0.4); transform: translateY(-3px); }
.vital-value { font-size: 1.8rem; font-weight: 700; color: var(--accent); }
.vital-label { font-size: 0.8rem; color: var(--text-secondary); margin-top: 4px; }
.vital-status { font-size: 0.75rem; margin-top: 4px; padding: 2px 8px; border-radius: 8px; display: inline-block; }
.status-normal { background: rgba(6,214,160,0.15); color: #06d6a0; }
.status-warning { background: rgba(255,209,102,0.15); color: #ffd166; }
.status-danger { background: rgba(255,56,96,0.15); color: #ff3860; }

/* Risk item */
.risk-item {
    background: rgba(255,255,255,0.03);
    border-left: 3px solid var(--accent);
    border-radius: 0 12px 12px 0;
    padding: 0.8rem 1rem;
    margin-bottom: 0.5rem;
    color: var(--text);
    font-size: 0.95rem;
}

/* Model comparison card */
.model-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 1.2rem;
    text-align: center;
    transition: all 0.3s ease;
}
.model-card.best { border-color: rgba(6,214,160,0.6); box-shadow: 0 0 20px rgba(6,214,160,0.15); }
.model-name { font-weight: 600; color: var(--text); margin-bottom: 0.5rem; }
.model-pred { font-size: 1.1rem; font-weight: 700; margin: 0.3rem 0; }
.model-conf { font-size: 0.85rem; color: var(--text-secondary); }

/* History row */
.history-row {
    background: rgba(255,255,255,0.03);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1rem;
    margin-bottom: 0.5rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.1); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: rgba(255,255,255,0.2); }

/* Footer */
.app-footer {
    text-align: center;
    padding: 2rem 0 1rem;
    color: var(--text-secondary);
    font-size: 0.8rem;
    border-top: 1px solid var(--border);
    margin-top: 3rem;
}
</style>
"""

HEARTBEAT_SVG = """
<div class="heartbeat-line">
<svg width="2000" height="40" viewBox="0 0 2000 40">
  <polyline points="0,20 80,20 100,20 110,5 120,35 130,10 140,30 150,20 200,20 280,20 300,20 310,5 320,35 330,10 340,30 350,20 400,20 480,20 500,20 510,5 520,35 530,10 540,30 550,20 600,20 680,20 700,20 710,5 720,35 730,10 740,30 750,20 800,20 880,20 900,20 910,5 920,35 930,10 940,30 950,20 1000,20"
  fill="none" stroke="url(#heartGrad)" stroke-width="2" stroke-linecap="round"/>
  <defs>
    <linearGradient id="heartGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#4cc9f0"/>
      <stop offset="50%" style="stop-color:#7b2ff7"/>
      <stop offset="100%" style="stop-color:#ff3860"/>
    </linearGradient>
  </defs>
</svg>
</div>
"""

RTL_CSS = """
<style>
.stApp { direction: rtl; text-align: right; font-family: 'Amiri', 'Inter', serif; font-size: 1.05rem; }
section[data-testid="stSidebar"] > div:first-child { direction: rtl; text-align: right; }
</style>
"""
