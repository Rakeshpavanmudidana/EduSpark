import streamlit as st
import os

# Set page configuration first
st.set_page_config(
    page_title="EduSpark - AI Learning Buddy",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

from config import DIFFICULTIES, LEARNING_STYLES, MODES, FOOTER_TEXT
from styles import get_custom_css
from utils import (
    init_session_state,
    call_gemini_api,
    parse_json_from_response,
    save_to_history,
    export_notes_as_txt
)
from prompts import (
    get_explain_prompt,
    get_examples_prompt,
    get_quiz_prompt,
    get_flashcards_prompt,
    get_roadmap_prompt,
    get_interview_prompt,
    get_revision_notes_prompt,
    get_mindmap_prompt
)
from components.sidebar import render_sidebar
from components.hero import render_hero
from components.cards import render_response_card, render_disclaimer
from components.quiz import render_quiz
from components.flashcards import render_flashcards
from components.roadmap import render_roadmap
from components.chat import render_chat

# 1. Initialize State
init_session_state()

# 2. Inject Theme Custom CSS
st.markdown(get_custom_css(st.session_state["dark_mode"]), unsafe_allow_html=True)

# 3. Render Dashboard Sidebar
render_sidebar()

# 4. Render Main Dashboard Header
col_title, col_status = st.columns([3, 1])
with col_title:
    st.markdown("<h1 style='font-family: Outfit; font-weight: 800; margin-bottom: 0px;'>✨ EduSpark</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size: 0.95rem; opacity: 0.7; margin-top: 0px;'>Learn Smarter with AI</p>", unsafe_allow_html=True)
with col_status:
    if st.session_state["api_key"]:
        st.markdown("<div style='text-align: right; color: #2ecc71; font-weight: 600; padding: 5px 10px; background: rgba(46,204,113,0.1); border-radius: 8px; border: 1px solid rgba(46,204,113,0.25); display: inline-block; float: right;'>⚡ Gemini Connected</div>", unsafe_allow_html=True)
    else:
        st.markdown("<div style='text-align: right; color: #e74c3c; font-weight: 600; padding: 5px 10px; background: rgba(231,76,60,0.1); border-radius: 8px; border: 1px solid rgba(231,76,60,0.25); display: inline-block; float: right;'>⚠️ API Key Missing</div>", unsafe_allow_html=True)

# 5. Core Input Form (Present on top if topic is selected, or on landing page)
st.markdown("<br/>", unsafe_allow_html=True)

# Main control panel
with st.container(border=True):
    
    # Grid inputs
    col_t, col_d, col_s, col_m = st.columns([2, 1, 1, 1.2])
    
    with col_t:
        topic_input = st.text_input(
            "📚 Enter Topic to Learn",
            value=st.session_state["current_topic"],
            placeholder="e.g., Quantum Computing, Photosynthesis, REST APIs...",
            help="Type any concept or subject area you want help studying."
        )
        
    with col_d:
        diff_choice = st.selectbox(
            "🐣 Difficulty",
            options=list(DIFFICULTIES.keys()),
            index=list(DIFFICULTIES.keys()).index(st.session_state["difficulty"])
        )
        
    with col_s:
        style_choice = st.selectbox(
            "🎨 Learning Style",
            options=list(LEARNING_STYLES.keys()),
            index=list(LEARNING_STYLES.keys()).index(st.session_state["learning_style"])
        )
        
    with col_m:
        mode_choice = st.selectbox(
            "📖 Study Mode",
            options=list(MODES.keys()),
            index=list(MODES.keys()).index(st.session_state["selected_mode"])
        )

    # Sync selection back to state
    if (topic_input != st.session_state["current_topic"] or
        diff_choice != st.session_state["difficulty"] or
        style_choice != st.session_state["learning_style"] or
        mode_choice != st.session_state["selected_mode"]):
        
        st.session_state["current_topic"] = topic_input
        st.session_state["difficulty"] = diff_choice
        st.session_state["learning_style"] = style_choice
        st.session_state["selected_mode"] = mode_choice
        st.session_state["current_response"] = None  # Clear response on parameter update to trigger generation
        
        # Reset interactive components
        st.session_state["quiz_questions"] = []
        st.session_state["quiz_answers"] = {}
        st.session_state["quiz_submitted"] = False
        st.session_state["flashcards"] = []
        st.session_state["current_card_index"] = 0
        st.session_state["card_flipped"] = False
        st.session_state["chat_history"] = []

    # Run query button
    generate_clicked = st.button("🚀 Generate Study Materials", use_container_width=True)

# 6. Content Rendering Router
if not st.session_state["current_topic"]:
    # Renders the beautiful Landing Page when no topic is searched yet
    render_hero()
else:
    # Trigger content generation if empty or generate button is clicked
    if st.session_state["current_response"] is None or generate_clicked:
        if not st.session_state["api_key"]:
            st.error("🔑 Gemini API Key is required. Please paste it in the sidebar input box.")
        else:
            with st.spinner("✨ EduSpark AI is compiling your premium study material..."):
                try:
                    mode = st.session_state["selected_mode"]
                    topic = st.session_state["current_topic"]
                    difficulty = st.session_state["difficulty"]
                    style = st.session_state["learning_style"]
                    
                    # Route to prompt builders
                    if mode == "Explain Concept":
                        prompt = get_explain_prompt(topic, difficulty, style)
                    elif mode == "Real-Life Example":
                        prompt = get_examples_prompt(topic, difficulty, style)
                    elif mode == "Generate Quiz":
                        prompt = get_quiz_prompt(topic, difficulty)
                    elif mode == "Generate Flashcards":
                        prompt = get_flashcards_prompt(topic, difficulty)
                    elif mode == "Learning Roadmap":
                        prompt = get_roadmap_prompt(topic, difficulty)
                    elif mode == "Interview Questions":
                        prompt = get_interview_prompt(topic, difficulty)
                    elif mode == "Revision Notes":
                        prompt = get_revision_notes_prompt(topic, difficulty, style)
                    elif mode == "Mind Map":
                        prompt = get_mindmap_prompt(topic, difficulty)
                    elif mode == "Ask Anything":
                        # Chat mode is self-contained
                        prompt = None
                    
                    # Request API output
                    if prompt:
                        raw_response = call_gemini_api(prompt, st.session_state["api_key"])
                        
                        # Process response if JSON format is expected
                        if mode in ["Generate Quiz", "Generate Flashcards", "Learning Roadmap", "Interview Questions"]:
                            parsed_data = parse_json_from_response(raw_response)
                            st.session_state["current_response"] = parsed_data
                        else:
                            st.session_state["current_response"] = raw_response
                            
                        # Save to history list
                        save_to_history(topic, mode, difficulty, style, st.session_state["current_response"])
                    else:
                        # Chat initialization
                        st.session_state["current_response"] = "chat_active"
                        st.session_state["chat_history"] = []
                        save_to_history(topic, mode, difficulty, style, [])
                        
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Verification failed: {str(e)}")
                    st.info("Ensure your internet connection is active and the API Key is valid.")

    # Render Active Response view
    if st.session_state["current_response"] is not None:
        mode = st.session_state["selected_mode"]
        topic = st.session_state["current_topic"]
        
        # Display modes appropriately
        if mode == "Explain Concept":
            render_response_card(
                title=f"Concept Explanation: {topic}",
                icon="📖",
                markdown_content=st.session_state["current_response"]
            )
        elif mode == "Real-Life Example":
            render_response_card(
                title=f"Analogy & Examples: {topic}",
                icon="💡",
                markdown_content=st.session_state["current_response"]
            )
        elif mode == "Revision Notes":
            render_response_card(
                title=f"Revision Notes: {topic}",
                icon="📝",
                markdown_content=st.session_state["current_response"]
            )
        elif mode == "Mind Map":
            render_response_card(
                title=f"Structured Mind Map: {topic}",
                icon="🕸️",
                markdown_content=f"```text\n{st.session_state['current_response']}\n```"
            )
        elif mode == "Generate Quiz":
            render_quiz(st.session_state["current_response"])
        elif mode == "Generate Flashcards":
            render_flashcards(st.session_state["current_response"])
        elif mode == "Learning Roadmap":
            render_roadmap(st.session_state["current_response"])
        elif mode == "Ask Anything":
            render_chat(topic, st.session_state["difficulty"], st.session_state["learning_style"], st.session_state["api_key"])
        elif mode == "Interview Questions":
            # Tabbed interview dashboard
            questions = st.session_state["current_response"]
            if questions:
                st.markdown(
                    """
                    <div class="glass-card">
                        <div class="response-header">
                            <span style="font-size: 2rem;">🎤</span>
                            <h3 class="response-title">Interview Q&A Guide</h3>
                        </div>
                        <p style="font-size: 0.9rem; opacity: 0.8; margin-top: 5px;">Study the mock questions below separated by difficulty levels.</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                
                tab_easy, tab_med, tab_hard = st.tabs(["🟢 Easy Questions", "🟡 Medium Questions", "🔴 Hard Questions"])
                
                # Render questions by tab
                for tab, level_name in zip([tab_easy, tab_med, tab_hard], ["Easy", "Medium", "Hard"]):
                    with tab:
                        level_qs = [q for q in questions if q["level"].lower() == level_name.lower()]
                        if not level_qs:
                            st.write(f"No {level_name} questions found.")
                        for idx, q in enumerate(level_qs):
                            with st.expander(f"💬 Q{idx+1}: {q['question']}"):
                                st.markdown(f"**Ideal Answer:**\n{q['answer']}")
                                st.markdown(
                                    f"""
                                    <div style="background: rgba(108, 99, 255, 0.05); padding: 12px; border-radius: 8px; border-left: 3px solid #6C63FF; margin-top: 15px;">
                                        <strong>💡 Interviewer Tip:</strong> {q['tips']}
                                    </div>
                                    """,
                                    unsafe_allow_html=True
                                )
        
        # Download and Save buttons block (Only for non-chat modes or when data is exportable)
        if mode not in ["Ask Anything"] and st.session_state["current_response"] != "chat_active":
            st.markdown("<br/>", unsafe_allow_html=True)
            col_d1, col_d2 = st.columns([1, 1])
            
            # Format content to string for download
            content_str = str(st.session_state["current_response"])
            if isinstance(st.session_state["current_response"], list):
                content_str = json.dumps(st.session_state["current_response"], indent=2)
                
            export_text = export_notes_as_txt(topic, mode, content_str)
            
            with col_d1:
                st.download_button(
                    label="📥 Download Notes as TXT",
                    data=export_text,
                    file_name=f"EduSpark_{topic.replace(' ', '_')}_{mode.replace(' ', '_')}.txt",
                    mime="text/plain",
                    use_container_width=True
                )
            with col_d2:
                # Mock copy response using text area
                with st.expander("📋 Copy Raw Notes"):
                    st.text_area("Select all text below to copy:", value=export_text, height=120)

        # Standard Disclaimer
        render_disclaimer()

# Footer
st.markdown(
    f"""
    <div class="footer-container">
        {FOOTER_TEXT}
    </div>
    """,
    unsafe_allow_html=True
)
