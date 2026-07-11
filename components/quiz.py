import streamlit as st

def render_quiz(questions):
    """
    Renders an interactive, stateful multiple choice quiz.
    Tracks answers in session_state, displays feedback with colors,
    calculates score, and shows explanations upon submission.
    """
    if not questions:
        st.warning("No quiz questions loaded. Try entering a topic to generate a quiz.")
        return

    st.markdown(
        """
        <div class="glass-card">
            <div class="response-header">
                <span style="font-size: 2rem;">🧠</span>
                <h3 class="response-title">Interactive MCQ Quiz</h3>
            </div>
            <p style="font-size: 0.9rem; opacity: 0.8; margin-top: 5px;">Test your understanding of the topic. Answer all questions below and click Submit.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Initialize answer state if not already done
    if "quiz_answers" not in st.session_state:
        st.session_state["quiz_answers"] = {}

    score = 0
    
    # Loop through each question
    for idx, q in enumerate(questions):
        st.markdown(f"#### **Q{idx+1}. {q['question']}**")
        
        # Determine choices
        options = q["options"]
        
        # If already submitted, disable inputs and highlight correctness
        is_disabled = st.session_state["quiz_submitted"]
        
        selected_option = st.radio(
            "Select your answer:",
            options,
            key=f"q_radio_{idx}",
            index=None if idx not in st.session_state["quiz_answers"] else options.index(st.session_state["quiz_answers"][idx]),
            disabled=is_disabled,
            label_visibility="collapsed"
        )
        
        # Save selection
        if selected_option:
            st.session_state["quiz_answers"][idx] = selected_option
            
        # Display visual indicators if submitted
        if is_disabled:
            user_ans_letter = selected_option.split(")")[0].strip() if selected_option else None
            correct_letter = q["answer"].strip()
            
            # Map choice option to letter
            correct_option_full = next((opt for opt in options if opt.startswith(correct_letter)), None)
            
            if user_ans_letter == correct_letter:
                st.success(f"✅ Correct! Your answer: {selected_option}")
                score += 1
            else:
                st.error(f"❌ Incorrect. Your answer: {selected_option or 'No answer selected'}")
                st.info(f"💡 Correct Answer: **{correct_option_full}**")
            
            # Display explanation
            st.markdown(f"<p style='font-size: 0.9rem; font-style: italic; opacity: 0.85; margin-left: 15px;'>{q['explanation']}</p>", unsafe_allow_html=True)
            st.markdown("<hr style='border-top: 1px dashed rgba(255,255,255,0.1); margin: 15px 0;' />", unsafe_allow_html=True)

    # Submit button
    if not st.session_state["quiz_submitted"]:
        if st.button("Submit My Answers", use_container_width=True):
            # Verify if at least one question is answered
            if len(st.session_state["quiz_answers"]) < len(questions):
                st.warning("Please answer all questions before submitting!")
            else:
                st.session_state["quiz_submitted"] = True
                st.rerun()
    else:
        # Show Final Score Card
        pct = int((score / len(questions)) * 100)
        score_color = "#2ecc71" if pct >= 80 else ("#f1c40f" if pct >= 50 else "#e74c3c")
        
        st.markdown(
            f"""
            <div style="background: rgba(255, 255, 255, 0.05); border: 1px solid rgba(108, 99, 255, 0.3); border-radius: 12px; padding: 20px; text-align: center; margin-top: 25px;">
                <h4 style="margin: 0; font-family: Outfit;">🎉 Quiz Completed!</h4>
                <div style="font-size: 3rem; font-weight: 800; color: {score_color}; margin: 10px 0;">{score} / {len(questions)}</div>
                <p style="margin: 0; opacity: 0.8;">Score: {pct}%</p>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Reset button to try again
        if st.button("Try Quiz Again", use_container_width=True):
            st.session_state["quiz_answers"] = {}
            st.session_state["quiz_submitted"] = False
            st.rerun()
