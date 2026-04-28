def get_css(theme: str = "dark") -> str:
    dark = theme == "dark"

    # ── Color Tokens ─────────────────────────────────────────────────────
    BG      = "#0D1117"   if dark else "#F0F4FF"
    CARD    = "#161B22"   if dark else "#FFFFFF"
    CARD2   = "#1C2333"   if dark else "#F8FAFC"
    BORDER  = "#30363D"   if dark else "#E2E8F0"
    BORDER2 = "#21262D"   if dark else "#CBD5E1"
    ACCENT  = "#7C83F5"   if dark else "#6366F1"
    ACCENT2 = "#38BDF8"   if dark else "#0EA5E9"
    SUCCESS = "#3FB950"   if dark else "#10B981"
    WARN    = "#D29922"   if dark else "#D97706"
    DANGER  = "#F85149"   if dark else "#EF4444"
    T1      = "#E6EDF3"   if dark else "#0F172A"
    T2      = "#8B949E"   if dark else "#64748B"
    GLOW    = "rgba(124,131,245,0.20)" if dark else "rgba(99,102,241,0.12)"
    SHADOW  = "rgba(0,0,0,0.30)"       if dark else "rgba(15,23,42,0.06)"
    HDR     = ("linear-gradient(135deg,#0D0A2E 0%,#1A1040 45%,#0D1B3E 100%)"
               if dark else
               "linear-gradient(135deg,#4F46E5 0%,#7C3AED 55%,#2563EB 100%)")

    return f"""
<style>
/* ─── Base ─────────────────────────────────────────────────────────────── */
.stApp, [data-testid="stAppViewContainer"] {{
    background: {BG} !important;
}}
.main .block-container {{
    padding: 1.5rem 2rem 3rem !important;
    max-width: 1400px !important;
}}

/* ─── Sidebar ───────────────────────────────────────────────────────────── */
section[data-testid="stSidebar"] > div:first-child {{
    background: {CARD} !important;
    border-right: 1px solid {BORDER} !important;
}}

/* ─── Page Header ───────────────────────────────────────────────────────── */
.page-header {{
    background: {HDR};
    padding: 2rem 2.5rem;
    border-radius: 20px;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
    border: 1px solid rgba(255,255,255,0.06);
    box-shadow: 0 8px 40px rgba(0,0,0,0.25);
}}
.page-header::after {{
    content: '';
    position: absolute;
    top: -80px; right: -80px;
    width: 300px; height: 300px;
    background: radial-gradient(circle, rgba(124,131,245,0.3) 0%, transparent 70%);
    pointer-events: none;
}}
.page-header::before {{
    content: '';
    position: absolute;
    bottom: -60px; left: -30px;
    width: 220px; height: 220px;
    background: radial-gradient(circle, rgba(56,189,248,0.2) 0%, transparent 70%);
    pointer-events: none;
}}
.hdr-title {{
    font-size: 1.85rem;
    font-weight: 900;
    color: #FFFFFF !important;
    margin: 0;
    letter-spacing: -0.5px;
    position: relative;
    z-index: 1;
}}
.hdr-sub {{
    color: rgba(255,255,255,0.65);
    margin-top: 0.4rem;
    font-size: 0.875rem;
    position: relative;
    z-index: 1;
    letter-spacing: 0.02em;
}}

/* ─── Buttons ───────────────────────────────────────────────────────────── */
.stButton > button {{
    background: linear-gradient(135deg, {ACCENT}, {ACCENT2}) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.55rem 1.4rem !important;
    font-weight: 700 !important;
    font-size: 0.875rem !important;
    cursor: pointer !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 4px 15px {GLOW} !important;
    width: 100% !important;
    letter-spacing: 0.02em !important;
}}
.stButton > button:hover {{
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 28px {GLOW} !important;
    filter: brightness(1.06) !important;
}}
.stButton > button:active {{
    transform: translateY(0) !important;
}}

/* ─── Metric Cards ──────────────────────────────────────────────────────── */
.metric-wrap {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 16px;
    padding: 1.2rem 1.4rem;
    box-shadow: 0 4px 20px {SHADOW};
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    position: relative;
    overflow: hidden;
    height: 100%;
}}
.metric-wrap:hover {{
    transform: translateY(-3px);
    box-shadow: 0 10px 36px {GLOW};
}}
.metric-stripe {{
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    border-radius: 16px 16px 0 0;
}}
.metric-icon {{ font-size: 1.5rem; margin-bottom: 0.55rem; display: block; }}
.metric-lbl {{
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.09em;
    color: {T2};
    margin-bottom: 0.3rem;
}}
.metric-val {{
    font-size: 2rem;
    font-weight: 900;
    color: {T1};
    line-height: 1.1;
}}
.metric-sub {{
    font-size: 0.72rem;
    color: {T2};
    margin-top: 0.3rem;
}}

/* ─── Section Cards ─────────────────────────────────────────────────────── */
.section-card {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 16px;
    padding: 1.5rem;
    box-shadow: 0 4px 20px {SHADOW};
}}
.section-title {{
    font-size: 0.75rem;
    font-weight: 800;
    color: {T1};
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 1rem;
    padding-bottom: 0.75rem;
    border-bottom: 1px solid {BORDER};
    display: flex;
    align-items: center;
    gap: 0.5rem;
}}

/* ─── Text Area ─────────────────────────────────────────────────────────── */
.stTextArea textarea {{
    background: {CARD2} !important;
    border: 1.5px solid {BORDER} !important;
    border-radius: 12px !important;
    color: {T1} !important;
    font-size: 0.9rem !important;
    line-height: 1.65 !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
    resize: vertical !important;
}}
.stTextArea textarea:focus {{
    border-color: {ACCENT} !important;
    box-shadow: 0 0 0 3px {GLOW} !important;
    outline: none !important;
}}
.stTextArea textarea::placeholder {{ color: {T2} !important; opacity: 0.6 !important; }}
.stTextArea label {{
    color: {T2} !important;
    font-weight: 700 !important;
    font-size: 0.72rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.09em !important;
}}

/* ─── Selectbox ─────────────────────────────────────────────────────────── */
.stSelectbox > div > div {{
    background: {CARD2} !important;
    border: 1.5px solid {BORDER} !important;
    border-radius: 10px !important;
    color: {T1} !important;
    transition: border-color 0.2s !important;
}}
.stSelectbox label {{
    color: {T2} !important;
    font-weight: 700 !important;
    font-size: 0.72rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.09em !important;
}}

/* ─── Badges ────────────────────────────────────────────────────────────── */
.badge {{
    display: inline-flex;
    align-items: center;
    padding: 3px 11px;
    border-radius: 20px;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.04em;
}}
.b-high    {{ background: rgba(248,81,73,0.12);   color: {DANGER};  border: 1px solid rgba(248,81,73,0.3); }}
.b-medium  {{ background: rgba(210,153,34,0.12);  color: {WARN};    border: 1px solid rgba(210,153,34,0.3); }}
.b-low     {{ background: rgba(63,185,80,0.12);   color: {SUCCESS}; border: 1px solid rgba(63,185,80,0.3); }}
.b-default {{ background: rgba(124,131,245,0.12); color: {ACCENT};  border: 1px solid rgba(124,131,245,0.3); }}

/* ─── Result Grid ───────────────────────────────────────────────────────── */
.res-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin: 0.75rem 0;
}}
.res-item {{
    background: {CARD2};
    border: 1px solid {BORDER2};
    border-radius: 12px;
    padding: 0.85rem 1rem;
    transition: border-color 0.2s;
}}
.res-item:hover {{ border-color: {ACCENT}; }}
.res-lbl {{
    font-size: 0.67rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.09em;
    color: {T2};
    margin-bottom: 0.35rem;
}}
.res-val {{
    font-size: 0.88rem;
    font-weight: 600;
    color: {T1};
}}

/* ─── Reply Box ─────────────────────────────────────────────────────────── */
.reply-box {{
    background: {CARD2};
    border: 1px solid {BORDER};
    border-left: 4px solid {ACCENT};
    border-radius: 0 12px 12px 0;
    padding: 1.25rem 1.5rem 1.25rem 1.75rem;
    color: {T1};
    font-size: 0.92rem;
    line-height: 1.75;
    margin: 0.5rem 0 0.75rem;
    position: relative;
}}
.reply-box::before {{
    content: '"';
    position: absolute;
    top: -6px; left: 0.9rem;
    font-size: 2.25rem;
    color: {ACCENT};
    opacity: 0.22;
    line-height: 1;
    font-family: Georgia, serif;
}}

/* ─── Reasoning ─────────────────────────────────────────────────────────── */
.reasoning-item {{
    display: flex;
    align-items: flex-start;
    gap: 0.75rem;
    padding: 0.85rem 1rem;
    background: {CARD2};
    border: 1px solid {BORDER2};
    border-radius: 10px;
    margin-bottom: 0.5rem;
    color: {T1};
    font-size: 0.87rem;
    line-height: 1.6;
    transition: border-color 0.2s;
}}
.reasoning-item:hover {{ border-color: {ACCENT}; }}
.reasoning-num {{
    background: linear-gradient(135deg, {ACCENT}, {ACCENT2});
    color: white;
    border-radius: 50%;
    min-width: 26px;
    height: 26px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.7rem;
    font-weight: 800;
    flex-shrink: 0;
}}

/* ─── Route Box ─────────────────────────────────────────────────────────── */
.route-box {{
    display: flex;
    align-items: center;
    gap: 0.6rem;
    background: rgba(63,185,80,0.08);
    border: 1px solid rgba(63,185,80,0.25);
    border-radius: 10px;
    padding: 0.85rem 1.1rem;
    color: {SUCCESS};
    font-weight: 700;
    font-size: 0.9rem;
    margin: 0.5rem 0;
}}

/* ─── Tabs ──────────────────────────────────────────────────────────────── */
.stTabs [data-baseweb="tab-list"] {{
    background: {CARD2} !important;
    border-radius: 12px !important;
    padding: 4px !important;
    border: 1px solid {BORDER} !important;
    gap: 2px !important;
}}
.stTabs [data-baseweb="tab"] {{
    background: transparent !important;
    color: {T2} !important;
    border-radius: 9px !important;
    font-weight: 600 !important;
    font-size: 0.8rem !important;
    border: none !important;
    transition: all 0.15s ease !important;
    padding: 6px 14px !important;
}}
.stTabs [aria-selected="true"] {{
    background: linear-gradient(135deg, {ACCENT}, {ACCENT2}) !important;
    color: white !important;
    box-shadow: 0 2px 10px {GLOW} !important;
}}
.stTabs [data-baseweb="tab-panel"] {{ padding-top: 0.75rem !important; }}

/* ─── Misc ──────────────────────────────────────────────────────────────── */
hr {{
    border: none !important;
    border-top: 1px solid {BORDER} !important;
    margin: 1rem 0 !important;
}}
.stMarkdown p, .stMarkdown li {{ color: {T1} !important; }}
h1, h2, h3, h4, h5 {{ color: {T1} !important; }}
.stSpinner > div {{ border-top-color: {ACCENT} !important; }}

::-webkit-scrollbar {{ width: 5px; height: 5px; }}
::-webkit-scrollbar-track {{ background: {BG}; }}
::-webkit-scrollbar-thumb {{ background: {BORDER}; border-radius: 10px; }}
::-webkit-scrollbar-thumb:hover {{ background: {ACCENT}; }}

/* ─── Empty / Placeholder ───────────────────────────────────────────────── */
.empty-state {{
    text-align: center;
    padding: 4rem 2rem;
    color: {T2};
}}
.empty-state-icon {{ font-size: 3.5rem; margin-bottom: 1rem; opacity: 0.7; }}
.empty-state-title {{
    font-size: 1.05rem;
    font-weight: 700;
    color: {T1};
    margin-bottom: 0.5rem;
}}
.empty-state-sub {{
    font-size: 0.85rem;
    line-height: 1.6;
    color: {T2};
}}

/* ─── Info Row (persona / action) ───────────────────────────────────────── */
.info-block {{ margin-bottom: 1rem; }}
.info-block-lbl {{
    font-size: 0.68rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: {T2};
    margin-bottom: 0.3rem;
}}
.info-block-val {{
    font-size: 0.92rem;
    font-weight: 500;
    color: {T1};
    line-height: 1.55;
}}
</style>
"""
