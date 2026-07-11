import os

# API Keys & Secrets Management
# =====================================================================
# PASTE YOUR GOOGLE GEMINI API KEY HERE:
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY_HERE"

# PASTE YOUR NGROK AUTH TOKEN HERE (For Colab tunnel exposition):
NGROK_AUTH_TOKEN = "YOUR_NGROK_AUTH_TOKEN_HERE"

# CHOOSE GEMINI MODEL (e.g., "gemini-2.5-flash" or "gemini-1.5-flash"):
GEMINI_MODEL = "gemini-2.5-flash"
# =====================================================================

# Application Metadata
APP_NAME = "EduSpark"
TAGLINE = "Learn Smarter with AI"
FOOTER_TEXT = "Made with ❤️ by Pavani Parla | Powered by Google Gemini AI"

# Assets Paths
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets")
LOGO_PATH = os.path.join(ASSETS_DIR, "logo.png")
BG_PATH = os.path.join(ASSETS_DIR, "background.png")

# Difficulty Options
DIFFICULTIES = {
    "Beginner": "🐣 Beginner - Explained as if you are 10 years old, basic terms, gentle introduction.",
    "Intermediate": "🚀 Intermediate - Standard level with moderate complexity, industry analogies.",
    "Advanced": "🔬 Advanced - Deep dive into technicalities, formulas, architectural details, and trade-offs."
}

# Learning Styles
LEARNING_STYLES = {
    "Visual Learner": "🎨 Visual Learner - Structured maps, flowcharts, graphical structures, and visual conceptualizations.",
    "Theory": "📚 Theory - Solid conceptual explanations, definitions, pros/cons, history, and detailed context.",
    "Practical": "💻 Practical - Code blocks, hands-on tutorials, implementation walkthroughs, and setup steps.",
    "Interview Preparation": "💼 Interview Prep - Focus on mock questions, key terms, design decisions, and pitfalls.",
    "Exam Preparation": "📝 Exam Prep - Focus on core syllabus summaries, formulas, quick revision points, and definitions."
}

# Learning Modes
MODES = {
    "Explain Concept": {
        "icon": "📖",
        "desc": "Understand the core concept in simple terms, step-by-step."
    },
    "Real-Life Example": {
        "icon": "💡",
        "desc": "Relate concepts to everyday scenarios with creative analogies."
    },
    "Generate Quiz": {
        "icon": "🧠",
        "desc": "Test your knowledge with 5 interactive multiple-choice questions."
    },
    "Generate Flashcards": {
        "icon": "🗂️",
        "desc": "Revise using 10 custom digital memory flashcards."
    },
    "Learning Roadmap": {
        "icon": "🗺️",
        "desc": "A beginner-to-advanced pathway mapped out with sequential milestones."
    },
    "Interview Questions": {
        "icon": "🎤",
        "desc": "Practice mock interview questions categorized by difficulty level."
    },
    "Revision Notes": {
        "icon": "📝",
        "desc": "Get concise summaries, formulas, and key definitions."
    },
    "Mind Map": {
        "icon": "🕸️",
        "desc": "View a structured hierarchical text-based relationship outline."
    },
    "Ask Anything": {
        "icon": "💬",
        "desc": "Ask your own specific follow-up questions in an ongoing chat buddy."
    }
}
