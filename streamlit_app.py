import streamlit as st
import pandas as pd

from app.main import run_pipeline
from app.ui.dashboard import render_dashboard

st.set_page_config(page_title="AI Code Review Agent")

st.title("AI Code Review Agent")

repo_url = st.text_input("Enter GitHub Repository URL")

if st.button("Analyze Repository"):

    with st.spinner("Analyzing Repository..."):

        reviews = run_pipeline(repo_url)

        review_data = [r.dict() for r in reviews]

        df = pd.DataFrame(review_data)

        render_dashboard(df)