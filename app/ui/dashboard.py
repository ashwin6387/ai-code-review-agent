import streamlit as st
from app.ui.filters import render_filters
from app.ui.charts import show_charts


def render_dashboard(df):

    st.title("AI Code Review Agent")

    st.metric("Total Issues", len(df))

    show_charts(df)

    filtered_df = render_filters(df)

    st.dataframe(filtered_df)