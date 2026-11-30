"""Entry point: defines the sidebar navigation for the multipage app.

Run locally with:  streamlit run app.py
"""
import streamlit as st

st.set_page_config(page_title="Portfolio", layout="wide")

nav = st.navigation(
    [
        st.Page("home.py", title="Home", default=True),
        st.Page("pages/1_Bio.py", title="Bio"),
        st.Page("pages/2_Charts_Gallery.py", title="Charts Gallery"),
        st.Page("pages/3_Dashboard.py", title="Dashboard"),
        st.Page("pages/4_Future_Work.py", title="Future Work"),
        st.Page("pages/5_Friendship_Network.py", title="Friendship Network"),
    ]
)
nav.run()
