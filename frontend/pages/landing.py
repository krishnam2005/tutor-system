import streamlit as st

# --- INJECT CUSTOM CSS ---
def inject_custom_css():
    st.markdown("""
    <style>
        /* 1. Global Reset & Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif !important;
        }

        /* 2. Fluid Animated Background */
        .stApp {
            background: linear-gradient(-45deg, #0e1015, #161a22, #0d1117, #1c2128);
            background-size: 400% 400%;
            animation: gradientBG 15s ease infinite;
            color: #c9d1d9;
        }

        @keyframes gradientBG {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        /* 3. Hide Streamlit Default UI */
        header {visibility: hidden;}
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        
        /* 4. Glassmorphism Cards */
        div[data-testid="stVerticalBlock"] div[data-testid="stVerticalBlock"] {
            background: rgba(255, 255, 255, 0.03);
            border-radius: 16px;
            padding: 24px;
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.05);
            box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
            transition: transform 0.3s cubic-bezier(0.25, 0.8, 0.25, 1), box-shadow 0.3s ease;
        }

        div[data-testid="stVerticalBlock"] div[data-testid="stVerticalBlock"]:hover {
            transform: translateY(-5px);
            box-shadow: 0 8px 40px rgba(0, 0, 0, 0.2);
            border: 1px solid rgba(255, 255, 255, 0.1);
        }

        /* 5. Floating / Animated Buttons */
        .stButton > button {
            background: linear-gradient(135deg, #6e45e2 0%, #88d3ce 100%);
            border: none !important;
            color: white !important;
            padding: 12px 28px !important;
            font-size: 16px !important;
            font-weight: 600 !important;
            border-radius: 12px !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 4px 15px rgba(110, 69, 226, 0.3) !important;
            width: 100%;
        }

        .stButton > button:hover {
            transform: translateY(-2px) scale(1.02) !important;
            box-shadow: 0 8px 25px rgba(110, 69, 226, 0.5) !important;
            background: linear-gradient(135deg, #7b4df5 0%, #9ffcf5 100%);
        }

        .stButton > button:active {
            transform: translateY(1px) scale(0.98) !important;
        }

        /* Typography Enhancements */
        h1, h2, h3 {
            color: #ffffff !important;
            font-weight: 700 !important;
            letter-spacing: -0.02em !important;
        }

        .stMarkdown p {
            color: #a3b1c6;
            font-size: 15px;
            line-height: 1.6;
        }
    </style>
    """, unsafe_allow_html=True)


# --- APP LAYOUT ---
def main():
    inject_custom_css()
    
    # Title Section
    st.markdown("<h1 style='text-align: center; margin-bottom: 0px;'>✨ DeepMind AI Tutor</h1>", unsafe_allow_html=True)
    st.markdown(
        "<p style='text-align: center; color: #8b949e; margin-bottom: 40px;'>The next-generation autonomous learning experience.</p>",
        unsafe_allow_html=True
    )

    # 3-Column Layout for feature cards
    col1, col2, col3 = st.columns([1, 1, 1])

    with col1:
        with st.container():
            st.markdown("### 🧠 Smart Insights")
            st.markdown("Unlock personalized learning paths tailored to your speed and comprehension level.")
            
    with col2:
        with st.container():
            st.markdown("### ⚡ Real-Time Feedback")
            st.markdown("Get instant evaluation, explanations, and improvement suggestions after every quiz attempt.")

    with col3:
        with st.container():
            st.markdown("### 📊 Progress Tracking")
            st.markdown("Monitor your milestones with intuitive and beautifully crafted analytics.")

    st.markdown("<br><br>", unsafe_allow_html=True)

    # Bottom section
    st.markdown("<h2 style='text-align: center;'>Experience the Future of Learning</h2>", unsafe_allow_html=True)
    st.markdown(
        "<p style='text-align: center; color: #a3b1c6; max-width: 750px; margin: auto;'>"
        "Generate quizzes, submit answers, receive explanations, detect weak areas, "
        "and track your performance through an AI-powered learning workflow."
        "</p>",
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()