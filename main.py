# -*- coding: utf-8 -*-
import streamlit as st

# ------------------------------------------------------------------------------
# 1. HARDCODED DATA WITH UNICODE ESCAPES
# ------------------------------------------------------------------------------
BABY_DATA = [
    {
        "week": 12,
        "size": "a Sweet Plum",
        "emoji": "\U0001F351",
        "short_msg": "Tiny fingernails are forming! Gentle, un-felt flutterings begin.",
        "revealed_detail": "Your baby is now about 2 inches long! Reflexes are developing—fingers will soon start to open and close, and toes will curl.",
        "img": "https://images.unsplash.com/photo-1590502593747-422e16f73752?auto=format&fit=crop&w=800&q=80",
        "accent": "rgba(230, 126, 160, 0.4)"
    },
    {
        "week": 16,
        "size": "a Fresh Avocado",
        "emoji": "\U0001F951",
        "short_msg": "Heart actively pumping blood! Facial muscles start practicing expressions.",
        "revealed_detail": "Measuring nearly 4.5 inches! The eyes can now move slowly behind closed eyelids, and the delicate skeletal system is continuing to harden.",
        "img": "https://images.unsplash.com/photo-1519996529931-28324d5a630e?auto=format&fit=crop&w=800&q=80",
        "accent": "rgba(100, 180, 120, 0.4)"
    },
    {
        "week": 20,
        "size": "a Golden Banana",
        "emoji": "\U0001F34C",
        "short_msg": "Halfway landmark! Baby can now hear your heartbeat and outside music.",
        "revealed_detail": "Around 10 inches long! Vernix caseosa (a protective coating) covers the skin. You'll feel much stronger kicks and rolls during quiet hours.",
        "img": "https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?auto=format&fit=crop&w=800&q=80",
        "accent": "rgba(240, 200, 80, 0.4)"
    }
]

