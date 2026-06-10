import streamlit as st
from crew import OdwenLogisticsCrew
import os
from dotenv import load_dotenv

load_dotenv()

# Page Config
st.set_page_config(
    page_title="NexaFlow | Intelligent Supply Chain AI",
    page_icon="⬡",
    layout="wide"
)

# Premium Styling
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,300&family=Syne:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .main, .stApp {
        background: #f4f1eb;
    }

    /* Grain texture overlay */
    .stApp::before {
        content: '';
        position: fixed;
        top: 0; left: 0; right: 0; bottom: 0;
        background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)' opacity='0.04'/%3E%3C/svg%3E");
        pointer-events: none;
        z-index: 0;
        opacity: 0.5;
    }

    /* Header */
    .header-container {
        background: #1a1a18;
        border-radius: 20px;
        padding: 32px 40px;
        margin-bottom: 28px;
        position: relative;
        overflow: hidden;
    }

    .header-container::after {
        content: '⬡';
        position: absolute;
        right: 40px;
        top: 50%;
        transform: translateY(-50%);
        font-size: 7rem;
        color: rgba(255,255,255,0.04);
        line-height: 1;
        pointer-events: none;
    }

    .header-eyebrow {
        font-family: 'Syne', sans-serif;
        font-size: 0.68rem;
        font-weight: 600;
        color: #c8b97a;
        text-transform: uppercase;
        letter-spacing: 3px;
        margin-bottom: 10px;
    }

    .header-title {
        font-family: 'Syne', sans-serif;
        font-size: 2.4rem;
        font-weight: 800;
        color: #f4f1eb;
        margin: 0;
        line-height: 1.15;
        letter-spacing: -0.5px;
    }

    .header-title span {
        color: #c8b97a;
    }

    .header-subtitle {
        font-size: 0.9rem;
        color: #7a7a70;
        margin-top: 10px;
        font-weight: 400;
        max-width: 520px;
    }

    .header-pills {
        display: flex;
        gap: 8px;
        margin-top: 18px;
        flex-wrap: wrap;
    }

    .pill {
        background: rgba(200, 185, 122, 0.12);
        border: 1px solid rgba(200, 185, 122, 0.25);
        color: #c8b97a;
        font-size: 0.7rem;
        font-weight: 600;
        padding: 5px 12px;
        border-radius: 100px;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        font-family: 'Syne', sans-serif;
    }

    /* Chat bubbles */
    .chat-bubble-user {
        background: #1a1a18;
        border-radius: 18px 18px 4px 18px;
        padding: 14px 20px;
        color: #f4f1eb;
        font-size: 0.92rem;
        max-width: 72%;
        margin-left: auto;
        box-shadow: 0 4px 20px rgba(26,26,24,0.15);
        line-height: 1.6;
    }

    .chat-bubble-bot {
        background: #ffffff;
        border: 1px solid #e5e0d5;
        border-radius: 4px 18px 18px 18px;
        padding: 20px 24px;
        color: #2a2a26;
        font-size: 0.92rem;
        line-height: 1.8;
        max-width: 88%;
        box-shadow: 0 2px 16px rgba(0,0,0,0.06);
    }

    .agent-label {
        font-family: 'Syne', sans-serif;
        font-size: 0.68rem;
        color: #c8b97a;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-bottom: 8px;
        display: flex;
        align-items: center;
        gap: 6px;
    }

    .agent-label::before {
        content: '';
        display: inline-block;
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background: #c8b97a;
        box-shadow: 0 0 8px rgba(200,185,122,0.6);
    }

    /* Input area */
    .stTextArea > div > div > textarea {
        background: #ffffff !important;
        border: 1.5px solid #e5e0d5 !important;
        border-radius: 14px !important;
        color: #1a1a18 !important;
        font-family: 'DM Sans', sans-serif !important;
        font-size: 0.93rem !important;
        padding: 16px !important;
        transition: border-color 0.2s ease !important;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04) !important;
    }

    .stTextArea > div > div > textarea:focus {
        border-color: #1a1a18 !important;
        box-shadow: 0 0 0 3px rgba(26,26,24,0.08) !important;
    }

    .stTextArea > div > div > textarea::placeholder {
        color: #a8a39a !important;
    }

    /* Button */
    .stButton > button {
        width: 100%;
        background: #1a1a18 !important;
        color: #f4f1eb !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 16px 24px !important;
        font-size: 0.9rem !important;
        font-weight: 600 !important;
        font-family: 'Syne', sans-serif !important;
        letter-spacing: 0.5px !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 4px 16px rgba(26,26,24,0.2) !important;
        text-transform: uppercase !important;
    }

    .stButton > button:hover {
        background: #333330 !important;
        box-shadow: 0 6px 24px rgba(26,26,24,0.3) !important;
        transform: translateY(-1px) !important;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: #1a1a18 !important;
        border-right: 1px solid #2a2a26 !important;
    }

    .sidebar-logo {
        text-align: center;
        padding: 24px 0 16px 0;
        border-bottom: 1px solid #2a2a26;
        margin-bottom: 20px;
    }

    .sidebar-logo-mark {
        font-size: 2.2rem;
        line-height: 1;
        color: #c8b97a;
    }

    .sidebar-logo-name {
        font-family: 'Syne', sans-serif;
        font-size: 1.2rem;
        font-weight: 800;
        color: #f4f1eb;
        margin-top: 8px;
        letter-spacing: 1px;
    }

    .sidebar-logo-tag {
        font-size: 0.65rem;
        color: #5a5a52;
        letter-spacing: 3px;
        text-transform: uppercase;
        margin-top: 2px;
    }

    .sidebar-card {
        background: #222220;
        border: 1px solid #2e2e2a;
        border-radius: 12px;
        padding: 14px 16px;
        margin-bottom: 10px;
    }

    .sidebar-card h4 {
        font-family: 'Syne', sans-serif;
        color: #5a5a52;
        font-size: 0.62rem;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin: 0 0 7px 0;
        font-weight: 600;
    }

    .sidebar-card p {
        color: #c8c4bc;
        font-size: 0.82rem;
        margin: 0;
        line-height: 1.6;
    }

    .sidebar-card p strong {
        color: #f4f1eb;
    }

    .divider {
        border: none;
        border-top: 1px solid #2a2a26;
        margin: 18px 0;
    }

    /* Empty state */
    .empty-state {
        text-align: center;
        padding: 60px 20px;
        color: #a8a39a;
    }

    .empty-state-icon {
        font-size: 3rem;
        margin-bottom: 16px;
        opacity: 0.4;
    }

    .empty-state-text {
        font-size: 0.88rem;
        line-height: 1.7;
        max-width: 400px;
        margin: 0 auto;
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #b0ab9e;
        font-size: 0.73rem;
        padding: 16px 0 8px 0;
        border-top: 1px solid #e5e0d5;
        margin-top: 24px;
        font-family: 'Syne', sans-serif;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }
    </style>
