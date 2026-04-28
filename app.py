import streamlit as st
from agent import analyze_ticket
from utils import route_ticket, save_ticket_log, get_kpi_stats
from styles import get_css

st.set_page_config(
    page_title="AI Support Command Center",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Session State ──────────────────────────────────────────────────────────
for key, default in [
    ("theme",  "dark"),
    ("result", None),
    ("route",  None),
    ("tone",   "Professional"),
]:
    if key not in st.session_state:
        st.session_state[key] = default

st.markdown(get_css(st.session_state.theme), unsafe_allow_html=True)

# ── Helper ─────────────────────────────────────────────────────────────────
def _badge(value: str) -> str:
    v = value.lower()
    cls = ("b-high"   if v in ("high", "angry", "frustrated") else
           "b-medium" if v in ("medium", "neutral") else
           "b-low"    if v in ("low", "calm") else
           "b-default")
    return f'<span class="badge {cls}">{value}</span>'


# ── Page Header ────────────────────────────────────────────────────────────
hcol, tcol = st.columns([5.5, 0.85])

with hcol:
    st.markdown("""
    <div class="page-header">
        <div class="hdr-title">⚡ AI Support Command Center</div>
        <div class="hdr-sub">
            Real-time intelligence &nbsp;·&nbsp; Churn detection &nbsp;·&nbsp;
            Smart routing &nbsp;·&nbsp; Revenue protection
        </div>
    </div>
    """, unsafe_allow_html=True)

with tcol:
    st.markdown("<br><br>", unsafe_allow_html=True)
    toggle_label = "☀️  Light" if st.session_state.theme == "dark" else "🌙  Dark"
    if st.button(toggle_label, key="theme_toggle", use_container_width=True):
        st.session_state.theme = "light" if st.session_state.theme == "dark" else "dark"
        st.rerun()


# ── KPI Row ────────────────────────────────────────────────────────────────
stats = get_kpi_stats()

kpi_data = [
    ("🎫", "Tickets Today",   stats["total"],         "All analyzed today",    "linear-gradient(90deg,#6366F1,#8B5CF6)"),
    ("⚠️",  "Churn Alerts",    stats["high_churn"],    "High churn-risk",       "linear-gradient(90deg,#EF4444,#F97316)"),
    ("💰", "Revenue at Risk", stats["high_revenue"],  "High revenue-risk",     "linear-gradient(90deg,#F59E0B,#EAB308)"),
    ("🔥", "High Priority",   stats["high_priority"], "Urgent tickets today",  "linear-gradient(90deg,#10B981,#06B6D4)"),
]

for col, (icon, lbl, val, sub, grad) in zip(st.columns(4), kpi_data):
    with col:
        st.markdown(f"""
        <div class="metric-wrap">
            <div class="metric-stripe" style="background:{grad}"></div>
            <span class="metric-icon">{icon}</span>
            <div class="metric-lbl">{lbl}</div>
            <div class="metric-val">{val}</div>
            <div class="metric-sub">{sub}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Main Layout ────────────────────────────────────────────────────────────
left, right = st.columns([1.1, 1.45])


# ── Left Panel: Input ──────────────────────────────────────────────────────
with left:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📝 &nbsp;Customer Ticket</div>', unsafe_allow_html=True)

    user_input = st.text_area(
        "Customer Message",
        placeholder=(
            "Paste the customer's message here…\n\n"
            "Example: I've been double-charged this month and have received no "
            "response from your support team. This is completely unacceptable…"
        ),
        height=230,
    )

    tone = st.selectbox(
        "Response Tone",
        ["Professional", "Friendly", "VIP Concierge", "Retention-Focused"],
        index=["Professional", "Friendly", "VIP Concierge", "Retention-Focused"]
              .index(st.session_state.tone),
    )
    st.session_state.tone = tone

    st.markdown("<br>", unsafe_allow_html=True)
    run = st.button("⚡  Analyze Ticket", use_container_width=True)

    # Run analysis here so the right column picks up the fresh result
    if run:
        if user_input.strip():
            with st.spinner("🤖 Analyzing ticket…"):
                result = analyze_ticket(user_input, tone)
                route  = route_ticket(result["department"])
                save_ticket_log(user_input, result)
                st.session_state.result = result
                st.session_state.route  = route
        else:
            st.warning("⚠️ Please enter a customer message before analyzing.")

    # Quick snapshot (appears after first analysis)
    if st.session_state.result:
        r = st.session_state.result
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(
            '<div class="section-title" style="border-top:1px solid var(--b,#30363D);'
            'padding-top:1rem;margin-top:0.5rem">📊 &nbsp;Quick Snapshot</div>',
            unsafe_allow_html=True,
        )
        st.markdown(f"""
        <div class="res-grid">
            <div class="res-item">
                <div class="res-lbl">Category</div>
                <div class="res-val">{r["category"]}</div>
            </div>
            <div class="res-item">
                <div class="res-lbl">Priority</div>
                <div class="res-val">{_badge(r["priority"])}</div>
            </div>
            <div class="res-item">
                <div class="res-lbl">Sentiment</div>
                <div class="res-val">{_badge(r["sentiment"])}</div>
            </div>
            <div class="res-item">
                <div class="res-lbl">Churn Risk</div>
                <div class="res-val">{_badge(r["churn_risk"])}</div>
            </div>
            <div class="res-item">
                <div class="res-lbl">Revenue Risk</div>
                <div class="res-val">{_badge(r["revenue_risk"])}</div>
            </div>
            <div class="res-item">
                <div class="res-lbl">Department</div>
                <div class="res-val">{r["department"]}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)


# ── Right Panel: Results ───────────────────────────────────────────────────
with right:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">🤖 &nbsp;AI Analysis</div>', unsafe_allow_html=True)

    if not st.session_state.result:
        st.markdown("""
        <div class="empty-state">
            <div class="empty-state-icon">🎯</div>
            <div class="empty-state-title">Ready to Analyze</div>
            <div class="empty-state-sub">
                Paste a customer message on the left<br>
                and click <strong>Analyze Ticket</strong> to get<br>
                AI-powered insights and a suggested reply.
            </div>
        </div>
        """, unsafe_allow_html=True)

    else:
        r     = st.session_state.result
        route = st.session_state.route

        tab1, tab2, tab3, tab4 = st.tabs([
            "🧠 AI Decision",
            "💬 Suggested Reply",
            "🔍 Reasoning",
            "📋 Execution Log",
        ])

        with tab1:
            st.markdown(f"""
            <div class="info-block">
                <div class="info-block-lbl">Customer Persona</div>
                <div class="info-block-val">{r["customer_persona"]}</div>
            </div>
            <div class="info-block">
                <div class="info-block-lbl">Recommended Action</div>
                <div class="info-block-val">{r["recommended_action"]}</div>
            </div>
            """, unsafe_allow_html=True)

            st.json({
                "category":     r["category"],
                "priority":     r["priority"],
                "sentiment":    r["sentiment"],
                "churn_risk":   r["churn_risk"],
                "revenue_risk": r["revenue_risk"],
                "department":   r["department"],
            })

        with tab2:
            st.markdown(
                f'<div class="reply-box">{r["reply"]}</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<div class="route-box">✅ &nbsp;{route}</div>',
                unsafe_allow_html=True,
            )

        with tab3:
            for i, item in enumerate(r.get("reasoning", []), 1):
                st.markdown(f"""
                <div class="reasoning-item">
                    <div class="reasoning-num">{i}</div>
                    <div>{item}</div>
                </div>
                """, unsafe_allow_html=True)

        with tab4:
            st.markdown(
                f'<div class="route-box">✅ &nbsp;{route}</div>',
                unsafe_allow_html=True,
            )
            st.markdown("<br>", unsafe_allow_html=True)
            st.json({
                "status":          "completed",
                "routed_to":       r["department"],
                "execution":       route,
                "tone_applied":    st.session_state.tone,
                "model":           "gpt-4o-mini",
                "response_format": "json_object",
            })

    st.markdown('</div>', unsafe_allow_html=True)
