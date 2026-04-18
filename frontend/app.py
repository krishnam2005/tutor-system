import streamlit as st
# Trigger hot reload for landing.py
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

if "current_page_nav" not in st.session_state:
    st.session_state.current_page_nav = "Home"

def set_page(page_name):
    st.session_state.current_page_nav = page_name

# --- FIXED TOP NAVBAR ---
with st.container():
    col_logo, col_space, col_quiz, col_dash, col_int = st.columns([2, 5, 1, 1.2, 1], vertical_alignment="center")
    
    with col_logo:
        st.markdown("<div id='fixed-navbar-target'></div>", unsafe_allow_html=True)
        if st.button("AI Tutor System", key="nav_logo_btn", use_container_width=True):
            set_page("Home")
            st.rerun()
            
    with col_quiz:
        if st.button("Quiz", type="primary" if st.session_state.current_page_nav == "Quiz" else "secondary", use_container_width=True):
            set_page("Quiz")
            st.rerun()
            
    with col_dash:
        if st.button("Dashboard", type="primary" if st.session_state.current_page_nav == "Dashboard" else "secondary", use_container_width=True):
            set_page("Dashboard")
            st.rerun()
            
    with col_int:
        if st.button("Interview", type="primary" if st.session_state.current_page_nav == "Interview" else "secondary", use_container_width=True):
            set_page("Interview")
            st.rerun()
            st.rerun()

st.markdown("<div class='main-spacer'></div>", unsafe_allow_html=True)

selected_page = st.session_state.current_page_nav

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