""", unsafe_allow_html=True)

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
        <div class="sidebar-logo">
            <div class="sidebar-logo-mark">⬡</div>
            <div class="sidebar-logo-name">NexaFlow</div>
            <div class="sidebar-logo-tag">Supply Chain AI</div>
        </div>
    """, unsafe_allow_html=True)

    api_ready = os.getenv("GROQ_API_KEY") and os.getenv("GROQ_API_KEY") != "your_groq_api_key_here"
    status_color = "#22c55e" if api_ready else "#ef4444"
    status_text = "All Systems Operational" if api_ready else "API Key Required"

    st.markdown(f"""
        <div class="sidebar-card">
            <h4>System Status</h4>
            <p><span style="display:inline-block;width:7px;height:7px;border-radius:50%;background:{status_color};box-shadow:0 0 6px {status_color};margin-right:6px;vertical-align:middle;"></span>{status_text}</p>
        </div>
        <div class="sidebar-card">
            <h4>Inference Engine</h4>
            <p><strong>Llama 3.3 70B</strong> via Groq</p>
        </div>
        <div class="sidebar-card">
            <h4>Active Agents</h4>
            <p>
                🏭 &nbsp;Warehouse Intelligence<br>
                🗺️ &nbsp;Route Optimization<br>
                📋 &nbsp;Logistics Orchestrator
            </p>
        </div>
        <div class="sidebar-card">
            <h4>Coverage Zones</h4>
            <p>Delhi · Noida · Gurugram<br><span style="color:#5a5a52;font-size:0.78rem;">NCR Metropolitan Region</span></p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown('<hr class="divider">', unsafe_allow_html=True)
    st.markdown("""
        <div style="font-size:0.68rem; color:#3a3a36; text-align:center; font-family:'Syne',sans-serif; text-transform:uppercase; letter-spacing:1px;">
            NexaFlow Platform · v2.1.0<br>
            <span style="color:#2a2a26;">Powered by CrewAI</span>
        </div>
    """, unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
    <div class="header-container">
        <div class="header-eyebrow">Multi-Agent Orchestration Platform</div>
        <div class="header-title">NexaFlow <span>Supply Chain</span> Intelligence</div>
        <div class="header-subtitle">Autonomous AI agents collaborate in real-time to optimize your logistics — route planning, cost analysis, and warehouse coordination.</div>
        <div class="header-pills">
            <span class="pill">⚡ Real-time Planning</span>
            <span class="pill">⬡ Multi-Agent</span>
            <span class="pill">◎ NCR Coverage</span>
            <span class="pill">▲ Cost Optimized</span>
        </div>
    </div>
""", unsafe_allow_html=True)

