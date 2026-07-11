def get_custom_css(dark_mode=True):
    """
    Returns custom CSS code to style the Streamlit application.
    Supports a toggle between dark mode and light mode.
    """
    # Color palette tokens
    if dark_mode:
        bg_gradient = "linear-gradient(135deg, #0B0813 0%, #151124 50%, #090611 100%)"
        text_color = "#FFFFFF"
        sub_text_color = "#B0AEC6"
        card_bg = "rgba(26, 22, 53, 0.55)"
        card_border = "rgba(108, 99, 255, 0.15)"
        card_hover_border = "rgba(108, 99, 255, 0.45)"
        shadow_color = "rgba(0, 0, 0, 0.45)"
        hover_shadow = "rgba(108, 99, 255, 0.3)"
        sidebar_bg = "rgba(15, 12, 32, 0.95)"
    else:
        bg_gradient = "linear-gradient(135deg, #F0F4FF 0%, #E2E9FF 50%, #F5F7FF 100%)"
        text_color = "#1E1B4B"
        sub_text_color = "#47436B"
        card_bg = "rgba(255, 255, 255, 0.75)"
        card_border = "rgba(108, 99, 255, 0.2)"
        card_hover_border = "rgba(108, 99, 255, 0.5)"
        shadow_color = "rgba(31, 38, 135, 0.05)"
        hover_shadow = "rgba(108, 99, 255, 0.15)"
        sidebar_bg = "rgba(240, 244, 255, 0.95)"

    return f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=Inter:wght@300;400;500;700&display=swap');

    /* General reset and font assignment */
    html, body, [data-testid="stAppViewContainer"] {{
        font-family: 'Inter', sans-serif;
        color: {text_color};
        background: {bg_gradient} !important;
        background-attachment: fixed !important;
    }}
    
    /* Clean background for sidebar */
    [data-testid="stSidebar"] {{
        background: {sidebar_bg} !important;
        border-right: 1px solid {card_border} !important;
    }}

    /* Title Styling with gradient text */
    .title-gradient {{
        background: linear-gradient(135deg, #00C6FF 0%, #6C63FF 50%, #F06292 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-family: 'Outfit', sans-serif;
        font-weight: 800;
        text-align: center;
        letter-spacing: -0.5px;
    }}
    
    .subtitle-text {{
        font-family: 'Inter', sans-serif;
        color: {sub_text_color};
        text-align: center;
        margin-bottom: 2rem;
        font-weight: 400;
        font-size: 1.1rem;
    }}

    /* Premium glassmorphic cards */
    .glass-card {{
        background: {card_bg} !important;
        backdrop-filter: blur(12px) !important;
        -webkit-backdrop-filter: blur(12px) !important;
        border-radius: 16px !important;
        border: 1px solid {card_border} !important;
        box-shadow: 0 8px 32px 0 {shadow_color} !important;
        padding: 24px !important;
        margin-bottom: 20px !important;
        transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease !important;
    }}
    
    .glass-card:hover {{
        transform: translateY(-4px) !important;
        border-color: {card_hover_border} !important;
        box-shadow: 0 12px 40px 0 {hover_shadow} !important;
    }}
    
    /* Feature Card icon badge */
    .icon-badge {{
        background: linear-gradient(135deg, rgba(108, 99, 255, 0.2) 0%, rgba(0, 198, 255, 0.2) 100%);
        border-radius: 12px;
        padding: 10px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
        margin-bottom: 15px;
        border: 1px solid rgba(108, 99, 255, 0.3);
    }}

    /* Buttons Override */
    div.stButton > button {{
        background: linear-gradient(135deg, #6C63FF 0%, #00C6FF 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 10px 24px !important;
        font-weight: 600 !important;
        font-family: 'Outfit', sans-serif !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(108, 99, 255, 0.3) !important;
    }}
    
    div.stButton > button:hover {{
        transform: scale(1.03) !important;
        box-shadow: 0 6px 20px rgba(108, 99, 255, 0.5) !important;
        border: none !important;
    }}
    
    /* Secondary/Navigation-style buttons */
    div.stButton > button.secondary-btn {{
        background: transparent !important;
        color: {text_color} !important;
        border: 1px solid {card_border} !important;
        box-shadow: none !important;
    }}
    
    div.stButton > button.secondary-btn:hover {{
        border-color: {card_hover_border} !important;
        background: rgba(108, 99, 255, 0.1) !important;
    }}

    /* Form inputs styling */
    div[data-baseweb="input"], div[data-baseweb="select"], div[data-baseweb="textarea"] {{
        background-color: rgba(255, 255, 255, 0.05) !important;
        border-radius: 10px !important;
        border: 1px solid {card_border} !important;
        color: {text_color} !important;
    }}
    
    /* Footer Styling */
    .footer-container {{
        text-align: center;
        padding: 20px 0;
        margin-top: 50px;
        border-top: 1px solid {card_border};
        color: {sub_text_color};
        font-size: 0.9rem;
    }}

    /* Custom response card header */
    .response-header {{
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 15px;
    }}
    
    .response-title {{
        font-family: 'Outfit', sans-serif;
        font-weight: 600;
        font-size: 1.4rem;
        margin: 0;
    }}

    /* Scrollbar style */
    ::-webkit-scrollbar {{
        width: 8px;
        height: 8px;
    }}
    ::-webkit-scrollbar-track {{
        background: rgba(0, 0, 0, 0.1);
    }}
    ::-webkit-scrollbar-thumb {{
        background: rgba(108, 99, 255, 0.4);
        border-radius: 10px;
    }}
    ::-webkit-scrollbar-thumb:hover {{
        background: rgba(108, 99, 255, 0.7);
    }}
    </style>
    """
