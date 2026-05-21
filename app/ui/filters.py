import streamlit as st


def render_filters(df):

    severity = st.selectbox(
        "Severity",
        ["All", "low", "medium", "high", "critical"]
    )

    if severity != "All":
        df = df[df["severity"] == severity]

    return df