import streamlit as st
import datetime
import os
from config import APP_NAME, LOGO_PATH

def render_sidebar():
    """Renders the comprehensive dashboard sidebar with profile, key, streak, progress, and history."""
    with st.sidebar:
        # App Title & Branding
        if os.path.exists(LOGO_PATH):
            st.image(LOGO_PATH, width='stretch')
        else:
            st.markdown(f"<h1 style='text-align: center; color: #6C63FF; font-family: Outfit; margin-bottom: 0px;'>✨ {APP_NAME}</h1>", unsafe_allow_html=True)
            st.markdown("<p style='text-align: center; font-size: 0.85rem; opacity: 0.8;'>Learn Smarter with AI</p>", unsafe_allow_html=True)
        
        st.markdown("<hr style='margin-top: 10px; margin-bottom: 15px;' />", unsafe_allow_html=True)

        # 2. Student Profile Section
        st.markdown("### 🎓 Student Dashboard")
        col1, col2 = st.columns([1, 2])
        with col1:
            # User Avatar Placeholder
            st.markdown("<div style='font-size: 2.8rem; background: linear-gradient(135deg, #6C63FF 0%, #00C6FF 100%); border-radius: 50%; width: 55px; height: 55px; display: flex; align-items: center; justify-content: center; color: white;'>🧑‍🎓</div>", unsafe_allow_html=True)
        with col2:
            st.markdown("**Pavani Parla**")
            st.markdown(f"<span style='font-size: 0.8rem; opacity: 0.7;'>{datetime.date.today().strftime('%A, %b %d')}</span>", unsafe_allow_html=True)

        # 3. Learning Goal & Progress
        st.markdown("### 🎯 Current Focus")
        goal = st.text_input("My Learning Goal", value=st.session_state["learning_goal"])
        if goal != st.session_state["learning_goal"]:
            st.session_state["learning_goal"] = goal
            
        # Mock Progress Indicator based on topics learned
        topics_count = len(st.session_state["topics_learned"])
        progress_val = min(1.0, topics_count * 0.15)  # Let's say 7 topics = 100%
        st.progress(progress_val)
        st.markdown(f"<p style='font-size: 0.8rem; text-align: right; margin-top: -8px;'>Progress: {int(progress_val * 100)}%</p>", unsafe_allow_html=True)

        # 4. Learning Streak Metrics
        st.markdown("### 🔥 Daily Streak")
        st.markdown(
            f"""
            <div style='background: rgba(108, 99, 255, 0.1); padding: 12px; border-radius: 10px; border: 1px solid rgba(108, 99, 255, 0.2); display: flex; justify-content: space-between; align-items: center;'>
                <span style='font-weight: 600;'>Streak Counter</span>
                <span style='font-size: 1.2rem; font-weight: 800; color: #FF9F43;'>🔥 {st.session_state["streak"]} Days</span>
            </div>
            """, 
            unsafe_allow_html=True
        )

        st.markdown("<br/>", unsafe_allow_html=True)

        # 5. Quick Navigation
        st.markdown("### 🧭 Quick Navigation")
        if st.button("🏠 Home Dashboard", use_container_width=True):
            st.session_state["current_response"] = None
            st.session_state["current_topic"] = ""
            st.rerun()

        # 6. Dark Mode Toggle
        st.markdown("### 🎨 Preferences")
        dark_mode = st.toggle("Dark Mode Theme", value=st.session_state["dark_mode"])
        if dark_mode != st.session_state["dark_mode"]:
            st.session_state["dark_mode"] = dark_mode
            st.rerun()

        # 7. Session History / Previous Topics
        st.markdown("### 📂 Learning History")
        if not st.session_state["history"]:
            st.markdown("<span style='font-size: 0.85rem; opacity: 0.5;'>No topics generated yet.</span>", unsafe_allow_html=True)
        else:
            for idx, item in enumerate(st.session_state["history"]):
                history_label = f"{item['mode']} - {item['topic']}"
                if len(history_label) > 28:
                    history_label = history_label[:25] + "..."
                
                # Render history button
                if st.button(f"📁 {history_label}", key=f"hist_{idx}", use_container_width=True):
                    # Reload state
                    st.session_state["current_topic"] = item["topic"]
                    st.session_state["selected_mode"] = item["mode"]
                    st.session_state["difficulty"] = item["difficulty"]
                    st.session_state["learning_style"] = item["style"]
                    st.session_state["current_response"] = item["content"]
                    
                    # Reset interactive component states
                    if item["mode"] == "Generate Quiz":
                        try:
                            st.session_state["quiz_questions"] = item["content"] if isinstance(item["content"], list) else []
                            st.session_state["quiz_answers"] = {}
                            st.session_state["quiz_submitted"] = False
                        except Exception:
                            pass
                    elif item["mode"] == "Generate Flashcards":
                        try:
                            st.session_state["flashcards"] = item["content"] if isinstance(item["content"], list) else []
                            st.session_state["current_card_index"] = 0
                            st.session_state["card_flipped"] = False
                        except Exception:
                            pass
                    elif item["mode"] == "Ask Anything":
                        st.session_state["chat_history"] = item["content"] if isinstance(item["content"], list) else []
                        
                    st.rerun()

        # 8. About Section
        st.markdown("<hr style='margin-top: 20px; margin-bottom: 15px;' />", unsafe_allow_html=True)
        with st.expander("ℹ️ About AI Buddy"):
            st.markdown(
                """
                **EduSpark** is your premium AI Learning Buddy designed to make study sessions super productive.
                
                Choose a topic, choose your learning preference, and explore explanations, quizzes, maps, and roadmap paths in seconds.
                """
            )
