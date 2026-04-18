import streamlit as st
from frontend.services.api_service import submit_quiz


def render_quiz_display():
    if not st.session_state.quiz_generated or not st.session_state.questions:
        st.warning("Please generate a quiz first.")
        return

    if "loading" not in st.session_state:
        st.session_state.loading = False

    st.subheader("Answer the Questions")

    user_answers = []

    for i, q in enumerate(st.session_state.questions):
        with st.container(border=True):
            st.markdown(f"### Q{i+1}. {q['question']}")
            st.caption(f"Type: {q.get('type', 'mcq').replace('_', ' ').title()}")

            q_type = q.get("type", "mcq")

            if q_type in ["mcq", "true_false"]:
                answer = st.radio(
                    "Choose your answer:",
                    q["options"],
                    key=f"q_{i}",
                    index=None
                )
            else:
                answer = st.text_input(
                    "Write your answer:",
                    key=f"q_{i}"
                )

            user_answers.append(answer if answer is not None else "")

    col1, col2 = st.columns(2)

    with col1:
        back_clicked = st.button(
            "Back to Form",
            use_container_width=True,
            disabled=st.session_state.loading
        )

        if back_clicked:
            st.session_state.current_page = "form"
            st.rerun()

    with col2:
        submit_clicked = st.button(
            "Submit Answers",
            type="primary",
            use_container_width=True,
            disabled=st.session_state.loading
        )

        if submit_clicked:
            if any(ans.strip() == "" for ans in user_answers):
                st.warning("Please answer all questions before submitting.")
            else:
                st.session_state.loading = True

                with st.spinner("Evaluating your answers..."):
                    result = submit_quiz(
                        st.session_state.subject,
                        st.session_state.topic,
                        st.session_state.level,
                        st.session_state.questions,
                        user_answers
                    )

                st.session_state.loading = False
                st.session_state.result = result
                st.session_state.current_page = "result"
                st.rerun()