import streamlit as st
import pickle
import numpy as np

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================
st.set_page_config(
    page_title="Placement IQ | AI Career Predictor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# =========================================================
# 2. BACKEND LOAD (UNCHANGED LOGIC)
# =========================================================
model = pickle.load(open('model.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))

# =========================================================
# 3. THEME STATE
# =========================================================
if "theme" not in st.session_state:
    st.session_state.theme = "dark"

top_left, top_right = st.columns([5, 1])

with top_right:
    st.markdown(
        f"""
        <div style="
            font-size:14px;
            font-weight:600;
            color:{{C['text_subtitle']}};
            margin-bottom:4px;
        ">
            Dark Mode
        </div>
        """,
        unsafe_allow_html=True,
    )

    is_dark = st.toggle(
        "",
        value=(st.session_state.theme == "dark"),
        label_visibility="collapsed",
    )

    st.session_state.theme = "dark" if is_dark else "light"

THEME = st.session_state.theme

if THEME == "dark":
    C = {
        "bg_grad": "radial-gradient(circle at 15% 15%, #1a2138 0%, #0b0e17 45%, #05070c 100%)",
        "text_primary": "#e6e8f0",
        "text_hero": "#ffffff",
        "text_hero_mid": "#b8c1ff",
        "text_hero_end": "#8b93ff",
        "text_subtitle": "#9aa1b9",
        "card_bg": "rgba(255, 255, 255, 0.045)",
        "card_border": "rgba(255, 255, 255, 0.09)",
        "card_shadow": "0 8px 32px rgba(0, 0, 0, 0.35)",
        "label_color": "#8b93b0",
        "title_color": "#f2f3f9",
        "value_color": "#ffffff",
        "unit_color": "#7d84a0",
        "track_bg": "rgba(255,255,255,0.08)",
        "footnote": "#5b6178",
        "badge_bg": "rgba(99, 102, 241, 0.12)",
        "badge_border": "rgba(99, 102, 241, 0.35)",
        "badge_text": "#a5b4fc",
    }

else:
    C = {
        # ===== Premium Light Theme =====
        "bg_grad": """
        radial-gradient(circle at 12% 12%,
        #ffffff 0%,
        #f8faff 28%,
        #f2f5ff 55%,
        #edf1ff 78%,
        #e8ecfb 100%)
        """,

        # Text
        "text_primary": "#1E293B",
        "text_hero": "#0F172A",
        "text_hero_mid": "#4F46E5",
        "text_hero_end": "#7C3AED",
        "text_subtitle": "#64748B",

        # Glass Card
        "card_bg": """
        linear-gradient(
            145deg,
            rgba(255,255,255,.88),
            rgba(255,255,255,.72)
        )
        """,

        "card_border": "rgba(255,255,255,.65)",

        # Premium Floating Shadow
        "card_shadow": """
        0 18px 45px rgba(15,23,42,.08),
        0 6px 18px rgba(99,102,241,.08),
        inset 0 1px 0 rgba(255,255,255,.95)
        """,

        # Labels
        "label_color": "#64748B",
        "title_color": "#111827",
        "value_color": "#111827",
        "unit_color": "#64748B",

        # Slider Track
        "track_bg": "rgba(148,163,184,.18)",

        # Footer
        "footnote": "#94A3B8",

        # Badge
        "badge_bg": "rgba(99,102,241,.08)",
        "badge_border": "rgba(99,102,241,.22)",
        "badge_text": "#4338CA",
    }

# =========================================================
# 4. CUSTOM CSS — GLASSMORPHISM SAAS THEME (DARK / LIGHT)
# =========================================================
st.markdown(f"""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {{
    font-family: 'Inter', sans-serif;
}}

.stApp {{
    background: {C['bg_grad']};
    color: {C['text_primary']};
}}

#MainMenu, footer, header {{visibility: hidden;}}

.block-container {{
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1100px;
}}

.hero-badge {{
    display: inline-block;
    padding: 6px 16px;
    border-radius: 999px;
    background: {C['badge_bg']};
    border: 1px solid {C['badge_border']};
    color: {C['badge_text']};
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-bottom: 14px;
}}
.hero-title {{
    font-size: 2.6rem;
    font-weight: 800;
    line-height: 1.15;
    background: linear-gradient(90deg, {C['text_hero']} 0%, {C['text_hero_mid']} 60%, {C['text_hero_end']} 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 6px;
}}
.hero-subtitle {{
    color: {C['text_subtitle']};
    font-size: 1.02rem;
    font-weight: 400;
    max-width: 600px;
}}

.glass-card {{
    background: {C['card_bg']};
    backdrop-filter: blur(24px) saturate(180%);
    -webkit-backdrop-filter: blur(24px) saturate(180%);
    border: 1px solid {C['card_border']};
    border-radius: 22px;
    padding: 28px 30px;
    box-shadow: {C['card_shadow']};
    margin-bottom: 22px;
    transition: all .35s ease;
}}

.glass-card:hover{{
    transform: translateY(-6px);
    border:1px solid rgba(99,102,241,.18);
    box-shadow:
        0 28px 55px rgba(79,70,229,.12),
        0 10px 25px rgba(15,23,42,.08),
        inset 0 1px 0 rgba(255,255,255,.95);
}}

.card-label {{
    font-size: 0.82rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: {C['label_color']};
    margin-bottom: 4px;
}}
.card-icon-title {{
    font-size: 1.15rem;
    font-weight: 700;
    color: {C['title_color']};
    margin-bottom: 18px;
}}

.value-readout {{
    font-size: 2.1rem;
    font-weight: 800;
    color: {C['value_color']};
    letter-spacing: -0.02em;
}}
.value-unit {{
    font-size: 0.95rem;
    color: {C['unit_color']};
    font-weight: 500;
}}

div[data-testid="stSlider"] {{
    padding-top: 6px;
}}
div[data-testid="stSlider"] > div > div > div > div {{
    background: linear-gradient(90deg, #6366f1, #a855f7);
}}
div[data-baseweb="slider"] > div {{
    background: {C['track_bg']};
}}

/* ---------- Predict Button (premium, animated) ---------- */
div.stButton > button {{
    position: relative;
    width: 100%;
    padding: 16px 0;
    font-size: 1.08rem;
    font-weight: 700;
    letter-spacing: 0.03em;
    color: white;
    background: linear-gradient(120deg, #6366f1 0%, #8b5cf6 45%, #a855f7 75%, #6366f1 100%);
    background-size: 260% auto;
    border: none;
    border-radius: 16px;
    box-shadow: 0 6px 24px rgba(139, 92, 246, 0.38), inset 0 1px 0 rgba(255,255,255,0.25);
    transition: background-position 0.6s ease, box-shadow 0.35s ease, transform 0.2s ease;
    overflow: hidden;
}}
div.stButton > button::after {{
    content: "";
    position: absolute;
    top: 0; left: -60%;
    width: 40%; height: 100%;
    background: linear-gradient(120deg, transparent, rgba(255,255,255,0.35), transparent);
    transform: skewX(-20deg);
    transition: left 0.6s ease;
}}
div.stButton > button:hover {{
    background-position: right center;
    box-shadow: 0 10px 34px rgba(139, 92, 246, 0.55), inset 0 1px 0 rgba(255,255,255,0.3);
    transform: translateY(-3px);
    color: white;
}}
div.stButton > button:hover::after {{
    left: 120%;
}}
div.stButton > button:active {{
    transform: translateY(-1px) scale(0.99);
}}

/* ---------- Result cards ---------- */
.result-card {{
    border-radius: 20px;
    padding: 34px 30px;
    text-align: center;
    backdrop-filter: blur(18px);
    animation: fadeSlideUp 0.55s ease;
}}
@keyframes fadeSlideUp {{
    from {{ opacity: 0; transform: translateY(14px); }}
    to   {{ opacity: 1; transform: translateY(0); }}
}}
.result-placed {{
    background: rgba(34, 197, 94, 0.10);
    border: 1px solid rgba(34, 197, 94, 0.4);
    box-shadow: 0 0 40px rgba(34, 197, 94, 0.15);
}}
.result-not-placed {{
    background: rgba(244, 63, 94, 0.10);
    border: 1px solid rgba(244, 63, 94, 0.4);
    box-shadow: 0 0 40px rgba(244, 63, 94, 0.15);
}}
.result-icon-ring {{
    width: 56px;
    height: 56px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto 14px auto;
    font-size: 1.6rem;
    font-weight: 800;
}}
.result-icon-ring.placed {{
    background: rgba(34, 197, 94, 0.16);
    border: 1.5px solid rgba(34, 197, 94, 0.5);
    color: #4ade80;
}}
.result-icon-ring.not-placed {{
    background: rgba(244, 63, 94, 0.16);
    border: 1.5px solid rgba(244, 63, 94, 0.5);
    color: #fb7185;
}}
.result-title {{
    font-size: 1.5rem;
    font-weight: 800;
}}
.result-title.placed {{ color: #4ade80; }}
.result-title.not-placed {{ color: #fb7185; }}

.gauge-wrap {{ margin-top: 22px; max-width: 360px; margin-left: auto; margin-right: auto; }}
.gauge-track {{
    width: 100%;
    height: 10px;
    border-radius: 999px;
    background: {C['track_bg']};
    overflow: hidden;
    margin-top: 8px;
}}
.gauge-fill {{
    height: 100%;
    border-radius: 999px;
}}
.gauge-fill.placed {{ background: linear-gradient(90deg, #22c55e, #4ade80); }}
.gauge-fill.not-placed {{ background: linear-gradient(90deg, #f43f5e, #fb7185); }}
.gauge-label {{
    display: flex;
    justify-content: space-between;
    font-size: 0.8rem;
    color: {C['label_color']};
    margin-top: 6px;
}}

.footnote {{
    text-align: center;
    color: {C['footnote']};
    font-size: 0.8rem;
    margin-top: 28px;
}}
</style>
""", unsafe_allow_html=True)

# =========================================================
# 5. HERO HEADER
# =========================================================
with top_left:
    st.markdown(
        '<div class="hero-badge">AI-Powered Career Insight</div>'
        '<div class="hero-title">Student Placement Predictor</div>'
        '<div class="hero-subtitle">A machine learning model trained on academic and aptitude '
        'signals to estimate your placement probability instantly. Adjust the inputs below and '
        'get a live prediction.</div>',
        unsafe_allow_html=True,
    )

st.markdown("<br>", unsafe_allow_html=True)

# =========================================================
# 6. INPUT LAYOUT — STRUCTURED MULTI-COLUMN CARDS
# =========================================================
col_left, col_right = st.columns(2, gap="large")

with col_left:
    st.markdown(
        '<div class="glass-card">'
        '<div class="card-icon-title">Academic Performance</div>'
        '<div class="card-label">Cumulative GPA</div>',
        unsafe_allow_html=True,
    )

    cgpa = st.slider(
        "CGPA",
        min_value=0.0, max_value=10.0, value=7.0, step=0.1,
        label_visibility="collapsed",
    )
    st.markdown(
        f'<span class="value-readout">{cgpa:.1f}</span>'
        f'<span class="value-unit"> / 10.0</span></div>',
        unsafe_allow_html=True,
    )

with col_right:
    st.markdown(
        '<div class="glass-card">'
        '<div class="card-icon-title">Aptitude Score</div>'
        '<div class="card-label">IQ Level</div>',
        unsafe_allow_html=True,
    )

    iq = st.slider(
        "IQ",
        min_value=0, max_value=250, value=100, step=1,
        label_visibility="collapsed",
    )
    st.markdown(
        f'<span class="value-readout">{iq}</span>'
        f'<span class="value-unit"> IQ pts</span></div>',
        unsafe_allow_html=True,
    )

# =========================================================
# 7. PREDICT CTA
# =========================================================
st.markdown("<br>", unsafe_allow_html=True)
predict_clicked = st.button("Predict Placement Status")

# =========================================================
# 8. RESULT DISPLAY — VISUAL / ANIMATED
# =========================================================
if predict_clicked:
    # ---- CORE LOGIC: UNCHANGED ----
    input_data = np.array([[cgpa, iq]])
    input_scaled = scaler.transform(input_data)
    prediction = model.predict(input_scaled)

    # Optional confidence, if model supports predict_proba (purely additive, does not alter core logic/output)
    confidence = None
    if hasattr(model, "predict_proba"):
        proba = model.predict_proba(input_scaled)[0]
        confidence = proba[int(prediction[0])] * 100

    st.markdown("<br>", unsafe_allow_html=True)

    if prediction[0] == 1:
        gauge_html = ""
        if confidence is not None:
            gauge_html = (
                '<div class="gauge-wrap">'
                f'<div class="gauge-label"><span>Model Confidence</span><span>{confidence:.1f}%</span></div>'
                '<div class="gauge-track">'
                f'<div class="gauge-fill placed" style="width:{confidence:.1f}%;"></div>'
                '</div></div>'
            )
        st.markdown(
            '<div class="result-card result-placed">'
            '<div class="result-icon-ring placed">&#10003;</div>'
            '<div class="result-title placed">Congratulations, you are likely to be placed!</div>'
            f'{gauge_html}'
            '</div>',
            unsafe_allow_html=True,
        )
    else:
        gauge_html = ""
        if confidence is not None:
            gauge_html = (
                '<div class="gauge-wrap">'
                f'<div class="gauge-label"><span>Model Confidence</span><span>{confidence:.1f}%</span></div>'
                '<div class="gauge-track">'
                f'<div class="gauge-fill not-placed" style="width:{confidence:.1f}%;"></div>'
                '</div></div>'
            )
        st.markdown(
            '<div class="result-card result-not-placed">'
            '<div class="result-icon-ring not-placed">&#10005;</div>'
            '<div class="result-title not-placed">Not placed, keep improving your profile.</div>'
            f'{gauge_html}'
            '</div>',
            unsafe_allow_html=True,
        )

# =========================================================
# 9. FOOTER
# =========================================================
st.markdown(
    '<div class="footnote">Built with Streamlit &middot; Logistic Regression model '
    '&middot; Predictions are estimates, not guarantees</div>',
    unsafe_allow_html=True,
)