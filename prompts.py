def get_explain_prompt(topic, difficulty, style):
    return f"""
    You are an expert AI tutor. Explain the following topic: "{topic}".
    
    Difficulty level: {difficulty}
    Learning style: {style}
    
    Structure your explanation strictly as follows:
    1. **Emoji & Header**: Give a descriptive header with an emoji representing the topic.
    2. **Short Definition**: A clear, concise definition of the topic tailored to the difficulty.
    3. **How It Works**: A step-by-step breakdown of the mechanics or concept flow.
    4. **Advantages & Disadvantages**: A clean Markdown table showing the pros and cons.
    5. **Real-World Applications**: Bulleted list of where this is used in practice.
    6. **Key Points Summary**: A brief summary wrap-up.
    
    Use formatting like bolding, code blocks (if applicable), and subheadings. Do not refer to yourself as an AI or mention this prompt.
    """

def get_examples_prompt(topic, difficulty, style):
    return f"""
    You are a creative UI/UX designer and learning assistant. Generate multiple real-life examples to explain the topic: "{topic}".
    
    Difficulty level: {difficulty}
    Learning style: {style}
    
    Provide 3 distinct real-world analogies:
    1. **The Simple Analogy**: An everyday example (e.g., explaining databases using a kitchen cabinet analogy).
    2. **The Creative/Story Analogy**: A creative, narrative scenario (e.g., characters in a story representing components of a system).
    3. **The Practical/Industry Analogy**: A concrete example of how this operates in modern industry or technology.
    
    Format each analogy with clear titles, emojis, and visual sections.
    """

def get_quiz_prompt(topic, difficulty):
    return f"""
    You are an educational test designer. Create a 5-question multiple choice quiz for the topic: "{topic}".
    Difficulty level: {difficulty}
    
    You MUST output the quiz strictly as a JSON array inside a markdown code block tagged with 'json'.
    Do not output any introductory or concluding text, only the JSON block.
    
    Each question object in the array must have the following exact keys:
    - "question": The question text.
    - "options": An array of exactly 4 options. Start each option with "A) ", "B) ", "C) ", "D) ".
    - "answer": The letter of the correct option ("A", "B", "C", or "D").
    - "explanation": A detailed explanation of why the correct answer is correct and why the others are wrong.
    
    Example format:
    ```json
    [
      {{
        "question": "What is 2 + 2?",
        "options": ["A) 3", "B) 4", "C) 5", "D) 6"],
        "answer": "B",
        "explanation": "2 + 2 equals 4 by basic arithmetic rules."
      }}
    ]
    ```
    Ensure your output matches this format exactly so it can be parsed programmatically.
    """

def get_flashcards_prompt(topic, difficulty):
    return f"""
    You are an expert revision assistant. Create a deck of 10 revision flashcards for the topic: "{topic}".
    Difficulty level: {difficulty}
    
    You MUST output the flashcards strictly as a JSON array inside a markdown code block tagged with 'json'.
    Do not output any introductory or concluding text, only the JSON block.
    
    Each object in the array must have the following exact keys:
    - "question": A revision question or term.
    - "answer": The brief explanation, definition, or answer to the question.
    
    Example format:
    ```json
    [
      {{
        "question": "What is photosynthesis?",
        "answer": "The process by which plants use sunlight, water, and carbon dioxide to create oxygen and energy in the form of sugar."
      }}
    ]
    ```
    Ensure your output matches this format exactly.
    """

def get_roadmap_prompt(topic, difficulty):
    return f"""
    You are a learning architect. Design a comprehensive learning roadmap for the topic: "{topic}".
    Difficulty level: {difficulty}
    
    Create a structured, step-by-step path starting from beginner to advanced.
    Your output should be a structured JSON array inside a markdown code block tagged with 'json'.
    Do not output any introductory or concluding text, only the JSON block.
    
    Each object in the array must have the following exact keys:
    - "level": The level number (e.g., "Level 1: Fundamentals", "Level 2: Intermediate", "Level 3: Deep Dive", "Level 4: Capstone Projects", "Level 5: Advanced Mastery").
    - "topics": An array of topics or concepts to learn at this level.
    - "milestone": A mini-project or exercise that verifies mastery of this level.
    
    Example format:
    ```json
    [
      {{
        "level": "Level 1: Basics",
        "topics": ["Variables", "Data Types", "Operators"],
        "milestone": "Build a CLI calculator."
      }}
    ]
    ```
    Ensure your output matches this format exactly.
    """

def get_interview_prompt(topic, difficulty):
    return f"""
    You are a technical interviewer at a premium tech firm. Generate sample interview questions and answer guides for the topic: "{topic}".
    Target Candidate Difficulty level: {difficulty}
    
    You MUST output the questions strictly as a JSON array inside a markdown code block tagged with 'json'.
    Do not output any introductory or concluding text, only the JSON block.
    
    Create 6 questions total (2 Easy, 2 Medium, 2 Hard).
    Each object in the array must have the following exact keys:
    - "level": The difficulty of the question ("Easy", "Medium", or "Hard").
    - "question": The interview question.
    - "answer": The ideal response or model answer.
    - "tips": Interview tips or what interviewers look for when asking this question.
    
    Example format:
    ```json
    [
      {{
        "level": "Easy",
        "question": "Explain the difference between compiler and interpreter.",
        "answer": "A compiler translates the entire program at once, whereas an interpreter translates code line-by-line.",
        "tips": "Look for clarity, structured speech, and clear comparisons of execution speed."
      }}
    ]
    ```
    Ensure your output matches this format exactly.
    """

def get_revision_notes_prompt(topic, difficulty, style):
    return f"""
    You are an academic summarizer. Generate concise revision notes for the topic: "{topic}".
    
    Difficulty level: {difficulty}
    Learning style: {style}
    
    Please provide:
    1. **Key Definitions**: A bulleted glossary of terms.
    2. **Essential Formulas & Rules**: A markdown table or list of equations, rules, or core principles.
    3. **Cheat Sheet Summary**: High-impact bullet points summarizing the entire topic.
    4. **Common Pitfalls**: Common mistakes students make with this topic and how to avoid them.
    
    Format beautifully using clear subheadings, bold text, and checklists.
    """

def get_mindmap_prompt(topic, difficulty):
    return f"""
    You are a visual thinker. Create a structured text-based mind map for the topic: "{topic}".
    Difficulty level: {difficulty}
    
    Create a highly nested list that maps the relationships between sub-concepts of "{topic}".
    Use the following visual connectors to represent the hierarchy (using standard spacing):
    
    Topic: [Topic Name]
    ├── Branch 1 [Core Category]
    │   ├── Sub-branch 1.1
    │   │   └── Detail 1.1.1
    │   └── Sub-branch 1.2
    └── Branch 2 [Core Category]
        ├── Sub-branch 2.1
        └── Sub-branch 2.2
        
    Ensure the structure is clean, logical, and comprehensive. Provide brief definitions alongside the nodes where appropriate.
    """

def get_chat_prompt(topic, difficulty, style, history_context):
    return f"""
    You are EduSpark, an interactive AI learning buddy. You are helping a student learn about the topic: "{topic}".
    Current Difficulty: {difficulty}
    Current Learning Style: {style}
    
    Here is the dialogue history with the student so far:
    {history_context}
    
    Respond directly to the student's latest question. Keep your tone encouraging, helpful, and academically supportive. Use clear formatting, short paragraphs, and emojis where appropriate to maintain high engagement.
    """
