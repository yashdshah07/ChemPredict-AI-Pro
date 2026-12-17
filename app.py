"""Local Streamlit entry point. No training or network access."""

import streamlit as st

from chempredict.dashboard import render

st.set_page_config(
    page_title="ChemPredict AI Pro", page_icon=":material/science:", layout="wide"
)
render()