EMOTION_WISDOM = {
    "Overwhelmed": {
        "label": "\U0001F625 Overwhelmed",
        "context_prompt": "When feelings of duty & expectation weigh heavily...",
        "title": "Focus on Action, Not Outcomes",
        "sanskrit": "कर्मण्येवाधिकारस्ते मा फलेषु कदाचन।<br>मा कर्मफलहेतुर्भूर्मा ते सङ्गोऽस्त्वकर्मणि॥",
        "translation": "You have a right to perform your prescribed duties, but you are not entitled to the fruits of your actions.",
        "source": "Bhagavad Gita 2.47",
        "guidance": "Motherhood brings endless expectations. Release the weight of controlling every outcome—focus purely on loving presence in this moment.",
        "img": "https://images.unsplash.com/photo-1518531933037-91b2f5f229cc?auto=format&fit=crop&w=800&q=80",
        "accent": "rgba(220, 160, 120, 0.4)"
    },
    "Anxious": {
        "label": "\U0001F630 Anxious & Fearful",
        "context_prompt": "When life feels unpredictable or worries arise...",
        "title": "Equanimity in Every Season",
        "sanskrit": "मात्रास्पर्शास्तु कौन्तेय शीतोष्णसुखदुःखदाः।<br>आगमापायिनोऽनित्यास्तांस्तितिक्षस्व भारत॥",
        "translation": "The contact of senses gives rise to pleasure and pain. They come and go like passing seasons.",
        "source": "Bhagavad Gita 2.14",
        "guidance": "Uncertainty is natural when growing a life. Remind yourself that anxious waves pass—your inner core remains steady and resilient.",
        "img": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=800&q=80",
        "accent": "rgba(180, 140, 210, 0.4)"
    },
    "Exhausted": {
        "label": "\U0001F634 Exhausted & Tired",
        "context_prompt": "When your body feels drained and needs compassion...",
        "title": "Honor Your Need for Rest",
        "sanskrit": "उद्धरेदात्मनात्मानं नात्मानमवसादयेत्।<br>आत्मैव ह्यात्मनो बन्धुरात्मैव रिपुरात्मनः॥",
        "translation": "Elevate yourself through your own mind; do not degrade yourself. The mind is your friend when treated with care.",
        "source": "Bhagavad Gita 6.5",
        "guidance": "Nourishing a child begins with honoring your body's limits. Rest is not laziness—it is a sacred responsibility to yourself and your baby.",
        "img": "https://images.unsplash.com/photo-1518241353330-0f7941c2d9b5?auto=format&fit=crop&w=800&q=80",
        "accent": "rgba(140, 180, 210, 0.4)"
    },
    "Grateful": {
        "label": "\U0001F970 Blessed & Grateful",
        "context_prompt": "When your heart is full of joy and connection...",
        "title": "Divine Abundance & Joy",
        "sanskrit": "आनन्दाद्ध्येव खल्विमानी भूतानि जायन्ते।<br>आनन्देन जातानि जीवन्ति॥",
        "translation": "From pure joy all beings are born, by joy they are sustained, and into joy they return.",
        "source": "Taittiriya Upanishad 3.6",
        "guidance": "Savor this warmth. The quiet bond you feel with your baby right now is pure cosmic joy manifest in everyday life.",
        "img": "https://images.unsplash.com/photo-1499209974431-9dddcece7f88?auto=format&fit=crop&w=800&q=80",
        "accent": "rgba(240, 180, 100, 0.4)"
    },
    "Uncertain": {
        "label": "\U0001F914 Seeking Purpose",
        "context_prompt": "When you doubt your abilities or seek direction...",
        "title": "Trust the Guiding Light Within",
        "sanskrit": "ईश्वरः सर्वभूतानां हृद्देशेऽर्जुन तिष्ठति।",
        "translation": "The Divine dwells within the heart center of all living beings.",
        "source": "Bhagavad Gita 18.61",
        "guidance": "When second-guessing yourself as a mother, turn inward. You already possess the intuition and strength needed for this journey.",
        "img": "https://images.unsplash.com/photo-1506126613408-eca07ce68773?auto=format&fit=crop&w=800&q=80",
        "accent": "rgba(160, 210, 180, 0.4)"
    }
}

