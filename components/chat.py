import streamlit as st
from prompts import get_chat_prompt
from utils import call_gemini_api

def render_chat(topic, difficulty, style, api_key):
    """
    Renders an interactive continuous learning buddy chat assistant.
    Maintains user and assistant message history, prompting Gemini on each new input.
    """
    st.markdown(
        """
        <div class="glass-card">
            <div class="response-header">
                <span style="font-size: 2rem;">💬</span>
                <h3 class="response-title">Ask EduSpark Anything</h3>
            </div>
            <p style="font-size: 0.9rem; opacity: 0.8; margin-top: 5px;">
                Have questions about <strong>{0}</strong>? Type your questions below to chat with your buddy.
            </p>
        </div>
        """.format(topic),
        unsafe_allow_html=True
    )

    # Render previous messages
    for msg in st.session_state["chat_history"]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat Input Box
    user_query = st.chat_input("Ask a question...")
    
    if user_query:
        # Display user message instantly
        with st.chat_message("user"):
            st.markdown(user_query)
            
        # Save to chat history
        st.session_state["chat_history"].append({"role": "user", "content": user_query})
        
        # Build prompt context from last 6 messages (to fit window easily)
        context_items = []
        for h_msg in st.session_state["chat_history"][-6:]:
            role_label = "Student" if h_msg["role"] == "user" else "EduSpark AI"
            context_items.append(f"{role_label}: {h_msg['content']}")
        history_context = "\n".join(context_items)
        
        # Formulate full prompt
        chat_prompt = get_chat_prompt(topic, difficulty, style, history_context)
        
        # Get AI Response
        with st.spinner("EduSpark is thinking..."):
            try:
                ai_response = call_gemini_api(chat_prompt, api_key)
                
                # Render AI message
                with st.chat_message("assistant"):
                    st.markdown(ai_response)
                
                # Save response to history
                st.session_state["chat_history"].append({"role": "assistant", "content": ai_response})
                st.rerun()
            except Exception as e:
                st.error(f"Error generating chat response: {str(e)}")