# ── Chat history ──────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

# Empty state
if not st.session_state.messages:
    st.markdown("""
        <div class="empty-state">
            <div class="empty-state-icon">⬡</div>
            <div class="empty-state-text">
                Your AI agents are standing by.<br>
                Describe a shipment below to generate an intelligent logistics plan.
            </div>
        </div>
    """, unsafe_allow_html=True)

# Display existing chat
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"""
            <div style="display:flex; justify-content:flex-end; margin: 12px 0;">
                <div class="chat-bubble-user">{msg["content"]}</div>
            </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
            <div style="margin: 12px 0;">
                <div class="agent-label">NexaFlow Agent Network</div>
                <div class="chat-bubble-bot">{msg["content"]}</div>
            </div>
        """, unsafe_allow_html=True)

# ── Input ─────────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
col1, col2 = st.columns([5, 1])
with col1:
    query = st.text_area(
        "Shipment request",
        placeholder="e.g., Ship 500 TVs from Noida warehouse to Connaught Place, Delhi — need fastest route and cost breakdown",
        height=82,
        label_visibility="collapsed",
        key="query_input"
    )
with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    submit = st.button("Run Agents →")

# ── Processing ────────────────────────────────────────────────────────────────
if submit:
    if not query.strip():
        st.warning("Please describe your shipment request.")
    elif not api_ready:
        st.error("GROQ_API_KEY not configured. Please update your .env file.")
    else:
        st.session_state.messages.append({"role": "user", "content": query})

        st.markdown(f"""
            <div style="display:flex; justify-content:flex-end; margin: 12px 0;">
                <div class="chat-bubble-user">{query}</div>
            </div>
        """, unsafe_allow_html=True)

        with st.spinner("Agent network processing your request..."):
            try:
                crew_manager = OdwenLogisticsCrew()
                result = crew_manager.run(query)
                result_text = str(result) if not isinstance(result, str) else result

                st.session_state.messages.append({"role": "assistant", "content": result_text})

                st.markdown(f"""
                    <div style="margin: 12px 0;">
                        <div class="agent-label">NexaFlow Agent Network</div>
                        <div class="chat-bubble-bot">{result_text}</div>
                    </div>
                """, unsafe_allow_html=True)

            except Exception as e:
                st.error(f"An error occurred: {str(e)}")

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
    <div class="footer">
        NexaFlow Supply Chain Intelligence &nbsp;·&nbsp; Multi-Agent Orchestration &nbsp;·&nbsp; NCR Region
    </div>
""", unsafe_allow_html=True)