# ------------------------------------------------------------------------------
# 2. PAGE CONFIG & PINPOINT ACCURATE CSS STYLESHEET
# ------------------------------------------------------------------------------
st.set_page_config(page_title="Little One's Journey", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,500&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    header, footer, #MainMenu { visibility: hidden !important; }

    html, body, [data-testid="stAppViewContainer"], .main {
        background: #120A10 !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        color: #F8F0F4 !important;
    }

    /* UNIFIED FLUID MAIN CONTAINER */
    .block-container {
        padding: 1.5rem 1rem !important;
        max-width: 440px !important;
        width: 100% !important;
        margin: 0 auto !important;
        box-sizing: border-box !important;
    }

    /* FORCE COLUMNS TO STAY HORIZONTAL ON MOBILE DEVICESS */
    div[data-testid="stHorizontalBlock"] {
        flex-direction: row !important;
        flex-wrap: nowrap !important;
        align-items: center !important;
        gap: 8px !important;
    }
    div[data-testid="column"] {
        min-width: 0 !important;
    }

    /* AMBIENT BACKGROUND GLOW */
    @keyframes glowPulse {
        0% { transform: scale(1) translate(-50%, -50%); opacity: 0.35; }
        50% { transform: scale(1.2) translate(-48%, -50%); opacity: 0.6; }
        100% { transform: scale(1) translate(-50%, -50%); opacity: 0.35; }
    }
    .ambient-light {
        position: fixed;
        top: 40%;
        left: 50%;
        width: 360px;
        height: 360px;
        border-radius: 50%;
        filter: blur(90px);
        animation: glowPulse 10s infinite ease-in-out;
        z-index: 0;
        pointer-events: none;
    }

    /* HEADER & TYPOGRAPHY */
    .app-header {
        text-align: center;
        z-index: 2;
        margin-bottom: 1.2rem;
    }
    .brand-eyebrow {
        font-size: 0.7rem;
        text-transform: uppercase;
        letter-spacing: 3px;
        color: #E8A7C0;
        font-weight: 700;
    }
    .app-title, [data-testid="stMarkdownContainer"] h1 {
        font-family: 'Cormorant Garamond', serif !important;
        font-size: 2.3rem !important;
        font-weight: 700 !important;
        color: #FFFFFF !important;
        margin: 0 !important;
        line-height: 1.1 !important;
    }
    .hero-title, [data-testid="stMarkdownContainer"] h2 {
        font-family: 'Cormorant Garamond', serif !important;
        font-size: 2rem !important;
        font-weight: 700 !important;
        color: #FFFFFF !important;
        margin: 4px 0 6px 0 !important;
        line-height: 1.15 !important;
    }

    /* BASE BUTTON STYLING */
    div.stButton > button {
        height: 42px !important;
        border-radius: 25px !important;
        border: 1px solid rgba(255, 255, 255, 0.18) !important;
        background: rgba(255, 255, 255, 0.08) !important;
        color: #E8D5E0 !important;
        font-weight: 600 !important;
        font-size: 0.82rem !important;
        backdrop-filter: blur(10px);
        transition: all 0.25s ease !important;
        white-space: nowrap !important;
    }
    div.stButton > button:hover {
        background: rgba(232, 167, 192, 0.25) !important;
        color: #FFFFFF !important;
        border-color: #E8A7C0 !important;
    }

    /* TOP TAB NAVIGATION BUTTONS */
    .st-key-nav_baby, .st-key-nav_wisdom {
        width: 100% !important;
    }
    .st-key-nav_baby > button, .st-key-nav_wisdom > button {
        width: 100% !important;
        margin: 0 !important;
    }

    /* BOTTOM NAVIGATION CONTROL DECK ALIGNMENT */
    .st-key-b_prev {
        display: flex !important;
        justify-content: flex-start !important;
        width: 100% !important;
    }
    .st-key-b_prev > button {
        width: 42px !important;
        height: 42px !important;
        border-radius: 50% !important;
        padding: 0 !important;
        margin: 0 !important;
    }

    .st-key-b_reveal, .st-key-q_reveal {
        display: flex !important;
        justify-content: center !important;
        width: 100% !important;
    }
    .st-key-b_reveal > button, .st-key-q_reveal > button {
        width: 100% !important;
        max-width: 170px !important;
        margin: 0 auto !important;
    }

    .st-key-b_next {
        display: flex !important;
        justify-content: flex-end !important;
        width: 100% !important;
    }
    .st-key-b_next > button {
        width: 42px !important;
        height: 42px !important;
        border-radius: 50% !important;
        padding: 0 !important;
        margin: 0 0 0 auto !important;
    }

    div[data-baseweb="select"] {
        border-radius: 20px !important;
        background: rgba(255, 255, 255, 0.08) !important;
        margin-bottom: 12px;
    }

    /* MAIN CARD CONTAINER */
    .canvas-card {
        position: relative;
        z-index: 2;
        width: 100%;
        min-height: 380px;
        border-radius: 28px;
        background: rgba(30, 18, 26, 0.82);
        border: 1px solid rgba(255, 255, 255, 0.16);
        backdrop-filter: blur(20px);
        box-shadow: 0 16px 40px rgba(0, 0, 0, 0.45);
        overflow: hidden;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        padding: 22px 18px;
        margin-bottom: 12px;
        box-sizing: border-box;
    }

    .card-hero-bg {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-size: cover;
        background-position: center;
        opacity: 0.22;
        z-index: 1;
    }

    .badge-pill {
        align-self: center;
        background: rgba(255, 255, 255, 0.12);
        border: 1px solid rgba(255, 255, 255, 0.22);
        backdrop-filter: blur(12px);
        padding: 5px 14px;
        border-radius: 20px;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.5px;
        color: #FFD8E4;
        text-transform: uppercase;
        z-index: 3;
    }

    .card-body-content {
        position: relative;
        z-index: 3;
        text-align: center;
        margin: 16px 0;
    }

    .emoji-display {
        font-size: 3.4rem;
        line-height: 1;
        margin-bottom: 6px;
        filter: drop-shadow(0 6px 12px rgba(0,0,0,0.4));
    }

    .hero-subtitle {
        color: #FFD1E1;
        font-weight: 600;
        font-size: 0.98rem;
        margin-bottom: 8px;
    }

    .hero-desc {
        color: #D8C2CE;
        font-size: 0.88rem;
        line-height: 1.42;
        max-width: 95%;
        margin: 0 auto;
    }

    .sanskrit-box {
        font-family: 'Cormorant Garamond', serif !important;
        font-size: 1.05rem;
        color: #FFE680;
        line-height: 1.38;
        font-style: italic;
        background: rgba(0, 0, 0, 0.45);
        padding: 10px 12px;
        border-radius: 14px;
        border-left: 3px solid #FFE680;
        margin: 10px 0;
    }

    .reveal-box {
        background: rgba(232, 167, 192, 0.18);
        border: 1px solid rgba(232, 167, 192, 0.35);
        border-radius: 16px;
        padding: 12px 14px;
        font-size: 0.86rem;
        color: #FFF0F5;
        line-height: 1.4;
    }

    .card-footer-text {
        position: relative;
        z-index: 3;
        text-align: center;
        color: rgba(255, 255, 255, 0.5);
        font-size: 0.72rem;
    }
</style>
""", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# 3. SESSION STATE MANAGEMENT
# ------------------------------------------------------------------------------
if "current_tab" not in st.session_state:
    st.session_state.current_tab = "baby"

if "baby_idx" not in st.session_state:
    st.session_state.baby_idx = 0

if "selected_emotion" not in st.session_state:
    st.session_state.selected_emotion = None

if "is_revealed" not in st.session_state:
    st.session_state.is_revealed = False


def next_baby_card():
    st.session_state.baby_idx = (st.session_state.baby_idx + 1) % len(BABY_DATA)
    st.session_state.is_revealed = False


def prev_baby_card():
    st.session_state.baby_idx = (st.session_state.baby_idx - 1) % len(BABY_DATA)
    st.session_state.is_revealed = False


# ------------------------------------------------------------------------------
# 4. HEADER & TOP NAVIGATION
# ------------------------------------------------------------------------------
st.markdown("""
<div class="app-header">
    <div class="brand-eyebrow">\U0001F338 JANANI</div>
    <h1 class="app-title">Little One's Journey</h1>
</div>
""", unsafe_allow_html=True)

nav_col1, nav_col2 = st.columns(2)
with nav_col1:
    if st.button("\U0001F951 Baby Milestones", key="nav_baby"):
        st.session_state.current_tab = "baby"
        st.session_state.is_revealed = False

with nav_col2:
    if st.button("\U0001F4DC Sacred Wisdom", key="nav_wisdom"):
        st.session_state.current_tab = "quotes"
        st.session_state.is_revealed = False

# Dynamic ambient background glow
if st.session_state.current_tab == "baby":
    active_accent = BABY_DATA[st.session_state.baby_idx]["accent"]
elif st.session_state.selected_emotion and st.session_state.selected_emotion in EMOTION_WISDOM:
    active_accent = EMOTION_WISDOM[st.session_state.selected_emotion]["accent"]
else:
    active_accent = "rgba(230, 126, 160, 0.25)"

st.markdown(f'<div class="ambient-light" style="background: {active_accent};"></div>', unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# 5. MAIN ARTISTIC CANVAS CARD & CONTROL DECK
# ------------------------------------------------------------------------------
if st.session_state.current_tab == "baby":
    item = BABY_DATA[st.session_state.baby_idx]

    if st.session_state.is_revealed:
        inner_content = f'<div class="reveal-box"><b>\u2728 Deep Insight:</b> {item["revealed_detail"]}</div>'
        footer_hint = 'Tap button below to fold detail'
    else:
        inner_content = f'<p class="hero-desc">{item["short_msg"]}</p>'
        footer_hint = 'Tap button below to reveal details'

    st.markdown(f"""
<div class="canvas-card">
    <div class="card-hero-bg" style="background-image: url('{item['img']}');"></div>
    <div class="badge-pill">Week {item['week']} Journey</div>
    <div class="card-body-content">
        <div class="emoji-display">{item['emoji']}</div>
        <h2 class="hero-title">Week {item['week']}</h2>
        <div class="hero-subtitle">Size of {item['size']}</div>
        {inner_content}
    </div>
    <div class="card-footer-text">{footer_hint}</div>
</div>
""", unsafe_allow_html=True)

    ctrl_left, ctrl_center, ctrl_right = st.columns([1, 2, 1])
    with ctrl_left:
        if st.button("\u25C4", key="b_prev"):
            prev_baby_card()
            st.rerun()

    with ctrl_center:
        reveal_label = "\u2728 Hide Details" if st.session_state.is_revealed else "\u2728 Tap to Reveal"
        if st.button(reveal_label, key="b_reveal"):
            st.session_state.is_revealed = not st.session_state.is_revealed
            st.rerun()

    with ctrl_right:
        if st.button("\u25BA", key="b_next"):
            next_baby_card()
            st.rerun()

else:
    DEFAULT_PLACEHOLDER = "-- Select how you are feeling --"
    emotion_options = [DEFAULT_PLACEHOLDER] + list(EMOTION_WISDOM.keys())

    selected_key = st.selectbox(
        "How are you feeling right now?",
        options=emotion_options,
        format_func=lambda k: EMOTION_WISDOM[k]["label"] if k in EMOTION_WISDOM else k,
        key="feeling_selector"
    )

    if selected_key == DEFAULT_PLACEHOLDER:
        st.session_state.selected_emotion = None
        st.markdown("""
<div class="canvas-card" style="justify-content: center; text-align: center;">
    <div class="card-body-content">
        <div class="emoji-display">\U0001F338</div>
        <h2 class="hero-title">Sacred Guidance</h2>
        <p class="hero-desc">Take a gentle breath and choose your current emotion above to reveal personalized wisdom for your soul today.</p>
    </div>
</div>
""", unsafe_allow_html=True)

    else:
        st.session_state.selected_emotion = selected_key
        item = EMOTION_WISDOM[selected_key]

        if st.session_state.is_revealed:
            inner_content = f'<div class="reveal-box"><b>\U0001F496 Gentle Reflection:</b> {item["guidance"]}</div>'
            footer_hint = 'Tap button below to fold insight'
        else:
            inner_content = f'<div class="sanskrit-box">{item["sanskrit"]}</div><p class="hero-desc">“{item["translation"]}”</p>'
            footer_hint = 'Tap button below to reveal insight'

        st.markdown(f"""
<div class="canvas-card">
    <div class="card-hero-bg" style="background-image: url('{item['img']}');"></div>
    <div class="badge-pill">{item['context_prompt']}</div>
    <div class="card-body-content">
        <h2 class="hero-title">{item['title']}</h2>
        <div class="hero-subtitle">— {item['source']}</div>
        {inner_content}
    </div>
    <div class="card-footer-text">{footer_hint}</div>
</div>
""", unsafe_allow_html=True)

        ctrl_left, ctrl_center, ctrl_right = st.columns([1, 2, 1])
        with ctrl_center:
            reveal_label = "\u2728 Hide Reflection" if st.session_state.is_revealed else "\u2728 Tap for Guidance"
            if st.button(reveal_label, key="q_reveal"):
                st.session_state.is_revealed = not st.session_state.is_revealed
                st.rerun()