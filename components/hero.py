import streamlit as st
from config import MODES

def render_hero():
    """Renders the landing page Hero banner, tagline, and modern visual mode selection cards."""
    # Custom Gradient Hero Header
    st.markdown(
        """
        <div style="padding: 40px 20px; text-align: center;">
            <h1 class="title-gradient" style="font-size: 3.5rem; margin-bottom: 10px;">EduSpark</h1>
            <h3 style="font-family: 'Outfit', sans-serif; font-weight: 400; font-size: 1.5rem; letter-spacing: 1px; color: #6C63FF; margin-top: 0px;">LEARN SMARTER WITH AI</h3>
            <p class="subtitle-text" style="max-width: 650px; margin: 15px auto 30px auto;">
                Welcome to your premium academic assistant. Enter a topic, choose your learning style, and explore concept cards, interactive quizzes, memory flashcards, custom roadmaps, and mock interview setups.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Grid of Feature Selection Cards
    st.markdown("<h2 style='font-family: Outfit; font-weight: 600; text-align: center; margin-bottom: 25px;'>Choose Your Study Mode</h2>", unsafe_allow_html=True)
    
    # Render features in structured columns
    modes_list = list(MODES.items())
    
    # Display 3 columns of cards
    for r in range(0, len(modes_list), 3):
        cols = st.columns(3)
        for i in range(3):
            if r + i < len(modes_list):
                mode_name, details = modes_list[r + i]
                with cols[i]:
                    # Card UI Wrapper
                    st.markdown(
                        f"""
                        <div class="glass-card" style="height: 250px; display: flex; flex-direction: column; justify-content: space-between;">
                            <div>
                                <div class="icon-badge">{details['icon']}</div>
                                <h4 style="margin: 0; font-family: Outfit; font-weight: 600;">{mode_name}</h4>
                                <p style="font-size: 0.85rem; opacity: 0.8; margin-top: 8px; line-height: 1.4;">{details['desc']}</p>
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
                    # Inline Select button to immediately select the mode
                    if st.button(f"Start {mode_name}", key=f"btn_{mode_name}", use_container_width=True):
                        st.session_state["selected_mode"] = mode_name
                        st.session_state["current_response"] = None  # Clear previous response to trigger fresh load
                        st.rerun()
