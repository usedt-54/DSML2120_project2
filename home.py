import streamlit as st

from common import AUTHOR, SUBTITLE, page_header

st.set_page_config(page_title=f"{AUTHOR} · Portfolio", layout="wide")
page_header(AUTHOR, SUBTITLE)

st.markdown(
    """
    This app is my data visualization portfolio, built on the **Palmer Penguins** dataset:
    field measurements of three penguin species in Antarctica (2007–2009).

    Use the sidebar to move between pages:
    - **Bio**: who I am and how I approach visualization
    - **Charts Gallery**: four exploratory charts with guides and observations
    - **Dashboard**: filters, KPIs and linked charts
    - **Future Work**: next steps and reflection
    - **Friendship Network**: a graph, centrality measures and detected communities
    """
)
