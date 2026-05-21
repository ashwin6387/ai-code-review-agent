import streamlit as st
import pandas as pd


def show_charts(df):

    st.bar_chart(df["severity"].value_counts())