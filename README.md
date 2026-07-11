# EduSpark - Premium AI Learning Buddy

EduSpark is a high-end, production-ready AI Learning Buddy web application built with Python, Streamlit, and Google's Gemini API. It is designed to emulate a premium SaaS platform with visual elegance, responsiveness, and stateful interactive features.

## 🚀 Key Features

1. **Dashboard & Student Profiles**: Tracks personalized study goals, completion progress, and daily learning streaks.
2. **Interactive MCQ Quiz**: A stateful quiz deck that grades selection inputs, outputs immediate green/red correctness highlighting, and details explanations.
3. **Flipping Flashcards**: Interactive digital revision flashcards with single-click card toggling and back-and-forth deck selectors.
4. **Graphical Learning Roadmap**: Structured visual milestones path mapping out beginner-to-advanced milestones.
5. **Interview prep, analogies, & mind maps**: Categorized tabs for mock interview rounds, creative everyday analogies, and nested relationship node outlines.
6. **Continuous Ask AI chat**: Keeps conversation context allowing ongoing revision dialogues.
7. **Session history logs**: Automatically stores previous topics, allowing students to reload their research.
8. **Exporters & Dark Mode Theme**: Downloads revision sheets directly to `.txt`, and supports fully custom glassmorphism overrides in both light and dark modes.

---

## 🛠️ Project Structure

```text
EduSpark/
├── .streamlit/
│   └── config.toml           # Streamlit server & layout config
├── assets/
│   ├── logo.png              # AI generated SaaS brand logo
│   └── background.png        # Glassmorphism aesthetic background
├── components/
│   ├── sidebar.py            # Dashboard metrics & navigation logs
│   ├── hero.py               # Landing page quick selection grid
│   ├── cards.py              # Response card wraps & disclaimers
│   ├── quiz.py               # Stateful MCQ grader component
│   ├── roadmap.py            # Vertical timeline visual connector
│   ├── flashcards.py         # Revision memory deck component
│   └── chat.py               # Dialogue assistant console
├── app.py                    # Routing controller and layout
├── config.py                 # Constant mappings and selections
├── styles.py                 # Premium CSS styles
├── prompts.py                # System structured Gemini prompt templates
├── utils.py                  # API handlers and persistence helpers
└── requirements.txt          # Python dependencies list
```

---

## 💻 Installation & Setup

1. **Clone or Navigate to the Directory**:
   Ensure you are in the `EduSpark/` folder:
   ```bash
   cd EduSpark
   ```

2. **Install Dependencies**:
   Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API Keys**:
   - Open the [config.py](file:///C:/Users/parla/.gemini/antigravity/scratch/EduSpark/config.py) file.
   - Replace `"YOUR_GEMINI_API_KEY_HERE"` with your actual Google Gemini API Key.
   - Replace `"YOUR_NGROK_AUTH_TOKEN_HERE"` with your actual ngrok Auth Token.

4. **Run the Application**:
   Execute the Streamlit server:
   ```bash
   python -m streamlit run app.py
   ```

5. **Expose with ngrok on Google Colab**:
   If deploying via Google Colab, you can read the credentials directly from the config in your notebook cell:
   ```python
   import sys
   sys.path.append('/content/EduSpark')
   from config import NGROK_AUTH_TOKEN
   from pyngrok import ngrok
   
   ngrok.set_auth_token(NGROK_AUTH_TOKEN)
   public_url = ngrok.connect(8501)
   print("Public Web URL:", public_url)
   ```
