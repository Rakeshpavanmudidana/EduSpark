import streamlit as st

def render_response_card(title, icon, markdown_content, summary=None):
    """
    Renders standard response content wrapped in a premium glass card layout.
    Displays title, emoji, dividers, content, and optional summary highlights.
    """
    st.markdown(
        f"""
        <div class="glass-card">
            <div class="response-header">
                <span style="font-size: 2rem;">{icon}</span>
                <h3 class="response-title">{title}</h3>
            </div>
            <hr style="border: 0; height: 1px; background: linear-gradient(to right, rgba(108,99,255,0.4), rgba(0,198,255,0.1)); margin-bottom: 20px;" />
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Render the actual markdown content from AI
    st.markdown(markdown_content)
    
    # If a summary is provided, show it in a highlighted sub-box
    if summary:
        st.markdown(
            f"""
            <div style="background: rgba(0, 198, 255, 0.08); border-left: 4px solid #00C6FF; padding: 15px; border-radius: 0 10px 10px 0; margin-top: 25px;">
                <h5 style="margin: 0 0 5px 0; font-family: Outfit; font-weight: 600; color: #00C6FF;">📌 Key Summary</h5>
                <p style="margin: 0; font-size: 0.9rem; line-height: 1.4;">{summary}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

def render_disclaimer():
    """Renders the standard Responsible AI verification disclaimer."""
    st.markdown(
        """
        <div style="text-align: center; margin-top: 30px; margin-bottom: 10px; opacity: 0.65; font-size: 0.8rem; font-style: italic;">
            ⚠️ AI-generated content may contain mistakes. Verify important information using trusted educational resources.
        </div>
        """,
        unsafe_allow_html=True
    )
