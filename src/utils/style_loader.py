import os
import streamlit as st


def inject_custom_css(css_path: str = "src/styles/main.css") -> None:
    """Reads an external CSS file and injects it into Streamlit."""
    base_path = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    full_path = os.path.join(base_path, css_path)

    if os.path.exists(full_path):
        with open(full_path, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    else:
        st.warning(f"Stylesheet not found at {full_path}")