import os
import json
import re
import datetime
import streamlit as st
import google.generativeai as genai
from config import GEMINI_API_KEY, GEMINI_MODEL

def init_session_state():
    """Initializes all required session states for EduSpark."""
    if "api_key" not in st.session_state:
        config_key = GEMINI_API_KEY
        if not config_key or config_key == "YOUR_GEMINI_API_KEY_HERE":
            st.session_state["api_key"] = os.environ.get("GEMINI_API_KEY", "")
        else:
            st.session_state["api_key"] = config_key
        
    if "dark_mode" not in st.session_state:
        st.session_state["dark_mode"] = True
        
    if "streak" not in st.session_state:
        st.session_state["streak"] = 3  # Default starting streak
        
    if "topics_learned" not in st.session_state:
        st.session_state["topics_learned"] = ["Python Basics", "Neural Networks", "HTML & CSS"]
        
    if "learning_goal" not in st.session_state:
        st.session_state["learning_goal"] = "Master AI Web Development"
        
    if "history" not in st.session_state:
        st.session_state["history"] = []
        
    if "current_response" not in st.session_state:
        st.session_state["current_response"] = None
        
    if "current_topic" not in st.session_state:
        st.session_state["current_topic"] = ""
        
    if "selected_mode" not in st.session_state:
        st.session_state["selected_mode"] = "Explain Concept"
        
    if "difficulty" not in st.session_state:
        st.session_state["difficulty"] = "Intermediate"
        
    if "learning_style" not in st.session_state:
        st.session_state["learning_style"] = "Theory"

    # Quiz states
    if "quiz_questions" not in st.session_state:
        st.session_state["quiz_questions"] = []
    if "quiz_answers" not in st.session_state:
        st.session_state["quiz_answers"] = {}
    if "quiz_submitted" not in st.session_state:
        st.session_state["quiz_submitted"] = False
        
    # Flashcard states
    if "flashcards" not in st.session_state:
        st.session_state["flashcards"] = []
    if "current_card_index" not in st.session_state:
        st.session_state["current_card_index"] = 0
    if "card_flipped" not in st.session_state:
        st.session_state["card_flipped"] = False

    # Ask AI chat history
    if "chat_history" not in st.session_state:
        st.session_state["chat_history"] = []

def call_gemini_api(prompt_text, api_key):
    """
    Calls Google Gemini API with the given prompt.
    Includes robust error boundaries.
    """
    if not api_key:
        raise ValueError("Google Gemini API Key is missing. Please provide it in the sidebar or env variables.")
    
    try:
        genai.configure(api_key=api_key)
        # Use model configured in config.py
        model = genai.GenerativeModel(GEMINI_MODEL)
        response = model.generate_content(prompt_text)
        if not response or not response.text:
            raise Exception("Received empty response from Gemini API.")
        return response.text
    except Exception as e:
        raise Exception(f"Gemini API Error: {str(e)}")

def parse_json_from_response(response_text):
    """
    Tries to extract and parse JSON block from Markdown code block ```json ... ```.
    Fallback to simple json.loads if block notation is missing.
    """
    # Try pattern matching ```json ... ```
    pattern = r"```json\s*(.*?)\s*```"
    match = re.search(pattern, response_text, re.DOTALL)
    
    if match:
        json_str = match.group(1)
    else:
        json_str = response_text.strip()
        
    try:
        return json.loads(json_str)
    except json.JSONDecodeError as e:
        # Extra step: clean control characters
        try:
            cleaned = re.sub(r'[\x00-\x1F\x7F]', '', json_str)
            return json.loads(cleaned)
        except Exception:
            raise ValueError(f"Failed to parse JSON response: {str(e)}\nRaw Response: {response_text}")

def save_to_history(topic, mode, difficulty, style, content):
    """Saves a generated learning response to the session history list."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    history_item = {
        "topic": topic,
        "mode": mode,
        "difficulty": difficulty,
        "style": style,
        "content": content,
        "time": timestamp
    }
    # Prepend to display latest first
    st.session_state["history"].insert(0, history_item)
    
    # Add to learned topics list if not already present
    if topic not in st.session_state["topics_learned"]:
        st.session_state["topics_learned"].append(topic)
        st.session_state["streak"] += 1

def export_notes_as_txt(topic, mode, content):
    """Formats response content into a clean layout for notes download."""
    divider = "="*50
    notes = f"""{divider}
EDUSPARK LEARNING BUDDY NOTES
Topic: {topic}
Mode: {mode}
Date: {datetime.datetime.now().strftime("%B %d, %Y")}
{divider}

{content}

{divider}
Made with ❤️ by Pavani Parla
Powered by Google Gemini AI
{divider}
"""
    return notes
