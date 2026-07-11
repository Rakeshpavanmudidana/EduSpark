import streamlit as st

def render_flashcards(cards):
    """
    Renders an interactive flashcard deck.
    Allows flipping each card, tracking card index in state,
    and navigating back and forth through the deck.
    """
    if not cards:
        st.warning("No flashcards found. Enter a topic to generate cards.")
        return

    total_cards = len(cards)
    curr_idx = st.session_state["current_card_index"]
    
    # Boundary check just in case
    if curr_idx >= total_cards:
        curr_idx = 0
        st.session_state["current_card_index"] = 0
        
    card = cards[curr_idx]
    
    st.markdown(
        """
        <div class="glass-card">
            <div class="response-header">
                <span style="font-size: 2rem;">🗂️</span>
                <h3 class="response-title">Revision Flashcards</h3>
            </div>
            <p style="font-size: 0.9rem; opacity: 0.8; margin-top: 5px;">Click Flip to see the definition/answer. Navigate through the deck of 10 cards.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Progress bar indicator
    progress_val = (curr_idx + 1) / total_cards
    st.progress(progress_val)
    st.markdown(f"<p style='text-align: center; font-size: 0.85rem; opacity: 0.7;'>Card {curr_idx + 1} of {total_cards}</p>", unsafe_allow_html=True)

    # Glassmorphic Flashcard Layout
    bg_style = "linear-gradient(135deg, rgba(108, 99, 255, 0.15) 0%, rgba(0, 198, 255, 0.15) 100%)" if not st.session_state["card_flipped"] else "linear-gradient(135deg, rgba(46, 204, 113, 0.15) 0%, rgba(0, 198, 255, 0.15) 100%)"
    border_glow = "rgba(108, 99, 255, 0.5)" if not st.session_state["card_flipped"] else "rgba(46, 204, 113, 0.5)"
    
    # CSS wrapper for the flipping card look
    st.markdown(
        f"""
        <div style="background: {bg_style}; border: 2px solid {border_glow}; border-radius: 20px; min-height: 220px; display: flex; flex-direction: column; justify-content: center; align-items: center; padding: 30px; text-align: center; box-shadow: 0 10px 30px rgba(0,0,0,0.25); margin-bottom: 25px;">
            <span style="font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1.5px; opacity: 0.65; margin-bottom: 10px;">
                {"❓ QUESTION" if not st.session_state["card_flipped"] else "💡 ANSWER"}
            </span>
            <h3 style="margin: 0; font-family: Outfit; font-weight: 600; line-height: 1.4;">
                {card['question'] if not st.session_state["card_flipped"] else card['answer']}
            </h3>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Interactive control buttons
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("⬅️ Previous", use_container_width=True, disabled=(curr_idx == 0)):
            st.session_state["current_card_index"] = max(0, curr_idx - 1)
            st.session_state["card_flipped"] = False
            st.rerun()
            
    with col2:
        btn_label = "👀 Show Answer" if not st.session_state["card_flipped"] else "🔄 Show Question"
        if st.button(btn_label, use_container_width=True):
            st.session_state["card_flipped"] = not st.session_state["card_flipped"]
            st.rerun()
            
    with col3:
        if st.button("Next ➡️", use_container_width=True, disabled=(curr_idx == total_cards - 1)):
            st.session_state["current_card_index"] = min(total_cards - 1, curr_idx + 1)
            st.session_state["card_flipped"] = False
            st.rerun()
