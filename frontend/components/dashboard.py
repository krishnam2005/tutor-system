import streamlit as st
import pandas as pd
from frontend.services.api_service import get_dashboard
import plotly.express as px


def render_dashboard():
    st.title("Dashboard")
    st.caption("Performance overview")

    data = get_dashboard()

    # 🔹 QUIZ METRICS
    st.subheader("Quiz Performance")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Attempts", data.get("total_quiz_attempts", 0))

    with col2:
        st.metric("Avg Score", data.get("average_quiz_score", 0))

    with col3:
        st.metric("Avg Accuracy", f"{data.get('average_accuracy', 0)}%")

    # 🔹 SUBJECT STATS
    subject_stats = data.get("subject_stats", [])

    if subject_stats:
        st.markdown("---")
        st.subheader("Subject-wise Performance")

        df = pd.DataFrame(subject_stats)
        st.dataframe(df, use_container_width=True)

        if not df.empty:
            fig = px.bar(
                df,
                x="subject",
                y="average_score",
                color="average_score",
                color_continuous_scale="blues",
                title="Average Score by Subject",
            )
            st.plotly_chart(fig, use_container_width=True)

    # 🔹 INTERVIEW METRICS
    st.markdown("---")
    st.subheader("Interview Performance")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Interviews", data.get("total_interviews", 0))

    with col2:
        st.metric("Avg Interview Score", data.get("average_interview_score", 0))

    # 🔹 ROLE STATS
    role_stats = data.get("role_stats", [])

    if role_stats:
        st.markdown("---")
        st.subheader("Role-wise Performance")

        df = pd.DataFrame(role_stats)
        st.dataframe(df, use_container_width=True)

        if not df.empty:
            fig = px.bar(
                df,
                x="role",
                y="average_score",
                color="average_score",
                color_continuous_scale="viridis",
                title="Interview Performance by Role",
            )
            st.plotly_chart(fig, use_container_width=True)