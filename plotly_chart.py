import plotly.express as px
import pandas as pd
import streamlit as st


def display_job_chart(recommendations):
    """
    Displays a bar chart of job match scores.
    """

    if not recommendations:
        return

    df = pd.DataFrame({
        "Job Role": list(recommendations.keys()),
        "Match Score": list(recommendations.values())
    })

    fig = px.bar(
        df,
        x="Job Role",
        y="Match Score",
        text="Match Score",
        color="Match Score",
        title="Job Match Analysis"
    )

    fig.update_traces(texttemplate='%{text:.2f}%', textposition='outside')

    fig.update_layout(
        xaxis_title="Job Roles",
        yaxis_title="Match Percentage",
        yaxis_range=[0, 100],
        height=500
    )

    st.plotly_chart(fig, use_container_width=True)