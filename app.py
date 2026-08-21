# -*- coding: utf-8 -*-
import os
import json
import random
from datetime import date, timedelta
import streamlit as st


# ------------------------------------------------------------------------------
# 1. ENVIRONMENT & STYLE LOADER
# ------------------------------------------------------------------------------
def load_custom_css(css_relative_path: str = "src/styles/main.css"):
    """Loads and injects custom external CSS stylesheets."""
    base_path = os.path.dirname(__file__)
    full_path = os.path.join(base_path, css_relative_path)
    if os.path.exists(full_path):
        with open(full_path, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


st.set_page_config(
    page_title="Little One's Journey",
    page_icon="🤰",
    layout="wide",
    initial_sidebar_state="collapsed"
)

load_custom_css("src/styles/main.css")


# ------------------------------------------------------------------------------
# 2. DATASET LOADING
# ------------------------------------------------------------------------------
@st.cache_data
def load_datasets():
    base_path = os.path.dirname(__file__)
    milestones_path = os.path.join(base_path, "data", "milestones.json")
    quotes_path = os.path.join(base_path, "data", "vedic_quotes.json")

    with open(milestones_path, "r", encoding="utf-8") as f:
        milestones = json.load(f)
    with open(quotes_path, "r", encoding="utf-8") as f:
        quotes = json.load(f)

    return milestones, quotes


BABY_DATA, EMOTION_WISDOM = load_datasets()


# ------------------------------------------------------------------------------
# 3. HELPER FUNCTIONS & SESSION STATE
# ------------------------------------------------------------------------------
def get_week_from_due_date(due_date_obj):
    today = date.today()
    days_left = (due_date_obj - today).days
    weeks_left = days_left / 7.0
    return max(4, min(40, int(round(40 - weeks_left))))


def get_index_for_week(target_week):
    for i, item in enumerate(BABY_DATA):
        if item["week"] == target_week:
            return i
    return 0


if "due_date" not in st.session_state:
    st.session_state.due_date = date.today() + timedelta(weeks=32)

if "due_date_set" not in st.session_state:
    st.session_state.due_date_set = False

if "baby_idx" not in st.session_state:
    st.session_state.baby_idx = get_index_for_week(get_week_from_due_date(st.session_state.due_date))

if "current_tab" not in st.session_state:
    st.session_state.current_tab = "baby"

if "selected_emotion" not in st.session_state:
    st.session_state.selected_emotion = None

if "current_quote" not in st.session_state:
    st.session_state.current_quote = None

if "is_revealed" not in st.session_state:
    st.session_state.is_revealed = False

# ------------------------------------------------------------------------------
# 4. APP HEADER & SMART DUE DATE BANNER
# ------------------------------------------------------------------------------
st.markdown("""
<div class="app-header">
    <div class="brand-eyebrow">🤱 JANANI</div>
    <h1 class="app-title">Little One's Journey</h1>
</div>
""", unsafe_allow_html=True)

curr_week = get_week_from_due_date(st.session_state.due_date)

if not st.session_state.due_date_set:
    with st.expander("📅 Set Expected Due Date", expanded=True):
        new_date = st.date_input("Select estimated due date:", value=st.session_state.due_date)
        if st.button("Save & Continue ✨"):
            st.session_state.due_date = new_date
            st.session_state.due_date_set = True
            st.session_state.baby_idx = get_index_for_week(get_week_from_due_date(new_date))
            st.rerun()
else:
    col_info, col_edit = st.columns([4, 1])
    with col_info:
        st.markdown(f"""
        <div style="background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.15); 
                    padding: 8px 16px; border-radius: 20px; text-align: center; font-size: 0.82rem; margin-bottom: 12px;">
            ✨ Week {curr_week} • Due <b>{st.session_state.due_date.strftime('%b %d, %Y')}</b>
        </div>
        """, unsafe_allow_html=True)
    with col_edit:
        if st.button("✏️ Edit", key="edit_due_date"):
            st.session_state.due_date_set = False
            st.rerun()

# ------------------------------------------------------------------------------
# 5. NAVIGATION TABS
# ------------------------------------------------------------------------------
nav1, nav2 = st.columns(2)
with nav1:
    if st.button("🥑 Baby Milestones", key="nav_baby"):
        st.session_state.current_tab = "baby"
        st.session_state.is_revealed = False
        st.rerun()

with nav2:
    if st.button("📜 Sacred Wisdom", key="nav_wisdom"):
        st.session_state.current_tab = "quotes"
        st.session_state.is_revealed = False
        st.rerun()

# ------------------------------------------------------------------------------
# 6. DYNAMIC AMBIENT LIGHT & MAIN CANVAS CARD
# ------------------------------------------------------------------------------
if st.session_state.current_tab == "baby":
    active_accent = BABY_DATA[st.session_state.baby_idx]["accent"]
elif st.session_state.selected_emotion:
    active_accent = EMOTION_WISDOM[st.session_state.selected_emotion]["default_accent"]
else:
    active_accent = "rgba(230, 126, 160, 0.25)"

st.markdown(f'<div class="ambient-light" style="background: {active_accent};"></div>', unsafe_allow_html=True)

# TAB 1: BABY MILESTONES
if st.session_state.current_tab == "baby":
    item = BABY_DATA[st.session_state.baby_idx]

    inner_content = f'<div class="reveal-box"><b>✨ Deep Insight:</b> {item["revealed_detail"]}</div>' if st.session_state.is_revealed else f'<p class="hero-desc">{item["short_msg"]}</p>'
    footer_text = "✦ Tap reveal to view developmental details ✦" if not st.session_state.is_revealed else "✦ Tap hide to close details ✦"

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
        <div class="card-footer-text">{footer_text}</div>
    </div>
    """, unsafe_allow_html=True)

    c_left, c_center, c_right = st.columns([1, 2, 1])
    with c_left:
        if st.button("◄", key="b_prev"):
            st.session_state.baby_idx = (st.session_state.baby_idx - 1) % len(BABY_DATA)
            st.session_state.is_revealed = False
            st.rerun()
    with c_center:
        if st.button("✨ Hide Details" if st.session_state.is_revealed else "✨ Tap to Reveal", key="b_reveal"):
            st.session_state.is_revealed = not st.session_state.is_revealed
            st.rerun()
    with c_right:
        if st.button("►", key="b_next"):
            st.session_state.baby_idx = (st.session_state.baby_idx + 1) % len(BABY_DATA)
            st.session_state.is_revealed = False
            st.rerun()

# TAB 2: SACRED WISDOM
else:
    DEFAULT_SEL = "-- Select how you are feeling --"
    options = [DEFAULT_SEL] + list(EMOTION_WISDOM.keys())

    selected_key = st.selectbox(
        "How are you feeling right now?",
        options=options,
        format_func=lambda k: EMOTION_WISDOM[k]["label"] if k in EMOTION_WISDOM else k
    )

    if selected_key == DEFAULT_SEL:
        st.session_state.selected_emotion = None
        st.session_state.current_quote = None
        st.markdown("""
        <div class="canvas-card" style="justify-content: center; text-align: center;">
            <div class="card-body-content">
                <div class="emoji-display">🌸</div>
                <h2 class="hero-title">Sacred Guidance</h2>
                <p class="hero-desc">Choose an emotion above to reveal randomized Vedic wisdom and guidance.</p>
            </div>
            <div class="card-footer-text">✦ Inner Strength & Peace ✦</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        if st.session_state.selected_emotion != selected_key or st.session_state.current_quote is None:
            st.session_state.selected_emotion = selected_key
            st.session_state.current_quote = random.choice(EMOTION_WISDOM[selected_key]["quotes"])
            st.session_state.is_revealed = False

        meta = EMOTION_WISDOM[selected_key]
        q = st.session_state.current_quote

        img_url = q.get("img", meta["default_img"])

        inner_content = f'<div class="reveal-box"><b>💖 Practical Guidance:</b><br>{q["g"]}</div>' if st.session_state.is_revealed else f'<div class="sanskrit-box">{q["s"]}</div><p class="hero-desc">“{q["tr"]}”</p>'
        footer_text = "✦ Tap below for inner guidance ✦" if not st.session_state.is_revealed else "✦ Tap to view Sanskrit original ✦"

        st.markdown(f"""
        <div class="canvas-card">
            <div class="card-hero-bg" style="background-image: url('{img_url}');"></div>
            <div class="badge-pill">{meta['context_prompt']}</div>
            <div class="card-body-content">
                <h2 class="hero-title">{q['t']}</h2>
                <div class="hero-subtitle">— {q['src']}</div>
                {inner_content}
            </div>
            <div class="card-footer-text">{footer_text}</div>
        </div>
        """, unsafe_allow_html=True)

        _, c_mid, _ = st.columns([1, 2, 1])
        with c_mid:
            if st.button("✨ Hide Guidance" if st.session_state.is_revealed else "✨ Tap for Guidance", key="q_reveal"):
                st.session_state.is_revealed = not st.session_state.is_revealed
                st.rerun()