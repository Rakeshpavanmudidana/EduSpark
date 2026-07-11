import streamlit as st

def render_roadmap(roadmap_data):
    """
    Renders a visual structured learning roadmap.
    Draws custom timeline cards connected by vertical arrow flows.
    """
    if not roadmap_data:
        st.warning("No roadmap data available. Try entering a topic to generate it.")
        return

    st.markdown(
        """
        <div class="glass-card">
            <div class="response-header">
                <span style="font-size: 2rem;">🗺️</span>
                <h3 class="response-title">Learning Pathway Roadmap</h3>
            </div>
            <p style="font-size: 0.9rem; opacity: 0.8; margin-top: 5px;">Follow this sequential milestone-based pathway from fundamentals to advanced mastery.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Render roadmap levels
    for idx, step in enumerate(roadmap_data):
        # Card header styling
        st.markdown(
            f"""
            <div style="background: rgba(108, 99, 255, 0.08); border-left: 5px solid #6C63FF; padding: 20px; border-radius: 0 16px 16px 0; margin-bottom: 5px; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
                <h4 style="margin: 0; font-family: Outfit; font-weight: 600; color: #6C63FF; font-size: 1.15rem;">📍 {step['level']}</h4>
                <div style="margin-top: 12px;">
                    <strong style="font-size: 0.9rem; opacity: 0.9;">🔑 Core Topics:</strong>
                </div>
            </div>
            """, 
            unsafe_allow_html=True
        )
        
        # Render topics as bullet list
        topics_html = "".join([f"<li style='margin-bottom: 4px; font-size: 0.9rem; opacity: 0.95;'>{t}</li>" for t in step['topics']])
        st.markdown(f"<ul style='margin-top: 8px; margin-bottom: 12px; padding-left: 25px;'>{topics_html}</ul>", unsafe_allow_html=True)
        
        # Milestone highlight
        st.markdown(
            f"""
            <div style="background: rgba(46, 204, 113, 0.1); border: 1px dashed rgba(46, 204, 113, 0.4); border-radius: 8px; padding: 10px 15px; margin-top: 5px; margin-bottom: 10px; display: flex; align-items: center; gap: 8px;">
                <span style="font-size: 1.1rem;">🏆</span>
                <span style="font-size: 0.85rem; font-weight: 500; color: #2ecc71;">Milestone Task: {step['milestone']}</span>
            </div>
            """, 
            unsafe_allow_html=True
        )

        # Arrow flow connector
        if idx < len(roadmap_data) - 1:
            st.markdown(
                """
                <div style="display: flex; justify-content: center; align-items: center; margin: 15px 0;">
                    <div style="font-size: 1.8rem; font-weight: bold; color: #00C6FF; animation: bounce 2s infinite;">↓</div>
                </div>
                <style>
                @keyframes bounce {
                    0%, 20%, 50%, 80%, 100% {transform: translateY(0);}
                    40% {transform: translateY(-8px);}
                    60% {transform: translateY(-4px);}
                }
                </style>
                """,
                unsafe_allow_html=True
            )
