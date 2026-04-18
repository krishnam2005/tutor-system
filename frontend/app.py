import streamlit as st
from frontend.components.quiz_form import render_quiz_form
from frontend.components.quiz_display import render_quiz_display
from frontend.components.result_display import render_result_display
from frontend.components.dashboard import render_dashboard
from frontend.components.interview import render_interview
from frontend.utils.sessions import initialize_session_state, reset_quiz
from frontend.pages.landing import main as render_landing
from frontend.utils.style_loader import load_custom_css

st.set_page_config(
    page_title="AI Tutor Quiz",
    layout="wide",
    initial_sidebar_state="collapsed"
)

load_custom_css()
initialize_session_state()

st.title("AI Powered Student Support System")
st.caption("Interactive Quiz Mode with AI-based Evaluation and Weakness Detection")

selected_page = st.radio(
    "Choose View",
    ["Home", "Quiz", "Dashboard", "Interview"],
    horizontal=True
)

st.markdown("---")

if selected_page == "Home":
    render_landing()

elif selected_page == "Dashboard":
    render_dashboard()

elif selected_page == "Interview":
    render_interview()

else:
    current_page = st.session_state.get("current_page", "form")

    step_map = {
        "form": 1,
        "quiz": 2,
        "result": 3
    }

    current_step = step_map.get(current_page, 1)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"### {'🟢' if current_step >= 1 else '⚪'} Step 1: Form")

    with col2:
        st.markdown(f"### {'🟢' if current_step >= 2 else '⚪'} Step 2: Quiz")

    with col3:
        st.markdown(f"### {'🟢' if current_step >= 3 else '⚪'} Step 3: Result")

    st.markdown("---")

    if current_page == "form":
        render_quiz_form(reset_quiz)

    elif current_page == "quiz":
        render_quiz_display()

    elif current_page == "result":
        render_result_display()